# Napredna uporaba strežnika

Ta lekcija je namenjena različici [specifikacije MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Napredno; neobvezno. **Predvideni čas:** 60–120 minut, brez
nastavitve. **Predpogoj:** Ustvarite in preizkusite strežnik v
[osnovni učni poti](../README.md#your-learning-path).

**Neobvezna pot:** Iz [učne poti](../README.md#your-learning-path);
nato se vrnite k njej ali raziščite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Kaj se boste naučili

Primerjajte registracijo na visoki ravni z obravnavalniki na nizki ravni ter preverjajte argumente orodij
s Pydanticom ali Zodom.

Spodnji odlomki kode prikazujejo posamezne dele izvedbe.
Za popolno nastavitev in delujoče primere izberite
[vodnik za Python ali TypeScript](./code/README.md).

V SDK-ju MCP sta na voljo dve različni vrsti strežnikov: običajni strežnik in strežnik na nizki ravni. Običajno uporabite običajni strežnik in mu dodate funkcije. V nekaterih primerih pa se želite opreti na strežnik na nizki ravni, na primer zaradi:

- Boljše arhitekture. Čisto arhitekturo je mogoče ustvariti tako z običajnim strežnikom kot s strežnikom na nizki ravni, vendar bi lahko trdili, da je to s strežnikom na nizki ravni nekoliko lažje.
- Nadzor nad protokolom. Strežnik na nizki ravni neposredno izpostavi obravnavalnike tipiziranih zahtev
  neposredno. Za klice modela, ki jih upravlja odjemalec, uporabite
  [odjemalce LLM neposrednih ponudnikov](../03-llm-client/README.md), ne zastarelih
  Vzorčenje. Za uporabniški vnos, ki ni občutljiv, uporabite
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Običajni strežnik v primerjavi s strežnikom na nizki ravni

Tako je videti ustvarjanje strežnika MCP z običajnim strežnikom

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

Bistvo je, da izrecno dodate vsako orodje, vir ali poziv, ki ga želite vključiti v strežnik. S tem ni nič narobe.  

### Pristop s strežnikom na nizki ravni

Pri pristopu na nizki ravni neposredno obravnavate metode protokola. Za
orodja v tem primeru določite dva obravnavalnika:

- Izpis vseh orodij. Ena funkcija bi bila odgovorna za vse poskuse izpisa orodij.
- obravnavo klicev vseh orodij. Tudi tukaj je samo ena funkcija, ki obravnava klice orodja

To se sliši, kot da bi bilo morda manj dela, kajne? Namesto registracije orodja moram torej le poskrbeti, da je orodje navedeno ob izpisu vseh orodij in da se pokliče, ko prispe zahteva za klic orodja. 

Poglejmo, kako je zdaj videti koda:

**Python:** V SDK-ju 2.x (`mcp>=2.3.0,<3`)asinhrone obravnavalnike posredujte
`Server` konstruktorju. Vsak prejme kontekst zahteve in tipizirane parametre
ter vrne celoten objekt rezultata. Vaja prikazuje
[obravnavalnik za izpis](#-3--handle-tool-listing).

Obravnavalnik za izpis v [TypeScriptu](#-3--handle-tool-listing) je prikazan v isti
vaji.

Ti obravnavalniki vrnejo definicije orodij. Vsako orodje ima ime in vhodno
shemo; vaja za Python vključuje tudi opis. Definicije lahko
shranite v ločeno mapo, na primer:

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

Odlično, arhitekturo lahko zasnujemo precej pregledno.

Kaj pa klicanje orodij? Ali deluje enako, torej imamo en obravnavalnik za klic katerega koli orodja? Da, natanko tako; tukaj je koda:

**Python:** Oglejte si [obravnavalnik za klic](#-4--handle-calling-a-tool) v vaji.
Izbere poimenovano orodje, preveri njegove argumente in vrne rezultat orodja.

Primer za [TypeScript](#-3--handle-tool-listing) vključuje oba obravnavalnika:
poišče poimenovano orodje, preveri argumente in pokliče njegovo povratno funkcijo.

## Izboljšanje pristopa s preverjanjem veljavnosti

Obravnavalniki orodij morajo preveriti tudi veljavnost prejetih argumentov. V tem primeru Python uporablja
Pydantic, TypeScript pa Zod. Ideja je naslednja:

- Logiko za ustvarjanje funkcije (orodja, vira ali poziva) premaknite v namensko mapo.
- Dodajte način za preverjanje veljavnosti dohodne zahteve, na primer zahteve za klic orodja.

### Ustvarjanje funkcije

Funkcije imajo različna obvezna polja. Vaja za [orodje](#-2--creating-a-tool)
določa `add` orodje in njegovo vhodno shemo. Obravnavalnik v Pythonu preveri veljavnost njegovih
argumentov s Pydanticom; napaka pri preverjanju veljavnosti se prek obravnavalnika za
klic posreduje odjemalcu.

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

Vaja za [obravnavalnik za klic v TypeScriptu](#-3--handle-tool-listing) pred priklicem povratne funkcije razčleni vhodne
argumente s shemo Zod za orodje. Tako sta preverjanje veljavnosti in logika orodja ločena od obravnavalnikov zahtev strežnika.
od obravnavalnikov zahtev strežnika.

## Vaja: Ustvarjanje strežnika na nizki ravni

V tej vaji bomo naredili naslednje:

1. Ustvarili strežnik na nizki ravni, ki obravnava izpis in klicanje orodij.
1. Izvedli arhitekturo, ki jo boste lahko nadgrajevali.
1. Dodali preverjanje veljavnosti, da zagotovimo pravilno preverjanje klicev orodij.

### -1- Ustvarjanje arhitekture

Najprej moramo zasnovati arhitekturo, ki nam bo omogočala širitev ob dodajanju novih funkcij. Takole je videti:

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

Zdaj smo vzpostavili arhitekturo, ki omogoča preprosto dodajanje novih orodij v mapo tools. Po želji lahko sledite temu vzorcu in dodate podimenike za vire in pozive.

### -2- Ustvarjanje orodja

Nato si poglejmo, kako ustvarimo orodje. Najprej ga moramo ustvariti v njegovem *tool* podimeniku, takole:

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

Slovar `add` vsebuje ime, opis, vhodno shemo in obravnavalnik.

Na voljo je tudi datoteka *schema.py* ki se uporablja za določanje vhodne sheme našega orodja:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Napolniti moramo tudi datoteko *__init__.py* da zagotovimo, da bo imenik orodij obravnavan kot modul. Poleg tega moramo izpostaviti module v njem, takole:

```python
from .add import add

tools = {
  add["name"] : add
}
```

To datoteko lahko dopolnjujemo, ko dodajamo nova orodja.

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

Tukaj ustvarimo slovar z naslednjimi lastnostmi:

- name je ime orodja.
- rawSchema je shema Zod, ki se uporablja za preverjanje veljavnosti dohodnih zahtev za klic tega orodja.
- inputSchema je shema JSON, ki se prikaže odjemalcem, ko izpišejo orodja.
- callback se uporablja za priklic orodja.

Datoteka `schema.ts` določa vhodno shemo:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Datoteka `index.ts` zbere orodja za strežnik:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Odlično, nadaljujmo z obravnavo izpisa orodij.

### -3- Obravnava izpisa orodij

Za obravnavo izpisa orodij moramo nastaviti obravnavalnik zahtev. V datoteko strežnika moramo dodati naslednje:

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

Tukaj izvedemo funkcijo `handle_list_tools` in jo pozneje posredujemo strežniku kot `on_list_tools=handle_list_tools`. Ta funkcija mora ustvariti seznam orodij. Upoštevajte, da mora imeti vsako orodje ime, opis in vhodno shemo (`input_schema` v Pythonu, `inputSchema` na žici). `convert_to_json` pretvori model Pydantic v shemo JSON; za izvedbo si oglejte [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Z metodo `setRequestHandler` in nizom metode `"tools/list"` namestite obravnavalnik za izpis:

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

Odlično, zdaj smo uredili izpis orodij. Poglejmo, kako bi lahko klicali orodja.

### -4- Obravnava klica orodja

Za klic orodja moramo nastaviti še en obravnavalnik zahtev, tokrat namenjen obravnavi zahteve, ki določa, katero funkcijo naj pokliče in s katerimi argumenti.

**Python**

Izvedimo funkcijo, kot je `handle_call_tool` in jo posredujmo strežniku kot `on_call_tool=handle_call_tool`. V tej funkciji moramo pridobiti ime orodja in njegove argumente ter preveriti, ali so argumenti veljavni za izbrano orodje. Argumente lahko preverimo v tej funkciji ali pozneje, v samem orodju.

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

Takole poteka postopek:

- Ime orodja in njegovi argumenti izvirajo iz parametrov zahteve, `params.name` in `params.arguments`.

- Orodje se pokliče z `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Preverjanje veljavnosti argumentov poteka v lastnosti `handler` , ki kaže na funkcijo; če preverjanje ne uspe, se sproži izjema. 

Zdaj v celoti razumemo, kako s strežnikom na nizki ravni izpisovati in klicati orodja.

Oglejte si [celoten primer](./code/README.md) tukaj

## Naloga

Dodajte orodje v imenik tools in njegov indeks. Za vire ali pozive
dodajte tudi ustrezne obravnavalnike in registracije.

Za izhodišče uporabite [celotne primere](./code/README.md) .

## Povzetek

V tem poglavju smo si ogledali delovanje pristopa s strežnikom na nizki ravni in kako nam lahko pomaga ustvariti dobro arhitekturo, ki jo lahko še naprej nadgrajujemo. Obravnavali smo tudi preverjanje veljavnosti in spoznali uporabo knjižnic za preverjanje veljavnosti pri ustvarjanju shem za preverjanje vhodnih podatkov.

## Preverite svoje razumevanje

Zakaj je treba argumente preveriti v obravnavalniku na nizki ravni? Klicatelj lahko pošlje neveljaven vhod;
obravnavalnik ga mora zavrniti, namesto da predpostavlja, da ustreza oglaševani shemi.

## Kaj sledi

Vrnite se na [učno pot](../README.md#your-learning-path) ali raziščite
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->