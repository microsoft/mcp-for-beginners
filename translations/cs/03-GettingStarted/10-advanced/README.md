# Pokročilé použití serveru

Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Pokročilá; nepovinné. **Odhadovaný čas:** 60–120 minut, bez
nastavení. **Předpoklad:** Sestavte a otestujte server v
[základní vzdělávací cestě](../README.md#your-learning-path).

**Nepovinná cesta:** Z [vzdělávací cesty](../README.md#your-learning-path);
a pak se k ní vraťte nebo prozkoumejte
[vyžádání MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Co se naučíte

Porovnat registraci na vysoké úrovni s obslužnými funkcemi na nízké úrovni a ověřovat argumenty nástrojů
pomocí Pydantic nebo Zod.

Následující úryvky kódu ilustrují jednotlivé části implementace.
Úplné pokyny k nastavení a spustitelné příklady najdete v příručce pro
[Python nebo TypeScript](./code/README.md).

V MCP SDK jsou k dispozici dva různé typy serverů: běžný server a server nízké úrovně. Obvykle byste k přidávání funkcí použili běžný server. V některých případech se ale chcete spolehnout na server nízké úrovně, například když jde o:

- Lepší architekturu. Čistou architekturu lze vytvořit s běžným serverem i serverem nízké úrovně, ale dá se tvrdit, že se serverem nízké úrovně je to o něco snazší.
- Řízení protokolu. Server nízké úrovně zpřístupňuje typované obslužné funkce požadavků
  přímo. Pro volání modelu řízená klientem použijte
  [klienty LLM pro přímé volání poskytovatele](../03-llm-client/README.md), nikoli zastaralé
  Vzorkování. Pro necitlivé uživatelské vstupy použijte
  [vyžádání MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Běžný server vs. server nízké úrovně

Takhle vypadá vytvoření serveru MCP pomocí běžného serveru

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

Jde o to, že každý nástroj, prostředek nebo výzvu, které má server obsahovat, přidáte výslovně. Není na tom nic špatného.  

### Přístup se serverem nízké úrovně

U přístupu na nízké úrovni obsluhujete metody protokolu přímo. Pro
nástroje v tomto příkladu definujte dvě obslužné funkce:

- Výpis všech nástrojů. Jedna funkce bude zodpovídat za všechny požadavky na výpis nástrojů.
- Obsloužení volání všech nástrojů. I zde volání nástroje obsluhuje jediná funkce

Zní to, že by to mohlo vyžadovat méně práce, že? Místo registrace nástroje tedy stačí zajistit, aby byl uveden při výpisu všech nástrojů a aby se zavolal při přijetí požadavku na jeho zavolání. 

Podívejme se, jak teď vypadá kód:

**Python:** V SDK 2.x (`mcp>=2.3.0,<3`), předejte asynchronní obslužné funkce
`Server` konstruktoru. Každá obdrží kontext požadavku a typované parametry
a vrátí úplný objekt výsledku. Cvičení ukazuje
[obslužnou funkci výpisu](#-3--handle-tool-listing).

Obslužná funkce výpisu [v TypeScriptu](#-3--handle-tool-listing) je uvedena ve stejném
cvičení.

Tyto obslužné funkce vracejí definice nástrojů. Každý nástroj má název a vstupní
schéma; cvičení v Pythonu obsahuje také popis. Definice mohou být
uloženy v samostatné složce, například:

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

Skvělé, naše architektura tak může být pěkně přehledná.

A co volání nástrojů? Funguje to stejně, tedy jedna obslužná funkce pro volání libovolného nástroje? Ano, přesně tak. Tady je kód:

**Python:** Podívejte se na [obslužnou funkci volání](#-4--handle-calling-a-tool) ve cvičení.
Vybere pojmenovaný nástroj, ověří jeho argumenty a vrátí výsledek nástroje.

Příklad v [TypeScriptu](#-3--handle-tool-listing) obsahuje obě obslužné funkce:
vyhledá pojmenovaný nástroj, ověří argumenty a zavolá jeho zpětné volání.

## Vylepšení přístupu pomocí validace

Obslužné funkce nástrojů musí také ověřovat přijaté argumenty. V tomto příkladu se v Pythonu používá
Pydantic a v TypeScriptu Zod. Cílem je:

- Přesunout logiku vytváření funkce (nástroje, prostředku nebo výzvy) do její vyhrazené složky.
- Přidat způsob ověření příchozího požadavku, například na zavolání nástroje.

### Vytvoření funkce

Funkce mají různé povinné položky. Cvičení s [nástrojem](#-2--creating-a-tool)
definuje `add` nástroj a jeho vstupní schéma. Obslužná funkce v Pythonu ověřuje jeho
argumenty pomocí Pydantic; chyba validace se klientovi oznamuje prostřednictvím
obslužné funkce volání.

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

Obslužná funkce volání v [TypeScriptu](#-3--handle-tool-listing) zpracuje příchozí
argumenty pomocí schématu Zod daného nástroje, než zavolá jeho zpětné volání. Tím se
odděluje validace a logika nástroje od obslužných funkcí požadavků serveru.

## Cvičení: Vytvoření serveru nízké úrovně

V tomto cvičení provedeme následující:

1. Vytvoříme server nízké úrovně, který obsluhuje výpis a volání nástrojů.
1. Implementujeme architekturu, na které lze dále stavět.
1. Přidáme validaci, abychom zajistili správné ověřování volání nástrojů.

### -1- Vytvoření architektury

Nejprve musíme vyřešit architekturu, která nám umožní škálovat při přidávání dalších funkcí. Vypadá takto:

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

Nyní máme připravenou architekturu, která nám umožní snadno přidávat nové nástroje do složky tools. Podle tohoto vzoru můžete přidat podadresáře pro prostředky a výzvy.

### -2- Vytvoření nástroje

Dále se podívejme, jak vytvořit nástroj. Nejprve je třeba vytvořit jej v jeho *podadresáři nástroje* takto:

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

Slovník `add` obsahuje název, popis, vstupní schéma a obslužnou funkci.

K dispozici je také *schema.py* který slouží k definování vstupního schématu našeho nástroje:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Je také třeba vyplnit soubor *__init__.py* aby byla složka tools považována za modul. Kromě toho je třeba zpřístupnit moduly v ní obsažené, například takto:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Tento soubor můžeme postupně doplňovat při přidávání dalších nástrojů.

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

Zde vytvoříme slovník s těmito vlastnostmi:

- name – název nástroje.
- rawSchema – schéma Zod, které se použije k ověření příchozích požadavků na zavolání tohoto nástroje.
- inputSchema – schéma JSON, které se zpřístupňuje klientům při výpisu nástrojů.
- callback – slouží k vyvolání nástroje.

Soubor `schema.ts` definuje vstupní schéma:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Soubor `index.ts` shromažďuje nástroje pro server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Výborně, teď můžeme přejít k obsluze výpisu nástrojů.

### -3- Obsluha výpisu nástrojů

Abychom obsloužili výpis nástrojů, musíme nastavit obslužnou funkci požadavku. Do souboru serveru je třeba přidat následující:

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

Zde implementujeme funkci `handle_list_tools` a později ji serveru předáme jako `on_list_tools=handle_list_tools`. V této funkci musíme vytvořit seznam nástrojů. Všimněte si, že každý nástroj musí mít název, popis a vstupní schéma (`input_schema` v Pythonu, `inputSchema` při přenosu). `convert_to_json` převede model Pydantic na schéma JSON; jeho implementaci najdete v [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Použijte `setRequestHandler` s řetězcem metody `"tools/list"` k nastavení obslužné funkce výpisu:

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

Skvělé, výpis nástrojů máme vyřešený. Podívejme se, jak můžeme nástroje volat.

### -4- Obsluha volání nástroje

Pro volání nástroje musíme nastavit další obslužnou funkci, tentokrát zaměřenou na zpracování požadavku, který určuje, kterou funkci zavolat a s jakými argumenty.

**Python**

Implementujme funkci, například `handle_call_tool` a předejme ji serveru jako `on_call_tool=handle_call_tool`. V této funkci musíme zjistit název nástroje a jeho argumenty a ověřit, zda jsou pro daný nástroj platné. Argumenty můžeme ověřit v této funkci nebo později přímo v nástroji.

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

Průběh je následující:

- Název nástroje a jeho argumenty pocházejí z parametrů požadavku, `params.name` a `params.arguments`.

- Nástroj se zavolá pomocí `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. K ověření argumentů dochází ve `handler` vlastnosti, která odkazuje na funkci; pokud se ověření nezdaří, vyvolá se výjimka. 

A je to, nyní víme, jak pomocí serveru nízké úrovně vypisovat a volat nástroje.

Podívejte se na [úplný příklad](./code/README.md) zde

## Úkol

Přidejte nástroj do složky tools a do jejího indexu. U prostředků nebo výzev
přidejte také příslušné obslužné funkce a registrace.

Použijte [úplné příklady](./code/README.md) jako výchozí bod.

## Shrnutí

V této kapitole jsme se seznámili s fungováním přístupu se serverem nízké úrovně a s tím, jak nám může pomoci vytvořit přehlednou architekturu, na které lze dále stavět. Probrali jsme také validaci a ukázali jsme si, jak pomocí validačních knihoven vytvářet schémata pro ověřování vstupů.

## Ověřte si znalosti

Proč ověřovat argumenty v obslužné funkci nízké úrovně? Volající může odeslat neplatný vstup;
obslužná funkce jej musí odmítnout, nikoli předpokládat, že odpovídá inzerovanému schématu.

## Co dál

Vraťte se na [vzdělávací cestu](../README.md#your-learning-path) nebo prozkoumejte
[vyžádání MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->