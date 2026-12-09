# VT-Trade Station Mobile

Handy-Version der VT-Trade Station: eine HTML-Datei, die sich im Browser direkt per WebSocket mit Rithmic verbindet (Protokoll-API, Protobuf). Kein Server, keine Pakete.

- Anmeldung von Hand (Gateway, System, Benutzer, Passwort). Das Passwort bleibt nur im Arbeitsspeicher und wird nirgends gespeichert.
- Orders standardmäßig im Probelauf; gesendet wird erst nach „LIVE“ und Bestätigung.
- Rithmic erlaubt eine Sitzung je Anmeldung: wer sich hier anmeldet, meldet andere Programme mit derselben Anmeldung ab.
- Zum Heimbildschirm hinzufügen (Safari › Teilen › „Zum Home-Bildschirm“) – läuft dann wie eine App.

Tests: `tests/` (Nachbildung von Rithmic im Browser, QR-Code, Übergabe-Code).
