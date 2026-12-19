# .NET-Server mit Streamable HTTP

Diese Lektion richtet sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Führe einen lokalen Rechner-Server über Streamable HTTP aus.

## Lernziele

Entdecke das Additionstool eines HTTP-Servers und rufe es auf.

## Voraussetzungen

Verwende das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Runtime 10.0.15) und [Node.js 26.14.0 LTS](https://nodejs.org/) (für Inspector 2.18.0).
Führe die folgenden Befehle in diesem Verzeichnis aus.
Sieh dir die [Lektion zu Streamable HTTP](../../README.md).

Das SDK verarbeitet zustandslose Anfragen mit `server/discover`, Versions- und Capability-Metadaten pro Anfrage sowie `resultType` Feldern. Aktuelle HTTP-Clients senden `Mcp-Method` und bei Tool-Aufrufen `Mcp-Name`; es gibt weder einen Initialisierungs-Handshake noch eine Protokollsitzung.

## -1- Abhängigkeiten installieren

```bash
dotnet restore
```

## -2- Beispiel ausführen

```bash
dotnet run
```

Der Server bindet sich standardmäßig an `127.0.0.1:3001` und stellt MCP über Streamable
HTTP unter `/mcp`bereit. Die standardmäßige Host-Allowlist lässt nur Loopback-Namen und
Adressen zu. Anfragen ohne einen `Origin` Header werden akzeptiert; ein angegebener
`Origin` muss exakt mit Schema und Authority der Anfrage übereinstimmen. Diese lokale
Demo bietet keine Authentifizierung. Füge HTTPS und Autorisierung hinzu und konfiguriere
`AllowedHosts` für den Hostnamen deiner Bereitstellung, bevor du den Server extern zugänglich machst.

## -3- Beispiel testen

Öffne ein separates Terminal, bevor du die folgenden Schritte ausführst, um (sicherzustellen, dass der Server weiterhin läuft).

Öffne bei laufendem Server in einem Terminal ein weiteres Terminal und führe den folgenden Befehl aus:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Dadurch sollte ein Webserver mit einer visuellen Oberfläche gestartet werden, über die du das Beispiel testen kannst.

> Wähle **Streamable HTTP** als Transporttyp und setze die URL auf `http://127.0.0.1:3001/mcp`.

Sobald der Server verbunden ist: 

- versuche, die Tools aufzulisten, und führe `add_numbers`mit den Argumenten 2 und 4 aus. Das Ergebnis sollte 6 sein.

> [!NOTE]
> Die C# Methode wird aufgerufen `AddNumbers`; das MCP C# SDK veröffentlicht sie in snake_case als `add_numbers`.

### Im CLI-Modus testen

Du kannst das Programm direkt im CLI-Modus starten, indem du den folgenden Befehl ausführst:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Die Liste sollte `add_numbers` mit ganzzahligen Eingaben `a` und `b`enthalten. Vollständige
Antworten enthalten außerdem `resultType`, `ttlMs`, sowie `cacheScope`.

Um ein Tool aufzurufen, gib Folgendes ein:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Das Tool-Ergebnis sollte Folgendes enthalten: `3`.

> [!TIP]
> Weitere Informationen zum [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatisierter Protokolltest

Folge in einem vollständigen Repository-Klon [den .NET-Testanweisungen](../../../tests/dotnet/README.md). Die Testsuite überprüft das Entdecken und Auflisten von Tools, `add_numbers`Fehler bei nicht unterstützten Versionen, HTTP-Metadatenheader, das Fehlen von Protokollsitzungen sowie die Zurückweisung nicht vertrauenswürdiger Ursprünge, nicht aufgeführter Hosts und eigenständiger GET-Streams.

Falls deine npm-Registry die angeheftete Inspector-Version nicht enthält, erklären die verlinkten
Testanweisungen, wie du ihn aus dem Quellcode erstellst. Behalte
`--protocol-era modern` bei, um den veralteten Standardwert der CLI zu vermeiden.

## Fehlerbehebung

Wenn Inspector keine Verbindung herstellen kann, prüfe, ob der Server auf Port 3001 läuft und
ob du Streamable HTTP mit dem oben gezeigten Endpunkt ausgewählt hast.

## Teste dein Verständnis

Authentifiziert diese Loopback-Demo die Aufrufer? Nein. Füge geeignete Autorisierung
und Bereitstellungskontrollen hinzu, bevor du sie extern zugänglich machst.

## Zusammenfassung

Der lokale Server verarbeitet Rechner-Tool-Aufrufe über Streamable HTTP.

## Wie geht es weiter?

Fahre fort mit [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->