# stdio ट्रान्सपोर्टसह MCP सर्व्हर

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** नवशिक्या. **नियोजनाचा अंदाज:** सेटअपचा वेळ वगळून ४५–९० मिनिटे.
**पूर्वतयारी:** [तुमचा पहिला सर्व्हर](../01-first-server/README.md).

**क्रम:** [मागील: VS Code](../04-vscode/README.md) |
[पुढील: Streamable HTTP](../06-http-streaming/README.md).

वापरा **stdio** जेव्हा क्लायंट स्थानिक सर्व्हर प्रक्रिया सुरू करतो. वापरा
**Streamable HTTP** प्रमाणीकरणासह स्वतंत्रपणे होस्ट केलेल्या सर्व्हरसाठी
आणि HTTP सुरक्षा नियंत्रणे. यांपैकी कोणताही ट्रान्सपोर्ट सर्व परिस्थितीत अधिक सुरक्षित
किंवा जलद नसतो; तुमच्या डिप्लॉयमेंटच्या सीमेनुसार निवडा.

stdio ट्रान्सपोर्ट चाइल्ड प्रक्रियेच्या मानक
इनपुट आणि आउटपुटद्वारे MCP संदेश वाहून नेतो. जुना HTTP+SSE ट्रान्सपोर्ट नापसंत केला आहे; याचा अर्थ
सध्याच्या Streamable HTTP मधील SSE प्रतिसाद नापसंत केले आहेत असा नाही.

## आढावा

या धड्यात stdio ट्रान्सपोर्ट वापरून MCP सर्व्हर कसे तयार आणि वापरायचे हे समाविष्ट आहे.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर तुम्हाला पुढील गोष्टी करता येतील:

- stdio ट्रान्सपोर्ट वापरून MCP सर्व्हर तयार करणे.
- Inspector वापरून MCP सर्व्हर डीबग करणे.
- Visual Studio Code वापरून MCP सर्व्हर वापरणे.
- क्लायंट-व्यवस्थापित स्थानिक प्रक्रियेसाठी stdio आणि होस्ट केलेल्या सर्व्हरसाठी HTTP निवडणे.


## stdio ट्रान्सपोर्ट - ते कसे कार्य करते

stdio ट्रान्सपोर्ट हा MCP Specification मधील दोन मानक ट्रान्सपोर्टपैकी एक आहे
`2026-07-28`ते कसे कार्य करते ते येथे दिले आहे:

- **सोपे संप्रेषण**: सर्व्हर मानक इनपुटमधून JSON-RPC संदेश वाचतो (`stdin`) आणि मानक आउटपुटवर संदेश पाठवतो (`stdout`).
- **प्रक्रियेवर आधारित**: क्लायंट MCP सर्व्हरला उपप्रक्रिया म्हणून सुरू करतो.
- **संदेशाचा स्वरूप**: संदेश हे वैयक्तिक JSON-RPC विनंत्या, सूचना किंवा प्रतिसाद असतात; ते नवीन ओळींनी विभक्त केलेले असतात.
- **लॉगिंग**: सर्व्हर मानक त्रुटी प्रवाहावर UTF-8 स्ट्रिंग लिहू शकतो (`stderr`) लॉगिंगसाठी.

### मुख्य आवश्यकता:
- संदेश नवीन ओळींनी विभक्त केलेले असणे आवश्यक आहे आणि त्यांत अंतर्भूत नवीन ओळी असू नयेत
- सर्व्हरने यावर काहीही लिहू नये `stdout` जे वैध MCP संदेश नाही
- क्लायंटने सर्व्हरच्या यावर काहीही लिहू नये `stdin` जे वैध MCP संदेश नाही

### TypeScript

ही [TypeScript उदाहरण](#typescript-stdio-server-example) जुना हँडशेक कनेक्शन वापरण्याऐवजी आधुनिक
सर्व्हिंग एंट्री वापरते.

### Python

ही [Python प्रयोगशाळा](#step-1-create-a-basic-stdio-server) तयार करते `MCPServer`
(नावाचा घटक `FastMCP` SDK 1.x मध्ये)डेकोरेटर वापरून टूल्स नोंदवते आणि सुरू करते
stdio ट्रान्सपोर्ट `server.run(transport="stdio")`.

### .NET

हा तुकडा ट्रान्सपोर्ट कॉन्फिगर करतो; खालील पूर्ण उदाहरणात
वर्ग देखील `Tools` परिभाषित केला आहे.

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

जुन्या HTTP+SSE ट्रान्सपोर्टचा वापर करणाऱ्या सर्व्हरपेक्षा, stdio सर्व्हर:

- वेब सर्व्हर सेटअप किंवा HTTP एंडपॉइंट्सची आवश्यकता नसते
- क्लायंटकडून उपप्रक्रिया म्हणून सुरू केले जातात
- stdin/stdout प्रवाहांद्वारे संवाद साधतात
- अंमलात आणणे आणि डीबग करणे सोपे असते

## सराव: stdio सर्व्हर तयार करणे

आपला सर्व्हर तयार करण्यासाठी, आपल्याला दोन गोष्टी लक्षात ठेवाव्या लागतील:

- क्लायंट सर्व्हरला उपप्रक्रिया म्हणून सुरू करतो आणि stdin/stdout द्वारे त्याच्याशी संवाद साधतो, त्यामुळे वेब सर्व्हर किंवा HTTP एंडपॉइंट्सची गरज नाही.
- stdout हा JSON-RPC संदेशांसाठी राखीव आहे, त्यामुळे सर्व लॉगिंग stderr वर झाले पाहिजे.

## प्रयोगशाळा: एक साधा MCP stdio सर्व्हर तयार करणे

या प्रयोगशाळेत, MCP क्लायंट कॉल करू शकेल अशी टूल्स असलेला स्थानिक stdio सर्व्हर तयार करा.

### पूर्वतयारी

- Python 3.10 किंवा त्यानंतरची आवृत्ती
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- असिंक्रोनस प्रोग्रामिंगची मूलभूत समज

## नापसंत केलेल्या SSE पद्धतीपासूनचे महत्त्वाचे फरक

येथे नापसंत केलेल्या पद्धतीचा अर्थ जुना HTTP+SSE ट्रान्सपोर्ट आहे;
Streamable HTTP द्वारे वापरले जाणारे SSE प्रतिसाद स्वरूप नव्हे.

**stdio ट्रान्सपोर्ट (सध्याचे मानक):**

- सोपे उपप्रक्रिया मॉडेल - क्लायंट सर्व्हरला चाइल्ड प्रक्रिया म्हणून सुरू करतो
- stdin/stdout द्वारे JSON-RPC संदेश वापरून संप्रेषण
- HTTP सर्व्हर सेटअपची आवश्यकता नाही
- स्थानिक सर्व्हर प्रक्रियेसाठी नेटवर्क लिसनर नाही
- डीबगिंग आणि विकास अधिक सोपे

**HTTP+SSE ट्रान्सपोर्ट** (नापसंत केलेला,
[MCP 2025-03-26 पासून](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE एंडपॉइंट्ससह HTTP सर्व्हर आवश्यक
- वेब सर्व्हर पायाभूत सुविधांसह अधिक गुंतागुंतीचा सेटअप
- HTTP एंडपॉइंट्ससाठी अतिरिक्त सुरक्षा विचार
- वेब-आधारित वापरांसाठी आता Streamable HTTP ने त्याची जागा घेतली आहे

### stdio ट्रान्सपोर्टसह सर्व्हर तयार करणे

आपला stdio सर्व्हर तयार करण्यासाठी, आपल्याला पुढील गोष्टी कराव्या लागतील:

1. **आवश्यक लायब्ररी इंपोर्ट करा** - आपल्याला MCP सर्व्हर घटक आणि stdio ट्रान्सपोर्टची गरज आहे
2. **सर्व्हर इंस्टन्स तयार करा** - सर्व्हरची क्षमता परिभाषित करा
3. **टूल्स परिभाषित करा** - उपलब्ध करून द्यायची कार्यक्षमता जोडा
4. **ट्रान्सपोर्ट सेट करा** - stdio संप्रेषण कॉन्फिगर करा
5. **सर्व्हर चालवा** - सर्व्हर सुरू करा आणि संदेश हाताळा

चला, हे टप्प्याटप्प्याने तयार करूया:

### टप्पा 1: मूलभूत stdio सर्व्हर तयार करा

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

### टप्पा 2: आणखी टूल्स जोडा

ही फंक्शन्स जोडा `server.py` च्या आधी `if __name__ == "__main__"`
ब्लॉक. अन्यथा ती नोंदवण्यापूर्वीच सर्व्हर सुरू होईल.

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

### टप्पा 3: सर्व्हर चालवणे

कोड असे सेव्ह करा `server.py` आणि कमांड लाइनवरून चालवा:

```bash
python server.py
```

सर्व्हर सुरू होईल आणि stdin कडून इनपुटची वाट पाहील. तो stdio ट्रान्सपोर्टवर JSON-RPC संदेश वापरून संवाद साधतो.

### टप्पा 4: Inspector वापरून चाचणी

MCP Inspector वापरून तुम्ही तुमच्या सर्व्हरची चाचणी करू शकता:

1. Inspector सुरू करा: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. निवडा **आधुनिक** प्रोटोकॉल युग आणि तुमच्या सर्व्हरशी कनेक्ट करा
3. तुम्ही तयार केलेल्या टूल्सची चाचणी करा

## तुमचा stdio सर्व्हर डीबग करणे

### MCP Inspector वापरणे

MCP Inspector हे MCP सर्व्हर डीबग आणि तपासण्यासाठी उपयुक्त साधन आहे. तुमच्या stdio सर्व्हरसह ते कसे वापरायचे ते येथे दिले आहे:

1. **Inspector चालवा**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **आधुनिक प्रोटोकॉल मोड निवडा आणि कनेक्ट करा**, त्यानंतर तुमच्या सर्व्हरची चाचणी करा:
   - सर्व्हरची क्षमता पहा
   - वेगवेगळ्या पॅरामीटर्ससह टूल्सची चाचणी करा
   - JSON-RPC संदेशांचे निरीक्षण करा
   - कनेक्शनमधील समस्या डीबग करा

तुमच्या npm रजिस्ट्रीमध्ये Inspector 2.18.0 उपलब्ध नसल्यास, पाहा
[CLI सोर्स-बिल्डचा पर्याय](../13-mcp-inspector/README.md#installation).

### VS Code वापरणे

Inspector स्वतःची सर्व्हर प्रक्रिया सुरू करतो. स्वतंत्र VS Code डीबग लॉन्च
वेगळी प्रक्रिया सुरू करतो, त्यामुळे त्याचे ब्रेकपॉइंट Inspector च्या सर्व्हरचे
निरीक्षण करू शकणार नाहीत. stderr लॉग वापरा किंवा क्लायंटने सुरू केलेल्या प्रक्रियेशी
डीबगर जोडा.

### डीबगिंगसाठी सामान्य टिपा

- वापरा `stderr` लॉगिंगसाठी - कधीही लिहू नका `stdout` कारण ते MCP संदेशांसाठी राखीव आहे
- सर्व JSON-RPC संदेश नवीन ओळींनी विभक्त केलेले आहेत याची खात्री करा
- गुंतागुंतीची कार्यक्षमता जोडण्यापूर्वी साध्या टूल्ससह चाचणी करा
- संदेशांचे स्वरूप तपासण्यासाठी Inspector वापरा

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## तुमचा stdio सर्व्हर Claude Desktop शी कनेक्ट करा

तुम्ही MCP stdio सर्व्हर तयार केल्यानंतर, त्याला स्वतंत्र होस्ट म्हणून Claude Desktop शी
कनेक्ट करू शकता, जर त्याचा MCP क्लायंट सर्व्हरच्या प्रोटोकॉल आवृत्तीला समर्थन देत असेल.
Copilot सह VS Code साठी,
[VS Code धड्याचे](../04-vscode/README.md) अनुसरण करा.

### कॉन्फिगरेशन

1. **MCP सर्व्हरची नोंद जोडा** मध्ये `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) किंवा `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). फाइल अस्तित्वात नसल्यास तयार करा आणि आधीच्या नोंदी जतन करा.
   उदाहरणातील पथाऐवजी तुमच्या सर्व्हरचा पूर्ण पथ द्या:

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

   सेट करा `command` तुम्ही ज्या वातावरणात
   सर्व्हरच्या अवलंबित्वांची स्थापना केली आहे, त्या वातावरणातील Python एक्झिक्युटेबलकडे. Windows पथांमधील बॅकस्लॅश एस्केप करा
   असे `\\` JSON मध्ये.

2. **Claude पुन्हा सुरू करा**: नवीन सर्व्हर कॉन्फिगरेशन लोड करण्यासाठी Claude बंद करून पुन्हा उघडा.

3. **कनेक्शनची चाचणी करा**: Claude सोबत संभाषण सुरू करा आणि तुमच्या सर्व्हरची टूल्स वापरून पाहा:
   - "ग्रीटिंग टूल वापरून माझे स्वागत करशील का?"
   - "15 आणि 27 यांची बेरीज काढ"
   - "सर्व्हरची माहिती काय आहे?"

### TypeScript stdio सर्व्हरचे उदाहरण

रिपॉझिटरीमध्ये समाविष्ट केलेले [TypeScript सोल्यूशन](solution/typescript/README.md) ही चार टूल्स लागू करते. त्याचा संपूर्ण एंट्री पॉइंट असा आहे:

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

### .NET stdio सर्व्हरचे उदाहरण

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

या अद्ययावत धड्यात, तुम्ही पुढील गोष्टी शिकला:

- सध्याचा **stdio ट्रान्सपोर्ट वापरून स्थानिक MCP सर्व्हर तयार करणे**
- नापसंत केलेला HTTP+SSE ट्रान्सपोर्ट, stdio आणि Streamable HTTP यांतील फरक ओळखणे
- MCP क्लायंट कॉल करू शकतील अशी टूल्स तयार करणे
- MCP Inspector वापरून सर्व्हर डीबग करणे
- तुमचा stdio सर्व्हर VS Code आणि Claude शी एकत्रित करणे

stdio मुळे स्थानिक चाइल्ड प्रक्रियेसाठी HTTP लिसनर उघडण्याची गरज राहत नाही. ते
प्रमाणीकरण, सुरक्षित टूल डिझाइन किंवा रिमोट डिप्लॉयमेंटसाठीच्या आधुनिक HTTP ट्रान्सपोर्टची
जागा घेत नाही.


## सराव: तुमच्या stdio सर्व्हरची चाचणी

आता तुम्ही stdio सर्व्हर तयार केला आहे, तो योग्य प्रकारे कार्य करतो याची खात्री करण्यासाठी त्याची चाचणी करूया.

### पूर्वतयारी

1. Inspector 2.18.0 साठी Node.js आणि npm उपलब्ध ठेवा.
2. तुमचा सर्व्हर कोड असे सेव्ह करा `server.py`.

### Inspector वापरून चाचणी

1. **तुमच्या सर्व्हरसह Inspector सुरू करा**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **वेब इंटरफेस उघडा**, आधुनिक प्रोटोकॉल मोड निवडा आणि कनेक्ट करा.

3. **टूल्सची चाचणी करा**: 
   - हे वापरून पाहा `get_greeting` वेगवेगळ्या नावांसह टूल
   - याची चाचणी करा `calculate_sum` विविध संख्यांसह टूल
   - कॉल करा `get_server_info` सर्व्हरचा मेटाडेटा पाहण्यासाठी टूल

4. **संप्रेषणाचे निरीक्षण करा**: क्लायंट आणि सर्व्हरदरम्यान देवाणघेवाण होणारे JSON-RPC संदेश Inspector दाखवतो.

### तुम्हाला काय दिसायला हवे

तुमचा सर्व्हर योग्यरीत्या सुरू झाल्यावर, तुम्हाला पुढील गोष्टी दिसायला हव्यात:
- Inspector मध्ये सूचीबद्ध सर्व्हर क्षमता
- चाचणीसाठी उपलब्ध टूल्स
- यशस्वी JSON-RPC संदेशांची देवाणघेवाण
- इंटरफेसमध्ये दाखवलेले टूल प्रतिसाद

### सामान्य समस्या आणि उपाय

**सर्व्हर सुरू होत नाही:**
- सर्व अवलंबित्वे इन्स्टॉल केली आहेत याची खात्री करा: `pip install "mcp[cli]>=2.3.0,<3"`
- Python सिंटॅक्स आणि इंडेंटेशन तपासा
- कन्सोलमधील त्रुटी संदेश पाहा

**टूल्स दिसत नाहीत:**
- याची खात्री करा की `@server.tool()` डेकोरेटर उपस्थित आहेत
- टूल फंक्शन्स आधी परिभाषित केली आहेत का ते तपासा `main()`
- सर्व्हर योग्यरीत्या कॉन्फिगर केला आहे याची खात्री करा

**कनेक्शनच्या समस्या:**
- सर्व्हर stdio ट्रान्सपोर्ट योग्यरीत्या वापरत आहे याची खात्री करा
- इतर कोणत्याही प्रक्रिया अडथळा आणत नाहीत याची तपासणी करा
- Inspector कमांडचा सिंटॅक्स तपासा

## असाइनमेंट

तुमच्या सर्व्हरमध्ये स्थानिक टूल जोडा आणि अनेक इनपुटसह त्याची चाचणी करा. तुम्ही
बाह्य API कॉल करण्याचे ठरवल्यास, संवेदनशील डेटा पाठवणे टाळा आणि त्याच्या
प्रतिसादाकडे अविश्वसनीय म्हणून पाहा.
## सोल्यूशन

[सोल्यूशन](./solution/README.md) कार्यरत कोडसह एक संभाव्य सोल्यूशन येथे दिले आहे.

## मुख्य मुद्दे

या प्रकरणातील मुख्य मुद्दे पुढीलप्रमाणे आहेत:

- stdio ट्रान्सपोर्ट ही स्थानिक MCP सर्व्हरसाठी शिफारस केलेली पद्धत आहे.
- stdio ट्रान्सपोर्टमुळे मानक इनपुट आणि आउटपुट प्रवाह वापरून MCP सर्व्हर आणि क्लायंट यांच्यात अखंड संवाद साधता येतो.
- stdio सर्व्हर थेट वापरण्यासाठी Inspector आणि Visual Studio Code दोन्ही वापरता येतात; त्यामुळे डीबगिंग आणि एकत्रीकरण सोपे होते.

## तुमची समज तपासा

stdio सर्व्हरने निदानासाठीचे लॉग कुठे लिहावेत? stderr वापरा; stdout वर
क्लायंटसाठीचे MCP संदेश जातात.

## नमुने 

- [Java कॅल्क्युलेटर](../samples/java/calculator/README.md)
- [.NET कॅल्क्युलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कॅल्क्युलेटर](../samples/javascript/README.md)
- [TypeScript कॅल्क्युलेटर](../samples/typescript/README.md)
- [Python कॅल्क्युलेटर](../../../../03-GettingStarted/samples/python) 

## पुढे काय

आता तुम्ही stdio ट्रान्सपोर्टसह MCP सर्व्हर कसे तयार करायचे हे शिकलात; आता अधिक प्रगत विषय पाहू शकता:

- **पुढील**: [MCP सह HTTP स्ट्रीमिंग (Streamable HTTP)](../06-http-streaming/README.md) - रिमोट सर्व्हरसाठीच्या इतर समर्थित ट्रान्सपोर्ट यंत्रणेबद्दल जाणून घ्या
- **प्रगत**: [MCP सुरक्षा सर्वोत्तम पद्धती](../../02-Security/README.md) - तुमच्या MCP सर्व्हरमध्ये सुरक्षा लागू करा
- **उत्पादन**: [डिप्लॉयमेंट धोरणे](../09-deployment/README.md) - उत्पादन वापरासाठी तुमचे सर्व्हर डिप्लॉय करा

## अतिरिक्त संसाधने

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - सध्याचे स्पेसिफिकेशन
- [MCP SDK दस्तऐवजीकरण](https://github.com/modelcontextprotocol) - सर्व भाषांसाठीचे SDK संदर्भ
- [समुदायातील उदाहरणे](../../06-CommunityContributions/README.md) - समुदायाकडून अधिक सर्व्हर उदाहरणे

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->