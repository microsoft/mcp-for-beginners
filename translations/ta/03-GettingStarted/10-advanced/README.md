# மேம்பட்ட சர்வர் பயன்பாடு

இந்தப் பாடம் பின்வருவதை இலக்காகக் கொண்டுள்ளது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** மேம்பட்டது; விருப்பத்தேர்வு. **திட்டமிடப்பட்ட நேரம்:** 60–120 நிமிடங்கள்; இதில்
அமைவு சேராது. **முன்தேவை:** இதில் ஒரு சர்வரை உருவாக்கி சோதிக்கவும்
[முக்கியக் கற்றல் பாதை](../README.md#your-learning-path).

**விருப்பப் பாதை:** இதிலிருந்து [கற்றல் பாதை](../README.md#your-learning-path);
பிறகு அதற்குத் திரும்பவும் அல்லது இதை ஆராயவும்
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## நீங்கள் என்ன கற்றுக்கொள்வீர்கள்

உயர்நிலைப் பதிவு முறையையும் குறைந்தநிலை ஹேண்ட்லர்களையும் ஒப்பிட்டு, கருவியின்
ஆர்க்யூமெண்டுகளை Pydantic அல்லது Zod மூலம் சரிபார்க்கவும்.

கீழே உள்ள குறியீட்டுத் துணுக்குகள் செயலாக்கத்தின் தனித்தனி பகுதிகளை விளக்குகின்றன.
முழுமையான அமைப்பு மற்றும் இயக்கக்கூடிய எடுத்துக்காட்டுகளுக்கு, இதைத் தேர்வுசெய்யவும்
[Python அல்லது TypeScript வழிகாட்டி](./code/README.md).

MCP SDK-இல் இரண்டு வகையான சர்வர்கள் உள்ளன: வழக்கமான சர்வர் மற்றும் குறைந்தநிலை சர்வர். பொதுவாக, அம்சங்களைச் சேர்க்க வழக்கமான சர்வரைப் பயன்படுத்துவீர்கள். இருப்பினும், சில சந்தர்ப்பங்களில் குறைந்தநிலை சர்வரைப் பயன்படுத்த விரும்பலாம். எடுத்துக்காட்டாக:

- சிறந்த கட்டமைப்பு. வழக்கமான சர்வரையும் குறைந்தநிலை சர்வரையும் பயன்படுத்தி நேர்த்தியான கட்டமைப்பை உருவாக்க முடியும்; இருப்பினும், குறைந்தநிலை சர்வரைப் பயன்படுத்துவது சற்றே எளிது என்று கூறலாம்.
- நெறிமுறைக் கட்டுப்பாடு. குறைந்தநிலை சர்வர், வகைப்படுத்தப்பட்ட கோரிக்கை ஹேண்ட்லர்களை
  நேரடியாக வெளிப்படுத்துகிறது. கிளையன்ட் கட்டுப்பாட்டில் உள்ள மாடல் அழைப்புகளுக்கு, நீக்கப்பட்டவற்றைப் பயன்படுத்தாமல்
  [நேரடி வழங்குநர் LLM கிளையன்ட்களை](../03-llm-client/README.md)பயன்படுத்தவும்
  மாதிரி எடுத்தல். உணர்வுபூர்வமற்ற பயனர் உள்ளீட்டுக்கு, இதைப் பயன்படுத்தவும்
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## வழக்கமான சர்வர் மற்றும் குறைந்தநிலை சர்வர்

வழக்கமான சர்வரைப் பயன்படுத்தி MCP சர்வரை உருவாக்குவது இதுபோல் இருக்கும்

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

இதன் நோக்கம், சர்வரில் இருக்க வேண்டிய ஒவ்வொரு கருவி, வளம் அல்லது அறிவுறுத்தலையும் நீங்கள் வெளிப்படையாகச் சேர்ப்பதாகும். அதில் தவறில்லை.  

### குறைந்தநிலை சர்வர் அணுகுமுறை

குறைந்தநிலை அணுகுமுறையில், நெறிமுறை முறைகளை நேரடியாகக் கையாளுவீர்கள். இந்த எடுத்துக்காட்டில் உள்ள
கருவிகளுக்கு, இரண்டு ஹேண்ட்லர்களை வரையறுக்கவும்:

- அனைத்து கருவிகளையும் பட்டியலிடுதல். கருவிகளைப் பட்டியலிடுவதற்கான எல்லா முயற்சிகளையும் ஒரு செயல்பாடு கையாளும்.
- அனைத்து கருவிகளையும் அழைத்தல். இங்கும், கருவிக்கான அழைப்புகளைக் கையாள ஒரே ஒரு செயல்பாடு மட்டுமே உள்ளது.

அப்படியென்றால், இது குறைவான வேலையாகத் தோன்றுகிறதல்லவா? ஒரு கருவியைப் பதிவு செய்வதற்குப் பதிலாக, எல்லா கருவிகளையும் பட்டியலிடும்போது அது பட்டியலில் இருப்பதையும், கருவியை அழைப்பதற்கான கோரிக்கை வரும்போது அது அழைக்கப்படுவதையும் உறுதிசெய்தால் போதும். 

குறியீடு இப்போது எப்படி இருக்கிறது என்று பார்ப்போம்:

**Python:** SDK 2.x-இல் (`mcp>=2.3.0,<3`)ஒத்திசைவற்ற ஹேண்ட்லர்களை
`Server` கன்ஸ்ட்ரக்டருக்கு வழங்கவும். ஒவ்வொன்றும் ஒரு கோரிக்கைச் சூழலையும் வகைப்படுத்தப்பட்ட அளபுருக்களையும் பெறும்
மேலும் முழுமையான முடிவு பொருளைத் திருப்பி வழங்கும். இந்தப் பயிற்சி காட்டுவது
[பட்டியலிடும் ஹேண்ட்லர்](#-3--handle-tool-listing).

என்பதை. இதில் [TypeScript பட்டியலிடும் ஹேண்ட்லர்](#-3--handle-tool-listing) அதே
பயிற்சியில் இடம்பெறுகிறது.

இந்த ஹேண்ட்லர்கள் கருவி வரையறைகளைத் திருப்பி வழங்குகின்றன. ஒவ்வொரு கருவிக்கும் ஒரு பெயரும் உள்ளீட்டு
ஸ்கீமாவும் உள்ளன; Python பயிற்சியில் விளக்கமும் இடம்பெறுகிறது. வரையறைகளை
தனிக் கோப்புறையில் வைக்கலாம். எடுத்துக்காட்டாக:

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

அருமை, இப்போது நமது கட்டமைப்பை மிகவும் நேர்த்தியாக அமைக்கலாம்.

கருவிகளை அழைப்பது எப்படி? அதுவும் இதே யோசனையா—எந்தக் கருவியாக இருந்தாலும் அதை அழைக்க ஒரே ஹேண்ட்லர்? ஆம், சரியாகவே. அதற்கான குறியீடு இதோ:

**Python:** பார்க்கவும் [அழைப்பு ஹேண்ட்லரை](#-4--handle-calling-a-tool) பயிற்சியில்.
அது பெயரிடப்பட்ட கருவியைத் தேர்ந்தெடுத்து, அதன் ஆர்க்யூமெண்டுகளைச் சரிபார்த்து, கருவி முடிவைத் திருப்பி வழங்குகிறது.

இதில் [TypeScript எடுத்துக்காட்டு](#-3--handle-tool-listing) இரண்டு ஹேண்ட்லர்களும் உள்ளன: அது
பெயரிடப்பட்ட கருவியைக் கண்டறிந்து, ஆர்க்யூமெண்டுகளைச் சரிபார்த்து, அதன் கால்பேக்கை அழைக்கிறது.

## சரிபார்ப்பின் மூலம் அணுகுமுறையை மேம்படுத்துதல்

கருவி ஹேண்ட்லர்களும் தங்களுக்குக் கிடைக்கும் ஆர்க்யூமெண்டுகளைச் சரிபார்க்க வேண்டும். இந்த எடுத்துக்காட்டில் Python
Pydantic-ஐயும், TypeScript Zod-ஐயும் பயன்படுத்துகிறது. இதன் நோக்கம்:

- ஒரு அம்சத்தை உருவாக்கும் தர்க்கத்தை (கருவி, வளம் அல்லது அறிவுறுத்தல்) அதற்கென உள்ள கோப்புறைக்கு நகர்த்துதல்.
- உதாரணமாக, கருவியை அழைக்கக் கோரும் உள்வரும் கோரிக்கையைச் சரிபார்க்கும் வழியைச் சேர்த்தல்.

### ஒரு அம்சத்தை உருவாக்குதல்

அம்சங்களுக்குத் தேவையான புலங்கள் வெவ்வேறாக இருக்கும். இந்த [கருவிப் பயிற்சி](#-2--creating-a-tool)
ஒரு `add` கருவியையும் அதன் உள்ளீட்டு ஸ்கீமாவையும் வரையறுக்கிறது. Python ஹேண்ட்லர் அதன்
ஆர்க்யூமெண்டுகளை Pydantic மூலம் சரிபார்க்கிறது; சரிபார்ப்புப் பிழை
அழைப்பு ஹேண்ட்லர் மூலம் கிளையன்ட்டுக்குத் தெரிவிக்கப்படுகிறது.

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

இதில் [TypeScript அழைப்பு ஹேண்ட்லர்](#-3--handle-tool-listing) உள்வரும் ஆர்க்யூமெண்டுகளை, கருவியின் Zod ஸ்கீமாவைப் பயன்படுத்திப் பாகுபடுத்தி, அதன் கால்பேக்கை இயக்குகிறது. இது
சரிபார்ப்பையும் கருவித் தர்க்கத்தையும் சர்வரின் கோரிக்கை ஹேண்ட்லர்களிடமிருந்து
தனியாகப் பிரிக்கிறது.

## பயிற்சி: குறைந்தநிலை சர்வரை உருவாக்குதல்

இந்தப் பயிற்சியில், நாம் செய்யப்போவது:

1. கருவிகளைப் பட்டியலிடுவதையும் அழைப்பதையும் கையாளும் குறைந்தநிலை சர்வரை உருவாக்குதல்.
1. மேலும் விரிவாக்கக்கூடிய கட்டமைப்பைச் செயல்படுத்துதல்.
1. கருவி அழைப்புகள் சரியாகச் சரிபார்க்கப்படுவதை உறுதிசெய்ய சரிபார்ப்பைச் சேர்த்தல்.

### -1- ஒரு கட்டமைப்பை உருவாக்குதல்

மேலும் அம்சங்களைச் சேர்க்கும்போது விரிவாக்க உதவும் கட்டமைப்பை முதலில் கவனிக்க வேண்டும். அது இதுபோல் இருக்கும்:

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

இப்போது, tools கோப்புறையில் புதிய கருவிகளை எளிதாகச் சேர்க்க உதவும் கட்டமைப்பை அமைத்துவிட்டோம். வளங்கள் மற்றும் அறிவுறுத்தல்களுக்கான துணைக் கோப்புறைகளையும் இதேபோல் உருவாக்கலாம்.

### -2- ஒரு கருவியை உருவாக்குதல்

அடுத்து, ஒரு கருவியை உருவாக்குவது எப்படி என்று பார்ப்போம். முதலில், அதை அதன் *கருவி* துணைக் கோப்புறையில் இவ்வாறு உருவாக்க வேண்டும்:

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

இதில் `add` அகராதியில் பெயர், விளக்கம், உள்ளீட்டு ஸ்கீமா, ஹேண்ட்லர் ஆகியவை உள்ளன.

மேலும் *schema.py* என்ற கோப்பும் உள்ளது; இது நமது கருவி பயன்படுத்தும் உள்ளீட்டு ஸ்கீமாவை வரையறுக்கிறது:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

மேலும், *__init__.py* கருவிகள் கோப்புறை ஒரு மாட்யூலாகக் கருதப்படுவதை உறுதிசெய்ய வேண்டும். அதில் உள்ள மாட்யூல்களையும் பின்வருமாறு வெளிப்படுத்த வேண்டும்:

```python
from .add import add

tools = {
  add["name"] : add
}
```

மேலும் கருவிகளைச் சேர்க்கும்போது இந்தக் கோப்பிலும் சேர்த்துக்கொண்டே இருக்கலாம்.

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

இங்கே, பண்புகளைக் கொண்ட அகராதியை உருவாக்குகிறோம்:

- name, இது கருவியின் பெயர்.
- rawSchema, இது Zod ஸ்கீமா; இந்தக் கருவியை அழைப்பதற்கான உள்வரும் கோரிக்கைகளைச் சரிபார்க்க இது பயன்படும்.
- inputSchema, கருவிகளைப் பட்டியலிடும்போது கிளையன்ட்களுக்கு அறிவிக்கப்படும் JSON ஸ்கீமா.
- callback, கருவியை இயக்க இது பயன்படும்.

இந்த `schema.ts` கோப்பு உள்ளீட்டு ஸ்கீமாவை வரையறுக்கிறது:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

இந்த `index.ts` கோப்பு சர்வருக்கான கருவிகளைத் தொகுக்கிறது:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

சரி, அடுத்து நமது கருவிகளைப் பட்டியலிடுவதைக் கையாள்வோம்.

### -3- கருவிப் பட்டியலைக் கையாளுதல்

அடுத்து, நமது கருவிகளின் பட்டியலைக் கையாள, அதற்கான கோரிக்கை ஹேண்ட்லரை அமைக்க வேண்டும். நமது சர்வர் கோப்பில் சேர்க்க வேண்டியது இதோ:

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

இங்கே, இந்தச் செயல்பாட்டைச் செயல்படுத்துகிறோம் `handle_list_tools` பின்னர் அதை சர்வருக்கு இவ்வாறு வழங்குகிறோம் `on_list_tools=handle_list_tools`. இந்தச் செயல்பாட்டில், கருவிகளின் பட்டியலை உருவாக்க வேண்டும். ஒவ்வொரு கருவிக்கும் பெயர், விளக்கம், உள்ளீட்டு ஸ்கீமா தேவை என்பதைக் கவனிக்கவும் (`input_schema` Python-இல், `inputSchema` wire-இல்). `convert_to_json` Pydantic மாதிரியை JSON ஸ்கீமாவாக மாற்றுகிறது. அதன் செயலாக்கத்திற்கு [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) ஐப் பார்க்கவும்.   

**TypeScript**

பட்டியலிடும் ஹேண்ட்லரைப் பதிவு செய்ய `setRequestHandler` முறைச்சொல்லுடன் `"tools/list"` இதைப் பயன்படுத்தவும்:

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

அருமை, இப்போது கருவிகளைப் பட்டியலிடும் பகுதியை முடித்துவிட்டோம். அடுத்து, கருவிகளை எப்படி அழைப்பது என்று பார்ப்போம்.

### -4- ஒரு கருவி அழைப்பைக் கையாளுதல்

ஒரு கருவியை அழைக்க, மற்றொரு கோரிக்கை ஹேண்ட்லரை அமைக்க வேண்டும். இந்த முறை, எந்த அம்சத்தை அழைக்க வேண்டும், எந்த ஆர்க்யூமெண்டுகளுடன் அழைக்க வேண்டும் என்பதைக் குறிப்பிடும் கோரிக்கையைக் கையாள்வதில் கவனம் செலுத்துவோம்.

**Python**

இது போன்ற ஒரு செயல்பாட்டைச் செயல்படுத்தி `handle_call_tool` அதை சர்வருக்கு இவ்வாறு வழங்குவோம் `on_call_tool=handle_call_tool`. அந்தச் செயல்பாட்டில், கருவியின் பெயரையும் அதன் ஆர்க்யூமெண்டையும் கண்டறிந்து, குறிப்பிட்ட கருவிக்கு அந்த ஆர்க்யூமெண்டுகள் சரியானவை என்பதை உறுதிசெய்ய வேண்டும். ஆர்க்யூமெண்டுகளை இந்தச் செயல்பாட்டிலோ அல்லது பின்னர் உண்மையான கருவியிலோ சரிபார்க்கலாம்.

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

இதில் என்ன நடக்கிறது:

- கருவியின் பெயரும் அதன் ஆர்க்யூமெண்டுகளும் கோரிக்கை அளபுருக்களிலிருந்து வருகின்றன; `params.name` மேலும் `params.arguments`.

- கருவி இவ்வாறு அழைக்கப்படுகிறது `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. ஆர்க்யூமெண்டுகளின் சரிபார்ப்பு, செயல்பாட்டைக் குறிக்கும் `handler` பண்பில் நடைபெறுகிறது; அது தோல்வியடைந்தால் விதிவிலக்கு எழுப்பப்படும். 

இதோ, குறைந்தநிலை சர்வரைப் பயன்படுத்தி கருவிகளைப் பட்டியலிடுவதும் அழைப்பதும் எப்படி என்பதை இப்போது முழுமையாகப் புரிந்துகொண்டோம்.

இங்கே உள்ள [முழுமையான எடுத்துக்காட்டைப்](./code/README.md) பார்க்கவும்

## பணி

tools கோப்புறையிலும் அதன் index-இலும் ஒரு கருவியைச் சேர்க்கவும். வளங்கள் அல்லது அறிவுறுத்தல்களுக்கு,
அதற்குரிய ஹேண்ட்லர்களையும் பதிவுகளையும் சேர்க்கவும்.

இவற்றைத் தொடக்கமாகப் பயன்படுத்தவும் [முழுமையான எடுத்துக்காட்டுகளை](./code/README.md) .

## சுருக்கம்

இந்த அத்தியாயத்தில், குறைந்தநிலை சர்வர் அணுகுமுறை எவ்வாறு செயல்படுகிறது, மேலும் தொடர்ந்து விரிவாக்கக்கூடிய நேர்த்தியான கட்டமைப்பை உருவாக்க அது எவ்வாறு உதவும் என்பதைப் பார்த்தோம். சரிபார்ப்பைப் பற்றியும் கலந்துரையாடினோம்; உள்ளீடுகளைச் சரிபார்க்கும் ஸ்கீமாக்களை உருவாக்க சரிபார்ப்பு நூலகங்களை எவ்வாறு பயன்படுத்துவது என்றும் கற்றுக்கொண்டீர்கள்.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

குறைந்தநிலை ஹேண்ட்லரில் ஆர்க்யூமெண்டுகளை ஏன் சரிபார்க்க வேண்டும்? அழைப்பாளர் தவறான உள்ளீட்டை அனுப்பக்கூடும்;
அது அறிவிக்கப்பட்ட ஸ்கீமாவுடன் பொருந்தும் என்று கருதாமல், ஹேண்ட்லர் அதை நிராகரிக்க வேண்டும்.

## அடுத்து என்ன

திரும்பிச் செல்லவும் [கற்றல் பாதைக்கு](../README.md#your-learning-path) அல்லது இதை ஆராயவும்
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->