#!/usr/bin/env python3
"""One-time migration of the public, owner-authorized Wix blog to static HTML.
Run from the repo root: pip install playwright && playwright install chromium
python scripts/import_reports.py
"""
from pathlib import Path
from html import escape
from hashlib import sha256
from urllib.parse import urlparse, unquote
import json
import re
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "erlebnisberichte"
IMAGES = ROOT / "assets/images/berichte"
SOURCE = "https://www.bsg-squash-coba.de/post/"
POSTS = {
    2023: "mannschaftsturnier-2023-m%C3%BCnchen-auf-zu-den-bayern",
    2022: "coba-mannschaftsturnier-2022-stuttgart",
    2021: "mannschaftsturnier-2021-endlich-wieder-fckcorona",
    2019: "coba-mannschaftsturnier-2019-bremen",
    2017: "coba-mannschaftsturnier-2017-frankfurt",
    2016: "coba-mannschaftsturnier-2016-m%C3%BCnchen",
    2015: "coba-mannschaftsturnier-2015-hannover",
    2014: "coba-mannschaftsturnier-2014-stuttgart",
    2013: "coba-mannschaftsturnier-2013-frankfurt",
    2012: "coba-mannschaftsturnier-2012-m%C3%BCnchen",
    2011: "coba-mannschaftsturnier-2011-hamburg",
    2010: "%C3%BCbung-macht-den-meister-10-trainingstipps",
    2009: "was-wir-von-unseren-teammitgliedern-lernen-k%C3%B6nnen",
    2008: "die-geheimen-rituale-der-top-athleten-vor-dem-spiel",
}
EXTRACT = """() => {
  const title = document.querySelector('h1[data-hook="post-title"], h1')?.innerText.trim();
  const first = document.querySelector('[data-ricos-paragraph]');
  if (!first) throw new Error('Article body missing');
  const body = first.closest('.e1Zk7') || first.parentElement.parentElement;
  const meta = Array.from(document.querySelectorAll('script[type="application/ld+json"]'))
    .map(s => {try{return JSON.parse(s.textContent)}catch{return {}}})
    .flatMap(v => v['@graph'] || [v])
    .find(v => v.headline && v.datePublished) || {};
  const images = [...body.querySelectorAll('img')].map(i=>({url:i.currentSrc||i.src,alt:i.alt||''}))
    .filter(x=>x.url.startsWith('https://static.wixstatic.com/'));
  const cover = Array.isArray(meta.image) ? meta.image[0] : meta.image;
  return {title, text:body.innerText, images, cover:typeof cover==='string'?cover:cover?.url,
    author:document.querySelector('[data-hook="user-name"]')?.innerText.trim()||meta.author?.name||'',
    date:document.querySelector('[data-hook="time-ago"]')?.innerText.trim()||meta.datePublished||'',
    iso:meta.datePublished||'', description:meta.description||''};
}"""

def h(value):
    return escape(str(value or ""), quote=True)

def shell(title, main):
    return f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{h(title)} · CommHans Squash</title>
  <link rel="stylesheet" href="../assets/css/style.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="../index.html">CommHans <span>Betriebssport · Squash</span></a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menü</button>
      <nav id="site-nav" class="site-nav" aria-label="Hauptnavigation">
        <a href="../index.html">Start</a>
        <a class="active" href="index.html">Erlebnisberichte</a>
      </nav>
    </div>
  </header>
  {main}
  <footer class="site-footer"><div class="container footer-inner"><span>© <span id="year"></span> CommHans Betriebssport · Squash</span><a href="../index.html">Zur Startseite</a></div></footer>
  <script src="../assets/js/main.js"></script>
</body>
</html>
"""

def download(request, url, year):
    if not url or urlparse(url).hostname != "static.wixstatic.com":
        raise RuntimeError(f"Missing or unexpected image URL for {year}: {url}")
    response = request.get(url, timeout=60000)
    if not response.ok:
        raise RuntimeError(f"Image download failed for {year}: HTTP {response.status}")
    data = response.body()
    mime = response.headers.get("content-type", "").split(";")[0]
    ext = {"image/jpeg":"jpg","image/png":"png","image/webp":"webp","image/avif":"avif","image/gif":"gif"}.get(mime)
    if not ext or len(data)<500:
        raise RuntimeError(f"Unexpected image data for {year}: {mime}")
    name = f"{year}-{sha256(data).hexdigest()[:12]}.{ext}"
    (IMAGES / name).write_bytes(data)
    return f"../assets/images/berichte/{name}"

def render_body(text):
    # Keep every visible source paragraph and list line, omitting only empty lines.
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(f"        <p>{h(line)}</p>" for line in lines)

def main():
    OUT.mkdir(exist_ok=True)
    IMAGES.mkdir(parents=True, exist_ok=True)
    records = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width":1440,"height":900}, locale="de-DE")
        for year, slug in POSTS.items():
            url = SOURCE + slug
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.locator("[data-ricos-paragraph]").first.wait_for(timeout=45000)
            # Wix lazily loads rich-content elements while scrolling.
            page.wait_for_timeout(1200)
            for _ in range(35):
                before = page.evaluate("window.scrollY")
                page.mouse.wheel(0, 1300)
                page.wait_for_timeout(140)
                if page.evaluate("window.scrollY") == before:
                    break
            page.wait_for_timeout(700)
            page.evaluate("window.scrollTo(0,0)")
            item = page.evaluate(EXTRACT)
            if not item["title"] or str(year) not in item["title"] or len(item["text"].strip()) < 500 or not item["author"] or not item["date"]:
                raise RuntimeError(f"Article extraction failed or incomplete: {year}")
            item["year"] = year
            item["cover_path"] = download(page.request, item["cover"], year) if item.get("cover") else ""
            item["photos"] = []
            seen = {item["cover"]}
            for photo in item["images"]:
                if photo["url"] in seen:
                    continue
                seen.add(photo["url"])
                item["photos"].append({"path":download(page.request,photo["url"],year),"alt":photo["alt"]})
            records.append(item)
            print(f"{year}: {len(item['text'])} characters, {int(bool(item['cover_path']))+len(item['photos'])} image(s)", flush=True)
        browser.close()
    assert len(records) == len(POSTS)
    cards = []
    for item in records:
        year = item["year"]
        title = item["title"]
        preview = next(line.strip() for line in item["text"].splitlines() if line.strip())
        if len(preview)>210:
            preview=preview[:207].rsplit(" ",1)[0]+"…"
        meta = f'{h(item["author"])} · {h(item["date"])}'
        cover = h(item["cover_path"])
        cover_html = f'<figure class="report-cover"><img src="{cover}" alt="Beitragsbild: {h(title)}"></figure>' if cover else ""
        card_image = f'<a href="{year}.html" aria-label="{h(title)}"><img loading="lazy" src="{cover}" alt=""></a>' if cover else f'<span class="report-year">{year}</span>'
        card_class = "report-card report-with-photo" if cover else "report-card"
        photos = "".join(f'<figure><img loading="lazy" src="{h(p["path"])}" alt="{h(p["alt"])}"></figure>' for p in item["photos"])
        article = f"""<main class="container section report-detail">
    <a class="text-link back-link" href="index.html">← Alle Erlebnisberichte</a>
    <article>
        <h1>{h(title)}</h1>
        <p class="report-meta">{meta}</p>
        {cover_html}
        <div class="report-body">
{render_body(item["text"])}
        </div>
        {f'<div class="report-photos">{photos}</div>' if photos else ''}
    </article>
    <a class="text-link" href="index.html">← Alle Erlebnisberichte</a>
</main>"""
        (OUT / f"{year}.html").write_text(shell(title, article), encoding="utf-8")
        cards.append(f"""<article class="{card_class}">
    {card_image}
    <div><h2><a href="{year}.html">{h(title)}</a></h2>
    <p class="report-meta">{meta}</p><p>{h(preview)}</p><a class="text-link" href="{year}.html">Weiterlesen →</a></div>
</article>""")
        # Preserve old public Wix paths on the future custom domain.
        destination = ROOT / "post" / unquote(POSTS[year])
        destination.mkdir(parents=True, exist_ok=True)
        redirect = f"../../erlebnisberichte/{year}.html"
        (destination / "index.html").write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={redirect}"><title>{h(title)}</title></head><body><a href="{redirect}">{h(title)}</a></body></html>', encoding="utf-8")
    index = '<main class="container section"><h1>Erlebnisberichte</h1><p class="lead">Unsere Mannschaftsturniere und gemeinsamen Erlebnisse im Überblick.</p><div class="report-list">' + "\n".join(cards) + "</div></main>"
    (OUT / "index.html").write_text(shell("Erlebnisberichte", index), encoding="utf-8")
    blog = ROOT / "blog"
    blog.mkdir(exist_ok=True)
    (blog / "index.html").write_text('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../erlebnisberichte/index.html"><title>Erlebnisberichte</title></head><body><a href="../erlebnisberichte/index.html">Erlebnisberichte</a></body></html>', encoding="utf-8")
    print(f"Imported {len(records)} reports successfully.", flush=True)

if __name__ == "__main__":
    main()
