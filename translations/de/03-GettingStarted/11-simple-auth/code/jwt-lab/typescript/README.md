# Lerne signierte JWT-Claims in TypeScript kennen

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese lokale Übung signiert und verifiziert ein JSON-Web-Token (JWT) mit einem fest vorgegebenen
Lernschlüssel. Sie startet keinen MCP-Server und implementiert kein OAuth. Verwende
das Geheimnis und die generierten Tokens nicht für echte Authentifizierung.

## Das lernst du

Ein JWT signieren und die bei der Verifizierung zurückgegebenen Claims prüfen.

## Voraussetzungen

Verwende Node.js 26.14.0 LTS und lies zuerst die
[Lektion zur Authentifizierung](../../../README.md) durch. Installiere in diesem Verzeichnis
die durch die Lockdatei festgelegten Abhängigkeiten:

```sh
npm ci
```

## Code ausführen

```sh
npm run build
```

```sh
npm start
```

Die Ausgabe enthält ein generiertes Token und dekodierte Claims. Die Ausstellungs- und Ablaufzeiten
variieren. Falls die Verifizierung fehlschlägt, prüfe die vom Programm ausgegebene Fehlermeldung; teile
keine echten Zugangsdaten oder Tokens, wenn du um Hilfe bittest.

## Konzepte

Ein JWT enthält Claims wie einen Betreff und ein Ablaufdatum. Seine Signatur hilft dabei, Änderungen an diesen Claims zu erkennen;
das Signieren eines Tokens implementiert keine OAuth-Anmeldung.

## Teste dein Verständnis

Solltest du das fest vorgegebene Geheimnis dieses Labs für echte Authentifizierung verwenden? Nein. Es ist
nur ein Beispielwert zu Lehrzwecken.

## Zusammenfassung

Das Beispiel signiert und verifiziert mit einem gemeinsamen Geheimnis ein Token zu Lehrzwecken.

## Wie geht es weiter?

Sieh dir die [lokale JWT-Autorisierungslösung](../../../solution/typescript/README.md),
an, die ein generiertes Geheimnis verwendet und den Autorisierungsbereich prüft.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->