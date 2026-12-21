# မော်ဂျူး 07 အတည်ပြုစစ်ဆေးမှု အထောက်အထား

**စစ်ဆေးသည့်နေ့:** 2026-12-03. **အကျုံးဝင်မှု:** အင်္ဂလိပ်ရင်းမြစ်နှင့် Python ဒေသတွင်းအသစ်
အောက်ရှိ `07-LessonsfromEarlyAdoption` တစ်ခုတည်းအတွက်သာ။ ဤမှတ်တမ်းသည် အတည်ပြုမပေးပါ
အခြားမော်ဂျူးများ၊ ဘာသာပြန်ထားသော မိတ္တူများ၊ ပြင်ပဆာဗာများ သို့မဟုတ် ထုတ်လုပ်ရေးဖြန့်ချိမှုများကို။

## ရလဒ်

အစားထိုးထားသော Python ဆာဗာနှင့် ကလိုင်းယင့်သည် တရားဝင်
`mcp==2.3.0` ပက်ကေ့ချ်နှင့်အတူ လည်ပတ်သည်။ **ပေါင်းစည်းစမ်းသပ်မှု ကိုးခု အောင်မြင်ခဲ့သည်** ပြန်လည်ထည့်သွင်းပြီးနောက်
ပင်မမှီခိုမှုများကို ပတ်ဝန်းကျင်အသစ်တစ်ခုထဲသို့ ထည့်သွင်းခဲ့သည်။ ၎င်းတို့သည် တကယ့်
stdio လုပ်ငန်းစဉ်ခွဲများနှင့် ခေတ်မီ raw တောင်းဆိုမှုများကို စမ်းသပ်ထားခြင်းဖြစ်ပြီး၊ အတုယူထားသော SDK မဟုတ်ပါ။

လုပ်ငန်းဆိုင်ရာ ဖြစ်ရပ်သုံးခုမှာ ဥပမာသဘောသာဖြစ်သည်။ ယခင်က အတည်ပြုထားသည်ဟု ဖော်ပြခဲ့သော ဖောက်သည်
ရလဒ်များနှင့် လိုက်နာမှုဆိုင်ရာ အာမခံချက်များကို
ဆောင်းပါးများတွင် အထောက်အထားမပြနိုင်သဖြင့် ဖယ်ရှားလိုက်သည်။ တကယ့်ဖောက်သည်ရလဒ်များမှာ **အတည်မပြုရသေး**.

## တွေ့ရှိချက်များနှင့် အစားထိုးချက်များအတွက် အထောက်အထား

အောက်ပါ မူရင်းရင်းမြစ်လင့်ခ်များကို ပြန်လည်သုံးသပ်ထားသည့် အခြေခံဗားရှင်းသို့ သတ်မှတ်ထားပြီး၊
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ပြောင်းလဲနေသော branch သို့ မဟုတ်ပါ။

| တွေ့ရှိချက် | မူရင်းအထောက်အထား | ဖြေရှင်းချက်နှင့် အထောက်အထား |
| --- | --- | --- |
| 07-01: ရင်းမြစ်မဖော်ပြထားသော အသုံးပြုသူများနှင့် ကိန်းဂဏန်းရလဒ်များ | [ပံ့ပိုးမှုရလဒ်](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ကုန်ကျစရိတ် 30% လျှော့ချနိုင်ပြီး တစ်သမတ်တည်းဖြစ်မှု 45% တိုးတက်ကြောင်း အခိုင်အမာဆိုထားသည်။ [ဘဏ္ဍာရေးရလဒ်](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) ဖြန့်ချိမှုများ 40% ပိုမြန်ကြောင်း အခိုင်အမာဆိုထားသည်။ ထိုကိန်းဂဏန်းများနှင့်အတူ လေ့လာမှု၊ ဖောက်သည်အရင်းအမြစ်၊ ဒေတာအစု သို့မဟုတ် တိုင်းတာသည့်နည်းလမ်း မပါရှိပါ။ | **အတည်မပြုရသေး**, တိုင်းတာထားသော ရလဒ်များ မဟုတ်ပါ။ [README.md](README.md) ယခုအခါ တီထွင်ဖန်တီးထားသော ဖြစ်ရပ်များဖြစ်ကြောင်း ဖော်ပြထားပြီး၊ ၎င်းတို့၏ နယ်ပယ်ဆိုင်ရာ သင်ခန်းစာများကို ထိန်းသိမ်းကာ ရလဒ်များကို မည်သို့တိုင်းတာနိုင်ကြောင်း သတ်မှတ်ထားသည်။ အစားထိုးစွမ်းဆောင်ရည်ကိန်းဂဏန်းများကို အခိုင်အမာမဆိုထားပါ။ |
| 07-02: Python အပိုင်းအစသည် တရားဝင် SDK အသုံးပြုနိုင်သော ဥပမာတစ်ခုအဖြစ် မလည်ပတ်နိုင်ပါ | [မူရင်း import များနှင့် handler များ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ကို အသုံးပြုထားပြီး `modelcontextprotocol.create_server`, `ServerConfig`နှင့် သတ်မှတ်မထားသော အက်ပ် handler များ ပါဝင်သည်။ သန့်ရှင်းသော တရားဝင် SDK ပတ်ဝန်းကျင်တွင် `find_spec("modelcontextprotocol")` ကို `None`; `mcp.server.mcpserver.MCPServer` အောင်မြင်စွာ import လုပ်နိုင်ခဲ့သည်။ | အောက်ပါတို့ဖြင့် အစားထိုးထားသည် [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) နှင့် [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)တို့သည် [တရားဝင် မှတ်ပုံတင်ခြင်းဥပမာ](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)ကို အခြေခံထားပြီး တကယ့် stdio စမ်းသပ်မှုများလည်း ပါဝင်သည်။ |
| 07-03: ကျန်းမာရေးစောင့်ရှောက်မှု အပိုင်းနှင့် လိုက်နာမှုအာမခံချက်တွင် လည်ပတ်နိုင်သော အခြေခံမရှိပါ | [မူရင်း C# အပိုင်းအစ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ကို အသုံးပြုထားပြီး `MCPHostClient`, `EncryptionLevel.Medical`နှင့် `HIPAACompliantAuthProvider` ပက်ကေ့ချ်/ပရောဂျက်အကောင်အထည်ဖော်မှုမရှိဘဲ HIPAA အပြည့်အဝလိုက်နာကြောင်း အခိုင်အမာဆိုထားသည်။ | အစားထိုးထားသည့်အရာမှာ လက်တွေ့လုပ်ဆောင်ထားသော ကျန်းမာရေးစောင့်ရှောက်မှု ရည်ညွှန်းကိရိယာတစ်ခုဖြစ်သည်။ ဆေးဘက်ဆိုင်ရာ အသုံးဝင်မှုနှင့် လိုက်နာမှုမှာ **အတည်မပြုရသေး**; ဆေးဘက်ဆိုင်ရာ သို့မဟုတ် ဥပဒေရေးရာ အကဲဖြတ်မှု မပြုလုပ်ခဲ့ပါ။ ဖယ်ရှားထားသော အပိုင်းကို compile လုပ်ခဲ့သည်ဟုလည်း မဆိုထားပါ။ |
| 07-04: ဘဏ္ဍာရေး အပိုင်းအစတွင် လည်ပတ်နိုင်သော အကောင်အထည်ဖော်မှု မရှိပါ | [မူရင်း Java အပိုင်းအစ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) ကို ကိုးကားထားပြီး `org.mcp`, `SOCCompliantAccessControl`ရင်းမြစ်ကုဒ် သို့မဟုတ် build manifest မပါသော အက်ပ်သီးသန့် provider များကို အသုံးပြုထားသည်။ | MCP ကို အသုံးပြု၍ အကန့်အသတ်သတ်မှတ်ထားသော ဒဿမတွက်ချက်မှုဖြင့် အစားထိုးထားသည်။ စမ်းသပ်မှုများတွင် သိထားပြီးသော ရလဒ်တစ်ခု၊ သုည/အပြည့်အဝ ဖြစ်နိုင်ခြေနှင့် ပြန်လည်ရယူမှု၊ အများဆုံးထိတွေ့နိုင်မှု၊ စင့်တစ်ဝက်သို့ ဝိုင်းခြင်းနှင့် မမှန်ကန်သော ထည့်သွင်းချက်တို့ကို စမ်းသပ်ထားသည်။ Java ဖြင့် မူရင်းအပိုင်းကို compile လုပ်နိုင်ခြင်းမှာ **အတည်မပြုရသေး**; ဤမော်ဂျူးတွင် ပြည့်စုံသော Java ပရောဂျက် မရှိခဲ့ပါ။ |
| 07-05: ပြန်လည်တည်ဆောက်ထားသော Playwright နှင့် Azure ဥပမာများသည် ထုတ်ဝေသူ၏ လည်ပတ်နိုင်သော အကောင်အထည်ဖော်မှုများ မဟုတ်ပါ | [မူရင်း ဘရောက်ဇာကုဒ်](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ကို အသုံးပြုထားပြီး `createServer` မှ `modelcontextprotocol`; [Azure အပိုင်းတွင်](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) စီမံခန့်ခွဲထားသော hosting နှင့် `mcp.microsoft.com/v1` အကောင်အထည်ဖော်မှုမပါသော စိတ်ကြိုက်ရင်းမြစ်တစ်ခုကို ဖော်ပြထားသည်။ | ထုတ်ဝေသူ၏ ရင်းမြစ်လင့်ခ်များနှင့် တိကျသော စမ်းသပ်မှုနယ်နိမိတ်များဖြင့် အစားထိုးထားသည်။ [Playwright ရင်းမြစ်](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) တွင် ၎င်း၏ တကယ့်ပက်ကေ့ချ်ကို ဖော်ပြထားသည်။ [Azure ရင်းမြစ်](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) တွင် ဝန်ဆောင်မှုကိရိယာများကို အဝေးမှ hosting လုပ်ခြင်းနှင့် ခွဲခြားဖော်ပြထားသည်။ ပြင်ပအကောင်အထည်ဖော်မှုနှစ်ခုလုံးကို မလည်ပတ်စမ်းသပ်ခဲ့ပါ။ |
| 07-06: တပ်ဆင်မှုညွှန်ကြားချက်များတွင် မကိုက်ညီသော ပက်ကေ့ချ်များနှင့် ခေတ်မမီတော့သော host လမ်းညွှန်ချက်များ ပါဝင်သည် | [မူရင်း vendor လမ်းညွှန်](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code ဖွဲ့စည်းပုံကို `settings.json`သို့ ညွှန်ပို့ထားသည်။ စာကြောင်း 278၊ 319 နှင့် 338 တွင် ခေတ်ဟောင်း MarkItDown၊ Playwright နှင့် Dev Box ပက်ကေ့ချ်အမည်များ ပါဝင်သည်။ | [ပြင်ဆင်ထားသော လမ်းညွှန်](microsoft-mcp-servers.md) လက်ရှိ host လမ်းညွှန်ချက်များနှင့် သတ်မှတ်ထားသော ထုတ်ဝေသူအထောက်အထားများသို့ လင့်ခ်ပေးထားသည်။ မှန်ကန်သော မှတ်တမ်းတင်ထားသည့် အမည်များမှာ Python `markitdown-mcp`၊ npm `@playwright/mcp`နှင့် directory တွင် ဖော်ပြထားသော `@microsoft/devbox-mcp`တို့ဖြစ်သည်။ တပ်ဆင်မှုမှာ **အတည်မပြုရသေး**; သတ်မှတ်မထားသော တစ်ချက်နှိပ်တပ်ဆင်မှု အမိန့်များကို တိတ်တဆိတ် အစားထိုးမည့်အစား ဖယ်ရှားထားသည်။ |
| 07-07: Foundry အမိန့်ဟောင်းသည် လက်ရှိဝန်ဆောင်မှုအတွက် လမ်းညွှန်ချက်မဟုတ်ပါ | [မူရင်း Foundry တပ်ဆင်မှု](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) စမ်းသပ်ဆဲ Git အခြေပြု အကောင်အထည်ဖော်မှုကို တပ်ဆင်ပေးသည်။ | ထုတ်ဝေသူ၏ [အသိပေးချက်](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) တွင် ထိုအချက်အလက်များ ခေတ်မမီတော့ကြောင်း ရှင်းလင်းစွာ ဖော်ပြပြီး အဝေးမှ preview သို့ ညွှန်ကြားထားသည်။ လမ်းညွှန်တွင် ယခု ထိုကွဲပြားချက်ကို ထိန်းသိမ်းထားသည်။ Preview ရရှိနိုင်မှုနှင့် protocol ပံ့ပိုးမှုမှာ **အတည်မပြုရသေး**. |
| 07-08: ပြင်ပဆာဗာ ဖော်ပြချက်များတွင် ကိုက်ညီမှုနှင့် ရလဒ်များကို ပိုမိုအလွန်အကျွံ ဖော်ပြထားသည် | [မူရင်းခြုံငုံဖော်ပြချက်](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) တိုင်းတာချက်မရှိဘဲ လက်တွေ့ကမ္ဘာအကျိုးသက်ရောက်မှုကို အခိုင်အမာဆိုထားသည်။ [ဘရောက်ဇာအတွေ့အကြုံဇာတ်လမ်း](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) ဖန်တီးထားသော စမ်းသပ်မှုတစ်ခုသည် ပထမဆုံးအကြိမ် လည်ပတ်ရာတွင် အောင်မြင်ခဲ့ကြောင်း၊ လည်ပတ်နိုင်သော ပစ္စည်းမပါဘဲ အခိုင်အမာဆိုထားသည်။ | ပြင်ပပေါင်းစည်းမှုတိုင်းတွင် ယခု **အတည်မပြုရသေး** ပရိုတိုကော/လုပ်ဆောင်မှုနယ်နိမိတ်ကို တိတိကျကျ ဖော်ပြထားသည်။ ရင်းမြစ်ဖော်ပြချက်များသည် ရှာဖွေတွေ့ရှိမှုရလဒ်များ၊ လုံခြုံရေးအသိအမှတ်ပြုလက်မှတ်များ သို့မဟုတ် တိုင်းတာထားသော ထုတ်လုပ်နိုင်စွမ်းအထောက်အထားများ မဟုတ်ပါ။ ရရှိနိုင်ခြင်းမရှိသော SQL ဘလော့ဂ်၏ အရင်းအမြစ်ဖော်ပြချက်နှင့် အထောက်အထားမရှိသော အတွေ့အကြုံဇာတ်လမ်းများကို ဖယ်ရှားထားသည်။ |

ဤအရာများသည် စာရွက်စာတမ်းနှင့် နမူနာပြန်လည်ထုတ်လုပ်နိုင်မှုဆိုင်ရာ တွေ့ရှိချက်များဖြစ်သည်။ ဤမှတ်တမ်းသည်
ပုဂ္ဂလိက အားနည်းချက်ဆိုင်ရာ အချက်အလက်များကို ထုတ်ပြန်ခြင်း သို့မဟုတ် ပြည့်စုံသော
လုံခြုံရေးအကဲဖြတ်မှု ပြုလုပ်ထားကြောင်း အခိုင်အမာဆိုခြင်း မရှိပါ။

## ရင်းမြစ်များနှင့် ဗားရှင်းစစ်ဆေးမှုများ

အဆိုပါ [နောက်ဆုံးပေါ် သတ်မှတ်ချက် URL](https://modelcontextprotocol.io/specification/latest)
ဤသုံးသပ်မှုအတွင်း `2026-07-28.md` သို့ ပြန်ညွှန်းခဲ့သည်။ အဆိုပါ
[ဗားရှင်းသတ်မှတ်ထားသော ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
တွင် stateless တောင်းဆိုမှုများ၊ ရှာဖွေတွေ့ရှိမှု၊ ရလဒ် metadata၊ cache အကွက်များနှင့်
စမ်းသပ်မှုများတွင် အသုံးပြုထားသော အမှားကုဒ်ပြောင်းလဲမှုများကို သတ်မှတ်ထားသည်။

တရားဝင် Python SDK tag `v2.3.0` ကို GitHub ၏ Git reference API မှတစ်ဆင့်
commit သို့ ဖြေရှင်းခဲ့သည်။ `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ထည့်သွင်းထားသော ပက်ကေ့ချ်က ဗားရှင်း `2.3.0`ဟု ဖော်ပြခဲ့သည်။ မှတ်ပုံတင်ခြင်း၊ prompt၊
ရှာဖွေတွေ့ရှိမှုနှင့် အသုံးပြုမှုဆိုင်ရာ ရင်းမြစ်လင့်ခ်များကို [နမူနာ README](samples/python/README.md).
တွင် တွေ့နိုင်သည်။ ဒိုမိန်း fixture များနှင့် ဖော်မြူလာသည် သင်ကြားရေးအတွက် မူရင်းကုဒ်များဖြစ်သည်။

ပြင်ပလုပ်ဆောင်နိုင်စွမ်းဖော်ပြချက်များကို အောက်ပါထုတ်ဝေသူရင်းမြစ်များနှင့် တိုက်ဆိုင်စစ်ဆေးခဲ့သည်။

| ထုတ်ဝေသူ၏ repository | ပြန်လည်သုံးသပ်ထားသော ပြင်ဆင်ချက် | ရင်းမြစ် |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) နှင့် [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [ရပ်ဆိုင်းကြောင်း အသိပေးချက်](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box၊ SQL နှင့် Microsoft 365 Agents Toolkit ဆိုင်ရာ ဖော်ပြချက်များကို
၎င်းတို့၏ အကောင်အထည်ဖော်မှုများကို စစ်ဆေးခြင်းမှ မဟုတ်ဘဲ Microsoft directory မှ ရင်းမြစ်ကို ကိုးကားထားသည်။
ပြင်ပပေါင်းစည်းမှု ဆယ်ခုအနက် တစ်ခုခုကို လည်ပတ်ခဲ့သည်ဟု မဆိုထားပါ။

## ဒေသတွင်း စစ်ဆေးမှုများကို ပြန်လည်လုပ်ဆောင်ခြင်း

PowerShell တွင် repository ၏ အမြစ်လမ်းကြောင်းမှ စတင်ပါ။

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

မှတ်တမ်းတင်ထားသော လုပ်ဆောင်မှုတွင် virtual environment ကို repository ထဲသို့ commit လုပ်မည့်အစား
session ၏ artifact သိုလှောင်နေရာတွင် ထားခဲ့သည်။ အမိန့်များတွင် ထို
ပတ်ဝန်းကျင်၏ Python executable အပြည့်အစုံလမ်းကြောင်းကို အသုံးပြုထားသည်။ အထက်ပါ ဆက်စပ်လမ်းကြောင်းပုံစံမှာ
ပံ့ပိုးသူများအတွက် တူညီသော လုပ်ငန်းစဉ်ဖြစ်သည်။

| စစ်ဆေးမှု | တွေ့ရှိရလဒ် |
| --- | --- |
| Runtime | Windows x64၊ CPython `3.13.17` |
| မှီခိုမှုအသစ် ပြန်လည်ထည့်သွင်းမှု | ထွက်ကုဒ် 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ထွက်ကုဒ် 0; `No broken requirements found.` |
| Python compilation | ထွက်ကုဒ် 0 |
| Pytest | ထွက်ကုဒ် 0; `9 passed` |
| မှတ်တမ်းတင်ထားသော client | ထွက်ကုဒ် 0; အောက်တွင် တွေ့ရှိရသော အကွက်များ |
| Markdown lint | ထွက်ကုဒ် 0; CLI `0.24.2`, engine `0.42.2` |

တွေ့ရှိရသော client အကွက်များ (အပြည့်အစုံရလဒ်မဟုတ်ဘဲ):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

အောက်ပါ [ပေါင်းစည်းစမ်းသပ်မှုများ](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) က သက်သေပြသည်။

- cache ပိတ်ထားပြီးနောက် ဆာဗာထံမှ တကယ့်ရှာဖွေတွေ့ရှိမှုကို လုပ်ဆောင်ပြီး၊ အမျိုးအစားသတ်မှတ်ထားသော
  စွမ်းဆောင်ရည်စစ်ဆေးမှုများ၊ tools၊ resources နှင့် prompts များကို စစ်ဆေးခြင်း။
- ပံ့ပိုးမှုအကြောင်းအရာနှစ်ခုလုံးနှင့် လူက ပြန်လည်စစ်ဆေးရန် အမှတ်အသားများ၊ သတ်မှတ်ထားသော ကျန်းမာရေးစောင့်ရှောက်မှု fixture
  နှင့် `"12.00"` မျှော်မှန်းဆုံးရှုံးမှုရလဒ်။
- သုညအပါအဝင် ဘဏ္ဍာရေးနယ်နိမိတ်ကိစ္စ ငါးခု/အပြည့်အဝဆုံးရှုံးမှု ကန့်သတ်ချက်များ၊ အများဆုံး
  ထိတွေ့နိုင်မှုနှင့် စင့်တစ်ဝက်တွင် အနီးဆုံးအပေါ်သို့ ဝိုင်းသည့် အပြုအမူ။
- မသိသော/မရှိသော fixture အငြင်းအခုံများနှင့် မမှန်ကန်သော ဘဏ္ဍာရေးတန်ဖိုး ဆယ့်လေးခုအတွက် တိကျသော အမှားများ
  ၎င်းတို့တွင် အကန့်အသတ်မဲ့တန်ဖိုး၊ အနုတ်တန်ဖိုး၊ အကွာအဝေးပြင်ပတန်ဖိုး၊
  သတ်မှတ်ထားသည်ထက် ဒဿမပိုခြင်း၊ အမျိုးအစားမှားခြင်း၊ သိပ္ပံနည်းကျ သင်္ကေတရေးသားပုံနှင့် နောက်ဆုံးတွင် စာကြောင်းအသစ်ပါဝင်သော ထည့်သွင်းချက်များ ပါဝင်သည်။
- မရှိသော resource အတွက် JSON-RPC `-32602`.
- စာရွက်စာတမ်းတွင် ဖော်ပြထားသော client အပြည့်အစုံကို သီးခြားလုပ်ငန်းစဉ်တစ်ခုအဖြစ် လုပ်ဆောင်ခြင်း။
- စတင်အပ်နှံခြင်း **မလိုအပ်ဘဲ raw stdio ရှာဖွေတွေ့ရှိမှုနှင့် စာရင်းများ**, လိုအပ်သော ရလဒ်
  နှင့် cache အကွက်များ၊ ဆာဗာအထောက်အထား metadata နှင့် မပံ့ပိုးသော ဗားရှင်း `-32022`.

Raw တောင်းဆိုမှုများသည် high-level client ၏ serialization နှင့် သီးခြားဖြစ်သည်။
ဤစမ်းသပ်မှုသည် protocol လိုက်နာမှုကို အပြည့်အစုံစစ်ဆေးခြင်း မဟုတ်ပါ။

## သီးခြား Inspector CLI စစ်ဆေးမှု

2026-12-03 တွင် တရားဝင် Inspector CLI က ဗားရှင်း `2.17.0` ကို ဖော်ပြခဲ့ပြီး
ဆာဗာအသစ်၏ tools များကို အောင်မြင်စွာ စာရင်းပြုစုကာ ခေါ်ယူခဲ့သည်။ **ခေတ်မီ** မုဒ်တွင်။
ဖတ်ရှုရန်သာဖြစ်သော source checkout ကို
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js က `v26.14.0`ဟု ဖော်ပြခဲ့သည်။ ဤအရာသည် **source မှ တည်ဆောက်ထားသော CLI**,
အတွက် အထောက်အထားဖြစ်ပြီး ထုတ်ဝေထားသော npm ပက်ကေ့ချ်၊ ဘရောက်ဇာ UI သို့မဟုတ် Inspector source tree ကို စစ်ဆေးထားခြင်း မဟုတ်ပါ။

လုပ်ဆောင်မှုနှစ်ခုလုံး၏ ထွက်ကုဒ်မှာ သုညဖြစ်သည်။ `tools/list` က tools သုံးခုကို ပြန်ပေးခဲ့သည်။
`lookup_support_article`, `get_training_case`နှင့် `estimate_demo_expected_loss`.
ခေါ်ယူခြင်း `estimate_demo_expected_loss` က ပြန်ပေးခဲ့သည်။ `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`နှင့် `formula_version="demo-el-v1"`.

အောက်ပါအမိန့်များသည် အထက်ပါ Python ပတ်ဝန်းကျင်တစ်ခုတည်းကို အသုံးပြုသည်။ သတ်မှတ်ပါ `$node` ကို
Node executable၊ `$inspector` ကို source build ၏
`clients\cli\build\index.js`အဖြစ်၊ နှင့် `$artifacts` ရှိပြီးသား သီးသန့် ယာယီ
ဖိုင်တွဲတစ်ခုသို့ `inspector-client.json` ပါဝင်သည့်အရာဖြင့် `{}`ဖြစ်စေပါ။ ဖွဲ့စည်းပုံနှင့် အခြေအနေဒေတာသည်
အခြားအသုံးပြုသူ၏ Inspector ဖွဲ့စည်းပုံတွင် မဟုတ်ဘဲ ထိုယာယီဖိုင်တွဲထဲတွင်သာ ရှိနေသည်။

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` သည် ဒဿမထည့်သွင်းချက်များကို string အဖြစ် ထိန်းသိမ်းထားပြီး
သော့/တန်ဖိုး ပြောင်းလဲမှုကို အားမကိုးပါ။ အမိန့်တစ်ခုစီသည် ၎င်း၏ သီးခြား stdio ဆာဗာလုပ်ငန်းစဉ်ကို စတင်သည်။
မှတ်တမ်းတင်ထားသော လုပ်ဆောင်မှုတွင် ရလဒ် JSON ဖိုင်အပြည့်အစုံများနှင့် သက်ဆိုင်ရာ
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`တို့ကို
`module07-inspector-loss.stderr.log` တို့နှင့်အတူ session artifact သိုလှောင်နေရာတွင် သိမ်းဆည်းခဲ့သည်။ ခွဲထုတ်ထားသော
ရလဒ်များတွင် tools သုံးခုတိတိနှင့် အောင်မြင်သော ဥပမာဆန်သည့်
မျှော်မှန်းဆုံးရှုံးမှုရလဒ် `"12.00"`.

ဤအရာသည် ဒေသတွင်းဆာဗာအတွက် client အမျိုးမျိုးကို ဖြတ်ကျော်ထားသော အထောက်အထားကို ထပ်ဖြည့်ပေးသည်။ ၎င်းသည်
ပြင်ပပေါင်းစည်းမှုများ၊ HTTP၊ UI လုပ်ငန်းစဉ်များ သို့မဟုတ် protocol အပြည့်အဝလိုက်နာမှုကို အတည်ပြုခြင်း မဟုတ်ပါ။

## ကန့်သတ်ချက်များနှင့် ဆက်လက်အတည်ပြုခြင်း

**အတည်မပြုရသေး:** HTTP transport နှင့် header များ၊ အဝေးမှ OAuth/ခွင့်ပြုချက်၊ cloud
ဖြန့်ချိမှု၊ ဘရောက်ဇာလုပ်ငန်းစဉ်များ၊ EHR/ဒေတာဘေ့စ်ပေါင်းစည်းမှုများ၊ provider ခေါ်ဆိုမှုများ၊
ဆေးဘက်ဆိုင်ရာ ထိရောက်မှု၊ အန္တရာယ်မော်ဒယ်၏ မှန်ကန်မှု၊ လိုက်နာမှု၊ ပြင်ပဆာဗာ
ပြင်ဆင်ချက်များ၊ Windows မဟုတ်သော စနစ်များတွင် လုပ်ဆောင်မှုနှင့် CPython မှလွဲ၍ အခြား runtime
`3.13.17`များ။ ဒေသတွင်း fixture စမ်းသပ်မှုများတွင် ယင်းတို့အနက် မည်သည့်အရာကိုမျှ မလိုအပ်ခဲ့သလို စမ်းသပ်ခဲ့ခြင်းလည်း မရှိပါ။

မှီခိုမှုများမှာ တိုက်ရိုက်ဗားရှင်းသတ်မှတ်ချက်များသာဖြစ်ပြီး အကူးအပြောင်းမှီခိုမှုအားလုံးကို သတ်မှတ်ထားသော lockfile အပြည့်အစုံ မဟုတ်ပါ။
အနာဂတ်တွင် ပက်ကေ့ချ်များ ရရှိနိုင်မှုနှင့် သန့်ရှင်းသော ပတ်ဝန်းကျင်တွင် ပြန်လည်ထည့်သွင်းနိုင်မှုတို့အတွက် အထောက်အထားအသစ်များ လိုအပ်မည်။
ဤစစ်ဆေးမှုများ အောင်မြင်ခြင်းသည် အနာဂတ်တွင်လည်း လတ်ဆတ်မှု သို့မဟုတ် ဘေးကင်းမှုရှိကြောင်း မသက်သေပြပါ။

အတည်ပြုခြင်းဆိုင်ရာ သတ်မှတ်ချက်တွင် `requirements-test.txt`၊ အထက်ပါ pytest
အမိန့်နှင့် မှတ်တမ်းတင်ထားသော client အမိန့်တို့ ပါဝင်သည်။ ၎င်းကို
ပူးပေါင်းဆောင်ရွက်နေသော root-CI တာဝန်ခံထံ ပေးအပ်ခဲ့သည်။ ဤမော်ဂျူးတစ်ခုတည်းအတွက် ပြောင်းလဲမှုသည် root workflow များကို မပြင်ဆင်သကဲ့သို့
ထို workflow များကို လုပ်ဆောင်ခဲ့သည်ဟုလည်း မဆိုပါ။

ပုံမှန် အလိုအလျောက်ပြန်လည်ဘာသာပြန်ရန် လိုအပ်သော အင်္ဂလိပ်ပြောင်းလဲမှုများ။
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`နှင့်
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
အောက်ရှိ ဖိုင်များ `translations/` သို့မဟုတ် `translated_images/` တို့ကို ပြောင်းလဲထားခြင်း မရှိပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->