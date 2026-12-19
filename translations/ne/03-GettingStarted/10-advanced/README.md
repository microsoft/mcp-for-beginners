# उन्नत सर्भर प्रयोग

यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** उन्नत; ऐच्छिक। **योजनाका लागि अनुमानित समय:** ६०–१२० मिनेट, बाहेक
सेटअप। **पूर्वापेक्षा:** यसमा सर्भर बनाउने र परीक्षण गर्ने
[कोर सिकाइ मार्ग](../README.md#your-learning-path).

**ऐच्छिक मार्ग:** बाट [सिकाइ मार्ग](../README.md#your-learning-path);
त्यसपछि यसमा फर्कनुहोस् वा अन्वेषण गर्नुहोस्
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## तपाईंले के सिक्नुहुनेछ

उच्च-स्तरीय दर्तालाई निम्न-स्तरीय ह्यान्डलरसँग तुलना गर्नुहोस् र Pydantic वा Zod प्रयोग गरी टुलका
तर्कहरू प्रमाणीकरण गर्नुहोस्।

तलका कोडका अंशहरूले कार्यान्वयनका अलग-अलग भागहरू देखाउँछन्।
पूर्ण सेटअप र चलाउन मिल्ने उदाहरणहरूका लागि, छान्नुहोस्
[Python वा TypeScript मार्गदर्शिका](./code/README.md).

MCP SDK मा दुई प्रकारका सर्भर उपलब्ध छन्: सामान्य सर्भर र निम्न-स्तरीय सर्भर। सामान्यतया, सुविधाहरू थप्न नियमित सर्भर प्रयोग गर्नुहुन्छ। तर केही अवस्थामा निम्न-स्तरीय सर्भरमा भर पर्न चाहनुहुन्छ, जस्तै:

- राम्रो आर्किटेक्चर। नियमित सर्भर र निम्न-स्तरीय सर्भर दुवै प्रयोग गरेर सफा आर्किटेक्चर बनाउन सकिन्छ, तर निम्न-स्तरीय सर्भर प्रयोग गर्दा अलि सजिलो हुन्छ भन्न सकिन्छ।
- प्रोटोकलमाथि नियन्त्रण। निम्न-स्तरीय सर्भरले टाइप गरिएका अनुरोध ह्यान्डलरहरू
  प्रत्यक्ष रूपमा उपलब्ध गराउँछ। क्लाइन्टको स्वामित्वमा हुने मोडेल कलका लागि, प्रयोग गर्नुहोस्
  [प्रत्यक्ष-प्रदायक LLM क्लाइन्टहरू](../03-llm-client/README.md), हटाइएको होइन
  स्याम्पलिङ। संवेदनशील नभएको प्रयोगकर्ता इनपुटका लागि, प्रयोग गर्नुहोस्
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## नियमित सर्भर बनाम निम्न-स्तरीय सर्भर

नियमित सर्भर प्रयोग गरेर MCP Server बनाउँदा यस्तो देखिन्छ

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

मुख्य कुरा के हो भने, सर्भरमा चाहिने प्रत्येक टुल, स्रोत वा प्रम्प्ट तपाईंले स्पष्ट रूपमा थप्नुहुन्छ। यसमा केही गलत छैन।  

### निम्न-स्तरीय सर्भरको तरिका

निम्न-स्तरीय तरिकामा, तपाईंले प्रोटोकल विधिहरू प्रत्यक्ष रूपमा ह्यान्डल गर्नुहुन्छ। यस उदाहरणका
टुलहरूका लागि, दुईवटा ह्यान्डलर परिभाषित गर्नुहोस्:

- सबै टुल सूचीबद्ध गर्ने। एउटा फङ्सनले टुलहरू सूचीबद्ध गर्ने सबै अनुरोध सम्हाल्छ।
- सबै टुलका कलहरू ह्यान्डल गर्ने। यहाँ पनि टुल कलहरू सम्हाल्ने एउटा मात्र फङ्सन हुन्छ

सुन्दा यसले कम काम लाग्ने जस्तो लाग्छ, हैन? त्यसो भए टुल दर्ता गर्नुको सट्टा, सबै टुल सूचीबद्ध गर्दा त्यो टुल सूचीमा परेको छ र टुल कल गर्ने अनुरोध आउँदा त्यसलाई कल गरिएको छ भन्ने सुनिश्चित गरे पुग्छ। 

अब कोड कस्तो देखिन्छ, हेरौँ:

**Python:** SDK 2.x मा (`mcp>=2.3.0,<3`), एसिन्क्रोनस ह्यान्डलरहरू
`Server` कन्स्ट्रक्टरमा दिनुहोस्। प्रत्येकले अनुरोध सन्दर्भ र टाइप गरिएका प्यारामिटरहरू पाउँछ
र पूर्ण नतिजा वस्तु फर्काउँछ। अभ्यासमा देखाइएको छ
[सूचीकरण ह्यान्डलर](#-3--handle-tool-listing).

को [TypeScript सूचीकरण ह्यान्डलर](#-3--handle-tool-listing) उही
अभ्यासमा छ।

यी ह्यान्डलरहरूले टुल परिभाषाहरू फर्काउँछन्। प्रत्येक टुलको नाम र इनपुट
स्किमा हुन्छ; Python अभ्यासमा विवरण पनि समावेश छ। परिभाषाहरूलाई छुट्टै
फोल्डरमा राख्न सकिन्छ, उदाहरणका लागि:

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

यो राम्रो भयो, हाम्रो आर्किटेक्चरलाई निकै सफा देखिने बनाउन सकिन्छ।

टुलहरू कल गर्ने कुरा के हुन्छ? त्यसका लागि पनि यही विचार हो—जुनसुकै टुल कल गर्न एउटा ह्यान्डलर? हो, ठ्याक्कै। त्यसको कोड यस्तो छ:

**Python:** हेर्नुहोस् [कल ह्यान्डलर](#-4--handle-calling-a-tool) अभ्यासमा।
यसले नाम दिइएको टुल छान्छ, त्यसका तर्कहरू प्रमाणीकरण गर्छ र टुलको नतिजा फर्काउँछ।

को [TypeScript उदाहरण](#-3--handle-tool-listing) दुवै ह्यान्डलर समावेश गर्छ: यसले
नाम दिइएको टुल फेला पार्छ, तर्कहरू प्रमाणीकरण गर्छ र त्यसको कलब्याक चलाउँछ।

## प्रमाणीकरणद्वारा तरिका सुधार

टुल ह्यान्डलरहरूले प्राप्त गर्ने तर्कहरू पनि प्रमाणीकरण गर्नुपर्छ। Python मा यस उदाहरणमा
Pydantic प्रयोग गरिएको छ र TypeScript मा Zod। यसको विचार यस्तो छ:

- सुविधा बनाउने तर्क (टुल, स्रोत वा प्रम्प्ट) त्यसको समर्पित फोल्डरमा सार्नुहोस्।
- उदाहरणका लागि, टुल कल गर्न अनुरोध गर्दा आउने अनुरोध प्रमाणीकरण गर्ने तरिका थप्नुहोस्।

### सुविधा सिर्जना गर्नुहोस्

सुविधाहरूका आवश्यक फिल्डहरू फरक-फरक हुन्छन्। [टुल अभ्यासले](#-2--creating-a-tool)
एउटा `add` टुल र यसको इनपुट स्किमा परिभाषित गर्छ। Python ह्यान्डलरले यसको
तर्कहरू Pydantic प्रयोग गरी प्रमाणीकरण गर्छ; प्रमाणीकरण त्रुटि क्लाइन्टलाई
कल ह्यान्डलरले जानकारी गराउँछ।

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

यो [TypeScript कल ह्यान्डलरले](#-3--handle-tool-listing) आउने
तर्कहरू कलब्याक चलाउनुअघि टुलको Zod स्किमाबाट पार्स गर्छ। यसले
प्रमाणीकरण र टुलको तर्कलाई सर्भरका अनुरोध ह्यान्डलरहरूबाट अलग गर्छ।

## अभ्यास: निम्न-स्तरीय सर्भर सिर्जना गर्नुहोस्

यस अभ्यासमा हामी निम्न काम गर्नेछौँ:

1. टुलहरूको सूचीकरण र टुल कलहरू ह्यान्डल गर्ने निम्न-स्तरीय सर्भर सिर्जना गर्ने।
1. आधार बनाएर विस्तार गर्न सकिने आर्किटेक्चर कार्यान्वयन गर्ने।
1. टुल कलहरू ठीकसँग प्रमाणीकरण भएको सुनिश्चित गर्न प्रमाणीकरण थप्ने।

### -१- आर्किटेक्चर सिर्जना गर्नुहोस्

थप सुविधाहरू थप्दै जाँदा विस्तार गर्न मद्दत गर्ने आर्किटेक्चर तयार गर्नु पहिलो काम हो। यसको स्वरूप यस्तो छ:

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

अब tools फोल्डरमा सजिलै नयाँ टुल थप्न सकिने आर्किटेक्चर तयार भएको छ। स्रोत र प्रम्प्टका लागि उपनिर्देशिकाहरू थप्न पनि यही तरिका अपनाउन सक्नुहुन्छ।

### -२- टुल सिर्जना गर्नुहोस्

अब टुल सिर्जना गर्दा कस्तो हुन्छ, हेरौँ। पहिले, यसलाई यसको *टुल* उपनिर्देशिकामा यसरी सिर्जना गर्नुपर्छ:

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

यो `add` डिक्शनरीमा नाम, विवरण, इनपुट स्किमा र ह्यान्डलर हुन्छन्।

त्यहाँ *schema.py* पनि छ, जसलाई हाम्रो टुलले प्रयोग गर्ने इनपुट स्किमा परिभाषित गर्न प्रयोग गरिन्छ:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

हामीले *__init__.py* लाई पनि भर्नुपर्छ, ताकि tools डाइरेक्टरीलाई मोड्युलका रूपमा लिइयोस्। साथै, यसभित्रका मोड्युलहरूलाई यसरी उपलब्ध गराउनुपर्छ:

```python
from .add import add

tools = {
  add["name"] : add
}
```

थप टुलहरू थप्दै जाँदा हामी यो फाइलमा थप्न सक्छौँ।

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

यहाँ हामी प्रोपर्टीहरू भएको डिक्शनरी बनाउँछौँ:

- name, टुलको नाम।
- rawSchema, Zod स्किमा; यो टुल कल गर्न आउने अनुरोधहरू प्रमाणीकरण गर्न प्रयोग हुन्छ।
- inputSchema, क्लाइन्टहरूले टुलहरू सूचीबद्ध गर्दा देखाइने JSON स्किमा।
- callback, टुल चलाउन प्रयोग गरिन्छ।

यो `schema.ts` फाइलले इनपुट स्किमा परिभाषित गर्छ:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

यो `index.ts` फाइलले सर्भरका लागि टुलहरू एकत्रित गर्छ:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

राम्रो, अब टुलहरूको सूचीकरण ह्यान्डल गर्न अघि बढौँ।

### -३- टुल सूचीकरण ह्यान्डल गर्नुहोस्

अब टुलहरूको सूचीकरण ह्यान्डल गर्न, त्यसका लागि अनुरोध ह्यान्डलर सेटअप गर्नुपर्छ। सर्भर फाइलमा थप्नुपर्ने कुरा यस्तो छ:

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

यहाँ हामी फङ्सन कार्यान्वयन गर्छौँ `handle_list_tools` र पछि यसलाई सर्भरमा यस रूपमा दिन्छौँ `on_list_tools=handle_list_tools`. यो फङ्सनमा हामीले टुलहरूको सूची तयार गर्नुपर्छ। प्रत्येक टुलको नाम, विवरण र इनपुट स्किमा हुनुपर्ने कुरा ध्यान दिनुहोस् (`input_schema` Python मा, `inputSchema` वायरमा). `convert_to_json` Pydantic मोडेललाई JSON स्किमामा रूपान्तरण गर्छ; यसको कार्यान्वयनका लागि हेर्नुहोस् [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

प्रयोग गर्नुहोस् `setRequestHandler` विधि स्ट्रिङसँग `"tools/list"` सूचीकरण ह्यान्डलर स्थापना गर्न:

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

राम्रो, अब टुल सूचीकरणको भाग पूरा भयो। अब टुलहरू कसरी कल गर्न सकिन्छ, हेरौँ।

### -४- टुल कल ह्यान्डल गर्नुहोस्

टुल कल गर्न, अर्को अनुरोध ह्यान्डलर सेटअप गर्नुपर्छ। यसपटक, कुन सुविधा कल गर्ने र कुन तर्कहरू प्रयोग गर्ने भन्ने अनुरोध सम्हाल्नमा केन्द्रित हुनेछ।

**Python**

यसजस्तै फङ्सन कार्यान्वयन गरौँ `handle_call_tool` र सर्भरमा यस रूपमा दिऔँ `on_call_tool=handle_call_tool`. त्यो फङ्सनभित्र, टुलको नाम र त्यसका तर्कहरू निकालेर सम्बन्धित टुलका लागि ती तर्कहरू मान्य छन् भन्ने सुनिश्चित गर्नुपर्छ। हामी तर्कहरू यसै फङ्सनमा वा त्यसपछिको वास्तविक टुलमा प्रमाणीकरण गर्न सक्छौँ।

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

यहाँ के हुन्छ:

- टुलको नाम र यसका तर्कहरू अनुरोध प्यारामिटरबाट आउँछन्, `params.name` र `params.arguments`.

- टुललाई `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`प्रयोग गरेर कल गरिन्छ। तर्कहरूको प्रमाणीकरण `handler` प्रोपर्टीमा हुन्छ, जसले फङ्सनलाई जनाउँछ; प्रमाणीकरण असफल भएमा यसले अपवाद उठाउँछ। 

लौ त, अब निम्न-स्तरीय सर्भर प्रयोग गरेर टुलहरू सूचीबद्ध र कल गर्ने तरिका हामीले राम्ररी बुझ्यौँ।

हेर्नुहोस् [पूर्ण उदाहरण](./code/README.md) यहाँ

## असाइनमेन्ट

tools डाइरेक्टरी र यसको इन्डेक्समा एउटा टुल थप्नुहोस्। स्रोत वा प्रम्प्टका लागि,
सम्बन्धित ह्यान्डलर र दर्ताहरू पनि थप्नुहोस्।

प्रारम्भिक आधारका रूपमा [पूरा उदाहरणहरू](./code/README.md) प्रयोग गर्नुहोस्।

## सारांश

यस अध्यायमा, हामीले निम्न-स्तरीय सर्भरको तरिकाले कसरी काम गर्छ र त्यसले विस्तार गर्दै लैजान मिल्ने राम्रो आर्किटेक्चर बनाउन कसरी मद्दत गर्छ भन्ने देख्यौँ। प्रमाणीकरणबारे पनि छलफल गर्‍यौँ र इनपुट प्रमाणीकरणका लागि स्किमा बनाउन प्रमाणीकरण लाइब्रेरीहरूसँग कसरी काम गर्ने भनेर देखाइयो।

## आफ्नो बुझाइ जाँच्नुहोस्

निम्न-स्तरीय ह्यान्डलरमा तर्कहरू किन प्रमाणीकरण गर्ने? कल गर्ने पक्षले अमान्य इनपुट पठाउन सक्छ;
ह्यान्डलरले त्यो विज्ञापित स्किमासँग मेल खान्छ भनी मान्नुको सट्टा त्यसलाई अस्वीकार गर्नुपर्छ।

## अब के गर्ने

फर्कनुहोस् [सिकाइ मार्गमा](../README.md#your-learning-path) वा अन्वेषण गर्नुहोस्
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->