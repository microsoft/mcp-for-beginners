# Serveri edasijõudnud kasutus

See õppetund põhineb spetsifikatsioonil [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Edasijõudnutele; valikuline. **Hinnanguline kestus:** 60–120 minutit, arvestamata
seadistamist. **Eeldus:** Serveri loomine ja testimine
[põhiõpperajal](../README.md#your-learning-path).

**Valikuline õpperada:** Alusta siit: [õpperada](../README.md#your-learning-path);
seejärel naase selle juurde või tutvu
[MRTR-i andmepäringuga](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Mida õpid

Võrdle kõrgtaseme registreerimist madalataseme töötlejatega ja valideeri tööriista
argumente Pydantici või Zodiga.

Allolevad koodilõigud illustreerivad teostuse üksikuid osi.
Täieliku seadistuse ja käivitatavate näidete jaoks vali
[Pythoni või TypeScripti juhend](./code/README.md).

MCP SDK-s on kahte tüüpi servereid: tavaline server ja madalataseme server. Tavaliselt kasutad funktsioonide lisamiseks tavalist serverit. Mõnel juhul soovid aga kasutada madalataseme serverit, näiteks järgmistel põhjustel:

- Parem arhitektuur. Nii tavalise kui ka madalataseme serveriga on võimalik luua puhas arhitektuur, kuid võib väita, et madalataseme serveriga on see veidi lihtsam.
- Protokolli juhtimine. Madalataseme server pakub tüübistatud päringutöötlejaid
  otse. Kliendi hallatavate mudelikutsete jaoks kasuta
  [otse teenusepakkujaga ühenduvaid LLM-kliente](../03-llm-client/README.md), mitte aegunud
  Näidiste võtmine. Mittetundlike kasutajasisendite jaoks kasuta
  [MRTR-i andmepäringut](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tavaline server vs. madalataseme server

Tavalise serveriga MCP-serveri loomine näeb välja järgmine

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

Põhimõte on see, et lisad selgesõnaliselt iga tööriista, ressursi või viiba, mida soovid serverisse lisada. Selles pole midagi halba.  

### Madalataseme serveri lähenemine

Madalataseme lähenemise korral käsitled protokolli meetodeid otse. Näites toodud
tööriistade jaoks defineeri kaks töötlejat:

- Kõigi tööriistade loetlemine. Üks funktsioon vastutab kõigi tööriistade loetlemise katsete eest.
- Kõigi tööriistade väljakutsete käsitlemine. Ka siin tegeleb tööriistale tehtud kutsetega vaid üks funktsioon

See kõlab nii, et tööd võib olla vähem, eks? Seega ei pea ma tööriista registreerima, vaid pean lihtsalt tagama, et tööriist oleks kõigi tööriistade loendis ja et seda kutsutaks siis, kui saabub tööriista väljakutse päring. 

Vaatame, milline kood nüüd välja näeb:

**Python:** SDK versioonis 2.x (`mcp>=2.3.0,<3`)anna asünkroonsed töötlejad üle
`Server` konstruktorile. Iga töötleja saab päringu konteksti ja tüübistatud parameetrid
ning tagastab täieliku tulemuseobjekti. Harjutuses on näidatud
[loendi töötlejat](#-3--handle-tool-listing).

Sama [TypeScripti loendi töötleja](#-3--handle-tool-listing) on esitatud samas
harjutuses.

Need töötlejad tagastavad tööriistade definitsioonid. Igal tööriistal on nimi ja sisendi
skeem; Pythoni harjutuses on lisatud ka kirjeldus. Definitsioonid võivad
asuda eraldi kaustas, näiteks:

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

Väga hea, meie arhitektuur võib nüüd olla üsna puhas.

Aga tööriistade väljakutsumine? Kas see käib samamoodi, ühe töötlejaga, mis kutsub välja ükskõik millise tööriista? Jah, täpselt. Siin on selle kood:

**Python:** Vaata [väljakutse töötlejat](#-4--handle-calling-a-tool) harjutuses.
See valib nime järgi tööriista, valideerib selle argumendid ja tagastab tööriista tulemuse.

Siin on [TypeScripti näide](#-3--handle-tool-listing) mõlema töötlejaga: see
leiab nime järgi tööriista, valideerib argumendid ja kutsub välja tagasihelistuse.

## Lähenemise täiustamine valideerimisega

Tööriistatöötlejad peavad valideerima ka neile saabuvad argumendid. Selles näites kasutab Python
Pydanticut ja TypeScript Zodi. Eesmärk on:

- Paigutada funktsiooni loomise loogika (tööriista, ressursi või viiba jaoks) selleks ette nähtud kausta.
- Lisada viis sissetuleva päringu valideerimiseks, näiteks tööriista väljakutsumise korral.

### Funktsiooni loomine

Funktsioonidel on erinevad kohustuslikud väljad. Tööriista [harjutuses](#-2--creating-a-tool)
määratletakse `add` tööriist ja selle sisendskeem. Pythoni töötleja valideerib selle
argumendid Pydanticuga; valideerimisveast antakse kliendile teada
väljakutse töötleja kaudu.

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

TypeScripti [väljakutse töötleja](#-3--handle-tool-listing) parsib saabuvad
argumendid tööriista Zodi skeemiga enne tagasihelistuse käivitamist. Nii
on valideerimine ja tööriista loogika serveri päringutöötlejatest eraldatud.

## Harjutus: madalataseme serveri loomine

Selles harjutuses teeme järgmist:

1. Loome madalataseme serveri, mis käsitleb tööriistade loetlemist ja väljakutsumist.
1. Rakendame arhitektuuri, millele saab edasi ehitada.
1. Lisame valideerimise, et tagada tööriistakutsete korrektne valideerimine.

### -1- Arhitektuuri loomine

Esimene asi, millega peame tegelema, on arhitektuur, mis aitab meil funktsioonide lisamisel skaleeruda. See näeb välja järgmiselt:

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

Nüüd oleme loonud arhitektuuri, mis võimaldab tööriistade kausta hõlpsalt uusi tööriistu lisada. Soovi korral järgi seda eeskuju, et lisada alamkaustad ressursside ja viipade jaoks.

### -2- Tööriista loomine

Vaatame järgmisena, kuidas tööriista luua. Kõigepealt tuleb see luua oma *tööriista* alamkaustas, näiteks nii:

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

Sõnastik `add` sisaldab nime, kirjeldust, sisendskeemi ja töötlejat.

Lisaks on olemas fail *schema.py* mida kasutatakse tööriista sisendskeemi määratlemiseks:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Samuti peame täitma faili *__init__.py* et tööriistade kausta käsitletaks moodulina. Lisaks peame selle moodulid järgmiselt avalikustama:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Saame seda faili täiendada, kui lisame uusi tööriistu.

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

Siin loome sõnastiku, mis koosneb järgmistest omadustest:

- name – tööriista nimi.
- rawSchema – Zodi skeem, mida kasutatakse sellesse tööriista tehtavate sissetulevate päringute valideerimiseks.
- inputSchema – JSON-skeem, mida klientidele tööriistade loetlemisel tutvustatakse.
- callback – seda kasutatakse tööriista käivitamiseks.

Fail `schema.ts` määratleb sisendskeemi:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Fail `index.ts` koondab serveri tööriistad:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Suurepärane, liigume nüüd edasi tööriistade loetlemise käsitlemise juurde.

### -3- Tööriistade loetlemise käsitlemine

Tööriistade loetlemise käsitlemiseks peame järgmisena seadistama päringutöötleja. Siin on, mida peame serverifaili lisama:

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

Siin rakendame funktsiooni `handle_list_tools` ja anname selle hiljem serverile üle kui `on_list_tools=handle_list_tools`. Selles funktsioonis peame koostama tööriistade loendi. Pane tähele, et igal tööriistal peab olema nimi, kirjeldus ja sisendskeem (`input_schema` Pythonis `inputSchema` juhtmeedastusel). `convert_to_json` teisendab Pydantici mudeli JSON-skeemiks; teostust vaata failist [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Kasuta `setRequestHandler` meetodiga stringi `"tools/list"` loetlemise töötleja paigaldamiseks:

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

Suurepärane, nüüd oleme tööriistade loetlemise osa lahendanud. Vaatame järgmisena, kuidas tööriistu välja kutsuda.

### -4- Tööriista väljakutse käsitlemine

Tööriista väljakutsumiseks peame seadistama veel ühe päringutöötleja, mis keskendub päringutele, milles määratakse, millist funktsiooni milliste argumentidega välja kutsuda.

**Python**

Rakendame funktsiooni, näiteks `handle_call_tool` ja anname selle serverile üle kui `on_call_tool=handle_call_tool`. Selles funktsioonis peame eraldama tööriista nime ja argumendid ning tagama, et vastava tööriista argumendid oleksid kehtivad. Argumente saame valideerida selles funktsioonis või allpool tegeliku tööriista juures.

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

Toimub järgmiselt:

- Tööriista nimi ja argumendid pärinevad päringu parameetritest `params.name` ning `params.arguments`.

- Tööriist kutsutakse välja omadusega `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Argumentide valideerimine toimub `handler` omaduse kaudu, mis viitab funktsioonile; valideerimise nurjumisel tekitatakse erand. 

Nüüd mõistame täielikult, kuidas madalataseme serveriga tööriistu loetleda ja välja kutsuda.

Vaata [täielikku näidet](./code/README.md) siit

## Ülesanne

Lisa tööriistade kausta tööriist ja lisa see ka registrisse. Ressursside või viipade puhul
lisa ka vastavad töötlejad ja registreeringud.

Kasuta [täielikke näiteid](./code/README.md) lähtepunktina.

## Kokkuvõte

Selles peatükis nägime, kuidas madalataseme serveri lähenemine toimib ja kuidas see aitab luua korraliku arhitektuuri, mida saab edasi arendada. Arutasime ka valideerimist ning näitasime, kuidas kasutada valideerimisteeke sisendite valideerimiseks mõeldud skeemide loomiseks.

## Kontrolli oma arusaamist

Miks valideerida argumente madalataseme töötlejas? Väljakutsuja võib saata vigased sisendid;
töötleja peab need tagasi lükkama, mitte eeldama, et need vastavad reklaamitud skeemile.

## Järgmisena

Naase [õpperajale](../README.md#your-learning-path) või tutvu
[MRTR-i andmepäringuga](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->