# သီးခြားအသုံးပြုနိုင်သော MCP client နမူနာများ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤသီးခြားနမူနာများသည် [client သင်ခန်းစာ](./README.md).
client တစ်ခုက server ကို ရှာဖွေပြီး ၎င်း၏ tools များကို ခေါ်ယူပုံကို ကြည့်ရန် ဘာသာစကားတစ်ခုကို ရွေးပါ။
နမူနာအားလုံးတွင် လုပ်ဆောင်ချက်များ တူညီသည်မဟုတ်ပါ။

## သင်လေ့လာရမည့်အရာများ

အသုံးပြုထားသော transport ကို သတ်မှတ်ပါ၊ client ကို စတင်ပါ၊ ၎င်း၏ tool ရလဒ်များကို စစ်ဆေးပါ။

## လိုအပ်ချက်များ

ပြီးမြောက်အောင်လုပ်ပါ [ပထမ server](../01-first-server/README.md) နှင့်
[ပထမ client](./README.md) သင်ခန်းစာများ။ ဘာသာစကား runtime နှင့်
သင်ရွေးချယ်ထားသော နမူနာအတွက် ဖော်ပြထားသည့် dependencies များကို ထည့်သွင်းပါ။ Java သည် စတင်လည်ပတ်နေပြီးသား
server သို့ ချိတ်ဆက်သည်။ အခြားနမူနာများက ၎င်းတို့၏ server ကို standard input နှင့်
output (stdio).

## ရရှိနိုင်သော client များ

### 1. Java Client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **ပစ်မှတ် Server**: `http://127.0.0.1:8080/mcp`
- **လုပ်ဆောင်ချက်များ**:
  - ခေတ်မီသော ရှာဖွေတွေ့ရှိမှုနှင့် server စွမ်းရည်များ
  - Tool စာရင်းပြုစုခြင်း
  - ဂဏန်းတွက်စက် လုပ်ဆောင်ချက်များ (ပေါင်းခြင်း၊ နုတ်ခြင်း၊ မြှောက်ခြင်း၊ စားခြင်း၊ အကူအညီ)
  - Tool ရလဒ်များကို ပြသသည်

**လုပ်ဆောင်ရန်:**

ဖိုင်တွင် ကြေညာထားပြီး `SDKClient` တရားဝင် modern Java SDK 2.2.0 ကို အသုံးပြုထားသည်။
Java ပထမ server ကို စတင်ပါ၊ ထို့နောက် ဤလမ်းညွှန်မှ Java 25
နှင့် Maven 3.9.16 ကို အသုံးပြုပြီး ဤသီးခြားမိတ္တူကို compile လုပ်ပါ။ ဤ PowerShell နမူနာသည် ယာယီ
output လမ်းညွှန်ကို အသုံးပြုပြီး solution source ကို အစားမထိုးပါ။

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

ပြီးသွားသောအခါ ထိုယာယီလမ်းညွှန်ကိုသာ ဖယ်ရှားပါ။
output တွင် ရရှိနိုင်သော tools များနှင့် ဂဏန်းတွက်စက်
လုပ်ဆောင်ချက်များ၊ အကူအညီ tool တို့၏ ရလဒ်များ ပါဝင်သည်။

### 2. C# Client (`client_example_csharp.cs`)

- **Transport**: Stdio (စံထည့်သွင်းမှု/စံထုတ်လွှတ်မှု)
- **ပစ်မှတ် Server**: compile လုပ်ထားသော .NET ပထမ server ကို `dotnet`
- **လုပ်ဆောင်ချက်များ**:
  - stdio transport မှတစ်ဆင့် server ကို အလိုအလျောက် စတင်ခြင်း
  - Tool စာရင်းပြုစုခြင်း
  - C# `add` tool (C# SDK သည် method ကို ထုတ်ပြန်ပေးသည် `Add` အဖြစ် `add`)
  - မှ စာသားရလဒ်ကို ထုတ်ယူခြင်း `CallToolResult`

**လုပ်ဆောင်ရန်:** .NET SDK 10.0.404 ကို အသုံးပြုပါ။ ဤလမ်းညွှန်မှ server ကို build လုပ်ပြီး
ထို့နောက် နမူနာ၏ ဘေးတွင် console project တစ်ခု ဖန်တီးပါ။

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Tool စာရင်းနှင့် `Add 5 + 3 = Sum 8` တို့သည် output တွင် ပေါ်လာမည်။
အသစ်တစ်ခုကို ရွေးပါ `csharp-example` ရှိပြီးသားဖိုင်များကို မဖျက်မိစေရန် လမ်းညွှန်။

### 3. TypeScript Client (`client_example_typescript.ts`)

- **Transport**: Stdio (စံထည့်သွင်းမှု/စံထုတ်လွှတ်မှု)
- **ပစ်မှတ် Server**: မှ TypeScript server `01-first-server/solution/typescript`
- **လုပ်ဆောင်ချက်များ**:
  - Tool စာရင်းပြုစုခြင်းနှင့် `add` tool
  - Resource template များကို စာရင်းပြုစုခြင်းနှင့် ဖတ်ရှုခြင်း `greeting://World`
  - Prompt စာရင်းပြုစုခြင်းနှင့် `review-code` prompt
  - လုပ်ငန်းစဉ် ပြီးဆုံးစေရန် connection ကို ပိတ်သည်

**လုပ်ဆောင်ရန်:** Node.js 26.14.0 ဖြင့် အသုံးပြုရန်၊ client သည် server ကို
`node build/index.js`ဖြင့် စတင်သောကြောင့် ပထမ server TypeScript project မှ ၎င်းကို လုပ်ဆောင်ပါ။
ကူးယူမီ `src/client_example_typescript.ts` မရှိကြောင်း စစ်ဆေးပါ။

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Output တွင် `Add 5 + 3 = 8`နှင့် နှုတ်ဆက်စကား resource တစ်ခု၊ review prompt တစ်ခု ပါဝင်သည်။
ကူးယူထားသောဖိုင်သည် ပထမ server project ၏ `src` လမ်းညွှန်ထဲတွင် ရှိနေမည်။

### 4. Python Client (`client_example_python.py`)

- **Transport**: Stdio (စံထည့်သွင်းမှု/စံထုတ်လွှတ်မှု)  
- **ပစ်မှတ် Server**: မှ Python server `01-first-server/solution/python`
- **လုပ်ဆောင်ချက်များ**:
  - Async/လုပ်ဆောင်ချက်များအတွက် await ပုံစံ
  - Tool ရှာဖွေတွေ့ရှိမှုနှင့် `add` နှင့် `subtract` tools
  - Resource template များကို စာရင်းပြုစုခြင်းနှင့် ဖတ်ရှုခြင်း `greeting://World`

**လုပ်ဆောင်ရန်:** ဤလမ်းညွှန်မှ CPython 3.13.17 နှင့် virtual environment ကို အသုံးပြုပြီး
MCP Python SDK ကို ထည့်သွင်းပါ။
[Python ပထမ server လမ်းညွှန်](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Output တွင် tools များ၊ ပေါင်းခြင်းနှင့် နုတ်ခြင်းရလဒ်များ၊ နှုတ်ဆက်စကားတစ်ခု ပါဝင်သည်။
ဖွဲ့စည်းတည်ဆောက်ထားသော ရလဒ်များ၏ တိကျသည့် ကိုယ်စားပြုပုံသည် SDK ပေါ်မူတည်သည်။

## အကောင်အထည်ဖော်မှုများအကြား အဓိကကွာခြားချက်များ

| ဘာသာစကား | Transport | Server စတင်ခြင်း | လုပ်ဆောင်မှုပုံစံ | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | ပြင်ပမှ | Synchronous | Java MCP SDK |
| C# | Stdio | အလိုအလျောက် | Async/await | .NET MCP SDK |
| TypeScript | Stdio | အလိုအလျောက် | Async/await | Node MCP SDK |
| Python | Stdio | အလိုအလျောက် | AsyncIO | Python MCP SDK |

## သင်နားလည်မှုကို စစ်ဆေးပါ

မည်သည့်နမူနာတွင် server ကို သီးခြားစတင်ရန် လိုအပ်သနည်း။ Java client ဖြစ်သည်။ stdio
client များက ၎င်းတို့၏ server များကို စတင်သည်။

## အနှစ်ချုပ်

ဤ client များသည် HTTP သို့မဟုတ် stdio ကို အသုံးပြု၍ ရှာဖွေတွေ့ရှိမှုနှင့် tool ခေါ်ယူမှုများကို ပြသသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [LLM client သင်ခန်းစာ](../03-llm-client/README.md).

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

1. **Connection ငြင်းပယ်ခံရသည်**: Java အတွက် server နှင့် endpoint ကို စစ်ဆေးပါ။
2. **Module ကို ရှာမတွေ့ပါ**: သင့်ဘာသာစကားအတွက် လိုအပ်သော MCP SDK ကို ထည့်သွင်းပါ
3. **ခွင့်ပြုချက်မရှိပါ**: stdio transport အတွက် ဖိုင်ခွင့်ပြုချက်များကို စစ်ဆေးပါ
4. **Tool ကို ရှာမတွေ့ပါ**: server သည် မျှော်မှန်းထားသော tools များကို အကောင်အထည်ဖော်ထားကြောင်း စစ်ဆေးပါ

### အမှားရှာဖွေခြင်း အကြံပြုချက်များ

1. **အသေးစိတ် logging ကို ဖွင့်ပါ** သင့် MCP SDK တွင်
2. **server log များကို စစ်ဆေးပါ** အမှားသတင်းများ ရှိမရှိ
3. **Tool အမည်များနှင့် signatures များသည်** client နှင့် server အကြား ကိုက်ညီမှုရှိကြောင်း စစ်ဆေးပါ
4. **MCP Inspector ဖြင့် စမ်းသပ်ပါ** server လုပ်ဆောင်နိုင်မှုကို အတည်ပြုရန် ဦးစွာ

## ဆက်စပ်စာရွက်စာတမ်းများ

- [အဓိက Client သင်ခန်းစာ](./README.md)
- [MCP Server နမူနာများ](../01-first-server/README.md)
- [LLM ပေါင်းစပ်အသုံးပြုမှုနှင့် MCP](../03-llm-client/README.md)
- [တရားဝင် MCP စာရွက်စာတမ်းများ](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->