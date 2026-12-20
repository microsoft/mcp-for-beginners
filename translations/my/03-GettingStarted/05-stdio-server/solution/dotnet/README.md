# MCP stdio ဆာဗာ - .NET ဖြေရှင်းချက်

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) နှင့် တရားဝင် C# SDK 2.4.1 ကို အသုံးပြုထားသည်။

## ခြုံငုံသုံးသပ်ချက်

ဤဖြေရှင်းချက်သည် HTTP listener တစ်ခုကို ဖွင့်မည့်အစား standard input နှင့် output မှတစ်ဆင့် ဆက်သွယ်သည်။ SDK သည် ရှာဖွေမှု၊ တောင်းဆိုမှုတစ်ခုချင်းစီအတွက် version နှင့် capability metadata များ၊ ထို့ပြင် `resultType` fields များကို အကောင်အထည်ဖော်ပေးသည်။

## သင်ယူရမည့်အရာများ

stdio ဆာဗာတစ်ခုကို စတင်ပြီး ၎င်း၏ tool လေးခုကို စစ်ဆေးပါ။

## လိုအပ်ချက်များ

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0 အတွက်
- .NET dependency injection ၏ အခြေခံနားလည်မှု
- ပြန်လည်လေ့လာရန် [stdio သင်ခန်းစာ](../../README.md).

## စနစ်ထည့်သွင်းရန် လမ်းညွှန်ချက်များ

ဤလမ်းညွှန်ထဲမှ အောက်ပါ command များကို လုပ်ဆောင်ပါ။

### အဆင့် ၁: Dependencies များကို ပြန်လည်ရယူရန်

```bash
dotnet restore
```

### အဆင့် ၂: Project ကို build လုပ်ရန်

```bash
dotnet build
```

## ဆာဗာကို လုပ်ဆောင်ခြင်း

stdio ဆာဗာသည် ယခင် HTTP အခြေပြု ဆာဗာနှင့် မတူဘဲ လုပ်ဆောင်သည်။ Web ဆာဗာတစ်ခုကို စတင်မည့်အစား stdin/နှင့် stdout မှတစ်ဆင့် ဆက်သွယ်သည်။

```bash
dotnet run
```

**အရေးကြီးသည်**: ဆာဗာသည် ရပ်တန့်နေသကဲ့သို့ မြင်ရမည် — ဤသည် ပုံမှန်ဖြစ်သည်! stdin မှ JSON-RPC message များကို စောင့်နေခြင်းဖြစ်သည်။
ဆာဗာသည် ပေးထားသော အမည်များနှင့် နံပါတ်များကို stderr သို့ မှတ်တမ်းတင်သည်။ အထိခိုက်မခံသော အချက်အလက်မပါသည့်
ဥပမာများကို အသုံးပြုပြီး မှတ်တမ်းများကို မျှဝေမီ စစ်ဆေးပါ။

## ဆာဗာကို စမ်းသပ်ခြင်း

အလိုအလျောက် စစ်ဆေးမှုများအတွက် [.NET စမ်းသပ်မှု လမ်းညွှန်ချက်များ](../../../tests/dotnet/README.md) ကို repository အပြည့်အစုံ clone လုပ်ထားသည့်နေရာမှ လိုက်နာပါ။ ၎င်းတို့သည် protocol version ကို သတ်မှတ်ထားပြီး `2026-07-28` ရှာဖွေမှုနှင့် tool လေးခုလုံးကို စမ်းသပ်သည်။

### နည်းလမ်း ၁: MCP Inspector ကို အသုံးပြုခြင်း (အကြံပြုထားသည်)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

ဤနည်းဖြင့် အောက်ပါအရာများကို လုပ်ဆောင်နိုင်သည်-
1. သင့်ဆာဗာကို subprocess အဖြစ် စတင်ခြင်း
2. စမ်းသပ်ရန်အတွက် web interface တစ်ခု ဖွင့်ခြင်း
3. ဆာဗာ tool အားလုံးကို အပြန်အလှန် စမ်းသပ်နိုင်ခြင်း

### နည်းလမ်း ၂: Command line ကို တိုက်ရိုက်စမ်းသပ်ခြင်း

အပြန်အလှန်အသုံးပြုနိုင်သည့် UI ကို မဖွင့်ဘဲ tool များကို စာရင်းပြုစုရန်-

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

သင့် npm registry တွင် သတ်မှတ်ထားသော Inspector release မရှိပါက
[.NET စမ်းသပ်မှု လမ်းညွှန်ချက်များ](../../../tests/dotnet/README.md) က ၎င်းကို
source မှ build လုပ်ပုံကို ရှင်းပြထားသည်။ `--protocol-era modern` CLI ၏ အမွေအနှစ်ဖြစ်သော
မူလသတ်မှတ်ချက်ကို ရှောင်ရှားရန် အသုံးပြုပါ။

### ရရှိနိုင်သော tool များ

ဆာဗာတွင် အောက်ပါ tool များ ပါဝင်သည်-

- **add_numbers(a, b)**: ကိန်းဂဏန်းနှစ်ခုကို ပေါင်းခြင်း
- **multiply_numbers(a, b)**: ကိန်းဂဏန်းနှစ်ခုကို မြှောက်ခြင်း
- **get_greeting(name)**: ကိုယ်ပိုင်အမည်ပါ နှုတ်ခွန်းဆက်စကားတစ်ခု ဖန်တီးခြင်း
- **get_server_info()**: ဆာဗာအကြောင်း အချက်အလက် ရယူခြင်း

C# method များကို ခေါ်ဆိုပြီး `AddNumbers`, `MultiplyNumbers`စသည်ဖြင့် ဖြစ်သည်။ MCP C# SDK က ၎င်းတို့ကို snake_caseပုံစံဖြင့် ထုတ်ပြန်ထားသဖြင့် tool များကို ခေါ်သည့်အခါ ဤအမည်များကို အသုံးပြုပါ။

### Claude Desktop ဖြင့် စမ်းသပ်ခြင်း

ဤဆာဗာကို Claude Desktop ဖြင့် အသုံးပြုရန် ဤ configuration ကို သင့် `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

ထဲသို့ ထည့်ပါ။ အရင်ဆုံး build လုပ်ပြီး compile လုပ်ထားသော DLL ၏ absolute path ကို အသုံးပြုပါ၊ အကြောင်းမှာ Claude
Desktop သည် ဤလမ်းညွှန်မှ ဆာဗာကို မစတင်သောကြောင့် ဖြစ်သည်။ ဤနည်းဖြင့် build output ကိုလည်း
stdio protocol stream ထဲသို့ မဝင်စေပါ။

## Project ဖွဲ့စည်းပုံ

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Transport ရွေးချယ်မှု

ဤ console application သည် `Host.CreateApplicationBuilder()` နှင့် `WithStdioServerTransport()`ကို အသုံးပြုသည်။ Network service အတွက် သီးခြားဖြစ်သော [Streamable HTTP နမူနာ](../../../06-http-streaming/solution/dotnet/README.md)ကို အသုံးပြုပါ။ ၎င်းသည် ASP.NET Core နှင့် `app.MapMcp()`.

**အမွေအနှစ်ဆိုင်ရာ မှတ်ချက်:** HTTP+SSE ကို အသုံးပြုခြင်းအား ရပ်ဆိုင်းထားသည်။ Streamable HTTP ကို ဆက်လက်ပံ့ပိုးထားပြီး၊ ၎င်းသည် ရပ်ဆိုင်းထားသော HTTP+SSE နည်းလမ်းနှင့် မတူညီသော transport ဖြစ်သည်။

## ဖွံ့ဖြိုးရေးဆိုင်ရာ လုပ်ဆောင်ချက်များ

- **Dependency Injection**: Service များနှင့် logging အတွက် DI ကို အပြည့်အဝ ပံ့ပိုးသည်
- **ဖွဲ့စည်းပုံကျသော Logging**: stderr သို့ မှန်ကန်စွာ logging လုပ်ပြီး `ILogger<T>`
- **Tool Attributes**: သန့်ရှင်းသော tool သတ်မှတ်ချက်ကို အသုံးပြုပြီး `[McpServerTool]` attributes များဖြင့် သတ်မှတ်သည်
- **Async ပံ့ပိုးမှု**: Tool အားလုံးတွင် async လုပ်ဆောင်မှုများကို ပံ့ပိုးသည်
- **အမှားကိုင်တွယ်မှု**: အမှားကို ချောမွေ့စွာ ကိုင်တွယ်ပြီး logging လုပ်သည်

## ဖွံ့ဖြိုးရေး အကြံပြုချက်များ

- logging အတွက် `ILogger` ကို အသုံးပြုပါ (stdout သို့ တိုက်ရိုက် မရေးပါနှင့်)
- စမ်းသပ်မီ `dotnet build` ဖြင့် build လုပ်ပါ
- မြင်သာစွာ debug လုပ်ရန် Inspector ဖြင့် စမ်းသပ်ပါ
- Logging အားလုံးသည် stderr သို့ သွားသည်- `Program.cs` သည် console logger တွင် `LogToStandardErrorThreshold = LogLevel.Trace` ကို သတ်မှတ်ပေးပြီး ၎င်း၏ မူလပစ်မှတ်မှာ stdout ဖြစ်သည်
- ဆာဗာသည် ချောမွေ့စွာ ပိတ်သိမ်းရန် signal များကို ကိုင်တွယ်ပေးသည်

.NET နှင့် လက်ရှိ MCP
specification ကို အသုံးပြု၍ stdio transport ကို ဤဖြေရှင်းချက်က ပြသထားသည်။

## ပြဿနာဖြေရှင်းခြင်း

Inspector က ဆာဗာကို မစတင်နိုင်ပါက `dotnet build` ပြီးဆုံးကြောင်း စစ်ဆေးပြီး
အထက်တွင် ဖော်ပြထားသော path တွင် compile လုပ်ထားသည့် DLL ရှိကြောင်း စစ်ဆေးပါ။

## သင်နားလည်မှုကို စစ်ဆေးပါ

ဆာဗာမှတ်တမ်းများကို stderr သို့ အဘယ်ကြောင့် ပို့သင့်သနည်း။ Stdout သည် MCP message များကို client သို့ ပို့ဆောင်သည်။

## အနှစ်ချုပ်

ဆာဗာသည် HTTP port တစ်ခုကို မဖွင့်ဘဲ stdio မှတစ်ဆင့် tool ခေါ်ဆိုမှုများကို ကိုင်တွယ်သည်။

## နောက်တစ်ဆင့်

ဆက်လက်၍ [Streamable HTTP ကို လေ့လာပါ။](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->