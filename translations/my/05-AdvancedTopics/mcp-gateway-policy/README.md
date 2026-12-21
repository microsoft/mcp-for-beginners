# Gateway policy- မည်သည့်တောင်းဆိုချက်ကို gateway က အမှန်တကယ်ပေးပို့သည်ကို ခွင့်ပြုပါ

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP deployment အများအပြားတွင် server ရှေ့၌ gateway ထားရှိကြသည်။ Gateway သည် traffic ကို လမ်းကြောင်းသတ်မှတ်ပေးပြီး၊
နှုန်းကန့်သတ်ကာ ခွင့်ပြုချက်ပေးသည်။ မကြာခဏ JSON ကို ခွဲခြမ်းစိတ်ဖြာခြင်းမပြုဘဲ လုပ်ဆောင်သည်။
2026-07-28 မှစ၍ HTTP client များသည် JSON-RPC method၊ tool သို့မဟုတ် resource အမည်၊
နှင့် ရွေးချယ်ထားသော tool argument များကို HTTP header များထဲသို့ ကူးယူပေးသောကြောင့် gateway များက
ဤလုပ်ငန်းများကို ကုန်ကျစရိတ်နည်းစွာ လုပ်ဆောင်နိုင်သည်။ ထို header များသည် client က ပြောဆိုထားချက်များသာဖြစ်ပြီး အမှန်တရားများ မဟုတ်ပါ။ ဤလက်တွေ့ခန်းတွင်၊
header များသည် body နှင့် ကိုက်ညီကြောင်း သက်သေပြပြီး token ကို အတည်ပြုကာ၊
ထို့နောက် ပေးပို့မည့် token နှင့် body ကို အခြေခံ၍သာ ခွင့်ပြုချက်ပေးမည့် gateway တစ်ခု တည်ဆောက်မည်ဖြစ်ပြီး၊
header တစ်ခုတည်းကို မည်သည့်အခါမျှ အခြေခံမည်မဟုတ်ပါ။

ရုံးအဆောက်အအုံတစ်ခု၏ ဧည့်ကြိုကောင်တာကို စဉ်းစားကြည့်ပါ။ သင့်ဧည့်သည်ကတ်တွင် “Floor 3၊
Sam နှင့် အစည်းအဝေးရှိသည်” ဟု ရေးထားသည်။ လုံခြုံရေးဝန်ထမ်းသည် ကတ်ပါအချက်အလက်ကို
ဧည့်သည်စာရင်းရှိ ကြိုတင်စာရင်းနှင့် ကိုက်ညီမှုရှိမရှိ စစ်ဆေးပြီး သင့် ID ကတ်ကို စစ်ဆေးကာ၊ ကြိုတင်စာရင်းနှင့် ID
ကတ်တို့ကို အခြေခံ၍ ဆုံးဖြတ်သည်။ ကြိုတင်စာရင်းနှင့် မကိုက်ညီသောကတ်ရှိလျှင် ဧည့်ကြိုကောင်တာသို့ ပြန်သွားရမည်ဖြစ်ပြီး၊
ကတ်တစ်ခုတည်းဖြင့် မည်သည့်တံခါးကိုမျှ ဖွင့်မရပါ။

## သင်ယူမှုရည်မှန်းချက်များ

- စစ်ဆေးပါ `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`၊ နှင့် `Mcp-Param-*`
  JSON-RPC body နှင့် တိုက်စစ်ပြီး မကိုက်ညီပါက HTTP 400 ဖြင့် ပယ်ချပါ `-32020`.
- လျှို့ဝှက်မဟုတ်သော tool argument တစ်ခုကို `x-mcp-header`ဖြင့် မှတ်သားပြီး၊ specification က တားမြစ်ထားသော
  မှတ်ချက်များကို သိရှိပါ။
- အထောက်အထားစိစစ်ခြင်းကို (လက်မှတ်၊ ထုတ်ပေးသူ၊ ရည်ရွယ်လက်ခံသူ၊ သက်တမ်းကုန်ဆုံးချိန်) နှင့် သီးခြားထားပါ
  ခွင့်ပြုချက်ပေးခြင်း (scope များ)နှင့် projected header များက ဝင်ရောက်ခွင့်ကို မည်သည့်အခါမျှ မပေးကြောင်း သက်သေပြပါ။
- တစ်ခု `403 insufficient_scope` challenge ကို ပြန်ပေးပြီးနောက် scope များပေါင်းစည်းထားသည့် အစုကို တောင်းခံကာ
  ငြင်းဆိုသည့် အသုံးပြုသူကို ကိုင်တွယ်သည့် ကန့်သတ်ထားသော step-up ကို လုပ်ဆောင်ပါ။
- W3C `traceparent`, `tracestate`ကို ပို့ဆောင်ပြီး၊ `baggage` MCP ချိတ်ဆက်မှုတစ်လျှောက်
  downstream provider ထံသို့ သယ်ဆောင်ကာ လမ်းတစ်လျှောက် အထိခိုက်မခံသော ပစ္စည်းများကို ဖယ်ရှားပါ။
- တုံ့ပြန်ချက်ပျောက်ဆုံးသွားသော write တစ်ခုကို request ID အသစ်နှင့် တူညီသော
  operation key ဖြင့် ပြန်ကြိုးစားပါ၊ သို့မှသာ write သည် တစ်ကြိမ်သာ ဖြစ်ပေါ်မည်။

## ကြိုတင်လိုအပ်ချက်များ

ပြီးမြောက်အောင် လုပ်ဆောင်ပါ [OAuth-protected MCP greeting](../mcp-oauth2-demo/README.md),
[MCP tool request များကို လမ်းကြောင်းသတ်မှတ်ပါ](../mcp-routing/README.md)၊ နှင့်
[Stateless requests and explicit handles](../../03-GettingStarted/17-stateless-core/README.md).
ဤ [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
တွင် ဤလက်တွေ့ခန်းက ဆက်လက်အသုံးပြုမည့် header နှင့် RFC 9207 စစ်ဆေးမှုများကို မိတ်ဆက်ထားသည်။

| ဘာသာစကား | Runtime | သတ်မှတ်ထားသော SDK | ညွှန်ကြားချက်များ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ဖြေရှင်းချက်](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` နှင့် `@modelcontextprotocol/client` 2.4.0 | [TypeScript ဖြေရှင်းချက်](solution/typescript/README.md) |

Cloud subscription၊ အမှန်တကယ် identity provider သို့မဟုတ် production
အထောက်အထားများ မလိုအပ်ပါ။ အားလုံးကို `127.0.0.1` ပေါ်တွင် အလုပ်လုပ်စေပြီး လက်မှတ်ထိုးရန်
သော့ကို ရည်ရွယ်ချက်ရှိရှိ အများမြင်နိုင်အောင် ပြုလုပ်ထားသော local issuer ကို အသုံးပြုသည်၊ ထို့ကြောင့် ပြန်လည်အသုံးမပြုပါနှင့်။ ဤသင်ခန်းစာ၏ အဆုံးရှိ Azure API Management policy
သည် ရွေးချယ်နိုင်သော၊ စမ်းသပ်မထားသည့် အပိုလေ့ကျင့်ခန်းဖြစ်သည်။

## တောင်းဆိုချက် စီးဆင်းပုံ

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

ဖြေရှင်းချက်တစ်ခုစီတွင် တူညီသော အပိုင်းလေးပိုင်းရှိသည်-

| အပိုင်း | Python | TypeScript | လုပ်ဆောင်ပုံ |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | စစ်ဆေးအတည်ပြုခြင်း၊ အထောက်အထားစိစစ်ခြင်း၊ ခွင့်ပြုချက်ပေးခြင်း၊ span မှတ်တမ်းတင်ခြင်းတို့ကို လုပ်ဆောင်ပြီး စစ်ဆေးထားသည့် byte များကို အတိအကျ ပေးပို့သည်။ |
| MCP server | `server.py` | `src/server.ts` | ဖော်ပြပေးသည် `get_forecast(region)` နှင့် `book_slot(operation_key, region, slot)`၊ scope များကို ထပ်မံစစ်ဆေးပြီး provider ကို ခေါ်ဆိုသည်။ |
| Host client | `client.py` | `src/client.ts` | header များကို တူညီအောင် ပို့ခြင်း၊ scope များအတွက် step-up လုပ်ခြင်း၊ trace context ပို့ဆောင်ခြင်းနှင့် ပျောက်ဆုံးတုံ့ပြန်ချက်များကို ဘေးကင်းစွာ ပြန်ကြိုးစားခြင်းတို့ကို လုပ်ဆောင်သည်။ |
| Lab issuer | `tokens.py` | `src/tokens.ts` | HS256 token များကို ထုတ်ပေးစစ်ဆေးပြီး အတု consent နှင့် code အပြန်အလှန်လဲလှယ်မှုကို လုပ်ဆောင်သည်။ |

## လက်တွေ့ခန်းကို စတင်ပါ

မှ [`solution/python`](solution/python/README.md)သတ်မှတ်ထားသော SDK ကို ထည့်သွင်းပြီး
host client ကို လုပ်ဆောင်ပါ။ ၎င်းသည် provider၊ MCP server နှင့် gateway ကို
အခမဲ့ loopback port များတွင် စတင်ပေးသည်။

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

မျှော်မှန်းထားသော output-

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Output | ပြသသည့်အရာ |
| --- | --- |
| `tools/list` | tool နှစ်ခုစလုံးကို ဖယ်ထုတ်မထားသောကြောင့် `x-mcp-header` နှစ်ခုလုံး၏ annotation များသည် မှန်ကန်သည်။ |
| `same_trace` | server ၏ span သည် host ၏ trace ID ကို မျှဝေသည်။ |
| `provider hop` | host က ပေးပို့ခဲ့သည် `tenant=contoso,user.email=alice@example.com`. ခွင့်ပြုစာရင်းတွင် ပါသော `tenant` အဖွဲ့ဝင်သာ provider ထံ ရောက်ရှိခဲ့သည်။ |
| `step-up consent` | token တွင် `forecast:read`ပါရှိသည်။ `book_slot` challenge က `slots:book`ကို တောင်းဆိုခဲ့ပြီး client က နှစ်ခုလုံး၏ ပေါင်းစည်းထားသော scope များကို တောင်းဆိုခဲ့သည်။ |
| `book_slot` | ကြိုတင်စာရင်း အတည်ပြုပြီးနောက် gateway သည် ပထမတုံ့ပြန်ချက်ကို ဖယ်ရှားခဲ့သည်။ ပြန်လည်ကြိုးစားမှုတွင် request ID အသစ်နှင့် တူညီသော operation key ကို သုံးသဖြင့် store သည် ဒုတိယတစ်ခု ထပ်မဖန်တီးဘဲ ကြိုတင်စာရင်းကို ပြန်လည်ပေးပို့ခဲ့သည်။ |

TypeScript ဖြေရှင်းချက်တွင် စမ်းသပ်မှုများသာ ပါဝင်သည်။
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## လမ်းကြောင်းသတ်မှတ်သည့် header များကို body နှင့် တိုက်စစ်ပါ

Streamable HTTP client သည် POST တိုင်းတွင် ဤ header များကို ပေးပို့သည်။ Gateway သည်
JSON ကို ခွဲခြမ်းစိတ်ဖြာခြင်းမပြုဘဲ ၎င်းတို့ကို ဖတ်နိုင်သောကြောင့် အရင်ဆုံး မှန်ကန်ကြောင်း သက်သေပြရမည်။

| Header | Body ရင်းမြစ် | မဖြစ်မနေပါဝင်ရမည့်နေရာ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | တောင်းဆိုချက်တိုင်း |
| `Mcp-Method` | `method` | တောင်းဆိုချက်တိုင်း |
| `Mcp-Name` | `params.name` | `tools/call` နှင့် `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ဥပမာ `tools/list` သို့မဟုတ် `server/discover`ကဲ့သို့ ဘာကိုမျှ အမည်မဖော်ပြသော method တွင်
`Mcp-Name`မရှိသဖြင့် gateway က လက်ခံသည်-

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

မှန်ကန်သော request မှ စတင်ပြီး အချက်တစ်ခုကို ပြောင်းလဲပါက gateway သည် မည်သည့်အရာမျှ
ပေးပို့ခြင်းမပြုမီ ငြင်းပယ်သည်။ ဤအရာများသည်
[2.x security sample](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
က ၎င်း၏ server ထံ ပေးပို့သည့် အလားတူ negative case များဖြစ်သည်-

| မှန်ကန်သော request ကို ပြောင်းလဲပါ | ရလဒ် | Python စမ်းသပ်မှု |
| --- | --- | --- |
| ဖယ်ရှားပါ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ပေးပို့ပါ `Mcp-Method: tools/list` ဖြင့် `tools/call` body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ပေးပို့ပါ `tools/call` မပါဘဲ `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ပေးပို့ပါ `resources/read` ဖြင့် `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ဖယ်ရှားပါ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ပေးပို့ပါ `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ဖြင့် `data.supported` | `test_older_protocol_version_rejected_400_32022` |

အထက်ရှိ မှန်ကန်သော `tools/list` request တွင် `Mcp-Name`မပါသောကြောင့်
`test_tools_list_without_mcp_name_passes`.

အတွက် `resources/read`, `Mcp-Name` URI ကို သယ်ဆောင်သည်၊ ဥပမာ
`Mcp-Name: forecast://regions`. ရိုးရိုး ASCII အဖြစ် သယ်ဆောင်၍မရသော တန်ဖိုးတွင်
ကို `=?base64?...?=` အစားထိုးအမှတ်အသားအဖြစ် သုံးပြီး gateway သည် နှိုင်းယှဉ်မီ ၎င်းကို decode လုပ်သည်။

gateway သည် ၎င်း၏ စစ်ဆေးမှုများကို သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း လုပ်ဆောင်ပြီး အမှားတစ်ခုစီဖြစ်ပါက
မည်သည့်အရာမျှ မပေးပို့မီ request ကို ရပ်တန့်စေသည်-

1. browser request ကို `Origin` (403)(403)၊ JSON မဟုတ်သော body (415)(415) သို့မဟုတ် သတ်မှတ်ထားသည်ထက် ကြီးသော body
   64 KB (413).
2. bearer token ကို အထောက်အထားစိစစ်ပါ (401).
3. JSON-RPC request တစ်ခုကို ခွဲခြမ်းစိတ်ဖြာပါ (`-32700` သို့မဟုတ် `-32600`).
4. ထပ်နေသော routing header၊ မပါရှိသော `MCP-Protocol-Version`
   (`-32020`)သို့မဟုတ် gateway က မထောက်ပံ့သော version ကို ပယ်ချပါ (`-32022`).
5. ကို `Mcp-Method` နှင့် `Mcp-Name` body နှင့် တိုက်စစ်ပါ (`-32020`).
6. gateway policy ထဲတွင် tool သို့မဟုတ် method ကို ရှာဖွေပါ။ စာရင်းမပါသော မည်သည့်အရာမဆို
   403 `access_denied`.
7. တစ်ခုစီကို `Mcp-Param-*` tool argument များနှင့် တိုက်စစ်ပါ (`-32020`).
8. scope များကို စစ်ဆေးပါ (403 `insufficient_scope`).
9. gateway span ကို မှတ်တမ်းတင်ပြီး စစ်ဆေးအတည်ပြုထားသော byte များကို ပေးပို့ပါ။

body နှင့် မကိုက်ညီသော header တစ်ခုသည် HTTP 400 နှင့် JSON-RPC error ကို ဖြစ်စေသည်၊
ဥပမာ-

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## လျှို့ဝှက်မဟုတ်သော argument တစ်ခုကို `Mcp-Param-Region`

ဖြင့် တူညီအောင် ပို့ပါ `Mcp-Param-{Name}`
server တစ်ခုသည် tool argument တစ်ခုကို

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` header ထဲသို့ ကူးယူရန် client များကို တောင်းဆိုနိုင်သည်။ မိုးလေဝသခန့်မှန်းချက်၏ ဒေသသည် လျှို့ဝှက်မဟုတ်သောကြောင့် Python server က ၎င်းကို annotation လုပ်သည်-
`Mcp-Param-Region: north` ထို့နောက် ဤ property schema ကို ပြန်ပေးပြီး client သည် ခေါ်ဆိုမှုတိုင်းတွင်

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

ကို ပေးပို့သည်-
annotation ၏ တန်ဖိုးသည် ဗလာဖြစ်ခြင်း၊ RFC 9110 token မဟုတ်ခြင်း သို့မဟုတ် case မခွဲခြားဘဲ အခြား annotation နှင့် ထပ်နေခြင်းတို့ရှိပါက specification အရ annotation သည် မမှန်ကန်ပါ။
ထို့အပြင် ၎င်းကို `number`, `object`တစ်ခု သို့မဟုတ် `array` parameter၊ သို့မဟုတ် property တစ်ခုတွင်
မှတစ်ဆင့် ရောက်ရှိပါကလည်း မမှန်ကန်ပါ `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
သို့မဟုတ် `$ref`။ မမှန်ကန်သော annotation ရှိသည့် tool ကို client များက ၎င်းတို့၏ tool စာရင်းမှ ဖယ်ရှားရမည်။
Python SDK သည် ထို့ထက်ပို၍ tool ကို မှတ်ပုံတင်ခြင်းမှ ငြင်းပယ်သည်။

> [!IMPORTANT]
> Proxy များ၊ load balancer များနှင့် log များက header တန်ဖိုးများကို မြင်နိုင်သည်။
> စကားဝှက်၊ API key၊ token သို့မဟုတ် ကိုယ်ရေးအချက်အလက်များကို မည်သည့်အခါမျှ annotation မလုပ်ပါနှင့်။ Specification တွင် server များသည်
> **မလုပ်သင့်** ဟု ဖော်ပြထားသည်။

gateway သည်လည်း ၎င်းမသိသော `Mcp-Param-*` header ကို ပေးပို့သည်၊ ၎င်းသည်
specification ၏ လိုအပ်ချက်ဖြစ်သော်လည်း ထို header သည် policy ဆုံးဖြတ်ချက်ကို မည်သည့်အခါမျှ မပြောင်းလဲစေပါ။

## အထောက်အထားစိစစ်ပြီးနောက် body ကို အခြေခံ၍ ခွင့်ပြုချက်ပေးပါ

gateway သည် သီးခြားစစ်ဆေးမှုနှစ်ခုကို လုပ်ဆောင်ပြီး စစ်ဆေးမှုတစ်ခုစီ၏ မအောင်မြင်မှုအတွက်
သီးခြားစမ်းသပ်မှုတစ်ခု ပါရှိသည်။

**အထောက်အထားစိစစ်ခြင်း** သည် “ဘယ်သူက ခေါ်ဆိုနေသလဲ” ဟူသော မေးခွန်းကို ဖြေသည်။ Gateway သည်
လက်မှတ်၊ `iss`, `aud`ကို `exp`နှင့်
ကို စစ်ဆေးသည်။ အခြား issuer မှရရှိသော token သည် scope အားလုံးပါဝင်နေသော်လည်း မအောင်မြင်ဘဲ၊ အခြား resource အတွက် ထုတ်ပေးထားသော token သည်လည်း
ရည်ရွယ်လက်ခံသူသည် ဤ gateway ၏ URL ဖြစ်ရမည်ဖြစ်သောကြောင့် မအောင်မြင်ကာ နှစ်ခုလုံးတွင် 401 `invalid_token`.
ရရှိသည်။ token မပါသော request သည် error code မပါဘဲ 401 ရရှိပြီး၊ ထို့အပြင် `scope` နှင့်
`resource_metadata` ပါဝင်သဖြင့် client သည် ဘယ်နေရာမှ စတင်ရမည်ကို သိနိုင်သည်-

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**ခွင့်ပြုချက်ပေးခြင်း** သည် “ဤခေါ်ဆိုသူသည် body က တောင်းဆိုသည့်အရာကို လုပ်ဆောင်ခွင့်ရှိသလား” ဟူသော မေးခွန်းကို ဖြေသည်။ Gateway သည်
body မှ tool အမည်ကို ဖတ်ယူသည် (header များနှင့် ကိုက်ညီကြောင်း အတည်ပြုပြီးနောက်) နှင့်
လိုအပ်သော scope ကို ရှာဖွေသည်။ `slots:admin` သည် `slots:book`ကို ဆိုလိုသည်၊ အကြောင်းမှာ
server များသည် scope အဆင့်ဆင့်ရှိမှုကို ထည့်သွင်းစဉ်းစားရမည်ဖြစ်သည်။ လိုအပ်သော scope မရှိပါက လုပ်ဆောင်ချက်အတွက် လိုအပ်သည့် scope အားလုံးကို ဖော်ပြသော
challenge တစ်ခုတည်းကို ပြန်ပေးသည်-

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

projected header များသည် ခွင့်ပြုချက်မပေးပါ။ Header များတွင်
`get_forecast` ဟု ဖော်ပြထားသော်လည်း body က `book_slot` ကို ခေါ်ဆိုသော request သည်
scope logic တစ်စုံတစ်ရာ မလုပ်ဆောင်မီ header စစ်ဆေးမှုတွင် မအောင်မြင်သည်။ ခေါ်ဆိုသူ၏ အထောက်အထားသည် token ၏ `sub`
claim မှသာ ရရှိသည်။ Gateway သည် `clientInfo` ကို လျစ်လျူရှုပြီး ခွင့်ပြုစာရင်းထဲရှိ
header များကိုသာ ပေးပို့သဖြင့် `X-User: admin` ကဲ့သို့သော header သည် server ထံ မရောက်ပါ။

MCP server သည် တူညီသော token ကို ထပ်မံစစ်ဆေးပြီး scope များကို ပြန်စစ်ဆေးသဖြင့် gateway ကို ကျော်လွန်သည့် request သည်လည်း
token က ခွင့်ပြုထားသည်ထက် ပိုမိုလုပ်ဆောင်နိုင်မည်မဟုတ်ပါ။
server က provider ကို ခေါ်ဆိုသည့်အခါ အသုံးပြုသူ၏ token ကို ဘယ်တော့မှမသုံးဘဲ ၎င်း၏ကိုယ်ပိုင် credential ကို အသုံးပြုသည်။

## scope မရှိသည့်အခါ အဆင့်မြှင့်တောင်းခံပါ

host သည် `403 insufficient_scope`ကို လက်ခံရရှိသည့်အခါ ၎င်းသည်-

1. ကို ဖတ်ယူသည် `scope` challenge မှ
2. ယခင်က တောင်းဆိုထားသော scope များနှင့် challenge တွင် ဖော်ပြထားသော scope များကို ပေါင်းစည်း၍ တောင်းဆိုသည်။ Python တွင်
   မှ `union_scopes()` ကို `mcp.client.auth.utils` က လုပ်ဆောင်ပေးသည်။
3. consent လုပ်ငန်းစဉ်ကို လုပ်ဆောင်သည်။ လက်တွေ့ခန်း၏ issuer သည် စမ်းသပ်မှုက ခွင့်ပြုခြင်း၊ ငြင်းဆိုခြင်း သို့မဟုတ် scope အချို့ကိုသာ ခွင့်ပြုခြင်းတို့ သတ်မှတ်နိုင်သော consent callback ကို ခေါ်ဆိုသည်။
   Runs consent. The lab issuer calls a consent callback that a test can set to approve, refuse, or grant only some scopes.
4. စစ်ဆေးအတည်ပြုသည် `iss` မှတ်တမ်းတင်ထားသော issuer နှင့် authorization response ကို တိုက်စစ်၍
   code ကို လဲလှယ်မရယူမီ (RFC 9207).
5. မူလတောင်းဆိုချက်ကို token အသစ်နှင့် request ID အသစ်ဖြင့် တစ်ကြိမ် ပြန်လည်ကြိုးစားသည်။

client သည် server နှင့် operation တစ်ခုစီအတွက် step-up တစ်ကြိမ်သာ ခွင့်ပြုသည်။ အသုံးပြုသူက
ငြင်းဆိုပါက client သည် `StepUpDeclined`ကို ထုတ်ပေးပြီး၊ ရှိပြီးသား token ကို ဆက်လက်အသုံးပြုကာ
ထို operation အတွက် ထပ်မံအတည်ပြုခိုင်းခြင်း မပြုပါ။ ယခင် token က ခွင့်ပြုပြီးသား ခေါ်ဆိုမှုများသည်
ဆက်လက်အလုပ်လုပ်သည်။ issuer က scope အချို့ကိုသာ ခွင့်ပြုပါက ပြန်လည်ကြိုးစားမှု
ထပ်မံမအောင်မြင်ဘဲ client သည် ထပ်ခါတလဲလဲ မလုပ်တော့ဘဲ ရပ်တန့်သည်။

> [!NOTE]
> ဤ lab issuer တွင် browser redirect၊ PKCE၊ discovery သို့မဟုတ် client
> registration မရှိပါ။ ၎င်းသည် consent၊ scope ပေါင်းစည်းမှု၊ `iss`နှင့် ပြန်လည်ကြိုးစားမှု ယုတ္တိကိုသာ ပြသသည်။ အပြည့်အစုံ authorization code flow အတွက်
> အပြည့်အစုံရှိသော [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> သို့မဟုတ် အမှန်တကယ် identity provider ကို အသုံးပြုပါ။

## MCP အဆင့်ကူးတစ်လျှောက် trace ကို သယ်ဆောင်ခြင်း

host သည် request ၏ `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

တွင် W3C trace context ကို ထည့်သွင်းသည်။ အဆင့်ကူးတိုင်းသည် trace ID တူညီပြီး span ID အသစ်ဖြင့် child span တစ်ခုကို စတင်သည်။

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway နှင့် server span များသည် sibling များဖြစ်သည်၊ အကြောင်းမှာ gateway က
body ကို ပြောင်းလဲခြင်းမရှိဘဲ ဆက်လွှဲပေးသောကြောင့်၊ `_meta.traceparent` သည် host span ကို ဆက်လက်ညွှန်းနေသည်။
gateway ကို server ၏ parent ဖြစ်စေရန်၊ ၎င်းက စစ်ဆေးပြီးခါစ body ကို ပြန်လည်ရေးသားရမည်ဖြစ်သည်။
စစ်ဆေးခဲ့သည်။

provider အဆင့်ကူးတွင် server သည် ပုံမှန် HTTP header များထဲ၌ trace ကို ပေးပို့သည်။ ၎င်းသည်
ပေးပို့သည် `tracestate` ကို `traceparent` parse လုပ်ထားမှသာ၊ ထို့ပြင်
ခွင့်ပြုစာရင်းထဲရှိ baggage key များကိုသာ ထားရှိသည်။ semicolon ဖြင့် ခွဲထားသော member property များကို
key ခွင့်ပြုစာရင်းက ထို property များကို ခွင့်မပြုသောကြောင့် ဖယ်ရှားသည်။ ထိုသို့ဖြင့်
`user.email` ကို သီးခြား member အဖြစ်လည်းကောင်း၊ `tenant`ပေါ်ရှိ property အဖြစ်လည်းကောင်း ဖယ်ရှားသည်။ ပုံစံမမှန်သော
`traceparent` ကြောင့် call မအောင်မြင်ပါ။ server သည် trace အသစ်တစ်ခုကို စတင်ပြီး
`tracestate`ကို W3C Trace Context လိုအပ်ချက်အတိုင်း ဖယ်ရှားသည်။

## တုံ့ပြန်ချက်ပျောက်ဆုံးမှုမှ ပြန်ကြိုးစားရာတွင် side effect ဒုတိယအကြိမ် မဖြစ်စေခြင်း

2026-07-28 တွင် response stream ပျက်နေသဖြင့် လုပ်ဆောင်ဆဲ request ပျောက်ဆုံးသွားသည်။
ပြန်လည် `Last-Event-ID` လုပ်ဆောင်ခြင်း မရှိပါ။ client သည် request ID အသစ်ဖြင့် request ကို ထပ်ပို့ရမည်ဖြစ်သောကြောင့်
သင့် application သည် ပြန်လည်ကြိုးစားမှုကို ဘေးကင်းစေရမည်။

စမ်းသပ်ရေး gateway သည် `book_slot` call ကို ပေးပို့ပြီး booking ကို commit လုပ်ခွင့်ပြုကာ
ထို့နောက် event stream အလွတ်တစ်ခုကို ပြန်ပေးသည်။ client သည် တုံ့ပြန်ချက်မရရှိသဖြင့်
`ResponseLost`ကို ထုတ်ပေးသည်။ ထို့နောက်
`operation_key`တူညီသော argument များ၊
တူညီသော `replayed: true`
အပါအဝင်ကို JSON-RPC ID အသစ်ဖြင့် ပို့သည်။ booking store သည် caller
နှင့် operation key ကို အခြေခံ၍ မှတ်တမ်းတင်ထားသဖြင့် ထပ်မံ booking မလုပ်ဘဲ ပထမ booking ကို ပြန်ပေးသည်။ ကိုက်ညီသော test တစ်ခုက key အသစ်ဖြင့် booking နှစ်ကြိမ် ဖြစ်နိုင်ကြောင်း ပြသပြီး၊ အခြား test တစ်ခုက key တူသော်လည်း argument မတူလျှင် မအောင်မြင်ကြောင်း ပြသသည်။

> [!TIP]
> အသုံးပြုသူ၏ ရည်ရွယ်ချက်တစ်ခုစီအတွက် ပထမအကြိမ်မကြိုးစားမီ operation key ကို တစ်ကြိမ်သာ ဖန်တီးပြီး
> ထိုရည်ရွယ်ချက်ကို ပြန်လည်ကြိုးစားမှုတိုင်းတွင် ပြန်လည်အသုံးပြုပါ။

## စံသတ်မှတ်ချက်လိုအပ်ချက်များနှင့် lab လက်တွေ့လုပ်ဆောင်ချက်

| စည်းမျဉ်း | အဆင့် | ရင်းမြစ် | Lab အထောက်အထား |
| --- | --- | --- | --- |
| request တိုင်းတွင် `Mcp-Method` ကို ပို့ပြီး `Mcp-Name` တွင် `tools/call`, `resources/read`ကို ပို့ပါ၊ ထို့ပြင် `prompts/get` | မဖြစ်မနေ | [ပုံမှန် request header များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | routing စမ်းသပ်မှုများ |
| routing header မရှိခြင်း သို့မဟုတ် မကိုက်ညီခြင်းကို 400 ဖြင့် ပယ်ချပြီး `-32020` | မဖြစ်မနေ လုပ်ရမည် | [server စစ်ဆေးအတည်ပြုမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | routing စမ်းသပ်မှုများ |
| mirror လုပ်ထားသော header များကို အားကိုးသည့် intermediary သည် ဗားရှင်းမရှိခြင်း သို့မဟုတ် ဗားရှင်းဟောင်းခြင်းကို ပယ်ချသည် | လုပ်သင့်သည် | [server စစ်ဆေးအတည်ပြုမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ဗားရှင်း စမ်းသပ်မှုများ |
| server များသည် parameter များကို annotation ထည့်နိုင်ပြီး၊ client များက ၎င်းတို့ကို mirror လုပ်ကာ annotation မမှန်သော tool များကို ဖယ်ရှားသည် | လုပ်နိုင်သည် / မဖြစ်မနေ လုပ်ရမည် | [tool parameter များမှ စိတ်ကြိုက် header များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` စမ်းသပ်မှုများ |
| အရေးကြီးသော parameter များကို annotation မထည့်ပါနှင့် | မလုပ်သင့်ပါ | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` သည် annotation ထည့်ထားသော တစ်ခုတည်းသော တန်ဖိုးဖြစ်သည် |
| header တန်ဖိုးများကို body နှင့် တိုက်စစ်ပြီး အသိအမှတ်မပြုသော `Mcp-Param-*` header များကို ပေးပို့ပါ | မဖြစ်မနေ လုပ်ရမည် | [စိတ်ကြိုက် header များအတွက် server အပြုအမူ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` စမ်းသပ်မှုများ |
| ကို စစ်ဆေးအတည်ပြုပြီး `Origin` header ကို စစ်ဆေးကာ မမှန်ပါက 403 ဖြင့် ပယ်ချပါ | မဖြစ်မနေ လုပ်ရမည် | [လုံခြုံရေးနှင့် endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin စမ်းသပ်မှု |
| token audience ကို စစ်ဆေးအတည်ပြုပြီး မမှန်သော သို့မဟုတ် သက်တမ်းကုန် token အတွက် 401 ပြန်ပေးပါ | မဖြစ်မနေ လုပ်ရမည် | [token ကို ကိုင်တွယ်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | အထောက်အထားစစ်ဆေးမှု စမ်းသပ်မှုများ |
| client ၏ token ကို အထက်ပိုင်း API သို့ မပေးပို့ပါနှင့် | မလုပ်ရ | [လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | provider အထောက်အထား စမ်းသပ်မှု |
| 403 ကို `insufficient_scope`, `scope`ဖြင့် ပြန်ပေးပြီး `resource_metadata`လိုအပ်သော scope အားလုံးကို challenge တစ်ခုတည်းတွင် ဖော်ပြပါ | လုပ်သင့်သည် | [runtime တွင် scope မလုံလောက်မှုဆိုင်ရာ အမှားများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | scope စမ်းသပ်မှုများ |
| scope အဆင့်ဆင့် ဆက်နွယ်မှုများကို ထည့်သွင်းစဉ်းစားပါ | မဖြစ်မနေ လုပ်ရမည် | [step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` စမ်းသပ်မှု |
| scope များ၏ ပေါင်းစည်းမှုကို တောင်းဆိုပါ၊ အများဆုံး အကြိမ်အနည်းငယ်သာ ပြန်ကြိုးစားပါ၊ ကြိုးစားမှုများကို မှတ်တမ်းတင်ပါ | လုပ်သင့်သည် | [step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | step-up စမ်းသပ်မှုများ |
| ရှိနေပါက `iss` code ကို လဲလှယ်မရယူမီ စစ်ဆေးအတည်ပြုပါ | မဖြစ်မနေ လုပ်ရမည် | [authorization response ကို စစ်ဆေးအတည်ပြုခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 စမ်းသပ်မှုများ |
| ရှိပါက `traceparent`, `tracestate`ကို ပို့ပြီး `baggage` W3C format များကို လိုက်နာပါ | မဖြစ်မနေ လုပ်ရမည် | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | trace စမ်းသပ်မှုများ |
| ပျက်နေသော stream မှ request ကို request ID အသစ်ဖြင့် ပြန်လည်ပို့ပါ | မဖြစ်မနေ လုပ်ရမည် | [ပြောင်းလဲမှုမှတ်တမ်း အချက် 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | တုံ့ပြန်ချက်ပျောက်ဆုံးမှု စမ်းသပ်မှုများ |
| မသိသော tool များကို ပယ်ချပါ၊ ပေးပို့မည့် header များကို ခွင့်ပြုစာရင်းဖြင့် ကန့်သတ်ပါ၊ baggage ကို စစ်ထုတ်ပါ၊ operation key ကို အသုံးပြုပါ | လက်တွေ့လုပ်ဆောင်ချက် | ဤ lab | စမ်းသပ်မှုအုပ်စုအားလုံး |

## စစ်ဆေးချက်များကို Azure API Management နှင့် ချိတ်ဆက်ဖော်ပြခြင်း (ရွေးချယ်နိုင်သည်)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) သည် တူညီသော စစ်ဆေးချက်များကို Azure API
Management policy အဖြစ် အကြမ်းဖျဉ်းဖော်ပြထားပြီး၊ အောက်ပါအတိုင်း လုပ်ဆောင်သည်။
[APIM နယ်နိမိတ်ကို ပြင်ဆင်သတ်မှတ်ခြင်း](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
၎င်းသည် `validate-jwt` ကို အသုံးပြု၍ authentication လုပ်ကာ body ကို parse လုပ်ပြီး
`preserveContent: true`ကို တိုက်စစ်ကာ `Mcp-Method`, `Mcp-Name`ကိုလည်း
`Mcp-Param-Region` body နှင့် တိုက်စစ်သည်၊ စစ်ဆေးအတည်ပြုထားသော token မှ scope များကို စစ်ဆေးပြီး
ကို အသုံးပြု၍ request ကို ဆက်လက်ပေးပို့သည်။ `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` သည် စမ်းသပ်မထားသော ရွေးချယ်စရာတစ်ခုသာ ဖြစ်သည်။ ၎င်းကို deploy လုပ်ခြင်း သို့မဟုတ် run လုပ်ခြင်း မရှိပါ။
> ၎င်းကို အားကိုးခြင်းမပြုမီ ထုတ်လုပ်မှုမဟုတ်သော API Management instance တစ်ခုတွင် စမ်းသပ်ပါ။
> Python နှင့် TypeScript စမ်းသပ်မှုများသည် ကိုးကားရမည့် အပြုအမူဖြစ်သည်။

## သတိပြုမိမည့် SDK ကွာခြားချက်များ

- **မမှန်သော annotation များ:** Python သည် `InvalidSignature` ကို register လုပ်သောအခါ
  error ထုတ်ပေးသည်။ TypeScript 2.4.0 သည် သတိပေးချက်ကို log မှတ်တမ်းတင်ပြီး tool ကို မည်သို့ပင်ဖြစ်စေ register လုပ်သောကြောင့်
  TypeScript test သည် gateway ၏ ကိုယ်ပိုင် annotation scanner ကို စစ်ဆေးသည်။
- **Routing စစ်ဆေးမှုများ:** Python ၏ `classify_inbound_request()` သည် `Mcp-Name`.
  TypeScript SDK သည် ၎င်း၏ ရှိ/မရှိနှင့် အမည် စစ်ဆေးမှုများကို အတွင်းပိုင်းတွင်သာ လုပ်ဆောင်သောကြောင့်
  `src/gateway.ts` ၎င်းတို့ကို ကိုယ်တိုင်လုပ်ဆောင်သည်။
- **token မရှိသည့်အခါ challenge:** token မရှိပါက lab gateway နှစ်ခုစလုံးသည် error code မပို့ပါ။ ၎င်းသည် RFC 6750 အပိုင်း 3.1 တွင် အကြံပြုထားသည့်အတိုင်းဖြစ်သည်။ TypeScript SDK ၏
  ကိုယ်ပိုင်
  သည် `requireBearerAuth` ထည့်ပေးသည် `invalid_token`.
- **Topology:** Python သည် gateway၊ server နှင့် provider ကို loopback listener သုံးခုအဖြစ် လုပ်ဆောင်သည်။
  TypeScript သည် loopback ပေါ်တွင် gateway တစ်ခုတည်းကိုသာ လုပ်ဆောင်ပြီး
  server နှင့် provider ကို process အတွင်း ခေါ်ဆိုသည်။

## အပြုအမူကို စစ်ဆေးအတည်ပြုခြင်း

Python တွင် `test_gateway.py`၌ test 44 ခုရှိပြီး TypeScript တွင်
`test/gateway.test.ts`၌ test 27 ခုရှိသည်။ ၎င်းတို့သည် offline ဖြစ်ပြီး ယာယီ loopback port များကို အသုံးပြုသည်။

| စံသတ်မှတ်ချက် | Python test | TypeScript test |
| --- | --- | --- |
| မှန်ကန်သော request တွင် `Mcp-Name` မပါဘဲ ဖြတ်သန်းသည် | `test_tools_list_without_mcp_name_passes` | "tools/Mcp-Name မပါဘဲ list လုပ်ခြင်း ဖြတ်သန်းသည်" |
| `Mcp-Name` သည် URI ဖြစ်သည် `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | မကူးပြောင်းထားပါ |
| မရှိခြင်း သို့မဟုတ် မကိုက်ညီသော `Mcp-Method` သည် 400 ရရှိပြီး `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method မရှိပါက 400 နှင့် -32020 ဖြင့် ပယ်ချသည်", "body နှင့် မကိုက်ညီသော Mcp-Method ကို ပယ်ချသည်" |
| မရှိခြင်း သို့မဟုတ် မကိုက်ညီသော `Mcp-Name` ကို ပယ်ချပြီး ထပ်ဆင့်ပို့ခြင်း မပြုပါ | `test_missing_mcp_name_on_tools_call_rejected` | "body နှင့် မကိုက်ညီသော Mcp-Name ကို ပယ်ချပြီး ထပ်ဆင့်ပို့ခြင်း မပြုပါ", "Mcp-Name မပါသော tools/call ကို ပယ်ချပြီး ထပ်ဆင့်ပို့ခြင်း မပြုပါ" |
| Protocol ဗားရှင်းကို စစ်ဆေးသည် | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "protocol ဗားရှင်းမရှိပါက -32020 ဖြစ်ပြီး၊ ဗားရှင်းဟောင်းပါက -32022 ဖြစ်သည်" |
| ထပ်နေသော header များ၊ `Origin`နှင့် GET ကို ပယ်ချသည် | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "ထပ်နေသော routing header ကို ပယ်ချသည်" |
| မှန်ကန်သော `Mcp-Param-Region` annotation ကို mirror လုပ်ပြီး စစ်ဆေးအတည်ပြုသည် | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "ဖော်ပြထားသော schema တွင် x-mcp-header ပါဝင်ပြီး SDK client က ၎င်းကို mirror လုပ်သည်" |
| မမှန်သော annotation ကို ပယ်ချသည် | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "မှန်ကန်သောနှင့် မမှန်ကန်သော x-mcp-header annotation များ" |
| header နှင့်/body မကိုက်ညီခြင်း သို့မဟုတ် `Mcp-Param` header မရှိခြင်းကို ပယ်ချသည် | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "body နှင့် မကိုက်ညီသော Region header ကို ပယ်ချပြီး ထပ်ဆင့်ပို့ခြင်း မပြုပါ", "Region header မရှိပါက ပယ်ချသည်" |
| အသိအမှတ်မပြုသော `Mcp-Param` header ကို ပေးပို့သော်လည်း မည်သည့်ခွင့်ပြုချက်မျှ မပေးပါ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | မကူးပြောင်းထားပါ |
| Authentication: token မရှိခြင်း၊ issuer၊ audience၊ သက်တမ်းကုန်ဆုံးမှု၊ signature | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token မရှိပါက resource metadata ပါဝင်ပြီး error code မပါသော 401 ရရှိသည်", "scope အားလုံးပါရှိသော်လည်း မှားယွင်းသော issuer မှ token ဖြစ်ပါက 401 ရရှိသည်", "အခြား resource အတွက် token ဖြစ်ပါက 401 ရရှိသည်", "သက်တမ်းကုန် token ဖြစ်ပါက 401 ရရှိသည်" |
| Authorization: scope များကို issuer နှင့် သီးခြားထားသည် | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope မရှိပါက 403 ရရှိသည် insufficient_scope တောင်းဆိုရမည့် scope နှင့်အတူ" |
| ခန့်မှန်းထားသော header များနှင့် `clientInfo` သည် authorization မပေးပါ | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "ခန့်မှန်းထားသော header များသည် authorization မပေးပါ- header က ခွင့်ပြုထားသော tool တစ်ခုကို ညွှန်းသော်လည်း body က အခြားတစ်ခုကို ညွှန်းသည်", "identity ကို clientInfo သို့မဟုတ် header မှမဟုတ်ဘဲ token မှ ရယူသည်" |
| server သည် scope များကို ထပ်မံစစ်ဆေးသည် | `test_server_rechecks_scope_when_gateway_bypassed` | "gateway ကို ကျော်သွားသည့်အခါ server သည် scope များကို ထပ်မံစစ်ဆေးသည်" |
| Step-up: challenge၊ consent၊ scope ပေါင်းစည်းမှု၊ တစ်ကြိမ် ပြန်ကြိုးစားခြင်း | `test_step_up_challenge_consent_union_and_single_retry` | "challenge၊ consent၊ scope ပေါင်းစည်းမှုနှင့် တစ်ကြိမ်ပြန်ကြိုးစားခြင်း" |
| Step-up ကို ငြင်းဆိုပါက ရှိပြီးသား access ကို ဆက်ထိန်းထားပြီး ထပ်ခါတလဲလဲ မလုပ်ပါ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "ငြင်းဆိုပါက ရှိပြီးသား access ကို ဆက်ထိန်းထားပြီး ထပ်ခါတလဲလဲ မလုပ်ပါ" |
| Step-up ပြန်လည်ကြိုးစားမှုများကို ကန့်သတ်ထားသည် | `test_step_up_bounded_when_issuer_grants_subset` | "issuer က scope အချို့ကိုသာ ခွင့်ပြုသောအခါ ပြန်လည်ကြိုးစားမှုများကို ကန့်သတ်ထားသည်" |
| RFC 9207 `iss` ကို code လဲလှယ်မှုမတိုင်မီ စစ်ဆေးအတည်ပြုသည် | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss မှားနေခြင်း သို့မဟုတ် မရှိခြင်းသည် token လဲလှယ်မှုမတိုင်မီ လုပ်ဆောင်မှုကို ရပ်တန့်စေသည်" |
| provider သို့ ပို့ရာတွင် trace ID တူညီပြီး parent ချိတ်ဆက်မှု မှန်ကန်သည် | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "trace ID တူညီခြင်း၊ span ID အသစ်များ၊ tracestate ကို ထိန်းသိမ်းခြင်း၊ အရေးကြီးသော baggage ကို ဖယ်ရှားခြင်း" |
| `tracestate` ကို ထိန်းသိမ်းထားပြီး၊ အရေးကြီးသော baggage ကို ဖယ်ရှားကာ user token ကို ထပ်ဆင့်မပို့ပါ | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "trace ID တူညီခြင်း၊ span ID အသစ်များ၊ tracestate ကို ထိန်းသိမ်းခြင်း၊ အရေးကြီးသော baggage ကို ဖယ်ရှားခြင်း" |
| ပုံစံမမှန်သော `traceparent` သည် trace အသစ်တစ်ခုကို စတင်စေသည် | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent ပုံစံမမှန်ပါက call မအောင်မြင်စေဘဲ trace အသစ်တစ်ခုကို စတင်သည်" |
| တုံ့ပြန်ချက်ပျောက်ဆုံးခြင်း- ID အသစ်၊ key တူညီခြင်း၊ side effect တစ်ကြိမ်၊ `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "request ID အသစ်၊ operation key တူညီခြင်း၊ booking တစ်ခု" |
| ပြန်လည်ကြိုးစားရန် မကျန်တော့ဘဲ တုံ့ပြန်ချက် ပျောက်ဆုံးသွားပါက ဖြစ်ပေါ်စေသည် `ResponseLost` | `test_fresh_key_retry_would_double_book` | “ပြန်လည်ကြိုးစားမှုများ ကုန်ဆုံးသွားသောအခါ တုံ့ပြန်ချက် ပျောက်ဆုံးမှုကို ResponseLost အဖြစ် ဖော်ပြသည်” |
| သော့အသစ်တစ်ခုဖြင့် နှစ်ကြိမ်စာရင်းသွင်းနိုင်ပြီး၊ အကြောင်းပြချက်အသစ်များနှင့်အတူ သော့ဟောင်းကို ပြန်သုံးပါက မအောင်မြင်ပါ | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | မပြောင်းရွှေ့ရသေးပါ |
| မှတ်တမ်းတင်ထားသော သရုပ်ပြရလဒ်နှင့် ကိုက်ညီသည် | `test_documented_demo_output` | မသက်ဆိုင်ပါ |

## ဤလက်တွေ့လေ့ကျင့်ခန်းတွင် မပါဝင်သည့်အရာများ

- တကယ့် identity provider၊ ဘရောက်ဆာ redirect များ၊ PKCE၊ authorization server
  ရှာဖွေတွေ့ရှိမှု၊ client မှတ်ပုံတင်ခြင်းနှင့် refresh token များ။
- OpenTelemetry SDK နှင့် exporter တစ်ခု။ ဤလက်တွေ့လေ့ကျင့်ခန်းတွင် span များကို မှတ်ဉာဏ်ထဲ၌ မှတ်တမ်းတင်ထားသဖြင့် စမ်းသပ်မှုများက
  ၎င်းတို့ကို စစ်ဆေးအတည်ပြုနိုင်သည်။
- gateway ရှိ တုံ့ပြန်ချက်များကို cache လုပ်ခြင်း။ ရလဒ်တစ်ခုစီ၏ `cacheScope` မတိုင်မီ
  မျှဝေသုံးစွဲသော ကြားခံစနစ်တစ်ခုက ၎င်းကို cache လုပ်သည်။
- Tasks extension၊ rate limiting နှင့် ထုတ်လုပ်ရေးပတ်ဝန်းကျင်အတွက် သော့စီမံခန့်ခွဲမှု။

## ရင်းမြစ်မူလဇာစ်မြစ်

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`နှင့်
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (မမှန်ကန်သော `x-mcp-header` မှတ်ပုံတင်ချိန်တွင်) နှင့်
  `src/mcp/client/auth/utils.py` (`union_scopes` နှင့်
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) နှင့်
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ဤလက်တွေ့လေ့ကျင့်ခန်း၏ နည်းလမ်းများသည် `02-Security/samples/cimd-dcr-auth` ဤ
  repository ရှိ နည်းလမ်းများအတိုင်း လိုက်နာထားပြီး ၎င်းကို မပြောင်းလဲထားပါ။
- [Streamable HTTP သယ်ယူပို့ဆောင်ရေး](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ခွင့်ပြုချက်အတည်ပြုခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  နှင့် [2026-07-28 ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)နှင့်
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

သို့ ပြန်သွားရန် [အဆင့်မြင့်အကြောင်းအရာ သင်ခန်းစာများ](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->