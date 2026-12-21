# Matumizi ya kina ya seva

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha juu; si lazima. **Makadirio ya muda:** Dakika 60–120, bila kujumuisha
usanidi. **Sharti la awali:** Jenga na ujaribu seva katika
[njia kuu ya kujifunza](../README.md#your-learning-path).

**Njia ya hiari:** Kutoka [njia ya kujifunza](../README.md#your-learning-path);
kisha urudi humo au uchunguze
[uchochezi wa MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Utajifunza nini

Linganisha usajili wa kiwango cha juu na vishughulikiaji vya kiwango cha chini, na uthibitishe hoja za zana
ukitumia Pydantic au Zod.

Vipande vya msimbo vilivyo hapa chini vinaonyesha sehemu mahususi za utekelezaji.
Kwa usanidi kamili na mifano inayoweza kuendeshwa, chagua mwongozo wa
[Python au TypeScript](./code/README.md).

Kuna aina mbili tofauti za seva zinazotolewa katika MCP SDK: seva ya kawaida na seva ya kiwango cha chini. Kwa kawaida, ungetumia seva ya kawaida kuongeza vipengele. Hata hivyo, katika baadhi ya hali, unaweza kutaka kutegemea seva ya kiwango cha chini, kwa mfano:

- Muundo bora zaidi. Inawezekana kuunda usanifu safi kwa kutumia seva ya kawaida na seva ya kiwango cha chini, lakini kuna hoja kwamba ni rahisi kidogo kutumia seva ya kiwango cha chini.
- Udhibiti wa itifaki. Seva ya kiwango cha chini hutoa vishughulikiaji vya maombi vilivyo na aina
  moja kwa moja. Kwa miito ya modeli inayomilikiwa na mteja, tumia
  [wateja wa LLM wa mtoa huduma wa moja kwa moja](../03-llm-client/README.md), si zile zilizopitwa na wakati
  Uchukuaji sampuli. Kwa ingizo la mtumiaji lisilo nyeti, tumia
  [uchochezi wa MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Seva ya kawaida dhidi ya seva ya kiwango cha chini

Hivi ndivyo uundaji wa MCP Server unavyoonekana kwa kutumia seva ya kawaida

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

Jambo kuu ni kwamba unaongeza waziwazi kila zana, nyenzo au kidokezo unachotaka seva iwe nacho. Hakuna tatizo na hilo.  

### Mbinu ya seva ya kiwango cha chini

Kwa mbinu ya kiwango cha chini, unashughulikia mbinu za itifaki moja kwa moja. Kwa
zana katika mfano huu, fafanua vishughulikiaji viwili:

- Kuorodhesha zana zote. Kitendaji kimoja kitawajibika kwa majaribio yote ya kuorodhesha zana.
- Kushughulikia miito ya zana zote. Hapa pia, kuna kitendaji kimoja tu kinachoshughulikia miito ya zana

Hiyo inaonekana kana kwamba huenda ikahitaji kazi kidogo, sivyo? Kwa hiyo badala ya kusajili zana, nahitaji tu kuhakikisha kwamba zana imeorodheshwa ninapoorodhesha zana zote na kwamba inaitwa kunapokuwa na ombi la kuiita. 

Hebu tuangalie jinsi msimbo unavyoonekana sasa:

**Python:** Katika SDK 2.x (`mcp>=2.3.0,<3`), pitisha vishughulikiaji vya async kwa
`Server` kijenzi. Kila kimoja hupokea muktadha wa ombi na vigezo vyenye aina
na kurejesha kipengee kamili cha matokeo. Zoezi linaonyesha
[kishughulikiaji cha uorodheshaji](#-3--handle-tool-listing).

Kishughulikiaji cha uorodheshaji cha [TypeScript](#-3--handle-tool-listing) kinaonekana katika zoezi
hilo hilo.

Vishughulikiaji hivi hurejesha ufafanuzi wa zana. Kila zana ina jina na
mpangilio wa ingizo; zoezi la Python pia linajumuisha maelezo. Ufafanuzi unaweza
kuwekwa katika folda tofauti, kwa mfano:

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

Vizuri, usanifu wetu unaweza kuundwa kwa namna iliyo safi kabisa.

Vipi kuhusu kuita zana? Je, wazo ni lilelile—kishughulikiaji kimoja cha kuita zana yoyote? Ndiyo, hasa. Huu hapa msimbo wa kufanya hivyo:

**Python:** Tazama [kishughulikiaji cha miito](#-4--handle-calling-a-tool) katika zoezi.
Huchagua zana iliyotajwa, huthibitisha hoja zake na kurejesha matokeo ya zana.

Mfano wa [TypeScript](#-3--handle-tool-listing) unajumuisha vishughulikiaji vyote viwili:
hutafuta zana iliyotajwa, huthibitisha hoja zake na kuita kitendaji chake cha urejeshaji.

## Kuboresha mbinu kwa kutumia uthibitishaji

Vishughulikiaji vya zana lazima pia vithibitishe hoja vinazopokea. Katika mfano huu, Python hutumia
Pydantic, na TypeScript hutumia Zod. Lengo ni:

- Kuhamisha mantiki ya kuunda kipengele (cha zana, nyenzo au kidokezo) kwenda kwenye folda yake maalumu.
- Kuongeza njia ya kuthibitisha ombi linaloingia, kwa mfano ombi la kuita zana.

### Kuunda kipengele

Vipengele vina sehemu zinazohitajika tofauti. Zoezi la [zana](#-2--creating-a-tool)
linafafanua `add` zana na mpangilio wake wa ingizo. Kishughulikiaji cha Python huthibitisha
hoja zake kwa Pydantic; hitilafu ya uthibitishaji huripotiwa kwa mteja na
kishughulikiaji cha miito.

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

Kishughulikiaji cha miito cha [TypeScript](#-3--handle-tool-listing) huchanganua hoja zinazoingia
kwa kutumia mpangilio wa Zod wa zana kabla ya kuita kitendaji chake cha urejeshaji. Hii
hutenganisha uthibitishaji na mantiki ya zana na vishughulikiaji vya maombi vya seva.

## Zoezi: Kuunda seva ya kiwango cha chini

Katika zoezi hili, tutafanya yafuatayo:

1. Kuunda seva ya kiwango cha chini inayoshughulikia uorodheshaji na miito ya zana.
1. Kutekeleza usanifu ambao unaweza kuendeleza.
1. Kuongeza uthibitishaji ili kuhakikisha miito ya zana zako inathibitishwa ipasavyo.

### -1- Kuunda usanifu

Jambo la kwanza tunalohitaji kushughulikia ni usanifu utakaotusaidia kupanua mfumo tunapoongeza vipengele zaidi. Hivi ndivyo unavyoonekana:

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

Sasa tumeweka usanifu unaohakikisha kwamba tunaweza kuongeza zana mpya kwa urahisi kwenye folda ya zana. Jisikie huru kufuata mpangilio huu ili kuongeza folda ndogo za nyenzo na vidokezo.

### -2- Kuunda zana

Tuone jinsi ya kuunda zana. Kwanza, inahitaji kuundwa katika folda yake ya *zana* ndogo, kama hivi:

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

Kamusi ya `add` ina jina, maelezo, mpangilio wa ingizo na kishughulikiaji.

Pia kuna *schema.py* ambayo hutumika kufafanua mpangilio wa ingizo unaotumiwa na zana yetu:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Pia tunahitaji kujaza *__init__.py* ili kuhakikisha kwamba folda ya zana inachukuliwa kama moduli. Zaidi ya hayo, tunahitaji kufichua moduli zilizo ndani yake hivi:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Tunaweza kuendelea kuongeza kwenye faili hii tunapoongeza zana zaidi.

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

Hapa tunaunda kamusi yenye sifa zifuatazo:

- name, hili ndilo jina la zana.
- rawSchema, huu ndio mpangilio wa Zod, utatumika kuthibitisha maombi yanayoingia ya kuita zana hii.
- inputSchema, huu ndio mpangilio wa JSON unaotangazwa kwa wateja wanapoorodhesha zana.
- callback, hiki hutumika kuita zana.

Faili ya `schema.ts` hufafanua mpangilio wa ingizo:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Faili ya `index.ts` hukusanya zana za seva:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Vizuri, sasa tuendelee kushughulikia uorodheshaji wa zana zetu.

### -3- Kushughulikia uorodheshaji wa zana

Kisha, ili kushughulikia uorodheshaji wa zana zetu, tunahitaji kuweka kishughulikiaji cha ombi. Haya ndiyo tunayohitaji kuongeza kwenye faili yetu ya seva:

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

Hapa, tunatekeleza kitendaji `handle_list_tools` na baadaye kukikabidhi kwa seva kama `on_list_tools=handle_list_tools`. Katika kitendaji hiki, tunahitaji kutoa orodha ya zana. Kumbuka kwamba kila zana inahitaji kuwa na jina, maelezo na mpangilio wa ingizo (`input_schema` katika Python, `inputSchema` kwenye waya). `convert_to_json` hubadilisha modeli ya Pydantic kuwa mpangilio wa JSON; tazama [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) kwa utekelezaji wake.   

**TypeScript**

Tumia `setRequestHandler` pamoja na mfuatano wa mbinu `"tools/list"` ili kusakinisha kishughulikiaji cha uorodheshaji:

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

Vizuri, sasa tumekamilisha sehemu ya kuorodhesha zana. Tuangalie jinsi tunavyoweza kuita zana.

### -4- Kushughulikia mwito wa zana

Ili kuita zana, tunahitaji kuweka kishughulikiaji kingine cha ombi, safari hii kikilenga kushughulikia ombi linalobainisha kipengele cha kuita na hoja za kutumia.

**Python**

Hebu tutekeleze kitendaji kama `handle_call_tool` na kukikabidhi kwa seva kama `on_call_tool=handle_call_tool`. Ndani ya kitendaji hicho, tunahitaji kubaini jina la zana na hoja zake, na kuhakikisha kwamba hoja hizo ni sahihi kwa zana husika. Tunaweza kuthibitisha hoja katika kitendaji hiki au baadaye ndani ya zana yenyewe.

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

Hivi ndivyo inavyofanya kazi:

- Jina la zana na hoja zake hutoka kwenye vigezo vya ombi, `params.name` na `params.arguments`.

- Zana huitwa kwa kutumia `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Uthibitishaji wa hoja hufanyika katika sifa ya `handler` inayoelekeza kwenye kitendaji; ikiwa uthibitishaji hautafaulu, itatupa hitilafu. 

Basi, sasa tunaelewa kikamilifu jinsi ya kuorodhesha na kuita zana kwa kutumia seva ya kiwango cha chini.

Tazama [mfano kamili](./code/README.md) hapa

## Zoezi

Ongeza zana kwenye folda ya zana na kwenye faharasa yake. Kwa nyenzo au vidokezo,
ongeza vishughulikiaji na usajili unaolingana pia.

Tumia [mifano kamili](./code/README.md) kama mahali pa kuanzia.

## Muhtasari

Katika sura hii, tuliona jinsi mbinu ya seva ya kiwango cha chini inavyofanya kazi na jinsi inavyoweza kutusaidia kuunda usanifu mzuri tunaoweza kuendelea kuujenga. Pia tulijadili uthibitishaji, na ukaonyeshwa jinsi ya kutumia maktaba za uthibitishaji kuunda miundo ya kuthibitisha ingizo.

## Kagua uelewa wako

Kwa nini uthibitishe hoja katika kishughulikiaji cha kiwango cha chini? Mpigaji anaweza kutuma ingizo lisilo sahihi;
kishughulikiaji lazima kilikatae badala ya kudhani kwamba linalingana na mpangilio uliotangazwa.

## Nini Kinachofuata

Rudi kwenye [njia ya kujifunza](../README.md#your-learning-path) au chunguza
[uchochezi wa MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->