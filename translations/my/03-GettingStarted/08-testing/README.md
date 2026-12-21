# စမ်းသပ်ခြင်းနှင့် အမှားရှာဖွေခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အလယ်အလတ်။ **စီစဉ်ချိန်ခန့်မှန်းချက်:** မတပ်ဆင်ချိန်ကို မပါဝင်ဘဲ ၄၅–၉၀ မိနစ်။
**ကြိုတင်လိုအပ်ချက်:** [Inspector](../13-mcp-inspector/README.md) နှင့် လုံခြုံရေး
တွင်ဖော်ပြထားသော အဆင့်ကို [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path).

**လမ်းကြောင်း:**
[ယခင်: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[နောက်တစ်ခု: Deployment](../09-deployment/README.md).

သင်၏ MCP server ကို မစမ်းသပ်မီ၊ အမှားရှာဖွေရာတွင် အသုံးပြုနိုင်သည့် ကိရိယာများနှင့် အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများကို နားလည်ထားရန် အရေးကြီးသည်။ ထိရောက်သော စမ်းသပ်မှုသည် သင့် server ကို မျှော်မှန်းထားသည့်အတိုင်း လုပ်ဆောင်ကြောင်း သေချာစေပြီး ပြဿနာများကို လျင်မြန်စွာ ရှာဖွေဖြေရှင်းနိုင်ရန် ကူညီပေးသည်။ အောက်ပါအပိုင်းတွင် သင်၏ MCP အကောင်အထည်ဖော်မှုကို အတည်ပြုရန် အကြံပြုထားသော နည်းလမ်းများကို ဖော်ပြထားသည်။

## ခြုံငုံသုံးသပ်ချက်

ဤသင်ခန်းစာတွင် သင့်လျော်သော စမ်းသပ်နည်းလမ်းနှင့် ထိရောက်မှုအရှိဆုံး စမ်းသပ်ကိရိယာကို ရွေးချယ်ပုံကို ဖော်ပြထားသည်။

အဆိုပါ [ပင်ထိုးထားသော upstream စစ်ဆေးမှု](../../.github/conformance/README.md) ယခုအခါ
အခန်းကဏ္ဍနှစ်မျိုးစလုံးကို စမ်းသပ်သည်- မဖြစ်မနေလိုအပ်သော server အခြေအနေ ၃၇ ခုနှင့် Python SDK client
အခြေအနေ ၃၂ ခု၊ အနုတ်လက္ခဏာထိန်းချုပ်မှုများနှင့် သိမ်းဆည်းထားသော wire အထောက်အထားများ ပါဝင်သည်။ အောင်မြင်သည့်
အခြေခံအချက်အလက်ကို ထည့်သွင်းစဉ်းစားသော server အလုပ်သည် သိရှိထားသော ချို့ယွင်းချက်များကို ဆက်လက်ဖော်ပြသည်။ ၎င်းသည် သန့်ရှင်းသော
ကိုက်ညီမှုစမ်းသပ်ချက် မဟုတ်ပါ။ client စစ်ဆေးမှုတွင် ချို့ယွင်းချက်အခြေခံအချက်အလက် မရှိဘဲ၊ မှတ်တမ်းတင်ထားသော
ယခင် mock ခြွင်းချက်သည် ဇူလိုင်လ wire အထောက်အထား မဟုတ်ပါ။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာအပြီးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်-

- စမ်းသပ်ရန် နည်းလမ်းအမျိုးမျိုးကို ဖော်ပြနိုင်ခြင်း။
- သင့်ကုဒ်ကို ထိရောက်စွာ စမ်းသပ်ရန် မတူညီသော ကိရိယာများကို အသုံးပြုနိုင်ခြင်း။


## MCP Server များကို စမ်းသပ်ခြင်း

MCP တွင် သင့် server များကို စမ်းသပ်ရန်နှင့် အမှားရှာဖွေရန် ကူညီသည့် ကိရိယာများ ပါဝင်သည်-

- **MCP Inspector**: CLI ကိရိယာအဖြစ်လည်းကောင်း၊ ရုပ်ပုံမြင်ကွင်းပါ ကိရိယာအဖြစ်လည်းကောင်း လုပ်ဆောင်နိုင်သော command line ကိရိယာတစ်ခု။
- **လက်ဖြင့် စမ်းသပ်ခြင်း**: ဝဘ်တောင်းဆိုမှုများ ပေးပို့ရန် curl ကဲ့သို့သော ကိရိယာကို အသုံးပြုနိုင်သော်လည်း HTTP ကို လုပ်ဆောင်နိုင်သည့် မည်သည့်ကိရိယာမဆို အဆင်ပြေသည်။
- **ယူနစ်စမ်းသပ်ခြင်း**: server နှင့် client နှစ်ခုစလုံး၏ လုပ်ဆောင်ချက်များကို စမ်းသပ်ရန် မိမိနှစ်သက်သော စမ်းသပ်မှု framework ကို အသုံးပြုနိုင်သည်။

### MCP Inspector ကို အသုံးပြုခြင်း

Inspector ကို Node.js ဖြင့် တည်ဆောက်ထားသည်။ `npx` command သည်
စက်တွင်းတွင် မရရှိသေးပါက package တစ်ခုကို ဒေါင်းလုဒ်လုပ်နိုင်ပြီး၊ npm သည် ဒေါင်းလုဒ်လုပ်ထားသော package ကို cache လုပ်ထားနိုင်သည်။

အဆိုပါ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) သည် အောက်ပါတို့ကို ကူညီပေးသည်-

- **Server စွမ်းဆောင်ရည်များကို ရှာဖွေခြင်း**: ရရှိနိုင်သော resources၊ tools နှင့် prompts များကို အလိုအလျောက် ရှာဖွေသတ်မှတ်ခြင်း
- **Tool လုပ်ဆောင်မှုကို စမ်းသပ်ခြင်း**: မတူညီသော ပါရာမီတာများကို စမ်းကြည့်ပြီး တုံ့ပြန်ချက်များကို အချိန်နှင့်တစ်ပြေးညီ ကြည့်ရှုခြင်း
- **Server မက်တာဒေတာကို ကြည့်ရှုခြင်း**: server အချက်အလက်၊ schemas နှင့် configurations များကို စစ်ဆေးခြင်း

တည်ဆောက်ပြီးသား [TypeScript first server](../01-first-server/solution/typescript/README.md)
၎င်း၏ လမ်းညွှန်မှ အောက်ပါ command ကို လုပ်ဆောင်ပါ-

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ဤ command သည် Inspector နှင့် ရွေးချယ်ထားသော စက်တွင်း server ကို စတင်ပေးသည်။ ဖော်ပြထားသော
လင့်ခ်ကို လိုက်၍ ဝဘ်မျက်နှာပြင်သို့ သွားပါ၊ ခေတ်မီ protocol era ကို ရွေးပါ၊ ထို့နောက်
server ၏ tools၊ resources နှင့် prompts များကို စစ်ဆေးရန် ချိတ်ဆက်ပါ။

အောက်ပါပုံတွင် စက်တွင်း server ကို မချိတ်ဆက်မီ Inspector 0.10.2 ကို ပြထားသည်။
လက်ရှိမျက်နှာပြင်နှင့် ကွဲပြားနိုင်သည်။

![ချိတ်ဆက်မထားသော Node stdio server ကို ပြသထားသည့် Inspector ဗားရှင်းဟောင်း။](../../../../translated_images/my/connect.141db0b2bd05f096.webp)

ဤကိရိယာကို CLI မုဒ်ဖြင့်လည်း လုပ်ဆောင်နိုင်ပြီး၊ ထိုအခါ `--cli` attribute ကို ထည့်ပေးရသည်။ အောက်တွင် server ပေါ်ရှိ tool အားလုံးကို စာရင်းပြုစုသည့် ကိရိယာကို "CLI" မုဒ်ဖြင့် လုပ်ဆောင်ပုံ ဥပမာကို ပြထားသည်-

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

သင့် npm registry က Inspector 2.18.0 ကို ရှာမတွေ့ပါက
[source-build လုပ်ရန် ညွှန်ကြားချက်များ](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ကို အသုံးပြု၍ CLI သာပါဝင်သည့် အခြားနည်းလမ်းကို ရွေးချယ်ပါ။

### လက်ဖြင့် စမ်းသပ်ခြင်း

server စွမ်းဆောင်ရည်များကို စမ်းသပ်ရန် inspector ကိရိယာကို လုပ်ဆောင်ခြင်းအပြင်၊ curl ကဲ့သို့ HTTP ကို အသုံးပြုနိုင်သော client တစ်ခုကို လုပ်ဆောင်သည့် အလားတူနည်းလမ်းလည်း ရှိသည်။

ခေတ်မီ HTTP တောင်းဆိုမှုများသည် တစ်ခုနှင့်တစ်ခု သီးခြားဖြစ်သည်။ စတင်ရန် handshake မရှိသလို
protocol session ID လည်း မရှိပါ။ [အခြေခံစစ်မှန်ကြောင်းအတည်ပြုထားသော TypeScript server ကို](../11-simple-auth/code/basic/typescript/README.md)
တွင် `http://127.0.0.1:8000/mcp`သတ်မှတ်ပြီး `MCP_TOKEN` shell နှစ်ခုစလုံးတွင် စက်တွင်းဖန်တီးထားသော
လျှို့ဝှက်တန်ဖိုးကို အသုံးပြုပါ။ အောက်ပါ Bash ဥပမာတွင် curl ကို အသုံးပြုထားသည်။ PowerShell တွင်
ကို အသုံးပြုပြီး `curl.exe` သက်ဆိုင်ရာ environment variable ရေးသားပုံကို အသုံးပြုပါ။

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

အောင်မြင်သော wire ရလဒ်များတွင် `resultType: "complete"`ပါဝင်သည်။ ရှာဖွေမှုနှင့် စာရင်းများတွင်လည်း
ကဲ့သို့သော cache မက်တာဒေတာများ ပါဝင်ပြီး `ttlMs` နှင့် `cacheScope`လည်း ပါဝင်သည်။ Inspector နှင့် SDK
အဆင်ပြေစေရန် အသုံးပြုသည့် နည်းလမ်းများသည် ဤအကွက်များကို ပုံမှန်အားဖြင့် ဖယ်ရှားပေးနိုင်သည်။
wire contract ကို အတည်ပြုရာတွင် မူရင်းတုံ့ပြန်ချက်များကို စစ်ဆေးပါ။ မပံ့ပိုးသော revision များက error
`-32022`ကို ပြန်ပေးသည်။ အထောက်အထားအချက်အလက် မပါလျှင် HTTP 401 ပြန်ပေးပြီး၊ လက်မခံသော Hosts နှင့် Origins များက
403 ပြန်ပေးသည်။ ဥပမာတွင် သီးခြား GET stream မပါဝင်ပါ။

အသုံးပြုပါ [အလိုအလျောက်လုပ်ဆောင်သော JS/TS protocol suite](../tests/javascript/README.md) ဤ contract များကို
cloud အထောက်အထားအချက်အလက် မလိုဘဲ အကြိမ်ကြိမ် တူညီစွာ စစ်ဆေးရန်။

### ယူနစ်စမ်းသပ်ခြင်း

သင့် tools နှင့် resources များ မျှော်မှန်းထားသည့်အတိုင်း အလုပ်လုပ်ကြောင်း သေချာစေရန် ယူနစ်စမ်းသပ်မှုများ ဖန်တီးပါ။ အောက်တွင် စမ်းသပ်ကုဒ် ဥပမာအချို့ကို ဖော်ပြထားသည်။
ထည့်သွင်းပါ [မျှဝေသုံးစွဲသော Python စမ်းသပ်မှုလိုအပ်ချက်များ](../tests/python/README.md),
ဤဥပမာကို `test_example.py`အမည်ဖြင့် သိမ်းဆည်းပြီး တူညီသော ပတ်ဝန်းကျင်တွင် လုပ်ဆောင်ပါ-

```sh
python -m pytest -q test_example.py
```

အောင်မြင်သော လုပ်ဆောင်မှုတစ်ခုတွင် စမ်းသပ်မှုတစ်ခု အောင်မြင်ကြောင်း ဖော်ပြသည်။

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

အထက်ပါကုဒ်သည် အောက်ပါတို့ကို လုပ်ဆောင်သည်-

- လုပ်ဆောင်ချက်များအဖြစ် စမ်းသပ်မှုများ ဖန်တီးနိုင်ပြီး assert ထုတ်ပြန်ချက်များကို အသုံးပြုနိုင်စေသော pytest framework ကို အသုံးပြုသည်။
- အောက်ပါ `add` tool ပါဝင်သော MCP server တစ်ခုကို ဖန်တီးသည်။
- အသုံးပြုသည် `assert` အချို့သော အခြေအနေများ ပြည့်မီကြောင်း စစ်ဆေးရန် ထုတ်ပြန်ချက်။

နောက်ထပ် ဥပမာများအတွက် [Python SDK ၏ list-method စမ်းသပ်မှုများ](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

အထက်ပါဖိုင်ကို အသုံးပြု၍ စွမ်းဆောင်ရည်များကို မျှော်မှန်းထားသည့်အတိုင်း ဖန်တီးထားကြောင်း သေချာစေရန် ကိုယ်ပိုင် server ကို စမ်းသပ်နိုင်သည်။

SDK အဓိကအားလုံးတွင် အလားတူ စမ်းသပ်မှုအပိုင်းများရှိသဖြင့် သင်ရွေးချယ်ထားသော runtime နှင့် ကိုက်ညီအောင် ပြင်ဆင်နိုင်သည်။

### ကိရိယာသုံးခု၊ မေးခွန်းသုံးခု

ကိရိယာတစ်ခုတွင် အောင်မြင်သည့်ရလဒ်ရခြင်းက အခြားကိရိယာ၏ မေးခွန်းကို ဖြေကြားပေးသည်ဟု မဆိုလိုပါ-

| အထောက်အထား | ဖြေဆိုပေးသည့် မေးခွန်း | သက်သေမပြနိုင်သည့်အရာ |
| --- | --- | --- |
| Inspector 2.18.0 တွင် အောင်မြင်သော ခေါ်ဆိုမှုတစ်ခု | ဤ client သည် ဤ server ထံ ရောက်ရှိ၍ တစ်ကြိမ် ရလဒ်ရယူနိုင်သလား။ | မည်သည့် protocol revision ကို လုပ်ဆောင်ခဲ့သည်၊ သို့မဟုတ် server က မှားယွင်းသော ထည့်သွင်းချက်များကို မည်သို့ ကိုင်တွယ်သည် |
| package ကို ပြန်လည်ရယူခြင်း | ပင်ထိုးထားသော SDK ဗားရှင်းကို တပ်ဆင်နိုင်ခဲ့သလား။ | ကုဒ်က ခေတ်မီ API ကို အသုံးပြုသည် သို့မဟုတ် ညှိနှိုင်းရယူသည်ဆိုသည်ကို `2026-07-28` |
| upstream ကိုက်ညီမှုစမ်းသပ်မှု အခြေအနေတစ်ခု အောင်မြင်ခြင်း | server သည် အမည်သတ်မှတ်ထားသော spec လိုအပ်ချက်တစ်ခုကို ဖြည့်ဆည်းသလား။ | သင့် tools များ မှန်ကန်ကြောင်း သို့မဟုတ် သင်မလုပ်ဆောင်ခဲ့သည့် အခြေအနေများ အောင်မြင်ကြောင်း |

ဤ repository သည် CI တွင် ပင်ထိုးထားသော upstream ကိုက်ညီမှုစစ်ဆေးမှုကို လုပ်ဆောင်သည်။
[ကိုက်ညီမှုစစ်ဆေးမှု လမ်းညွှန်](../../.github/conformance/README.md) တွင် အတိအကျအသုံးပြုထားသော
package ဗားရှင်း၊ commit နှင့် စမ်းသပ်မှုအခြေအနေများကို အမည်ဖော်ပြထားပြီး၊ အလုပ်မအောင်မြင်စေရန် ရည်ရွယ်ချက်ရှိရှိ ချို့ယွင်းအောင်ပြုလုပ်ထားသော
server တစ်ခုလည်း ပါဝင်သည်။ ၎င်းကို သင့်ကိုယ်ပိုင် CI အတွက် နမူနာအဖြစ် အသုံးပြုပါ- suite ကို ပင်ထိုးထားပါ၊
မည်သည့်အခြေအနေများကို လုပ်ဆောင်ခဲ့ကြောင်း မှတ်တမ်းတင်ပါ၊ အနုတ်လက္ခဏာ fixture တစ်ခုကိုလည်း ထည့်ထားပါ။

## နားလည်မှုကို စစ်ဆေးပါ

မမှန်ကန်သော tool argument တစ်ခုကို အဘယ်ကြောင့် စမ်းသပ်သနည်း။ မမှန်ကန်သော ထည့်သွင်းချက်က
အောင်မြင်သည့်ရလဒ်ဟု မှားယွင်းမသတ်မှတ်ဘဲ error တစ်ခု ထုတ်ပေးကြောင်း စစ်ဆေးရန်ဖြစ်သည်။

## အနှစ်ချုပ်

အပြန်အလှန် စူးစမ်းလေ့လာရန် Inspector၊ wire အသေးစိတ်များအတွက် raw HTTP နှင့်
ထပ်ခါတလဲလဲ စစ်ဆေးရန် အလိုအလျောက်စမ်းသပ်မှုများကို အသုံးပြုပါ။

## နမူနာများ 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## အခြားရင်းမြစ်များ

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## နောက်တစ်ဆင့်

- နောက်တစ်ခု: [Deployment](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->