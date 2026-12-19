# گیٹ وے پالیسی: اس درخواست کی اجازت دیں جسے گیٹ وے حقیقتاً آگے بھیجتا ہے

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

بہت سی MCP تعیناتیاں سرور کے سامنے ایک گیٹ وے رکھتی ہیں۔ گیٹ وے ٹریفک کو
روٹ کرتا، رفتار کی حد لگاتا اور اجازت دیتا ہے، اکثر JSON کو پارس کیے بغیر۔ چونکہ
2026-07-28 سے، HTTP کلائنٹس JSON-RPC طریقے، ٹول یا وسیلے کے نام،
اور منتخب ٹول دلائل کو HTTP ہیڈرز میں نقل کرتے ہیں تاکہ گیٹ وے یہ کام
کم خرچ میں کر سکیں۔ یہ ہیڈرز کلائنٹ کے دعوے ہیں، حقائق نہیں۔ اس عملی مشق میں،
آپ ایسا گیٹ وے بنائیں گے جو ثابت کرے کہ ہیڈرز باڈی سے میل کھاتے ہیں،
ٹوکن کی توثیق کرے، پھر اجازت ٹوکن اور اس باڈی کی بنیاد پر دے جسے وہ آگے بھیجتا ہے، کبھی بھی
صرف ہیڈر کی بنیاد پر نہیں۔

دفتر کی عمارت کے استقبالیہ کو ذہن میں لائیں۔ آپ کے وزیٹر اسٹیکر پر لکھا ہے ”تیسری منزل،
سام سے ملاقات“۔ محافظ دیکھتا ہے کہ اسٹیکر وزیٹر لاگ میں درج ملاقات سے میل کھاتا ہے،
آپ کا شناختی کارڈ چیک کرتا ہے، اور ملاقات کی تفصیل اور شناختی کارڈ کی بنیاد پر فیصلہ کرتا ہے۔
اگر اسٹیکر ملاقات کی تفصیل سے مختلف ہو تو آپ کو استقبالیہ پر واپس بھیج دیا جائے گا،
اور صرف اسٹیکر کبھی بھی کوئی دروازہ نہیں کھولتا۔

## سیکھنے کے مقاصد

- جانچیں `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`، اور `Mcp-Param-*`
  JSON-RPC باڈی سے اس کا موازنہ کریں، اور فرق ہونے پر HTTP 400 کے ساتھ مسترد کریں `-32020`.
- غیر خفیہ ٹول دلیل کو اس کے ساتھ تشریح کریں `x-mcp-header`، اور ان
  تشریحات کو پہچانیں جن کی specification ممانعت کرتی ہے۔
- توثیق کو الگ رکھیں (دستخط، جاری کنندہ، سامعین، میعاد ختم ہونے) سے
  اجازت (دائرۂ کار)، اور ثابت کریں کہ اخذ کردہ ہیڈرز کبھی رسائی نہیں دیتے۔
- واپس کریں `403 insufficient_scope` چیلنج، پھر ایک محدود مرحلہ وار تصدیق چلائیں جو
  دائرۂ کار کے مجموعے کی درخواست کرے اور انکار کرنے والے صارف کو سنبھالے۔
- W3C کو ساتھ لے جائیں `traceparent`, `tracestate`، اور `baggage` اسے MCP ہاپ کے پار ایک
  ڈاؤن اسٹریم فراہم کنندہ تک پہنچائیں، اور راستے میں حساس اضافی معلومات ہٹا دیں۔
- نئی درخواست ID اور وہی
  آپریشن کلید استعمال کرتے ہوئے، ایسی تحریری کارروائی دوبارہ آزمائیں جس کا جواب گم ہو گیا ہو، تاکہ تحریر صرف ایک بار ہو۔

## ضروریات

مکمل کریں [OAuth سے محفوظ MCP greeting](../mcp-oauth2-demo/README.md),
[MCP ٹول درخواستوں کو روٹ کریں](../mcp-routing/README.md)، اور
[بے حالت درخواستیں اور واضح ہینڈلز](../../03-GettingStarted/17-stateless-core/README.md).
یہ [CIMD اجازت کی مثال](../../02-Security/samples/cimd-dcr-auth/README.md)
ہیڈر اور RFC 9207 کی جانچ متعارف کراتی ہے جن پر یہ عملی مشق آگے تعمیر کرتی ہے۔

| زبان | رن ٹائم | مقررہ SDK | ہدایات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python حل](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` اور `@modelcontextprotocol/client` 2.4.0 | [TypeScript حل](solution/typescript/README.md) |

آپ کو کلاؤڈ سبسکرپشن، حقیقی شناختی فراہم کنندہ، یا پیداواری ماحول کی
اسناد درکار نہیں۔ سب کچھ `127.0.0.1` پر چلتا ہے، جہاں مقامی جاری کنندہ ہے جس کی دستخطی
کلید جان بوجھ کر عوامی ہے، لہٰذا اسے کبھی دوبارہ استعمال نہ کریں۔ اس سبق کے آخر میں Azure API Management پالیسی
اختیاری، غیر آزمودہ اضافی مشق ہے۔

## درخواست کا بہاؤ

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

ہر حل کے چار یکساں حصے ہیں:

| حصہ | Python | TypeScript | کام |
| --- | --- | --- | --- |
| گیٹ وے | `gateway.py` | `src/gateway.ts` | توثیق کرتا، اجازت دیتا، ایک span ریکارڈ کرتا اور بالکل انہی بائٹس کو آگے بھیجتا ہے جن کی اس نے جانچ کی۔ |
| MCP سرور | `server.py` | `src/server.ts` | فراہم کرتا ہے `get_forecast(region)` اور `book_slot(operation_key, region, slot)`، دائرۂ کار دوبارہ جانچتا ہے اور فراہم کنندہ کو کال کرتا ہے۔ |
| میزبان کلائنٹ | `client.py` | `src/client.ts` | ہیڈرز کی نقل کرتا، دائرۂ کار کی مرحلہ وار تصدیق کرتا، ٹریس سیاق و سباق آگے پہنچاتا اور گم شدہ جوابات کو محفوظ طور پر دوبارہ آزماتا ہے۔ |
| لیب جاری کنندہ | `tokens.py` | `src/tokens.ts` | HS256 ٹوکن جاری اور تصدیق کرتا ہے، اور فرضی رضامندی اور کوڈ کے تبادلے کا عمل چلاتا ہے۔ |

## لیب چلائیں

سے [`solution/python`](solution/python/README.md)مقررہ SDK انسٹال کریں اور
میزبان کلائنٹ چلائیں۔ یہ فراہم کنندہ، MCP سرور اور گیٹ وے کو
مفت loopback پورٹس پر شروع کرتا ہے۔

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

متوقع آؤٹ پٹ:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| آؤٹ پٹ | یہ کیا دکھاتا ہے |
| --- | --- |
| `tools/list` | دونوں میں سے کسی ٹول کو خارج نہیں کیا گیا، اس لیے دونوں کی `x-mcp-header` تشریحات درست ہیں۔ |
| `same_trace` | سرور کا span میزبان کی trace ID کے ساتھ مشترک ہے۔ |
| `provider hop` | میزبان نے بھیجا `tenant=contoso,user.email=alice@example.com`. صرف اجازت یافتہ `tenant` رکن فراہم کنندہ تک پہنچا۔ |
| `step-up consent` | ٹوکن میں تھا `forecast:read`. `book_slot` چیلنج نے درخواست کی `slots:book`، اور کلائنٹ نے دونوں کا مجموعہ مانگا۔ |
| `book_slot` | گیٹ وے نے بکنگ کے محفوظ ہونے کے بعد پہلا جواب گرا دیا۔ دوبارہ کوشش میں نئی درخواست ID اور وہی آپریشن کلید استعمال ہوئی، اس لیے اسٹور نے دوسری بکنگ بنانے کے بجائے پہلے سے موجود بکنگ واپس کر دی۔ |

TypeScript حل میں صرف ٹیسٹ ہیں۔ یہاں سے
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## روٹنگ ہیڈرز کو باڈی سے ملائیں

ایک Streamable HTTP کلائنٹ ہر POST کے ساتھ یہ ہیڈرز بھیجتا ہے۔ گیٹ وے انہیں
JSON پارس کیے بغیر پڑھ سکتا ہے، اس لیے اسے پہلے ثابت کرنا ہوگا کہ یہ درست ہیں۔

| ہیڈر | باڈی کا ماخذ | لازمی برائے |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ہر درخواست |
| `Mcp-Method` | `method` | ہر درخواست |
| `Mcp-Name` | `params.name` | `tools/call` اور `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ایسا طریقہ جس کا کوئی نام نہ ہو، مثلاً `tools/list` یا `server/discover`، اس کا کوئی
`Mcp-Name`نہیں ہوتا، اور گیٹ وے اسے قبول کرتا ہے:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

ایک درست درخواست سے شروع کریں اور ایک چیز بدلیں، تو گیٹ وے اسے
کچھ بھی آگے بھیجنے سے پہلے مسترد کر دیتا ہے۔ یہ وہی منفی صورتیں ہیں جو
[2.x سیکیورٹی مثال](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
اپنے سرور کو بھیجتی ہے:

| درست درخواست میں تبدیلی | نتیجہ | Python ٹیسٹ |
| --- | --- | --- |
| ہٹائیں `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| بھیجیں `Mcp-Method: tools/list` کے ساتھ `tools/call` باڈی | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| بھیجیں `tools/call` کے بغیر `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| بھیجیں `resources/read` کے ساتھ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ہٹائیں `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| بھیجیں `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` کے ساتھ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

اوپر دی گئی درست `tools/list` درخواست، بغیر کسی `Mcp-Name`کے،
`test_tools_list_without_mcp_name_passes`.

کے لیے `resources/read`, `Mcp-Name` URI شامل ہے، مثلاً
`Mcp-Name: forecast://regions`. ایسی قدر جو سادہ ASCII میں منتقل نہیں ہو سکتی،
کا `=?base64?...?=` سینٹینل استعمال کرتی ہے، اور گیٹ وے موازنہ کرنے سے پہلے اسے ڈی کوڈ کرتا ہے۔

گیٹ وے اپنی جانچ ایک مقررہ ترتیب سے کرتا ہے، اور ہر ناکامی
درخواست کو آگے بھیجنے سے پہلے روک دیتی ہے:

1. براؤزر کی `Origin` (403)درخواست، غیر JSON باڈی (415)، یا اس سے بڑی باڈی مسترد کریں
   64 KB (413).
2. بیئرر ٹوکن کی توثیق کریں (401).
3. ایک JSON-RPC درخواست پارس کریں (`-32700` یا `-32600`).
4. بار بار آنے والا روٹنگ ہیڈر، غائب `MCP-Protocol-Version`
   (`-32020`)، یا گیٹ وے کے لیے غیر معاون ورژن مسترد کریں (`-32022`).
5. جانچیں `Mcp-Method` اور `Mcp-Name` کو باڈی سے ملائیں (`-32020`).
6. گیٹ وے پالیسی میں ٹول یا طریقہ تلاش کریں۔ فہرست میں نہ ہونے والی ہر چیز مسترد ہو جاتی ہے
   403 `access_denied`.
7. ہر `Mcp-Param-*` ہیڈر کو ٹول کی دلیل سے ملائیں (`-32020`).
8. دائرۂ کار جانچیں (403 `insufficient_scope`).
9. گیٹ وے span ریکارڈ کریں اور توثیق شدہ بائٹس آگے بھیجیں۔

باڈی سے مختلف ہیڈر پر HTTP 400 اور JSON-RPC خرابی ملتی ہے،
مثلاً:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## غیر خفیہ دلیل کی نقل اس کے ساتھ کریں `Mcp-Param-Region`

سرور کلائنٹس سے ٹول کی دلیل کو ایک `Mcp-Param-{Name}`
ہیڈر میں نقل کرنے کا کہہ سکتا ہے۔ موسم کی پیش گوئی کا علاقہ خفیہ نہیں، اس لیے Python سرور اس کی تشریح کرتا ہے:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` پھر یہ پراپرٹی اسکیما واپس کرتا ہے، اور کلائنٹ ہر کال کے ساتھ
`Mcp-Param-Region: north` بھیجتا ہے:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Specification کسی تشریح کو اس وقت ناجائز قرار دیتی ہے جب اس کی قدر خالی ہو،
RFC 9110 کا ٹوکن نہ ہو، یا حروف کے بڑے یا چھوٹے ہونے سے قطع نظر کسی دوسری تشریح سے دہرائی گئی ہو۔ یہ
پر بھی ناجائز ہے `number`, `object`، یا `array` پیرامیٹر، یا کسی ایسی پراپرٹی پر
جس تک رسائی `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
یا `$ref`کے ذریعے ہو۔ کلائنٹس کو لازماً ایسی ناجائز تشریح والے ٹول کو اپنی
ٹول فہرست سے ہٹا دینا چاہیے۔ Python SDK اس سے بھی آگے بڑھ کر ٹول رجسٹر کرنے سے انکار کرتا ہے۔

> [!IMPORTANT]
> پراکسی، لوڈ بیلنسر اور لاگز ہیڈر کی قدریں دیکھ سکتے ہیں۔ کبھی بھی
> پاس ورڈ، API کلید، ٹوکن یا ذاتی ڈیٹا کی تشریح نہ کریں۔ Specification کہتی ہے کہ سرورز کو
> **نہیں کرنا چاہیے** یہ عمل۔

گیٹ وے ایک ایسا `Mcp-Param-*` ہیڈر بھی آگے بھیجتا ہے جسے وہ نہیں پہچانتا، جیسا کہ
specification تقاضا کرتی ہے، لیکن وہ ہیڈر کبھی پالیسی کے فیصلے کو تبدیل نہیں کرتا۔

## توثیق کریں، پھر باڈی کی بنیاد پر اجازت دیں

گیٹ وے دو الگ جانچیں کرتا ہے، اور ہر ناکامی کے لیے الگ
ٹیسٹ موجود ہے۔

**توثیق** اس سوال کا جواب دیتی ہے: ”کون کال کر رہا ہے؟“ گیٹ وے
دستخط، `iss`, `aud`، اور `exp`کی تصدیق کرتا ہے۔ کسی دوسرے جاری کنندہ کا ٹوکن ناکام ہوتا ہے، چاہے
اس میں ہر دائرۂ کار موجود ہو، اور کسی دوسرے وسیلے کے لیے جاری کردہ ٹوکن بھی ناکام ہوتا ہے
کیونکہ سامعین لازماً اسی گیٹ وے کا URL ہونا چاہیے۔ دونوں پر 401 ملتا ہے `invalid_token`.
بغیر ٹوکن کی درخواست کو 401 ملتا ہے، اس کے ساتھ کوئی خرابی کوڈ نہیں، بلکہ `scope` اور
`resource_metadata` تاکہ کلائنٹ کو معلوم ہو کہ کہاں سے آغاز کرنا ہے:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**اجازت** اس سوال کا جواب دیتی ہے: ”کیا اس کالر کو وہ کرنے کی اجازت ہے جو باڈی میں مانگا گیا ہے؟“ گیٹ وے
باڈی سے ٹول کا نام پڑھتا ہے (اس بات کی تصدیق کرنے کے بعد کہ ہیڈرز اس سے میل کھاتے ہیں) اور
مطلوبہ دائرۂ کار تلاش کرتا ہے۔ `slots:admin` مطلب ہے `slots:book`، کیونکہ
سرورز کو دائرۂ کار کی درجہ بندیوں کا لحاظ رکھنا چاہیے۔ دائرۂ کار نہ ہونے پر ایک ہی
چیلنج ملتا ہے جس میں کارروائی کے لیے درکار ہر دائرۂ کار درج ہوتا ہے:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

اخذ کردہ ہیڈرز کبھی اجازت نہیں دیتے۔ ایسی درخواست جس کے ہیڈرز میں
`get_forecast` درج ہو جبکہ باڈی میں کال ہو `book_slot` دائرۂ کار کی
منطق چلنے سے پہلے ہیڈر کی جانچ میں ناکام ہو جاتی ہے۔ کالر کی شناخت صرف ٹوکن کے `sub`
دعوے سے آتی ہے۔ گیٹ وے نظرانداز کرتا ہے `clientInfo` اور صرف اجازت یافتہ
ہیڈرز آگے بھیجتا ہے، اس لیے `X-User: admin` جیسا ہیڈر کبھی سرور تک نہیں پہنچتا۔

MCP سرور اسی ٹوکن کی دوبارہ توثیق کرتا اور دائرۂ کار دوبارہ جانچتا ہے، اس لیے ایسی درخواست
جو گیٹ وے کو بائی پاس کرے، وہ بھی ٹوکن کی اجازت سے زیادہ نہیں کر سکتی۔ جب
سرور فراہم کنندہ کو کال کرتا ہے تو وہ اپنی اسناد استعمال کرتا ہے، صارف کا ٹوکن کبھی نہیں۔

## دائرۂ کار غائب ہو تو اضافی اجازت حاصل کریں

جب میزبان کو `403 insufficient_scope`ملتا ہے، تو وہ:

1. پڑھتا ہے `scope` چیلنج سے۔
2. پہلے مانگے گئے دائرۂ کار اور چیلنج میں دیے گئے دائرۂ کار کا مجموعہ طلب کرتا ہے۔
   Python میں، `union_scopes()` کی جانب سے `mcp.client.auth.utils` یہ کام کیا جاتا ہے۔
3. رضامندی کا عمل چلاتا ہے۔ لیب جاری کنندہ رضامندی کی ایک callback کال کرتا ہے جسے ٹیسٹ
   منظوری، انکار، یا صرف کچھ دائرۂ کار دینے کے لیے ترتیب دے سکتا ہے۔
4. توثیق کرتا ہے `iss` اجازت کے جواب میں اسے ریکارڈ شدہ جاری کنندہ کے مقابل جانچتا ہے
   کوڈ کو حاصل کرنے سے پہلے (RFC 9207).
5. نئی درخواست کو نئے ٹوکن اور نئی درخواست ID کے ساتھ ایک بار دوبارہ بھیجتا ہے۔

کلائنٹ ہر سرور اور آپریشن کے لیے ایک بار اسٹیپ اَپ کی اجازت دیتا ہے۔ اگر صارف
انکار کرے تو کلائنٹ `StepUpDeclined`اٹھاتا ہے، اپنا موجودہ ٹوکن برقرار رکھتا ہے، اور
اس آپریشن کے لیے دوبارہ اشارہ نہیں کرتا۔ وہ کالز جنہیں پہلے والا ٹوکن
پہلے ہی اجازت دے چکا تھا، کام کرتی رہتی ہیں۔ اگر جاری کنندہ صرف کچھ اسکوپس منظور کرے تو دوبارہ کوشش
بھی ناکام ہو جاتی ہے اور کلائنٹ چکر میں پڑنے کے بجائے رک جاتا ہے۔

> [!NOTE]
> لیب جاری کنندہ میں براؤزر ری ڈائریکٹ، PKCE، دریافت، یا کلائنٹ
> رجسٹریشن نہیں ہے۔ یہ صرف رضامندی، اتحاد، `iss`اور دوبارہ کوشش کی منطق دکھاتا ہے۔ استعمال کریں
> مکمل [CIMD اجازت کا نمونہ](../../02-Security/samples/cimd-dcr-auth/README.md)
> یا مکمل اجازت کوڈ فلو کے لیے کوئی حقیقی شناخت فراہم کنندہ۔

## MCP ہاپ کے دوران ٹریس برقرار رکھیں

ہوسٹ درخواست کے `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

میں W3C ٹریس سیاق و سباق رکھتا ہے۔ ہر ہاپ اسی ٹریس ID اور نئی اسپین ID کے ساتھ ایک چائلڈ اسپین شروع کرتی ہے:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

گیٹ وے اور سرور کے اسپین ہم مرتبہ ہیں کیونکہ گیٹ وے
باڈی کو بغیر تبدیلی کے آگے بھیجتا ہے، اس لیے `_meta.traceparent` اب بھی ہوسٹ اسپین کا نام دیتا ہے۔
گیٹ وے کو سرور کا پیرنٹ بنانے کے لیے، اسے ابھی توثیق شدہ باڈی کو
دوبارہ لکھنا پڑے گا۔

فراہم کنندہ والے ہاپ پر سرور معیاری HTTP ہیڈرز میں ٹریس بھیجتا ہے۔ یہ
صرف `tracestate` اسی وقت آگے بھیجتا ہے جب اسے `traceparent` پار کیا گیا ہو، اور صرف
اجازت یافتہ بیگیج کیز برقرار رکھتا ہے۔ یہ سیمی کولن سے الگ کی گئی ممبر خصوصیات کو ہٹا دیتا ہے
کیونکہ کلیدوں کی اجازت یافتہ فہرست ان خصوصیات کی اجازت نہیں دیتی۔ اس سے
`user.email` ایک الگ ممبر کے طور پر اور `tenant`پر موجود خصوصیت کے طور پر، دونوں صورتوں میں حذف ہو جاتا ہے۔ خراب
`traceparent` کال کو ناکام نہیں کرتا۔ سرور نیا ٹریس شروع کرتا ہے اور
`tracestate`کو حذف کر دیتا ہے، جیسا کہ W3C Trace Context کا تقاضا ہے۔

## دوسرا سائیڈ ایفیکٹ کیے بغیر گم شدہ جواب پر دوبارہ کوشش کریں

2026-07-28 کو ایک خراب جوابی اسٹریم سے زیرِ عمل درخواست گم ہو جاتی ہے۔ کوئی
دوبارہ چلانا `Last-Event-ID` نہیں ہوتا۔ کلائنٹ کو نئی
درخواست ID کے ساتھ درخواست دوبارہ بھیجنی چاہیے، اس لیے آپ کی ایپلیکیشن کو دوبارہ کوشش محفوظ بنانی ہوگی۔

ٹیسٹ گیٹ وے ایک `book_slot` کال آگے بھیجتا ہے، بکنگ کو مکمل ہونے دیتا ہے، اور
پھر خالی ایونٹ اسٹریم لوٹاتا ہے۔ کلائنٹ کو کوئی جواب نہیں ملتا اور وہ
`ResponseLost`اٹھاتا ہے۔ پھر وہی دلائل، بشمول وہی
`operation_key`، نئی JSON-RPC ID کے تحت بھیجتا ہے۔ بکنگ اسٹور کی کلید کال کرنے والا
اور آپریشن کی کلید ہے، اس لیے وہ دوبارہ بکنگ کرنے کے بجائے پہلی بکنگ `replayed: true`
کے ساتھ لوٹاتا ہے۔ ایک مماثل ٹیسٹ دکھاتا ہے کہ نئی کلید سے دو بار بکنگ ہوگی،
اور ایک اور ٹیسٹ دکھاتا ہے کہ مختلف دلائل کے ساتھ ایک ہی کلید دوبارہ استعمال کرنے پر ناکامی ہوتی ہے۔

> [!TIP]
> ہر صارف کے ارادے کے لیے، پہلی کوشش سے پہلے، آپریشن کی کلید ایک بار بنائیں
> اور اس ارادے کی ہر دوبارہ کوشش میں اسے دوبارہ استعمال کریں۔

## معیاری تقاضے اور لیب میں طریقۂ کار

| قاعدہ | درجہ | ماخذ | لیب کا ثبوت |
| --- | --- | --- | --- |
| ہر درخواست پر `Mcp-Method` بھیجیں اور `Mcp-Name` پر `tools/call`, `resources/read`، اور `prompts/get` | لازمی | [معیاری درخواست ہیڈرز](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | روٹنگ ٹیسٹ |
| غائب یا غیر مماثل روٹنگ ہیڈر کو 400 کے ساتھ مسترد کریں اور `-32020` | لازمی | [سرور کی توثیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | روٹنگ ٹیسٹ |
| وہ درمیانی نظام جو آئینہ دار ہیڈرز پر انحصار کرتا ہے، غائب یا پرانے ورژن کو مسترد کرتا ہے | چاہیے | [سرور کی توثیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ورژن ٹیسٹ |
| سرور پیرامیٹرز پر تشریحات لگا سکتے ہیں؛ کلائنٹس انہیں آئینہ دار کرتے ہیں اور غلط تشریحات والے ٹولز کو خارج کرتے ہیں | کر سکتے ہیں / لازمی | [ٹول پیرامیٹرز سے کسٹم ہیڈرز](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ٹیسٹ |
| حساس پیرامیٹرز پر تشریحات نہ لگائیں | نہیں لگانا چاہیے | [ٹولز: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` واحد تشریح شدہ قدر ہے |
| ہیڈر کی قدروں کو باڈی کے مقابل جانچیں؛ غیر شناخت شدہ `Mcp-Param-*` ہیڈرز | لازمی | [کسٹم ہیڈرز کے لیے سرور کا برتاؤ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ٹیسٹ |
| ہیڈر کی توثیق کریں اور غلط ہونے پر اسے 403 کے ساتھ مسترد کریں `Origin` ہیڈر | لازمی | [سیکیورٹی اور اینڈپوائنٹ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin ٹیسٹ |
| ٹوکن کے آڈینس کی توثیق کریں؛ غلط یا میعاد ختم شدہ ٹوکن پر 401 لوٹائیں | لازمی | [ٹوکن ہینڈلنگ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | توثیق کے ٹیسٹ |
| کلائنٹ کا ٹوکن اپ اسٹریم API کو نہ دیں | نہیں کرنا چاہیے | [سیکیورٹی کے پہلو](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | فراہم کنندہ کی اسناد کا ٹیسٹ |
| 403 کے ساتھ `insufficient_scope`, `scope`، اور `resource_metadata`لوٹائیں، اور ایک ہی چیلنج میں تمام درکار اسکوپس درج کریں | چاہیے | [رن ٹائم پر ناکافی اسکوپ کی خرابیاں](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | اسکوپ ٹیسٹ |
| اسکوپ کی درجہ بندیوں کا خیال رکھیں | لازمی | [اسٹیپ اَپ اجازت کا فلو](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` ٹیسٹ |
| اسکوپس کا اتحاد طلب کریں، زیادہ سے زیادہ چند بار دوبارہ کوشش کریں، اور کوششوں کا سراغ رکھیں | چاہیے | [اسٹیپ اَپ اجازت کا فلو](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | اسٹیپ اَپ ٹیسٹ |
| موجود ہونے پر `iss` کوڈ حاصل کرنے سے پہلے اس کی توثیق کریں | لازمی | [اجازت کے جواب کی توثیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 ٹیسٹ |
| موجود ہونے پر، `traceparent`, `tracestate`، اور `baggage` W3C فارمیٹس کی پیروی کریں | لازمی | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | ٹریس ٹیسٹ |
| خراب اسٹریم سے درخواست کو نئی درخواست ID کے ساتھ دوبارہ جاری کریں | لازمی | [تبدیلیوں کی فہرست کا اندراج 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | جواب گم ہونے کے ٹیسٹ |
| نامعلوم ٹولز کو مسترد کریں، آگے بھیجے جانے والے ہیڈرز کی اجازت یافتہ فہرست رکھیں، بیگیج فلٹر کریں، اور آپریشن کی کلید استعمال کریں | طریقۂ کار | یہ لیب | تمام ٹیسٹ گروپس |

## چیکس کو Azure API Management سے منسلک کریں (اختیاری)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) انہی چیکس کا Azure API
Management پالیسی کے طور پر خاکہ پیش کرتا ہے، جو
[APIM کی حد ترتیب دیں](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
یہ توثیق کے لیے `validate-jwt` استعمال کرتا ہے، باڈی کو
`preserveContent: true`کے ذریعے پار کرتا ہے، `Mcp-Method`, `Mcp-Name`، اور
`Mcp-Param-Region` کا باڈی سے موازنہ کرتا ہے، توثیق شدہ ٹوکن سے اسکوپس چیک کرتا ہے، اور
کے ساتھ درخواست آگے بھیجتا ہے۔ `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` غیر آزمودہ اختیاری مشق ہے۔ اسے تعینات یا چلایا نہیں گیا۔ اس پر انحصار کرنے سے پہلے
> اسے غیر پیداواری API Management انسٹینس میں آزمائیں۔
> Python اور TypeScript کے ٹیسٹ حوالہ جاتی برتاؤ ہیں۔

## SDK کے فرق جو آپ کو نظر آئیں گے

- **غلط تشریحات:** Python `InvalidSignature` اُٹھاتا ہے جب آپ
  ٹول رجسٹر کرتے ہیں۔ TypeScript 2.4.0 ایک انتباہ لاگ کرتا ہے اور پھر بھی اسے رجسٹر کر لیتا ہے، اس لیے
  TypeScript ٹیسٹ گیٹ وے کے اپنے تشریحی اسکینر کو جانچتا ہے۔
- **روٹنگ کی جانچ:** Python کا `classify_inbound_request()` جانچتا ہے `Mcp-Name`.
  TypeScript SDK اپنی موجودگی اور نام کی جانچ اندرونی طور پر کرتا ہے، اس لیے
  `src/gateway.ts` یہ کام خود انجام دیتا ہے۔
- **غائب ٹوکن کا چیلنج:** دونوں لیب گیٹ ویز، RFC 6750 کے سیکشن 3.1 کی سفارش کے مطابق، جب
  ٹوکن غائب ہو تو کوئی ایرر کوڈ نہیں بھیجتے۔ TypeScript SDK کا اپنا
  طریقۂ کار `requireBearerAuth` شامل کرتا ہے `invalid_token`.
- **ٹاپولوجی:** Python گیٹ وے، سرور، اور فراہم کنندہ کو تین
  لوپ بیک لسنرز کے طور پر چلاتا ہے۔ TypeScript صرف گیٹ وے کو لوپ بیک پر چلاتا ہے اور
  سرور اور فراہم کنندہ کو عمل کے اندر کال کرتا ہے۔

## برتاؤ کی تصدیق کریں

Python میں 44 ٹیسٹ ہیں، `test_gateway.py`میں، اور TypeScript میں 27 ٹیسٹ ہیں،
`test/gateway.test.ts`میں۔ یہ آف لائن ہیں اور عارضی لوپ بیک پورٹس استعمال کرتے ہیں۔

| معیار | Python ٹیسٹ | TypeScript ٹیسٹ |
| --- | --- | --- |
| درست درخواست جس میں `Mcp-Name` نہیں ہے، کامیاب ہوتی ہے | `test_tools_list_without_mcp_name_passes` | "tools/فہرست، Mcp-Name کے بغیر، کامیاب ہوتی ہے" |
| `Mcp-Name` URI ہے `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | منتقل نہیں کیا گیا |
| غائب یا غیر مماثل `Mcp-Method` کو 400 ملتا ہے اور `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method غائب ہو تو 400 اور -32020 کے ساتھ مسترد ہوتا ہے"، "باڈی سے اختلاف کرنے والا Mcp-Method مسترد ہوتا ہے" |
| غائب یا غیر مماثل `Mcp-Name` کو مسترد کیا جاتا ہے اور آگے نہیں بھیجا جاتا | `test_missing_mcp_name_on_tools_call_rejected` | "باڈی سے اختلاف کرنے والا Mcp-Name مسترد ہوتا ہے اور آگے نہیں بھیجا جاتا"، "Mcp-Name کے بغیر tools/کال مسترد ہوتی ہے اور آگے نہیں بھیجی جاتی" |
| پروٹوکول ورژن کی جانچ ہوتی ہے | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "پروٹوکول ورژن غائب ہو تو -32020 اور پرانا ہو تو -32022 ہوتا ہے" |
| بار بار آنے والے ہیڈرز، `Origin`، اور GET مسترد کیے جاتے ہیں | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "روٹنگ ہیڈر کی تکرار مسترد ہوتی ہے" |
| درست `Mcp-Param-Region` تشریح آئینہ دار اور توثیق شدہ ہوتی ہے | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "درج کردہ اسکیما میں x-mcp-header ہوتا ہے اور SDK کلائنٹ اسے آئینہ دار کرتا ہے" |
| غلط تشریح مسترد ہوتی ہے | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "درست اور غلط x-mcp-header تشریحات" |
| ہیڈر/باڈی سے اختلاف کرے یا غائب ہو تو `Mcp-Param` ہیڈر مسترد ہوتا ہے | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "باڈی سے اختلاف کرنے والا Region ہیڈر مسترد ہوتا ہے اور آگے نہیں بھیجا جاتا"، "غائب Region ہیڈر مسترد ہوتا ہے" |
| غیر شناخت شدہ `Mcp-Param` ہیڈر آگے بھیجا جاتا ہے مگر کوئی اجازت نہیں دیتا | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | منتقل نہیں کیا گیا |
| توثیق: غائب ٹوکن، جاری کنندہ، آڈینس، میعاد ختم ہونا، دستخط | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "غائب ٹوکن پر 401، ریسورس میٹاڈیٹا اور کوئی ایرر کوڈ نہیں ملتا"، "ہر اسکوپ موجود ہونے کے باوجود غلط جاری کنندہ کے ٹوکن پر 401 ملتا ہے"، "کسی دوسرے ریسورس کے ٹوکن پر 401 ملتا ہے"، "میعاد ختم شدہ ٹوکن پر 401 ملتا ہے" |
| اجازت: اسکوپس، جاری کنندہ سے الگ رکھے گئے | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "غائب اسکوپ پر 403 ملتا ہے insufficient_scope اور درخواست کرنے کے لیے اسکوپ کے ساتھ" |
| پروجیکٹ کیے گئے ہیڈرز اور `clientInfo` اجازت نہیں دیتے | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "پروجیکٹ کیے گئے ہیڈرز اجازت نہیں دیتے: ہیڈرز ایک مجاز ٹول کا نام بتاتے ہیں، باڈی دوسرے کا"، "شناخت ٹوکن سے حاصل ہوتی ہے، clientInfo یا ہیڈر سے نہیں" |
| سرور اسکوپس دوبارہ چیک کرتا ہے | `test_server_rechecks_scope_when_gateway_bypassed` | "گیٹ وے کو بائی پاس کرنے پر سرور اسکوپس دوبارہ چیک کرتا ہے" |
| اسٹیپ اَپ: چیلنج، رضامندی، اتحاد، ایک بار دوبارہ کوشش | `test_step_up_challenge_consent_union_and_single_retry` | "چیلنج، رضامندی، اسکوپس کا اتحاد، اور ایک بار دوبارہ کوشش" |
| اسٹیپ اَپ سے انکار پر موجودہ رسائی برقرار رہتی ہے اور چکر نہیں چلتا | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "انکار پر موجودہ رسائی برقرار رہتی ہے اور چکر نہیں چلتا" |
| اسٹیپ اَپ کی دوبارہ کوششوں کی حد مقرر ہے | `test_step_up_bounded_when_issuer_grants_subset` | "جاری کنندہ کی جانب سے صرف کچھ اسکوپس منظور ہونے پر دوبارہ کوششوں کی حد مقرر ہے" |
| RFC 9207 `iss` کوڈ کے تبادلے سے پہلے چیک کیا جاتا ہے | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: غلط یا غائب iss، ٹوکن کے تبادلے سے پہلے عمل روک دیتا ہے" |
| فراہم کنندہ تک ایک ہی ٹریس ID اور درست پیرنٹ لنکس | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ایک ہی ٹریس ID، نئی اسپین IDs، tracestate برقرار، حساس بیگیج حذف" |
| `tracestate` برقرار، حساس بیگیج حذف، صارف کا ٹوکن آگے نہیں بھیجا جاتا | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ایک ہی ٹریس ID، نئی اسپین IDs، tracestate برقرار، حساس بیگیج حذف" |
| خراب `traceparent` نیا ٹریس شروع کرتا ہے | `test_malformed_traceparent_starts_new_trace_not_rejected` | "خراب traceparent کال ناکام کرنے کے بجائے نیا ٹریس شروع کرتا ہے" |
| جواب گم ہو جائے: نئی ID، وہی کلید، ایک سائیڈ ایفیکٹ، کوئی `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "نئی درخواست ID، وہی آپریشن کلید، ایک بکنگ" |
| آخری دوبارہ کوشش باقی نہ ہونے پر گم شدہ جواب یہ خرابی اٹھاتا ہے `ResponseLost` | `test_fresh_key_retry_would_double_book` | "جب دوبارہ کوششیں ختم ہو جائیں تو گم شدہ جواب ResponseLost کے طور پر ظاہر ہوتا ہے" |
| نئی کلید سے دو بار بکنگ ہو جاتی ہے، اور نئے آرگیومنٹس کے ساتھ دوبارہ استعمال ہونے والی کلید ناکام ہو جاتی ہے | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | منتقل نہیں کیا گیا |
| دستاویزی ڈیمو کا آؤٹ پٹ میل کھاتا ہے | `test_documented_demo_output` | قابل اطلاق نہیں |

## اس لیب میں کن چیزوں کا احاطہ نہیں کیا گیا

- حقیقی شناخت فراہم کنندہ، براؤزر ری ڈائریکٹس، PKCE، اجازت سرور کی دریافت،
  کلائنٹ رجسٹریشن، اور ریفریش ٹوکنز۔
- OpenTelemetry SDK اور ایکسپورٹر۔ لیب اسپینز کو میموری میں ریکارڈ کرتی ہے تاکہ ٹیسٹس
  ان کی توثیق کر سکیں۔
- گیٹ وے پر جوابات کی کیشنگ۔ ہر نتیجے کا `cacheScope` اس سے پہلے جانچیں کہ کوئی
  مشترکہ درمیانی کیش اسے محفوظ کرے۔
- Tasks ایکسٹینشن، شرح کی تحدید، اور پروڈکشن کلیدوں کا انتظام۔

## ماخذی نسبت

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`، اور
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (ایک نامعتبر کو مسترد کرتی ہے `x-mcp-header` رجسٹریشن کے وقت) اور
  `src/mcp/client/auth/utils.py` (`union_scopes` اور
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) اور
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- لیب کے طریقے پیروی کرتے ہیں `02-Security/samples/cimd-dcr-auth` اس
  ذخیرۂ کوڈ میں، اسے تبدیل کیے بغیر۔
- [اسٹریم ایبل HTTP ٹرانسپورٹ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [اجازت کاری](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  اور [2026-07-28 کی تبدیلیوں کی فہرست](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)، اور
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

واپس جائیں [Advanced Topics کے اسباق](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->