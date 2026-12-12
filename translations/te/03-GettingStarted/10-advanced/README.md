# అధునాతన సర్వర్ వినియోగం

ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** అధునాతనం; ఐచ్ఛికం. **ప్రణాళికాబద్ధ సమయం:** 60–120 నిమిషాలు, మినహాయించి
సెటప్ సమయం. **ముందస్తు అవసరం:** లో సర్వర్‌ను రూపొందించి పరీక్షించండి
[ప్రధాన అభ్యాస మార్గం](../README.md#your-learning-path).

**ఐచ్ఛిక మార్గం:** నుంచి [అభ్యాస మార్గం](../README.md#your-learning-path);
ఆపై దానికి తిరిగి వెళ్లండి లేదా అన్వేషించండి
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## మీరు ఏమి నేర్చుకుంటారు

ఉన్నత-స్థాయి నమోదు విధానాన్ని తక్కువ-స్థాయి హ్యాండ్లర్‌లతో పోల్చండి; టూల్
ఆర్గ్యుమెంట్‌లను Pydantic లేదా Zod ఉపయోగించి ధృవీకరించండి.

క్రింద ఉన్న కోడ్ భాగాలు అమలులోని ఒక్కో భాగాన్ని వివరిస్తాయి.
పూర్తి సెటప్ మరియు అమలు చేయగల ఉదాహరణల కోసం, ఎంచుకోండి
[Python లేదా TypeScript గైడ్](./code/README.md).

MCP SDKలో రెండు వేర్వేరు రకాల సర్వర్‌లు అందుబాటులో ఉన్నాయి: సాధారణ సర్వర్, తక్కువ-స్థాయి సర్వర్. సాధారణంగా, ఫీచర్‌లను జోడించడానికి మీరు సాధారణ సర్వర్‌ను ఉపయోగిస్తారు. అయితే, కొన్ని సందర్భాల్లో తక్కువ-స్థాయి సర్వర్‌పై ఆధారపడాలనుకోవచ్చు. ఉదాహరణకు:

- మెరుగైన నిర్మాణం. సాధారణ సర్వర్‌తోనూ, తక్కువ-స్థాయి సర్వర్‌తోనూ శుభ్రమైన నిర్మాణాన్ని సృష్టించడం సాధ్యమే; అయితే తక్కువ-స్థాయి సర్వర్‌తో ఇది కొంచెం సులభమని వాదించవచ్చు.
- ప్రోటోకాల్ నియంత్రణ. తక్కువ-స్థాయి సర్వర్ టైప్ చేసిన అభ్యర్థన హ్యాండ్లర్‌లను
  నేరుగా అందిస్తుంది. క్లయింట్ యాజమాన్యంలోని మోడల్ కాల్‌ల కోసం, నిలిపివేసిన
  [నేరుగా ప్రొవైడర్‌కు అనుసంధానించే LLM క్లయింట్‌లను](../03-llm-client/README.md)కాకుండా ఉపయోగించండి
  సాంప్లింగ్. సున్నితమైనవి కాని వినియోగదారు ఇన్‌పుట్ కోసం, ఉపయోగించండి
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## సాధారణ సర్వర్ వర్సెస్ తక్కువ-స్థాయి సర్వర్

సాధారణ సర్వర్‌తో MCP సర్వర్‌ను సృష్టించడం ఇలా ఉంటుంది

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

ఇక్కడ ఉద్దేశం ఏమిటంటే, సర్వర్‌లో ఉండాలని మీరు కోరుకునే ప్రతి టూల్, రిసోర్స్ లేదా ప్రాంప్ట్‌ను స్పష్టంగా జోడిస్తారు. అలా చేయడంలో తప్పేమీ లేదు.  

### తక్కువ-స్థాయి సర్వర్ విధానం

తక్కువ-స్థాయి విధానంలో, ప్రోటోకాల్ పద్ధతులను నేరుగా మీరు నిర్వహిస్తారు. ఈ ఉదాహరణలోని
టూల్స్ కోసం, రెండు హ్యాండ్లర్‌లను నిర్వచించండి:

- అన్ని టూల్స్‌ను జాబితా చేయడం. టూల్స్‌ను జాబితా చేయడానికి చేసే అన్ని ప్రయత్నాలకూ ఒక ఫంక్షన్ బాధ్యత వహిస్తుంది.
- అన్ని టూల్స్‌ను పిలవడం. ఇక్కడ కూడా, టూల్‌కు చేసే కాల్‌లను ఒకే ఫంక్షన్ నిర్వహిస్తుంది

ఇది బహుశా తక్కువ పనిలా అనిపిస్తుంది, కదా? అంటే, టూల్‌ను నమోదు చేయడానికి బదులుగా, అన్ని టూల్స్‌ను జాబితా చేసినప్పుడు అది జాబితాలో ఉండేలా, టూల్‌ను పిలవమని అభ్యర్థన వచ్చినప్పుడు అది పిలవబడేలా చూసుకుంటే చాలు. 

కోడ్ ఇప్పుడు ఎలా ఉందో చూద్దాం:

**Python:** SDK 2.xలో (`mcp>=2.3.0,<3`), అసింక్ హ్యాండ్లర్‌లను
`Server` కన్‌స్ట్రక్టర్‌కు పంపండి. ప్రతి హ్యాండ్లర్‌కు అభ్యర్థన సందర్భం, టైప్ చేసిన పరామితులు అందుతాయి
మరియు పూర్తి ఫలిత ఆబ్జెక్ట్‌ను తిరిగి ఇస్తుంది. ఈ అభ్యాసంలో చూపించేది
[జాబితా హ్యాండ్లర్](#-3--handle-tool-listing).

ది [TypeScript జాబితా హ్యాండ్లర్](#-3--handle-tool-listing) అదే
అభ్యాసంలో కనిపిస్తుంది.

ఈ హ్యాండ్లర్‌లు టూల్ నిర్వచనాలను తిరిగి ఇస్తాయి. ప్రతి టూల్‌కు పేరు, ఇన్‌పుట్
స్కీమా ఉంటాయి; Python అభ్యాసంలో వివరణ కూడా ఉంటుంది. నిర్వచనాలను
ఉదాహరణకు, వేరే ఫోల్డర్‌లో ఉంచవచ్చు:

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

చాలా బాగుంది, మన నిర్మాణాన్ని చాలా శుభ్రంగా కనిపించేలా రూపొందించవచ్చు.

టూల్స్‌ను పిలవడం ఎలా? అదే ఆలోచనా—ఏ టూల్‌నైనా పిలవడానికి ఒకే హ్యాండ్లరా? అవును, సరిగ్గా. దానికి సంబంధించిన కోడ్ ఇదిగో:

**Python:** చూడండి [కాల్ హ్యాండ్లర్‌ను](#-4--handle-calling-a-tool) అభ్యాసంలో.
ఇది పేరుతో పేర్కొన్న టూల్‌ను ఎంచుకుని, దాని ఆర్గ్యుమెంట్‌లను ధృవీకరించి, టూల్ ఫలితాన్ని తిరిగి ఇస్తుంది.

ది [TypeScript ఉదాహరణ](#-3--handle-tool-listing) రెండు హ్యాండ్లర్‌లను కలిగి ఉంటుంది: ఇది
పేరుతో పేర్కొన్న టూల్‌ను కనుగొని, ఆర్గ్యుమెంట్‌లను ధృవీకరించి, దాని కాల్‌బ్యాక్‌ను పిలుస్తుంది.

## ధృవీకరణతో విధానాన్ని మెరుగుపరచడం

టూల్ హ్యాండ్లర్‌లు తాము స్వీకరించే ఆర్గ్యుమెంట్‌లను కూడా ధృవీకరించాలి. ఈ ఉదాహరణలో Python
Pydanticను, TypeScript Zodను ఉపయోగిస్తాయి. దీని ఉద్దేశం:

- ఫీచర్‌ను సృష్టించే లాజిక్‌ను (టూల్, రిసోర్స్ లేదా ప్రాంప్ట్) దాని ప్రత్యేక ఫోల్డర్‌కు తరలించండి.
- ఉదాహరణకు, టూల్‌ను పిలవమని కోరే ఇన్‌కమింగ్ అభ్యర్థనను ధృవీకరించే మార్గాన్ని జోడించండి.

### ఫీచర్‌ను సృష్టించండి

ఫీచర్‌లకు వేర్వేరు తప్పనిసరి ఫీల్డ్‌లు ఉంటాయి. ఈ [టూల్ అభ్యాసం](#-2--creating-a-tool)
ఒక `add` టూల్‌ను, దాని ఇన్‌పుట్ స్కీమాను నిర్వచిస్తుంది. Python హ్యాండ్లర్ దాని
ఆర్గ్యుమెంట్‌లను Pydanticతో ధృవీకరిస్తుంది; ధృవీకరణ లోపాన్ని
కాల్ హ్యాండ్లర్ క్లయింట్‌కు తెలియజేస్తుంది.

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

ది [TypeScript కాల్ హ్యాండ్లర్](#-3--handle-tool-listing) ఇన్‌కమింగ్ ఆర్గ్యుమెంట్‌లను టూల్‌కి చెందిన Zod స్కీమాతో పార్స్ చేసి, ఆపై
దాని కాల్‌బ్యాక్‌ను అమలు చేస్తుంది. దీనివల్ల ధృవీకరణ, టూల్ లాజిక్‌లు సర్వర్ అభ్యర్థన హ్యాండ్లర్‌ల నుంచి
వేరుపడతాయి.

## అభ్యాసం: తక్కువ-స్థాయి సర్వర్‌ను సృష్టించడం

ఈ అభ్యాసంలో, మనం చేయబోయేవి:

1. టూల్‌లను జాబితా చేయడం, పిలవడం నిర్వహించే తక్కువ-స్థాయి సర్వర్‌ను సృష్టించడం.
1. మీరు విస్తరించగల నిర్మాణాన్ని అమలు చేయడం.
1. మీ టూల్ కాల్‌లు సరిగ్గా ధృవీకరించబడేలా ధృవీకరణను జోడించడం.

### -1- ఒక నిర్మాణాన్ని రూపొందించండి

మనం పరిష్కరించాల్సిన మొదటి విషయం, మరిన్ని ఫీచర్‌లు జోడించినప్పుడు విస్తరించేందుకు సహాయపడే నిర్మాణం. అది ఇలా ఉంటుంది:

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

ఇప్పుడు, tools ఫోల్డర్‌లో కొత్త టూల్‌లను సులభంగా జోడించగల నిర్మాణాన్ని ఏర్పాటు చేశాం. resources, prompts కోసం ఉపడైరెక్టరీలను జోడించడానికి కూడా ఇదే విధానాన్ని అనుసరించండి.

### -2- టూల్‌ను సృష్టించడం

తర్వాత టూల్‌ను ఎలా సృష్టించాలో చూద్దాం. ముందుగా, దాన్ని దాని *టూల్* ఉపడైరెక్టరీలో ఇలా సృష్టించాలి:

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

ది `add` డిక్షనరీలో పేరు, వివరణ, ఇన్‌పుట్ స్కీమా, హ్యాండ్లర్ ఉంటాయి.

అలాగే *schema.py* ఉంది; ఇది మా టూల్ ఉపయోగించే ఇన్‌పుట్ స్కీమాను నిర్వచిస్తుంది:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

మనం *__init__.py* ని కూడా నింపాలి, తద్వారా tools డైరెక్టరీని మాడ్యూల్‌గా పరిగణిస్తారు. అదనంగా, అందులోని మాడ్యూల్‌లను ఇలా అందుబాటులోకి తేవాలి:

```python
from .add import add

tools = {
  add["name"] : add
}
```

మరిన్ని టూల్‌లు జోడిస్తున్నప్పుడు ఈ ఫైల్‌కు మరిన్ని అంశాలను జోడించవచ్చు.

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

ఇక్కడ మేము ఈ ప్రాపర్టీలతో కూడిన డిక్షనరీని సృష్టిస్తాము:

- name, ఇది టూల్ పేరు.
- rawSchema, ఇది Zod స్కీమా; ఈ టూల్‌ను పిలవడానికి వచ్చే ఇన్‌కమింగ్ అభ్యర్థనలను ధృవీకరించడానికి దీన్ని ఉపయోగిస్తారు.
- inputSchema, క్లయింట్లు టూల్‌లను జాబితా చేసినప్పుడు వారికి ప్రకటించే JSON స్కీమా.
- callback, టూల్‌ను అమలు చేయడానికి దీన్ని ఉపయోగిస్తారు.

ది `schema.ts` ఫైల్ ఇన్‌పుట్ స్కీమాను నిర్వచిస్తుంది:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ది `index.ts` ఫైల్ సర్వర్ కోసం టూల్‌లను సమీకరిస్తుంది:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

బాగుంది, ఇప్పుడు మన టూల్‌ల జాబితాను నిర్వహించడం చూద్దాం.

### -3- టూల్‌ల జాబితాను నిర్వహించండి

తర్వాత, టూల్‌ల జాబితాను నిర్వహించడానికి అభ్యర్థన హ్యాండ్లర్‌ను సెటప్ చేయాలి. మన సర్వర్ ఫైల్‌కు జోడించాల్సింది ఇదిగో:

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

ఇక్కడ, మేము ఈ ఫంక్షన్‌ను అమలు చేస్తాము `handle_list_tools` ఆపై దాన్ని సర్వర్‌కు ఇలా పంపుతాము `on_list_tools=handle_list_tools`. ఈ ఫంక్షన్‌లో, టూల్‌ల జాబితాను రూపొందించాలి. ప్రతి టూల్‌కు పేరు, వివరణ, ఇన్‌పుట్ స్కీమా ఉండాలని గమనించండి (`input_schema` Pythonలో, `inputSchema` వైర్‌పైకి పంపేటప్పుడు). `convert_to_json` Pydantic మోడల్‌ను JSON స్కీమాగా మారుస్తుంది; దాని అమలుకు [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) చూడండి.   

**TypeScript**

ఉపయోగించండి `setRequestHandler` పద్ధతితో పాటు ఈ స్ట్రింగ్‌ను `"tools/list"` జాబితా హ్యాండ్లర్‌ను ఇన్‌స్టాల్ చేయడానికి:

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

బాగుంది, ఇప్పుడు టూల్‌లను జాబితా చేసే భాగాన్ని పరిష్కరించాం. తర్వాత టూల్‌లను ఎలా పిలవవచ్చో చూద్దాం.

### -4- టూల్ కాల్‌ను నిర్వహించండి

టూల్‌ను పిలవడానికి, మరో అభ్యర్థన హ్యాండ్లర్‌ను సెటప్ చేయాలి. ఈసారి ఏ ఫీచర్‌ను, ఏ ఆర్గ్యుమెంట్‌లతో పిలవాలో తెలిపే అభ్యర్థనను నిర్వహించడంపై దృష్టి పెడతాం.

**Python**

ఇలాంటి ఫంక్షన్‌ను అమలు చేసి `handle_call_tool` సర్వర్‌కు ఇలా పంపుదాం `on_call_tool=handle_call_tool`. ఆ ఫంక్షన్‌లో, టూల్ పేరు, దాని ఆర్గ్యుమెంట్‌ను పార్స్ చేసి, ఆ టూల్‌కు ఆ ఆర్గ్యుమెంట్‌లు చెల్లుబాటు అవుతాయో లేదో నిర్ధారించాలి. ఆర్గ్యుమెంట్‌లను ఈ ఫంక్షన్‌లో లేదా తర్వాత అసలు టూల్‌లో ధృవీకరించవచ్చు.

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

ఇక్కడ జరిగేది ఇలా:

- టూల్ పేరు, దాని ఆర్గ్యుమెంట్‌లు అభ్యర్థన పరామితుల నుంచి వస్తాయి, `params.name` మరియు `params.arguments`.

- టూల్‌ను దీనితో పిలుస్తారు `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. ఆర్గ్యుమెంట్‌ల ధృవీకరణ `handler` ప్రాపర్టీలోని ఫంక్షన్ ద్వారా జరుగుతుంది; అది విఫలమైతే మినహాయింపు వస్తుంది. 

అంతే, తక్కువ-స్థాయి సర్వర్‌తో టూల్‌లను జాబితా చేయడం, పిలవడం గురించి ఇప్పుడు మనకు పూర్తి అవగాహన వచ్చింది.

చూడండి [పూర్తి ఉదాహరణను](./code/README.md) ఇక్కడ

## అసైన్‌మెంట్

tools డైరెక్టరీకి, దాని indexకు ఒక టూల్‌ను జోడించండి. resources లేదా prompts కోసం,
సంబంధిత హ్యాండ్లర్‌లు, నమోదులను కూడా జోడించండి.

ఉపయోగించండి [పూర్తి ఉదాహరణలను](./code/README.md) ప్రారంభ బిందువుగా.

## సారాంశం

ఈ అధ్యాయంలో, తక్కువ-స్థాయి సర్వర్ విధానం ఎలా పనిచేస్తుందో, దాని సాయంతో విస్తరించుకుంటూ వెళ్లగల మంచి నిర్మాణాన్ని ఎలా సృష్టించవచ్చో చూశాం. ధృవీకరణ గురించి కూడా చర్చించాం; ఇన్‌పుట్ ధృవీకరణ కోసం స్కీమాలను రూపొందించడానికి ధృవీకరణ లైబ్రరీలను ఎలా ఉపయోగించాలో చూపించాం.

## మీ అవగాహనను పరీక్షించుకోండి

తక్కువ-స్థాయి హ్యాండ్లర్‌లో ఆర్గ్యుమెంట్‌లను ఎందుకు ధృవీకరించాలి? కాలర్ చెల్లని ఇన్‌పుట్‌ను పంపవచ్చు;
అది ప్రకటించిన స్కీమాకు సరిపోతుందని ఊహించకుండా, హ్యాండ్లర్ దాన్ని తిరస్కరించాలి.

## తర్వాత ఏమిటి

తిరిగి వెళ్లండి [అభ్యాస మార్గానికి](../README.md#your-learning-path) లేదా అన్వేషించండి
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->