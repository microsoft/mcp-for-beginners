# stdio Transport वाला MCP Server

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **योजना के लिए अनुमान:** 45–90 मिनट, सेटअप के समय को छोड़कर।
**पूर्वापेक्षा:** [आपका पहला सर्वर](../01-first-server/README.md).

**यात्रा:** [पिछला: VS Code](../04-vscode/README.md) |
[अगला: Streamable HTTP](../06-http-streaming/README.md).

इस्तेमाल करें **stdio** जब कोई क्लाइंट स्थानीय सर्वर प्रक्रिया शुरू करता है। इस्तेमाल करें
**Streamable HTTP** अलग से होस्ट किए गए सर्वर के लिए, प्रमाणीकरण के साथ
और HTTP सुरक्षा नियंत्रण। इनमें से कोई भी ट्रांसपोर्ट हर स्थिति में अधिक सुरक्षित
या तेज़ नहीं है; अपने परिनियोजन की सीमा के अनुसार चुनें।

stdio ट्रांसपोर्ट MCP संदेशों को चाइल्ड प्रक्रिया के मानक
इनपुट और आउटपुट के माध्यम से ले जाता है। पुराना HTTP+SSE ट्रांसपोर्ट अप्रचलित है; इसका मतलब यह नहीं कि
मौजूदा Streamable HTTP में SSE प्रतिक्रियाएँ भी अप्रचलित हैं।

## अवलोकन

इस पाठ में stdio ट्रांसपोर्ट का उपयोग करके MCP सर्वर बनाने और उनका उपयोग करने का तरीका शामिल है।

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप यह कर सकेंगे:

- stdio ट्रांसपोर्ट का उपयोग करके MCP सर्वर बनाना।
- Inspector का उपयोग करके MCP सर्वर डीबग करना।
- Visual Studio Code का उपयोग करके MCP सर्वर का उपयोग करना।
- क्लाइंट द्वारा प्रबंधित स्थानीय प्रक्रिया के लिए stdio और होस्ट किए गए सर्वर के लिए HTTP चुनना।


## stdio Transport - यह कैसे काम करता है

stdio ट्रांसपोर्ट, MCP Specification में दिए गए दो मानक ट्रांसपोर्ट में से एक है
`2026-07-28`। यह इस तरह काम करता है:

- **सरल संचार**: सर्वर मानक इनपुट से JSON-RPC संदेश पढ़ता है (`stdin`) और मानक आउटपुट पर संदेश भेजता है (`stdout`).
- **प्रक्रिया-आधारित**: क्लाइंट MCP सर्वर को सबप्रोसेस के रूप में शुरू करता है।
- **संदेश का प्रारूप**: संदेश अलग-अलग JSON-RPC अनुरोध, सूचनाएँ या प्रतिक्रियाएँ होते हैं, जिन्हें नई पंक्तियों से अलग किया जाता है।
- **लॉगिंग**: सर्वर UTF-8 स्ट्रिंग को मानक त्रुटि पर लिख सकता है (`stderr`) लॉगिंग के उद्देश्य से।

### मुख्य आवश्यकताएँ:
- संदेशों को नई पंक्तियों से अलग करना अनिवार्य है और उनमें एम्बेडेड नई पंक्तियाँ नहीं होनी चाहिए
- सर्वर को ऐसी कोई चीज़ नहीं लिखनी चाहिए `stdout` जो मान्य MCP संदेश न हो
- क्लाइंट को सर्वर के `stdin` पर ऐसी कोई चीज़ नहीं लिखनी चाहिए जो मान्य MCP संदेश न हो

### TypeScript

यह [TypeScript उदाहरण](#typescript-stdio-server-example) पुराने हैंडशेक कनेक्शन के बजाय आधुनिक
सर्विंग एंट्री का उपयोग करता है।

### Python

यह [Python लैब](#step-1-create-a-basic-stdio-server) एक `MCPServer`
(बनाता है, जिसे SDK 1.x में `FastMCP` कहा जाता है)और डेकोरेटर के साथ टूल पंजीकृत करके
stdio ट्रांसपोर्ट शुरू करता है। `server.run(transport="stdio")`.

### .NET

यह अंश ट्रांसपोर्ट कॉन्फ़िगर करता है; नीचे दिया पूरा उदाहरण
क्लास भी `Tools` परिभाषित करता है।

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

पुराने HTTP+SSE ट्रांसपोर्ट का उपयोग करने वाले सर्वरों के विपरीत, stdio सर्वर:

- वेब सर्वर सेटअप या HTTP एंडपॉइंट की आवश्यकता नहीं रखते
- क्लाइंट द्वारा सबप्रोसेस के रूप में शुरू किए जाते हैं
- stdin और/stdout स्ट्रीम के ज़रिए संचार करते हैं
- लागू करने और डीबग करने में अधिक सरल होते हैं

## अभ्यास: stdio सर्वर बनाना

अपना सर्वर बनाने के लिए, हमें दो बातों का ध्यान रखना होगा:

- क्लाइंट सर्वर को सबप्रोसेस के रूप में शुरू करता है और stdin/stdout के ज़रिए उससे बात करता है, इसलिए वेब सर्वर या HTTP एंडपॉइंट की ज़रूरत नहीं है।
- stdout केवल JSON-RPC संदेशों के लिए है, इसलिए सभी लॉग stderr पर जाने चाहिए।

## लैब: एक सरल MCP stdio सर्वर बनाना

इस लैब में, ऐसे टूल वाला स्थानीय stdio सर्वर बनाएँ जिन्हें MCP क्लाइंट कॉल कर सके।

### पूर्वापेक्षाएँ

- Python 3.10 या बाद का संस्करण
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- एसिंक प्रोग्रामिंग की बुनियादी समझ

## अप्रचलित SSE तरीके से मुख्य अंतर

यहाँ, अप्रचलित तरीके से तात्पर्य पुराने HTTP+SSE ट्रांसपोर्ट से है, न कि
Streamable HTTP द्वारा उपयोग किए जाने वाले SSE प्रतिक्रिया प्रारूप से।

**Stdio Transport (मौजूदा मानक):**

- सरल सबप्रोसेस मॉडल - क्लाइंट सर्वर को चाइल्ड प्रक्रिया के रूप में शुरू करता है
- stdin और/stdout के ज़रिए JSON-RPC संदेशों का उपयोग करके संचार
- HTTP सर्वर सेटअप की आवश्यकता नहीं
- स्थानीय सर्वर प्रक्रिया के लिए नेटवर्क लिसनर की आवश्यकता नहीं
- आसान डीबगिंग और विकास

**HTTP+SSE ट्रांसपोर्ट** (तब से अप्रचलित
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE एंडपॉइंट वाला HTTP सर्वर आवश्यक
- वेब सर्वर इन्फ्रास्ट्रक्चर के साथ अधिक जटिल सेटअप
- HTTP एंडपॉइंट के लिए अतिरिक्त सुरक्षा संबंधी विचार
- अब वेब-आधारित परिदृश्यों के लिए Streamable HTTP ने इसकी जगह ले ली है

### stdio ट्रांसपोर्ट के साथ सर्वर बनाना

अपना stdio सर्वर बनाने के लिए, हमें ये काम करने होंगे:

1. **आवश्यक लाइब्रेरी इंपोर्ट करें** - हमें MCP सर्वर के घटकों और stdio ट्रांसपोर्ट की ज़रूरत है
2. **सर्वर इंस्टेंस बनाएँ** - सर्वर की क्षमताएँ परिभाषित करें
3. **टूल परिभाषित करें** - वह कार्यक्षमता जोड़ें जिसे हम उपलब्ध कराना चाहते हैं
4. **ट्रांसपोर्ट सेट अप करें** - stdio संचार कॉन्फ़िगर करें
5. **सर्वर चलाएँ** - सर्वर शुरू करें और संदेशों को संभालें

आइए, इसे चरण-दर-चरण बनाते हैं:

### चरण 1: बुनियादी stdio सर्वर बनाएँ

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

### चरण 2: और टूल जोड़ें

इन फ़ंक्शन को `server.py` से पहले `if __name__ == "__main__"`
ब्लॉक में जोड़ें। अन्यथा सर्वर इनके पंजीकृत होने से पहले शुरू हो जाएगा।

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

### चरण 3: सर्वर चलाना

कोड को `server.py` के रूप में सहेजें और कमांड लाइन से चलाएँ:

```bash
python server.py
```

सर्वर शुरू होकर stdin से इनपुट की प्रतीक्षा करेगा। यह stdio ट्रांसपोर्ट पर JSON-RPC संदेशों का उपयोग करके संचार करता है।

### चरण 4: Inspector से परीक्षण

आप MCP Inspector का उपयोग करके अपने सर्वर का परीक्षण कर सकते हैं:

1. Inspector शुरू करें: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. चुनें **आधुनिक** प्रोटोकॉल युग और अपने सर्वर से कनेक्ट करें
3. आपके बनाए गए टूल का परीक्षण करें

## अपने stdio सर्वर को डीबग करना

### MCP Inspector का उपयोग करना

MCP Inspector, MCP सर्वर को डीबग और परीक्षण करने का एक उपयोगी टूल है। अपने stdio सर्वर के साथ इसका उपयोग इस तरह करें:

1. **Inspector चलाएँ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **आधुनिक प्रोटोकॉल मोड चुनें और कनेक्ट करें**, फिर अपने सर्वर का परीक्षण करें:
   - सर्वर की क्षमताएँ देखें
   - अलग-अलग पैरामीटर के साथ टूल का परीक्षण करें
   - JSON-RPC संदेशों की निगरानी करें
   - कनेक्शन संबंधी समस्याएँ डीबग करें

अगर आपकी npm रजिस्ट्री Inspector 2.18.0 उपलब्ध नहीं कराती है, तो देखें
[CLI स्रोत-बिल्ड विकल्प](../13-mcp-inspector/README.md#installation).

### VS Code का उपयोग करना

Inspector अपनी अलग सर्वर प्रक्रिया शुरू करता है। VS Code का अलग डीबग लॉन्च
दूसरी प्रक्रिया शुरू करता है, इसलिए उसके ब्रेकपॉइंट Inspector के
सर्वर को नहीं देख पाएँगे। stderr लॉग का उपयोग करें या क्लाइंट द्वारा शुरू की गई
प्रक्रिया में डीबगर अटैच करें।

### डीबगिंग के सामान्य सुझाव

- लॉगिंग के लिए `stderr` का उपयोग करें - कभी भी `stdout` पर न लिखें, क्योंकि यह MCP संदेशों के लिए आरक्षित है
- सुनिश्चित करें कि सभी JSON-RPC संदेश नई पंक्तियों से अलग हों
- जटिल कार्यक्षमता जोड़ने से पहले सरल टूल से परीक्षण करें
- संदेश प्रारूपों की पुष्टि के लिए Inspector का उपयोग करें

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## अपने stdio सर्वर को Claude Desktop से कनेक्ट करें

MCP stdio सर्वर बनाने के बाद, आप इसे Claude Desktop से
एक अलग होस्ट के रूप में कनेक्ट कर सकते हैं, बशर्ते उसका MCP क्लाइंट सर्वर के प्रोटोकॉल संस्करण का समर्थन करे।
Copilot के साथ VS Code के लिए,
[VS Code पाठ](../04-vscode/README.md) का पालन करें।

### कॉन्फ़िगरेशन

1. **MCP सर्वर प्रविष्टि जोड़ें** में `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) या `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)। फ़ाइल मौजूद न हो तो उसे बनाएँ और मौजूदा प्रविष्टियाँ सुरक्षित रखें।
   उदाहरण पथ की जगह अपने सर्वर का पूर्ण पथ दें:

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

   सेट करें `command` उस Python एक्ज़ीक्यूटेबल पर जो उस वातावरण में है जहाँ आपने
   सर्वर की निर्भरताएँ इंस्टॉल की थीं। Windows पथ में बैकस्लैश को
   की तरह एस्केप करें `\\` JSON में।

2. **Claude को रीस्टार्ट करें**: नया सर्वर कॉन्फ़िगरेशन लोड करने के लिए Claude बंद करके फिर खोलें।

3. **कनेक्शन का परीक्षण करें**: Claude के साथ बातचीत शुरू करें और अपने सर्वर के टूल आज़माएँ:
   - "क्या आप अभिवादन टूल का उपयोग करके मेरा अभिवादन कर सकते हैं?"
   - "15 और 27 का योग निकालें"
   - "सर्वर की जानकारी क्या है?"

### TypeScript stdio सर्वर का उदाहरण

चेक-इन किया गया [TypeScript समाधान](solution/typescript/README.md) इन चार टूल को लागू करता है। इसका पूरा एंट्री पॉइंट यह है:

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

### .NET stdio सर्वर का उदाहरण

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

इस अद्यतन पाठ में, आपने सीखा कि कैसे:

- मौजूदा **stdio ट्रांसपोर्ट का उपयोग करके स्थानीय MCP सर्वर बनाएँ**
- अप्रचलित HTTP+SSE ट्रांसपोर्ट और stdio तथा Streamable HTTP के बीच अंतर पहचानें
- ऐसे टूल बनाएँ जिन्हें MCP क्लाइंट कॉल कर सकें
- MCP Inspector का उपयोग करके अपना सर्वर डीबग करें
- अपने stdio सर्वर को VS Code और Claude के साथ एकीकृत करें

stdio, स्थानीय चाइल्ड प्रक्रिया के लिए HTTP लिसनर खोलने से बचाता है। यह
रिमोट परिनियोजन के लिए प्राधिकरण, सुरक्षित टूल डिज़ाइन या आधुनिक HTTP ट्रांसपोर्ट का
विकल्प नहीं है।


## अभ्यास: अपने stdio सर्वर का परीक्षण करना

अब जब आपने अपना stdio सर्वर बना लिया है, तो आइए उसका परीक्षण करके सुनिश्चित करें कि वह सही ढंग से काम करता है।

### पूर्वापेक्षाएँ

1. Inspector 2.18.0 के लिए Node.js और npm उपलब्ध हों।
2. अपने सर्वर कोड को `server.py`.

### के रूप में सहेजें

1. **अपने सर्वर के साथ Inspector शुरू करें**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **वेब इंटरफ़ेस खोलें**, आधुनिक प्रोटोकॉल मोड चुनें और कनेक्ट करें।

3. **टूल का परीक्षण करें**: 
   - अलग-अलग नामों के साथ `get_greeting` टूल आज़माएँ
   - विभिन्न संख्याओं के साथ `calculate_sum` टूल का परीक्षण करें
   - सर्वर मेटाडेटा देखने के लिए `get_server_info` टूल कॉल करें

4. **संचार की निगरानी करें**: Inspector क्लाइंट और सर्वर के बीच आदान-प्रदान किए जा रहे JSON-RPC संदेश दिखाता है।

### आपको क्या दिखाई देना चाहिए

आपका सर्वर सही ढंग से शुरू होने पर, आपको ये चीज़ें दिखनी चाहिए:
- Inspector में सूचीबद्ध सर्वर क्षमताएँ
- परीक्षण के लिए उपलब्ध टूल
- सफल JSON-RPC संदेश आदान-प्रदान
- इंटरफ़ेस में दिखाई गई टूल प्रतिक्रियाएँ

### आम समस्याएँ और समाधान

**सर्वर शुरू नहीं होता:**
- जाँचें कि सभी निर्भरताएँ इंस्टॉल हैं: `pip install "mcp[cli]>=2.3.0,<3"`
- Python सिंटैक्स और इंडेंटेशन की पुष्टि करें
- कंसोल में त्रुटि संदेश देखें

**टूल दिखाई नहीं दे रहे:**
- सुनिश्चित करें कि `@server.tool()` डेकोरेटर मौजूद हैं
- जाँचें कि टूल फ़ंक्शन, `main()`
- से पहले परिभाषित हैं। पुष्टि करें कि सर्वर सही ढंग से कॉन्फ़िगर किया गया है

**कनेक्शन संबंधी समस्याएँ:**
- सुनिश्चित करें कि सर्वर stdio ट्रांसपोर्ट का सही ढंग से उपयोग कर रहा है
- जाँचें कि कोई अन्य प्रक्रिया बाधा तो नहीं डाल रही
- Inspector कमांड सिंटैक्स की पुष्टि करें

## असाइनमेंट

अपने सर्वर में एक स्थानीय टूल जोड़ें और कई इनपुट के साथ उसका परीक्षण करें। अगर आप
किसी बाहरी API को कॉल करना चुनते हैं, तो संवेदनशील डेटा भेजने से बचें और उसकी
प्रतिक्रिया को अविश्वसनीय मानें।
## समाधान

[समाधान](./solution/README.md) यहाँ काम करने वाले कोड सहित एक संभावित समाधान दिया गया है।

## मुख्य सीख

इस अध्याय की मुख्य सीखें इस प्रकार हैं:

- stdio ट्रांसपोर्ट स्थानीय MCP सर्वर के लिए अनुशंसित तरीका है।
- stdio ट्रांसपोर्ट मानक इनपुट और आउटपुट स्ट्रीम का उपयोग करके MCP सर्वर और क्लाइंट के बीच सहज संचार संभव करता है।
- stdio सर्वर का सीधे उपयोग करने के लिए आप Inspector और Visual Studio Code, दोनों का इस्तेमाल कर सकते हैं, जिससे डीबगिंग और एकीकरण आसान हो जाता है।

## अपनी समझ जाँचें

stdio सर्वर को डायग्नोस्टिक लॉग कहाँ लिखने चाहिए? stderr का उपयोग करें; stdout में
क्लाइंट को भेजे जाने वाले MCP संदेश होते हैं।

## उदाहरण 

- [Java कैलकुलेटर](../samples/java/calculator/README.md)
- [.NET कैलकुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कैलकुलेटर](../samples/javascript/README.md)
- [TypeScript कैलकुलेटर](../samples/typescript/README.md)
- [Python कैलकुलेटर](../../../../03-GettingStarted/samples/python) 

## आगे क्या

अब जब आपने stdio ट्रांसपोर्ट के साथ MCP सर्वर बनाना सीख लिया है, तो आप और उन्नत विषयों पर जा सकते हैं:

- **अगला**: [MCP के साथ HTTP स्ट्रीमिंग (Streamable HTTP)](../06-http-streaming/README.md) - रिमोट सर्वर के लिए उपलब्ध अन्य समर्थित ट्रांसपोर्ट तंत्र के बारे में जानें
- **उन्नत**: [MCP सुरक्षा के सर्वोत्तम अभ्यास](../../02-Security/README.md) - अपने MCP सर्वर में सुरक्षा लागू करें
- **प्रोडक्शन**: [परिनियोजन रणनीतियाँ](../09-deployment/README.md) - अपने सर्वर को प्रोडक्शन उपयोग के लिए परिनियोजित करें

## अतिरिक्त संसाधन

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - मौजूदा विनिर्देश
- [MCP SDK दस्तावेज़](https://github.com/modelcontextprotocol) - सभी भाषाओं के लिए SDK संदर्भ
- [समुदाय के उदाहरण](../../06-CommunityContributions/README.md) - समुदाय से सर्वर के और उदाहरण

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->