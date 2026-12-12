# Pokročilé používanie servera

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Pokročilá; nepovinná. **Odhadovaný čas:** 60–120 minút, bez započítania
nastavenia. **Predpoklad:** Vytvorte a otestujte server v
[základnej vzdelávacej ceste](../README.md#your-learning-path).

**Nepovinná cesta:** Od [vzdelávacej cesty](../README.md#your-learning-path);
potom sa k nej vráťte alebo preskúmajte
[vyžiadanie MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Čo sa naučíte

Porovnať registráciu na vysokej úrovni s obslužnými funkciami nízkej úrovne a overovať argumenty nástrojov
pomocou Pydantic alebo Zod.

Nasledujúce úryvky kódu znázorňujú jednotlivé časti implementácie.
Úplné pokyny na nastavenie a spustiteľné príklady nájdete v
[príručke pre Python alebo TypeScript](./code/README.md).

V MCP SDK sú dostupné dva rôzne typy serverov: bežný server a server nízkej úrovne. Zvyčajne by ste na pridávanie funkcií použili bežný server. V niektorých prípadoch sa však chcete spoľahnúť na server nízkej úrovne, napríklad keď potrebujete:

- Lepšiu architektúru. Čistú architektúru možno vytvoriť pomocou bežného servera aj servera nízkej úrovne, no dá sa tvrdiť, že so serverom nízkej úrovne je to o niečo jednoduchšie.
- Riadenie protokolu. Server nízkej úrovne sprístupňuje typované obslužné funkcie požiadaviek
  priamo. Pri volaniach modelu, ktoré iniciuje klient, použite
  [klientov LLM priamo od poskytovateľa](../03-llm-client/README.md), nie zastarané
  Vzorkovanie. Pri necitlivom používateľskom vstupe použite
  [vyžiadanie MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bežný server a server nízkej úrovne

Takto vyzerá vytvorenie servera MCP pomocou bežného servera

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

Podstatné je, že každú pomôcku, prostriedok alebo prompt, ktoré má server poskytovať, pridávate výslovne. Nie je na tom nič zlé.  

### Prístup so serverom nízkej úrovne

Pri prístupe nízkej úrovne spracúvate metódy protokolu priamo. Pre
nástroje v tomto príklade definujte dve obslužné funkcie:

- Zoznam všetkých nástrojov. Jedna funkcia by zodpovedala za všetky požiadavky na výpis nástrojov.
- Spracovanie volaní všetkých nástrojov. Aj tu volania nástrojov spracúva jediná funkcia

Znie to, akoby to potenciálne znamenalo menej práce, však? Namiesto registrácie nástroja teda stačí zabezpečiť, aby sa uviedol pri výpise všetkých nástrojov a aby sa zavolal po prijatí požiadavky na jeho volanie. 

Pozrime sa, ako teraz vyzerá kód:

**Python:** V SDK 2.x (`mcp>=2.3.0,<3`), odovzdajte asynchrónne obslužné funkcie do
`Server` Každá dostane kontext požiadavky a typované parametre
a vráti úplný objekt výsledku. Cvičenie ukazuje
[obslužnú funkciu na výpis](#-3--handle-tool-listing).

Obslužná funkcia na výpis v [TypeScripte](#-3--handle-tool-listing) je uvedená v tom istom
cvičení.

Tieto obslužné funkcie vracajú definície nástrojov. Každý nástroj má názov a vstupnú
schému; cvičenie v Pythone obsahuje aj opis. Definície môžu byť
uložené v samostatnom priečinku, napríklad:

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

Skvelé, naša architektúra tak môže byť pekne prehľadná.

A čo volanie nástrojov? Funguje to rovnako, teda jedna obslužná funkcia na volanie ľubovoľného nástroja? Áno, presne tak. Tu je kód:

**Python:** Pozrite si [obslužnú funkciu na volanie](#-4--handle-calling-a-tool) v cvičení.
Vyberie pomenovaný nástroj, overí jeho argumenty a vráti výsledok nástroja.

Príklad v [TypeScripte](#-3--handle-tool-listing) obsahuje obe obslužné funkcie:
nájde pomenovaný nástroj, overí argumenty a zavolá jeho spätné volanie.

## Vylepšenie prístupu pomocou overovania

Obslužné funkcie nástrojov musia overovať aj prijaté argumenty. V tomto príklade sa v Pythone používa
Pydantic a v TypeScripte Zod. Cieľom je:

- Presunúť logiku vytvárania funkcie (nástroja, prostriedku alebo promptu) do jej vyhradeného priečinka.
- Pridať spôsob overovania prichádzajúcich požiadaviek, napríklad požiadavky na volanie nástroja.

### Vytvorenie funkcie

Funkcie majú rôzne povinné polia. Cvičenie s [nástrojom](#-2--creating-a-tool)
definuje `add` nástroj a jeho vstupnú schému. Obslužná funkcia v Pythone overuje jeho
argumenty pomocou Pydantic; chybu overenia oznámi klientovi
obslužná funkcia volania.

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

Obslužná funkcia na volanie v [TypeScripte](#-3--handle-tool-listing) analyzuje prichádzajúce
argumenty pomocou schémy Zod daného nástroja ešte pred vyvolaním jeho spätného volania. Tým sa
logika overovania a nástroja oddeľuje od obslužných funkcií požiadaviek servera.

## Cvičenie: Vytvorenie servera nízkej úrovne

V tomto cvičení urobíme nasledovné:

1. Vytvoríme server nízkej úrovne, ktorý spracúva výpis a volanie nástrojov.
1. Implementujeme architektúru, ktorú budete môcť ďalej rozvíjať.
1. Pridáme overovanie, aby sme zaistili správne overenie volaní nástrojov.

### -1- Vytvorenie architektúry

Najprv potrebujeme vytvoriť architektúru, ktorá nám umožní škálovať riešenie pri pridávaní ďalších funkcií. Vyzerá takto:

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

Teraz máme pripravenú architektúru, vďaka ktorej môžeme jednoducho pridávať nové nástroje do priečinka nástrojov. Podľa tohto vzoru môžete vytvoriť aj podadresáre pre prostriedky a prompty.

### -2- Vytvorenie nástroja

Pozrime sa, ako vyzerá vytvorenie nástroja. Najprv ho treba vytvoriť v podadresári *nástrojov* napríklad takto:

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

Slovník `add` obsahuje názov, opis, vstupnú schému a obslužnú funkciu.

K dispozícii je aj súbor *schema.py* ktorý slúži na definovanie vstupnej schémy používanej naším nástrojom:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Musíme tiež doplniť súbor *__init__.py* aby sa priečinok nástrojov považoval za modul. Okrem toho musíme sprístupniť moduly v ňom, napríklad takto:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Tento súbor môžeme ďalej rozširovať pri pridávaní ďalších nástrojov.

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

Tu vytvoríme slovník pozostávajúci z týchto vlastností:

- name – názov nástroja.
- rawSchema – schéma Zod, ktorá sa použije na overenie prichádzajúcich požiadaviek na volanie tohto nástroja.
- inputSchema – schéma JSON oznamovaná klientom pri výpise nástrojov.
- callback – používa sa na vyvolanie nástroja.

Súbor `schema.ts` definuje vstupnú schému:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Súbor `index.ts` zhromažďuje nástroje pre server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Výborne, teraz môžeme pokračovať spracovaním výpisu nástrojov.

### -3- Spracovanie výpisu nástrojov

Na spracovanie výpisu nástrojov musíme nastaviť obslužnú funkciu požiadaviek. Do súboru servera treba pridať toto:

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

Tu implementujeme funkciu `handle_list_tools` a neskôr ju odovzdáme serveru ako `on_list_tools=handle_list_tools`. V tejto funkcii musíme vytvoriť zoznam nástrojov. Všimnite si, že každý nástroj musí mať názov, opis a vstupnú schému (`input_schema` v Pythone, `inputSchema` pri prenose). `convert_to_json` prevádza model Pydantic na schému JSON. Pozrite si [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) kde nájdete jeho implementáciu.   

**TypeScript**

Použite `setRequestHandler` s reťazcom metódy `"tools/list"` na nastavenie obslužnej funkcie výpisu:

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

Výborne, teraz máme vyriešený výpis nástrojov. Pozrime sa, ako môžeme spracovať ich volanie.

### -4- Spracovanie volania nástroja

Ak chceme volať nástroj, musíme nastaviť ďalšiu obslužnú funkciu požiadaviek, tentoraz zameranú na spracovanie požiadavky, ktorá určuje, ktorú funkciu treba zavolať a s akými argumentmi.

**Python**

Implementujme funkciu, napríklad `handle_call_tool` a odovzdajme ju serveru ako `on_call_tool=handle_call_tool`. V tejto funkcii musíme zistiť názov nástroja a jeho argumenty a overiť, či sú argumenty pre daný nástroj platné. Argumenty môžeme overiť buď v tejto funkcii, alebo neskôr priamo v nástroji.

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

Prebieha to takto:

- Názov nástroja a jeho argumenty pochádzajú z parametrov požiadavky, `params.name` a `params.arguments`.

- Nástroj sa zavolá pomocou `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Overenie argumentov prebieha vo vlastnosti `handler` , ktorá odkazuje na funkciu. Ak overenie zlyhá, vyvolá sa výnimka. 

A je to. Teraz už dobre rozumieme tomu, ako pomocou servera nízkej úrovne vypisovať a volať nástroje.

Pozrite si [úplný príklad](./code/README.md) tu

## Zadanie

Pridajte nástroj do priečinka nástrojov a jeho indexu. V prípade prostriedkov alebo promptov
pridajte aj príslušné obslužné funkcie a registrácie.

Ako východiskový bod použite [úplné príklady](./code/README.md) .

## Zhrnutie

V tejto kapitole sme si ukázali, ako funguje prístup so serverom nízkej úrovne a ako nám môže pomôcť vytvoriť prehľadnú architektúru, ktorú možno ďalej rozvíjať. Hovorili sme aj o overovaní a ukázali sme si, ako používať knižnice na overovanie a vytvárať schémy na overovanie vstupov.

## Overte si, čo ste sa naučili

Prečo overovať argumenty v obslužnej funkcii nízkej úrovne? Volajúci môže odoslať neplatný vstup;
obslužná funkcia ho musí odmietnuť, namiesto toho, aby predpokladala, že zodpovedá oznámenej schéme.

## Čo ďalej

Vráťte sa na [vzdelávaciu cestu](../README.md#your-learning-path) alebo preskúmajte
[vyžiadanie MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->