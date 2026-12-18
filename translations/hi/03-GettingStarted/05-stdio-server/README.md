# stdio ट्रांसपोर्ट वाला MCP सर्वर

यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट।
**पूर्वापेक्षा:** [आपका पहला सर्वर](../01-first-server/README.md).

**यात्रा:** [पिछला: VS Code](../04-vscode/README.md) |
[अगला: Streamable HTTP](../06-http-streaming/README.md).

इस्तेमाल करें **stdio** जब कोई क्लाइंट स्थानीय सर्वर प्रक्रिया शुरू करता है। इस्तेमाल करें
**Streamable HTTP** प्रमाणीकरण वाले अलग से होस्ट किए गए सर्वर के लिए
और HTTP सुरक्षा नियंत्रण। कोई भी ट्रांसपोर्ट सार्वभौमिक रूप से अधिक सुरक्षित
या तेज़ नहीं है; अपने डिप्लॉयमेंट की सीमा के अनुसार चुनें।

stdio ट्रांसपोर्ट, चाइल्ड प्रक्रिया के मानक
इनपुट और आउटपुट के ज़रिए MCP संदेश भेजता है। पुराना HTTP+SSE ट्रांसपोर्ट अब
बहिष्कृत है; इसका अर्थ यह नहीं कि मौजूदा Streamable HTTP में SSE प्रतिक्रियाएँ भी बहिष्कृत हैं।

## अवलोकन

इस पाठ में stdio ट्रांसपोर्ट का इस्तेमाल करके MCP सर्वर बनाने और उपयोग करने का तरीका बताया गया है।

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप ये कर सकेंगे:

- stdio ट्रांसपोर्ट का इस्तेमाल करके MCP सर्वर बनाना।
- Inspector का इस्तेमाल करके MCP सर्वर को डीबग करना।
- Visual Studio Code का इस्तेमाल करके MCP सर्वर का उपयोग करना।
- क्लाइंट द्वारा प्रबंधित स्थानीय प्रक्रिया के लिए stdio और होस्ट किए गए सर्वर के लिए HTTP चुनना।


## stdio ट्रांसपोर्ट - यह कैसे काम करता है

stdio ट्रांसपोर्ट, MCP विनिर्देश के दो मानक ट्रांसपोर्ट में से एक है
`2026-07-28`। यह इस तरह काम करता है:

- **सरल संचार**: सर्वर मानक इनपुट से JSON-RPC संदेश पढ़ता है (`stdin`) और मानक आउटपुट पर संदेश भेजता है (`stdout`).
- **प्रक्रिया-आधारित**: क्लाइंट MCP सर्वर को सबप्रोसेस के रूप में शुरू करता है।
- **संदेश का प्रारूप**: संदेश अलग-अलग JSON-RPC अनुरोध, सूचनाएँ या प्रतिक्रियाएँ होते हैं, जिन्हें नई पंक्तियों से अलग किया जाता है।
- **लॉगिंग**: सर्वर, मानक त्रुटि पर UTF-8 स्ट्रिंग लिख सकता है (`stderr`) लॉगिंग के लिए।

### मुख्य आवश्यकताएँ:
- संदेशों को नई पंक्तियों से अलग करना अनिवार्य है और उनमें अंतर्निहित नई पंक्तियाँ नहीं होनी चाहिए
- सर्वर को ऐसी कोई चीज़ नहीं लिखनी चाहिए `stdout` जो मान्य MCP संदेश न हो
- क्लाइंट को सर्वर के `stdin` पर ऐसी कोई चीज़ नहीं लिखनी चाहिए जो मान्य MCP संदेश न हो

### TypeScript

यह [TypeScript उदाहरण](#typescript-stdio-server-example) पुराने हैंडशेक कनेक्शन के बजाय आधुनिक
सेवा एंट्री का इस्तेमाल करता है।

### Python

यह [Python लैब](#step-1-create-a-basic-stdio-server) एक `MCPServer`
(बनाती है, जिसका नाम `FastMCP` SDK 1.x में है), डेकोरेटर का इस्तेमाल करके टूल पंजीकृत करती है और
stdio ट्रांसपोर्ट को शुरू करती है `server.run(transport="stdio")`.

### .NET

यह अंश ट्रांसपोर्ट को कॉन्फ़िगर करता है; नीचे दिया गया पूरा उदाहरण
क्लास को भी `Tools` परिभाषित करता है।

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

पुराने HTTP+SSE ट्रांसपोर्ट का इस्तेमाल करने वाले सर्वरों के विपरीत, stdio सर्वर:

- वेब सर्वर सेटअप या HTTP एंडपॉइंट की आवश्यकता नहीं रखते
- क्लाइंट द्वारा सबप्रोसेस के रूप में शुरू किए जाते हैं
- stdin/और stdout स्ट्रीम के ज़रिए संचार करते हैं
- इन्हें लागू करना और डीबग करना आसान होता है

## अभ्यास: stdio सर्वर बनाना

अपना सर्वर बनाने के लिए, हमें दो बातों का ध्यान रखना होगा:

- क्लाइंट सर्वर को सबप्रोसेस के रूप में शुरू करता है और stdin/तथा stdout के ज़रिए उससे बात करता है, इसलिए वेब सर्वर या HTTP एंडपॉइंट की ज़रूरत नहीं है।
- stdout केवल JSON-RPC संदेशों के लिए है, इसलिए सभी लॉग stderr पर लिखे जाने चाहिए।

## लैब: एक सरल MCP stdio सर्वर बनाना

इस लैब में, टूल वाला स्थानीय stdio सर्वर बनाएँ, जिसे MCP क्लाइंट कॉल कर सके।

### पूर्वापेक्षाएँ

- Python 3.10 या बाद का संस्करण
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- एसिंक प्रोग्रामिंग की बुनियादी समझ

## बहिष्कृत SSE तरीके से मुख्य अंतर

यहाँ बहिष्कृत तरीके से आशय पुराने HTTP+SSE ट्रांसपोर्ट से है, न कि
Streamable HTTP द्वारा इस्तेमाल किए जाने वाले SSE प्रतिक्रिया प्रारूप से।

**stdio ट्रांसपोर्ट (वर्तमान मानक):**

- सरल सबप्रोसेस मॉडल - क्लाइंट सर्वर को चाइल्ड प्रक्रिया के रूप में शुरू करता है
- stdin/और stdout के ज़रिए JSON-RPC संदेशों का उपयोग करके संचार
- HTTP सर्वर सेटअप की आवश्यकता नहीं
- स्थानीय सर्वर प्रक्रिया के लिए नेटवर्क लिसनर की आवश्यकता नहीं
- डीबग करना और विकास करना आसान

**HTTP+SSE ट्रांसपोर्ट** (से बहिष्कृत
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE एंडपॉइंट वाला HTTP सर्वर आवश्यक
- वेब सर्वर इंफ़्रास्ट्रक्चर के साथ अधिक जटिल सेटअप
- HTTP एंडपॉइंट के लिए अतिरिक्त सुरक्षा संबंधी विचार
- वेब-आधारित परिस्थितियों के लिए अब इसकी जगह Streamable HTTP ने ले ली है

### stdio ट्रांसपोर्ट वाला सर्वर बनाना

stdio सर्वर बनाने के लिए, हमें ये करना होगा:

1. **आवश्यक लाइब्रेरी इंपोर्ट करें** - हमें MCP सर्वर के घटक और stdio ट्रांसपोर्ट चाहिए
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

इन फ़ंक्शन को इसमें जोड़ें `server.py` से पहले `if __name__ == "__main__"`
ब्लॉक। अन्यथा सर्वर इनके पंजीकृत होने से पहले ही शुरू हो जाएगा।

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

कोड को इस नाम से सहेजें `server.py` और कमांड लाइन से चलाएँ:

```bash
python server.py
```

सर्वर शुरू होगा और stdin से इनपुट की प्रतीक्षा करेगा। यह stdio ट्रांसपोर्ट पर JSON-RPC संदेशों का उपयोग करके संचार करता है।

### चरण 4: Inspector से परीक्षण

MCP Inspector का इस्तेमाल करके अपने सर्वर का परीक्षण कर सकते हैं:

1. Inspector शुरू करें: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. चुनें **आधुनिक** प्रोटोकॉल युग और अपने सर्वर से कनेक्ट करें
3. आपने जो टूल बनाए हैं, उनका परीक्षण करें

## अपने stdio सर्वर को डीबग करना

### MCP Inspector का इस्तेमाल

MCP Inspector, MCP सर्वर को डीबग और परीक्षण करने का उपयोगी टूल है। अपने stdio सर्वर के साथ इसका इस्तेमाल इस तरह करें:

1. **Inspector चलाएँ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **आधुनिक प्रोटोकॉल मोड चुनें और कनेक्ट करें**, फिर अपने सर्वर का परीक्षण करें:
   - सर्वर की क्षमताएँ देखें
   - अलग-अलग पैरामीटर के साथ टूल का परीक्षण करें
   - JSON-RPC संदेशों पर नज़र रखें
   - कनेक्शन संबंधी समस्याएँ डीबग करें

अगर आपकी npm रजिस्ट्री में Inspector 2.18.0 उपलब्ध नहीं है, तो देखें
[CLI को सोर्स से बिल्ड करने का विकल्प](../13-mcp-inspector/README.md#installation).

### VS Code का इस्तेमाल

Inspector अपनी सर्वर प्रक्रिया शुरू करता है। VS Code का अलग डीबग लॉन्च
एक अलग प्रक्रिया शुरू करता है, इसलिए उसके ब्रेकपॉइंट Inspector के
सर्वर को नहीं देख पाएँगे। stderr लॉग का इस्तेमाल करें या क्लाइंट द्वारा
शुरू की गई प्रक्रिया से डीबगर जोड़ें।

### डीबग करने की कुछ आम युक्तियाँ

- इस्तेमाल करें `stderr` लॉगिंग के लिए - कभी भी `stdout` पर न लिखें, क्योंकि यह MCP संदेशों के लिए आरक्षित है
- सुनिश्चित करें कि सभी JSON-RPC संदेश नई पंक्तियों से अलग हों
- जटिल कार्यक्षमता जोड़ने से पहले सरल टूल के साथ परीक्षण करें
- संदेश के प्रारूप की पुष्टि के लिए Inspector का इस्तेमाल करें

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## अपने stdio सर्वर को Claude Desktop से कनेक्ट करें

MCP stdio सर्वर बनाने के बाद, आप इसे Claude Desktop से
अलग होस्ट के रूप में कनेक्ट कर सकते हैं, यदि उसका MCP क्लाइंट सर्वर के प्रोटोकॉल संस्करण का समर्थन करता हो।
Copilot वाले VS Code के लिए, इसका पालन करें
[VS Code पाठ](../04-vscode/README.md) ।

### कॉन्फ़िगरेशन

1. **MCP सर्वर की एंट्री जोड़ें** में `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) या `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)। फ़ाइल मौजूद न हो तो बनाएँ और मौजूदा एंट्री को बनाए रखें।
   उदाहरण के पथ को अपने सर्वर के पूर्ण पथ से बदलें:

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

   सेट करें `command` को उस Python एक्ज़ीक्यूटेबल पर, जिस परिवेश में आपने
   सर्वर की निर्भरताएँ इंस्टॉल की हैं। Windows पथों में बैकस्लैश को
   की तरह `\\` JSON में एस्केप करें।

2. **Claude को रीस्टार्ट करें**: नई सर्वर कॉन्फ़िगरेशन लोड करने के लिए Claude बंद करके फिर से खोलें।

3. **कनेक्शन का परीक्षण करें**: Claude के साथ बातचीत शुरू करें और अपने सर्वर के टूल इस्तेमाल करके देखें:
   - "क्या आप greeting टूल का इस्तेमाल करके मेरा अभिवादन कर सकते हैं?"
   - "15 और 27 का योग निकालें"
   - "सर्वर की जानकारी क्या है?"

### TypeScript stdio सर्वर का उदाहरण

चेक इन किया गया [TypeScript समाधान](solution/typescript/README.md) इन चार टूल को लागू करता है। इसका पूरा एंट्री पॉइंट यह है:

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

इस अपडेट किए गए पाठ में, आपने सीखा कि कैसे:

- वर्तमान **stdio ट्रांसपोर्ट का इस्तेमाल करके स्थानीय MCP सर्वर बनाएँ**
- बहिष्कृत HTTP+SSE ट्रांसपोर्ट को stdio और Streamable HTTP से अलग पहचानें
- ऐसे टूल बनाएँ जिन्हें MCP क्लाइंट कॉल कर सकें
- MCP Inspector का इस्तेमाल करके अपना सर्वर डीबग करें
- अपने stdio सर्वर को VS Code और Claude से जोड़ें

stdio स्थानीय चाइल्ड प्रक्रिया के लिए HTTP लिसनर खोलने से बचाता है। यह
रिमोट डिप्लॉयमेंट के लिए प्राधिकरण, सुरक्षित टूल डिज़ाइन या आधुनिक HTTP ट्रांसपोर्ट का विकल्प नहीं है।
।


## अभ्यास: अपने stdio सर्वर का परीक्षण करें

अब जब आपने अपना stdio सर्वर बना लिया है, तो आइए यह सुनिश्चित करने के लिए इसका परीक्षण करें कि यह सही ढंग से काम करता है।

### पूर्वापेक्षाएँ

1. Inspector 2.18.0 के लिए Node.js और npm उपलब्ध हों।
2. अपने सर्वर कोड को इस नाम से सहेजें `server.py`.

### Inspector से परीक्षण

1. **अपने सर्वर के साथ Inspector शुरू करें**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **वेब इंटरफ़ेस खोलें**, आधुनिक प्रोटोकॉल मोड चुनें और कनेक्ट करें।

3. **टूल का परीक्षण करें**: 
   - आजमाएँ `get_greeting` अलग-अलग नामों के साथ टूल
   - परीक्षण करें `calculate_sum` अलग-अलग संख्याओं के साथ टूल
   - कॉल करें `get_server_info` सर्वर का मेटाडेटा देखने के लिए टूल

4. **संचार पर नज़र रखें**: Inspector क्लाइंट और सर्वर के बीच आदान-प्रदान किए जा रहे JSON-RPC संदेश दिखाता है।

### आपको क्या दिखना चाहिए

सर्वर सही ढंग से शुरू होने पर, आपको ये दिखना चाहिए:
- Inspector में सूचीबद्ध सर्वर क्षमताएँ
- परीक्षण के लिए उपलब्ध टूल
- JSON-RPC संदेशों का सफल आदान-प्रदान
- इंटरफ़ेस में दिखाई गई टूल प्रतिक्रियाएँ

### आम समस्याएँ और समाधान

**सर्वर शुरू नहीं होगा:**
- जाँचें कि सभी निर्भरताएँ इंस्टॉल हैं: `pip install "mcp[cli]>=2.3.0,<3"`
- Python सिंटैक्स और इंडेंटेशन की पुष्टि करें
- कंसोल में त्रुटि संदेश देखें

**टूल दिखाई नहीं दे रहे:**
- सुनिश्चित करें कि `@server.tool()` डेकोरेटर मौजूद हैं
- जाँचें कि टूल फ़ंक्शन पहले परिभाषित हैं `main()`
- पुष्टि करें कि सर्वर सही ढंग से कॉन्फ़िगर किया गया है

**कनेक्शन संबंधी समस्याएँ:**
- सुनिश्चित करें कि सर्वर stdio ट्रांसपोर्ट का सही ढंग से इस्तेमाल कर रहा है
- जाँचें कि कोई दूसरी प्रक्रिया बाधा तो नहीं डाल रही
- Inspector कमांड सिंटैक्स की पुष्टि करें

## असाइनमेंट

अपने सर्वर में एक स्थानीय टूल जोड़ें और कई इनपुट के साथ उसका परीक्षण करें। यदि आप
किसी बाहरी API को कॉल करना चुनते हैं, तो संवेदनशील डेटा भेजने से बचें और उसकी
प्रतिक्रिया को अविश्वसनीय मानें।
## समाधान

[समाधान](./solution/README.md) यहाँ काम करने वाले कोड के साथ एक संभावित समाधान दिया गया है।

## मुख्य बातें

इस अध्याय की मुख्य बातें ये हैं:

- स्थानीय MCP सर्वर के लिए stdio ट्रांसपोर्ट अनुशंसित तरीका है।
- stdio ट्रांसपोर्ट, मानक इनपुट और आउटपुट स्ट्रीम का इस्तेमाल करके MCP सर्वर और क्लाइंट के बीच सहज संचार संभव बनाता है।
- stdio सर्वर का सीधे उपयोग करने के लिए Inspector और Visual Studio Code, दोनों का इस्तेमाल किया जा सकता है, जिससे डीबगिंग और एकीकरण सरल हो जाते हैं।

## अपनी समझ जाँचें

stdio सर्वर को डायग्नॉस्टिक लॉग कहाँ लिखने चाहिए? stderr का इस्तेमाल करें; stdout पर
क्लाइंट के लिए MCP संदेश भेजे जाते हैं।

## उदाहरण 

- [Java कैलकुलेटर](../samples/java/calculator/README.md)
- [.NET कैलकुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कैलकुलेटर](../samples/javascript/README.md)
- [TypeScript कैलकुलेटर](../samples/typescript/README.md)
- [Python कैलकुलेटर](../../../../03-GettingStarted/samples/python) 

## आगे क्या

अब जब आपने stdio ट्रांसपोर्ट से MCP सर्वर बनाना सीख लिया है, तो आप और उन्नत विषयों को जान सकते हैं:

- **अगला**: [MCP के साथ HTTP स्ट्रीमिंग (Streamable HTTP)](../06-http-streaming/README.md) - रिमोट सर्वर के लिए उपलब्ध अन्य ट्रांसपोर्ट तंत्र के बारे में जानें
- **उन्नत**: [MCP सुरक्षा के सर्वोत्तम अभ्यास](../../02-Security/README.md) - अपने MCP सर्वर में सुरक्षा लागू करें
- **प्रोडक्शन**: [डिप्लॉयमेंट रणनीतियाँ](../09-deployment/README.md) - अपने सर्वर को प्रोडक्शन उपयोग के लिए डिप्लॉय करें

## अतिरिक्त संसाधन

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - वर्तमान विनिर्देश
- [MCP SDK दस्तावेज़](https://github.com/modelcontextprotocol) - सभी भाषाओं के लिए SDK संदर्भ
- [समुदाय के उदाहरण](../../06-CommunityContributions/README.md) - समुदाय से सर्वर के और उदाहरण

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->