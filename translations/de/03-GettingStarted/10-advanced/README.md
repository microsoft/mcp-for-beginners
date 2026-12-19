# Erweiterte Servernutzung

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Fortgeschritten; optional. **Geschätzter Zeitaufwand:** 60–120 Minuten, ohne
Einrichtung. **Voraussetzung:** Einen Server im
[grundlegenden Lernpfad](../README.md#your-learning-path).

**Optionaler Pfad:** Ausgehend vom [Lernpfad](../README.md#your-learning-path);
kehre dann dorthin zurück oder erkunde
[MRTR-Elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Was du lernen wirst

Vergleiche die Registrierung auf hoher Ebene mit Handlern auf niedriger Ebene und validiere Tool-
argumente mit Pydantic oder Zod.

Die folgenden Codefragmente veranschaulichen einzelne Teile der Implementierung.
Vollständige Einrichtung und ausführbare Beispiele findest du in der
[Python- oder TypeScript-Anleitung](./code/README.md).

Im MCP-SDK gibt es zwei verschiedene Arten von Servern: den regulären Server und den Low-Level-Server. Normalerweise würdest du den regulären Server verwenden, um ihn um Funktionen zu erweitern. In manchen Fällen möchtest du jedoch auf den Low-Level-Server zurückgreifen, zum Beispiel wenn du Folgendes brauchst:

- Bessere Architektur. Es ist möglich, mit dem regulären Server und einem Low-Level-Server eine saubere Architektur zu schaffen, aber man kann argumentieren, dass dies mit einem Low-Level-Server etwas einfacher ist.
- Kontrolle über das Protokoll. Ein Low-Level-Server stellt typisierte Request-Handler
  direkt bereit. Für clientseitig ausgelöste Modellaufrufe verwende die
  [LLM-Clients für direkte Anbieteraufrufe](../03-llm-client/README.md), nicht die veraltete
  Abtastung. Für nicht sensible Benutzereingaben verwende die
  [MRTR-Elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Regulärer Server im Vergleich zum Low-Level-Server

So sieht die Erstellung eines MCP-Servers mit dem regulären Server aus

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

Der entscheidende Punkt ist, dass du jedes Tool, jede Ressource und jeden Prompt, die der Server bereitstellen soll, explizit hinzufügst. Daran ist nichts auszusetzen.  

### Low-Level-Server-Ansatz

Beim Low-Level-Ansatz verarbeitest du Protokollmethoden direkt. Für die
Tools in diesem Beispiel definierst du zwei Handler:

- Alle Tools auflisten. Eine Funktion ist für alle Versuche zuständig, die Tools aufzulisten.
- Aufrufe aller Tools verarbeiten. Auch hier gibt es nur eine Funktion, die Aufrufe eines Tools verarbeitet.

Das klingt nach weniger Arbeit, oder? Anstatt also ein Tool zu registrieren, muss ich nur dafür sorgen, dass es beim Auflisten aller Tools aufgeführt und bei einer eingehenden Anfrage zum Aufruf eines Tools aufgerufen wird. 

Sehen wir uns an, wie der Code jetzt aussieht:

**Python:** In SDK 2.x (`mcp>=2.3.0,<3`)übergibst du asynchrone Handler an den
`Server` Konstruktor. Jeder erhält einen Request-Kontext und typisierte Parameter
und gibt ein vollständiges Ergebnisobjekt zurück. Die Übung zeigt
[den Auflistungs-Handler](#-3--handle-tool-listing).

Der [TypeScript-Auflistungs-Handler](#-3--handle-tool-listing) ist in derselben
Übung zu finden.

Diese Handler geben Tooldefinitionen zurück. Jedes Tool hat einen Namen und ein Eingabe-
schema; die Python-Übung enthält außerdem eine Beschreibung. Die Definitionen können
in einem separaten Ordner liegen, zum Beispiel:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Das ist großartig: So lässt sich unsere Architektur sehr übersichtlich gestalten.

Wie sieht es mit dem Aufruf von Tools aus? Ist es dann dasselbe Prinzip – ein Handler, der ein beliebiges Tool aufruft? Ja, genau. Hier ist der Code dafür:

**Python:** Siehe [den Aufruf-Handler](#-4--handle-calling-a-tool) in der Übung.
Er wählt das benannte Tool aus, validiert dessen Argumente und gibt ein Tool-Ergebnis zurück.

Das [TypeScript-Beispiel](#-3--handle-tool-listing) enthält beide Handler: Es
findet das benannte Tool, validiert die Argumente und ruft dessen Callback auf.

## Den Ansatz durch Validierung verbessern

Die Tool-Handler müssen auch die Argumente validieren, die sie erhalten. In diesem Beispiel wird in Python
Pydantic und in TypeScript Zod verwendet. Ziel ist es, Folgendes zu tun:

- Die Logik zum Erstellen einer Funktion (– eines Tools, einer Ressource oder eines Prompts –) in den jeweils dafür vorgesehenen Ordner verschieben.
- Eine Möglichkeit hinzufügen, eingehende Anfragen zu validieren, etwa solche, mit denen ein Tool aufgerufen werden soll.

### Eine Funktion erstellen

Funktionen haben unterschiedliche erforderliche Felder. Die [Tool-Übung](#-2--creating-a-tool)
definiert ein `add` Tool und sein Eingabeschema. Der Python-Handler validiert seine
Argumente mit Pydantic; ein Validierungsfehler wird vom
Aufruf-Handler an den Client gemeldet.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

Der [TypeScript-Aufruf-Handler](#-3--handle-tool-listing) analysiert eingehende
Argumente anhand des Zod-Schemas des Tools, bevor dessen Callback aufgerufen wird. Dadurch
werden Validierung und Tool-Logik von den Request-Handlern des Servers getrennt.

## Übung: Einen Low-Level-Server erstellen

In dieser Übung werden wir Folgendes tun:

1. Einen Low-Level-Server erstellen, der das Auflisten und Aufrufen von Tools verarbeitet.
1. Eine Architektur implementieren, auf der du aufbauen kannst.
1. Validierung hinzufügen, um sicherzustellen, dass deine Tool-Aufrufe korrekt validiert werden.

### -1- Eine Architektur erstellen

Zuerst müssen wir eine Architektur finden, mit der wir skalieren können, wenn wir weitere Funktionen hinzufügen. So sieht sie aus:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Jetzt haben wir eine Architektur eingerichtet, mit der sich neue Tools ganz einfach in einem tools-Ordner hinzufügen lassen. Du kannst diesem Beispiel folgen und Unterverzeichnisse für Ressourcen und Prompts hinzufügen.

### -2- Ein Tool erstellen

Als Nächstes sehen wir uns an, wie ein Tool erstellt wird. Zuerst muss es in seinem *Tool-* Unterverzeichnis angelegt werden, etwa so:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Das `add` Dictionary enthält den Namen, die Beschreibung, das Eingabeschema und den Handler.

Außerdem gibt es *schema.py* zum Definieren des Eingabeschemas unseres Tools:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Außerdem müssen wir *__init__.py* befüllen, damit das Tools-Verzeichnis als Modul behandelt wird. Zusätzlich müssen wir die darin enthaltenen Module wie folgt bereitstellen:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Wir können diese Datei erweitern, wenn wir weitere Tools hinzufügen.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Hier erstellen wir ein Dictionary mit folgenden Eigenschaften:

- name, der Name des Tools.
- rawSchema, das Zod-Schema zur Validierung eingehender Anfragen zum Aufruf dieses Tools.
- inputSchema, das JSON-Schema, das Clients beim Auflisten der Tools angezeigt wird.
- callback, damit wird das Tool aufgerufen.

Die `schema.ts` Datei definiert das Eingabeschema:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Die `index.ts` Datei sammelt die Tools für den Server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Prima, dann kümmern wir uns als Nächstes um das Auflisten unserer Tools.

### -3- Tool-Auflistung verarbeiten

Als Nächstes müssen wir einen Request-Handler einrichten, der das Auflisten unserer Tools verarbeitet. Folgendes müssen wir zu unserer Serverdatei hinzufügen:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Hier implementieren wir die Funktion `handle_list_tools` und übergeben sie später als `on_list_tools=handle_list_tools`. In dieser Funktion müssen wir eine Liste von Tools erstellen. Beachte, dass jedes Tool einen Namen, eine Beschreibung und ein Eingabeschema haben muss (`input_schema` in Python, `inputSchema` bei der Übertragung). `convert_to_json` wandelt das Pydantic-Modell in ein JSON-Schema um. Die Implementierung findest du in [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Verwende `setRequestHandler` mit der Methoden-Zeichenfolge `"tools/list"` um den Auflistungs-Handler zu installieren:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Prima, damit ist das Auflisten der Tools erledigt. Sehen wir uns nun an, wie wir Tools aufrufen können.

### -4- Einen Tool-Aufruf verarbeiten

Um ein Tool aufzurufen, müssen wir einen weiteren Request-Handler einrichten. Dieser verarbeitet eine Anfrage, in der angegeben ist, welche Funktion mit welchen Argumenten aufgerufen werden soll.

**Python**

Implementieren wir eine Funktion wie `handle_call_tool` und übergeben sie dem Server als `on_call_tool=handle_call_tool`. Innerhalb dieser Funktion müssen wir den Tool-Namen und seine Argumente auslesen und sicherstellen, dass die Argumente für das jeweilige Tool gültig sind. Wir können die Argumente entweder in dieser Funktion oder später im eigentlichen Tool validieren.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Dabei geschieht Folgendes:

- Der Tool-Name und seine Argumente stammen aus den Anfrageparametern, `params.name` und `params.arguments`.

- Das Tool wird mit `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`aufgerufen. Die Validierung der Argumente erfolgt in der `handler` Eigenschaft, die auf eine Funktion verweist. Schlägt die Validierung fehl, wird eine Ausnahme ausgelöst. 

Damit haben wir nun einen vollständigen Überblick darüber, wie Tools mit einem Low-Level-Server aufgelistet und aufgerufen werden.

Sieh dir [das vollständige Beispiel](./code/README.md) hier an

## Aufgabe

Füge dem tools-Verzeichnis ein Tool und dessen Index hinzu. Für Ressourcen oder Prompts
fügst du auch die entsprechenden Handler und Registrierungen hinzu.

Verwende die [vollständigen Beispiele](./code/README.md) als Ausgangspunkt.

## Zusammenfassung

In diesem Kapitel haben wir gesehen, wie der Low-Level-Server-Ansatz funktioniert und wie er uns dabei helfen kann, eine solide Architektur zu schaffen, auf der wir weiter aufbauen können. Außerdem haben wir die Validierung besprochen und gezeigt, wie du mit Validierungsbibliotheken Eingabeschemas erstellen kannst.

## Teste dein Verständnis

Warum sollten Argumente in einem Low-Level-Handler validiert werden? Ein Aufrufer kann ungültige Eingaben senden;
der Handler muss sie zurückweisen, statt davon auszugehen, dass sie dem angekündigten Schema entsprechen.

## Wie geht es weiter?

Kehre zurück zum [Lernpfad](../README.md#your-learning-path) oder erkunde
[MRTR-Elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->