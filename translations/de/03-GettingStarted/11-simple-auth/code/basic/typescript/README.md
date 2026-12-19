# Lokale Bearer-Authentifizierung

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe einen lokalen Server aus, der durch ein Bearer-Token geschützt ist.

## Das lernst du

Sende mit einer Anfrage ein Lehr-Token und beobachte, wie ein ungültiges Token abgewiesen wird.

## Voraussetzungen

Verwende Node.js 26.14.0 LTS. Dies ist ein lokales Lehr-Token, kein OAuth-
Autorisierungsserver und kein Authentifizierungsdesign für den Produktiveinsatz. Für
Remote-Bereitstellungen sind HTTPS und der Autorisierungsablauf der Spezifikation erforderlich.
Sieh dir die [Lektion zur Authentifizierung](../../../README.md) zuerst an.

## Einrichten und starten

Installiere in diesem Verzeichnis die Abhängigkeiten und erstelle den Build des Beispiels:

```sh
npm ci
npm run build
```

Erzeuge in PowerShell ein zufälliges Lehr-Token und starte den Server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopiere das angezeigte Token an einen privaten Ort. Committe es nicht und teile keine Terminalausgabe.
Setze in einem zweiten PowerShell-Terminal in diesem Verzeichnis
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` und führe
`npm run client`.
Der angeheftete Client erkennt den Server und ruft `get-current-time`.
Die Ausgabe listet dieses Tool auf und enthält die aktuelle UTC-Zeit; sie variiert.
Der Server lauscht ausschließlich auf `127.0.0.1:8000`, prüft Host und Origin und validiert
das Bearer-Token bei jeder Anfrage. Er erstellt keine MCP-Sitzung.

Ändere den Umgebungswert des Clients, um `401 Unauthorized`zu überprüfen.
Anmeldedaten und Anmeldedaten ohne das `Bearer` Präfix werden ebenfalls abgewiesen.

## Konzepte

Ein Bearer-Token gewährt jedem Zugriff, der es vorlegt. Bewahre es vertraulich auf.
Dieses Beispiel vergleicht ein lokales Token; es stellt keine OAuth-Token aus und validiert sie auch nicht.

## Fehlerbehebung

Wenn der Client keine Verbindung herstellen kann, überprüfe, ob der Server noch läuft, ob beide
Terminals dasselbe Token verwenden und ob Port 8000 nicht von einem anderen Prozess belegt ist.

## Verständnis überprüfen

Ist das Lehr-Token eine OAuth-Implementierung für den Produktiveinsatz? Nein. Dieses Beispiel
verwendet ein lokales Bearer-Token und implementiert keinen Autorisierungsserver.

## Zusammenfassung

Der Client sendet bei jeder Anfrage an den Server ein lokales Lehr-Token.

## Wie geht es weiter?

Fahre mit der [Lösung zur Authentifizierung fort](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->