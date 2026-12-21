# stdio ट्रान्सपोर्टसहितको MCP सर्भर

यो पाठको आधार [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** सुरुआती। **अनुमानित समय:** सेटअपबाहेक ४५–९० मिनेट।
**पूर्वापेक्षा:** [तपाईंको पहिलो सर्भर](../01-first-server/README.md).

**क्रम:** [अघिल्लो: VS Code](../04-vscode/README.md) |
[अर्को: Streamable HTTP](../06-http-streaming/README.md).

स्थानीय सर्भर प्रक्रिया क्लाइन्टले सुरु गर्दा **stdio** प्रयोग गर्नुहोस्। छुट्टै होस्ट गरिएको सर्भरका लागि प्रमाणीकरण
**Streamable HTTP** सहित प्रयोग गर्नुहोस्
र HTTP सुरक्षा नियन्त्रणहरू। कुनै पनि ट्रान्सपोर्ट सधैँ बढी सुरक्षित
वा छिटो हुँदैन; आफ्नो डिप्लोयमेन्ट सीमाअनुसार छान्नुहोस्।

stdio ट्रान्सपोर्टले child process को standard
input र output मार्फत MCP सन्देशहरू बोक्छ। पुरानो HTTP+SSE ट्रान्सपोर्टलाई हटाइएको छ; तर त्यसले
हालको Streamable HTTP भित्रका SSE प्रतिक्रियाहरूलाई हटाउँदैन।

## अवलोकन

यस पाठमा stdio ट्रान्सपोर्ट प्रयोग गरेर MCP सर्भरहरू कसरी बनाउने र प्रयोग गर्ने भन्ने समेटिएको छ।

## सिकाइका उद्देश्यहरू

यस पाठको अन्त्यसम्ममा तपाईं सक्षम हुनुहुनेछ:

- stdio ट्रान्सपोर्ट प्रयोग गरेर MCP सर्भर बनाउन।
- Inspector प्रयोग गरेर MCP सर्भर डिबग गर्न।
- Visual Studio Code प्रयोग गरेर MCP सर्भर चलाउन।
- क्लाइन्टद्वारा व्यवस्थापन हुने स्थानीय प्रक्रियाका लागि stdio र होस्ट गरिएको सर्भरका लागि HTTP छान्न।


## stdio ट्रान्सपोर्ट - यसले कसरी काम गर्छ

stdio ट्रान्सपोर्ट MCP Specification
`2026-07-28`मा भएका दुई मानक ट्रान्सपोर्टमध्ये एक हो। यसरी काम गर्छ:

- **सरल सञ्चार**: सर्भरले standard input बाट JSON-RPC सन्देशहरू पढ्छ (`stdin`) र standard output मा सन्देशहरू पठाउँछ (`stdout`).
- **प्रक्रियामा आधारित**: क्लाइन्टले MCP सर्भरलाई subprocess का रूपमा सुरु गर्छ।
- **सन्देशको ढाँचा**: सन्देशहरू नयाँ लाइनले छुट्याइएका व्यक्तिगत JSON-RPC अनुरोध, सूचना वा प्रतिक्रिया हुन्छन्।
- **लगिङ**: सर्भरले UTF-8 स्ट्रिङहरू standard error मा लेख्न सक्छ (`stderr`) लगिङका लागि।

### मुख्य आवश्यकताहरू:
- सन्देशहरू नयाँ लाइनले छुट्याइनैपर्छ र तिनमा भित्रै नयाँ लाइन हुनुहुँदैन
- सर्भरले `stdout` मा वैध MCP सन्देशबाहेक अरू केही लेख्नुहुँदैन
- क्लाइन्टले सर्भरको `stdin` मा वैध MCP सन्देशबाहेक अरू केही लेख्नुहुँदैन

### TypeScript

यो [TypeScript उदाहरण](#typescript-stdio-server-example) ले पुरानो ह्यान्डसेक जडानको सट्टा आधुनिक
सर्भिङ इन्ट्री प्रयोग गर्छ।

### Python

यो [Python प्रयोगशाला](#step-1-create-a-basic-stdio-server) ले SDK 1.x मा `MCPServer`
(नामको एउटा `FastMCP` बनाउँछ), डेकोरेटरहरूद्वारा टुलहरू दर्ता गर्छ र सुरु गर्छ
stdio ट्रान्सपोर्टलाई `server.run(transport="stdio")`.

### .NET

यो अंशले ट्रान्सपोर्ट कन्फिगर गर्छ; तलको पूर्ण उदाहरणले
क्लास पनि `Tools` परिभाषित गर्छ।

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

पुरानो HTTP+SSE ट्रान्सपोर्ट प्रयोग गर्ने सर्भरहरूभन्दा फरक, stdio सर्भरहरूले:

- वेब सर्भर सेटअप वा HTTP endpoint आवश्यक पार्दैनन्
- क्लाइन्टले subprocess का रूपमा सुरु गर्छ
- stdin/stdout स्ट्रिममार्फत सञ्चार गर्छन्
- कार्यान्वयन र डिबग गर्न सजिला हुन्छन्

## अभ्यास: stdio सर्भर बनाउने

हाम्रो सर्भर बनाउन हामीले दुई कुरा ध्यानमा राख्नुपर्छ:

- क्लाइन्टले सर्भरलाई subprocess का रूपमा सुरु गर्छ र stdin मार्फत त्यससँग सञ्चार गर्छ/stdout, त्यसैले वेब सर्भर वा HTTP endpoint आवश्यक पर्दैन।
- stdout JSON-RPC सन्देशका लागि छुट्याइएको हुन्छ, त्यसैले सबै लग stderr मा जानुपर्छ।

## प्रयोगशाला: सरल MCP stdio सर्भर बनाउने

यस प्रयोगशालामा MCP क्लाइन्टले बोलाउन सक्ने टुलहरूसहित स्थानीय stdio सर्भर बनाउनुहोस्।

### पूर्वापेक्षाहरू

- Python 3.10 वा त्यसपछिको संस्करण
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- async प्रोग्रामिङको आधारभूत बुझाइ

## हटाइएको SSE विधिसँगका मुख्य भिन्नताहरू

यहाँ हटाइएको विधि भन्नाले पुरानो HTTP+SSE ट्रान्सपोर्ट हो,
Streamable HTTP ले प्रयोग गर्ने SSE प्रतिक्रिया ढाँचा होइन।

**stdio ट्रान्सपोर्ट (हालको मानक):**

- सरल subprocess मोडेल - क्लाइन्टले सर्भरलाई child process का रूपमा सुरु गर्छ
- stdin/stdout मार्फत JSON-RPC सन्देशद्वारा सञ्चार
- HTTP सर्भर सेटअप आवश्यक छैन
- स्थानीय सर्भर प्रक्रियाका लागि नेटवर्क लिसनर आवश्यक छैन
- डिबग र विकास गर्न सजिलो

**HTTP+SSE ट्रान्सपोर्ट** (देखि हटाइएको
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE endpoint भएको HTTP सर्भर आवश्यक
- वेब सर्भर पूर्वाधारसहित थप जटिल सेटअप
- HTTP endpoint का लागि थप सुरक्षा विचारहरू
- वेब-आधारित प्रयोगका लागि अब यसको ठाउँमा Streamable HTTP आएको छ

### stdio ट्रान्सपोर्टसहित सर्भर बनाउने

हाम्रो stdio सर्भर बनाउन हामीले:

1. **आवश्यक लाइब्रेरीहरू इम्पोर्ट गर्नुपर्छ** - हामीलाई MCP सर्भरका कम्पोनेन्ट र stdio ट्रान्सपोर्ट चाहिन्छ
2. **सर्भर इन्स्ट्यान्स बनाउनुपर्छ** - यसको क्षमता परिभाषित गरेर सर्भर बनाउनुहोस्
3. **टुलहरू परिभाषित गर्नुपर्छ** - हामीले उपलब्ध गराउन चाहेको कार्यक्षमता थप्नुहोस्
4. **ट्रान्सपोर्ट सेटअप गर्नुपर्छ** - stdio सञ्चार कन्फिगर गर्नुहोस्
5. **सर्भर चलाउनुपर्छ** - सर्भर सुरु गरेर सन्देशहरू सम्हाल्नुहोस्

चरणबद्ध रूपमा बनाऔँ:

### चरण १: आधारभूत stdio सर्भर बनाउने

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### चरण २: थप टुलहरू थप्ने

यी फङ्सनहरू `server.py` मा `if __name__ == "__main__"`
ब्लकभन्दा अघि थप्नुहोस्। नत्र दर्ता हुनुअघि नै सर्भर सुरु हुन्छ।

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### चरण ३: सर्भर चलाउने

कोडलाई `server.py` नामले सेभ गरेर कमान्ड लाइनबाट चलाउनुहोस्:

```bash
python server.py
```

सर्भर सुरु हुनेछ र stdin बाट इनपुटको प्रतीक्षा गर्नेछ। यसले stdio ट्रान्सपोर्टमार्फत JSON-RPC सन्देशहरू प्रयोग गरेर सञ्चार गर्छ।

### चरण ४: Inspector बाट परीक्षण गर्ने

MCP Inspector प्रयोग गरेर आफ्नो सर्भर परीक्षण गर्न सक्नुहुन्छ:

1. Inspector सुरु गर्नुहोस्: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. छान्नुहोस् **आधुनिक** प्रोटोकल युग र आफ्नो सर्भरसँग जडान गर्नुहोस्
3. तपाईंले बनाएका टुलहरू परीक्षण गर्नुहोस्

## आफ्नो stdio सर्भर डिबग गर्ने

### MCP Inspector प्रयोग गरेर

MCP Inspector MCP सर्भरहरू डिबग र परीक्षण गर्न उपयोगी साधन हो। आफ्नो stdio सर्भरसँग यसलाई यसरी प्रयोग गर्नुहोस्:

1. **Inspector चलाउनुहोस्**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **आधुनिक प्रोटोकल मोड छानेर जडान गर्नुहोस्**, त्यसपछि आफ्नो सर्भर परीक्षण गर्नुहोस्:
   - सर्भरका क्षमताहरू हेर्नुहोस्
   - विभिन्न प्यारामिटरहरूसहित टुलहरू परीक्षण गर्नुहोस्
   - JSON-RPC सन्देशहरू निगरानी गर्नुहोस्
   - जडानसम्बन्धी समस्याहरू डिबग गर्नुहोस्

तपाईंको npm registry मा Inspector 2.18.0 उपलब्ध नभएमा, हेर्नुहोस्
[CLI स्रोतबाट बनाउने विकल्प](../13-mcp-inspector/README.md#installation).

### VS Code प्रयोग गरेर

Inspector ले आफ्नै सर्भर प्रक्रिया सुरु गर्छ। VS Code को छुट्टै debug launch
ले अर्को प्रक्रिया सुरु गर्छ, त्यसैले त्यसका breakpoint ले Inspector को
सर्भर देख्दैनन्। stderr लग प्रयोग गर्नुहोस् वा क्लाइन्टले सुरु गरेको प्रक्रियामा
डिबगर जोड्नुहोस्।

### डिबग गर्ने सामान्य सुझावहरू

- लगिङका लागि `stderr` प्रयोग गर्नुहोस् - कहिल्यै `stdout` मा नलेख्नुहोस्, किनकि त्यो MCP सन्देशका लागि छुट्याइएको हो
- सबै JSON-RPC सन्देश नयाँ लाइनले छुट्याइएको छ भनी सुनिश्चित गर्नुहोस्
- जटिल कार्यक्षमता थप्नुअघि पहिले सरल टुलबाट परीक्षण गर्नुहोस्
- सन्देशका ढाँचाहरू जाँच्न Inspector प्रयोग गर्नुहोस्

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## आफ्नो stdio सर्भरलाई Claude Desktop सँग जोड्नुहोस्

आफ्नो MCP stdio सर्भर बनाएपछि, यसलाई Claude Desktop
मा छुट्टै होस्टका रूपमा जोड्न सक्नुहुन्छ, यदि यसको MCP क्लाइन्टले सर्भरको प्रोटोकल संस्करण समर्थन गर्छ भने।
Copilot सहितको VS Code का लागि, पालना गर्नुहोस्
[VS Code पाठ](../04-vscode/README.md) यसको सट्टा।

### कन्फिगरेसन

1. **MCP सर्भरको प्रविष्टि थप्नुहोस्** मा `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) वा `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)। फाइल नभएमा बनाउनुहोस् र भएका प्रविष्टिहरू जस्ताको तस्तै राख्नुहोस्।
   उदाहरणको पथलाई आफ्नो सर्भरको निरपेक्ष पथले बदल्नुहोस्:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   सेट गर्नुहोस् `command` लाई, जहाँ तपाईंले सर्भरका निर्भरताहरू
   इन्स्टल गर्नुभएको वातावरणको Python executable मा। Windows पथमा भएका ब्याकस्ल्यासलाई
   का रूपमा `\\` JSON मा escape गर्नुहोस्।

2. **Claude पुनः सुरु गर्नुहोस्**: नयाँ सर्भर कन्फिगरेसन लोड गर्न Claude बन्द गरेर फेरि खोल्नुहोस्।

3. **जडान परीक्षण गर्नुहोस्**: Claude सँग कुराकानी सुरु गरेर आफ्नो सर्भरका टुलहरू प्रयोग गर्ने प्रयास गर्नुहोस्:
   - "greeting tool प्रयोग गरेर मलाई अभिवादन गर्न सक्नुहुन्छ?"
   - "१५ र २७ को योगफल निकाल्नुहोस्"
   - "सर्भरको जानकारी के हो?"

### TypeScript stdio सर्भरको उदाहरण

रिपोजिटरीमा समावेश गरिएको [TypeScript समाधान](solution/typescript/README.md) ले यी चार टुल कार्यान्वयन गर्छ। यसको पूर्ण entry point यस्तो छ:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdio सर्भरको उदाहरण

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## सारांश

यस अद्यावधिक गरिएको पाठमा तपाईंले सिक्नुभयो:

- हालको **stdio ट्रान्सपोर्ट प्रयोग गरेर स्थानीय MCP सर्भर बनाउने**
- हटाइएको HTTP+SSE ट्रान्सपोर्टलाई stdio र Streamable HTTP बाट छुट्याउने
- MCP क्लाइन्टले बोलाउन सक्ने टुलहरू बनाउने
- MCP Inspector प्रयोग गरेर आफ्नो सर्भर डिबग गर्ने
- आफ्नो stdio सर्भरलाई VS Code र Claude सँग एकीकृत गर्ने

stdio ले स्थानीय child process का लागि HTTP listener खोल्नुपर्ने आवश्यकता हटाउँछ। यसले
प्राधिकरण, सुरक्षित टुल डिजाइन वा टाढाको डिप्लोयमेन्टका लागि आधुनिक HTTP ट्रान्सपोर्टलाई
प्रतिस्थापन गर्दैन।


## अभ्यास: आफ्नो stdio सर्भर परीक्षण गर्ने

अब तपाईंले आफ्नो stdio सर्भर बनाइसक्नुभएको छ, यो ठीकसँग काम गर्छ कि गर्दैन भनेर परीक्षण गरौँ।

### पूर्वापेक्षाहरू

1. Inspector 2.18.0 का लागि Node.js र npm उपलब्ध हुनुपर्छ।
2. आफ्नो सर्भर कोडलाई यस नामले सेभ गर्नुहोस् `server.py`.

### Inspector बाट परीक्षण

1. **आफ्नो सर्भरसहित Inspector सुरु गर्नुहोस्**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **वेब इन्टरफेस खोल्नुहोस्**, आधुनिक प्रोटोकल मोड छानेर जडान गर्नुहोस्।

3. **टुलहरू परीक्षण गर्नुहोस्**: 
   - प्रयास गर्नुहोस् `get_greeting` फरक नामसहितको टुल
   - परीक्षण गर्नुहोस् `calculate_sum` विभिन्न सङ्ख्यासहितको टुल
   - चलाउनुहोस् `get_server_info` सर्भरको मेटाडेटा हेर्न टुललाई

4. **सञ्चार निगरानी गर्नुहोस्**: Inspector ले क्लाइन्ट र सर्भरबीच आदानप्रदान भइरहेका JSON-RPC सन्देशहरू देखाउँछ।

### तपाईंले के देख्नुपर्छ

तपाईंको सर्भर सही रूपमा सुरु हुँदा यी देखिनुपर्छ:
- Inspector मा देखाइएका सर्भरका क्षमताहरू
- परीक्षणका लागि उपलब्ध टुलहरू
- सफल JSON-RPC सन्देश आदानप्रदान
- इन्टरफेसमा देखाइएका टुलका प्रतिक्रियाहरू

### सामान्य समस्या र समाधानहरू

**सर्भर सुरु हुँदैन:**
- सबै निर्भरता इन्स्टल भएका छन् भनी जाँच्नुहोस्: `pip install "mcp[cli]>=2.3.0,<3"`
- Python को सिन्ट्याक्स र इन्डेन्टेसन जाँच्नुहोस्
- कन्सोलमा त्रुटि सन्देश खोज्नुहोस्

**टुलहरू देखिँदैनन्:**
- सुनिश्चित गर्नुहोस् कि `@server.tool()` डेकोरेटरहरू छन्
- टुलका फङ्सनहरू `main()`
- भन्दा अघि परिभाषित छन्

**जडानसम्बन्धी समस्याहरू:**
- सर्भरले stdio ट्रान्सपोर्ट सही रूपमा प्रयोग गरिरहेको छ भनी सुनिश्चित गर्नुहोस्
- अन्य प्रक्रियाले अवरोध गरिरहेका छैनन् भनी जाँच्नुहोस्
- Inspector कमान्डको सिन्ट्याक्स जाँच्नुहोस्

## असाइनमेन्ट

आफ्नो सर्भरमा स्थानीय टुल थपेर विभिन्न इनपुटसहित परीक्षण गर्नुहोस्। यदि तपाईंले
बाह्य API बोलाउने निर्णय गर्नुभयो भने, संवेदनशील डेटा नपठाउनुहोस् र त्यसको
प्रतिक्रियालाई अविश्वसनीय ठान्नुहोस्।
## समाधान

[समाधान](./solution/README.md) काम गर्ने कोडसहितको एउटा सम्भावित समाधान यहाँ छ।

## मुख्य सिकाइ

यस अध्यायका मुख्य सिकाइहरू यस्ता छन्:

- stdio ट्रान्सपोर्ट स्थानीय MCP सर्भरका लागि सिफारिस गरिएको विधि हो।
- stdio ट्रान्सपोर्टले standard input र output स्ट्रिम प्रयोग गरी MCP सर्भर र क्लाइन्टबीच सहज सञ्चार गराउँछ।
- stdio सर्भरहरू सीधै प्रयोग गर्न Inspector र Visual Studio Code दुवै चलाउन सकिन्छ, जसले डिबग र एकीकरणलाई सरल बनाउँछ।

## आफ्नो बुझाइ जाँच्नुहोस्

stdio सर्भरले निदानसम्बन्धी लग कहाँ लेख्नुपर्छ? stderr प्रयोग गर्नुहोस्; stdout ले
क्लाइन्टका लागि MCP सन्देशहरू बोक्छ।

## नमुनाहरू 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python) 

## अब के गर्ने

अब तपाईंले stdio ट्रान्सपोर्टसहित MCP सर्भरहरू बनाउन सिक्नुभएको छ, अझ उन्नत विषयहरू अध्ययन गर्न सक्नुहुन्छ:

- **अर्को**: [MCP सँग HTTP स्ट्रिमिङ (Streamable HTTP)](../06-http-streaming/README.md) - टाढाका सर्भरका लागि समर्थित अर्को ट्रान्सपोर्ट विधिबारे सिक्नुहोस्
- **उन्नत**: [MCP सुरक्षा सम्बन्धी उत्कृष्ट अभ्यासहरू](../../02-Security/README.md) - आफ्नो MCP सर्भरमा सुरक्षा लागू गर्नुहोस्
- **उत्पादन**: [डिप्लोयमेन्ट रणनीतिहरू](../09-deployment/README.md) - उत्पादनमा प्रयोग गर्न आफ्ना सर्भरहरू डिप्लोय गर्नुहोस्

## थप स्रोतहरू

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - हालको specification
- [MCP SDK Documentation](https://github.com/modelcontextprotocol) - सबै भाषाका SDK सन्दर्भहरू
- [समुदायका उदाहरणहरू](../../06-CommunityContributions/README.md) - समुदायका थप सर्भर उदाहरणहरू

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->