# Avancerad serveranvändning

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Avancerad; valfri. **Uppskattad tidsåtgång:** 60–120 minuter, exklusive
konfigurering. **Förkunskaper:** Bygg och testa en server i
[den grundläggande lärvägen](../README.md#your-learning-path).

**Valfri väg:** Från [lärvägen](../README.md#your-learning-path);
återvänd sedan till den eller utforska
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Vad du kommer att lära dig

Jämför registrering på hög nivå med lågnivåhanterare och validera verktygs
argument med Pydantic eller Zod.

Kodfragmenten nedan visar enskilda delar av implementeringen.
Välj guiden för
[Python eller TypeScript](./code/README.md).

I MCP SDK finns två olika typer av servrar: den vanliga servern och lågnivåservern. Vanligtvis använder du den vanliga servern för att lägga till funktioner. I vissa fall vill du dock förlita dig på lågnivåservern, till exempel när du behöver:

- Bättre arkitektur. Det går att skapa en ren arkitektur med både den vanliga servern och en lågnivåserver, men man kan hävda att det är lite enklare med en lågnivåserver.
- Protokollkontroll. En lågnivåserver exponerar typade begärandehanterare
  direkt. För modell-anrop som ägs av klienten använder du
  [LLM-klienter för direktleverantörer](../03-llm-client/README.md), inte föråldrade
  Sampling. För okänslig användarinmatning använder du
  [MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Vanlig server jämfört med lågnivåserver

Så här ser det ut att skapa en MCP-server med den vanliga servern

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

Poängen är att du uttryckligen lägger till varje verktyg, resurs eller prompt som du vill att servern ska ha. Det är inget fel med det.  

### Lågnivåservermetoden

Med lågnivåmetoden hanterar du protokollmetoder direkt. För
verktygen i det här exemplet definierar du två hanterare:

- Lista alla verktyg. En funktion ansvarar för alla försök att lista verktyg.
- Hantera anrop till alla verktyg. Även här hanterar bara en funktion anrop till ett verktyg

Det låter som om det kanske innebär mindre arbete, eller hur? I stället för att registrera ett verktyg behöver jag alltså bara se till att det listas när jag listar alla verktyg och anropas när en begäran om att anropa ett verktyg kommer in. 

Låt oss se hur koden ser ut nu:

**Python:** I SDK 2.x (`mcp>=2.3.0,<3`)skickar du asynkrona hanterare till
`Server` konstruktorn. Varje hanterare får en begärandekontext och typade parametrar
och returnerar ett fullständigt resultatobjekt. Övningen visar
[listhanteraren](#-3--handle-tool-listing).

Den [TypeScript-listhanteraren](#-3--handle-tool-listing) finns i samma
övning.

Dessa hanterare returnerar verktygsdefinitioner. Varje verktyg har ett namn och ett indataschema;
Python-övningen innehåller också en beskrivning. Definitionerna kan
ligga i en separat mapp, till exempel:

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

Utmärkt, vi kan alltså skapa en ganska ren arkitektur.

Hur är det med att anropa verktyg, är det samma idé då – en hanterare som anropar ett verktyg, oavsett vilket? Ja, precis, här är koden för det:

**Python:** Se [anropshanteraren](#-4--handle-calling-a-tool) i övningen.
Den väljer det namngivna verktyget, validerar dess argument och returnerar ett verktygsresultat.

TypeScript [TypeScript-exemplet](#-3--handle-tool-listing) innehåller båda hanterarna: det
hittar det namngivna verktyget, validerar argumenten och anropar dess återanrop.

## Förbättra metoden med validering

Verktygshanterarna måste också validera argumenten de tar emot. I det här exemplet använder Python
Pydantic och TypeScript använder Zod. Tanken är att:

- Flytta logiken för att skapa en funktion (för verktyg, resurs eller prompt) till dess dedikerade mapp.
- Lägga till ett sätt att validera en inkommande begäran, till exempel en begäran om att anropa ett verktyg.

### Skapa en funktion

Funktioner har olika obligatoriska fält. Övningen för [verktyget](#-2--creating-a-tool)
definierar ett `add` verktyg och dess indataschema. Python-hanteraren validerar dess
argument med Pydantic; ett valideringsfel rapporteras till klienten av
anropshanteraren.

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

TypeScript- [anropshanteraren](#-3--handle-tool-listing) tolkar inkommande
argument med verktygets Zod-schema innan dess återanrop anropas. Detta
separerar validering och verktygslogik från serverns begärandehanterare.

## Övning: Skapa en lågnivåserver

I den här övningen ska vi göra följande:

1. Skapa en lågnivåserver som hanterar listning av verktyg och anrop av verktyg.
1. Implementera en arkitektur som du kan bygga vidare på.
1. Lägga till validering för att säkerställa att verktygsanropen valideras korrekt.

### -1- Skapa en arkitektur

Det första vi behöver ta itu med är en arkitektur som hjälper oss att skala när vi lägger till fler funktioner. Så här ser den ut:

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

Nu har vi satt upp en arkitektur som gör det enkelt att lägga till nya verktyg i en verktygsmapp. Följ gärna samma mönster för att lägga till undermappar för resurser och promptar.

### -2- Skapa ett verktyg

Låt oss se hur man skapar ett verktyg. Först måste det skapas i dess *verktygs* undermapp, så här:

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

Ordboken `add` innehåller namnet, beskrivningen, indataschemat och hanteraren.

Det finns också *schema.py* som används för att definiera indataschemat för vårt verktyg:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Vi måste också fylla i *__init__.py* så att verktygsmappen behandlas som en modul. Dessutom måste vi exponera modulerna i den, så här:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Vi kan fortsätta lägga till i den här filen när vi lägger till fler verktyg.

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

Här skapar vi en ordbok som består av följande egenskaper:

- name, verktygets namn.
- rawSchema, Zod-schemat som används för att validera inkommande begäranden om att anropa det här verktyget.
- inputSchema, JSON-schemat som visas för klienter när de listar verktyg.
- callback, används för att anropa verktyget.

Filen `schema.ts` definierar indataschemat:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Filen `index.ts` samlar verktygen för servern:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Bra, låt oss gå vidare och hantera listningen av verktygen.

### -3- Hantera verktygslistning

För att hantera listningen av verktygen behöver vi sedan konfigurera en begärandehanterare. Här är vad vi behöver lägga till i serverfilen:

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

Här implementerar vi funktionen `handle_list_tools` och skickar den senare till servern som `on_list_tools=handle_list_tools`. I den här funktionen behöver vi skapa en lista över verktyg. Observera att varje verktyg behöver ha ett namn, en beskrivning och ett indataschema (`input_schema` i Python, `inputSchema` på tråden). `convert_to_json` omvandlar Pydantic-modellen till ett JSON-schema. Se [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) för implementeringen.   

**TypeScript**

Använd `setRequestHandler` med metodsträngen `"tools/list"` för att installera listhanteraren:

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

Bra, nu har vi löst delen med att lista verktyg. Låt oss se hur vi kan anropa verktyg härnäst.

### -4- Hantera anrop av ett verktyg

För att anropa ett verktyg behöver vi konfigurera ytterligare en begärandehanterare, den här gången med fokus på att hantera en begäran som anger vilken funktion som ska anropas och med vilka argument.

**Python**

Låt oss implementera en funktion som `handle_call_tool` och skicka den till servern som `on_call_tool=handle_call_tool`. I den funktionen behöver vi ta fram verktygsnamnet och dess argument samt säkerställa att argumenten är giltiga för det aktuella verktyget. Vi kan validera argumenten i den här funktionen eller längre ned i det faktiska verktyget.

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

Så här fungerar det:

- Verktygsnamnet och dess argument kommer från begärans parametrar, `params.name` och `params.arguments`.

- Verktyget anropas med `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Valideringen av argumenten sker i `handler` egenskapen som pekar på en funktion. Om valideringen misslyckas utlöses ett undantag. 

Där har vi nu en fullständig förståelse för hur man listar och anropar verktyg med en lågnivåserver.

Se [det fullständiga exemplet](./code/README.md) här

## Uppgift

Lägg till ett verktyg i verktygsmappen och dess index. För resurser eller promptar
lägger du också till motsvarande hanterare och registreringar.

Använd [de fullständiga exemplen](./code/README.md) som utgångspunkt.

## Sammanfattning

I det här kapitlet såg vi hur lågnivåservermetoden fungerar och hur den kan hjälpa oss att skapa en bra arkitektur som vi kan bygga vidare på. Vi diskuterade också validering och visade hur du kan använda valideringsbibliotek för att skapa scheman för indatavalidering.

## Kontrollera dina kunskaper

Varför validera argument i en lågnivåhanterare? En anropare kan skicka ogiltiga data;
hanteraren måste avvisa dem i stället för att anta att de motsvarar det annonserade schemat.

## Nästa steg

Återgå till [lärvägen](../README.md#your-learning-path) eller utforska
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->