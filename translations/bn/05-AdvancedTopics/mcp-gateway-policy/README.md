# গেটওয়ে নীতি: গেটওয়ে যে অনুরোধটি সত্যিই ফরওয়ার্ড করে, সেটির অনুমোদন দিন

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

অনেক MCP স্থাপনার ক্ষেত্রে সার্ভারের সামনে একটি গেটওয়ে থাকে। গেটওয়েটি ট্র্যাফিক রাউট করে,
রেট-লিমিট নির্ধারণ করে এবং অনুমোদন দেয়—প্রায়ই JSON পার্স না করেই।
2026-07-28 থেকে, HTTP ক্লায়েন্টরা JSON-RPC পদ্ধতি, টুল বা রিসোর্সের নাম,
এবং নির্বাচিত টুল আর্গুমেন্টগুলো HTTP হেডারে কপি করে, যাতে গেটওয়েগুলো
সহজে এসব কাজ করতে পারে। এই হেডারগুলো ক্লায়েন্টের করা দাবি, তথ্য নয়। এই ল্যাবে,
আপনি এমন একটি গেটওয়ে তৈরি করবেন, যা প্রমাণ করে হেডারগুলো বডির সঙ্গে মেলে, টোকেনকে
প্রমাণীকরণ করে, তারপর ফরওয়ার্ড করা টোকেন ও বডির ভিত্তিতে অনুমোদন দেয়—কখনোই শুধু
হেডারের ভিত্তিতে নয়।

একটি অফিস ভবনের অভ্যর্থনা ডেস্কের কথা ভাবুন। আপনার ভিজিটর স্টিকারে লেখা আছে “৩য় তলা,
স্যামের সঙ্গে মিটিং।” নিরাপত্তারক্ষী দেখে স্টিকারটি ভিজিটর লগের বুকিংয়ের সঙ্গে মেলে কি না,
আপনার পরিচয়পত্র পরীক্ষা করে, তারপর বুকিং ও পরিচয়পত্রের ভিত্তিতে সিদ্ধান্ত নেয়।
বুকিংয়ের সঙ্গে না-মেলা স্টিকার আপনাকে আবার অভ্যর্থনা ডেস্কে পাঠায়,
আর শুধু স্টিকার দেখিয়ে কখনোই কোনো দরজা খোলা যায় না।

## শেখার উদ্দেশ্য

- যাচাই করুন `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`এবং `Mcp-Param-*`
  JSON-RPC বডির সঙ্গে মিলিয়ে, আর অমিল হলে HTTP 400 দিয়ে প্রত্যাখ্যান করুন এবং `-32020`.
- গোপন নয় এমন একটি টুল আর্গুমেন্টে টীকা যোগ করুন `x-mcp-header`; এবং শনাক্ত করুন
  স্পেসিফিকেশন যে টীকাগুলো নিষিদ্ধ করেছে।
- প্রমাণীকরণকে আলাদা রাখুন (স্বাক্ষর, ইস্যুকারী, অডিয়েন্স, মেয়াদোত্তীর্ণতা) থেকে
  অনুমোদন (স্কোপ); এবং প্রমাণ করুন যে প্রক্ষেপিত হেডার কখনোই প্রবেশাধিকার দেয় না।
- একটি `403 insufficient_scope` চ্যালেঞ্জ ফেরত দিন, তারপর সীমাবদ্ধ স্টেপ-আপ চালান, যা
  স্কোপগুলোর সম্মিলিত সেট চায় এবং ব্যবহারকারী প্রত্যাখ্যান করলে তা সামলায়।
- W3C `traceparent`, `tracestate`এবং `baggage` MCP হপ পেরিয়ে একটি
  ডাউনস্ট্রিম প্রোভাইডারের কাছে বহন করুন, আর পথে সংবেদনশীল অতিরিক্ত তথ্য বাদ দিন।
- নতুন অনুরোধ আইডি এবং একই
  অপারেশন কী ব্যবহার করে এমন একটি লেখার অনুরোধ আবার চেষ্টা করুন, যাতে লেখাটি একবারই ঘটে।

## পূর্বশর্ত

সম্পন্ন করুন [OAuth-সুরক্ষিত MCP অভিবাদন](../mcp-oauth2-demo/README.md),
[MCP টুল অনুরোধ রাউট করুন](../mcp-routing/README.md)এবং
[স্টেটলেস অনুরোধ ও সুস্পষ্ট হ্যান্ডেল](../../03-GettingStarted/17-stateless-core/README.md).
নমুনা [CIMD অনুমোদন](../../02-Security/samples/cimd-dcr-auth/README.md)
এই ল্যাবের ভিত্তি হিসেবে ব্যবহৃত হেডার ও RFC 9207 যাচাইয়ের পরিচয় করিয়ে দেয়।

| ভাষা | রানটাইম | পিন করা SDK | নির্দেশনা |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python সমাধান](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` এবং `@modelcontextprotocol/client` 2.4.0 | [TypeScript সমাধান](solution/typescript/README.md) |

আপনার ক্লাউড সাবস্ক্রিপশন, প্রকৃত পরিচয় প্রদানকারী বা প্রোডাকশন
ক্রেডেনশিয়ালের দরকার নেই। সবকিছু চলে `127.0.0.1` স্থানীয় ইস্যুকারীর সঙ্গে, যার স্বাক্ষর
কী ইচ্ছাকৃতভাবেই সর্বজনীন, তাই এটি কখনোই পুনর্ব্যবহার করবেন না। এই পাঠের শেষে থাকা Azure API Management নীতিটি
ঐচ্ছিক এবং পরীক্ষিত নয়—এটি বাড়তি অনুশীলন।

## অনুরোধ কীভাবে প্রবাহিত হয়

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

প্রতিটি সমাধানে একই চারটি অংশ রয়েছে:

| অংশ | Python | TypeScript | এর কাজ |
| --- | --- | --- | --- |
| গেটওয়ে | `gateway.py` | `src/gateway.ts` | যাচাই করে, প্রমাণীকরণ ও অনুমোদন দেয়, একটি স্প্যান রেকর্ড করে, এবং যাচাই করা হুবহু বাইট ফরওয়ার্ড করে। |
| MCP সার্ভার | `server.py` | `src/server.ts` | প্রকাশ করে `get_forecast(region)` এবং `book_slot(operation_key, region, slot)`, স্কোপ আবার যাচাই করে, এবং প্রোভাইডারকে কল করে। |
| হোস্ট ক্লায়েন্ট | `client.py` | `src/client.ts` | হেডার প্রতিফলিত করে, স্কোপ স্টেপ-আপ করে, ট্রেস কনটেক্সট প্রচার করে এবং হারানো প্রতিক্রিয়া নিরাপদে আবার চেষ্টা করে। |
| ল্যাব ইস্যুকারী | `tokens.py` | `src/tokens.ts` | HS256 টোকেন তৈরি ও যাচাই করে, এবং একটি নকল সম্মতি ও কোড বিনিময় চালায়। |

## ল্যাব চালান

থেকে [`solution/python`](solution/python/README.md), পিন করা SDK ইনস্টল করুন এবং
হোস্ট ক্লায়েন্ট চালান। এটি প্রোভাইডার, MCP সার্ভার এবং গেটওয়েটি
ফ্রি লুপব্যাক পোর্টে চালু করে।

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

প্রত্যাশিত আউটপুট:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| আউটপুট | এটি যা দেখায় |
| --- | --- |
| `tools/list` | কোনো টুলই বাদ পড়েনি, তাই দুটিরই `x-mcp-header` টীকা বৈধ। |
| `same_trace` | সার্ভারের স্প্যানে হোস্টের ট্রেস আইডিই রয়েছে। |
| `provider hop` | হোস্ট পাঠিয়েছে `tenant=contoso,user.email=alice@example.com`. শুধু অনুমোদিত তালিকার `tenant` সদস্যটিই প্রোভাইডারের কাছে পৌঁছেছে। |
| `step-up consent` | টোকেনটিতে ছিল `forecast:read`. `book_slot` চ্যালেঞ্জে চাওয়া হয়েছিল `slots:book`, এবং ক্লায়েন্ট উভয়ের সম্মিলিত সেট চেয়েছিল। |
| `book_slot` | বুকিং কমিট হওয়ার পর গেটওয়ে প্রথম প্রতিক্রিয়াটি বাদ দিয়েছিল। আবার চেষ্টায় নতুন অনুরোধ আইডি ও একই অপারেশন কী ব্যবহার করা হয়েছিল, তাই স্টোর দ্বিতীয় বুকিং তৈরি না করে আগের বুকিংটিই ফেরত দিয়েছিল। |

TypeScript সমাধানে শুধু পরীক্ষা আছে। এখান থেকে
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## রাউটিং হেডারগুলো বডির সঙ্গে মিলিয়ে দেখুন

একটি Streamable HTTP ক্লায়েন্ট প্রতিটি POST-এ এই হেডারগুলো পাঠায়। গেটওয়ে
JSON পার্স না করেই এগুলো পড়তে পারে, তাই প্রথমে হেডারগুলো সত্য কি না তা প্রমাণ করতে হবে।

| হেডার | বডির উৎস | কখন আবশ্যক |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | প্রতিটি অনুরোধে |
| `Mcp-Method` | `method` | প্রতিটি অনুরোধে |
| `Mcp-Name` | `params.name` | `tools/call` এবং `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

যে পদ্ধতির নাম কিছুই বোঝায় না, যেমন `tools/list` বা `server/discover`, তাতে কোনো
`Mcp-Name`থাকে না, তাই গেটওয়ে সেটি গ্রহণ করে:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

একটি বৈধ অনুরোধ দিয়ে শুরু করুন, একটি বিষয় পরিবর্তন করুন, আর গেটওয়ে সেটি প্রত্যাখ্যান করে
কিছু ফরওয়ার্ড করার আগেই। এগুলো একই নেতিবাচক পরীক্ষার ঘটনা, যেগুলো
[2.x নিরাপত্তা নমুনা](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
তার সার্ভারে পাঠায়:

| বৈধ অনুরোধে পরিবর্তন | ফলাফল | Python পরীক্ষা |
| --- | --- | --- |
| বাদ দিন `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| পাঠান `Mcp-Method: tools/list` একটি `tools/call` বডি-সহ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| পাঠান `tools/call` ছাড়া `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| পাঠান `resources/read` সহ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| বাদ দিন `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| পাঠান `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` সহ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

বৈধ `tools/list` উপরের অনুরোধে কোনো `Mcp-Name`নেই, তাই এটি
`test_tools_list_without_mcp_name_passes`.

এর ক্ষেত্রে `resources/read`, `Mcp-Name` URI বহন করে, উদাহরণস্বরূপ
`Mcp-Name: forecast://regions`. সাধারণ ASCII হিসেবে বহন করা যায় না—এমন মানে ব্যবহার হয়
এই `=?base64?...?=` সেন্টিনেল, এবং তুলনা করার আগে গেটওয়ে সেটিকে ডিকোড করে।

গেটওয়ে একটি নির্দিষ্ট ক্রমে যাচাইগুলো চালায়, এবং প্রতিটি ব্যর্থতায়
কিছু ফরওয়ার্ড হওয়ার আগেই অনুরোধ থেমে যায়:

1. ব্রাউজার অনুরোধ প্রত্যাখ্যান করুন `Origin` (403), JSON নয় এমন বডি (415), অথবা এর চেয়ে বড় বডি
   64 KB (413).
2. বেয়ারার টোকেন প্রমাণীকরণ করুন (401).
3. একটি JSON-RPC অনুরোধ পার্স করুন (`-32700` বা `-32600`).
4. পুনরাবৃত্ত রাউটিং হেডার, অনুপস্থিত `MCP-Protocol-Version`
   (`-32020`), অথবা গেটওয়ে সমর্থন করে না এমন সংস্করণ প্রত্যাখ্যান করুন (`-32022`).
5. যাচাই করুন `Mcp-Method` এবং `Mcp-Name` বডির সঙ্গে মিলিয়ে (`-32020`).
6. গেটওয়ে নীতিতে টুল বা পদ্ধতিটি খুঁজুন। তালিকাভুক্ত নয়—এমন যেকোনো কিছু প্রত্যাখ্যাত হবে।
   403 `access_denied`.
7. প্রতিটি `Mcp-Param-*` হেডার টুল আর্গুমেন্টের সঙ্গে মিলিয়ে দেখুন (`-32020`).
8. স্কোপ যাচাই করুন (403 `insufficient_scope`).
9. গেটওয়ে স্প্যান রেকর্ড করে যাচাইকৃত বাইট ফরওয়ার্ড করুন।

বডির সঙ্গে না-মেলা হেডার HTTP 400 এবং একটি JSON-RPC ত্রুটি দেয়,
উদাহরণস্বরূপ:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## এর সাহায্যে গোপন নয় এমন একটি আর্গুমেন্ট প্রতিফলিত করুন `Mcp-Param-Region`

একটি সার্ভার ক্লায়েন্টদের টুলের কোনো আর্গুমেন্ট কপি করে একটি `Mcp-Param-{Name}`
হেডারে দিতে বলতে পারে। পূর্বাভাসের অঞ্চলটি গোপন নয়, তাই Python সার্ভার এতে টীকা যোগ করে:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` এরপর এই প্রপার্টি স্কিমা ফেরত দেয়, এবং ক্লায়েন্ট পাঠায়
`Mcp-Param-Region: north` প্রতিটি কলের সঙ্গে:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

মানটি ফাঁকা হলে, RFC 9110 টোকেন না হলে, অথবা বড়-ছোট অক্ষর উপেক্ষা করে অন্য টীকার সঙ্গে মিলে গেলে স্পেসিফিকেশন ওই টীকাকে অবৈধ বলে।
এছাড়াও এটি অবৈধ, যদি থাকে
একটি `number`, `object`, বা `array` প্যারামিটারে, কিংবা কোনো প্রপার্টিতে
যা পাওয়া যায় `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
বা `$ref`এর মাধ্যমে। অবৈধ টীকাযুক্ত টুল ক্লায়েন্টদের তাদের টুল তালিকা থেকে বাদ দিতে হবে।
Python SDK আরও এক ধাপ এগিয়ে টুলটি নিবন্ধন করতেই অস্বীকার করে।

> [!IMPORTANT]
> প্রক্সি, লোড ব্যালান্সার এবং লগে হেডারের মান দেখা যেতে পারে। কখনোই কোনো
> পাসওয়ার্ড, API কী, টোকেন বা ব্যক্তিগত তথ্যের টীকা দেবেন না। স্পেসিফিকেশন বলে, সার্ভারদের
> **উচিত নয়** এটি করা।

গেটওয়ে একটি `Mcp-Param-*` হেডারও ফরওয়ার্ড করে, যেটিকে এটি চেনে না—যেমন
স্পেসিফিকেশনে আবশ্যক—তবে ওই হেডার কখনোই নীতিগত সিদ্ধান্ত বদলায় না।

## প্রথমে প্রমাণীকরণ, তারপর বডির ভিত্তিতে অনুমোদন

গেটওয়ে দুটি আলাদা যাচাই চালায়, এবং প্রতিটি ব্যর্থতার জন্য
আলাদা পরীক্ষা রয়েছে।

**প্রমাণীকরণ** জবাব দেয়, “কে কল করছে?” গেটওয়ে যাচাই করে
স্বাক্ষর, `iss`, `aud`, এবং `exp`। অন্য ইস্যুকারীর টোকেন ব্যর্থ হয়, এমনকি
তাতে সব স্কোপ থাকলেও; অন্য রিসোর্সের জন্য তৈরি টোকেনও ব্যর্থ হয়,
কারণ অডিয়েন্স অবশ্যই এই গেটওয়ের URL হতে হবে। উভয় ক্ষেত্রেই 401 `invalid_token`.
কোনো টোকেন ছাড়া অনুরোধে 401 আসে, কোনো ত্রুটি কোড ছাড়াই; সঙ্গে থাকে `scope` এবং
`resource_metadata` যাতে ক্লায়েন্ট বুঝতে পারে কোথা থেকে শুরু করতে হবে:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**অনুমোদন** জবাব দেয়, “এই কলকারী কি বডিতে চাওয়া কাজটি করতে পারে?” গেটওয়ে
বডি থেকে টুলের নাম পড়ে (হেডারগুলো যে এর সঙ্গে মেলে তা নিশ্চিত করার পর) এবং
প্রয়োজনীয় স্কোপ খুঁজে দেখে। `slots:admin` বোঝায় `slots:book`, কারণ
সার্ভারকে স্কোপের স্তরবিন্যাস বিবেচনায় নিতে হয়। কোনো স্কোপ না থাকলে একটি মাত্র
চ্যালেঞ্জ দেওয়া হয়, যাতে অপারেশনের জন্য প্রয়োজনীয় সব স্কোপের তালিকা থাকে:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

প্রক্ষেপিত হেডার কখনোই অনুমোদন দেয় না। এমন একটি অনুরোধ, যার হেডারে আছে
`get_forecast` কিন্তু বডিতে কল করা হয়েছে `book_slot` হেডার যাচাইয়ে ব্যর্থ হয়, তার আগেই
কোনো স্কোপ-সংক্রান্ত যুক্তি চালানো হয়। কলকারীর পরিচয় আসে শুধু টোকেনের `sub`
ক্লেইম থেকে। গেটওয়ে উপেক্ষা করে `clientInfo` এবং শুধু অনুমোদিত তালিকার
হেডারই ফরওয়ার্ড করে, তাই যেমন `X-User: admin` কোনো হেডার সার্ভারে পৌঁছায় না।

MCP সার্ভার একই টোকেন আবার যাচাই করে এবং স্কোপও পুনরায় পরীক্ষা করে, তাই এমন অনুরোধ
যা গেটওয়েকে পাশ কাটায়, সেটিও টোকেন যতটুকু অনুমতি দেয় তার বেশি করতে পারে না। যখন
সার্ভার প্রোভাইডারকে কল করে, তখন এটি নিজের ক্রেডেনশিয়াল ব্যবহার করে—ব্যবহারকারীর টোকেন নয়।

## স্কোপ না থাকলে স্টেপ-আপ করুন

হোস্ট যখন পায় `403 insufficient_scope`, তখন এটি:

1. পড়ে `scope` চ্যালেঞ্জ থেকে।
2. আগে চাওয়া স্কোপ ও চ্যালেঞ্জে দেওয়া
   স্কোপগুলোর সম্মিলিত সেট চায়। Python-এ, `union_scopes()` থেকে `mcp.client.auth.utils` এটি করে।
3. সম্মতি প্রক্রিয়া চালায়। ল্যাব ইস্যুকারী এমন একটি সম্মতি কলব্যাক চালায়, যা পরীক্ষা থেকে সেট করে
   অনুমোদন, প্রত্যাখ্যান অথবা কিছু স্কোপই শুধু মঞ্জুর করা যায়।
4. যাচাই করে `iss` অনুমোদন প্রতিক্রিয়ায় থাকা মানটি নথিভুক্ত ইস্যুকারীর সঙ্গে মিলিয়ে
   কোডটি রিডিম করার আগে (RFC 9207).
5. নতুন টোকেন এবং নতুন অনুরোধ ID দিয়ে মূল অনুরোধটি একবার পুনরায় চেষ্টা করে।

ক্লায়েন্ট প্রতিটি সার্ভার ও অপারেশনের জন্য একবার স্টেপ-আপের অনুমতি দেয়। ব্যবহারকারী
প্রত্যাখ্যান করলে ক্লায়েন্ট উত্থাপন করে `StepUpDeclined`, বিদ্যমান টোকেনটি রাখে এবং
সেই অপারেশনের জন্য আবার অনুরোধ জানায় না। পুরোনো টোকেনে আগে থেকেই
অনুমোদিত কলগুলো চলতে থাকে। ইস্যুকারী শুধু কিছু স্কোপ দিলে পুনঃপ্রচেষ্টা
আবার ব্যর্থ হয় এবং ক্লায়েন্ট লুপে না গিয়ে থেমে যায়।

> [!NOTE]
> ল্যাবের ইস্যুকারীতে ব্রাউজার রিডাইরেক্ট, PKCE, ডিসকভারি বা ক্লায়েন্ট
> রেজিস্ট্রেশন নেই। এটি শুধু সম্মতি, ইউনিয়ন, `iss`এবং পুনঃপ্রচেষ্টার লজিক দেখায়। ব্যবহার করুন
> সম্পূর্ণ অনুমোদন কোড ফ্লোর জন্য [CIMD অনুমোদন নমুনা](../../02-Security/samples/cimd-dcr-auth/README.md)
> অথবা একটি বাস্তব আইডেন্টিটি প্রোভাইডার।

## MCP হপ জুড়ে একটি ট্রেস বহন করুন

হোস্ট অনুরোধের মধ্যে W3C ট্রেস প্রসঙ্গ রাখে `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

প্রতিটি হপ একই ট্রেস ID ও নতুন স্প্যান ID দিয়ে একটি চাইল্ড স্প্যান শুরু করে:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

গেটওয়ে ও সার্ভার স্প্যান দুটি সহোদর, কারণ গেটওয়ে
বডি অপরিবর্তিত অবস্থায় ফরওয়ার্ড করে, তাই `_meta.traceparent` এখনও হোস্ট স্প্যানকেই নির্দেশ করে।
গেটওয়েকে সার্ভারের প্যারেন্ট করতে হলে তাকে সদ্য
যাচাই করা বডি পুনর্লিখন করতে হবে।

প্রোভাইডার হপে সার্ভার স্ট্যান্ডার্ড HTTP হেডারে ট্রেস পাঠায়। এটি
ফরওয়ার্ড করে `tracestate` শুধু যখন `traceparent` পার্স করা হয়, এবং শুধু
অনুমোদিত তালিকাভুক্ত baggage কী রাখে। এটি সেমিকোলন দিয়ে আলাদা করা সদস্যের প্রপার্টি সরিয়ে দেয়
কারণ কী-এর অনুমোদিত তালিকা ওই প্রপার্টিগুলো অনুমোদন করে না। এতে বাদ যায়
`user.email` আলাদা সদস্য হিসেবেও এবং প্রপার্টি হিসেবেও, যার অবস্থান `tenant`। একটি ত্রুটিপূর্ণ
`traceparent` কলটি ব্যর্থ করে না। সার্ভার একটি নতুন ট্রেস শুরু করে এবং বাদ দেয়
`tracestate`, যেমনটি W3C Trace Context-এ আবশ্যক।

## দ্বিতীয়বার পার্শ্বপ্রতিক্রিয়া না ঘটিয়ে হারানো প্রতিক্রিয়ার পুনঃপ্রচেষ্টা

2026-07-28-এ একটি ভাঙা প্রতিক্রিয়া স্ট্রিম চলমান অনুরোধটি হারায়। সেখানে
নেই `Last-Event-ID` রিপ্লে। ক্লায়েন্টকে নতুন
অনুরোধ ID দিয়ে অনুরোধটি আবার পাঠাতে হবে, তাই আপনার অ্যাপ্লিকেশনকে পুনঃপ্রচেষ্টা নিরাপদ করতে হবে।

পরীক্ষার গেটওয়ে একটি `book_slot` কল ফরওয়ার্ড করে, বুকিংটি কমিট হতে দেয়, এবং
তারপর একটি খালি ইভেন্ট স্ট্রিম ফেরত দেয়। ক্লায়েন্ট কোনো প্রতিক্রিয়া না পেয়ে উত্থাপন করে
`ResponseLost`। এরপর এটি একই আর্গুমেন্ট, যার মধ্যে একই
`operation_key`-ও রয়েছে, নতুন JSON-RPC ID-এর অধীনে পাঠায়। বুকিং স্টোরের কী হলো কলকারী
ও অপারেশন কী, তাই এটি প্রথম বুকিংটি ফেরত দেয়, সঙ্গে `replayed: true`
, আবার বুকিং করার বদলে। একটি সংশ্লিষ্ট পরীক্ষা দেখায় যে নতুন কী ব্যবহার করলে
দুবার বুকিং হবে, আরেকটি দেখায় যে ভিন্ন আর্গুমেন্ট দিয়ে একই কী পুনর্ব্যবহার ব্যর্থ হয়।

> [!TIP]
> প্রতিটি ব্যবহারকারীর অভিপ্রায়ের জন্য প্রথম প্রচেষ্টার আগে একবার
> অপারেশন কী তৈরি করুন এবং সেই অভিপ্রায়ের প্রতিটি পুনঃপ্রচেষ্টায় এটি পুনর্ব্যবহার করুন।

## বিধিগত প্রয়োজনীয়তা ও ল্যাবের চর্চা

| নিয়ম | স্তর | উৎস | ল্যাবের প্রমাণ |
| --- | --- | --- | --- |
| পাঠান `Mcp-Method` প্রতিটি অনুরোধে এবং `Mcp-Name` নিম্নলিখিত ক্ষেত্রে `tools/call`, `resources/read`, এবং `prompts/get` | আবশ্যক | [স্ট্যান্ডার্ড অনুরোধ হেডার](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | রাউটিং পরীক্ষা |
| অনুপস্থিত বা অমিল রাউটিং হেডার 400 ও নিম্নলিখিত মান দিয়ে প্রত্যাখ্যান করুন `-32020` | অবশ্যই | [সার্ভার যাচাই](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | রাউটিং পরীক্ষা |
| মিরর করা হেডারের ওপর নির্ভরশীল মধ্যবর্তী উপাদান অনুপস্থিত বা পুরোনো সংস্করণ প্রত্যাখ্যান করে | করা উচিত | [সার্ভার যাচাই](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | সংস্করণ পরীক্ষা |
| সার্ভার প্যারামিটার অ্যানোটেট করতে পারে; ক্লায়েন্ট সেগুলো মিরর করে এবং অবৈধ অ্যানোটেশনযুক্ত টুল বাদ দেয় | করতে পারে / অবশ্যই | [টুল প্যারামিটার থেকে কাস্টম হেডার](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` পরীক্ষা |
| সংবেদনশীল প্যারামিটার অ্যানোটেট করা উচিত নয় | করা উচিত নয় | [টুল: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` একমাত্র অ্যানোটেট করা মান |
| বডির সঙ্গে হেডারের মান যাচাই করুন; অচেনা `Mcp-Param-*` হেডার ফরওয়ার্ড করুন | অবশ্যই | [কাস্টম হেডারের জন্য সার্ভারের আচরণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` পরীক্ষা |
| যাচাই করুন `Origin` হেডার এবং অবৈধ হলে 403 দিয়ে প্রত্যাখ্যান করুন | অবশ্যই | [নিরাপত্তা ও এন্ডপয়েন্ট](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin পরীক্ষা |
| টোকেনের অডিয়েন্স যাচাই করুন; অবৈধ বা মেয়াদোত্তীর্ণ টোকেনের জন্য 401 ফেরত দিন | অবশ্যই | [টোকেন হ্যান্ডলিং](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | প্রমাণীকরণ পরীক্ষা |
| ক্লায়েন্টের টোকেন আপস্ট্রিম API-তে পাঠাবেন না | অবশ্যই নয় | [নিরাপত্তা সংক্রান্ত বিবেচনা](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | প্রোভাইডার ক্রেডেনশিয়াল পরীক্ষা |
| 403 ফেরত দিন, সঙ্গে `insufficient_scope`, `scope`, এবং `resource_metadata`, একটি চ্যালেঞ্জে প্রয়োজনীয় সব স্কোপের তালিকা দিয়ে | করা উচিত | [রানটাইমে অপর্যাপ্ত স্কোপের ত্রুটি](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | স্কোপ পরীক্ষা |
| স্কোপের শ্রেণিবিন্যাস বিবেচনায় রাখুন | অবশ্যই | [স্টেপ-আপ অনুমোদন ফ্লো](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` পরীক্ষা |
| স্কোপের ইউনিয়ন অনুরোধ করুন, সর্বোচ্চ কয়েকবার পুনঃপ্রচেষ্টা করুন এবং প্রচেষ্টার হিসাব রাখুন | করা উচিত | [স্টেপ-আপ অনুমোদন ফ্লো](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | স্টেপ-আপ পরীক্ষা |
| উপস্থিত থাকলে যাচাই করুন `iss` কোড রিডিম করার আগে | অবশ্যই | [অনুমোদন প্রতিক্রিয়া যাচাই](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 পরীক্ষা |
| উপস্থিত থাকলে, `traceparent`, `tracestate`, এবং `baggage` W3C ফরম্যাট অনুসরণ করে | অবশ্যই | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | ট্রেস পরীক্ষা |
| ভাঙা স্ট্রিমের অনুরোধ নতুন অনুরোধ ID দিয়ে আবার পাঠান | অবশ্যই | [পরিবর্তন তালিকার আইটেম 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | হারানো প্রতিক্রিয়ার পরীক্ষা |
| অজানা টুল প্রত্যাখ্যান করুন, ফরওয়ার্ড করা হেডারের অনুমোদিত তালিকা রাখুন, baggage ফিল্টার করুন, অপারেশন কী ব্যবহার করুন | চর্চা | এই ল্যাব | সব পরীক্ষার দল |

## Azure API Management-এ যাচাইগুলো প্রয়োগ করুন (ঐচ্ছিক)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) একই যাচাইগুলোকে Azure API
Management নীতি হিসেবে তুলে ধরে, অনুসরণ করে
[APIM সীমানা কনফিগার করুন](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
এটি ব্যবহার করে `validate-jwt` প্রমাণীকরণের জন্য, বডি পার্স করে
`preserveContent: true`দিয়ে, তুলনা করে `Mcp-Method`, `Mcp-Name`, এবং
`Mcp-Param-Region` বডির সঙ্গে, যাচাইকৃত টোকেনের স্কোপ পরীক্ষা করে এবং
অনুরোধটি ফরওয়ার্ড করে `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` একটি অপরীক্ষিত ঐচ্ছিক উপাদান। এটি ডিপ্লয় বা চালানো হয়নি।
> এর ওপর নির্ভর করার আগে একটি নন-প্রোডাকশন API Management ইনস্ট্যান্সে এটি পরীক্ষা করুন।
> Python ও TypeScript পরীক্ষাগুলোই রেফারেন্স আচরণ।

## আপনি যেসব SDK পার্থক্য লক্ষ্য করবেন

- **অবৈধ অ্যানোটেশন:** Python উত্থাপন করে `InvalidSignature` যখন আপনি রেজিস্টার করেন
  টুলটি। TypeScript 2.4.0 একটি সতর্কবার্তা লগ করে এবং তবুও এটি রেজিস্টার করে, তাই
  TypeScript পরীক্ষা গেটওয়ের নিজস্ব অ্যানোটেশন স্ক্যানার যাচাই করে।
- **রাউটিং যাচাই:** Python-এর `classify_inbound_request()` যাচাই করে `Mcp-Name`.
  TypeScript SDK উপস্থিতি ও নামের যাচাই অভ্যন্তরীণ রাখে, তাই
  `src/gateway.ts` সেগুলো নিজেই সম্পাদন করে।
- **অনুপস্থিত টোকেনের চ্যালেঞ্জ:** উভয় ল্যাব গেটওয়ে কোনো ত্রুটি কোড পাঠায় না যখন
  টোকেন অনুপস্থিত থাকে, যেমন RFC 6750-এর ধারা 3.1 সুপারিশ করে। TypeScript SDK-এর
  নিজস্ব `requireBearerAuth` যোগ করে `invalid_token`.
- **টপোলজি:** Python গেটওয়ে, সার্ভার ও প্রোভাইডারকে তিনটি
  লুপব্যাক লিসেনার হিসেবে চালায়। TypeScript শুধু গেটওয়ে লুপব্যাকে চালায় এবং
  সার্ভার ও প্রোভাইডারকে একই প্রসেসে কল করে।

## আচরণ যাচাই করুন

Python-এর 44টি পরীক্ষা রয়েছে `test_gateway.py`-এ, এবং TypeScript-এর 27টি পরীক্ষা রয়েছে
`test/gateway.test.ts`-এ। এগুলো অফলাইনে চলে এবং অস্থায়ী লুপব্যাক পোর্ট ব্যবহার করে।

| মানদণ্ড | Python পরীক্ষা | TypeScript পরীক্ষা |
| --- | --- | --- |
| ছাড়া একটি বৈধ অনুরোধ `Mcp-Name` উত্তীর্ণ হয় | `test_tools_list_without_mcp_name_passes` | "tools/Mcp-Name ছাড়া list উত্তীর্ণ হয়" |
| `Mcp-Name` হলো URI, নিম্নলিখিতের জন্য `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | পোর্ট করা হয়নি |
| অনুপস্থিত বা অমিল `Mcp-Method` পায় 400 এবং `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "অনুপস্থিত Mcp-Method 400 এবং -32020 দিয়ে প্রত্যাখ্যাত হয়", "বডির সঙ্গে অমিল Mcp-Method প্রত্যাখ্যাত হয়" |
| অনুপস্থিত বা অমিল `Mcp-Name` প্রত্যাখ্যাত হয় এবং ফরওয়ার্ড করা হয় না | `test_missing_mcp_name_on_tools_call_rejected` | "বডির সঙ্গে অমিল Mcp-Name প্রত্যাখ্যাত হয় এবং ফরওয়ার্ড করা হয় না", "একটি tools/Mcp-Name ছাড়া call প্রত্যাখ্যাত হয় এবং ফরওয়ার্ড করা হয় না" |
| প্রোটোকল সংস্করণ যাচাই করা হয় | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "অনুপস্থিত প্রোটোকল সংস্করণের জন্য -32020 এবং পুরোনো সংস্করণের জন্য -32022" |
| পুনরাবৃত্ত হেডার, `Origin`, এবং GET প্রত্যাখ্যাত হয় | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "পুনরাবৃত্ত রাউটিং হেডার প্রত্যাখ্যাত হয়" |
| একটি বৈধ `Mcp-Param-Region` অ্যানোটেশন মিরর ও যাচাই করা হয় | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "তালিকাভুক্ত স্কিমায় x-mcp-header থাকে এবং SDK ক্লায়েন্ট তা মিরর করে" |
| অবৈধ অ্যানোটেশন প্রত্যাখ্যাত হয় | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "বৈধ ও অবৈধ x-mcp-header অ্যানোটেশন" |
| হেডার/বডির অমিল অথবা অনুপস্থিত `Mcp-Param` হেডার প্রত্যাখ্যাত হয় | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "বডির সঙ্গে অমিল Region হেডার প্রত্যাখ্যাত হয় এবং ফরওয়ার্ড করা হয় না", "অনুপস্থিত Region হেডার প্রত্যাখ্যাত হয়" |
| একটি অচেনা `Mcp-Param` হেডার ফরওয়ার্ড করা হয় এবং কোনো অনুমতি দেয় না | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | পোর্ট করা হয়নি |
| প্রমাণীকরণ: অনুপস্থিত টোকেন, ইস্যুকারী, অডিয়েন্স, মেয়াদ, স্বাক্ষর | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "অনুপস্থিত টোকেন রিসোর্স মেটাডেটাসহ 401 পায়, কোনো ত্রুটি কোড পায় না", "ভুল ইস্যুকারীর টোকেন সব স্কোপ থাকলেও 401 পায়", "অন্য রিসোর্সের টোকেন 401 পায়", "মেয়াদোত্তীর্ণ টোকেন 401 পায়" |
| অনুমোদন: স্কোপ, ইস্যুকারী থেকে আলাদা রাখা | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "অনুপস্থিত স্কোপের জন্য 403 insufficient_scope অনুরোধ করার স্কোপসহ" |
| প্রজেক্ট করা হেডার এবং `clientInfo` অনুমোদন দেয় না | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "প্রজেক্ট করা হেডার অনুমোদন দেয় না: হেডারে অনুমোদিত টুলের নাম, বডিতে অন্যটির নাম", "পরিচয় টোকেন থেকে আসে, clientInfo বা হেডার থেকে নয়" |
| সার্ভার স্কোপ পুনরায় যাচাই করে | `test_server_rechecks_scope_when_gateway_bypassed` | "গেটওয়ে বাইপাস করা হলে সার্ভার স্কোপ পুনরায় যাচাই করে" |
| স্টেপ-আপ: চ্যালেঞ্জ, সম্মতি, ইউনিয়ন, একটি পুনঃপ্রচেষ্টা | `test_step_up_challenge_consent_union_and_single_retry` | "চ্যালেঞ্জ, সম্মতি, স্কোপের ইউনিয়ন এবং একটি পুনঃপ্রচেষ্টা" |
| স্টেপ-আপ প্রত্যাখ্যান বিদ্যমান অ্যাক্সেস বজায় রাখে এবং লুপে যায় না | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "প্রত্যাখ্যান বিদ্যমান অ্যাক্সেস বজায় রাখে এবং লুপে যায় না" |
| স্টেপ-আপ পুনঃপ্রচেষ্টা সীমিত | `test_step_up_bounded_when_issuer_grants_subset` | "ইস্যুকারী শুধু একটি উপসেট অনুমোদন করলে পুনঃপ্রচেষ্টা সীমিত থাকে" |
| RFC 9207 `iss` কোড বিনিময়ের আগে যাচাই করা হয় | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: ভুল বা অনুপস্থিত iss টোকেন বিনিময়ের আগে থামিয়ে দেয়" |
| একই ট্রেস ID এবং প্রোভাইডারের সঙ্গে সঠিক প্যারেন্ট লিংক | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "একই ট্রেস ID, নতুন স্প্যান ID, tracestate রাখা হয়, সংবেদনশীল baggage বাদ দেওয়া হয়" |
| `tracestate` রাখা হয়, সংবেদনশীল baggage বাদ দেওয়া হয়, ব্যবহারকারীর টোকেন ফরওয়ার্ড করা হয় না | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "একই ট্রেস ID, নতুন স্প্যান ID, tracestate রাখা হয়, সংবেদনশীল baggage বাদ দেওয়া হয়" |
| একটি ত্রুটিপূর্ণ `traceparent` নতুন ট্রেস শুরু করে | `test_malformed_traceparent_starts_new_trace_not_rejected` | "একটি ত্রুটিপূর্ণ traceparent কল ব্যর্থ না করে নতুন ট্রেস শুরু করে" |
| হারানো প্রতিক্রিয়া: নতুন ID, একই কী, একটি পার্শ্বপ্রতিক্রিয়া, নেই `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "নতুন অনুরোধ ID, একই অপারেশন কী, একটি বুকিং" |
| পুনঃচেষ্টার সুযোগ না থাকলে হারিয়ে যাওয়া প্রতিক্রিয়া ঘটায় `ResponseLost` | `test_fresh_key_retry_would_double_book` | “পুনঃচেষ্টার সুযোগ শেষ হলে হারিয়ে যাওয়া প্রতিক্রিয়া ResponseLost হিসেবে প্রকাশ পায়” |
| নতুন কী দিয়ে দুবার বুকিং হয়, আর নতুন আর্গুমেন্টসহ পুনর্ব্যবহৃত কী ব্যর্থ হয় | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | স্থানান্তর করা হয়নি |
| নথিভুক্ত ডেমোর আউটপুট মিলে যায় | `test_documented_demo_output` | প্রযোজ্য নয় |

## এই ল্যাবে যা অন্তর্ভুক্ত নয়

- বাস্তব পরিচয় প্রদানকারী, ব্রাউজার রিডাইরেক্ট, PKCE, অনুমোদন সার্ভার
  আবিষ্কার, ক্লায়েন্ট নিবন্ধন এবং রিফ্রেশ টোকেন।
- OpenTelemetry SDK এবং এক্সপোর্টার। ল্যাবটি মেমরিতে স্প্যান রেকর্ড করে, যাতে পরীক্ষাগুলো
  সেগুলো যাচাই করতে পারে।
- গেটওয়েতে প্রতিক্রিয়া ক্যাশিং। প্রতিটি ফলাফলের `cacheScope` কোনো
  যৌথ মধ্যবর্তী ব্যবস্থা এটি ক্যাশে করার আগে।
- Tasks এক্সটেনশন, রেট লিমিটিং এবং প্রোডাকশন কী ব্যবস্থাপনা।

## উৎস-পরিচয়

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, এবং
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (একটি অবৈধ `x-mcp-header` নিবন্ধনের সময়) এবং
  `src/mcp/client/auth/utils.py` (`union_scopes` এবং
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) এবং
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ল্যাবের প্যাটার্নগুলো অনুসরণ করে `02-Security/samples/cimd-dcr-auth` এই
  রিপোজিটরিতে, এটি পরিবর্তন না করেই।
- [Streamable HTTP ট্রান্সপোর্ট](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [অনুমোদন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  এবং [2026-07-28 পরিবর্তন-তালিকা](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), এবং
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

ফিরে যান [Advanced Topics পাঠগুলোতে](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->