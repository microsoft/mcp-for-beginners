# stdio ট্রান্সপোর্টসহ MCP সার্ভার

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** প্রাথমিক। **পরিকল্পিত সময়:** সেটআপ বাদে ৪৫–৯০ মিনিট।
**পূর্বশর্ত:** [আপনার প্রথম সার্ভার](../01-first-server/README.md).

**পাঠক্রম:** [আগের: VS Code](../04-vscode/README.md) |
[পরের: Streamable HTTP](../06-http-streaming/README.md).

ব্যবহার করুন **stdio** যখন কোনো ক্লায়েন্ট স্থানীয় সার্ভার প্রক্রিয়া চালু করে। ব্যবহার করুন
**Streamable HTTP** আলাদাভাবে হোস্ট করা সার্ভারের জন্য, প্রমাণীকরণসহ
এবং HTTP নিরাপত্তা নিয়ন্ত্রণ। কোনো ট্রান্সপোর্টই সর্বজনীনভাবে বেশি নিরাপদ
বা দ্রুত নয়; আপনার ডিপ্লয়মেন্ট সীমানা অনুযায়ী বেছে নিন।

stdio ট্রান্সপোর্ট চাইল্ড প্রসেসের স্ট্যান্ডার্ড ইনপুট ও আউটপুটের মাধ্যমে MCP বার্তা বহন করে।
পুরোনো HTTP+SSE ট্রান্সপোর্টটি অবচিত; এর অর্থ এই নয় যে
বর্তমান Streamable HTTP-এর মধ্যে SSE প্রতিক্রিয়াগুলো অবচিত।

## সংক্ষিপ্ত বিবরণ

এই পাঠে stdio ট্রান্সপোর্ট ব্যবহার করে MCP সার্ভার তৈরি ও ব্যবহার করার পদ্ধতি আলোচনা করা হয়েছে।

## শিক্ষার উদ্দেশ্য

এই পাঠ শেষে আপনি পারবেন:

- stdio ট্রান্সপোর্ট ব্যবহার করে MCP সার্ভার তৈরি করতে।
- Inspector ব্যবহার করে MCP সার্ভার ডিবাগ করতে।
- Visual Studio Code ব্যবহার করে MCP সার্ভার ব্যবহার করতে।
- ক্লায়েন্ট-পরিচালিত স্থানীয় প্রক্রিয়ার জন্য stdio এবং হোস্ট করা সার্ভারের জন্য HTTP বেছে নিতে।


## stdio ট্রান্সপোর্ট - এটি যেভাবে কাজ করে

stdio ট্রান্সপোর্ট হলো MCP Specification-এ নির্ধারিত দুটি আদর্শ ট্রান্সপোর্টের একটি
`2026-07-28`। এটি যেভাবে কাজ করে:

- **সহজ যোগাযোগ**: সার্ভার স্ট্যান্ডার্ড ইনপুট থেকে JSON-RPC বার্তা পড়ে (`stdin`) এবং স্ট্যান্ডার্ড আউটপুটে বার্তা পাঠায় (`stdout`).
- **প্রক্রিয়াভিত্তিক**: ক্লায়েন্ট MCP সার্ভারকে একটি সাবপ্রসেস হিসেবে চালু করে।
- **বার্তার ফরম্যাট**: বার্তাগুলো পৃথক JSON-RPC অনুরোধ, বিজ্ঞপ্তি বা প্রতিক্রিয়া; এগুলো নিউলাইন দিয়ে পৃথক করা হয়।
- **লগিং**: সার্ভার UTF-8 স্ট্রিং স্ট্যান্ডার্ড এররে লিখতে পারে (`stderr`) লগিংয়ের উদ্দেশ্যে।

### মূল শর্তাবলি:
- বার্তাগুলো নিউলাইন দিয়ে পৃথক করতেই হবে এবং সেগুলোর মধ্যে এমবেড করা নিউলাইন থাকা চলবে না
- সার্ভার অবশ্যই এমন কিছু লিখবে না `stdout` যা বৈধ MCP বার্তা নয়
- ক্লায়েন্ট অবশ্যই সার্ভারে এমন কিছু লিখবে না `stdin` যা বৈধ MCP বার্তা নয়

### TypeScript

এই [TypeScript উদাহরণটি](#typescript-stdio-server-example) আধুনিক
পরিবেশন এন্ট্রি ব্যবহার করে, পুরোনো হ্যান্ডশেক সংযোগের বদলে।

### Python

এই [Python ল্যাবটি](#step-1-create-a-basic-stdio-server) একটি `MCPServer`
(নামে তৈরি করে `FastMCP` SDK 1.x-এ)ডেকোরেটর দিয়ে টুল নিবন্ধন করে এবং চালু করে
stdio ট্রান্সপোর্টটি `server.run(transport="stdio")`.

### .NET

এই অংশটি ট্রান্সপোর্ট কনফিগার করে; নিচের সম্পূর্ণ উদাহরণে আরও
ক্লাসটি `Tools` সংজ্ঞায়িত করা হয়েছে।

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

পুরোনো HTTP+SSE ট্রান্সপোর্ট ব্যবহার করা সার্ভারের বিপরীতে, stdio সার্ভারগুলো:

- ওয়েব সার্ভার সেটআপ বা HTTP এন্ডপয়েন্টের প্রয়োজন হয় না
- ক্লায়েন্ট দ্বারা সাবপ্রসেস হিসেবে চালু হয়
- stdin/stdout স্ট্রিমের মাধ্যমে যোগাযোগ করে
- বাস্তবায়ন ও ডিবাগ করা সহজ

## অনুশীলন: stdio সার্ভার তৈরি

আমাদের সার্ভার তৈরি করতে দুটি বিষয় মনে রাখতে হবে:

- ক্লায়েন্ট সার্ভারকে সাবপ্রসেস হিসেবে চালু করে এবং stdin/stdout-এর মাধ্যমে তার সঙ্গে কথা বলে, তাই ওয়েব সার্ভার বা HTTP এন্ডপয়েন্টের দরকার নেই।
- stdout শুধু JSON-RPC বার্তার জন্য সংরক্ষিত, তাই সব লগ stderr-এ লিখতে হবে।

## ল্যাব: একটি সাধারণ MCP stdio সার্ভার তৈরি

এই ল্যাবে এমন একটি স্থানীয় stdio সার্ভার তৈরি করুন, যার টুলগুলো MCP ক্লায়েন্ট কল করতে পারে।

### পূর্বশর্ত

- Python 3.10 বা পরবর্তী সংস্করণ
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- অ্যাসিঙ্ক প্রোগ্রামিং সম্পর্কে প্রাথমিক ধারণা

## অবচিত SSE পদ্ধতির সঙ্গে মূল পার্থক্য

এখানে অবচিত পদ্ধতি বলতে পুরোনো HTTP+SSE ট্রান্সপোর্ট বোঝানো হয়েছে,
Streamable HTTP-এ ব্যবহৃত SSE প্রতিক্রিয়া ফরম্যাট নয়।

**stdio ট্রান্সপোর্ট (বর্তমান মান):**

- সহজ সাবপ্রসেস মডেল - ক্লায়েন্ট সার্ভারকে চাইল্ড প্রসেস হিসেবে চালু করে
- stdin/stdout-এর মাধ্যমে JSON-RPC বার্তা ব্যবহার করে যোগাযোগ
- HTTP সার্ভার সেটআপের প্রয়োজন নেই
- স্থানীয় সার্ভার প্রক্রিয়ার জন্য নেটওয়ার্ক লিসেনার নেই
- ডিবাগ ও ডেভেলপমেন্ট সহজ

**HTTP+SSE ট্রান্সপোর্ট** (অবচিত হয়েছে
[MCP 2025-03-26 থেকে](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE এন্ডপয়েন্টসহ HTTP সার্ভার দরকার ছিল
- ওয়েব সার্ভার অবকাঠামোসহ আরও জটিল সেটআপ
- HTTP এন্ডপয়েন্টের জন্য অতিরিক্ত নিরাপত্তা বিবেচনা
- ওয়েবভিত্তিক পরিস্থিতিতে এখন এর বদলে Streamable HTTP ব্যবহৃত হয়

### stdio ট্রান্সপোর্টসহ সার্ভার তৈরি

আমাদের stdio সার্ভার তৈরি করতে হবে:

1. **প্রয়োজনীয় লাইব্রেরি ইমপোর্ট করুন** - আমাদের MCP সার্ভারের উপাদান এবং stdio ট্রান্সপোর্ট দরকার
2. **একটি সার্ভার ইনস্ট্যান্স তৈরি করুন** - সার্ভারের সক্ষমতাগুলো নির্ধারণ করুন
3. **টুল নির্ধারণ করুন** - আমরা যে কার্যকারিতা প্রকাশ করতে চাই, তা যোগ করুন
4. **ট্রান্সপোর্ট সেটআপ করুন** - stdio যোগাযোগ কনফিগার করুন
5. **সার্ভার চালান** - সার্ভার চালু করে বার্তা পরিচালনা করুন

ধাপে ধাপে তৈরি করা যাক:

### ধাপ ১: একটি প্রাথমিক stdio সার্ভার তৈরি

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

### ধাপ ২: আরও টুল যোগ

এই ফাংশনগুলো যোগ করুন `server.py` এর আগে `if __name__ == "__main__"`
ব্লকের। অন্যথায় নিবন্ধিত হওয়ার আগেই সার্ভার চালু হয়ে যাবে।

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

### ধাপ ৩: সার্ভার চালানো

কোডটি এই নামে সংরক্ষণ করুন `server.py` এবং কমান্ড লাইন থেকে চালান:

```bash
python server.py
```

সার্ভারটি চালু হয়ে stdin থেকে ইনপুটের অপেক্ষা করবে। এটি stdio ট্রান্সপোর্টের মাধ্যমে JSON-RPC বার্তা ব্যবহার করে যোগাযোগ করে।

### ধাপ ৪: Inspector দিয়ে পরীক্ষা

MCP Inspector ব্যবহার করে আপনার সার্ভার পরীক্ষা করতে পারেন:

1. Inspector চালু করুন: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. নির্বাচন করুন **আধুনিক** প্রোটোকল যুগ এবং আপনার সার্ভারের সঙ্গে সংযোগ করুন
3. আপনার তৈরি টুলগুলো পরীক্ষা করুন

## আপনার stdio সার্ভার ডিবাগ করা

### MCP Inspector ব্যবহার করে

MCP Inspector MCP সার্ভার ডিবাগ ও পরীক্ষা করার একটি কার্যকর সরঞ্জাম। আপনার stdio সার্ভারের সঙ্গে এটি যেভাবে ব্যবহার করবেন:

1. **Inspector চালান**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **আধুনিক প্রোটোকল মোড নির্বাচন করে সংযোগ করুন**, তারপর সার্ভার পরীক্ষা করুন:
   - সার্ভারের সক্ষমতা দেখুন
   - বিভিন্ন প্যারামিটার দিয়ে টুল পরীক্ষা করুন
   - JSON-RPC বার্তা পর্যবেক্ষণ করুন
   - সংযোগের সমস্যা ডিবাগ করুন

আপনার npm রেজিস্ট্রিতে Inspector 2.18.0 না থাকলে দেখুন
[CLI সোর্স-বিল্ডের বিকল্প](../13-mcp-inspector/README.md#installation).

### VS Code ব্যবহার করে

Inspector নিজস্ব সার্ভার প্রক্রিয়া চালু করে। VS Code-এর আলাদা ডিবাগ লঞ্চ
অন্য একটি প্রক্রিয়া চালু করে, তাই তার ব্রেকপয়েন্ট Inspector-এর সার্ভার পর্যবেক্ষণ করবে না।
stderr লগ ব্যবহার করুন অথবা ক্লায়েন্ট চালু করা প্রক্রিয়ায়
ডিবাগার সংযুক্ত করুন।

### সাধারণ ডিবাগিং পরামর্শ

- ব্যবহার করুন `stderr` লগিংয়ের জন্য - কখনোই লিখবেন না `stdout` এতে, কারণ এটি MCP বার্তার জন্য সংরক্ষিত
- নিশ্চিত করুন যে সব JSON-RPC বার্তা নিউলাইন দিয়ে পৃথক করা
- জটিল কার্যকারিতা যোগ করার আগে সহজ টুল দিয়ে পরীক্ষা করুন
- বার্তার ফরম্যাট যাচাই করতে Inspector ব্যবহার করুন

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## আপনার stdio সার্ভারকে Claude Desktop-এর সঙ্গে সংযুক্ত করুন

আপনার MCP stdio সার্ভার তৈরি হয়ে গেলে, সেটিকে Claude Desktop-এর সঙ্গে
আলাদা হোস্ট হিসেবে সংযুক্ত করতে পারেন, যদি তার MCP ক্লায়েন্ট সার্ভারের প্রোটোকল সংস্করণ সমর্থন করে।
Copilot-সহ VS Code-এর জন্য অনুসরণ করুন
[VS Code পাঠটি](../04-vscode/README.md) বরং।

### কনফিগারেশন

1. **একটি MCP সার্ভার এন্ট্রি যোগ করুন** এতে `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) অথবা `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)। ফাইলটি না থাকলে তৈরি করুন এবং বিদ্যমান এন্ট্রিগুলো অক্ষত রাখুন।
   উদাহরণের পাথটি আপনার সার্ভারের সম্পূর্ণ পাথ দিয়ে প্রতিস্থাপন করুন:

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

   সেট করুন `command` আপনি যে পরিবেশে
   সার্ভারের নির্ভরতাগুলো ইনস্টল করেছেন, সেই পরিবেশের Python এক্সিকিউটেবলে। Windows পাথে ব্যাকস্ল্যাশ এস্কেপ করুন
   হিসেবে `\\` JSON-এ।

2. **Claude পুনরায় চালু করুন**: নতুন সার্ভার কনফিগারেশন লোড করতে Claude বন্ধ করে আবার খুলুন।

3. **সংযোগ পরীক্ষা করুন**: Claude-এর সঙ্গে কথোপকথন শুরু করে আপনার সার্ভারের টুলগুলো ব্যবহার করে দেখুন:
   - "greeting টুল ব্যবহার করে আমাকে অভিবাদন জানাতে পারবে?"
   - "১৫ এবং ২৭-এর যোগফল বের করো"
   - "সার্ভারের তথ্য কী?"

### TypeScript stdio সার্ভারের উদাহরণ

সংরক্ষিত [TypeScript সমাধানটি](solution/typescript/README.md) এই চারটি টুল বাস্তবায়ন করে। এর সম্পূর্ণ এন্ট্রি পয়েন্ট হলো:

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

### .NET stdio সার্ভারের উদাহরণ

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

## সারসংক্ষেপ

এই হালনাগাদ পাঠে আপনি শিখেছেন কীভাবে:

- বর্তমান **stdio ট্রান্সপোর্ট ব্যবহার করে স্থানীয় MCP সার্ভার তৈরি করতে**
- অবচিত HTTP+SSE ট্রান্সপোর্টকে stdio এবং Streamable HTTP থেকে আলাদা করতে
- MCP ক্লায়েন্টের কল করার উপযোগী টুল তৈরি করতে
- MCP Inspector ব্যবহার করে আপনার সার্ভার ডিবাগ করতে
- আপনার stdio সার্ভারকে VS Code ও Claude-এর সঙ্গে যুক্ত করতে

stdio স্থানীয় চাইল্ড প্রসেসের জন্য HTTP লিসেনার খোলা এড়ায়। এটি
দূরবর্তী ডিপ্লয়মেন্টের ক্ষেত্রে অনুমোদন, নিরাপদ টুল ডিজাইন বা আধুনিক HTTP ট্রান্সপোর্টের
বিকল্প নয়।


## অনুশীলন: আপনার stdio সার্ভার পরীক্ষা

এখন আপনি stdio সার্ভার তৈরি করেছেন, এটি ঠিকমতো কাজ করছে কি না তা পরীক্ষা করা যাক।

### পূর্বশর্ত

1. Inspector 2.18.0-এর জন্য Node.js এবং npm উপলভ্য থাকতে হবে।
2. আপনার সার্ভার কোড সংরক্ষণ করুন এই নামে `server.py`.

### Inspector দিয়ে পরীক্ষা

1. **আপনার সার্ভারসহ Inspector চালু করুন**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ওয়েব ইন্টারফেস খুলুন**, আধুনিক প্রোটোকল মোড নির্বাচন করে সংযোগ করুন।

3. **টুলগুলো পরীক্ষা করুন**: 
   - চেষ্টা করুন `get_greeting` বিভিন্ন নামসহ টুলটি
   - পরীক্ষা করুন `calculate_sum` বিভিন্ন সংখ্যা দিয়ে টুলটি
   - কল করুন `get_server_info` সার্ভারের মেটাডেটা দেখতে টুলটি

4. **যোগাযোগ পর্যবেক্ষণ করুন**: Inspector ক্লায়েন্ট ও সার্ভারের মধ্যে আদান-প্রদান হওয়া JSON-RPC বার্তাগুলো দেখায়।

### যা দেখতে পাওয়ার কথা

আপনার সার্ভার ঠিকভাবে চালু হলে, আপনি দেখতে পাবেন:
- Inspector-এ তালিকাভুক্ত সার্ভারের সক্ষমতাগুলো
- পরীক্ষার জন্য উপলভ্য টুলগুলো
- সফল JSON-RPC বার্তা আদান-প্রদান
- ইন্টারফেসে প্রদর্শিত টুলের প্রতিক্রিয়া

### সাধারণ সমস্যা ও সমাধান

**সার্ভার চালু হচ্ছে না:**
- সব নির্ভরতা ইনস্টল করা আছে কি না পরীক্ষা করুন: `pip install "mcp[cli]>=2.3.0,<3"`
- Python-এর সিনট্যাক্স ও ইন্ডেন্টেশন যাচাই করুন
- কনসোলে ত্রুটির বার্তা দেখুন

**টুল দেখা যাচ্ছে না:**
- নিশ্চিত করুন যে `@server.tool()` ডেকোরেটরগুলো রয়েছে
- টুল ফাংশনগুলো এর আগে সংজ্ঞায়িত হয়েছে কি না পরীক্ষা করুন `main()`
- সার্ভারটি সঠিকভাবে কনফিগার করা আছে কি না যাচাই করুন

**সংযোগের সমস্যা:**
- নিশ্চিত করুন যে সার্ভার সঠিকভাবে stdio ট্রান্সপোর্ট ব্যবহার করছে
- অন্য কোনো প্রক্রিয়া বাধা সৃষ্টি করছে না কি না পরীক্ষা করুন
- Inspector কমান্ডের সিনট্যাক্স যাচাই করুন

## অ্যাসাইনমেন্ট

আপনার সার্ভারে একটি স্থানীয় টুল যোগ করে কয়েকটি ইনপুট দিয়ে পরীক্ষা করুন। আপনি যদি
বহিরাগত API কল করেন, সংবেদনশীল তথ্য পাঠানো এড়িয়ে চলুন এবং এর
প্রতিক্রিয়াকে অবিশ্বস্ত বলে বিবেচনা করুন।
## সমাধান

[সমাধান](./solution/README.md) কার্যকর কোডসহ একটি সম্ভাব্য সমাধান এখানে দেওয়া হলো।

## মূল বিষয়গুলো

এই অধ্যায়ের মূল বিষয়গুলো হলো:

- স্থানীয় MCP সার্ভারের জন্য stdio ট্রান্সপোর্টই সুপারিশকৃত পদ্ধতি।
- stdio ট্রান্সপোর্ট স্ট্যান্ডার্ড ইনপুট ও আউটপুট স্ট্রিম ব্যবহার করে MCP সার্ভার ও ক্লায়েন্টের মধ্যে নির্বিঘ্ন যোগাযোগের সুযোগ দেয়।
- stdio সার্ভার সরাসরি ব্যবহার করতে Inspector এবং Visual Studio Code—দুটিই ব্যবহার করতে পারেন, ফলে ডিবাগিং ও ইন্টিগ্রেশন সহজ হয়।

## আপনার বোঝাপড়া যাচাই করুন

stdio সার্ভারের ডায়াগনস্টিক লগ কোথায় লেখা উচিত? stderr ব্যবহার করুন; stdout বহন করে
ক্লায়েন্টের কাছে পাঠানো MCP বার্তা।

## নমুনা 

- [Java ক্যালকুলেটর](../samples/java/calculator/README.md)
- [.NET ক্যালকুলেটর](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ক্যালকুলেটর](../samples/javascript/README.md)
- [TypeScript ক্যালকুলেটর](../samples/typescript/README.md)
- [Python ক্যালকুলেটর](../../../../03-GettingStarted/samples/python) 

## এরপর কী

এখন আপনি stdio ট্রান্সপোর্টসহ MCP সার্ভার তৈরি করতে শিখেছেন, এবার আরও উন্নত বিষয় ঘেঁটে দেখতে পারেন:

- **পরবর্তী**: [MCP-তে HTTP স্ট্রিমিং (Streamable HTTP)](../06-http-streaming/README.md) - দূরবর্তী সার্ভারের জন্য সমর্থিত অন্য ট্রান্সপোর্ট পদ্ধতি সম্পর্কে জানুন
- **উন্নত**: [MCP নিরাপত্তার সেরা অনুশীলন](../../02-Security/README.md) - আপনার MCP সার্ভারে নিরাপত্তা বাস্তবায়ন করুন
- **প্রোডাকশন**: [ডিপ্লয়মেন্ট কৌশল](../09-deployment/README.md) - প্রোডাকশনে ব্যবহারের জন্য আপনার সার্ভার ডিপ্লয় করুন

## অতিরিক্ত সম্পদ

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - বর্তমান স্পেসিফিকেশন
- [MCP SDK ডকুমেন্টেশন](https://github.com/modelcontextprotocol) - সব ভাষার SDK রেফারেন্স
- [কমিউনিটির উদাহরণ](../../06-CommunityContributions/README.md) - কমিউনিটির আরও সার্ভার উদাহরণ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->