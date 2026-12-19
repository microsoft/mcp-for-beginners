# JavaScript-Rechnerbeispiel

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieser Rechner verwendet das modulare SDK 2.4.0 und modernes Stdio pro Anfrage. Startmeldungen
werden an stderr ausgegeben; stdout ist für MCP-JSON-RPC-Nachrichten reserviert. Verwenden Sie
Node.js 26.14.0 LTS.

Dieses optionale Beispiel ergänzt [Ihren ersten Server](../../01-first-server/README.md).
Es stellt einem lokalen MCP-Client Rechenwerkzeuge bereit, ohne einen KI-Dienst oder API-Schlüssel.

## Das lernen Sie

Führen Sie einen lokalen Rechner aus und testen Sie ihn. Er stellt Rechenwerkzeuge über Stdio bereit.

## Voraussetzungen

Sehen Sie sich die obige Lektion zum ersten Server an und verwenden Sie Node.js 26.14.0 LTS.
Stdio steht für Standardeingabe und -ausgabe; der Server empfängt Anfragen von einem
lokalen Client über diese Datenströme.

Hier ist die Implementierung des Rechners in [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Installation

Führen Sie im Verzeichnis `03-GettingStarted/samples/javascript`Folgendes aus:

```bash
npm install
```

## Ausführen

```bash
npm start
```

Der Server wartet auf MCP-Nachrichten über die Standardeingabe; er ist kein Webserver.
Drücken Sie Strg+C, um ihn zu beenden. Ein kompatibler MCP-Host muss ihn als Unterprozess starten.

## Testen

Führen Sie den lokalen Stdio-Rauchtest aus. Er startet den Server, listet alle Rechnerwerkzeuge auf, ruft sie auf und prüft die Division durch null:
Der Test prüft die Erkennung, die vier Rechenoperationen und einen Division-durch-null-Fehler. Wenn Abhängigkeiten fehlen, führen Sie den Installationsschritt in diesem Verzeichnis aus;

```bash
npm test
```

Der Test prüft die Erkennung, die vier Rechenoperationen und einen Fehler bei Division durch null.
Wenn Abhängigkeiten fehlen, führen Sie den Installationsschritt in diesem Verzeichnis aus;
wenn der Server nicht startet, prüfen Sie, ob Node.js 26.14.0 ausgewählt ist.

## Prüfen Sie Ihr Verständnis

Warum öffnet `npm start` keine Webseite? Dieser Server wartet auf MCP-Nachrichten, die ein Client über Stdio sendet.
über Stdio von einem Client.

## Zusammenfassung

Der Rechner stellt einem lokalen Stdio-Client Rechenwerkzeuge bereit.

## Wie geht es weiter?

Fahren Sie fort mit [Ihrem ersten Client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->