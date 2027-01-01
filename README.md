# CommHans Betriebssport Squash

Statische Website für GitHub Pages (HTML, CSS und JavaScript).

## Lokal ansehen
```bash
python3 -m http.server 8000
```
Dann http://localhost:8000 öffnen.

## Erlebnisberichte
- Alle 14 Originalberichte (2008–2023) befinden sich in `erlebnisberichte/`.
- Vorhandene Beitragsbilder werden lokal aus `assets/images/berichte/` geladen.
- Die bisherigen Wix-Pfade unter `/blog` und `/post/…` leiten auf die neuen Seiten weiter.
- Der einmalige Python-Importer liegt unter `scripts/import_reports.py`. Für den normalen Betrieb werden weder Python noch Playwright benötigt. Erneuter Import ersetzt die generierten Berichtseiten.

## GitHub Pages
1. Unter **Settings → Pages** als Build-/Deployment-Quelle **GitHub Actions** auswählen.
2. Die Workflow-Ausführung unter **Actions** kontrollieren.
3. Erst nach Freigabe die DNS-Einträge der Domain beim Domainanbieter auf GitHub Pages umstellen und HTTPS aktivieren.

## Noch offen vor dem Livegang
- Mannschaftsfoto der Startseite lokal speichern (wird bisher von Wix geladen).
- Trainingsanmeldung mit einem Formulardienst verbinden und Datenschutzhinweise ergänzen.
- Impressum und Datenschutz prüfen bzw. ergänzen.
- Domain-DNS prüfen. Die Datei CNAME ist bereits auf bsg-squash-coba.de gesetzt.
