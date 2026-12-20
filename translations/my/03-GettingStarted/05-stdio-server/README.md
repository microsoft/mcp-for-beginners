# stdio သယ်ယူပို့ဆောင်မှုကို အသုံးပြုသော MCP ဆာဗာ

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ။ **ခန့်မှန်းကြာချိန်:** ပြင်ဆင်ချိန်မပါဘဲ ၄၅–၉၀ မိနစ်။
**လိုအပ်ချက်:** [သင်၏ ပထမဆုံးဆာဗာ](../01-first-server/README.md).

**လေ့လာမှုခရီးစဉ်:** [ယခင်: VS Code](../04-vscode/README.md) |
[နောက်တစ်ခု: Streamable HTTP](../06-http-streaming/README.md).

အသုံးပြုပါ **stdio** client က ဒေသတွင်းဆာဗာလုပ်ငန်းစဉ်ကို စတင်ဖွင့်သောအခါ။ အသုံးပြုပါ
**Streamable HTTP** အထောက်အထားစစ်ဆေးမှုပါဝင်သော သီးခြား hosting လုပ်ထားသည့် ဆာဗာအတွက်
နှင့် HTTP လုံခြုံရေးထိန်းချုပ်မှုများ။ သယ်ယူပို့ဆောင်မှုနှစ်မျိုးအနက် တစ်မျိုးမျိုးက အမြဲပိုလုံခြုံသည်
သို့မဟုတ် ပိုမြန်သည်ဟု မဆိုနိုင်ပါ။ သင်၏ deployment နယ်နိမိတ်အလိုက် ရွေးချယ်ပါ။

stdio သယ်ယူပို့ဆောင်မှုသည် child process ၏ standard
input နှင့် output မှတစ်ဆင့် MCP မက်ဆေ့ချ်များကို ပို့ဆောင်သည်။ ယခင် HTTP+SSE သယ်ယူပို့ဆောင်မှုကို ရပ်ဆိုင်းထားသော်လည်း၊ ထိုအချက်ကြောင့်
လက်ရှိ Streamable HTTP အတွင်းရှိ SSE တုံ့ပြန်မှုများကို ရပ်ဆိုင်းထားခြင်း မဟုတ်ပါ။

## အနှစ်ချုပ်

ဤသင်ခန်းစာတွင် stdio သယ်ယူပို့ဆောင်မှုကို အသုံးပြု၍ MCP ဆာဗာများ တည်ဆောက်ပုံနှင့် အသုံးပြုပုံကို လေ့လာမည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤသင်ခန်းစာပြီးဆုံးသောအခါ သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်-

- stdio သယ်ယူပို့ဆောင်မှုကို အသုံးပြု၍ MCP ဆာဗာတစ်ခု တည်ဆောက်ခြင်း။
- Inspector ကို အသုံးပြု၍ MCP ဆာဗာတစ်ခုကို အမှားရှာဖွေခြင်း။
- Visual Studio Code ကို အသုံးပြု၍ MCP ဆာဗာတစ်ခုကို အသုံးပြုခြင်း။
- client က စီမံသည့် ဒေသတွင်းလုပ်ငန်းစဉ်အတွက် stdio ကို၊ hosting လုပ်ထားသော ဆာဗာအတွက် HTTP ကို ရွေးချယ်ခြင်း။


## stdio သယ်ယူပို့ဆောင်မှု - အလုပ်လုပ်ပုံ

stdio သယ်ယူပို့ဆောင်မှုသည် MCP သတ်မှတ်ချက်တွင် သတ်မှတ်ထားသော စံသယ်ယူပို့ဆောင်မှုနှစ်မျိုးအနက် တစ်မျိုးဖြစ်သည်
`2026-07-28`. ၎င်းအလုပ်လုပ်ပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်-

- **ရိုးရှင်းသော ဆက်သွယ်မှု**: ဆာဗာသည် standard input မှ JSON-RPC မက်ဆေ့ချ်များကို ဖတ်ယူပြီး (`stdin`) standard output သို့ မက်ဆေ့ချ်များ ပို့သည် (`stdout`).
- **လုပ်ငန်းစဉ်အခြေပြု**: client သည် MCP ဆာဗာကို subprocess အဖြစ် စတင်ဖွင့်သည်။
- **မက်ဆေ့ချ်ပုံစံ**: မက်ဆေ့ချ်များသည် တစ်ခုချင်းစီသော JSON-RPC တောင်းဆိုချက်များ၊ အသိပေးချက်များ သို့မဟုတ် တုံ့ပြန်ချက်များဖြစ်ပြီး စာကြောင်းအသစ်များဖြင့် ခွဲခြားထားသည်။
- **မှတ်တမ်းရေးသားခြင်း**: ဆာဗာသည် မှတ်တမ်းရေးသားရန်အတွက် UTF-8 စာကြောင်းများကို standard error သို့ (`stderr`) ရေးသားနိုင်သည်။

### အဓိကလိုအပ်ချက်များ:
- မက်ဆေ့ချ်များကို စာကြောင်းအသစ်များဖြင့် ခွဲခြားထားရမည်ဖြစ်ပြီး မက်ဆေ့ချ်အတွင်း စာကြောင်းအသစ်များ ပါဝင်ခြင်းမရှိရပါ
- ဆာဗာသည် အောက်ပါနေရာသို့ မည်သည့်အရာကိုမျှ မရေးသားရပါ `stdout` တရားဝင် MCP မက်ဆေ့ချ်မဟုတ်သည့်အရာ
- client သည် ဆာဗာ၏ အောက်ပါနေရာသို့ မည်သည့်အရာကိုမျှ မရေးသားရပါ `stdin` တရားဝင် MCP မက်ဆေ့ချ်မဟုတ်သည့်အရာ

### TypeScript

ဤ [TypeScript ဥပမာ](#typescript-stdio-server-example) တွင် ခေတ်မီသော
ဝန်ဆောင်မှုပေးသည့် entry ကို အသုံးပြုထားပြီး ယခင် handshake ချိတ်ဆက်မှုကို အသုံးမပြုပါ။

### Python

ဤ [Python လက်တွေ့ခန်း](#step-1-create-a-basic-stdio-server) သည် `MCPServer`
(ဟုခေါ်သောအရာကို ဖန်တီးပြီး `FastMCP` SDK 1.x တွင်)decorator များဖြင့် tool များကို မှတ်ပုံတင်ကာ
stdio သယ်ယူပို့ဆောင်မှုကို စတင်သည် `server.run(transport="stdio")`.

### .NET

ဤအပိုင်းသည် သယ်ယူပို့ဆောင်မှုကို ပြင်ဆင်သတ်မှတ်ထားသည်။ အောက်ပါ ဥပမာအပြည့်အစုံတွင်လည်း
class ကို `Tools` သတ်မှတ်ထားသည်။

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

ယခင် HTTP+SSE သယ်ယူပို့ဆောင်မှုကို အသုံးပြုသည့် ဆာဗာများနှင့် မတူဘဲ stdio ဆာဗာများသည်-

- ဝဘ်ဆာဗာ ပြင်ဆင်မှု သို့မဟုတ် HTTP endpoint များ မလိုအပ်ပါ
- client က subprocess များအဖြစ် စတင်ဖွင့်ပေးသည်
- stdin/stdout stream များမှတစ်ဆင့် ဆက်သွယ်သည်
- အကောင်အထည်ဖော်ရန်နှင့် အမှားရှာဖွေရန် ပိုမိုရိုးရှင်းသည်

## လက်တွေ့လုပ်ဆောင်ချက်: stdio ဆာဗာတစ်ခု ဖန်တီးခြင်း

ကျွန်ုပ်တို့၏ ဆာဗာကို ဖန်တီးရန် အချက်နှစ်ချက်ကို သတိပြုရမည်-

- client သည် ဆာဗာကို subprocess အဖြစ် စတင်ဖွင့်ပြီး stdin/နှင့် stdout မှတစ်ဆင့် ဆက်သွယ်သောကြောင့် ဝဘ်ဆာဗာ သို့မဟုတ် HTTP endpoint များ မလိုအပ်ပါ။
- stdout ကို JSON-RPC မက်ဆေ့ချ်များအတွက်သာ သတ်မှတ်ထားသောကြောင့် မှတ်တမ်းအားလုံးကို stderr သို့ ပို့ရမည်။

## လက်တွေ့ခန်း: ရိုးရှင်းသော MCP stdio ဆာဗာတစ်ခု ဖန်တီးခြင်း

ဤလက်တွေ့ခန်းတွင် MCP client က ခေါ်ယူအသုံးပြုနိုင်သော tool များပါသည့် ဒေသတွင်း stdio ဆာဗာတစ်ခုကို ဖန်တီးပါ။

### လိုအပ်ချက်များ

- Python 3.10 သို့မဟုတ် နောက်ပိုင်း
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- async ပရိုဂရမ်ရေးသားခြင်းကို အခြေခံနားလည်ထားခြင်း

## ရပ်ဆိုင်းထားသော SSE နည်းလမ်းနှင့် အဓိကကွာခြားချက်များ

ဤနေရာတွင် ရပ်ဆိုင်းထားသောနည်းလမ်းဆိုသည်မှာ ယခင် HTTP+SSE သယ်ယူပို့ဆောင်မှုကို ဆိုလိုပြီး
Streamable HTTP က အသုံးပြုသော SSE တုံ့ပြန်မှုပုံစံကို မဆိုလိုပါ။

**stdio သယ်ယူပို့ဆောင်မှု (လက်ရှိစံနှုန်း):**

- ရိုးရှင်းသော subprocess ပုံစံ - client က ဆာဗာကို child process အဖြစ် စတင်ဖွင့်သည်
- stdin/stdout မှတစ်ဆင့် JSON-RPC မက်ဆေ့ချ်များဖြင့် ဆက်သွယ်ခြင်း
- HTTP ဆာဗာ ပြင်ဆင်ရန် မလိုအပ်ပါ
- ဒေသတွင်းဆာဗာလုပ်ငန်းစဉ်အတွက် network listener မလိုအပ်ပါ
- အမှားရှာဖွေရန်နှင့် ဖွံ့ဖြိုးတိုးတက်ရေးအတွက် ပိုမိုလွယ်ကူသည်

**HTTP+SSE သယ်ယူပို့ဆောင်မှု** (မှစ၍ ရပ်ဆိုင်းထားသည်
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE endpoint များပါဝင်သည့် HTTP ဆာဗာ လိုအပ်သည်
- ဝဘ်ဆာဗာ အခြေခံအဆောက်အအုံဖြင့် ပိုမိုရှုပ်ထွေးသော ပြင်ဆင်မှုလိုအပ်သည်
- HTTP endpoint များအတွက် ထပ်ဆောင်းလုံခြုံရေးစဉ်းစားချက်များ လိုအပ်သည်
- ဝဘ်အခြေပြုအခြေအနေများအတွက် ယခုအခါ Streamable HTTP ဖြင့် အစားထိုးထားသည်

### stdio သယ်ယူပို့ဆောင်မှုဖြင့် ဆာဗာတစ်ခု ဖန်တီးခြင်း

stdio ဆာဗာကို ဖန်တီးရန် ကျွန်ုပ်တို့သည် အောက်ပါတို့ကို လုပ်ဆောင်ရမည်-

1. **လိုအပ်သော library များကို import လုပ်ပါ** - MCP ဆာဗာအစိတ်အပိုင်းများနှင့် stdio သယ်ယူပို့ဆောင်မှုကို လိုအပ်သည်
2. **ဆာဗာ instance တစ်ခု ဖန်တီးပါ** - ဆာဗာ၏ စွမ်းဆောင်ရည်များကို သတ်မှတ်ပါ
3. **tool များကို သတ်မှတ်ပါ** - ဖော်ပြပေးလိုသော လုပ်ဆောင်ချက်များကို ထည့်ပါ
4. **သယ်ယူပို့ဆောင်မှုကို စီစဉ်ပါ** - stdio ဆက်သွယ်မှုကို ပြင်ဆင်သတ်မှတ်ပါ
5. **ဆာဗာကို လုပ်ဆောင်ပါ** - ဆာဗာကို စတင်ပြီး မက်ဆေ့ချ်များကို ကိုင်တွယ်ပါ

အဆင့်ဆင့် တည်ဆောက်ကြည့်ကြစို့-

### အဆင့် ၁: အခြေခံ stdio ဆာဗာတစ်ခု ဖန်တီးခြင်း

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

### အဆင့် ၂: နောက်ထပ် tool များ ထည့်ခြင်း

ဤ function များကို `server.py` မတိုင်မီ `if __name__ == "__main__"`
အပိုင်းထဲသို့ ထည့်ပါ။ မဟုတ်ပါက မှတ်ပုံမတင်မီ ဆာဗာ စတင်သွားမည်။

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

### အဆင့် ၃: ဆာဗာကို လုပ်ဆောင်ခြင်း

ကုဒ်ကို `server.py` အဖြစ် သိမ်းဆည်းပြီး command line မှ လုပ်ဆောင်ပါ-

```bash
python server.py
```

ဆာဗာသည် စတင်ပြီး stdin မှ input ကို စောင့်နေမည်။ ၎င်းသည် stdio သယ်ယူပို့ဆောင်မှုမှတစ်ဆင့် JSON-RPC မက်ဆေ့ချ်များကို အသုံးပြု၍ ဆက်သွယ်သည်။

### အဆင့် ၄: Inspector ဖြင့် စမ်းသပ်ခြင်း

MCP Inspector ကို အသုံးပြု၍ သင့်ဆာဗာကို စမ်းသပ်နိုင်သည်-

1. Inspector ကို စတင်ပါ: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. ကို ရွေးပါ **ခေတ်မီသော** protocol ကာလကို ရွေးပြီး သင့်ဆာဗာနှင့် ချိတ်ဆက်ပါ
3. သင်ဖန်တီးထားသော tool များကို စမ်းသပ်ပါ

## သင့် stdio ဆာဗာကို အမှားရှာဖွေခြင်း

### MCP Inspector ကို အသုံးပြုခြင်း

MCP Inspector သည် MCP ဆာဗာများကို အမှားရှာဖွေစမ်းသပ်ရာတွင် အသုံးဝင်သော ကိရိယာတစ်ခုဖြစ်သည်။ သင့် stdio ဆာဗာနှင့်အတူ အသုံးပြုပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်-

1. **Inspector ကို လုပ်ဆောင်ပါ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ခေတ်မီ protocol မုဒ်ကို ရွေးပြီး ချိတ်ဆက်ပါ**, ထို့နောက် သင့်ဆာဗာကို စမ်းသပ်ပါ-
   - ဆာဗာ၏ စွမ်းဆောင်ရည်များကို ကြည့်ရှုပါ
   - ကွဲပြားသော parameter များဖြင့် tool များကို စမ်းသပ်ပါ
   - JSON-RPC မက်ဆေ့ချ်များကို စောင့်ကြည့်ပါ
   - ချိတ်ဆက်မှုပြဿနာများကို အမှားရှာဖွေပါ

သင်၏ npm registry တွင် Inspector 2.18.0 မရရှိပါက
[CLI မှ source တည်ဆောက်သည့် အခြားနည်းလမ်းကို ကြည့်ပါ](../13-mcp-inspector/README.md#installation).

### VS Code ကို အသုံးပြုခြင်း

Inspector သည် ၎င်း၏ကိုယ်ပိုင်ဆာဗာလုပ်ငန်းစဉ်ကို စတင်ဖွင့်သည်။ သီးခြား VS Code debug launch
တစ်ခုသည် အခြားလုပ်ငန်းစဉ်ကို စတင်သည့်အတွက် ၎င်း၏ breakpoint များက Inspector ၏
ဆာဗာကို စောင့်ကြည့်နိုင်မည်မဟုတ်ပါ။ stderr မှတ်တမ်းများကို အသုံးပြုပါ သို့မဟုတ်
client က စတင်ဖွင့်သည့်လုပ်ငန်းစဉ်တွင် debugger ချိတ်ဆက်ပါ။

### အမှားရှာဖွေရာတွင် အသုံးဝင်သော အကြံပြုချက်များ

- အသုံးပြုပါ `stderr` မှတ်တမ်းရေးရန် - `stdout` MCP မက်ဆေ့ချ်များအတွက် သတ်မှတ်ထားသောကြောင့် ၎င်းထံ မည်သည့်အရာမျှ မရေးပါနှင့်
- JSON-RPC မက်ဆေ့ချ်အားလုံးကို စာကြောင်းအသစ်ဖြင့် ခွဲခြားထားကြောင်း သေချာပါစေ
- ရှုပ်ထွေးသော လုပ်ဆောင်ချက်များ မထည့်မီ ရိုးရှင်းသော tool များဖြင့် အရင်စမ်းသပ်ပါ
- မက်ဆေ့ချ်ပုံစံများကို အတည်ပြုရန် Inspector ကို အသုံးပြုပါ

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## သင့် stdio ဆာဗာကို Claude Desktop နှင့် ချိတ်ဆက်ပါ

MCP stdio ဆာဗာကို တည်ဆောက်ပြီးသည်နှင့်၊ ၎င်း၏ MCP client က ဆာဗာ၏ protocol ဗားရှင်းကို ပံ့ပိုးပါက
သီးခြား host တစ်ခုအဖြစ် Claude Desktop နှင့် ချိတ်ဆက်နိုင်သည်။
Copilot ပါဝင်သော VS Code အတွက်
[VS Code သင်ခန်းစာ](../04-vscode/README.md) ကို လိုက်နာပါ။

### ပြင်ဆင်သတ်မှတ်ခြင်း

1. **MCP ဆာဗာ entry တစ်ခုကို ထည့်ပါ** ထဲသို့ `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) သို့မဟုတ် `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)။ မရှိပါက ဖိုင်ကို ဖန်တီးပြီး ရှိပြီးသား entry များကို မပြောင်းလဲဘဲ ထားပါ။
   ဥပမာရှိ လမ်းကြောင်းကို သင့်ဆာဗာ၏ absolute path ဖြင့် အစားထိုးပါ-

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

   ကို သတ်မှတ်ပါ `command` ဆာဗာကို ထည့်သွင်းထားသည့် ပတ်ဝန်းကျင်ရှိ Python executable အဖြစ်
   ။ Windows လမ်းကြောင်းများတွင် backslash များကို escape လုပ်ပါ
   အဖြစ် `\\` JSON ထဲတွင်။

2. **Claude ကို ပြန်စတင်ပါ**: ဆာဗာဖွဲ့စည်းမှုအသစ်ကို တင်ရန် Claude ကို ပိတ်ပြီး ပြန်ဖွင့်ပါ။

3. **ချိတ်ဆက်မှုကို စမ်းသပ်ပါ**: Claude နှင့် စကားစမြည်ပြောပြီး သင့်ဆာဗာ၏ tool များကို အသုံးပြုကြည့်ပါ-
   - "greeting tool ကို အသုံးပြုပြီး ကျွန်ုပ်ကို နှုတ်ဆက်ပေးနိုင်မလား။"
   - "၁၅ နှင့် ၂၇ ကို ပေါင်းတွက်ပါ"
   - "ဆာဗာအချက်အလက်က ဘာလဲ။"

### TypeScript stdio ဆာဗာ ဥပမာ

repository ထဲတွင် ပါဝင်သော [TypeScript ဖြေရှင်းချက်](solution/typescript/README.md) သည် ဤ tool လေးခုကို အကောင်အထည်ဖော်ထားသည်။ ၎င်း၏ entry point အပြည့်အစုံမှာ-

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

### .NET stdio ဆာဗာ ဥပမာ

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

## အနှစ်ချုပ်

ဤမွမ်းမံထားသော သင်ခန်းစာတွင် သင်သည် အောက်ပါတို့ကို လေ့လာခဲ့သည်-

- လက်ရှိ **stdio သယ်ယူပို့ဆောင်မှုကို အသုံးပြု၍ ဒေသတွင်း MCP ဆာဗာများ တည်ဆောက်ခြင်း**
- ရပ်ဆိုင်းထားသော HTTP+SSE သယ်ယူပို့ဆောင်မှုကို stdio နှင့် Streamable HTTP တို့မှ ခွဲခြားသိမြင်ခြင်း
- MCP client များက ခေါ်ယူအသုံးပြုနိုင်သည့် tool များ ဖန်တီးခြင်း
- MCP Inspector ကို အသုံးပြု၍ သင့်ဆာဗာကို အမှားရှာဖွေခြင်း
- သင့် stdio ဆာဗာကို VS Code နှင့် Claude တို့နှင့် ပေါင်းစည်းခြင်း

ဒေသတွင်း child process အတွက် HTTP listener ဖွင့်ရန်မလိုစေဘဲ stdio က ဖြေရှင်းပေးသည်။ သို့သော် ၎င်းသည်
ခွင့်ပြုချက်စစ်ဆေးခြင်း၊ လုံခြုံသော tool ဒီဇိုင်း သို့မဟုတ် အဝေးမှ deployment များအတွက်
ခေတ်မီ HTTP သယ်ယူပို့ဆောင်မှုတို့ကို အစားမထိုးပါ။


## လက်တွေ့လုပ်ဆောင်ချက်: သင့် stdio ဆာဗာကို စမ်းသပ်ခြင်း

stdio ဆာဗာကို တည်ဆောက်ပြီးပြီဖြစ်သောကြောင့် မှန်ကန်စွာ အလုပ်လုပ်ကြောင်း သေချာစေရန် စမ်းသပ်ကြည့်ကြစို့။

### လိုအပ်ချက်များ

1. Inspector 2.18.0 အတွက် Node.js နှင့် npm ကို အသုံးပြုနိုင်ရမည်။
2. သင့်ဆာဗာကုဒ်ကို အောက်ပါအမည်ဖြင့် သိမ်းဆည်းပါ `server.py`.

### Inspector ဖြင့် စမ်းသပ်ခြင်း

1. **သင့်ဆာဗာနှင့်အတူ Inspector ကို စတင်ပါ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **ဝဘ်အင်တာဖေ့စ်ကို ဖွင့်ပါ**, ခေတ်မီ protocol မုဒ်ကို ရွေးပြီး ချိတ်ဆက်ပါ။

3. **tool များကို စမ်းသပ်ပါ**: 
   - စမ်းကြည့်ပါ `get_greeting` မတူညီသောအမည်များဖြင့် tool
   - စမ်းသပ်ပါ `calculate_sum` မတူညီသော ကိန်းဂဏန်းများဖြင့် tool
   - ခေါ်ပါ `get_server_info` ဆာဗာ metadata ကို ကြည့်ရန် tool

4. **ဆက်သွယ်မှုကို စောင့်ကြည့်ပါ**: Inspector သည် client နှင့် ဆာဗာကြား ဖလှယ်နေသော JSON-RPC မက်ဆေ့ချ်များကို ပြသပေးသည်။

### သင်မြင်ရမည့်အရာများ

သင့်ဆာဗာ မှန်ကန်စွာ စတင်သောအခါ အောက်ပါတို့ကို မြင်ရမည်-
- Inspector တွင် ဖော်ပြထားသော ဆာဗာစွမ်းဆောင်ရည်များ
- စမ်းသပ်ရန် အသင့်ရှိသော tool များ
- အောင်မြင်စွာ ဖလှယ်ထားသော JSON-RPC မက်ဆေ့ချ်များ
- အင်တာဖေ့စ်တွင် ပြသထားသော tool တုံ့ပြန်ချက်များ

### အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ

**ဆာဗာ စတင်မရခြင်း:**
- လိုအပ်သော dependency များအားလုံး ထည့်သွင်းထားကြောင်း စစ်ဆေးပါ: `pip install "mcp[cli]>=2.3.0,<3"`
- Python syntax နှင့် indentation ကို စစ်ဆေးပါ
- console ထဲတွင် အမှားမက်ဆေ့ချ်များ ရှိမရှိ ကြည့်ပါ

**tool များ မပေါ်လာခြင်း:**
- သေချာပါစေ `@server.tool()` decorator များ ပါရှိကြောင်း
- tool function များကို `main()`
- မတိုင်မီ သတ်မှတ်ထားကြောင်း စစ်ဆေးပါ

**ဆက်သွယ်မှုပြဿနာများ:**
- ဆာဗာသည် stdio သယ်ယူပို့ဆောင်မှုကို မှန်ကန်စွာ အသုံးပြုနေကြောင်း သေချာပါစေ
- အခြားလုပ်ငန်းစဉ်များက အနှောင့်အယှက်မဖြစ်စေကြောင်း စစ်ဆေးပါ
- Inspector command syntax ကို အတည်ပြုပါ

## တာဝန်

သင့်ဆာဗာတွင် ဒေသတွင်း tool တစ်ခု ထည့်ပြီး input အမျိုးမျိုးဖြင့် စမ်းသပ်ပါ။ အကယ်၍
ပြင်ပ API တစ်ခုကို ခေါ်ရန် ရွေးချယ်ပါက အရေးကြီးသောဒေတာများ ပေးပို့ခြင်းကို ရှောင်ကြဉ်ပြီး ၎င်း၏
တုံ့ပြန်ချက်ကို ယုံကြည်စိတ်ချ၍မရသော အချက်အလက်အဖြစ် သဘောထားပါ။
## ဖြေရှင်းချက်

[ဖြေရှင်းချက်](./solution/README.md) အလုပ်လုပ်သော ကုဒ်ပါဝင်သည့် ဖြစ်နိုင်သော ဖြေရှင်းချက်တစ်ခုမှာ ဤသို့ဖြစ်သည်။

## အဓိက မှတ်သားစရာများ

ဤအခန်းမှ အဓိက မှတ်သားစရာများမှာ အောက်ပါအတိုင်းဖြစ်သည်-

- ဒေသတွင်း MCP ဆာဗာများအတွက် stdio သယ်ယူပို့ဆောင်မှုသည် အကြံပြုထားသော နည်းလမ်းဖြစ်သည်။
- stdio သယ်ယူပို့ဆောင်မှုသည် standard input နှင့် output stream များကို အသုံးပြု၍ MCP ဆာဗာများနှင့် client များကြား ချောမွေ့စွာ ဆက်သွယ်နိုင်စေသည်။
- stdio ဆာဗာများကို တိုက်ရိုက်အသုံးပြုရန် Inspector နှင့် Visual Studio Code နှစ်မျိုးစလုံးကို သုံးနိုင်သဖြင့် အမှားရှာဖွေခြင်းနှင့် ပေါင်းစည်းခြင်းတို့မှာ ရိုးရှင်းသည်။

## သင်နားလည်ထားမှုကို စစ်ဆေးပါ

stdio ဆာဗာသည် ရောဂါရှာဖွေရေးမှတ်တမ်းများကို မည်သည့်နေရာတွင် ရေးသားသင့်သနည်း။ stderr ကို အသုံးပြုပါ။ stdout သည်
client ထံပေးပို့သော MCP မက်ဆေ့ချ်များကို သယ်ဆောင်သည်။

## နမူနာများ 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python) 

## နောက်တစ်ဆင့်

stdio သယ်ယူပို့ဆောင်မှုဖြင့် MCP ဆာဗာများ တည်ဆောက်ပုံကို လေ့လာပြီးပြီဖြစ်သောကြောင့် ပိုမိုအဆင့်မြင့်သော အကြောင်းအရာများကို ဆက်လက်လေ့လာနိုင်ပါသည်-

- **နောက်တစ်ခု**: [MCP ဖြင့် HTTP Streaming (Streamable HTTP)](../06-http-streaming/README.md) - အဝေးမှဆာဗာများအတွက် ပံ့ပိုးထားသော အခြားသယ်ယူပို့ဆောင်မှုနည်းလမ်းအကြောင်း လေ့လာပါ
- **အဆင့်မြင့်**: [MCP လုံခြုံရေးအတွက် အကောင်းဆုံးကျင့်ထုံးများ](../../02-Security/README.md) - သင့် MCP ဆာဗာများတွင် လုံခြုံရေးကို အကောင်အထည်ဖော်ပါ
- **ထုတ်လုပ်ရေး**: [Deployment နည်းဗျူဟာများ](../09-deployment/README.md) - သင့်ဆာဗာများကို ထုတ်လုပ်ရေးပတ်ဝန်းကျင်တွင် အသုံးချပါ

## ထပ်ဆောင်းရင်းမြစ်များ

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - လက်ရှိသတ်မှတ်ချက်
- [MCP SDK စာရွက်စာတမ်းများ](https://github.com/modelcontextprotocol) - ဘာသာစကားအားလုံးအတွက် SDK ကိုးကားချက်များ
- [အသိုင်းအဝိုင်း ဥပမာများ](../../06-CommunityContributions/README.md) - အသိုင်းအဝိုင်းမှ နောက်ထပ်ဆာဗာ ဥပမာများ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->