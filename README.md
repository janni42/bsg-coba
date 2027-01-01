# CommHans Betriebssport Squash

Statische Website für GitHub Pages.

## Lokal ansehen
Im Projektordner einen einfachen lokalen Webserver starten, z. B.:

```bash
python3 -m http.server 8000
```

Dann `http://localhost:8000` öffnen.

## GitHub Pages
1. Dateien in das Repository `janni42/bsg-coba` auf den Branch `main` übernehmen.
2. Unter **Settings → Pages** als Build-/Deployment-Quelle **GitHub Actions** auswählen.
3. Die Workflow-Ausführung unter **Actions** kontrollieren.
4. DNS-Einträge der Domain beim Domainanbieter auf GitHub Pages konfigurieren und HTTPS aktivieren.

## Noch offen vor dem Livegang
- Originalbilder und vollständige Texte der Erlebnisberichte übertragen.
- Trainingsanmeldung mit einem Formulardienst verbinden und Datenschutzhinweise ergänzen.
- Domain-DNS prüfen. Die Datei `CNAME` ist bereits auf `bsg-squash-coba.de` gesetzt.
- Rechtliche Pflichtangaben (Impressum/Datenschutz) ergänzen.

## Hinweis
Die Erlebnisbericht-Übersicht enthält derzeit die anhand der öffentlichen Website ermittelten Titel und Metadaten. Die vollständigen Originalbeiträge sind noch nicht migriert.

## Design-Vorschau
Der Branch `website/classic-redesign` übernimmt das Mannschaftsfoto und die klassische helle Gestaltung der Wix-Startseite. Die drei Bilder werden vorläufig von der bisherigen Wix-Medienadresse geladen; vor dem Abschalten von Wix müssen sie lokal gespeichert werden. Die Anmeldung ist absichtlich deaktiviert, bis ein Dienst eingerichtet ist.
