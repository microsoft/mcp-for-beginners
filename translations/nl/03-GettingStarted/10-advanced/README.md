# Geavanceerd servergebruik

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gevorderd; optioneel. **Geschatte duur:** 60–120 minuten, exclusief
de installatie. **Vereiste voorkennis:** Een server bouwen en testen in het
[basistrajact](../README.md#your-learning-path).

**Optioneel traject:** Volg [het leertraject](../README.md#your-learning-path);
en keer daarna hiernaar terug of verken
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Wat je leert

Vergelijk registratie op hoog niveau met handlers op laag niveau en valideer toolargumenten
met Pydantic of Zod.

De codefragmenten hieronder illustreren afzonderlijke onderdelen van de implementatie.
Kies voor volledige installatie-instructies en uitvoerbare voorbeelden de
[Python- of TypeScript-handleiding](./code/README.md).

De MCP SDK biedt twee verschillende typen servers: de gewone server en de server op laag niveau. Normaal gesproken gebruik je de gewone server om er functies aan toe te voegen. In sommige gevallen wil je echter vertrouwen op de server op laag niveau, bijvoorbeeld voor:

- Een betere architectuur. Je kunt een heldere architectuur maken met zowel de gewone server als een server op laag niveau, maar je kunt stellen dat dit met een server op laag niveau iets eenvoudiger is.
- Protocolcontrole. Een server op laag niveau stelt getypeerde requesthandlers
  rechtstreeks beschikbaar. Gebruik voor modelaanroepen die door de client worden beheerd de
  [LLM-clients van directe providers](../03-llm-client/README.md), niet de verouderde
  Sampling. Gebruik voor niet-gevoelige gebruikersinvoer
  [MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Gewone server versus server op laag niveau

Zo ziet het maken van een MCP-server met de gewone server eruit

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

Het komt erop neer dat je expliciet elke tool, resource of prompt toevoegt die de server moet hebben. Daar is niets mis mee.  

### Aanpak met een server op laag niveau

Bij de aanpak op laag niveau handel je protocolmethoden rechtstreeks af. Voor de
tools in dit voorbeeld definieer je twee handlers:

- Alle tools weergeven. Eén functie is verantwoordelijk voor alle pogingen om tools weer te geven.
- Alle toolaanroepen afhandelen. Ook hier handelt slechts één functie de aanroepen van een tool af

Dat klinkt alsof het mogelijk minder werk is, toch? Dus in plaats van een tool te registreren, hoef ik er alleen voor te zorgen dat de tool wordt vermeld wanneer ik alle tools weergeef en dat deze wordt aangeroepen wanneer er een request binnenkomt om een tool aan te roepen. 

Laten we eens bekijken hoe de code er nu uitziet:

**Python:** In SDK 2.x (`mcp>=2.3.0,<3`)geef je asynchrone handlers door aan de
`Server` constructor. Elke handler ontvangt een requestcontext en getypeerde parameters
en retourneert een volledig resultaatobject. De oefening laat zien
[de handler voor het weergeven](#-3--handle-tool-listing).

De [TypeScript-handler voor het weergeven](#-3--handle-tool-listing) staat in dezelfde
oefening.

Deze handlers retourneren tooldefinities. Elke tool heeft een naam en een invoer
schema; de Python-oefening bevat ook een beschrijving. Definities kunnen
in een aparte map staan, bijvoorbeeld:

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

Geweldig, onze architectuur kan er dus behoorlijk overzichtelijk uitzien.

Hoe zit het met het aanroepen van tools? Werkt dat volgens hetzelfde idee, met één handler die een willekeurige tool aanroept? Ja, precies. Hier is de code daarvoor:

**Python:** Bekijk [de aanroephandler](#-4--handle-calling-a-tool) in de oefening.
Deze selecteert de tool met de opgegeven naam, valideert de argumenten en retourneert een toolresultaat.

Het [TypeScript-voorbeeld](#-3--handle-tool-listing) bevat beide handlers: het
zoekt de tool met de opgegeven naam, valideert de argumenten en roept de callback aan.

## De aanpak verbeteren met validatie

De toolhandlers moeten ook de argumenten valideren die ze ontvangen. Python gebruikt
in dit voorbeeld Pydantic en TypeScript gebruikt Zod. Het idee is om:

- De logica voor het maken van een functie ((tool, resource of prompt)) naar de bijbehorende map te verplaatsen.
- Een manier toe te voegen om een binnenkomend request te valideren, bijvoorbeeld een request om een tool aan te roepen.

### Een functie maken

Functies hebben verschillende vereiste velden. De [tooloefening](#-2--creating-a-tool)
definieert een `add` tool en het invoerschema ervan. De Python-handler valideert de
argumenten met Pydantic; een validatiefout wordt door de
aanroephandler aan de client gemeld.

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

De [TypeScript-aanroephandler](#-3--handle-tool-listing) parseert binnenkomende
argumenten met het Zod-schema van de tool voordat de callback wordt aangeroepen. Hierdoor
staan validatie en toollogica los van de requesthandlers van de server.

## Oefening: een server op laag niveau maken

In deze oefening gaan we het volgende doen:

1. Een server op laag niveau maken die tools kan weergeven en aanroepen.
1. Een architectuur implementeren waarop je kunt voortbouwen.
1. Validatie toevoegen om ervoor te zorgen dat je toolaanroepen goed worden gevalideerd.

### -1- Een architectuur maken

Het eerste wat we moeten aanpakken, is een architectuur die ons helpt op te schalen wanneer we meer functies toevoegen. Zo ziet die eruit:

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

Nu hebben we een architectuur opgezet waarmee we eenvoudig nieuwe tools aan een map met tools kunnen toevoegen. Je kunt dit patroon gerust volgen om submappen voor resources en prompts toe te voegen.

### -2- Een tool maken

Laten we vervolgens bekijken hoe je een tool maakt. Eerst moet deze worden aangemaakt in de *tool* submap, als volgt:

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

Het `add` woordenboek bevat de naam, beschrijving, het invoerschema en de handler.

Er is ook *schema.py* dat wordt gebruikt om het invoerschema voor onze tool te definiëren:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

We moeten ook *__init__.py* invullen, zodat de map met tools als een module wordt behandeld. Daarnaast moeten we de modules erin beschikbaar maken, als volgt:

```python
from .add import add

tools = {
  add["name"] : add
}
```

We kunnen dit bestand blijven aanvullen wanneer we meer tools toevoegen.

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

Hier maken we een woordenboek met de volgende eigenschappen:

- name: de naam van de tool.
- rawSchema: het Zod-schema dat wordt gebruikt om binnenkomende requests om deze tool aan te roepen te valideren.
- inputSchema: het JSON-schema dat aan clients wordt getoond wanneer ze tools opvragen.
- callback: deze wordt gebruikt om de tool aan te roepen.

Het `schema.ts` bestand definieert het invoerschema:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Het `index.ts` bestand verzamelt de tools voor de server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Mooi, laten we nu verdergaan met het afhandelen van de lijst met tools.

### -3- De lijst met tools afhandelen

Om de lijst met tools af te handelen, moeten we vervolgens een requesthandler instellen. Dit moeten we aan ons serverbestand toevoegen:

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

Hier implementeren we de functie `handle_list_tools` en geven we die later aan de server door als `on_list_tools=handle_list_tools`. In deze functie moeten we een lijst met tools samenstellen. Let erop dat elke tool een naam, beschrijving en invoerschema nodig heeft (`input_schema` in Python, `inputSchema` op de draad). `convert_to_json` zet het Pydantic-model om in een JSON-schema; zie [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) voor de implementatie.   

**TypeScript**

Gebruik `setRequestHandler` met de methode `"tools/list"` om de handler voor het weergeven te installeren:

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

Geweldig, nu hebben we het weergeven van tools geregeld. Laten we bekijken hoe we tools kunnen aanroepen.

### -4- Een toolaanroep afhandelen

Om een tool aan te roepen, moeten we nog een requesthandler instellen. Deze richt zich op het afhandelen van een request dat aangeeft welke functie moet worden aangeroepen en met welke argumenten.

**Python**

Laten we een functie implementeren zoals `handle_call_tool` en deze aan de server doorgeven als `on_call_tool=handle_call_tool`. Binnen die functie moeten we de toolnaam en de argumenten eruit halen en controleren of de argumenten geldig zijn voor de betreffende tool. We kunnen de argumenten in deze functie valideren of verderop, in de tool zelf.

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

Dit gebeurt er:

- De toolnaam en de argumenten komen uit de requestparameters, `params.name` en `params.arguments`.

- De tool wordt aangeroepen met `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. De argumenten worden gevalideerd in de `handler` eigenschap, die naar een functie verwijst. Als de validatie mislukt, wordt een uitzondering gegenereerd. 

Zo, nu begrijpen we volledig hoe we tools kunnen weergeven en aanroepen met een server op laag niveau.

Bekijk het [volledige voorbeeld](./code/README.md) hier

## Opdracht

Voeg een tool toe aan de map met tools en aan de index ervan. Voeg voor resources of prompts
ook de bijbehorende handlers en registraties toe.

Gebruik de [volledige voorbeelden](./code/README.md) als uitgangspunt.

## Samenvatting

In dit hoofdstuk hebben we gezien hoe de aanpak met een server op laag niveau werkt en hoe die ons kan helpen een overzichtelijke architectuur te maken waarop we kunnen voortbouwen. We hebben ook validatie besproken en je hebt gezien hoe je validatiebibliotheken kunt gebruiken om schema's voor invoervalidatie te maken.

## Controleer je begrip

Waarom argumenten valideren in een handler op laag niveau? Een aanroeper kan ongeldige invoer versturen;
de handler moet die afwijzen in plaats van ervan uit te gaan dat de invoer overeenkomt met het aangekondigde schema.

## Wat nu?

Keer terug naar [het leertraject](../README.md#your-learning-path) of verken
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->