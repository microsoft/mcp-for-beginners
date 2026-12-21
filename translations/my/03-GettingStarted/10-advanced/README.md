# အဆင့်မြင့် ဆာဗာအသုံးပြုမှု

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28 ကို ရည်ညွှန်းထားသည်](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အဆင့်မြင့်၊ ရွေးချယ်နိုင်သည်။ **ခန့်မှန်းကြာချိန်:** မိနစ် ၆၀–၁၂၀၊
တပ်ဆင်ပြင်ဆင်ချိန် မပါဝင်ပါ။ **ကြိုတင်လိုအပ်ချက်:** အခြေခံသင်ယူမှုလမ်းကြောင်းရှိ
[ဆာဗာတစ်ခု တည်ဆောက်ပြီး စမ်းသပ်ရန်](../README.md#your-learning-path).

**ရွေးချယ်နိုင်သော လမ်းကြောင်း:** မှ [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path);
ထို့နောက် ၎င်းသို့ ပြန်သွားပါ သို့မဟုတ်
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## သင်ယူရမည့်အရာများ

အဆင့်မြင့် မှတ်ပုံတင်ခြင်းနှင့် အဆင့်နိမ့် handler များကို နှိုင်းယှဉ်ပြီး tool
အငြင်းအခုံများကို Pydantic သို့မဟုတ် Zod အသုံးပြု၍ အတည်ပြုရန်။

အောက်ပါကုဒ်အပိုင်းများသည် အကောင်အထည်ဖော်မှု၏ အစိတ်အပိုင်းတစ်ခုစီကို ဖော်ပြထားသည်။
ပြီးပြည့်စုံသော စတင်တပ်ဆင်မှုနှင့် အလုပ်လုပ်နိုင်သော ဥပမာများအတွက်
[Python သို့မဟုတ် TypeScript လမ်းညွှန်](./code/README.md).

MCP SDK တွင် ဖော်ပြထားသော ဆာဗာအမျိုးအစား နှစ်မျိုးရှိသည်။ ပုံမှန်ဆာဗာနှင့် အဆင့်နိမ့်ဆာဗာတို့ဖြစ်သည်။ ပုံမှန်အားဖြင့် အင်္ဂါရပ်များ ထည့်သွင်းရန် ပုံမှန်ဆာဗာကို အသုံးပြုမည်ဖြစ်သည်။ သို့သော် အချို့အခြေအနေများတွင် အောက်ပါကဲ့သို့ အဆင့်နိမ့်ဆာဗာကို အသုံးပြုလိုနိုင်သည်-

- ပိုမိုကောင်းမွန်သော ဗိသုကာပုံစံ။ ပုံမှန်ဆာဗာနှင့် အဆင့်နိမ့်ဆာဗာ နှစ်မျိုးစလုံးဖြင့် သပ်ရပ်သော ဗိသုကာပုံစံတစ်ခု ဖန်တီးနိုင်သည်။ သို့သော် အဆင့်နိမ့်ဆာဗာဖြင့် ပြုလုပ်ရသည်မှာ အနည်းငယ်ပိုလွယ်သည်ဟု ဆိုနိုင်သည်။
- ပရိုတိုကောကို ထိန်းချုပ်ခြင်း။ အဆင့်နိမ့်ဆာဗာသည် အမျိုးအစားသတ်မှတ်ထားသော တောင်းဆိုမှု handler များကို
  တိုက်ရိုက် ဖော်ပြပေးသည်။ client က ကိုယ်တိုင်ပိုင်ဆိုင်သော model ခေါ်ဆိုမှုများအတွက်
  [တိုက်ရိုက် provider LLM client များ](../03-llm-client/README.md)ကို အသုံးပြုပါ၊ ကန့်ကွက်ထားပြီးဖြစ်သော
  Sampling။ ထိခိုက်လွယ်မှုမရှိသော အသုံးပြုသူထည့်သွင်းချက်များအတွက်
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## ပုံမှန်ဆာဗာနှင့် အဆင့်နိမ့်ဆာဗာ နှိုင်းယှဉ်ချက်

ပုံမှန်ဆာဗာကို အသုံးပြု၍ MCP Server တစ်ခု ဖန်တီးပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်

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

အဓိကဆိုလိုရင်းမှာ ဆာဗာတွင် ထည့်လိုသော tool၊ resource သို့မဟုတ် prompt တစ်ခုချင်းစီကို ကိုယ်တိုင်ထည့်သွင်းရခြင်းဖြစ်သည်။ ထိုသို့လုပ်ခြင်းမှာ မမှားပါ။  

### အဆင့်နိမ့်ဆာဗာ ချဉ်းကပ်ပုံ

အဆင့်နိမ့် ချဉ်းကပ်ပုံတွင် ပရိုတိုကောနည်းလမ်းများကို တိုက်ရိုက်ကိုင်တွယ်ရသည်။ ဤဥပမာရှိ
tool များအတွက် handler နှစ်ခု သတ်မှတ်ပါ-

- tool အားလုံးကို စာရင်းပြုစုခြင်း။ tool များစာရင်းတောင်းဆိုမှုအားလုံးကို ကိုင်တွယ်ရန် function တစ်ခုတာဝန်ယူမည်။
- tool အားလုံးကို ခေါ်ယူခြင်းကို ကိုင်တွယ်ခြင်း။ ဤနေရာတွင်လည်း tool ခေါ်ဆိုမှုများကို function တစ်ခုတည်းက ကိုင်တွယ်သည်။

ဒီလိုလုပ်ရင် အလုပ်နည်းသွားနိုင်တယ်လို့ ထင်ရတယ် မဟုတ်လား။ ဒါဆို tool တစ်ခုကို မှတ်ပုံတင်မယ့်အစား tool အားလုံးကို စာရင်းပြုစုတဲ့အခါ အဲဒီ tool ကို စာရင်းထဲမှာ ထည့်ထားပြီး tool ခေါ်ဖို့ တောင်းဆိုမှုဝင်လာတဲ့အခါ ခေါ်ယူပေးဖို့ပဲ သေချာစေရမယ်။ 

ကုဒ်ကို ဘယ်လိုပုံစံဖြစ်လာသလဲ ကြည့်ကြရအောင်-

**Python:** SDK 2.x တွင် (`mcp>=2.3.0,<3`)async handler များကို
`Server` constructor ထံ ပေးပို့ပါ။ တစ်ခုစီသည် request context နှင့် အမျိုးအစားသတ်မှတ်ထားသော parameter များကို လက်ခံရရှိပြီး
ရလဒ်အပြည့်အစုံကို ပြန်ပေးသည်။ လေ့ကျင့်ခန်းတွင်
[စာရင်းပြုစုသည့် handler](#-3--handle-tool-listing).

ကို ဖော်ပြထားသည်။ [TypeScript စာရင်းပြုစုသည့် handler](#-3--handle-tool-listing) သည် အလားတူ
လေ့ကျင့်ခန်းတွင် ပါဝင်သည်။

ဤ handler များသည် tool သတ်မှတ်ချက်များကို ပြန်ပေးသည်။ tool တစ်ခုစီတွင် အမည်နှင့် input
schema ရှိသည်။ Python လေ့ကျင့်ခန်းတွင် ဖော်ပြချက်လည်း ပါဝင်သည်။ သတ်မှတ်ချက်များကို
ဥပမာအားဖြင့် သီးခြားဖိုင်တွဲတစ်ခုတွင် ထားနိုင်သည်-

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

ကောင်းပါတယ်။ ကျွန်ုပ်တို့၏ ဗိသုကာပုံစံကို အတော်လေး သပ်ရပ်အောင် ပြုလုပ်နိုင်ပါပြီ။

tool များကို ခေါ်ယူတာကရော အယူအဆတူလား။ ဘယ် tool ဖြစ်ဖြစ် ခေါ်ဖို့ handler တစ်ခုတည်းရှိတာလား။ ဟုတ်ပါတယ်၊ အတိအကျပါပဲ။ အဲဒီအတွက် ကုဒ်ကို ကြည့်ကြရအောင်-

**Python:** လေ့ကျင့်ခန်းရှိ [ခေါ်ယူသည့် handler](#-4--handle-calling-a-tool) ကို ကြည့်ပါ။
၎င်းသည် အမည်ပေးထားသော tool ကို ရွေးချယ်ပြီး ၎င်း၏ argument များကို အတည်ပြုကာ tool ရလဒ်တစ်ခုကို ပြန်ပေးသည်။

နှင့် [TypeScript ဥပမာ](#-3--handle-tool-listing) တွင် handler နှစ်ခုလုံး ပါဝင်သည်။ ၎င်းသည်
အမည်ပေးထားသော tool ကို ရှာဖွေပြီး argument များကို အတည်ပြုကာ ၎င်း၏ callback ကို ခေါ်ယူသည်။

## အတည်ပြုခြင်းဖြင့် ချဉ်းကပ်ပုံကို ပိုမိုကောင်းမွန်စေခြင်း

tool handler များသည် လက်ခံရရှိသော argument များကိုလည်း အတည်ပြုရမည်။ Python တွင် ဤဥပမာအတွက်
Pydantic ကို အသုံးပြုပြီး TypeScript တွင် Zod ကို အသုံးပြုထားသည်။ ရည်ရွယ်ချက်မှာ-

- အင်္ဂါရပ်တစ်ခု ဖန်တီးခြင်းဆိုင်ရာ logic ကို (tool၊ resource သို့မဟုတ် prompt) ၏ သီးခြားဖိုင်တွဲသို့ ရွှေ့ရန်။
- ဥပမာ tool ခေါ်ရန် တောင်းဆိုမှုကဲ့သို့ ဝင်လာသော request ကို အတည်ပြုရန် နည်းလမ်းတစ်ခု ထည့်ရန်။

### အင်္ဂါရပ်တစ်ခု ဖန်တီးပါ

အင်္ဂါရပ်များတွင် လိုအပ်သော field များ ကွဲပြားသည်။ [tool လေ့ကျင့်ခန်း](#-2--creating-a-tool)
တွင် `add` tool နှင့် ၎င်း၏ input schema ကို သတ်မှတ်ထားသည်။ Python handler သည် ၎င်း၏
argument များကို Pydantic ဖြင့် အတည်ပြုသည်။ အတည်ပြုမှု အမှားရှိပါက
ခေါ်ယူသည့် handler က client ထံ အကြောင်းကြားသည်။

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

သည် [TypeScript ခေါ်ယူသည့် handler](#-3--handle-tool-listing) သည် ဝင်လာသော
argument များကို callback မခေါ်မီ tool ၏ Zod schema ဖြင့် စစ်ဆေးသည်။ ဤနည်းဖြင့်
အတည်ပြုခြင်းနှင့် tool logic ကို ဆာဗာ၏ request handler များမှ ခွဲထုတ်ထားသည်။

## လေ့ကျင့်ခန်း- အဆင့်နိမ့်ဆာဗာတစ်ခု ဖန်တီးခြင်း

ဤလေ့ကျင့်ခန်းတွင် အောက်ပါတို့ကို လုပ်ဆောင်မည်-

1. tool များ စာရင်းပြုစုခြင်းနှင့် ခေါ်ယူခြင်းကို ကိုင်တွယ်သည့် အဆင့်နိမ့်ဆာဗာတစ်ခု ဖန်တီးပါ။
1. ဆက်လက်တည်ဆောက်နိုင်မည့် ဗိသုကာပုံစံတစ်ခုကို အကောင်အထည်ဖော်ပါ။
1. tool ခေါ်ဆိုမှုများကို မှန်ကန်စွာ အတည်ပြုကြောင်း သေချာစေရန် validation ထည့်ပါ။

### -၁- ဗိသုကာပုံစံတစ်ခု ဖန်တီးခြင်း

အင်္ဂါရပ်များ ပိုထည့်လာသည့်အခါ အတိုင်းအတာချဲ့ထွင်နိုင်ရန် ကူညီမည့် ဗိသုကာပုံစံတစ်ခုကို ဦးစွာ ဖြေရှင်းရမည်။ ၎င်း၏ပုံစံမှာ အောက်ပါအတိုင်းဖြစ်သည်-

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

ယခုအခါ tools ဖိုင်တွဲတွင် tool အသစ်များကို အလွယ်တကူ ထည့်နိုင်စေမည့် ဗိသုကာပုံစံတစ်ခုကို တည်ဆောက်ပြီးပါပြီ။ resource နှင့် prompt များအတွက်လည်း ဖိုင်တွဲခွဲများ ထည့်ရန် ဤပုံစံကို လိုက်နာနိုင်သည်။

### -၂- tool တစ်ခု ဖန်တီးခြင်း

နောက်တစ်ဆင့်အနေဖြင့် tool တစ်ခု ဖန်တီးပုံကို ကြည့်ကြရအောင်။ ပထမဦးစွာ ၎င်းကို ၎င်း၏ *tool* ဖိုင်တွဲခွဲတွင် အောက်ပါအတိုင်း ဖန်တီးရမည်-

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

ဤ `add` dictionary တွင် အမည်၊ ဖော်ပြချက်၊ input schema နှင့် handler ပါဝင်သည်။

ထို့အပြင် *schema.py* လည်း ရှိပြီး ၎င်းကို ကျွန်ုပ်တို့၏ tool အသုံးပြုမည့် input schema သတ်မှတ်ရန် အသုံးပြုသည်-

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

ထို့အပြင် *__init__.py* ကို ဖြည့်စွက်ပြီး tools ဖိုင်တွဲကို module တစ်ခုအဖြစ် သတ်မှတ်နိုင်ရန် လုပ်ဆောင်ရမည်။ ထို့အပြင် ၎င်းအတွင်းရှိ module များကို အောက်ပါအတိုင်း ဖော်ထုတ်ပေးရမည်-

```python
from .add import add

tools = {
  add["name"] : add
}
```

tool များ ပိုထည့်လာသည်နှင့်အမျှ ဤဖိုင်တွင် ဆက်လက်ထည့်နိုင်သည်။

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

ဤနေရာတွင် property များပါဝင်သော dictionary တစ်ခုကို ဖန်တီးထားသည်-

- name၊ tool ၏အမည်ဖြစ်သည်။
- rawSchema၊ ဝင်လာသော tool ခေါ်ယူမှုတောင်းဆိုချက်များကို အတည်ပြုရန် အသုံးပြုမည့် Zod schema ဖြစ်သည်။
- inputSchema၊ tool များစာရင်းပြုစုချိန်တွင် client များထံ ကြေညာပေးမည့် JSON schema ဖြစ်သည်။
- callback၊ tool ကို ခေါ်ယူရန် အသုံးပြုသည်။

ဤ `schema.ts` ဖိုင်တွင် input schema ကို သတ်မှတ်ထားသည်-

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ဤ `index.ts` ဖိုင်တွင် ဆာဗာအတွက် tool များကို စုစည်းထားသည်-

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ကောင်းပါတယ်။ နောက်တစ်ဆင့်အနေဖြင့် tool များကို စာရင်းပြုစုခြင်းကို ကိုင်တွယ်ကြရအောင်။

### -၃- tool စာရင်းပြုစုခြင်းကို ကိုင်တွယ်ခြင်း

ထို့နောက် tool များစာရင်းကို ကိုင်တွယ်ရန် request handler တစ်ခုကို ပြင်ဆင်ရမည်။ ဆာဗာဖိုင်တွင် ထည့်သွင်းရမည့်အရာများမှာ အောက်ပါအတိုင်းဖြစ်သည်-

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

ဤနေရာတွင် function ကို အကောင်အထည်ဖော်ပြီး `handle_list_tools` နောက်ပိုင်းတွင် ၎င်းကို ဆာဗာထံ `on_list_tools=handle_list_tools`အဖြစ် ပေးပို့သည်။ ဤ function တွင် tool စာရင်းတစ်ခုကို ထုတ်ပေးရမည်။ tool တစ်ခုစီတွင် အမည်၊ ဖော်ပြချက်နှင့် input schema ပါဝင်ရမည်ကို သတိပြုပါ။ (`input_schema` Python တွင် `inputSchema` wire ပေါ်သို့ ပို့ရာတွင်). `convert_to_json` Pydantic model ကို JSON schema အဖြစ် ပြောင်းပေးသည်။ အကောင်အထည်ဖော်ပုံကို [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) တွင် ကြည့်နိုင်သည်။   

**TypeScript**

စာရင်းပြုစုသည့် handler ကို ထည့်သွင်းရန် `setRequestHandler` method string `"tools/list"` နှင့်အတူ အသုံးပြုပါ-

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

ကောင်းပါပြီ။ ယခု tool များကို စာရင်းပြုစုခြင်းကို ဖြေရှင်းပြီးဖြစ်သဖြင့် နောက်တစ်ဆင့်တွင် tool များကို ခေါ်ယူပုံကို ကြည့်ကြရအောင်။

### -၄- tool ခေါ်ယူခြင်းကို ကိုင်တွယ်ခြင်း

tool တစ်ခုကို ခေါ်ယူရန် နောက်ထပ် request handler တစ်ခု ပြင်ဆင်ရမည်။ ယခုတစ်ကြိမ်တွင် မည်သည့်အင်္ဂါရပ်ကို မည်သည့် argument များဖြင့် ခေါ်ယူရမည်ကို သတ်မှတ်ထားသော request ကို ကိုင်တွယ်ရန် အာရုံစိုက်မည်။

**Python**

အောက်ပါကဲ့သို့ function တစ်ခုကို အကောင်အထည်ဖော်ပြီး `handle_call_tool` ၎င်းကို ဆာဗာထံ `on_call_tool=handle_call_tool`အဖြစ် ပေးပို့ကြရအောင်။ ထို function အတွင်း tool အမည်နှင့် ၎င်း၏ argument များကို ခွဲထုတ်ကာ သက်ဆိုင်ရာ tool အတွက် argument များ မှန်ကန်ကြောင်း သေချာစေရမည်။ argument များကို ဤ function တွင်ဖြစ်စေ၊ နောက်ပိုင်း အမှန်တကယ် tool အတွင်းဖြစ်စေ အတည်ပြုနိုင်သည်။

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

ဖြစ်ပျက်ပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်-

- tool အမည်နှင့် ၎င်း၏ argument များသည် request parameter များမှ ရရှိသည်၊ `params.name` ပြီးလျှင် `params.arguments`.

- tool ကို `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`ဖြင့် ခေါ်ယူသည်။ argument များကို အတည်ပြုခြင်းသည် function တစ်ခုကို ညွှန်းထားသော `handler` property တွင် ဖြစ်ပေါ်သည်။ အတည်ပြုမှု မအောင်မြင်ပါက exception တစ်ခု ဖြစ်ပေါ်မည်။ 

ဒါဆို အဆင့်နိမ့်ဆာဗာကို အသုံးပြုပြီး tool များကို စာရင်းပြုစုခြင်းနှင့် ခေါ်ယူခြင်းအကြောင်း အပြည့်အဝ နားလည်သွားပါပြီ။

ဤနေရာတွင် [ဥပမာအပြည့်အစုံ](./code/README.md) ကို ကြည့်ပါ။

## တာဝန်

tools ဖိုင်တွဲနှင့် ၎င်း၏ index တွင် tool တစ်ခု ထည့်ပါ။ resource သို့မဟုတ် prompt များအတွက်လည်း
သက်ဆိုင်ရာ handler နှင့် မှတ်ပုံတင်ချက်များကို ထည့်ပါ။

ဤ [ဥပမာအပြည့်အစုံများ](./code/README.md) ကို စတင်ရန်အတွက် အသုံးပြုပါ။

## အကျဉ်းချုပ်

ဤအခန်းတွင် အဆင့်နိမ့်ဆာဗာ ချဉ်းကပ်ပုံ မည်သို့အလုပ်လုပ်သည်နှင့် ၎င်းက ဆက်လက်တည်ဆောက်နိုင်မည့် ကောင်းမွန်သော ဗိသုကာပုံစံတစ်ခု ဖန်တီးရာတွင် မည်သို့ကူညီနိုင်သည်ကို လေ့လာခဲ့သည်။ ထို့အပြင် validation အကြောင်း ဆွေးနွေးခဲ့ပြီး input validation အတွက် schema များဖန်တီးရာတွင် validation library များကို အသုံးပြုပုံကိုလည်း ပြသခဲ့သည်။

## နားလည်မှုကို စစ်ဆေးပါ

အဆင့်နိမ့် handler တွင် argument များကို အဘယ်ကြောင့် အတည်ပြုရသနည်း။ ခေါ်ဆိုသူက မမှန်ကန်သော input ကို ပေးပို့နိုင်သည်။
ကြေညာထားသော schema နှင့် ကိုက်ညီသည်ဟု ယူဆမည့်အစား handler က ၎င်းကို ပယ်ချရမည်။

## နောက်တစ်ဆင့်

သို့ ပြန်သွားပါ- [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path) သို့မဟုတ်
[MRTR elicitation ကို လေ့လာပါ။](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->