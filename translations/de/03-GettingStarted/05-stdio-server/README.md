# MCP-Server mit stdio-Transport

Diese Lektion behandelt [die MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne Einrichtung.
**Voraussetzung:** [Ihr erster Server](../01-first-server/README.md).

**Lernpfad:** [Zurück: VS Code](../04-vscode/README.md) |
[Weiter: Streamable HTTP](../06-http-streaming/README.md).

Verwenden Sie **stdio** wenn ein Client einen lokalen Serverprozess startet. Verwenden Sie
**Streamable HTTP** für einen separat gehosteten Server mit Authentifizierung
und HTTP-Sicherheitskontrollen. Keiner der beiden Transporte ist grundsätzlich sicherer
oder schneller; entscheiden Sie anhand Ihrer Bereitstellungsgrenzen.

Der stdio-Transport überträgt MCP-Nachrichten über die Standardeingabe und
Standardausgabe des Kindprozesses. Der veraltete HTTP+SSE-Transport ist eingestellt; das bedeutet nicht, dass
SSE-Antworten innerhalb von Streamable HTTP ebenfalls eingestellt sind.

## Übersicht

In dieser Lektion geht es darum, wie MCP-Server mit dem stdio-Transport erstellt und verwendet werden.

## Lernziele

Am Ende dieser Lektion können Sie:

- einen MCP-Server mit dem stdio-Transport erstellen.
- einen MCP-Server mit dem Inspector debuggen.
- einen MCP-Server mit Visual Studio Code verwenden.
- stdio für einen lokal vom Client verwalteten Prozess und HTTP für einen gehosteten Server auswählen.


## stdio-Transport – Funktionsweise

Der stdio-Transport ist einer der beiden Standardtransporte in der MCP-Spezifikation
`2026-07-28`. So funktioniert er:

- **Einfache Kommunikation**: Der Server liest JSON-RPC-Nachrichten aus der Standardeingabe (`stdin`) und sendet Nachrichten an die Standardausgabe (`stdout`).
- **Prozessbasiert**: Der Client startet den MCP-Server als Unterprozess.
- **Nachrichtenformat**: Nachrichten sind einzelne JSON-RPC-Anfragen, -Benachrichtigungen oder -Antworten, die durch Zeilenumbrüche getrennt sind.
- **Protokollierung**: Der Server KANN UTF-8-Zeichenfolgen an die Standardfehlerausgabe schreiben (`stderr`) um sie zu Protokollierungszwecken zu verwenden.

### Wichtige Anforderungen:
- Nachrichten MÜSSEN durch Zeilenumbrüche getrennt sein und DÜRFEN KEINE eingebetteten Zeilenumbrüche enthalten
- Der Server DARF nichts in die `stdout` schreiben, was keine gültige MCP-Nachricht ist
- Der Client DARF nichts an die `stdin` des Servers schreiben, was keine gültige MCP-Nachricht ist

### TypeScript

Das [TypeScript-Beispiel](#typescript-stdio-server-example) verwendet den modernen
Bereitstellungseinstiegspunkt statt einer veralteten Handshake-Verbindung.

### Python

Das [Python-Lab](#step-1-create-a-basic-stdio-server) erstellt eine `MCPServer`
(namens `FastMCP` in SDK 1.x), registriert Tools mit Decorators und startet den
stdio-Transport mit `server.run(transport="stdio")`.

### .NET

Dieses Fragment konfiguriert den Transport; das vollständige Beispiel unten
definiert außerdem die `Tools` Klasse.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

Im Gegensatz zu Servern, die den veralteten HTTP+SSE-Transport verwenden, gilt für stdio-Server:

- Sie benötigen keine Webservereinrichtung oder HTTP-Endpunkte
- Sie werden vom Client als Unterprozesse gestartet
- Sie kommunizieren über stdin/und stdout
- Sie sind einfacher zu implementieren und zu debuggen

## Übung: Erstellen eines stdio-Servers

Für die Erstellung unseres Servers müssen wir zwei Dinge beachten:

- Der Client startet den Server als Unterprozess und kommuniziert über stdin/und stdout mit ihm. Daher werden weder ein Webserver noch HTTP-Endpunkte benötigt.
- stdout ist für JSON-RPC-Nachrichten reserviert; daher müssen alle Protokollmeldungen an stderr ausgegeben werden.

## Lab: Einen einfachen MCP-stdio-Server erstellen

Erstellen Sie in diesem Lab einen lokalen stdio-Server mit Tools, die ein MCP-Client aufrufen kann.

### Voraussetzungen

- Python 3.10 oder höher
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Grundlegendes Verständnis asynchroner Programmierung

## Wichtige Unterschiede zum veralteten SSE-Ansatz

Hier bezeichnet der veraltete Ansatz den älteren HTTP+SSE-Transport, nicht das
SSE-Antwortformat, das von Streamable HTTP verwendet wird.

**stdio-Transport (Aktueller Standard):**

- Einfaches Unterprozessmodell – der Client startet den Server als Kindprozess
- Kommunikation über stdin/und stdout mit JSON-RPC-Nachrichten
- Keine Einrichtung eines HTTP-Servers erforderlich
- Kein Netzwerk-Listener für den lokalen Serverprozess
- Einfacheres Debugging und Entwickeln

**HTTP+SSE-Transport** (veraltet seit
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Erforderlicher HTTP-Server mit SSE-Endpunkten
- Komplexere Einrichtung mit Webserverinfrastruktur
- Zusätzliche Sicherheitsaspekte für HTTP-Endpunkte
- Für webbasierte Szenarien inzwischen durch Streamable HTTP ersetzt

### Einen Server mit stdio-Transport erstellen

Für die Erstellung unseres stdio-Servers müssen wir:

1. **die erforderlichen Bibliotheken importieren** – Wir benötigen die MCP-Serverkomponenten und den stdio-Transport
2. **eine Serverinstanz erstellen** – Den Server mit seinen Funktionen definieren
3. **Tools definieren** – Die bereitzustellenden Funktionen hinzufügen
4. **den Transport einrichten** – Die stdio-Kommunikation konfigurieren
5. **den Server ausführen** – Den Server starten und Nachrichten verarbeiten

Gehen wir Schritt für Schritt vor:

### Schritt 1: Einen einfachen stdio-Server erstellen

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Schritt 2: Weitere Tools hinzufügen

Fügen Sie diese Funktionen zu `server.py` hinzu, vor dem `if __name__ == "__main__"`
Block. Andernfalls wird der Server gestartet, bevor sie registriert sind.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Schritt 3: Den Server ausführen

Speichern Sie den Code unter `server.py` und führen Sie ihn über die Befehlszeile aus:

```bash
python server.py
```

Der Server wird gestartet und wartet auf Eingaben über stdin. Er kommuniziert über den stdio-Transport mit JSON-RPC-Nachrichten.

### Schritt 4: Mit dem Inspector testen

Sie können Ihren Server mit dem MCP Inspector testen:

1. Inspector starten: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Wählen Sie die **moderne** Protokollära aus und verbinden Sie sich mit Ihrem Server
3. Testen Sie die erstellten Tools

## Ihren stdio-Server debuggen

### Den MCP Inspector verwenden

Der MCP Inspector ist ein nützliches Tool zum Debuggen und Testen von MCP-Servern. So verwenden Sie ihn mit Ihrem stdio-Server:

1. **Den Inspector ausführen**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Den modernen Protokollmodus auswählen und eine Verbindung herstellen**, und anschließend Ihren Server testen:
   - Serverfunktionen anzeigen
   - Tools mit verschiedenen Parametern testen
   - JSON-RPC-Nachrichten überwachen
   - Verbindungsprobleme debuggen

Falls Ihre npm-Registry Inspector 2.18.0 nicht bereitstellt, finden Sie hier die
[Alternative zum Erstellen aus dem CLI-Quellcode](../13-mcp-inspector/README.md#installation).

### VS Code verwenden

Der Inspector startet seinen eigenen Serverprozess. Ein separater Debug-Start in VS Code
startet einen anderen Prozess, sodass dessen Haltepunkte den Server des Inspectors
nicht erfassen. Verwenden Sie stderr-Protokollmeldungen oder hängen Sie einen Debugger an den vom
Client gestarteten Prozess an.

### Häufige Tipps zum Debuggen

- Verwenden Sie `stderr` zur Protokollierung – schreiben Sie niemals in `stdout` , da diese für MCP-Nachrichten reserviert ist
- Stellen Sie sicher, dass alle JSON-RPC-Nachrichten durch Zeilenumbrüche getrennt sind
- Testen Sie zuerst einfache Tools, bevor Sie komplexe Funktionen hinzufügen
- Prüfen Sie die Nachrichtenformate mit dem Inspector

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Ihren stdio-Server mit Claude Desktop verbinden

Nachdem Sie Ihren MCP-stdio-Server erstellt haben, können Sie ihn mit Claude Desktop
als separatem Host verbinden, sofern der MCP-Client die Protokollversion des Servers unterstützt.
Für VS Code mit Copilot folgen Sie stattdessen der
[VS-Code-Lektion](../04-vscode/README.md) .

### Konfiguration

1. **Fügen Sie einen MCP-Servereintrag hinzu** in `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) oder `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Erstellen Sie die Datei, falls sie nicht vorhanden ist, und behalten Sie bestehende Einträge bei.
   Ersetzen Sie den Beispielpfad durch den absoluten Pfad zu Ihrem Server:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Legen Sie `command` auf die Python-Datei der Umgebung fest, in der Sie
   die Abhängigkeiten des Servers installiert haben. Maskieren Sie in Windows-Pfaden Backslashes
   als `\\` in JSON.

2. **Claude neu starten**: Schließen und öffnen Sie Claude erneut, damit die neue Serverkonfiguration geladen wird.

3. **Die Verbindung testen**: Beginnen Sie eine Unterhaltung mit Claude und probieren Sie die Tools Ihres Servers aus:
   - „Kannst du mich mit dem Begrüßungstool begrüßen?“
   - „Berechne die Summe von 15 und 27“
   - „Welche Informationen gibt es zum Server?“

### Beispiel für einen TypeScript-stdio-Server

Die eingecheckte [TypeScript-Lösung](solution/typescript/README.md) implementiert diese vier Tools. Der vollständige Einstiegspunkt lautet:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Beispiel für einen .NET-stdio-Server

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Zusammenfassung

In dieser aktualisierten Lektion haben Sie gelernt:

- lokale MCP-Server mit dem aktuellen **stdio-Transport zu erstellen**
- den veralteten HTTP+SSE-Transport von stdio und Streamable HTTP zu unterscheiden
- Tools zu erstellen, die von MCP-Clients aufgerufen werden können
- Ihren Server mit dem MCP Inspector zu debuggen
- Ihren stdio-Server in VS Code und Claude zu integrieren

stdio vermeidet es, für einen lokalen Kindprozess einen HTTP-Listener zu öffnen. Es
ersetzt weder Autorisierung und sichere Toolgestaltung noch den modernen HTTP-Transport für
Remote-Bereitstellungen.


## Übung: Ihren stdio-Server testen

Nachdem Sie Ihren stdio-Server erstellt haben, testen wir ihn, um sicherzustellen, dass er korrekt funktioniert.

### Voraussetzungen

1. Node.js und npm müssen für Inspector 2.18.0 verfügbar sein.
2. Speichern Sie Ihren Servercode unter `server.py`.

### Mit dem Inspector testen

1. **Starten Sie den Inspector mit Ihrem Server**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Öffnen Sie die Weboberfläche**, wählen Sie den modernen Protokollmodus und stellen Sie eine Verbindung her.

3. **Die Tools testen**: 
   - Probieren Sie das Tool `get_greeting` mit verschiedenen Namen aus
   - Testen Sie das Tool `calculate_sum` mit verschiedenen Zahlen
   - Rufen Sie das Tool `get_server_info` auf, um die Servermetadaten anzuzeigen

4. **Die Kommunikation überwachen**: Der Inspector zeigt die zwischen Client und Server ausgetauschten JSON-RPC-Nachrichten an.

### Das sollten Sie sehen

Wenn Ihr Server korrekt startet, sollten Sie Folgendes sehen:
- Im Inspector aufgeführte Serverfunktionen
- Zum Testen verfügbare Tools
- Erfolgreicher Austausch von JSON-RPC-Nachrichten
- In der Oberfläche angezeigte Toolantworten

### Häufige Probleme und Lösungen

**Server startet nicht:**
- Prüfen Sie, ob alle Abhängigkeiten installiert sind: `pip install "mcp[cli]>=2.3.0,<3"`
- Überprüfen Sie die Python-Syntax und Einrückung
- Achten Sie auf Fehlermeldungen in der Konsole

**Tools werden nicht angezeigt:**
- Stellen Sie sicher, dass die `@server.tool()` Decorators vorhanden sind
- Prüfen Sie, ob die Toolfunktionen vor `main()`
- definiert sind

**Verbindungsprobleme:**
- Stellen Sie sicher, dass der Server den stdio-Transport korrekt verwendet
- Prüfen Sie, ob andere Prozesse die Kommunikation stören
- Überprüfen Sie die Syntax des Inspector-Befehls

## Aufgabe

Fügen Sie Ihrem Server ein lokales Tool hinzu und testen Sie es mit mehreren Eingaben. Wenn Sie
eine externe API aufrufen möchten, senden Sie keine vertraulichen Daten und behandeln Sie ihre
Antwort als nicht vertrauenswürdig.
## Lösung

[Lösung](./solution/README.md) Hier finden Sie eine mögliche Lösung mit funktionsfähigem Code.

## Wichtigste Erkenntnisse

Die wichtigsten Erkenntnisse aus diesem Kapitel sind:

- Der stdio-Transport ist der empfohlene Mechanismus für lokale MCP-Server.
- Der stdio-Transport ermöglicht eine nahtlose Kommunikation zwischen MCP-Servern und -Clients über Standardeingabe- und Standardausgabeströme.
- Sie können sowohl den Inspector als auch Visual Studio Code direkt zum Verwenden von stdio-Servern nutzen, wodurch Debugging und Integration unkompliziert sind.

## Überprüfen Sie Ihr Verständnis

Wohin sollte ein stdio-Server Diagnoseprotokolle schreiben? Verwenden Sie stderr; stdout überträgt
MCP-Nachrichten an den Client.

## Beispiele 

- [Java-Taschenrechner](../samples/java/calculator/README.md)
- [.NET-Taschenrechner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-Taschenrechner](../samples/javascript/README.md)
- [TypeScript-Taschenrechner](../samples/typescript/README.md)
- [Python-Taschenrechner](../../../../03-GettingStarted/samples/python) 

## Wie geht es weiter?

Nachdem Sie gelernt haben, MCP-Server mit dem stdio-Transport zu erstellen, können Sie sich mit weiterführenden Themen beschäftigen:

- **Weiter**: [HTTP-Streaming mit MCP (Streamable HTTP)](../06-http-streaming/README.md) – Lernen Sie den anderen unterstützten Transportmechanismus für Remote-Server kennen
- **Fortgeschritten**: [Bewährte Sicherheitspraktiken für MCP](../../02-Security/README.md) – Implementieren Sie Sicherheit in Ihren MCP-Servern
- **Produktion**: [Bereitstellungsstrategien](../09-deployment/README.md) – Stellen Sie Ihre Server für den Produktiveinsatz bereit

## Weitere Ressourcen

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuelle Spezifikation
- [MCP-SDK-Dokumentation](https://github.com/modelcontextprotocol) – SDK-Referenzen für alle Sprachen
- [Community-Beispiele](../../06-CommunityContributions/README.md) – Weitere Serverbeispiele aus der Community

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->