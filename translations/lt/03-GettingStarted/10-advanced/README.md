# Išplėstinis serverio naudojimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pažengusiems; pasirenkama. **Numatoma trukmė:** 60–120 minučių, neįskaitant
sąrankos. **Būtinos žinios:** Sukurkite ir išbandykite serverį
[pagrindiniame mokymosi kelyje](../README.md#your-learning-path).

**Pasirenkamas kelias:** Pradėkite nuo [mokymosi kelio](../README.md#your-learning-path);
tada grįžkite prie jo arba panagrinėkite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Ko išmoksite

Palyginkite aukšto lygio registravimą su žemo lygio apdorojimo funkcijomis ir patikrinkite įrankio
argumentus naudodami Pydantic arba Zod.

Toliau pateikti kodo fragmentai iliustruoja atskiras įgyvendinimo dalis.
Norėdami rasti visas sąrankos instrukcijas ir veikiančius pavyzdžius, pasirinkite
[Python arba TypeScript vadovą](./code/README.md).

MCP SDK pateikia dviejų skirtingų tipų serverius: įprastą serverį ir žemo lygio serverį. Paprastai funkcijoms pridėti naudojamas įprastas serveris. Tačiau kai kuriais atvejais verta rinktis žemo lygio serverį, pavyzdžiui:

- Geresnė architektūra. Galima sukurti švarią architektūrą naudojant ir įprastą, ir žemo lygio serverį, tačiau galima teigti, kad su žemo lygio serveriu tai padaryti šiek tiek lengviau.
- Protokolo valdymas. Žemo lygio serveris tiesiogiai pateikia tipizuotas užklausų apdorojimo funkcijas
  Tiesiogiai. Kliento valdomiems modelio iškvietimams naudokite
  [tiesioginius LLM klientus](../03-llm-client/README.md), o ne nebenaudojamus
  Atranka. Neskelbtiniems naudotojo įvestiems duomenims naudokite
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Įprastas serveris ir žemo lygio serveris

Štai kaip atrodo MCP serverio kūrimas naudojant įprastą serverį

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

Esmė ta, kad aiškiai pridedate kiekvieną įrankį, išteklių ar raginimą, kurį norite turėti serveryje. Čia nėra nieko blogo.  

### Žemo lygio serverio metodas

Naudojant žemo lygio metodą, protokolo metodus apdorojate tiesiogiai. Šiame pavyzdyje
įrankiams apibrėžkite dvi apdorojimo funkcijas:

- Visų įrankių sąrašas. Viena funkcija būtų atsakinga už visas užklausas išvardyti įrankius.
- Visų įrankių iškvietimų apdorojimas. Čia taip pat viena funkcija apdoroja visus įrankio iškvietimus

Atrodo, kad taip gali būti mažiau darbo, tiesa? Taigi, užuot registravęs įrankį, turiu pasirūpinti, kad jis būtų įtrauktas į visų įrankių sąrašą ir kad būtų iškviestas gavus užklausą jį iškviesti. 

Pažiūrėkime, kaip dabar atrodo kodas:

**Python:** SDK 2.x versijoje (`mcp>=2.3.0,<3`), asinchronines apdorojimo funkcijas perduokite
`Server` konstruktoriui. Kiekviena jų gauna užklausos kontekstą ir tipizuotus parametrus
ir grąžina visą rezultato objektą. Pratime parodyta
[sąrašo sudarymo funkcija](#-3--handle-tool-listing).

Ta pati [TypeScript sąrašo sudarymo funkcija](#-3--handle-tool-listing) pateikiama tame pačiame
pratime.

Šios apdorojimo funkcijos grąžina įrankių apibrėžtis. Kiekvienas įrankis turi pavadinimą ir įvesties
schemą; Python pratime taip pat pateikiamas aprašas. Apibrėžtis galima
laikyti atskirame aplanke, pavyzdžiui:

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

Puiku, mūsų architektūrą galima padaryti gana tvarkingą.

O kaip iškviečiami įrankiai? Ar principas tas pats – viena funkcija iškviesti bet kurį įrankį? Taip, būtent. Štai tam skirtas kodas:

**Python:** Žr. [iškvietimo apdorojimo funkciją](#-4--handle-calling-a-tool) pratime.
Ji parenka įrankį pagal pavadinimą, patikrina jo argumentus ir grąžina įrankio rezultatą.

TypeScript [pavyzdyje](#-3--handle-tool-listing) pateikiamos abi apdorojimo funkcijos: jis
randa įrankį pagal pavadinimą, patikrina argumentus ir iškviečia jo atgalinio iškvietimo funkciją.

## Metodo tobulinimas atliekant patikrą

Įrankių apdorojimo funkcijos taip pat turi patikrinti gaunamus argumentus. Šiame pavyzdyje Python naudojama
Pydantic, o TypeScript – Zod. Tikslas:

- Perkelkite funkcijos kūrimo logiką (įrankio, ištekliaus ar raginimo) į atskirą jam skirtą aplanką.
- Pridėkite būdą patikrinti gaunamą užklausą, pavyzdžiui, prašymą iškviesti įrankį.

### Funkcijos kūrimas

Funkcijoms reikalingi skirtingi laukai. Įrankio [pratime](#-2--creating-a-tool)
apibrėžiamas `add` įrankis ir jo įvesties schema. Python apdorojimo funkcija patikrina jo
argumentus naudodama Pydantic; apie patikros klaidą klientui praneša
iškvietimo apdorojimo funkcija.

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

TypeScript [iškvietimo apdorojimo funkcija](#-3--handle-tool-listing) prieš iškviesdama atgalinio iškvietimo funkciją, išanalizuoja gaunamus
argumentus naudodama įrankio Zod schemą. Taip patikros ir įrankio logika
atskiriama nuo serverio užklausų apdorojimo funkcijų.

## Pratimas: žemo lygio serverio kūrimas

Šiame pratime atliksime šiuos veiksmus:

1. Sukursime žemo lygio serverį, kuris sudarys įrankių sąrašą ir juos iškvies.
1. Įgyvendinsime architektūrą, kurią galėsite plėsti.
1. Pridėsime patikrą, kad įrankių iškvietimai būtų tinkamai validuojami.

### -1- Sukurkite architektūrą

Pirmiausia turime pasirūpinti architektūra, kurią būtų galima plėsti pridedant naujų funkcijų. Štai kaip ji atrodo:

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

Dabar sukūrėme architektūrą, leidžiančią lengvai pridėti naujų įrankių į įrankių aplanką. Jei norite, ištekliams ir raginimams galite sukurti poaplankius.

### -2- Įrankio kūrimas

Toliau pažiūrėkime, kaip kuriamas įrankis. Pirmiausia jį reikia sukurti jo *įrankio* poaplankyje, kaip parodyta:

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

Žodyne `add` pateikiamas pavadinimas, aprašas, įvesties schema ir apdorojimo funkcija.

Taip pat yra *schema.py* failas, kuriame apibrėžiama mūsų įrankio naudojama įvesties schema:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Taip pat turime užpildyti *__init__.py* failą, kad įrankių aplankas būtų laikomas moduliu. Be to, turime pateikti jame esančius modulius, kaip parodyta:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Pridėdami naujų įrankių galime papildyti šį failą.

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

Čia sukuriame žodyną, kurį sudaro šios savybės:

- name – įrankio pavadinimas.
- rawSchema – Zod schema, naudojama gaunamoms šio įrankio iškvietimo užklausoms patikrinti.
- inputSchema – JSON schema, pateikiama klientams, kai jie išvardija įrankius.
- callback – naudojama įrankiui iškviesti.

Šis `schema.ts` failas apibrėžia įvesties schemą:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Šis `index.ts` failas surenka serverio įrankius:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Puiku, toliau pasirūpinkime įrankių sąrašo sudarymu.

### -3- Įrankių sąrašo sudarymas

Norėdami sudaryti įrankių sąrašą, turime nustatyti užklausų apdorojimo funkciją. Štai ką reikia pridėti prie serverio failo:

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

Čia įgyvendiname funkciją `handle_list_tools` o vėliau perduodame ją serveriui kaip `on_list_tools=handle_list_tools`. Šioje funkcijoje turime sudaryti įrankių sąrašą. Atkreipkite dėmesį, kad kiekvienas įrankis turi turėti pavadinimą, aprašą ir įvesties schemą (`input_schema` Python aplinkoje, `inputSchema` perduodama). `convert_to_json` Pydantic modelį paverčia JSON schema; jos įgyvendinimą rasite faile [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Naudokite `setRequestHandler` su metodo eilute `"tools/list"` ir užregistruokite sąrašo sudarymo apdorojimo funkciją:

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

Puiku, dabar jau galime sudaryti įrankių sąrašą. Toliau pažiūrėkime, kaip iškviesti įrankius.

### -4- Įrankio iškvietimo apdorojimas

Norėdami iškviesti įrankį, turime nustatyti dar vieną užklausos apdorojimo funkciją. Šįkart ji apdoros užklausą, kurioje nurodyta, kurią funkciją iškviesti ir su kokiais argumentais.

**Python**

Įgyvendinkime tokią funkciją kaip `handle_call_tool` ir perduokime ją serveriui kaip `on_call_tool=handle_call_tool`. Joje turime nustatyti įrankio pavadinimą ir jo argumentus bei patikrinti, ar jie tinkami konkrečiam įrankiui. Argumentus galime patikrinti šioje funkcijoje arba vėliau, pačiame įrankyje.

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

Štai kaip tai veikia:

- Įrankio pavadinimas ir jo argumentai gaunami iš užklausos parametrų, `params.name` o `params.arguments`.

- įrankis iškviečiamas naudojant `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Argumentai patikrinami `handler` savybėje, kurioje nurodyta funkcija; jei patikra nepavyksta, iškeliama išimtis. 

Štai ir viskas – dabar žinome, kaip naudojant žemo lygio serverį sudaryti įrankių sąrašą ir juos iškviesti.

Žr. [visą pavyzdį](./code/README.md) čia

## Užduotis

Pridėkite įrankį prie įrankių aplanko ir jo indekso. Jei naudojate išteklius ar raginimus,
taip pat pridėkite atitinkamas apdorojimo funkcijas ir registracijas.

Naudokite [išsamius pavyzdžius](./code/README.md) kaip pradinį tašką.

## Santrauka

Šiame skyriuje aptarėme, kaip veikia žemo lygio serverio metodas ir kaip jis gali padėti sukurti tvarkingą architektūrą, kurią galima toliau plėsti. Taip pat aptarėme patikrą ir parodėme, kaip naudoti patikros bibliotekas įvesties tikrinimo schemoms kurti.

## Pasitikrinkite žinias

Kodėl žemo lygio apdorojimo funkcijoje reikia tikrinti argumentus? Iškvietėjas gali pateikti netinkamą įvestį;
apdorojimo funkcija turi ją atmesti, o ne manyti, kad ji atitinka skelbiamą schemą.

## Kas toliau

Grįžkite į [mokymosi kelią](../README.md#your-learning-path) arba panagrinėkite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->