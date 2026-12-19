# Avanceret serverbrug

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Avanceret; valgfrit. **Tidsestimat:** 60–120 minutter, eksklusive
opsætning. **Forudsætning:** Byg og test en server i
[det centrale læringsforløb](../README.md#your-learning-path).

**Valgfrit forløb:** Fra [læringsforløbet](../README.md#your-learning-path);
og vend derefter tilbage til det, eller udforsk
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Det lærer du

Sammenlign registrering på højt niveau med handlere på lavt niveau, og validér værktøjs
argumenter ved hjælp af Pydantic eller Zod.

Kodefragmenterne nedenfor illustrerer de enkelte dele af implementeringen.
Vælg
[Python- eller TypeScript-vejledningen](./code/README.md).

Der er to forskellige typer servere i MCP SDK'et: den almindelige server og lavniveau-serveren. Normalt bruger du den almindelige server til at føje funktioner til den. I nogle tilfælde vil du dog bruge lavniveau-serveren, for eksempel når du ønsker:

- En bedre arkitektur. Det er muligt at skabe en ren arkitektur med både den almindelige server og en lavniveau-server, men man kan argumentere for, at det er lidt nemmere med en lavniveau-server.
- Protokolstyring. En lavniveau-server eksponerer typede request-handlere
  direkte. Til modelkald, der ejes af klienten, skal du bruge
  [LLM-klienter til direkte udbyderadgang](../03-llm-client/README.md), ikke forældede
  Sampling. Til ikke-følsomme brugerinput skal du bruge
  [MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Almindelig server kontra lavniveau-server

Sådan ser oprettelsen af en MCP-server ud med den almindelige server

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

Pointen er, at du eksplicit tilføjer hvert værktøj, hver ressource eller hver prompt, som serveren skal have. Det er der ikke noget galt i.  

### Tilgangen med lavniveau-server

Med lavniveau-tilgangen håndterer du protokolmetoderne direkte. For
værktøjerne i dette eksempel skal du definere to handlere:

- Oplistning af alle værktøjer. Én funktion står for alle forsøg på at opliste værktøjer.
- Håndtering af kald til alle værktøjer. Også her er der kun én funktion, som håndterer kald til et værktøj

Det lyder som potentielt mindre arbejde, ikke? Så i stedet for at registrere et værktøj skal jeg bare sørge for, at værktøjet bliver vist, når jeg oplister alle værktøjer, og at det bliver kaldt, når der kommer en anmodning om at kalde et værktøj. 

Lad os se, hvordan koden nu ser ud:

**Python:** I SDK 2.x (`mcp>=2.3.0,<3`), skal du sende asynkrone handlere til
`Server` konstruktøren. Hver handler modtager en request-kontekst og typede parametre
og returnerer et komplet resultatobjekt. Øvelsen viser
[oplistningshandleren](#-3--handle-tool-listing).

Den [TypeScript-oplistningshandler](#-3--handle-tool-listing) findes i den samme
øvelse.

Disse handlere returnerer værktøjsdefinitioner. Hvert værktøj har et navn og et input
skema; Python-øvelsen indeholder også en beskrivelse. Definitionerne kan
ligge i en separat mappe, for eksempel:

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

Det er glimrende; vores arkitektur kan gøres ret overskuelig.

Hvad så med at kalde værktøjer? Er det så samme idé, altså én handler til at kalde et værktøj, uanset hvilket værktøj? Ja, præcis. Her er koden til det:

**Python:** Se [kaldshandleren](#-4--handle-calling-a-tool) i øvelsen.
Den vælger det navngivne værktøj, validerer dets argumenter og returnerer et værktøjsresultat.

TypeScript- [eksemplet](#-3--handle-tool-listing) indeholder begge handlere: Det
finder det navngivne værktøj, validerer argumenterne og kalder dets tilbagekaldsfunktion.

## Forbedring af tilgangen med validering

Værktøjshandlerne skal også validere de argumenter, de modtager. I dette eksempel bruger Python
Pydantic, og TypeScript bruger Zod. Ideen er at:

- Flytte logikken til at oprette en funktion, (et værktøj, en ressource eller en prompt) til dens egen mappe.
- Tilføje en måde at validere en indgående anmodning på, f.eks. en anmodning om at kalde et værktøj.

### Opret en funktion

Funktioner har forskellige obligatoriske felter. Øvelsen med [værktøjet](#-2--creating-a-tool)
definerer et `add` værktøj og dets inputskema. Python-handleren validerer dets
argumenter med Pydantic; en valideringsfejl rapporteres til klienten af
kaldshandleren.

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

Den [TypeScript-kaldshandler](#-3--handle-tool-listing) parser indgående
argumenter med værktøjets Zod-skema, før den kalder tilbagekaldsfunktionen. Dette
adskiller validering og værktøjslogik fra serverens request-handlere.

## Øvelse: Opret en lavniveau-server

I denne øvelse skal vi gøre følgende:

1. Oprette en lavniveau-server, der håndterer oplistning af værktøjer og kald til værktøjer.
1. Implementere en arkitektur, som du kan bygge videre på.
1. Tilføje validering for at sikre, at dine værktøjskald valideres korrekt.

### -1- Opret en arkitektur

Det første, vi skal tage fat på, er en arkitektur, der hjælper os med at skalere, efterhånden som vi tilføjer flere funktioner. Sådan ser den ud:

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

Nu har vi oprettet en arkitektur, der gør det nemt at tilføje nye værktøjer i en tools-mappe. Du kan følge dette mønster og tilføje undermapper til ressourcer og prompts.

### -2- Opret et værktøj

Lad os se, hvordan man opretter et værktøj. Først skal det oprettes i dets *tool* undermappe på denne måde:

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

Ordbogen `add` indeholder navn, beskrivelse, inputskema og handler.

Der er også *schema.py* som bruges til at definere det inputskema, værktøjet anvender:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Vi skal også udfylde *__init__.py* for at sikre, at tools-mappen behandles som et modul. Derudover skal vi eksponere modulerne i den på denne måde:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Vi kan blive ved med at føje til denne fil, efterhånden som vi tilføjer flere værktøjer.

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

Her opretter vi en ordbog med følgende egenskaber:

- name, værktøjets navn.
- rawSchema, Zod-skemaet, som bruges til at validere indgående anmodninger om at kalde dette værktøj.
- inputSchema, JSON-skemaet, der vises til klienter, når de oplister værktøjer.
- callback, bruges til at kalde værktøjet.

Filen `schema.ts` definerer inputskemaet:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Filen `index.ts` samler serverens værktøjer:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Fint, lad os gå videre og håndtere oplistningen af vores værktøjer.

### -3- Håndter oplistning af værktøjer

Dernæst skal vi konfigurere en request-handler til at håndtere oplistningen af vores værktøjer. Her er det, vi skal føje til serverfilen:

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

Her implementerer vi funktionen `handle_list_tools` og sender den senere til serveren som `on_list_tools=handle_list_tools`. I denne funktion skal vi oprette en liste over værktøjer. Bemærk, at hvert værktøj skal have et navn, en beskrivelse og et inputskema (`input_schema` i Python, `inputSchema` på ledningen). `convert_to_json` konverterer Pydantic-modellen til et JSON-skema. Se [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) for implementeringen.   

**TypeScript**

Brug `setRequestHandler` med metodeteksten `"tools/list"` til at installere oplistningshandleren:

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

Fint, nu har vi løst delen med oplistning af værktøjer. Lad os se på, hvordan vi kan kalde værktøjer.

### -4- Håndter kald til et værktøj

For at kalde et værktøj skal vi konfigurere endnu en request-handler, denne gang med fokus på at håndtere en anmodning, der angiver, hvilken funktion der skal kaldes, og med hvilke argumenter.

**Python**

Lad os implementere en funktion som `handle_call_tool` og sende den til serveren som `on_call_tool=handle_call_tool`. I funktionen skal vi finde værktøjets navn og argumenter samt sikre, at argumenterne er gyldige for det pågældende værktøj. Vi kan validere argumenterne i denne funktion eller længere nede i selve værktøjet.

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

Her er, hvad der sker:

- Værktøjets navn og argumenter kommer fra anmodningens parametre, `params.name` og `params.arguments`.

- Værktøjet kaldes med `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Valideringen af argumenterne sker i egenskaben `handler` , som peger på en funktion; hvis det mislykkes, udløses en undtagelse. 

Sådan, nu har vi en fuld forståelse af, hvordan man oplister og kalder værktøjer med en lavniveau-server.

Se [det komplette eksempel](./code/README.md) her

## Opgave

Føj et værktøj til tools-mappen og dens indeks. Hvis du arbejder med ressourcer eller prompts,
skal du også tilføje de tilsvarende handlere og registreringer.

Brug [de komplette eksempler](./code/README.md) som udgangspunkt.

## Opsummering

I dette kapitel så vi, hvordan tilgangen med lavniveau-server fungerer, og hvordan den kan hjælpe os med at skabe en god arkitektur, som vi kan bygge videre på. Vi talte også om validering, og du blev vist, hvordan man bruger valideringsbiblioteker til at oprette skemaer til inputvalidering.

## Test din forståelse

Hvorfor validere argumenter i en lavniveau-handler? En kalder kan sende ugyldigt input;
handleren skal afvise det i stedet for at antage, at det svarer til det annoncerede skema.

## Hvad er det næste?

Vend tilbage til [læringsforløbet](../README.md#your-learning-path) eller udforsk
[MRTR-elicitering](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->