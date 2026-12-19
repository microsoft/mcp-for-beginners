# Mas advanced na paggamit ng server

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Advanced; opsyonal. **Tinatayang oras:** 60–120 minuto, hindi kasama ang
pagse-set up. **Kinakailangan:** Bumuo at sumubok ng server sa
[pangunahing landas ng pagkatuto](../README.md#your-learning-path).

**Opsyonal na landas:** Mula sa [landas ng pagkatuto](../README.md#your-learning-path);
pagkatapos ay balikan ito o tuklasin ang
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Ano ang matututuhan mo

Ihambing ang high-level na pagpaparehistro sa mga low-level na handler at patunayan ang mga
argumento ng tool gamit ang Pydantic o Zod.

Ipinapakita ng mga code fragment sa ibaba ang magkakahiwalay na bahagi ng implementasyon.
Para sa kumpletong setup at mga halimbawang maaaring patakbuhin, piliin ang
[gabay sa Python o TypeScript](./code/README.md).

May dalawang magkaibang uri ng server na inilalantad sa MCP SDK: ang karaniwang server at ang low-level server. Karaniwan, ginagamit mo ang regular na server para magdagdag ng mga feature. Gayunman, sa ilang sitwasyon, maaaring gusto mong umasa sa low-level server gaya ng mga sumusunod:

- Mas mahusay na arkitektura. Posibleng bumuo ng malinis na arkitektura gamit ang regular na server at low-level server, pero maaaring mas madali nang kaunti gamit ang low-level server.
- Kontrol sa protocol. Direktang inilalantad ng low-level server ang mga naka-type na request handler
  Para sa mga model call na pagmamay-ari ng client, gamitin ang
  [mga direct-provider LLM client](../03-llm-client/README.md), hindi ang mga hindi na ginagamit
  Sampling. Para sa input ng user na hindi sensitibo, gamitin ang
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Regular na server kumpara sa low-level server

Ganito ang hitsura ng paggawa ng MCP Server gamit ang regular na server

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

Ang punto ay tahasan mong idinaragdag ang bawat tool, resource o prompt na gusto mong magkaroon ang server. Walang masama rito.  

### Paraan gamit ang low-level server

Sa low-level na paraan, ikaw mismo ang humahawak sa mga protocol method. Para sa mga
tool sa halimbawang ito, magtakda ng dalawang handler:

- Paglilista ng lahat ng tool. Isang function ang mamamahala sa lahat ng pagtatangkang maglista ng mga tool.
- Paghawak sa pagtawag sa lahat ng tool. Dito rin, iisang function lang ang humahawak sa mga pagtawag sa tool

Mukhang posibleng mas kaunti ang kailangang gawin, ’di ba? Kaya sa halip na magparehistro ng tool, kailangan ko lang tiyaking nakalista ang tool kapag inililista ko ang lahat ng tool, at natatawag ito kapag may papasok na kahilingang tumawag ng tool. 

Tingnan natin kung ano na ang hitsura ng code:

**Python:** Sa SDK 2.x (`mcp>=2.3.0,<3`), magpasa ng mga async handler sa
`Server` constructor. Tumatanggap ang bawat isa ng request context at mga naka-type na parameter
at nagbabalik ng kumpletong result object. Ipinapakita sa pagsasanay ang
[handler sa paglilista](#-3--handle-tool-listing).

Ang [handler sa paglilista ng TypeScript](#-3--handle-tool-listing) ay nasa kaparehong
pagsasanay.

Nagbabalik ang mga handler na ito ng mga depinisyon ng tool. May pangalan at input
schema ang bawat tool; may kasama ring paglalarawan ang pagsasanay sa Python. Maaaring
ilagay ang mga depinisyon sa hiwalay na folder, halimbawa:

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

Ayos, maaari nating gawing mas malinis ang arkitektura natin.

Paano naman ang pagtawag sa mga tool? Pareho ba ang ideya, na iisang handler ang tumatawag sa alinmang tool? Oo, eksakto. Narito ang code para rito:

**Python:** Tingnan ang [handler ng pagtawag](#-4--handle-calling-a-tool) sa pagsasanay.
Pinipili nito ang pinangalanang tool, bineberipika ang mga argumento nito at nagbabalik ng resulta ng tool.

Kasama sa [halimbawa ng TypeScript](#-3--handle-tool-listing) ang dalawang handler:
hinahanap nito ang pinangalanang tool, bineberipika ang mga argumento at tinatawag ang callback nito.

## Pagpapahusay sa paraan sa pamamagitan ng validation

Kailangan ding beripikahin ng mga tool handler ang mga argumentong natatanggap nila. Gumagamit ang Python ng
Pydantic sa halimbawang ito, at Zod naman ang ginagamit ng TypeScript. Ang ideya ay:

- Ilipat ang lohika para sa paggawa ng isang feature (tool, resource o prompt) sa nakalaang folder nito.
- Magdagdag ng paraan para beripikahin ang papasok na kahilingang, halimbawa, tumawag ng tool.

### Gumawa ng feature

Magkakaiba ang mga kinakailangang field ng bawat feature. Ang [pagsasanay sa tool](#-2--creating-a-tool)
ay nagtatakda ng isang `add` tool at ng input schema nito. Bineberipika ng Python handler ang mga
argumento nito gamit ang Pydantic; ipinapaalam ng call handler sa client ang error sa validation.
handler.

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

Ang [call handler ng TypeScript](#-3--handle-tool-listing) ay nagpa-parse ng mga papasok na
argumento gamit ang Zod schema ng tool bago tawagin ang callback nito. Dahil dito, naihihiwalay ang validation at lohika ng tool sa mga request handler ng server.
naipaghihiwalay ang validation at lohika ng tool sa mga request handler ng server.

## Pagsasanay: Paggawa ng low-level server

Sa pagsasanay na ito, gagawin natin ang sumusunod:

1. Gumawa ng low-level server na humahawak sa paglilista at pagtawag sa mga tool.
1. Magpatupad ng arkitekturang maaari mong palawakin.
1. Magdagdag ng validation para matiyak na wastong nabeberipika ang mga pagtawag sa tool.

### -1- Gumawa ng arkitektura

Ang unang kailangan nating asikasuhin ay isang arkitekturang makatutulong sa pagpapalawak habang nagdaragdag tayo ng mga feature. Ganito ang hitsura nito:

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

Nakapagtatag na tayo ngayon ng arkitekturang nagbibigay-daan sa madaling pagdaragdag ng mga bagong tool sa folder ng tools. Maaari kang magdagdag ng mga subdirectory para sa resources at prompts.

### -2- Gumawa ng tool

Tingnan naman natin kung paano gumawa ng tool. Una, kailangan itong gawin sa sarili nitong *tool* subdirectory, gaya nito:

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

Ang `add` dictionary ay naglalaman ng pangalan, paglalarawan, input schema at handler.

Mayroon ding *schema.py* na ginagamit para tukuyin ang input schema na ginagamit ng ating tool:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Kailangan din nating punan ang *__init__.py* para matiyak na itinuturing na module ang direktoryo ng tools. Bukod dito, kailangan nating ilantad ang mga module sa loob nito gaya nito:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Maaari tayong patuloy na magdagdag sa file na ito habang nagdaragdag tayo ng mga tool.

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

Dito tayo gagawa ng dictionary na binubuo ng mga property:

- name, ito ang pangalan ng tool.
- rawSchema, ito ang Zod schema na gagamitin para beripikahin ang mga papasok na kahilingang tumawag sa tool na ito.
- inputSchema, ang JSON schema na ipinapaalam sa mga client kapag inililista nila ang mga tool.
- callback, ginagamit ito para tawagin ang tool.

Ang `schema.ts` file ang tumutukoy sa input schema:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Ang `index.ts` file ang nangangalap ng mga tool para sa server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Ayos, magpatuloy naman tayo sa paghawak sa paglilista ng mga tool.

### -3- Pangasiwaan ang paglilista ng mga tool

Susunod, para pangasiwaan ang paglilista ng mga tool, kailangan nating mag-set up ng request handler. Narito ang kailangang idagdag sa file ng server:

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

Dito natin ipinapatupad ang function `handle_list_tools` at pagkatapos ay ipinapasa ito sa server bilang `on_list_tools=handle_list_tools`. Sa function na ito, kailangan nating gumawa ng listahan ng mga tool. Pansinin na kailangang may pangalan, paglalarawan at input schema ang bawat tool (`input_schema` sa Python, `inputSchema` sa wire). `convert_to_json` ginagawang JSON schema ng Pydantic model; tingnan ang [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) para sa implementasyon nito.   

**TypeScript**

Gamitin ang `setRequestHandler` kasama ang method string na `"tools/list"` para i-install ang handler sa paglilista:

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

Ayos, natapos na natin ang bahagi ng paglilista ng mga tool. Tingnan naman natin kung paano tayo makakatawag ng mga tool.

### -4- Pangasiwaan ang pagtawag sa tool

Para tumawag ng tool, kailangan nating mag-set up ng isa pang request handler, na tututok naman sa paghawak sa kahilingang tumutukoy kung aling feature ang tatawagin at kung anong mga argumento ang gagamitin.

**Python**

Magpatupad tayo ng function gaya ng `handle_call_tool` at ipasa ito sa server bilang `on_call_tool=handle_call_tool`. Sa loob ng function na iyon, kailangan nating kunin ang pangalan ng tool at ang mga argumento nito, at tiyaking wasto ang mga argumento para sa kaukulang tool. Maaari nating beripikahin ang mga argumento sa function na ito o sa ibabang bahagi ng daloy, sa mismong tool.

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

Narito ang nangyayari:

- Nagmumula sa mga parameter ng request ang pangalan ng tool at mga argumento nito, `params.name` at `params.arguments`.

- Tinatawag ang tool gamit ang `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Nagaganap ang validation ng mga argumento sa `handler` property na tumutukoy sa isang function; kung mabigo ito, magtataas ito ng exception. 

Ayan, kumpleto na ang pag-unawa natin sa paglilista at pagtawag sa mga tool gamit ang low-level server.

Tingnan ang [kumpletong halimbawa](./code/README.md) dito

## Takdang-aralin

Magdagdag ng tool sa direktoryo ng tools at sa index nito. Para sa resources o prompts,
idagdag din ang mga kaukulang handler at pagpaparehistro.

Gamitin ang [kumpletong mga halimbawa](./code/README.md) bilang panimulang punto.

## Buod

Sa kabanatang ito, nakita natin kung paano gumagana ang paraan gamit ang low-level server at kung paano ito makatutulong sa paggawa ng maayos na arkitekturang maaari pa nating palawakin. Tinalakay rin natin ang validation at ipinakita sa iyo kung paano gamitin ang mga library para sa validation upang gumawa ng mga schema para sa pag-validate ng input.

## Suriin ang iyong pagkaunawa

Bakit kailangang beripikahin ang mga argumento sa low-level handler? Maaaring magpadala ng di-wastong input ang tumatawag;
kailangang tanggihan ito ng handler sa halip na ipagpalagay na tumutugma ito sa ipinahayag na schema.

## Ano ang susunod

Bumalik sa [landas ng pagkatuto](../README.md#your-learning-path) o tuklasin ang
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->