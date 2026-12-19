# TypeScript-Rechnerbeispiel

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Das lernst du

Einen lokalen Rechner ausführen und testen, der arithmetische Werkzeuge über stdio bereitstellt.

## Voraussetzungen

Dieser Rechner verwendet das modulare SDK 2.4.0 und modernes stdio pro Anfrage. Startmeldungen
gehen an stderr; stdout ist MCP-JSON-RPC-Nachrichten vorbehalten. Verwende
Node.js 26.14.0 LTS.

Dieses optionale Beispiel ergänzt [deinen ersten Server](../../01-first-server/README.md).
Es stellt einem lokalen MCP-Client arithmetische Werkzeuge zur Verfügung – ganz ohne KI-Dienst oder API-Schlüssel.
Stdio steht für Standardeingabe und -ausgabe; der Server empfängt Anfragen von einem
lokalen Client über diese Datenströme.

Hier ist die Implementierung des Rechners in [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

Führe im Verzeichnis `03-GettingStarted/samples/typescript`folgenden Befehl aus:

```bash
npm install
```

## Ausführen

```bash
npm start
```

Der Server wartet auf MCP-Nachrichten über die Standardeingabe; er ist kein Webserver.
Drücke Strg+C, um ihn anzuhalten. Ein kompatibler MCP-Host muss ihn als Unterprozess starten.

## Erstellen und testen

Erstelle das Programm, ohne einen dauerhaft laufenden Server zu starten:

```bash
npm run build
```

Führe den lokalen Stdio-Rauchtest aus. Dabei wird das Beispiel erstellt, jedes
Rechnerwerkzeug aufgelistet und aufgerufen sowie die Division durch null geprüft:

```bash
npm test
```

Der Test überprüft die Erkennung, die vier arithmetischen Operationen und einen Fehler bei Division durch null.
Falls Abhängigkeiten fehlen, führe in diesem Verzeichnis den Installationsschritt aus;
falls der Build fehlschlägt, überprüfe, ob Node.js 26.14.0 ausgewählt ist.

## Überprüfe dein Verständnis

Warum öffnet `npm start` keine Webseite? Dieser Server wartet auf MCP-Nachrichten
über stdio von einem Client.

## Zusammenfassung

Dieser optionale Rechner stellt einem lokalen Stdio-Client arithmetische Werkzeuge zur Verfügung.

## Wie geht es weiter?

Fahre fort mit [deinem ersten Client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->