# လုပ်ဆောင်နိုင်သော အဆင့်မြင့် MCP နမူနာများ

ဤနမူနာများသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ကို အသုံးပြုပါ **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, နှင့်
`azure-ai-ml` **1.35.2**, တွင် ဗားရှင်းသတ်မှတ်ချက်များ အပြည့်အစုံပါဝင်သော
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)ဖြင့် စမ်းသပ်သည်။ စမ်းသပ်မှုများတွင် `pytest` **9.2.0**.
အကြိမ်ကြိမ် အသွားအပြန် တောင်းဆိုမှုများ (MRTR) ဆာဗာတစ်ခုက client မတိုင်မီ input တောင်းခံစေပြီး
တုံ့ပြန်ချက်ရရှိပြီးနောက် လုပ်ဆောင်ချက်တစ်ခုကို ထပ်မံကြိုးစားစေသည်။

လိုက်နာပါ [မော်ဂျူးတပ်ဆင်မှု အဆင့်များ](../README.md#run-and-validate) ဖန်တီးပြီး အသက်သွင်းရန်
virtual environment တစ်ခု။ မှ `05-AdvancedTopics`ကို အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ရင်းမြစ် | သင်ခန်းစာ | ပြင်ပဝန်ဆောင်မှု |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) နှင့် [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Context ကိုင်တွယ်မှု၊ လမ်းကြောင်းသတ်မှတ်ခြင်း၊ မီဒီယာ၊ တိုးတက်မှု၊ အရင်းအမြစ်များ၊ prompt များ၊ MRTR | မရှိပါ; အများသုံး ဖန်တီးထားသော စမ်းသပ်ဒေတာများ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Stateless Streamable HTTP၊ Host/Origin စစ်ဆေးမှုများ | မရှိပါ; ဂဏန်းတွက်ချက်မှုသာ၊ စက်တွင်းတွင်သာ အသုံးပြုပြီး အထောက်အထားစစ်ဆေးမှုမရှိပါ |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | ကန့်သတ်ထားသော stream adapter နှင့် ရှင်းလင်းဖယ်ရှားမှု | မရှိပါ; လုပ်ငန်းစဉ်အတွင်းရှိ SDK queue များ |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling အတွက် provider ကို တိုက်ရိုက်အစားထိုးအသုံးပြုခြင်း | သတ်မှတ်ဖွဲ့စည်းထားသော Foundry မော်ဒယ် deployment |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | စိစစ်ထားသော Azure ML job နှင့် မှတ်ပုံတင်ထားသော မော်ဒယ် tool | သတ်မှတ်ဖွဲ့စည်းထားသော workspace၊ job နှင့် model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | မျှဝေထားသော MCP အထောက်အထားများအပေါ် အခြေခံ၍ ဆန့်ကျင်ဘက် agent နှစ်ခုနှင့် အကဲဖြတ်သူတစ်ဦး | ထည့်သွင်းပေးထားသော provider client |
| [ရှာဖွေရေးဆာဗာ](../../../../05-AdvancedTopics/web-search-mcp/server.py) | SerpAPI tool လေးခု | တိုက်ရိုက်အသုံးပြုရန် SerpAPI key |
| [Foundry ချိတ်ဆက်တံတား](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ခေတ်မီ MCP မှတစ်ဆင့် အတည်ပြုထားသော agent function ခေါ်ဆိုမှုများ | သတ်မှတ်ဖွဲ့စည်းထားသော Foundry project |

စမ်းသပ်မှုများသည် အခပေး/cloud provider များကို ၎င်းတို့၏ boundary တွင်သာ mock လုပ်ထားပြီး production
အတွက် အစားထိုးနည်းလမ်းအဖြစ် မသုံးပါ။ စက်တွင်းစမ်းသပ်မှုများသည် live Azure/Foundry၊ SerpAPI သို့မဟုတ်
ဖြန့်ဝေထားသော broker များကို မစမ်းသပ်ပါ; ၎င်းတို့အတွက် ကြိုတင်ပြင်ဆင်ထားသော အရင်းအမြစ်များနှင့် အထောက်အထားများ လိုအပ်သည်။ မည်သည့်
စက်တွင်းစမ်းသပ်မှု အောင်မြင်ခြင်းမျှသည် cloud ခွင့်ပြုချက် သို့မဟုတ် စွမ်းဆောင်ရည်ရှိကြောင်း အာမခံချက် မဟုတ်ပါ။

context server ၏ identity ချိတ်ဆက်မှုသည် စတင်လုပ်ဆောင်သော OS အသုံးပြုသူကို အခြေခံပြီး၊
စက်တွင်း stdio အတွက်သာ သင့်လျော်သည်။ ၎င်းကို မျှဝေသုံး HTTP ဝန်ဆောင်မှုအဖြစ် မဖော်ပြပါနှင့်။ ကာကွယ်ထားသော အဝေးရှိ အရင်းအမြစ်များအတွက်
[OAuth နမူနာ](../mcp-oauth2-demo/README.md) နှင့်
[လုံခြုံရေးလမ်းညွှန်ချက်များ](../mcp-security/README.md) ကို အသုံးပြုပါ။

အခြေခံ SDK API များအတွက် ကြည့်ပါ
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
နှင့် [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

ပြန်သွားပါ [မော်ဂျူးအညွှန်းသို့](../README.md) သင်ခန်းစာတစ်ခုနှင့် ၎င်း၏လေ့ကျင့်ခန်းကို ရွေးချယ်ရန်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->