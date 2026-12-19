# .NET-Rechnerclient

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Führe einen Client aus, der einen lokalen .NET-Rechenserver startet.

## Das lernst du

Entdecke den Server und rufe sein Additionstool über stdio auf.

## Voraussetzungen

Verwende das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Runtime 10.0.15).
Verwende einen vollständigen Klon des Repositorys und führe die Befehle aus diesem Verzeichnis aus.
Sieh dir die [erste Client-Lektion](../../README.md).

Der Client legt `McpClientOptions.ProtocolVersion` auf `2026-07-28`fest, wodurch ein Rückfall auf einen älteren Handshake verhindert wird. Das SDK erkennt den Server und sendet bei jeder Anfrage Versions- und Metadaten zu den Fähigkeiten.

## -1- Server erstellen

Der Client startet den kompilierten Server aus dem benachbarten
[Server](../server/README.md) Projekt, daher muss es zuerst erstellt werden:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Abhängigkeiten installieren

```bash
dotnet restore
```

## -3- Beispiel ausführen

```bash
dotnet run
```

Der Client listet das `add` Tool auf und meldet `Result: Sum 4`. Serverprotokoll
Meldungen können auch auf stderr erscheinen.

## Automatisierter Test

Befolge in einem vollständigen Klon des Repositorys [die .NET-Testanweisungen](../../../tests/dotnet/README.md). Die Testsuite führt diesen Client aus und prüft `Result: Sum 4` zusätzlich zu den Protokollantworten des Servers.

## Fehlerbehebung

Wenn der Client den Server nicht starten kann, erstelle das benachbarte `server` Projekt wie
oben gezeigt und überprüfe die SDK-Version. Führe den Client anschließend aus diesem Verzeichnis aus.

## Überprüfe dein Verständnis

Warum muss der Server zuerst erstellt werden? Dieser Client startet die kompilierte Serverassembly.

## Zusammenfassung

Der Client startet den Server, erkennt dessen Tool und ruft es auf.

## Wie geht es weiter?

Fahre mit der [LLM-Client-Lektion](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->