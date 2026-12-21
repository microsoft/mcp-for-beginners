# उन्नत सर्वर उपयोग

यह पाठ लक्षित है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** उन्नत; वैकल्पिक। **अनुमानित समय:** 60–120 मिनट, इसमें शामिल नहीं है
सेटअप। **पूर्वापेक्षा:** में सर्वर बनाएँ और उसका परीक्षण करें
[मुख्य शिक्षण पथ](../README.md#your-learning-path).

**वैकल्पिक पथ:** से [शिक्षण पथ](../README.md#your-learning-path);
फिर उस पर लौटें या आगे देखें
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## आप क्या सीखेंगे

उच्च-स्तरीय पंजीकरण की तुलना निम्न-स्तरीय हैंडलरों से करें और टूल के
तर्कों को Pydantic या Zod का उपयोग करके सत्यापित करें।

नीचे दिए गए कोड अंश कार्यान्वयन के अलग-अलग हिस्सों को दिखाते हैं।
पूर्ण सेटअप और चलने योग्य उदाहरणों के लिए चुनें
[Python या TypeScript मार्गदर्शिका](./code/README.md).

MCP SDK में दो अलग-अलग प्रकार के सर्वर उपलब्ध होते हैं: आपका सामान्य सर्वर और निम्न-स्तरीय सर्वर। आम तौर पर, आप नियमित सर्वर में सुविधाएँ जोड़ने के लिए उसका उपयोग करेंगे। हालाँकि, कुछ मामलों में आप निम्न-स्तरीय सर्वर पर निर्भर रहना चाहेंगे, जैसे:

- बेहतर आर्किटेक्चर। नियमित सर्वर और निम्न-स्तरीय सर्वर दोनों के साथ एक साफ़-सुथरा आर्किटेक्चर बनाया जा सकता है, लेकिन यह तर्क दिया जा सकता है कि निम्न-स्तरीय सर्वर के साथ ऐसा करना थोड़ा आसान है।
- प्रोटोकॉल नियंत्रण। निम्न-स्तरीय सर्वर सीधे टाइप किए गए अनुरोध हैंडलर उपलब्ध कराता है
  । क्लाइंट के स्वामित्व वाले मॉडल कॉल के लिए, उपयोग करें
  [डायरेक्ट-प्रोवाइडर LLM क्लाइंट](../03-llm-client/README.md)का, जो अब समर्थित नहीं है
  सैंपलिंग। संवेदनशील न होने वाले उपयोगकर्ता इनपुट के लिए, उपयोग करें
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## नियमित सर्वर बनाम निम्न-स्तरीय सर्वर

नियमित सर्वर के साथ MCP सर्वर बनाने का तरीका यहाँ दिया गया है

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

मुख्य बात यह है कि आप हर उस टूल, संसाधन या प्रॉम्प्ट को स्पष्ट रूप से जोड़ते हैं जिसे आप सर्वर में उपलब्ध कराना चाहते हैं। ऐसा करने में कोई समस्या नहीं है।  

### निम्न-स्तरीय सर्वर का तरीका

निम्न-स्तरीय तरीके में, आप सीधे प्रोटोकॉल विधियों को संभालते हैं। इस उदाहरण के
टूल के लिए, दो हैंडलर परिभाषित करें:

- सभी टूल सूचीबद्ध करना। एक फ़ंक्शन टूल सूचीबद्ध करने के सभी अनुरोधों को संभालेगा।
- सभी टूल कॉल संभालना। यहाँ भी, टूल को कॉल करने के अनुरोधों को केवल एक फ़ंक्शन संभालेगा

यह सुनने में कम काम जैसा लगता है, है न? तो टूल को पंजीकृत करने के बजाय, मुझे बस यह सुनिश्चित करना है कि सभी टूल सूचीबद्ध करते समय यह सूची में हो और टूल को कॉल करने का अनुरोध आने पर इसे कॉल किया जाए। 

आइए देखें कि कोड अब कैसा दिखता है:

**Python:** SDK 2.x में (`mcp>=2.3.0,<3`), कंस्ट्रक्टर को async हैंडलर दें।
`Server` हर हैंडलर को अनुरोध संदर्भ और टाइप किए गए पैरामीटर मिलते हैं
और यह एक पूर्ण परिणाम ऑब्जेक्ट लौटाता है। अभ्यास में दिखाया गया है
[सूचीकरण हैंडलर](#-3--handle-tool-listing).

यह [TypeScript सूचीकरण हैंडलर](#-3--handle-tool-listing) उसी
अभ्यास में है।

ये हैंडलर टूल की परिभाषाएँ लौटाते हैं। हर टूल का एक नाम और इनपुट
स्कीमा होता है; Python अभ्यास में एक विवरण भी शामिल है। परिभाषाएँ
अलग फ़ोल्डर में रखी जा सकती हैं, उदाहरण के लिए:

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

बहुत बढ़िया, हमारा आर्किटेक्चर काफी साफ़-सुथरा बनाया जा सकता है।

टूल कॉल करने के बारे में क्या? क्या वहाँ भी यही तरीका है—टूल कॉल करने के लिए एक ही हैंडलर, चाहे कोई भी टूल हो? हाँ, बिल्कुल। इसका कोड यह है:

**Python:** देखें [कॉल हैंडलर](#-4--handle-calling-a-tool) अभ्यास में।
यह नामित टूल चुनता है, उसके तर्कों को सत्यापित करता है और टूल का परिणाम लौटाता है।

यह [TypeScript उदाहरण](#-3--handle-tool-listing) दोनों हैंडलर शामिल करता है: यह
नामित टूल ढूँढ़ता है, तर्कों को सत्यापित करता है और उसके कॉलबैक को कॉल करता है।

## सत्यापन के साथ तरीके को बेहतर बनाना

टूल हैंडलर को मिलने वाले तर्कों को भी सत्यापित करना चाहिए। इस उदाहरण में Python
Pydantic का उपयोग करता है और TypeScript Zod का। इसका उद्देश्य है:

- किसी सुविधा को बनाने का तर्क (टूल, संसाधन या प्रॉम्प्ट) उसके अपने फ़ोल्डर में ले जाएँ।
- आने वाले अनुरोध को सत्यापित करने का तरीका जोड़ें, उदाहरण के लिए टूल कॉल करने का अनुरोध।

### सुविधा बनाएँ

अलग-अलग सुविधाओं के लिए अलग-अलग आवश्यक फ़ील्ड होते हैं। [टूल अभ्यास](#-2--creating-a-tool)
एक `add` टूल और उसका इनपुट स्कीमा परिभाषित करता है। Python हैंडलर इसके
तर्कों को Pydantic से सत्यापित करता है; सत्यापन त्रुटि की सूचना
कॉल हैंडलर द्वारा क्लाइंट को दी जाती है।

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

यह [TypeScript कॉल हैंडलर](#-3--handle-tool-listing) आने वाले तर्कों को कॉल करने से पहले
टूल के Zod स्कीमा से पार्स करता है। इससे सत्यापन और टूल का तर्क
सर्वर के अनुरोध हैंडलरों से अलग रहता है।

## अभ्यास: निम्न-स्तरीय सर्वर बनाना

इस अभ्यास में, हम ये काम करेंगे:

1. ऐसा निम्न-स्तरीय सर्वर बनाएँ जो टूलों की सूची दिखाने और उन्हें कॉल करने के अनुरोध संभाले।
1. ऐसा आर्किटेक्चर लागू करें जिसे आगे बढ़ाया जा सके।
1. यह सुनिश्चित करने के लिए सत्यापन जोड़ें कि आपके टूल कॉल सही तरीके से सत्यापित हों।

### -1- आर्किटेक्चर बनाएँ

सबसे पहले हमें ऐसे आर्किटेक्चर पर काम करना है जो और सुविधाएँ जोड़ने के साथ विस्तार कर सके। यह इस तरह दिखता है:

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

अब हमने ऐसा आर्किटेक्चर तैयार कर लिया है जिससे tools फ़ोल्डर में नए टूल आसानी से जोड़े जा सकते हैं। संसाधनों और प्रॉम्प्ट के लिए उपनिर्देशिकाएँ जोड़ने हेतु भी इसी तरीके का उपयोग करें।

### -2- टूल बनाना

आइए अब देखें कि टूल बनाना कैसा होता है। सबसे पहले, इसे इसकी *टूल* उपनिर्देशिका में इस तरह बनाया जाना चाहिए:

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

डिक्शनरी `add` में नाम, विवरण, इनपुट स्कीमा और हैंडलर शामिल हैं।

एक *schema.py* भी है, जिसका उपयोग हमारे टूल के इनपुट स्कीमा को परिभाषित करने के लिए किया जाता है:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

हमें *__init__.py* को भी भरना होगा ताकि tools डायरेक्टरी को एक मॉड्यूल माना जाए। इसके अतिरिक्त, हमें इसके मॉड्यूल इस तरह उपलब्ध कराने होंगे:

```python
from .add import add

tools = {
  add["name"] : add
}
```

और टूल जोड़ने के साथ हम इस फ़ाइल में भी जोड़ते रह सकते हैं।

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
- rawSchema, यह Zod स्कीमा है, जिसका उपयोग इस टूल को कॉल करने के आने वाले अनुरोधों को सत्यापित करने के लिए किया जाएगा।
- inputSchema, टूल सूचीबद्ध करते समय क्लाइंट को दिया जाने वाला JSON स्कीमा।
- callback, इसका उपयोग टूल को चलाने के लिए किया जाता है।

यह `schema.ts` फ़ाइल इनपुट स्कीमा परिभाषित करती है:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

यह `index.ts` फ़ाइल सर्वर के लिए टूल एकत्र करती है:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

बहुत बढ़िया, अब आगे अपने टूलों की सूची संभालते हैं।

### -3- टूल सूचीकरण संभालना

इसके बाद, अपने टूलों की सूची संभालने के लिए हमें एक अनुरोध हैंडलर सेट करना होगा। सर्वर फ़ाइल में हमें यह जोड़ना है:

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

यहाँ हम फ़ंक्शन लागू करते हैं `handle_list_tools` और बाद में इसे सर्वर को इस रूप में देते हैं `on_list_tools=handle_list_tools`। इस फ़ंक्शन में, हमें टूलों की एक सूची बनानी होगी। ध्यान दें कि हर टूल का नाम, विवरण और इनपुट स्कीमा होना आवश्यक है (`input_schema` Python में, `inputSchema` वायर पर). `convert_to_json` Pydantic मॉडल को JSON स्कीमा में बदलता है। इसके कार्यान्वयन के लिए देखें [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) ।   

**TypeScript**

इस्तेमाल करें `setRequestHandler` विधि के साथ स्ट्रिंग `"tools/list"` ताकि सूचीकरण हैंडलर स्थापित हो जाए:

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

बहुत बढ़िया, अब हमने टूलों की सूची बनाने का हिस्सा पूरा कर लिया है। आइए देखें कि टूलों को कॉल कैसे किया जा सकता है।

### -4- टूल कॉल संभालना

टूल कॉल करने के लिए हमें एक और अनुरोध हैंडलर सेट करना होगा। इस बार यह उस अनुरोध को संभालेगा जो बताता है कि किस सुविधा को और किन तर्कों के साथ कॉल करना है।

**Python**

आइए ऐसा फ़ंक्शन लागू करें जैसे `handle_call_tool` और इसे सर्वर को इस रूप में दें `on_call_tool=handle_call_tool`। इस फ़ंक्शन में, हमें टूल का नाम और उसके तर्क निकालने होंगे तथा यह सुनिश्चित करना होगा कि संबंधित टूल के लिए तर्क मान्य हों। हम इस फ़ंक्शन में या आगे वास्तविक टूल में तर्कों का सत्यापन कर सकते हैं।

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

यहाँ क्या होता है:

- टूल का नाम और उसके तर्क अनुरोध पैरामीटर से आते हैं, `params.name` और `params.arguments`.

- टूल को इससे कॉल किया जाता है `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`। तर्कों का सत्यापन `handler` प्रॉपर्टी में होता है, जो किसी फ़ंक्शन की ओर संकेत करती है। यदि सत्यापन विफल होता है, तो अपवाद उठता है। 

अब आपके पास निम्न-स्तरीय सर्वर का उपयोग करके टूलों को सूचीबद्ध करने और कॉल करने की पूरी समझ है।

देखें [पूरा उदाहरण](./code/README.md) यहाँ

## असाइनमेंट

tools डायरेक्टरी में एक टूल और उसे उसकी index फ़ाइल में जोड़ें। संसाधनों या प्रॉम्प्ट के लिए,
संबंधित हैंडलर और पंजीकरण भी जोड़ें।

इस्तेमाल करें [पूर्ण उदाहरणों](./code/README.md) को शुरुआती आधार के रूप में।

## सारांश

इस अध्याय में, हमने देखा कि निम्न-स्तरीय सर्वर का तरीका कैसे काम करता है और इससे ऐसा उपयोगी आर्किटेक्चर बनाने में कैसे मदद मिलती है जिसे आगे विकसित किया जा सकता है। हमने सत्यापन पर भी चर्चा की और दिखाया कि इनपुट सत्यापन के लिए स्कीमा बनाने हेतु सत्यापन लाइब्रेरी का उपयोग कैसे करें।

## अपनी समझ जाँचें

निम्न-स्तरीय हैंडलर में तर्कों का सत्यापन क्यों करें? कॉल करने वाला अमान्य इनपुट भेज सकता है;
हैंडलर को उसे अस्वीकार करना चाहिए, न कि यह मान लेना चाहिए कि वह दिए गए स्कीमा से मेल खाता है।

## आगे क्या

लौटें [शिक्षण पथ पर](../README.md#your-learning-path) या आगे देखें
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->