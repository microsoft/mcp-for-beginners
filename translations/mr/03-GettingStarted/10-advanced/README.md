# प्रगत सर्व्हर वापर

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** प्रगत; ऐच्छिक. **नियोजनाचा अंदाज:** ६०–१२० मिनिटे, वगळून
सेटअप. **पूर्वतयारी:** मधील सर्व्हर तयार करा आणि त्याची चाचणी घ्या
[मुख्य शिक्षण मार्ग](../README.md#your-learning-path).

**ऐच्छिक मार्ग:** पासून [शिक्षण मार्ग](../README.md#your-learning-path);
नंतर त्यावर परत या किंवा पाहा
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## तुम्ही काय शिकाल

उच्च-स्तरीय नोंदणीची तुलना निम्न-स्तरीय हँडलर्सशी करा आणि टूलचे
आर्ग्युमेंट्स Pydantic किंवा Zod वापरून प्रमाणित करा.

खालील कोड तुकडे अंमलबजावणीचे स्वतंत्र भाग दाखवतात.
पूर्ण सेटअप आणि चालवता येणाऱ्या उदाहरणांसाठी निवडा
[Python किंवा TypeScript मार्गदर्शक](./code/README.md).

MCP SDK मध्ये दोन वेगवेगळ्या प्रकारचे सर्व्हर उपलब्ध आहेत: नेहमीचा सर्व्हर आणि निम्न-स्तरीय सर्व्हर. सामान्यतः त्यात वैशिष्ट्ये जोडण्यासाठी नियमित सर्व्हर वापरला जातो. मात्र, काही प्रकरणांमध्ये तुम्हाला निम्न-स्तरीय सर्व्हर वापरायचा असू शकतो, उदाहरणार्थ:

- चांगली आर्किटेक्चर. नियमित सर्व्हर आणि निम्न-स्तरीय सर्व्हर या दोन्हींचा वापर करून स्वच्छ आर्किटेक्चर तयार करणे शक्य आहे; परंतु निम्न-स्तरीय सर्व्हरसह हे थोडे सोपे असल्याचा युक्तिवाद करता येतो.
- प्रोटोकॉलवरील नियंत्रण. निम्न-स्तरीय सर्व्हर टाइप केलेले विनंती हँडलर्स
  थेट उघड करतो. क्लायंटच्या मालकीच्या मॉडेल कॉलसाठी, वापरा
  [थेट-प्रदाता LLM क्लायंट्स](../03-llm-client/README.md), कालबाह्य केलेले नाही
  सॅम्पलिंग. संवेदनशील नसलेल्या वापरकर्ता इनपुटसाठी, वापरा
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## नियमित सर्व्हर विरुद्ध निम्न-स्तरीय सर्व्हर

नियमित सर्व्हरसह MCP Server तयार करणे असे दिसते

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

मुद्दा असा आहे की सर्व्हरमध्ये हवे असलेले प्रत्येक टूल, संसाधन किंवा प्रॉम्प्ट तुम्ही स्पष्टपणे जोडता. त्यात काहीही गैर नाही.  

### निम्न-स्तरीय सर्व्हरचा दृष्टिकोन

निम्न-स्तरीय दृष्टिकोनात, तुम्ही प्रोटोकॉल पद्धती थेट हाताळता. या उदाहरणातील
टूल्ससाठी, दोन हँडलर्स परिभाषित करा:

- सर्व टूल्सची यादी करणे. टूल्सची यादी करण्याच्या सर्व विनंत्या हाताळण्याची जबाबदारी एका फंक्शनची असेल.
- सर्व टूल्सचे कॉल हाताळणे. इथेही, टूलला केलेले कॉल हाताळणारे एकच फंक्शन आहे

म्हणजे कदाचित कमी काम वाटते, बरोबर? तर टूलची नोंदणी करण्याऐवजी, सर्व टूल्सची यादी देताना ते टूल यादीत आहे आणि टूलला कॉल करण्याची विनंती आल्यावर त्याला कॉल केला जातो याची खात्री मला करायची आहे. 

आता कोड कसा दिसतो ते पाहूया:

**Python:** SDK 2.x मध्ये (`mcp>=2.3.0,<3`), async हँडलर्स
`Server` कन्स्ट्रक्टरला द्या. प्रत्येकाला विनंतीचा संदर्भ आणि टाइप केलेले पॅरामीटर्स मिळतात
आणि पूर्ण परिणाम ऑब्जेक्ट परत करतात. या सरावात दाखवले आहे
[यादी तयार करणारा हँडलर](#-3--handle-tool-listing).

द [TypeScript यादी हँडलर](#-3--handle-tool-listing) त्याच
सरावात दिसतो.

हे हँडलर्स टूलच्या व्याख्या परत करतात. प्रत्येक टूलला नाव आणि इनपुट
स्कीमा असते; Python च्या सरावात वर्णनही समाविष्ट आहे. व्याख्या
वेगळ्या फोल्डरमध्ये ठेवता येतात, उदाहरणार्थ:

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

छान, आपली आर्किटेक्चर खूप स्वच्छ दिसेल अशी बनवता येते.

टूल्सना कॉल करण्याबद्दल काय? मगही हीच कल्पना आहे का—कोणतेही टूल कॉल करण्यासाठी एकच हँडलर? हो, अगदी बरोबर. त्यासाठीचा कोड असा आहे:

**Python:** पाहा [कॉल हँडलर](#-4--handle-calling-a-tool) सरावात.
तो नाव दिलेले टूल निवडतो, त्याचे आर्ग्युमेंट्स प्रमाणित करतो आणि टूलचा परिणाम परत करतो.

द [TypeScript उदाहरणात](#-3--handle-tool-listing) दोन्ही हँडलर्स समाविष्ट आहेत: ते
नाव दिलेले टूल शोधते, आर्ग्युमेंट्स प्रमाणित करते आणि त्याचा कॉलबॅक कॉल करते.

## प्रमाणीकरणासह दृष्टिकोन सुधारणे

टूल हँडलर्सनी त्यांना मिळणारे आर्ग्युमेंट्सही प्रमाणित केले पाहिजेत. या उदाहरणात Python
Pydantic वापरते आणि TypeScript Zod वापरते. उद्देश असा आहे की:

- वैशिष्ट्य तयार करण्याचे लॉजिक हलवा (टूल, संसाधन किंवा प्रॉम्प्ट) त्याच्या स्वतंत्र फोल्डरमध्ये.
- उदाहरणार्थ, टूलला कॉल करण्याची विनंती आल्यावर तिचे प्रमाणीकरण करण्याची पद्धत जोडा.

### वैशिष्ट्य तयार करा

वैशिष्ट्यांसाठी वेगवेगळ्या आवश्यक फील्ड्स असतात. या [टूलच्या सरावात](#-2--creating-a-tool)
एक `add` टूल आणि त्याची इनपुट स्कीमा परिभाषित केली आहे. Python हँडलर त्याचे
आर्ग्युमेंट्स Pydantic वापरून प्रमाणित करतो; प्रमाणीकरणातील त्रुटी क्लायंटला
कॉल हँडलरद्वारे कळवली जाते.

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

द [TypeScript कॉल हँडलर](#-3--handle-tool-listing) आगमन झालेले आर्ग्युमेंट्स टूलच्या Zod स्कीमाद्वारे पार्स
करून मग त्याचा कॉलबॅक चालवतो. यामुळे प्रमाणीकरण आणि टूलचे लॉजिक सर्व्हरच्या विनंती हँडलर्सपासून
वेगळे राहते.

## सराव: निम्न-स्तरीय सर्व्हर तयार करणे

या सरावात आपण पुढील गोष्टी करू:

1. टूल्सची यादी तयार करणे आणि टूल्सना कॉल करणे हाताळणारा निम्न-स्तरीय सर्व्हर तयार करा.
1. पुढे विस्तारता येईल अशी आर्किटेक्चर अंमलात आणा.
1. तुमचे टूल कॉल योग्यरित्या प्रमाणित झाले आहेत याची खात्री करण्यासाठी प्रमाणीकरण जोडा.

### -१- आर्किटेक्चर तयार करा

अधिक वैशिष्ट्ये जोडताना विस्तार करण्यास मदत करणारी आर्किटेक्चर तयार करणे ही पहिली गोष्ट आहे. ती अशी दिसते:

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

आता आपण अशी आर्किटेक्चर उभी केली आहे की tools फोल्डरमध्ये सहजपणे नवीन टूल्स जोडता येतील. संसाधने आणि प्रॉम्प्ट्ससाठी उपनिर्देशिका जोडण्यासाठीही याचा आधार घ्या.

### -२- टूल तयार करणे

आता टूल तयार करणे कसे दिसते ते पाहूया. सर्वप्रथम, ते त्याच्या *टूल* उप-निर्देशिकेत पुढीलप्रमाणे तयार केले पाहिजे:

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

द `add` डिक्शनरीमध्ये नाव, वर्णन, इनपुट स्कीमा आणि हँडलर असतो.

याशिवाय *schema.py* ही फाइल आहे, जी आपल्या टूलद्वारे वापरली जाणारी इनपुट स्कीमा परिभाषित करण्यासाठी वापरली जाते:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

आपल्याला *__init__.py* देखील भरावे लागेल, जेणेकरून tools निर्देशिका मॉड्यूल म्हणून ओळखली जाईल. याशिवाय, त्यातील मॉड्यूल्स पुढीलप्रमाणे उपलब्ध करून द्यावे लागतील:

```python
from .add import add

tools = {
  add["name"] : add
}
```

आणखी टूल्स जोडताना आपण या फाइलमध्ये भर घालत राहू शकतो.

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

इथे आपण गुणधर्मांचा एक डिक्शनरी तयार करतो:

- name, म्हणजे टूलचे नाव.
- rawSchema, ही Zod स्कीमा आहे; या टूलला कॉल करण्यासाठी येणाऱ्या विनंत्या प्रमाणित करण्यासाठी ती वापरली जाईल.
- inputSchema, क्लायंटना टूल्सची यादी देताना त्यांना जाहिर केली जाणारी JSON स्कीमा.
- callback, टूल सुरू करण्यासाठी याचा वापर होतो.

ही `schema.ts` फाइल इनपुट स्कीमा परिभाषित करते:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ही `index.ts` फाइल सर्व्हरसाठी टूल्स एकत्र करते:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

छान, आता पुढे आपल्या टूल्सची यादी हाताळूया.

### -३- टूल्सची यादी हाताळणे

पुढे, आपल्या टूल्सची यादी हाताळण्यासाठी त्यासाठी विनंती हँडलर सेट अप करावा लागेल. आपल्या सर्व्हर फाइलमध्ये पुढील गोष्टी जोडायच्या आहेत:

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

इथे, आपण फंक्शन अंमलात आणतो `handle_list_tools` आणि नंतर ते सर्व्हरला असे देतो `on_list_tools=handle_list_tools`. या फंक्शनमध्ये आपल्याला टूल्सची यादी तयार करायची आहे. प्रत्येक टूलला नाव, वर्णन आणि इनपुट स्कीमा असणे आवश्यक आहे हे लक्षात घ्या (`input_schema` Python मध्ये, `inputSchema` वायरवर). `convert_to_json` Pydantic मॉडेलचे JSON स्कीमामध्ये रूपांतर करते; त्याची अंमलबजावणी पाहण्यासाठी [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) पाहा.   

**TypeScript**

वापरा `setRequestHandler` ही मेथड स्ट्रिंग असलेले `"tools/list"` यादी हँडलर स्थापित करण्यासाठी:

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

छान, आता टूल्सची यादी करण्याचा भाग पूर्ण झाला. पुढे टूल्सना कॉल कसे करता येतील ते पाहूया.

### -४- टूलला कॉल करणे हाताळणे

टूलला कॉल करण्यासाठी आपल्याला आणखी एक विनंती हँडलर सेट अप करावा लागेल. यावेळी कोणते वैशिष्ट्य कॉल करायचे आणि कोणत्या आर्ग्युमेंट्ससह, हे सांगणारी विनंती हाताळण्यावर लक्ष केंद्रित असेल.

**Python**

असे फंक्शन अंमलात आणूया `handle_call_tool` आणि ते सर्व्हरला असे देऊया `on_call_tool=handle_call_tool`. त्या फंक्शनमध्ये, आपल्याला टूलचे नाव आणि त्याचे आर्ग्युमेंट्स काढून घ्यायचे आहेत आणि संबंधित टूलसाठी ते आर्ग्युमेंट्स वैध आहेत याची खात्री करायची आहे. आपण या फंक्शनमध्ये किंवा प्रत्यक्ष टूलमध्ये पुढील टप्प्यावर आर्ग्युमेंट्स प्रमाणित करू शकतो.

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

काय घडते ते असे:

- टूलचे नाव आणि त्याची आर्ग्युमेंट्स विनंतीच्या पॅरामीटर्समधून येतात, `params.name` आणि `params.arguments`.

- टूलला कॉल केला जातो `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. आर्ग्युमेंट्सचे प्रमाणीकरण `handler` प्रॉपर्टीमध्ये होते, जी फंक्शनकडे निर्देश करते; प्रमाणीकरण अयशस्वी झाल्यास अपवाद निर्माण होईल. 

अशा प्रकारे, निम्न-स्तरीय सर्व्हर वापरून टूल्सची यादी करणे आणि त्यांना कॉल करणे याची पूर्ण माहिती आता आपल्याला मिळाली आहे.

पाहा [पूर्ण उदाहरण](./code/README.md) इथे

## कार्य

tools निर्देशिकेत आणि तिच्या इंडेक्समध्ये एक टूल जोडा. संसाधने किंवा प्रॉम्प्ट्ससाठी,
तदनुरूप हँडलर्स आणि नोंदणीही जोडा.

वापरा [पूर्ण उदाहरणे](./code/README.md) प्रारंभबिंदू म्हणून.

## सारांश

या प्रकरणात आपण निम्न-स्तरीय सर्व्हरचा दृष्टिकोन कसा कार्य करतो आणि त्याच्या मदतीने पुढे विस्तारत राहता येईल अशी चांगली आर्किटेक्चर कशी तयार करता येते, हे पाहिले. आपण प्रमाणीकरणावरही चर्चा केली आणि इनपुट प्रमाणीकरणासाठी स्कीमा तयार करण्याकरिता प्रमाणीकरण लायब्ररींसह काम कसे करायचे ते दाखवले.

## तुमची समज तपासा

निम्न-स्तरीय हँडलरमध्ये आर्ग्युमेंट्सचे प्रमाणीकरण का करावे? कॉल करणारा अवैध इनपुट पाठवू शकतो;
जाहीर केलेल्या स्कीमाशी इनपुट जुळते असे गृहीत न धरता हँडलरने तो नाकारला पाहिजे.

## पुढे काय

परत जा [शिक्षण मार्गावर](../README.md#your-learning-path) किंवा पाहा
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->