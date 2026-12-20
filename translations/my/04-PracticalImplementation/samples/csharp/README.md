# C# HTTP မှတစ်ဆင့် calculator

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) နှင့် တရားဝင် C# SDK 2.4.1 ကို အသုံးပြုသည်။

အသုံးပြုရန် [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) နှင့် repository တစ်ခုလုံးကို clone လုပ်ထားပါ။ SDK ဆိုသည်မှာ ဆော့ဖ်ဝဲတည်ဆောက်ရန်အတွက် ကိရိယာများနှင့်
စာကြည့်တိုက်များ ပါဝင်သည့် အစုအဝေးဖြစ်သည်။ အလိုအလျောက်စမ်းသပ်မှုသည်
Module 03 နှင့် helper တစ်ခုကို မျှဝေသုံးထားသောကြောင့် ဤ directory တစ်ခုတည်းကိုသာ ကူးယူခြင်းဖြင့် မလုံလောက်ပါ။

ဤသည် [လက်တွေ့အကောင်အထည်ဖော်မှုသင်ခန်းစာ](../../README.md),
ဖြစ်ပြီး တပ်ဆင်ခြင်းနှင့် ဒေါင်းလုဒ်များအတွက် အချိန်မပါဘဲ ၆၀–၁၂၀ မိနစ်ခန့် ကြာမည်ဟု ခန့်မှန်းထားသည်။ ဦးစွာ
[ပထမ server](../../../03-GettingStarted/01-first-server/README.md) သင်ခန်းစာကို
ပြီးမြောက်အောင်လုပ်ပြီး .NET project တစ်ခုကို မည်သို့ run ရမည်ကို လေ့လာပါ။
calculator ကို HTTP မှတစ်ဆင့် run လုပ်မည်၊ ၎င်း၏ tools များကို ခေါ်သုံးမည်၊ ထို့ပြင်
အဝေးမှ ဝင်ရောက်အသုံးပြုနိုင်ရန် လိုအပ်သော ထပ်ဆောင်းထိန်းချုပ်မှုများကို ရှာဖွေသတ်မှတ်မည်။

standard input/output မှတစ်ဆင့် စတင်ဖွင့်ထားသော server နှင့်မတူဘဲ (`stdio`)ဤဥပမာသည်
ဒေသတွင်းတွင် HTTP မှတစ်ဆင့် နားထောင်လက်ခံသည်။ ကွန်ရက် transport အသုံးပြုခြင်းကြောင့် server ကို အဝေးမှ ဝင်ရောက်အသုံးပြုရန်
အလိုအလျောက် လုံခြုံသွားခြင်း မရှိပါ။

ဤ `src/Calculator` project သည် ယခင် sample ၏ သင်္ချာတွက်ချက်မှု tools များကို ပြန်လည်အသုံးပြုထားပြီး
ထပ်ထည့်ထားသည် `next_five_prime_numbers`။ ၎င်းသည် `ModelContextProtocol.AspNetCore`
HTTP တောင်းဆိုချက်များကို ကိုင်တွယ်ရန် အသုံးပြုသည်။ ၎င်း၏ prime စစ်ဆေးသည့် helper သည် tool အဖြစ် ဖော်ထုတ်ထားခြင်းမဟုတ်ဘဲ private ဖြစ်သည်။ Prime tool သည် အများဆုံး 1,000,000 အထိရှိသော စတင်ကိန်းများကို လက်ခံပြီး၊
ထိုထက်ကြီးသော တန်ဖိုးများကို ပေးလျှင် tool error ပြန်ပေးသည်။ အနုတ်တန်ဖိုးများဖြင့် ရှာဖွေမှုကို 2 မှ စတင်သည်။
တောင်းဆိုမှုတစ်ခုစီတွင် အများဆုံး ကိုယ်စားလှယ်လောင်း 1,000 ခုကိုသာ စစ်ဆေးပြီး၊ လုပ်ဆောင်မှုကိုလည်း ပယ်ဖျက်နိုင်သည်။ ထို့ကြောင့်
အလွန်ကြီးမားသော input များကြောင့် အကန့်အသတ်မရှိ ရှာဖွေနေခြင်း မဖြစ်နိုင်ပါ။
အလွန်ကြီးမားသော input များကြောင့် အကန့်အသတ်မရှိ ရှာဖွေနေခြင်း မဖြစ်နိုင်ပါ။

ဤ [Aspire](https://aspire.dev/get-started/what-is-aspire/) projects များသည်
ဒေသတွင်း server ကို စီမံလည်ပတ်ပေးပြီး dashboard တစ်ခုကိုလည်း ပံ့ပိုးပေးသည်။ Calculator ကို တိုက်ရိုက် run ရန် Aspire မလိုအပ်ပါ။
Calculator ကို တိုက်ရိုက် run ရန် Aspire မလိုအပ်ပါ။

ရှာဖွေတွေ့ရှိမှုလုပ်ဆောင်ချက်က server က ပံ့ပိုးပေးနိုင်သည့်အရာများကို client က သိရှိနိုင်စေသည်။ SDK သည်
ရှာဖွေတွေ့ရှိမှုနှင့် သီးခြားတောင်းဆိုမှုများကို ကိုင်တွယ်ပေးသည်။ တောင်းဆိုမှုတစ်ခုစီတွင် protocol ဆိုင်ရာ အသေးစိတ်အချက်အလက်များနှင့်
လိုအပ်သော HTTP `Mcp-Method`/`Mcp-Name` header များ ပါဝင်သည်။ Header ဆိုသည်မှာ
HTTP တောင်းဆိုချက်တစ်ခုနှင့် တွဲဖက်ပါလာသည့် အချက်အလက်ဖြစ်သည်။ လက်ရှိ protocol တွင်
connection အဆင့် session တစ်ခုကို မတည်ဆောက်ပါ။

## Azure မသုံးဘဲ build လုပ်ပြီး စမ်းသပ်ခြင်း

Repository ၏ root directory မှ စတင်ပါ။

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

စမ်းသပ်မှုများသည် သင်္ချာတွက်ချက်မှုများကို စစ်ဆေးပြီး၊ သင့်စက်တွင်သာ အလုပ်လုပ်သော loopback HTTP မှတစ်ဆင့် တရားဝင် SDK client ကို အသုံးပြုသည်။
၎င်းတို့သည် server ကို ရှာဖွေတွေ့ရှိပြီး tool အားလုံးကို စာရင်းပြုစုကာ ခေါ်သုံးကြပြီး၊ error များနှင့် HTTP header များကို စစ်ဆေးသည်။
ထို့အပြင် client က ရလဒ်တစ်ခုကို ပြန်လည်အသုံးပြုနိုင်ခြင်း ရှိ၊ မရှိကို ဖော်ပြသည့် cache field များကိုလည်း စစ်ဆေးသည်။ Server သည်
resource များ သို့မဟုတ် prompt များကို ဖော်ထုတ်မပေးပါ။
resource များ သို့မဟုတ် prompt များကို ဖော်ထုတ်မပေးပါ။

စမ်းသပ်မှုအစုံသည် `Calculator` ကို တိုက်ရိုက်စတင်ပြီး၊ ထို့နောက် Aspire AppHost ကို စတင်ကာ
၎င်းက သတ်မှတ်ပေးထားသည့် HTTP လိပ်စာမှတစ်ဆင့် စစ်ဆေးမှုများကို ထပ်မံလုပ်ဆောင်သည်။

သယ်ဆောင်ရလွယ်ကူသော SDK ကို အသုံးပြုနေပါက `DOTNET_HOST_PATH` ၎င်း၏ executable ဖိုင်ကို သတ်မှတ်ပေးပြီး၊ `DOTNET_ROOT` ၎င်း၏တပ်ဆင်ထားသော directory ကို သတ်မှတ်ကာ၊ ထို directory ကို လက်ရှိ process ၏ `PATH`ထဲသို့ ရှေ့ဆုံးမှ ထည့်ပါ။ Aspire ၏ child process များသည် `dotnet`; `DOTNET_ROOT` ကိုသာ ခေါ်သုံးကြပြီး ၎င်းတစ်ခုတည်းဖြင့် SDK executable ကို ရွေးချယ်မပေးပါ။ စက်တစ်ခုလုံးအတွက် သတ်မှတ်ချက်များကို မပြောင်းပါနှင့်။ `PATH`.

မျှော်မှန်းထားသော အကျဉ်းချုပ်-

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Aspire မပါဘဲ calculator တစ်ခုတည်းကို run ရန် ဤ directory မှ အောက်ပါ command ကို အသုံးပြုပါ။

```shell
dotnet run --project src/Calculator --launch-profile http
```

မူလလိပ်စာမှာ `http://127.0.0.1:5058/mcp`ဖြစ်သည်။ Server သည် သတ်မှတ်ပြင်ဆင်ထားသော ဒေသတွင်း Host အမည်များနှင့် လိပ်စာများကိုသာ လက်ခံသည်။
header တစ်ခုသည် `Origin` ဘရောက်ဇာတောင်းဆိုချက်တစ်ခုကို စတင်ခဲ့သည့် စာမျက်နှာ၏
scheme၊ host နှင့် port ကို ဖော်ပြပေးသည်။ တောင်းဆိုချက်တစ်ခုတွင်
မပါဝင်နိုင်ပါ။ ပါဝင်လာပါက `Origin`တောင်းဆိုချက်၏ scheme နှင့် လိပ်စာတို့နှင့် ကိုက်ညီရမည်။ ဤသည်မှာ authentication မပါသော ဒေသတွင်း demo ဖြစ်သည်။ အဝေးမှ အသုံးပြုရန် deployment မလုပ်မီ
ခွင့်ပြုချက်စစ်ဆေးခြင်းနှင့်
သင့်လျော်သော origin policy တစ်ခုကို ထည့်သွင်းပါ။
ကို `AllowedHosts` သင်၏ deployment hostname အဖြစ်
သတ်မှတ်ပါ၊ `*`.

စမ်းသပ်နေစဉ် terminal ကို ဖွင့်ထားပြီး server ကို ရပ်ရန် Ctrl+C ကို နှိပ်ပါ။
Port ကို အခြား process တစ်ခုက အသုံးлажနေပါက ထို process ကို ရပ်ပါ သို့မဟုတ် မတူညီသော
loopback port တစ်ခုကို သတ်မှတ်ပြီး၊ client တွင်လည်း ထို port တစ်ခုတည်းကို အသုံးပြုပါ။ Build လုပ်ရာတွင် SDK error ပြပါက
လိုအပ်သော SDK အတွက် `dotnet --list-sdks` ကို စစ်ဆေးပါ။

## Server ကို ဒေသတွင်းတွင် စတင်ခြင်း

1. Terminal တစ်ခုတွင် `04-PracticalImplementation/samples/csharp` directory သို့ သွားပါ။
1. Server ကို စတင်ရန် အောက်ပါ command ကို လုပ်ဆောင်ပါ။

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   ဤ `http` profile သည် HTTPS certificate မလိုအပ်ပါ။ မူလ `https` profile ကို အသုံးပြုလိုပါက .NET development certificate ကို ဦးစွာ ယုံကြည်စိတ်ချရသော certificate အဖြစ် သတ်မှတ်ပါ။ `dotnet dev-certs https --trust`.

1. Terminal တွင် ရိုက်နှိပ်ပြထားသည့် login link ကို အသုံးပြုပြီး Aspire dashboard ကို ဖွင့်ပါ။
   ရှိ **Resources** စာရင်းတွင် `calc-mcp`၏ endpoint URL ကို မှတ်သားပါ။ Port
   သည် သီးခြား server ၏ port နှင့် ကွဲပြားနိုင်သည်။

   ![လည်ပတ်နေသော calculator နှင့် ၎င်း၏ endpoint ကို ပြသထားသည့် Aspire dashboard ၏ screenshot။](../../../../../translated_images/my/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## MCP Inspector ဖြင့် Streamable HTTP ကို စမ်းသပ်ခြင်း

ကို [Node.js 26.14.0](https://nodejs.org/) နှင့်
[source မှ build လုပ်ထားသော Inspector CLI](../../README.md#inspector-cli-setup)ကို အသုံးပြုပါ။
သီးခြား calculator လည်ပတ်နေစဉ် ဒုတိယ PowerShell terminal တစ်ခုကို ဖွင့်ပြီး
`INSPECTOR_CLI` ထိုတပ်ဆင်မှုတွင် ဖော်ပြထားသည့်အတိုင်း သတ်မှတ်ကာ အောက်ပါ command ကို လုပ်ဆောင်ပါ။

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

စာရင်းတွင် tool ငါးခု ပါဝင်ပြီး၊ prime ခေါ်ဆိုမှုက `[11,13,17,19,23]`.
ကို ပြန်ပေးသည်။ Aspire ကို စမ်းသပ်နေပါက `/mcp` အစား
dashboard endpoint အစစ်ကို အသုံးပြုပြီး
ကို နောက်ဆက်တွဲထည့်ပါ။ ချိတ်ဆက်မှု မအောင်မြင်ပါက server လည်ပတ်နေခြင်း ရှိ၊ မရှိနှင့် port ကိုက်ညီမှု ရှိ၊ မရှိ စစ်ဆေးပါ။

## VS Code ရှိ GitHub Copilot Chat ဖြင့် စမ်းသပ်ခြင်း

သီးခြား server လည်ပတ်နေစဉ် VS Code တွင် Copilot harness ကို ရွေးချယ်ပါ။
ကို လုပ်ဆောင်ပါ။ **Chat: Open Customizations**, ကို ရွေးချယ်ပြီး **MCP Servers**, ကို ရွေးကာ **Add Server**.
ကို ရွေးချယ်ပါ။ HTTP server တစ်ခုကို ရွေးပြီး `http://127.0.0.1:5058/mcp`ကို ထည့်သွင်းပါ။
workspace-root `.mcp.json` နေရာကို ရွေးချယ်ပါ၊ သို့မဟုတ် **Global** >
**ကို ရွေးပြီး** သင့်ကိုယ်ပိုင် configuration အတွက် သတ်မှတ်ပါ။

တနည်းအားဖြင့် `mcpServers` object ထဲသို့ ဤ entry ကို ထည့်ပါ။ ၎င်းသည် workspace-root
`.mcp.json` သို့မဟုတ် သင်၏ Copilot user configuration ထဲတွင် ရှိသည်။ ရှိပြီးသား entry များကို မဖျက်ဘဲ ထားပါ။
ဖိုင်တည်နေရာများနှင့် တပ်ဆင်ပုံအတွက် [configuration ကိုးကားလမ်းညွှန်](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ကို ကြည့်ပါ။

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

ပိုဟောင်းသော `.vscode/mcp.json` သည် editor က စီမံပေးသော `servers` format ကို
ဒေသတွင်း လိုက်ဖက်ညီမှုအတွက် အသုံးပြုသည်။ သတ်မှတ်ချက်နှင့် ကိုက်ညီသော definition များကို Copilot သို့ ထပ်ဆင့်ပို့နိုင်သော်လည်း
Copilot harness သည် ထိုဖိုင်ကို တိုက်ရိုက်ဖတ်ရှုခြင်း မပြုပါ။

Chat တွင် “6780 နောက်မှလာမည့် prime ကိန်း 3 ခု” ဟု မေးပြီး သတိပေးလာပါက tool ခေါ်ဆိုမှုကို အတည်ပြုပါ။
ပြန်ပေးသော တန်ဖိုးများကို စစ်ဆေးပါ။ Tool သည် prime ကိန်းငါးခု ပြန်ပေးသောကြောင့်
assistant သည် ပထမဆုံး သုံးခုကို ရွေးချယ်ရမည်။ Tool ကို အသုံးမပြုနိုင်ပါက server လည်ပတ်နေကြောင်း အတည်ပြုပြီး
server ၏ အခြေအနေကို **MCP Servers**.
တွင် စစ်ဆေးပါ။ Configuration တစ်ခုတည်း ထည့်သွင်းခြင်းဖြင့် tool ခေါ်ဆိုမှု အလုပ်လုပ်ကြောင်း အတည်ပြုနိုင်ခြင်း မရှိပါ။
ထို့အပြင် 111 နောက်မှလာမည့် prime ကိန်း ခုနစ်ခုကို မေးနိုင်သည်၊ သို့မဟုတ် lollipop 24 ခုကို ကလေးသုံးယောက်အား ညီတူညီမျှ မည်သို့ခွဲဝေပေးရမည်ကို မေးပြီး assistant အသုံးပြုသည့် tool များကို စစ်ဆေးနိုင်သည်။
ထို့အပြင် 111 နောက်မှလာမည့် prime ကိန်း ခုနစ်ခုကို မေးနိုင်သည်၊ သို့မဟုတ် lollipop 24 ခုကို ကလေးသုံးယောက်အား ညီတူညီမျှ မည်သို့ခွဲဝေပေးရမည်ကို မေးပြီး assistant အသုံးပြုသည့် tool များကို စစ်ဆေးနိုင်သည်။

## Azure သို့ deployment လုပ်ရန် စဉ်းစားပါ

ဒေသတွင်းစမ်းသပ်မှုများသည် Azure သို့ deployment မလုပ်သလို cloud ကို တိုက်ရိုက်ခေါ်ဆိုသည့် လုပ်ဆောင်ချက်များကိုလည်း မစမ်းသပ်ပါ။ Deployment လုပ်ခြင်းသည် ကုန်ကျစရိတ်
ရှိလာနိုင်သည်။ ဤ demo ကို အများပြည်သူ ဝင်ရောက်ကြည့်ရှုနိုင်အောင် မလုပ်မီ ခွင့်ပြုချက်စစ်ဆေးမှုကို သတ်မှတ်ပြင်ဆင်ပြီး၊ cloud အပြုအမူကို သီးခြားစစ်ဆေးပါ။
ရှိလာနိုင်သည်။ ဤ demo ကို အများပြည်သူ ဝင်ရောက်ကြည့်ရှုနိုင်အောင် မလုပ်မီ ခွင့်ပြုချက်စစ်ဆေးမှုကို သတ်မှတ်ပြင်ဆင်ပြီး၊ cloud အပြုအမူကို သီးခြားစစ်ဆေးပါ။

ပါဝင်သော `azure.yaml` သည် Azure Container Apps deployment ကို ဖော်ပြထားသော်လည်း
ဒေသတွင်း sample တွင် အဝေးမှ authentication သို့မဟုတ် authorization မပါဝင်ပါ။
ဤအတိုင်း ထုတ်ဝေခြင်း မပြုပါနှင့်၊ ဥပမာ deployment URL ကိုလည်း သင့်ကိုယ်ပိုင် URL အဖြစ် မသုံးပါနှင့်။ လိုက်နာပါ
ကို [အဝေးမှ deployment ပြုလုပ်ရန် စစ်ဆေးရန်စာရင်း](../../README.md#secure-a-remote-deployment),
ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုများကို စီစဉ်သတ်မှတ်၍ အတည်ပြုပါ၊ ထို့ပြင် resource များကို provision မလုပ်မီ
၎င်းတို့ကို ရှင်းလင်းဖယ်ရှားရန် အစီအစဉ်ပြုလုပ်ပါ။

## နောက်တစ်ဆင့်က ဘာလဲ။

**စဉ်းစားကြည့်ပါ။:** HTTP လိပ်စာတစ်ခု ရှိခြင်းဖြင့် ခေါ်ဆိုသူတစ်ဦးအား ဤ tools များကို အသုံးပြုခွင့် ပေးသလား။ မပေးပါ။
HTTP သည် တောင်းဆိုမှုများကို သယ်ဆောင်ပေးသည်။ အဝေးမှ ဝင်ရောက်အသုံးပြုနိုင်သော server တစ်ခုတွင်လည်း
ခေါ်ဆိုသူများကို authentication ပြုလုပ်ပြီး ၎င်းတို့၏ လုပ်ဆောင်မှုများကို authorization ပေးရန် လိုအပ်သည်။

HTTP server သည် သင်္ချာတွက်ချက်မှု tools များကို ဒေသတွင်းတွင် ဖော်ထုတ်ပေးသော်လည်း HTTP တစ်ခုတည်းဖြင့်
အဝေးမှ အသုံးပြုသူများအတွက် ၎င်းတို့ကို လုံခြုံစေမည် မဟုတ်ပါ။ ပြန်သွားရန် [သင်ခန်းစာ လေ့ကျင့်ခန်းသို့](../../README.md#exercise)
သို့မဟုတ် ဆက်လက်ဖတ်ရှုရန် [အကောင်းဆုံး လုပ်ဆောင်နည်းများ](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->