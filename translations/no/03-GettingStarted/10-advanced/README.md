# Avansert serverbruk

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Avansert; valgfritt. **Anslått tidsbruk:** 60–120 minutter, utenom
oppsett. **Forutsetning:** Bygg og test en server i
[den grunnleggende læringsstien](../README.md#your-learning-path).

**Valgfri læringssti:** Fra [læringsstien](../README.md#your-learning-path);
gå deretter tilbake til den eller utforsk
[MRTR-forespørsler om informasjon](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Dette lærer du

Sammenlign registrering på høyt nivå med håndtering på lavt nivå, og valider verktøy
argumenter ved hjelp av Pydantic eller Zod.

Kodefragmentene nedenfor illustrerer enkeltdeler av implementasjonen.
For fullstendige oppsettsinstruksjoner og kjørbare eksempler kan du velge
[Python- eller TypeScript-veiledningen](./code/README.md).

Det finnes to forskjellige typer servere i MCP SDK: den vanlige serveren og lavnivåserveren. Vanligvis bruker du den vanlige serveren når du vil legge til funksjoner. I noen tilfeller vil du imidlertid bruke lavnivåserveren, for eksempel når du ønsker:

- En bedre arkitektur. Det er mulig å lage en ryddig arkitektur med både den vanlige serveren og en lavnivåserver, men det kan hevdes at det er litt enklere med en lavnivåserver.
- Protokollkontroll. En lavnivåserver eksponerer typede forespørselshåndterere
  direkte. For modellkall som eies av klienten, bruker du
  [LLM-klienter for direkteleverandører](../03-llm-client/README.md), ikke foreldede
  Sampling. For ikke-sensitiv brukerinndata bruker du
  [MRTR-forespørsler om informasjon](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Vanlig server kontra lavnivåserver

Slik ser opprettelsen av en MCP-server ut med den vanlige serveren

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

Poenget er at du legger til hvert verktøy, hver ressurs eller hver ledetekst som du vil at serveren skal ha, eksplisitt. Det er ikke noe galt med det.  

### Tilnærming med lavnivåserver

Med lavnivåtilnærmingen håndterer du protokollmetodene direkte. For
verktøyene i dette eksemplet definerer du to håndterere:

- Oppføring av alle verktøy. Én funksjon har ansvar for alle forespørsler om å liste opp verktøy.
- Håndtering av kall til alle verktøy. Også her håndterer bare én funksjon kall til et verktøy

Det høres ut som potensielt mindre arbeid, ikke sant? I stedet for å registrere et verktøy trenger jeg altså bare å sørge for at verktøyet vises når jeg lister opp alle verktøy, og at det kalles når det kommer en forespørsel om å kalle et verktøy. 

La oss se hvordan koden ser ut nå:

**Python:** I SDK 2.x (`mcp>=2.3.0,<3`), sender du asynkrone håndterere til
`Server` konstruktøren. Hver håndterer mottar en forespørselskontekst og typede parametere
og returnerer et fullstendig resultatobjekt. Øvelsen viser
[oppføringshåndtereren](#-3--handle-tool-listing).

Den [TypeScript-oppføringshåndtereren](#-3--handle-tool-listing) vises i den samme
øvelsen.

Disse håndtererne returnerer verktøydefinisjoner. Hvert verktøy har et navn og et inndata-
skjema; Python-øvelsen inneholder også en beskrivelse. Definisjonene kan
ligge i en egen mappe, for eksempel:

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

Flott, arkitekturen vår kan gjøres ganske ryddig.

Hva med å kalle verktøy – er det samme idé, altså én håndterer som kaller et verktøy, uansett hvilket? Ja, nettopp. Her er koden for det:

**Python:** Se [kallhåndtereren](#-4--handle-calling-a-tool) i øvelsen.
Den velger det navngitte verktøyet, validerer argumentene og returnerer et verktøyresultat.

TypeScript [Eksemplet i TypeScript](#-3--handle-tool-listing) inneholder begge håndtererne: det
finner det navngitte verktøyet, validerer argumentene og kaller tilbakekallingsfunksjonen.

## Forbedre tilnærmingen med validering

Verktøyhåndtererne må også validere argumentene de mottar. I dette eksemplet bruker Python
Pydantic, og TypeScript bruker Zod. Tanken er å:

- Flytte logikken for opprettelse av en funksjon (et verktøy, en ressurs eller en ledetekst) til den tilhørende mappen.
- Legge til en måte å validere innkommende forespørsler på, for eksempel forespørsler om å kalle et verktøy.

### Opprette en funksjon

Funksjoner har ulike obligatoriske felt. Øvelsen for [verktøyet](#-2--creating-a-tool)
definerer et `add` verktøy og inndataskjemaet for det. Python-håndtereren validerer
argumentene med Pydantic; en valideringsfeil rapporteres til klienten av
kallhåndtereren.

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

TypeScript- [kallhåndtereren](#-3--handle-tool-listing) analyserer innkommende
argumenter med verktøyets Zod-skjema før tilbakekallingsfunksjonen kalles. Dette
skiller valideringen og verktøylogikken fra serverens forespørselshåndterere.

## Øvelse: Opprette en lavnivåserver

I denne øvelsen skal vi gjøre følgende:

1. Opprette en lavnivåserver som håndterer oppføring og kall av verktøy.
1. Implementere en arkitektur du kan bygge videre på.
1. Legge til validering for å sikre at verktøykallene valideres riktig.

### -1- Opprette en arkitektur

Det første vi må ta tak i, er en arkitektur som gjør det enkelt å skalere etter hvert som vi legger til flere funksjoner. Slik ser den ut:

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

Nå har vi satt opp en arkitektur som gjør det enkelt å legge til nye verktøy i en tools-mappe. Følg gjerne samme mønster for å legge til undermapper for ressurser og ledetekster.

### -2- Opprette et verktøy

La oss se hvordan vi oppretter et verktøy. Først må det opprettes i sin egen *verktøy-* undermappe, slik:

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

Verktøy- `add` ordboken inneholder navnet, beskrivelsen, inndataskjemaet og håndtereren.

Det finnes også en *schema.py* som brukes til å definere inndataskjemaet for verktøyet vårt:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Vi må også fylle ut *__init__.py* for å sørge for at tools-mappen behandles som en modul. I tillegg må vi gjøre modulene i den tilgjengelige, slik:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Vi kan fortsette å legge til i denne filen etter hvert som vi legger til flere verktøy.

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

Her oppretter vi en ordbok med følgende egenskaper:

- name: navnet på verktøyet.
- rawSchema: Zod-skjemaet som brukes til å validere innkommende forespørsler om å kalle verktøyet.
- inputSchema: JSON-skjemaet som gjøres tilgjengelig for klienter når de lister opp verktøy.
- callback: brukes til å kalle verktøyet.

Filen `schema.ts` definerer inndataskjemaet:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Filen `index.ts` samler verktøyene for serveren:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Flott, la oss gå videre og håndtere oppføringen av verktøyene våre.

### -3- Håndtere oppføring av verktøy

Deretter må vi sette opp en forespørselshåndterer for å håndtere oppføringen av verktøyene våre. Dette må vi legge til i serverfilen:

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

Her implementerer vi funksjonen `handle_list_tools` og sender den senere til serveren som `on_list_tools=handle_list_tools`. I denne funksjonen må vi lage en liste over verktøy. Merk at hvert verktøy må ha et navn, en beskrivelse og et inndataskjema (`input_schema` i Python, `inputSchema` på ledningen). `convert_to_json` konverterer Pydantic-modellen til et JSON-skjema. Se [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) for implementasjonen.   

**TypeScript**

Bruk `setRequestHandler` med metodeverdien `"tools/list"` for å installere oppføringshåndtereren:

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

Flott, nå har vi løst delen med oppføring av verktøy. La oss se hvordan vi kan kalle verktøy.

### -4- Håndtere kall av et verktøy

For å kalle et verktøy må vi sette opp enda en forespørselshåndterer, denne gangen for forespørsler som angir hvilken funksjon som skal kalles, og med hvilke argumenter.

**Python**

La oss implementere en funksjon som `handle_call_tool` og sende den til serveren som `on_call_tool=handle_call_tool`. I funksjonen må vi hente ut verktøynavnet og argumentene og sørge for at argumentene er gyldige for det aktuelle verktøyet. Vi kan validere argumentene enten i denne funksjonen eller lenger ned i den faktiske verktøyimplementasjonen.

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

Slik fungerer det:

- Verktøynavnet og argumentene kommer fra forespørselsparametrene, `params.name` og `params.arguments`.

- Verktøyet kalles med `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Valideringen av argumentene skjer i `handler` egenskapen, som peker på en funksjon. Hvis valideringen mislykkes, utløses et unntak. 

Dermed har vi nå en fullstendig forståelse av hvordan verktøy listes opp og kalles med en lavnivåserver.

Se [hele eksemplet](./code/README.md) her

## Oppgave

Legg til et verktøy i tools-mappen og indeksen. For ressurser eller ledetekster
legger du også til de tilhørende håndtererne og registreringene.

Bruk [de fullstendige eksemplene](./code/README.md) som utgangspunkt.

## Oppsummering

I dette kapitlet så vi hvordan tilnærmingen med en lavnivåserver fungerer, og hvordan den kan hjelpe oss med å lage en ryddig arkitektur vi kan bygge videre på. Vi diskuterte også validering, og du fikk se hvordan du kan bruke valideringsbiblioteker til å lage skjemaer for validering av inndata.

## Sjekk forståelsen din

Hvorfor validere argumenter i en lavnivåhåndterer? En kallende part kan sende ugyldige inndata;
håndtereren må avvise dem i stedet for å anta at de samsvarer med det annonserte skjemaet.

## Hva skjer nå?

Gå tilbake til [læringsstien](../README.md#your-learning-path) eller utforsk
[MRTR-forespørsler om informasjon](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->