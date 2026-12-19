# MCP-stdio-Server – .NET-Lösung

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) und dem offiziellen C# SDK 2.4.1.

## Übersicht

Diese Lösung kommuniziert über die Standardeingabe und -ausgabe, statt einen HTTP-Listener zu öffnen. Das SDK implementiert die Erkennung, Versions- und Fähigkeitsmetadaten pro Anfrage sowie `resultType` Felder.

## Das lernst du

Einen stdio-Server starten und seine vier Tools untersuchen.

## Voraussetzungen

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (Laufzeit 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) für Inspector 2.18.0
- Grundlegende Kenntnisse der .NET-Abhängigkeitsinjektion
- Sieh dir die [stdio-Lektion](../../README.md).

## Einrichtung

Führe diese Befehle in diesem Verzeichnis aus.

### Schritt 1: Abhängigkeiten wiederherstellen

```bash
dotnet restore
```

### Schritt 2: Projekt erstellen

```bash
dotnet build
```

## Server starten

Der stdio-Server läuft anders als der alte HTTP-basierte Server. Statt einen Webserver zu starten, kommuniziert er über stdin/und stdout:

```bash
dotnet run
```

**Wichtig**: Der Server scheint hängen zu bleiben – das ist normal! Er wartet auf JSON-RPC-Nachrichten von stdin.
Der Server schreibt übergebene Namen und Zahlen nach stderr. Verwende nicht sensible
Beispiele und überprüfe die Protokolle, bevor du sie weitergibst.

## Server testen

Für automatisierte Tests befolge die [.NET-Testanweisungen](../../../tests/dotnet/README.md) aus einem vollständigen Repository-Klon. Sie legen die Protokollversion fest `2026-07-28` und testen die Erkennung sowie alle vier Tools.

### Methode 1: Mit dem MCP Inspector (Empfohlen)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Dadurch wird Folgendes ermöglicht:
1. Deinen Server als Unterprozess starten
2. Eine Weboberfläche zum Testen öffnen
3. Alle Server-Tools interaktiv testen

### Methode 2: Direkte Tests über die Befehlszeile

Die Tools auflisten, ohne die interaktive Benutzeroberfläche zu öffnen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Falls deine npm-Registry die angeheftete Inspector-Version nicht enthält, erklären die
[.NET-Testanweisungen](../../../tests/dotnet/README.md) wie du ihn
aus dem Quellcode erstellst. Achte darauf, `--protocol-era modern` zu verwenden, um den alten Standardwert der CLI zu vermeiden.
Standard

### Verfügbare Tools

Der Server stellt folgende Tools bereit:

- **add_numbers(a, b)**: Zwei Zahlen addieren
- **multiply_numbers(a, b)**: Zwei Zahlen multiplizieren
- **get_greeting(name)**: Eine personalisierte Begrüßung erstellen
- **get_server_info()**: Informationen über den Server abrufen

Die C# #-Methoden heißen `AddNumbers`, `MultiplyNumbers`und so weiter; das MCP-C# #-SDK veröffentlicht sie in snake_case, verwende also diese Namen, wenn du die Tools aufrufst.

### Mit Claude Desktop testen

Um diesen Server mit Claude Desktop zu verwenden, füge diese Konfiguration zu deiner `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Erstelle zuerst das Projekt und verwende den absoluten Pfad zur kompilierten DLL, da Claude
Desktop den Server nicht aus diesem Ordner startet. So bleibt auch die Build-Ausgabe
außerhalb des stdio-Protokollstreams.

## Projektstruktur

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Transportauswahl

Diese Konsolenanwendung verwendet `Host.CreateApplicationBuilder()` und `WithStdioServerTransport()`. Für einen Netzwerkdienst verwende das separate [Streamable-HTTP-Beispiel](../../../06-http-streaming/solution/dotnet/README.md), das ASP.NET Core und `app.MapMcp()`.

**Hinweis zu veralteten Verfahren:** HTTP+SSE ist veraltet. Streamable HTTP wird weiterhin unterstützt; es ist nicht derselbe Transport wie der veraltete HTTP+SSE-Ansatz.

## Entwicklungsfunktionen

- **Abhängigkeitsinjektion**: Vollständige DI-Unterstützung für Dienste und Protokollierung
- **Strukturierte Protokollierung**: Ordnungsgemäße Protokollierung nach stderr mit `ILogger<T>`
- **Tool-Attribute**: Saubere Tooldefinition mithilfe von `[McpServerTool]` Attributen
- **Asynchrone Unterstützung**: Alle Tools unterstützen asynchrone Vorgänge
- **Fehlerbehandlung**: Robuste Fehlerbehandlung und Protokollierung

## Tipps zur Entwicklung

- Verwende `ILogger` für die Protokollierung (schreibe niemals direkt nach stdout)
- Erstelle das Projekt mit `dotnet build` bevor du testest
- Teste mit dem Inspector zur visuellen Fehlersuche
- Die gesamte Protokollierung erfolgt über stderr: `Program.cs` legt fest `LogToStandardErrorThreshold = LogLevel.Trace` für den Konsolen-Logger, dessen Standardziel stdout ist
- Der Server verarbeitet Signale zum ordnungsgemäßen Herunterfahren

Diese Lösung veranschaulicht den stdio-Transport mit .NET und der aktuellen MCP
Spezifikation.

## Fehlerbehebung

Wenn Inspector den Server nicht starten kann, überprüfe, ob `dotnet build` abgeschlossen wurde und
die kompilierte DLL unter dem oben angegebenen Pfad vorhanden ist.

## Überprüfe dein Verständnis

Warum sollten Serverprotokolle nach stderr geschrieben werden? Stdout überträgt MCP-Nachrichten an den Client.

## Zusammenfassung

Der Server verarbeitet Tool-Aufrufe über stdio, ohne einen HTTP-Port zu öffnen.

## Wie geht es weiter?

Fahre mit [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->