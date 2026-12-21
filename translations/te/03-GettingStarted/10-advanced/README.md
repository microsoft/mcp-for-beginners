# అధునాతన సర్వర్ వినియోగం

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** అధునాతనం; ఐచ్ఛికం. **అంచనా సమయం:** 60–120 నిమిషాలు, మినహా
సెటప్. **ముందస్తు అవసరం:** లో సర్వర్‌ను రూపొందించి పరీక్షించండి
[ప్రధాన అభ్యాస మార్గం](../README.md#your-learning-path).

**ఐచ్ఛిక మార్గం:** నుండి [అభ్యాస మార్గం](../README.md#your-learning-path);
ఆపై దానికి తిరిగి వెళ్లండి లేదా అన్వేషించండి
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## మీరు ఏమి నేర్చుకుంటారు

హై-లెవల్ రిజిస్ట్రేషన్‌ను లో-లెవల్ హ్యాండ్లర్‌లతో పోల్చి, టూల్
ఆర్గ్యుమెంట్‌లను Pydantic లేదా Zod ఉపయోగించి ధృవీకరించండి.

క్రింది కోడ్ భాగాలు అమలులోని ఒక్కో భాగాన్ని వివరిస్తాయి.
పూర్తి సెటప్ మరియు అమలు చేయగల ఉదాహరణల కోసం, ఎంచుకోండి
[Python లేదా TypeScript గైడ్](./code/README.md).

MCP SDKలో రెండు రకాల సర్వర్‌లు అందుబాటులో ఉన్నాయి: సాధారణ సర్వర్ మరియు లో-లెవల్ సర్వర్. సాధారణంగా, ఫీచర్‌లను జోడించడానికి సాధారణ సర్వర్‌ను ఉపయోగిస్తారు. అయితే కొన్ని సందర్భాల్లో, మీరు లో-లెవల్ సర్వర్‌పై ఆధారపడాలనుకోవచ్చు. ఉదాహరణకు:

- మెరుగైన ఆర్కిటెక్చర్. సాధారణ సర్వర్ మరియు లో-లెవల్ సర్వర్ రెండింటితోనూ శుభ్రమైన ఆర్కిటెక్చర్‌ను రూపొందించవచ్చు; అయితే లో-లెవల్ సర్వర్‌తో ఇది కొంచెం సులభమని వాదించవచ్చు.
- ప్రోటోకాల్ నియంత్రణ. లో-లెవల్ సర్వర్ టైప్ చేసిన అభ్యర్థన హ్యాండ్లర్‌లను
  నేరుగా అందిస్తుంది. క్లయింట్ యాజమాన్యంలోని మోడల్ కాల్‌ల కోసం, వాడుకలో లేని
  [డైరెక్ట్-ప్రొవైడర్ LLM క్లయింట్‌లను](../03-llm-client/README.md)కాకుండా ఉపయోగించండి
  శాంప్లింగ్. సున్నితమైనవి కాని వినియోగదారు ఇన్‌పుట్ కోసం, ఉపయోగించండి
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## సాధారణ సర్వర్ vs లో-లెవల్ సర్వర్

సాధారణ సర్వర్‌తో MCP సర్వర్‌ను ఇలా సృష్టిస్తారు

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

సర్వర్‌లో ఉండాలని మీరు కోరుకునే ప్రతి టూల్, రిసోర్స్ లేదా ప్రాంప్ట్‌ను స్పష్టంగా జోడించాలన్నదే ఇక్కడ ముఖ్యాంశం. ఇందులో తప్పేమీ లేదు.  

### లో-లెవల్ సర్వర్ విధానం

లో-లెవల్ విధానంలో, మీరు ప్రోటోకాల్ మెథడ్‌లను నేరుగా నిర్వహిస్తారు. ఈ ఉదాహరణలోని
టూల్‌ల కోసం, రెండు హ్యాండ్లర్‌లను నిర్వచించండి:

- అన్ని టూల్‌లను జాబితా చేయడం. టూల్‌లను జాబితా చేయడానికి చేసే అన్ని అభ్యర్థనలను ఒక ఫంక్షన్ నిర్వహిస్తుంది.
- అన్ని టూల్‌లను కాల్ చేయడం. ఇక్కడ కూడా, టూల్ కాల్‌లను ఒకే ఫంక్షన్ నిర్వహిస్తుంది

అంటే పని తక్కువగా ఉండొచ్చని అనిపిస్తోందా? టూల్‌ను రిజిస్టర్ చేయడానికి బదులుగా, అన్ని టూల్‌లను జాబితా చేసినప్పుడు అది జాబితాలో ఉండేలా, టూల్‌ను కాల్ చేయడానికి అభ్యర్థన వచ్చినప్పుడు అది కాల్ అయ్యేలా చూసుకుంటే చాలు. 

ఇప్పుడు కోడ్ ఎలా ఉందో చూద్దాం:

**Python:** SDK 2.xలో (`mcp>=2.3.0,<3`), అసింక్ హ్యాండ్లర్‌లను
`Server` కన్‌స్ట్రక్టర్‌కు పంపండి. ప్రతి హ్యాండ్లర్‌కు అభ్యర్థన సందర్భం, టైప్ చేసిన పారామీటర్‌లు అందుతాయి
మరియు పూర్తి ఫలిత ఆబ్జెక్ట్‌ను తిరిగి ఇస్తుంది. ఈ అభ్యాసంలో చూపించేది
[జాబితా హ్యాండ్లర్](#-3--handle-tool-listing).

ది [TypeScript జాబితా హ్యాండ్లర్](#-3--handle-tool-listing) అదే
అభ్యాసంలో కనిపిస్తుంది.

ఈ హ్యాండ్లర్‌లు టూల్ నిర్వచనాలను తిరిగి ఇస్తాయి. ప్రతి టూల్‌కు పేరు, ఇన్‌పుట్
స్కీమా ఉంటాయి; Python అభ్యాసంలో వివరణ కూడా ఉంటుంది. నిర్వచనాలను
ఉదాహరణకు, ప్రత్యేక ఫోల్డర్‌లో ఉంచవచ్చు:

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

బాగుంది, మన ఆర్కిటెక్చర్‌ను చాలా శుభ్రంగా కనిపించేలా రూపొందించవచ్చు.

టూల్‌లను కాల్ చేయడం సంగతేంటి? అన్ని టూల్‌లకు ఒకే హ్యాండ్లర్‌ను ఉపయోగించాలనే అదే ఆలోచనా? అవును, ఖచ్చితంగా. దానికి సంబంధించిన కోడ్ ఇదిగో:

**Python:** చూడండి [కాల్ హ్యాండ్లర్‌ను](#-4--handle-calling-a-tool) అభ్యాసంలో.
ఇది పేరుతో పేర్కొన్న టూల్‌ను ఎంచుకుని, దాని ఆర్గ్యుమెంట్‌లను ధృవీకరించి, టూల్ ఫలితాన్ని తిరిగి ఇస్తుంది.

ది [TypeScript ఉదాహరణలో](#-3--handle-tool-listing) రెండు హ్యాండ్లర్‌లూ ఉన్నాయి: అది
పేరుతో పేర్కొన్న టూల్‌ను కనుగొని, ఆర్గ్యుమెంట్‌లను ధృవీకరించి, దాని కాల్‌బ్యాక్‌ను పిలుస్తుంది.

## ధృవీకరణతో విధానాన్ని మెరుగుపరచడం

టూల్ హ్యాండ్లర్‌లు తమకు అందిన ఆర్గ్యుమెంట్‌లను కూడా ధృవీకరించాలి. ఈ ఉదాహరణలో Python
Pydanticను, TypeScript Zodను ఉపయోగిస్తాయి. ఉద్దేశం ఇలా ఉంది:

- ఫీచర్‌ను రూపొందించే లాజిక్‌ను (టూల్, రిసోర్స్ లేదా ప్రాంప్ట్) దానికి ప్రత్యేకమైన ఫోల్డర్‌లోకి తరలించండి.
- ఉదాహరణకు, టూల్‌ను కాల్ చేయమని అడిగే ఇన్‌కమింగ్ అభ్యర్థనను ధృవీకరించే విధానాన్ని జోడించండి.

### ఫీచర్‌ను రూపొందించండి

ఫీచర్‌లకు వేర్వేరు అవసరమైన ఫీల్డ్‌లు ఉంటాయి. ఈ [టూల్ అభ్యాసం](#-2--creating-a-tool)
ఒక `add` టూల్‌ను, దాని ఇన్‌పుట్ స్కీమాను నిర్వచిస్తుంది. Python హ్యాండ్లర్ దాని
ఆర్గ్యుమెంట్‌లను Pydanticతో ధృవీకరిస్తుంది; ధృవీకరణ లోపాన్ని క్లయింట్‌కు
కాల్ హ్యాండ్లర్ నివేదిస్తుంది.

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

ది [TypeScript కాల్ హ్యాండ్లర్](#-3--handle-tool-listing) ఇన్‌కమింగ్ ఆర్గ్యుమెంట్‌లను
దాని కాల్‌బ్యాక్‌ను పిలిచే ముందు టూల్ యొక్క Zod స్కీమాతో పార్స్ చేస్తుంది. దీని వల్ల
ధృవీకరణ, టూల్ లాజిక్ సర్వర్ అభ్యర్థన హ్యాండ్లర్‌ల నుంచి వేరవుతాయి.

## అభ్యాసం: లో-లెవల్ సర్వర్‌ను సృష్టించడం

ఈ అభ్యాసంలో, మనం చేయబోయేది:

1. టూల్‌ల జాబితా చేయడం, వాటిని కాల్ చేయడం నిర్వహించే లో-లెవల్ సర్వర్‌ను సృష్టించడం.
1. మీరు విస్తరించగల ఆర్కిటెక్చర్‌ను అమలు చేయడం.
1. మీ టూల్ కాల్‌లు సరిగ్గా ధృవీకరించబడేలా ధృవీకరణను జోడించడం.

### -1- ఆర్కిటెక్చర్‌ను రూపొందించండి

మరిన్ని ఫీచర్‌లను జోడిస్తున్నప్పుడు విస్తరించగలిగేలా ఉండే ఆర్కిటెక్చర్‌ను ముందుగా రూపొందించాలి. ఇది ఇలా ఉంటుంది:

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

ఇప్పుడు, tools ఫోల్డర్‌లో కొత్త టూల్‌లను సులభంగా జోడించగల ఆర్కిటెక్చర్‌ను ఏర్పాటు చేశాం. resources, prompts కోసం ఉపడైరెక్టరీలను జోడించడానికి కూడా దీన్ని అనుసరించవచ్చు.

### -2- టూల్‌ను సృష్టించడం

తర్వాత టూల్‌ను ఎలా సృష్టించాలో చూద్దాం. మొదట, దాన్ని దాని *టూల్* ఉపడైరెక్టరీలో ఇలా సృష్టించాలి:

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

అలాగే, *schema.py* అనే ఫైల్ కూడా ఉంది; ఇది మన టూల్ ఉపయోగించే ఇన్‌పుట్ స్కీమాను నిర్వచించడానికి ఉపయోగపడుతుంది:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

మనం *__init__.py* ని కూడా నింపాలి, తద్వారా tools డైరెక్టరీని మాడ్యూల్‌గా పరిగణిస్తారు. అంతేకాక, అందులోని మాడ్యూల్‌లను ఇలా అందుబాటులో ఉంచాలి:

```python
from .add import add

tools = {
  add["name"] : add
}
```

మరిన్ని టూల్‌లను జోడిస్తున్నప్పుడు ఈ ఫైల్‌కు జోడిస్తూ ఉండవచ్చు.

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

ఇక్కడ మనం లక్షణాలతో కూడిన డిక్షనరీని సృష్టిస్తాం:

- name, ఇది టూల్ పేరు.
- rawSchema, ఇది Zod స్కీమా; ఈ టూల్‌ను కాల్ చేయడానికి వచ్చే అభ్యర్థనలను ధృవీకరించడానికి ఇది ఉపయోగపడుతుంది.
- inputSchema, క్లయింట్‌లు టూల్‌లను జాబితా చేసినప్పుడు వారికి అందించే JSON స్కీమా.
- callback, టూల్‌ను అమలు చేయడానికి ఇది ఉపయోగపడుతుంది.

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

బాగుంది, ఇప్పుడు మన టూల్‌ల జాబితాను నిర్వహించడం కొనసాగిద్దాం.

### -3- టూల్‌ల జాబితాను నిర్వహించండి

తర్వాత, మన టూల్‌ల జాబితాను నిర్వహించడానికి అభ్యర్థన హ్యాండ్లర్‌ను ఏర్పాటు చేయాలి. సర్వర్ ఫైల్‌కు మనం జోడించాల్సింది ఇదిగో:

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

ఇక్కడ మనం ఫంక్షన్‌ను అమలు చేస్తాం `handle_list_tools` తర్వాత దాన్ని సర్వర్‌కు ఇలా పంపిస్తాం `on_list_tools=handle_list_tools`. ఈ ఫంక్షన్‌లో, మనం టూల్‌ల జాబితాను తయారు చేయాలి. ప్రతి టూల్‌కు పేరు, వివరణ, ఇన్‌పుట్ స్కీమా ఉండాలని గమనించండి (`input_schema` Pythonలో, `inputSchema` వైర్‌పై). `convert_to_json` Pydantic మోడల్‌ను JSON స్కీమాగా మారుస్తుంది; అమలు కోసం చూడండి [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) ఫైల్‌ను.   

**TypeScript**

జాబితా హ్యాండ్లర్‌ను ఇన్‌స్టాల్ చేయడానికి `setRequestHandler` మెథడ్ స్ట్రింగ్‌తో `"tools/list"` ని ఉపయోగించండి:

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

బాగుంది, ఇప్పుడు టూల్‌ల జాబితా చేసే భాగాన్ని పరిష్కరించాం. తర్వాత టూల్‌లను ఎలా కాల్ చేయాలో చూద్దాం.

### -4- టూల్ కాల్‌ను నిర్వహించండి

టూల్‌ను కాల్ చేయడానికి, మరో అభ్యర్థన హ్యాండ్లర్‌ను ఏర్పాటు చేయాలి. ఈసారి, ఏ ఫీచర్‌ను, ఎలాంటి ఆర్గ్యుమెంట్‌లతో కాల్ చేయాలో తెలిపే అభ్యర్థనను నిర్వహించాలి.

**Python**

ఇలాంటి ఫంక్షన్‌ను అమలు చేసి `handle_call_tool` దాన్ని సర్వర్‌కు ఇలా పంపిద్దాం `on_call_tool=handle_call_tool`. ఆ ఫంక్షన్‌లో, టూల్ పేరు, దాని ఆర్గ్యుమెంట్‌ను తీసి, ఆ టూల్‌కు ఆ ఆర్గ్యుమెంట్‌లు చెల్లుబాటు అవుతాయో లేదో నిర్ధారించాలి. ఆర్గ్యుమెంట్‌లను ఈ ఫంక్షన్‌లో లేదా టూల్‌లోనే తదుపరి దశలో ధృవీకరించవచ్చు.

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

ఇక్కడ జరిగేది ఇలా ఉంది:

- టూల్ పేరు, దాని ఆర్గ్యుమెంట్‌లు అభ్యర్థన పారామీటర్‌ల నుంచి వస్తాయి, `params.name` మరియు `params.arguments`.

- టూల్‌ను దీనితో కాల్ చేస్తారు `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. ఆర్గ్యుమెంట్‌ల ధృవీకరణ `handler` ప్రాపర్టీలో జరుగుతుంది; ఇది ఒక ఫంక్షన్‌ను సూచిస్తుంది. అది విఫలమైతే, మినహాయింపు వస్తుంది. 

ఇప్పుడు, లో-లెవల్ సర్వర్‌ను ఉపయోగించి టూల్‌లను జాబితా చేయడం, కాల్ చేయడం గురించి పూర్తి అవగాహన వచ్చింది.

చూడండి [పూర్తి ఉదాహరణను](./code/README.md) ఇక్కడ

## అసైన్‌మెంట్

tools డైరెక్టరీకి, దాని index‌కు ఒక టూల్‌ను జోడించండి. రిసోర్స్‌లు లేదా ప్రాంప్ట్‌ల కోసం,
సంబంధిత హ్యాండ్లర్‌లు, రిజిస్ట్రేషన్‌లను కూడా జోడించండి.

ఉపయోగించండి [పూర్తి ఉదాహరణలను](./code/README.md) ప్రారంభ నమూనాగా.

## సారాంశం

ఈ అధ్యాయంలో, లో-లెవల్ సర్వర్ విధానం ఎలా పనిచేస్తుందో, దానితో విస్తరించగల చక్కని ఆర్కిటెక్చర్‌ను ఎలా రూపొందించవచ్చో చూశాం. ధృవీకరణ గురించి కూడా చర్చించాం; ఇన్‌పుట్ ధృవీకరణ కోసం స్కీమాలను రూపొందించేందుకు ధృవీకరణ లైబ్రరీలను ఎలా ఉపయోగించాలో చూపించాం.

## మీ అవగాహనను పరీక్షించుకోండి

లో-లెవల్ హ్యాండ్లర్‌లో ఆర్గ్యుమెంట్‌లను ఎందుకు ధృవీకరించాలి? కాలర్ చెల్లని ఇన్‌పుట్‌ను పంపవచ్చు;
అది ప్రకటించిన స్కీమాకు సరిపోతుందని ఊహించకుండా, హ్యాండ్లర్ ఆ ఇన్‌పుట్‌ను తిరస్కరించాలి.

## తర్వాత ఏమిటి

తిరిగి వెళ్లండి [అభ్యాస మార్గానికి](../README.md#your-learning-path) లేదా అన్వేషించండి
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->