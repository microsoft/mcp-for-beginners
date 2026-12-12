# उन्नत सर्वर उपयोग

यह पाठ लक्षित है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** उन्नत; वैकल्पिक। **अनुमानित समय:** 60–120 मिनट, इसमें शामिल नहीं है
सेटअप। **पूर्वापेक्षा:** में सर्वर बनाएँ और उसका परीक्षण करें
[मुख्य शिक्षण पथ](../README.md#your-learning-path).

**वैकल्पिक पथ:** से [शिक्षण पथ](../README.md#your-learning-path);
फिर उस पर लौटें या इसे देखें
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## आप क्या सीखेंगे

उच्च-स्तरीय पंजीकरण की तुलना निम्न-स्तरीय हैंडलर से करें और टूल के तर्कों को मान्य करें
Pydantic या Zod का उपयोग करके।

नीचे दिए गए कोड अंश कार्यान्वयन के अलग-अलग हिस्से दर्शाते हैं।
पूरे सेटअप और चलाए जा सकने वाले उदाहरणों के लिए, चुनें
[Python या TypeScript मार्गदर्शिका](./code/README.md).

MCP SDK में दो अलग-अलग प्रकार के सर्वर उपलब्ध होते हैं: सामान्य सर्वर और निम्न-स्तरीय सर्वर। आम तौर पर, सुविधाएँ जोड़ने के लिए आप नियमित सर्वर का उपयोग करेंगे। हालाँकि, कुछ मामलों में आप निम्न-स्तरीय सर्वर पर निर्भर रहना चाहेंगे, जैसे:

- बेहतर आर्किटेक्चर। नियमित सर्वर और निम्न-स्तरीय सर्वर, दोनों के साथ साफ़-सुथरा आर्किटेक्चर बनाना संभव है, लेकिन यह तर्क दिया जा सकता है कि निम्न-स्तरीय सर्वर के साथ यह थोड़ा आसान है।
- प्रोटोकॉल पर नियंत्रण। निम्न-स्तरीय सर्वर टाइप किए गए अनुरोध हैंडलर सीधे उपलब्ध कराता है
  । क्लाइंट के स्वामित्व वाले मॉडल कॉल के लिए, उपयोग करें
  [डायरेक्ट-प्रोवाइडर LLM क्लाइंट](../03-llm-client/README.md), न कि बहिष्कृत
  सैंपलिंग। संवेदनशील न होने वाले उपयोगकर्ता इनपुट के लिए, उपयोग करें
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## नियमित सर्वर बनाम निम्न-स्तरीय सर्वर

नियमित सर्वर के साथ MCP सर्वर बनाने का तरीका इस प्रकार है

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

मुख्य बात यह है कि आप हर उस टूल, संसाधन या प्रॉम्प्ट को स्पष्ट रूप से जोड़ते हैं, जिसे आप सर्वर में शामिल करना चाहते हैं। इसमें कुछ भी गलत नहीं है।  

### निम्न-स्तरीय सर्वर का तरीका

निम्न-स्तरीय तरीके में, आप प्रोटोकॉल विधियों को सीधे संभालते हैं। इस उदाहरण के
टूल के लिए, दो हैंडलर परिभाषित करें:

- सभी टूल सूचीबद्ध करना। एक फ़ंक्शन टूल सूचीबद्ध करने के सभी अनुरोधों के लिए ज़िम्मेदार होगा।
- सभी टूल को कॉल करना। यहाँ भी, टूल को कॉल करने वाले अनुरोधों को सिर्फ़ एक फ़ंक्शन संभालता है

सुनने में ऐसा लगता है कि इसमें शायद कम काम होगा, है न? तो टूल पंजीकृत करने के बजाय, मुझे बस यह सुनिश्चित करना होगा कि सभी टूल सूचीबद्ध करते समय वह सूची में हो और टूल कॉल करने का अनुरोध आने पर उसे कॉल किया जाए। 

आइए देखें कि अब कोड कैसा दिखता है:

**Python:** SDK 2.x में (`mcp>=2.3.0,<3`), एसिंक हैंडलर को
`Server` कंस्ट्रक्टर में पास करें। हर हैंडलर को अनुरोध का संदर्भ और टाइप किए गए पैरामीटर मिलते हैं
और वह एक पूर्ण परिणाम ऑब्जेक्ट लौटाता है। अभ्यास में दिखाया गया है
[सूचीकरण हैंडलर](#-3--handle-tool-listing).

यह [TypeScript सूचीकरण हैंडलर](#-3--handle-tool-listing) उसी
अभ्यास में दिया गया है।

ये हैंडलर टूल की परिभाषाएँ लौटाते हैं। हर टूल का एक नाम और इनपुट
स्कीमा होता है; Python अभ्यास में विवरण भी शामिल है। परिभाषाओं को
अलग फ़ोल्डर में रखा जा सकता है, उदाहरण के लिए:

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

बहुत बढ़िया, हमारे आर्किटेक्चर को काफी साफ़-सुथरा बनाया जा सकता है।

टूल कॉल करने के बारे में क्या—क्या विचार वही है, यानी किसी भी टूल को कॉल करने के लिए एक ही हैंडलर? हाँ, बिल्कुल। उसका कोड यह है:

**Python:** देखें [कॉल हैंडलर](#-4--handle-calling-a-tool) अभ्यास में।
यह नामित टूल चुनता है, उसके तर्कों को मान्य करता है और टूल का परिणाम लौटाता है।

यह [TypeScript उदाहरण](#-3--handle-tool-listing) दोनों हैंडलर शामिल करता है: यह
नामित टूल खोजता है, तर्कों को मान्य करता है और उसके कॉलबैक को कॉल करता है।

## मान्यकरण के साथ तरीके को बेहतर बनाना

टूल हैंडलर को मिले तर्कों को भी मान्य करना चाहिए। इस उदाहरण में Python
Pydantic का उपयोग करता है और TypeScript Zod का। विचार यह है कि:

- किसी सुविधा को बनाने का तर्क (टूल, संसाधन या प्रॉम्प्ट) उसके समर्पित फ़ोल्डर में ले जाएँ।
- आने वाले अनुरोध को मान्य करने का तरीका जोड़ें, जैसे कि टूल कॉल करने का अनुरोध।

### सुविधा बनाएँ

सुविधाओं के लिए अलग-अलग आवश्यक फ़ील्ड होते हैं। [टूल अभ्यास](#-2--creating-a-tool)
एक `add` टूल और उसका इनपुट स्कीमा परिभाषित करता है। Python हैंडलर अपने
तर्कों को Pydantic से मान्य करता है; मान्यकरण की त्रुटि क्लाइंट को
कॉल हैंडलर द्वारा बताई जाती है।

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

यह [TypeScript कॉल हैंडलर](#-3--handle-tool-listing) आने वाले तर्कों को टूल के Zod स्कीमा से
पार्स करता है और फिर कॉलबैक को लागू करता है। इससे मान्यकरण और टूल लॉजिक सर्वर के अनुरोध हैंडलर से अलग हो जाते हैं।
यह मान्यकरण और टूल लॉजिक को सर्वर के अनुरोध हैंडलर से अलग करता है।

## अभ्यास: निम्न-स्तरीय सर्वर बनाना

इस अभ्यास में, हम ये काम करेंगे:

1. ऐसा निम्न-स्तरीय सर्वर बनाएँ जो टूल सूचीबद्ध करने और उन्हें कॉल करने का काम संभाले।
1. ऐसा आर्किटेक्चर लागू करें जिस पर आगे निर्माण किया जा सके।
1. यह सुनिश्चित करने के लिए मान्यकरण जोड़ें कि आपके टूल कॉल सही ढंग से मान्य हों।

### -1- आर्किटेक्चर बनाएँ

सबसे पहले हमें ऐसे आर्किटेक्चर पर ध्यान देना होगा, जो और सुविधाएँ जोड़ने के साथ विस्तार कर सके। यह इस तरह दिखता है:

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

अब हमने ऐसा आर्किटेक्चर स्थापित कर लिया है जो tools फ़ोल्डर में नए टूल आसानी से जोड़ने देता है। संसाधनों और प्रॉम्प्ट के लिए उपनिर्देशिकाएँ बनाने हेतु भी इसी तरीके का उपयोग करें।

### -2- टूल बनाना

आइए अब देखें कि टूल बनाना कैसा दिखता है। सबसे पहले, इसे इसकी *tool* उपनिर्देशिका में इस तरह बनाया जाना चाहिए:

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

यह `add` डिक्शनरी में नाम, विवरण, इनपुट स्कीमा और हैंडलर शामिल हैं।

एक *schema.py* भी है, जिसका उपयोग हमारे टूल के इनपुट स्कीमा को परिभाषित करने के लिए किया जाता है:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

हमें *__init__.py* को भी भरना होगा, ताकि tools निर्देशिका को एक मॉड्यूल माना जाए। इसके अतिरिक्त, हमें इसमें मौजूद मॉड्यूल को इस तरह उपलब्ध कराना होगा:

```python
from .add import add

tools = {
  add["name"] : add
}
```

और टूल जोड़ने के साथ हम इस फ़ाइल में और चीज़ें जोड़ सकते हैं।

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

यहाँ हम गुणों वाली एक डिक्शनरी बनाते हैं:

- name, यह टूल का नाम है।
- rawSchema, यह Zod स्कीमा है, जिसका उपयोग इस टूल को कॉल करने के आने वाले अनुरोधों को मान्य करने के लिए किया जाएगा।
- inputSchema, वह JSON स्कीमा जो क्लाइंट को टूल सूचीबद्ध करते समय दिखाया जाता है।
- callback, इसका उपयोग टूल को लागू करने के लिए किया जाता है।

यह `schema.ts` फ़ाइल इनपुट स्कीमा परिभाषित करती है:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

यह `index.ts` फ़ाइल सर्वर के लिए टूल एकत्रित करती है:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

बढ़िया, अब आगे हम अपने टूल की सूची बनाने का काम करते हैं।

### -3- टूल सूचीकरण संभालें

इसके बाद, अपने टूल सूचीबद्ध करने के लिए हमें एक अनुरोध हैंडलर सेट करना होगा। सर्वर फ़ाइल में हमें यह जोड़ना है:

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

यहाँ हम फ़ंक्शन लागू करते हैं `handle_list_tools` और बाद में इसे सर्वर को इस रूप में पास करते हैं `on_list_tools=handle_list_tools`। इस फ़ंक्शन में हमें टूल की सूची तैयार करनी होगी। ध्यान दें कि हर टूल के लिए नाम, विवरण और इनपुट स्कीमा होना आवश्यक है (`input_schema` Python में, `inputSchema` वायर पर). `convert_to_json` Pydantic मॉडल को JSON स्कीमा में बदलता है; इसके लिए देखें [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) में इसका कार्यान्वयन।   

**TypeScript**

का उपयोग करें `setRequestHandler` तरीका-स्ट्रिंग के साथ `"tools/list"` सूचीकरण हैंडलर इंस्टॉल करने के लिए:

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

बढ़िया, अब हमने टूल सूचीबद्ध करने वाला हिस्सा हल कर लिया है। आइए देखें कि आगे टूल को कॉल कैसे कर सकते हैं।

### -4- टूल कॉल करना संभालें

टूल कॉल करने के लिए, हमें एक और अनुरोध हैंडलर सेट करना होगा। इस बार यह ऐसे अनुरोध को संभालेगा जो बताएगा कि किस सुविधा को और किन तर्कों के साथ कॉल करना है।

**Python**

आइए ऐसा फ़ंक्शन लागू करें जैसे `handle_call_tool` और इसे सर्वर को इस रूप में पास करें `on_call_tool=handle_call_tool`। उस फ़ंक्शन के भीतर, हमें टूल का नाम और उसके तर्क निकालने होंगे तथा यह सुनिश्चित करना होगा कि उस टूल के लिए तर्क मान्य हों। हम तर्कों को इस फ़ंक्शन में या आगे वास्तविक टूल में मान्य कर सकते हैं।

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

यहाँ होता यह है:

- टूल का नाम और उसके तर्क अनुरोध पैरामीटर से आते हैं, `params.name` और `params.arguments`.

- टूल को इसके साथ कॉल किया जाता है `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`। तर्कों का मान्यकरण `handler` गुण में होता है, जो एक फ़ंक्शन की ओर संकेत करता है; यदि यह विफल होता है, तो अपवाद उठेगा। 

अब, निम्न-स्तरीय सर्वर का उपयोग करके टूल सूचीबद्ध करने और कॉल करने की पूरी समझ हमारे पास है।

देखें [पूरा उदाहरण](./code/README.md) यहाँ

## असाइनमेंट

tools निर्देशिका में एक टूल और उसकी इंडेक्स फ़ाइल जोड़ें। संसाधनों या प्रॉम्प्ट के लिए,
संबंधित हैंडलर और पंजीकरण भी जोड़ें।

इस्तेमाल करें [पूर्ण उदाहरणों](./code/README.md) को शुरुआती बिंदु के रूप में।

## सारांश

इस अध्याय में हमने देखा कि निम्न-स्तरीय सर्वर का तरीका कैसे काम करता है और यह ऐसा अच्छा आर्किटेक्चर बनाने में कैसे मदद कर सकता है, जिसे हम आगे विकसित कर सकें। हमने मान्यकरण पर भी चर्चा की और आपको दिखाया कि इनपुट मान्यकरण के लिए स्कीमा बनाने हेतु मान्यकरण लाइब्रेरी का उपयोग कैसे करें।

## अपनी समझ जाँचें

निम्न-स्तरीय हैंडलर में तर्कों को मान्य क्यों करें? कॉल करने वाला अमान्य इनपुट भेज सकता है;
हैंडलर को यह मान लेने के बजाय उसे अस्वीकार करना चाहिए कि इनपुट घोषित स्कीमा से मेल खाता है।

## आगे क्या

लौटें [शिक्षण पथ](../README.md#your-learning-path) या इसे देखें
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->