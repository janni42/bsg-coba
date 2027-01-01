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

## Trainingsanmeldung
Das Formular auf der Startseite sendet Name, Montagstermin und optionale Nachricht über Form.taxi. Die Sendeadresse ist im HTML eingetragen; Empfänger, Kontingent, Spam-Schutz und Zustellung werden im Form.taxi-Konto verwaltet. Der Versand erfolgt über ein normales HTML-POST-Formular; Form.taxi übernimmt die tatsächliche Erfolgs- oder Fehlerrückmeldung. Für eine eigene Bestätigungsseite kann nach dem Domainumzug im Form.taxi-Konto die Erfolgsseite konfiguriert werden.

## GitHub Pages
1. Unter **Settings → Pages** als Build-/Deployment-Quelle **GitHub Actions** auswählen.
2. Die Workflow-Ausführung unter **Actions** kontrollieren.
3. Erst nach Freigabe die DNS-Einträge der Domain beim Domainanbieter auf GitHub Pages umstellen und HTTPS aktivieren.

## Noch offen vor dem Livegang
- Trainingsanmeldung mit einer eindeutig gekennzeichneten Testsendung und dem vorgesehenen E-Mail-Empfänger prüfen. AV-Vertrag und Datenschutzerklärung vor Livegang vervollständigen.
- Impressum und Datenschutz prüfen bzw. ergänzen.
- Domain-DNS prüfen. Die Datei CNAME ist bereits auf bsg-squash-coba.de gesetzt.
