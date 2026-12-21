# Speciális szerverhasználat

Ez a lecke a következőt célozza meg: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Haladó; opcionális. **Becsült idő:** 60–120 perc,
a beállítás nélkül. **Előfeltétel:** Szerver létrehozása és tesztelése a
[alapvető tanulási útvonalon](../README.md#your-learning-path).

**Opcionális útvonal:** A [tanulási útvonalról](../README.md#your-learning-path);
majd térjen vissza hozzá, vagy ismerkedjen meg a következővel:
[MRTR-elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Amit megtanul

A magas szintű regisztráció és az alacsony szintű kezelők összehasonlítása, valamint az eszköz
argumentumainak érvényesítése Pydantic vagy Zod segítségével.

Az alábbi kódrészletek a megvalósítás egyes részeit szemléltetik.
A teljes beállításért és a futtatható példákért válassza a következőt:
[Python- vagy TypeScript-útmutató](./code/README.md).

Az MCP SDK-ban kétféle szerver található: a hagyományos szerver és az alacsony szintű szerver. Általában a hagyományos szervert használja, hogy funkciókkal bővítse. Bizonyos esetekben azonban érdemes az alacsony szintű szerverre támaszkodnia, például a következő okokból:

- Jobb architektúra. A hagyományos és az alacsony szintű szerverrel is kialakítható tiszta architektúra, de érvelhetünk amellett, hogy ez az alacsony szintű szerverrel valamivel könnyebb.
- Protokollvezérlés. Az alacsony szintű szerver közvetlenül teszi elérhetővé a típusos kéréskezelőket
  . Az ügyfél által kezdeményezett modellhívásokhoz használja a
  [közvetlen szolgáltatói LLM-klienseket](../03-llm-client/README.md), ne az elavult
  mintavételezés helyett. Nem érzékeny felhasználói bemenethez használja a következőt:
  [MRTR-elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Hagyományos szerver vagy alacsony szintű szerver

Így néz ki egy MCP-szerver létrehozása a hagyományos szerverrel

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

A lényeg, hogy kifejezetten hozzáadja az egyes eszközöket, erőforrásokat vagy promptokat, amelyeket elérhetővé szeretne tenni a szerveren. Ezzel nincs semmi baj.  

### Alacsony szintű szervermegközelítés

Az alacsony szintű megközelítésnél közvetlenül Ön kezeli a protokollmetódusokat. Az ebben a példában szereplő
eszközökhöz két kezelőt kell definiálni:

- Az összes eszköz felsorolása. Egyetlen függvény felelne az eszközök felsorolására irányuló összes kérés kezeléséért.
- Az összes eszközhívás kezelése. Itt is egyetlen függvény kezeli az eszközre irányuló hívásokat.

Ez kevesebb munkának hangzik, igaz? Tehát eszköz regisztrálása helyett csak arról kell gondoskodnom, hogy az eszköz szerepeljen az összes eszköz felsorolásakor, és hogy meghívódjon, amikor beérkezik egy eszközhívásra irányuló kérés. 

Nézzük meg, hogyan néz ki most a kód:

**Python:** Az SDK 2.x verziójában (`mcp>=2.3.0,<3`)az aszinkron kezelőket a
`Server` konstruktorba kell átadni. Mindegyik kérési kontextust és típusos paramétereket kap,
és teljes eredményobjektumot ad vissza. A gyakorlatban látható
[a felsorolást kezelő függvény](#-3--handle-tool-listing).

A [TypeScriptben megadott felsorolást kezelő függvény](#-3--handle-tool-listing) ugyanabban a
gyakorlatban található.

Ezek a kezelők az eszközök definícióit adják vissza. Minden eszköznek van neve és bemeneti
sémája; a Python-gyakorlat leírást is tartalmaz. A definíciók külön mappában is
lehetnek, például:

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

Nagyszerű, így egészen letisztult architektúrát alakíthatunk ki.

És mi a helyzet az eszközhívásokkal? Ugyanez az elképzelés: egy kezelő hívja meg a kívánt eszközt? Igen, pontosan, íme a hozzá tartozó kód:

**Python:** Lásd [a híváskezelőt](#-4--handle-calling-a-tool) a gyakorlatban.
Kiválasztja a megadott nevű eszközt, érvényesíti az argumentumait, és eszközeredményt ad vissza.

A [TypeScript-példa](#-3--handle-tool-listing) mindkét kezelőt tartalmazza:
megkeresi a megadott nevű eszközt, érvényesíti az argumentumokat, majd meghívja az eszköz visszahívási függvényét.

## A megközelítés továbbfejlesztése érvényesítéssel

Az eszközkezelőknek a kapott argumentumokat is érvényesíteniük kell. A Python ebben a példában a
Pydanticet, a TypeScript pedig a Zodot használja. A cél a következő:

- A funkció létrehozásának logikáját ((eszköz, erőforrás vagy prompt)) áthelyezni a saját mappájába.
- Olyan megoldást hozzáadni, amely érvényesíti a beérkező kéréseket, például egy eszköz meghívására irányuló kérést.

### Funkció létrehozása

A funkciókhoz különböző kötelező mezők tartoznak. Az [eszközökkel foglalkozó gyakorlat](#-2--creating-a-tool)
egy `add` eszközt és annak bemeneti sémáját definiálja. A Python-kezelő a
Pydantic segítségével érvényesíti az argumentumokat; az érvényesítési hibát a
híváskezelő jelzi az ügyfélnek.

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

A [TypeScript-híváskezelő](#-3--handle-tool-listing) az eszköz Zod-sémájával elemzi a beérkező
argumentumokat, mielőtt meghívná az eszköz visszahívási függvényét. Ez
elválasztja az érvényesítést és az eszközlogikát a szerver kéréskezelőitől.

## Gyakorlat: Alacsony szintű szerver létrehozása

Ebben a gyakorlatban a következőket fogjuk elvégezni:

1. Alacsony szintű szerver létrehozása, amely kezeli az eszközök felsorolását és hívását.
1. Továbbfejleszthető architektúra megvalósítása.
1. Érvényesítés hozzáadása annak biztosítására, hogy az eszközhívások megfelelően legyenek ellenőrizve.

### -1- Architektúra kialakítása

Elsőként olyan architektúrára van szükségünk, amely lehetővé teszi a bővítést, ahogy egyre több funkciót adunk hozzá. Így néz ki:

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

Most már kialakítottunk egy olyan architektúrát, amelyben könnyen adhatunk hozzá új eszközöket az eszközök mappájához. Kövesse ezt a mintát, ha almapparancsokat szeretne létrehozni az erőforrások és promptok számára.

### -2- Eszköz létrehozása

Nézzük meg, hogyan hozunk létre egy eszközt. Először a saját *eszköz* almappájában kell létrehozni, például így:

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

A `add` szótár tartalmazza a nevet, a leírást, a bemeneti sémát és a kezelőt.

Emellett van egy *schema.py* fájl is, amelyben meghatározzuk az eszköz által használt bemeneti sémát:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Az *__init__.py* fájlt is ki kell töltenünk, hogy az eszközök mappáját modulként kezelje a rendszer. Emellett az alábbiak szerint elérhetővé kell tennünk a benne lévő modulokat:

```python
from .add import add

tools = {
  add["name"] : add
}
```

További eszközök hozzáadásakor ezt a fájlt is bővíthetjük.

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

Itt egy tulajdonságokból álló szótárat hozunk létre:

- name – az eszköz neve.
- rawSchema – a Zod-séma, amelyet az eszköz meghívására irányuló beérkező kérések érvényesítésére használunk.
- inputSchema – az eszközök felsorolásakor az ügyfeleknek közzétett JSON-séma.
- callback – az eszköz meghívására szolgál.

A `schema.ts` fájl definiálja a bemeneti sémát:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

A `index.ts` fájl összegyűjti a szerver eszközeit:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Nagyszerű, folytassuk az eszközök felsorolásának kezelésével.

### -3- Eszközök felsorolásának kezelése

Ezután az eszközeink felsorolásának kezeléséhez be kell állítanunk egy kéréskezelőt. A következőket kell hozzáadnunk a szerverfájlhoz:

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

Itt megvalósítjuk a `handle_list_tools` függvényt, majd a szervernek adjuk át `on_list_tools=handle_list_tools`értékként. Ennek a függvénynek kell előállítania az eszközök listáját. Figyeljük meg, hogy minden eszköznek névvel, leírással és bemeneti sémával kell rendelkeznie (`input_schema` Pythonban, `inputSchema` a továbbított adatok között). `convert_to_json` a Pydantic-modellt JSON-sémává alakítja; a megvalósításért lásd a [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) fájlt.   

**TypeScript**

Használja a `setRequestHandler` metódust a következő szöveggel: `"tools/list"` a felsoroláskezelő telepítéséhez:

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

Nagyszerű, az eszközök felsorolását már megoldottuk; nézzük meg, hogyan hívhatjuk meg őket.

### -4- Eszközhívás kezelése

Egy eszköz meghívásához egy másik kéréskezelőt kell beállítanunk, ezúttal olyat, amely a meghívandó funkciót és az argumentumokat megadó kérést kezeli.

**Python**

Valósítsunk meg egy ehhez hasonló függvényt: `handle_call_tool` és adjuk át a szervernek `on_call_tool=handle_call_tool`értékként. A függvényen belül ki kell nyernünk az eszköz nevét és argumentumát, majd ellenőriznünk kell, hogy az argumentumok érvényesek-e az adott eszközhöz. Az argumentumokat ebben a függvényben vagy lejjebb, magában az eszközben is érvényesíthetjük.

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

Így működik:

- Az eszköz neve és argumentumai a kérés paramétereiből származnak, `params.name` és `params.arguments`.

- az eszköz meghívása a `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`tulajdonságon keresztül történik. Az argumentumok érvényesítését az a függvény végzi, amelyre ez a tulajdonság hivatkozik; hiba esetén kivételt vált ki. `handler` Így már teljes képet kaptunk arról, hogyan lehet alacsony szintű szerverrel felsorolni és meghívni az eszközöket. 

Tekintse meg a

teljes példát [itt](./code/README.md) Feladat

## Adjon hozzá egy eszközt az eszközök mappájához és annak indexéhez. Erőforrások vagy promptok esetén

adja hozzá a megfelelő kezelőket és regisztrációkat is.
Használja kiindulási alapként a

teljes példákat [.](./code/README.md) Összefoglalás

## Ebben a fejezetben áttekintettük az alacsony szintű szervermegközelítést, és azt, hogyan segíthet egy jól felépített, továbbfejleszthető architektúra kialakításában. Az érvényesítésről is szó esett, és bemutattuk, hogyan használhatók érvényesítési könyvtárak a bemenetek ellenőrzésére szolgáló sémák létrehozásához.

Ellenőrizze tudását

## Miért kell az argumentumokat érvényesíteni egy alacsony szintű kezelőben? A hívó fél érvénytelen bemenetet küldhet;

a kezelőnek ezt el kell utasítania, nem pedig abból kiindulnia, hogy megfelel a közzétett sémának.
Mi következik?

## Térjen vissza ide:

a tanulási útvonal [vagy ismerkedjen meg a következővel:](../README.md#your-learning-path) MRTR-elicitation
[.](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->