# سیاست درگاه: درخواست را بر اساس چیزی مجاز بدانید که درگاه واقعاً ارسال می‌کند

> این درس بر اساس [مشخصات MCP نسخه 2026-07-28 است](https://modelcontextprotocol.io/specification/2026-07-28).

در بسیاری از استقرارهای MCP، سرور پشت یک درگاه قرار دارد. درگاه ترافیک را مسیریابی،
محدودسازی نرخ و مجازسازی می‌کند، اغلب بدون تجزیه JSON. از نسخه
2026-07-28، کلاینت‌های HTTP روش JSON-RPC، نام ابزار یا منبع،
و آرگومان‌های منتخب ابزار را در سرآیندهای HTTP کپی می‌کنند تا درگاه‌ها بتوانند این کارها را
با هزینه کم انجام دهند. این سرآیندها ادعاهایی از سوی کلاینت هستند، نه واقعیت. در این آزمایشگاه،
درگاهی می‌سازید که ثابت می‌کند سرآیندها با بدنه مطابقت دارند، توکن را احراز هویت می‌کند،
و سپس مجوز را بر اساس توکن و بدنه‌ای که ارسال می‌کند صادر می‌کند؛ هرگز صرفاً بر اساس
یک سرآیند.

پیشخوان ورودی یک ساختمان اداری را تصور کنید. برچسب بازدیدکننده شما می‌گوید «طبقهٔ ۳،
جلسه با سام». نگهبان بررسی می‌کند که برچسب با رزرو در
دفتر ثبت بازدیدکنندگان مطابقت داشته باشد، کارت شناسایی‌تان را بررسی می‌کند و بر اساس رزرو و کارت
شناسایی تصمیم می‌گیرد. اگر برچسب با رزرو مغایرت داشته باشد، باید به پذیرش برگردید،
و برچسب به‌تنهایی هرگز دری را باز نمی‌کند.

## اهداف یادگیری

- بررسی `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`و `Mcp-Param-*`
  آن را با بدنهٔ JSON-RPC تطبیق دهید و در صورت عدم تطابق، با HTTP 400 رد کنید و `-32020`.
- یک آرگومان غیرمحرمانهٔ ابزار را با `x-mcp-header`حاشیه‌نویسی کنید و
  حاشیه‌نویسی‌هایی را که مشخصات منع می‌کند تشخیص دهید.
- احراز هویت را (امضا، صادرکننده، مخاطب، انقضا) از
  مجازسازی (دامنه‌ها)جدا نگه دارید و ثابت کنید که سرآیندهای نگاشت‌شده هرگز دسترسی اعطا نمی‌کنند.
- یک `403 insufficient_scope` چالش برگردانید، سپس مرحلهٔ ارتقای دسترسی محدودی اجرا کنید که
  مجموع دامنه‌ها را درخواست می‌کند و با کاربری که نمی‌پذیرد برخورد می‌کند.
- زمینهٔ رهگیری W3C را `traceparent`, `tracestate`و `baggage` در پرش MCP به یک ارائه‌دهندهٔ
  پایین‌دستی منتقل کنید و داده‌های حساس اضافی را در مسیر حذف کنید.
- نوشتنی را که پاسخ آن از دست رفته، با شناسهٔ درخواست جدید و همان کلید عملیات
  تکرار کنید تا نوشتن فقط یک‌بار انجام شود.

## پیش‌نیازها

درس‌های [سلام MCP محافظت‌شده با OAuth](../mcp-oauth2-demo/README.md),
[مسیریابی درخواست‌های ابزار MCP](../mcp-routing/README.md)و
[درخواست‌های بدون حالت و شناسه‌گردان‌های صریح](../../03-GettingStarted/17-stateless-core/README.md).
نمونهٔ مجوزدهی [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
بررسی سرآیند و RFC 9207 را معرفی می‌کند که این آزمایشگاه بر پایهٔ آن‌ها ساخته شده است.

| زبان | محیط اجرا | نسخهٔ ثابت SDK | دستورالعمل‌ها |
| --- | --- | --- | --- |
| پایتون | Python 3.13.17 | `mcp==2.3.0` | [راهکار پایتون](solution/python/README.md) |
| تایپ‌اسکریپت | Node.js 26.14.0 | `@modelcontextprotocol/server` و `@modelcontextprotocol/client` 2.4.0 | [راهکار تایپ‌اسکریپت](solution/typescript/README.md) |

به اشتراک ابری، ارائه‌دهندهٔ هویت واقعی یا
اعتبارنامه‌های عملیاتی نیاز ندارید. همه‌چیز روی `127.0.0.1` اجرا می‌شود؛ همراه با صادرکننده‌ای محلی که کلید امضایش عمداً عمومی است، پس هرگز از آن استفادهٔ مجدد نکنید. سیاست مدیریت API آزور
در پایان این درس، اختیاری و آزمایشی‌نشده است.
این بخش انتخابی است.

## جریان درخواست چگونه کار می‌کند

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

هر راهکار چهار بخش یکسان دارد:

| بخش | پایتون | تایپ‌اسکریپت | کارکرد |
| --- | --- | --- | --- |
| درگاه | `gateway.py` | `src/gateway.ts` | اعتبارسنجی، احراز هویت و مجازسازی می‌کند، یک بازهٔ رهگیری ثبت می‌کند و دقیقاً همان بایت‌هایی را که بررسی کرده ارسال می‌کند. |
| سرور MCP | `server.py` | `src/server.ts` | ارائه می‌دهد `get_forecast(region)` و `book_slot(operation_key, region, slot)`، دامنه‌ها را دوباره بررسی می‌کند و ارائه‌دهنده را فراخوانی می‌کند. |
| کلاینت میزبان | `client.py` | `src/client.ts` | سرآیندها را همسان می‌کند، دامنه‌ها را ارتقا می‌دهد، زمینهٔ رهگیری را منتقل می‌کند و پاسخ‌های ازدست‌رفته را ایمن تکرار می‌کند. |
| صادرکنندهٔ آزمایشگاه | `tokens.py` | `src/tokens.ts` | توکن‌های HS256 را صادر و تأیید می‌کند و تبادل رضایت و کد ساختگی را اجرا می‌کند. |

## اجرای آزمایشگاه

از [`solution/python`](solution/python/README.md)، SDK نسخه‌ثابت را نصب کنید و
کلاینت میزبان را اجرا کنید. این کار ارائه‌دهنده، سرور MCP و درگاه را
روی درگاه‌های حلقه‌باز محلیِ آزاد راه‌اندازی می‌کند.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

خروجی مورد انتظار:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| خروجی | آنچه نشان می‌دهد |
| --- | --- |
| `tools/list` | هیچ‌یک از دو ابزار مستثنا نشده‌اند، بنابراین حاشیه‌نویسی هر دو `x-mcp-header` معتبر است. |
| `same_trace` | بازهٔ رهگیری سرور، شناسهٔ رهگیری میزبان را دارد. |
| `provider hop` | میزبان ارسال کرد `tenant=contoso,user.email=alice@example.com`. فقط عضوِ `tenant` فهرست مجاز به ارائه‌دهنده رسید. |
| `step-up consent` | توکن دارای `forecast:read`بود. چالش `book_slot` درخواست کرد و کلاینت مجموع هر دو مورد را درخواست کرد. `slots:book`دامنه‌ها را درخواست کرد. |
| `book_slot` | درگاه نخستین پاسخ را پس از ثبت رزرو حذف کرد. تکرار از شناسهٔ درخواست جدید و همان کلید عملیات استفاده کرد، بنابراین مخزن رزرو ثبت‌شده را بازپخش کرد، به‌جای آنکه رزرو دومی بسازد. |

راهکار تایپ‌اسکریپت فقط آزمون دارد. از
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## سرآیندهای مسیریابی را با بدنه تطبیق دهید

کلاینت Streamable HTTP در هر POST این سرآیندها را ارسال می‌کند. درگاه می‌تواند
آن‌ها را بدون تجزیهٔ JSON بخواند، پس ابتدا باید ثابت کند که درست هستند.

| سرآیند | منبع در بدنه | الزامی در |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | هر درخواست |
| `Mcp-Method` | `method` | هر درخواست |
| `Mcp-Name` | `params.name` | `tools/call` و `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

روشی که چیزی را مشخص نمی‌کند، مانند `tools/list` یا `server/discover`، هیچ
`Mcp-Name`ندارد و درگاه آن را می‌پذیرد:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

از یک درخواست معتبر شروع کنید و یک چیز را تغییر دهید؛ درگاه پیش از ارسال هر چیزی آن را رد می‌کند
این‌ها همان موارد منفی‌ای هستند که نمونهٔ امنیتی
[2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
برای سرور خود می‌فرستد:

| تغییر در درخواست معتبر | نتیجه | آزمون پایتون |
| --- | --- | --- |
| حذف `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ارسال `Mcp-Method: tools/list` با یک `tools/call` بدنه | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ارسال `tools/call` بدون `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ارسال `resources/read` با `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| حذف `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ارسال `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` با `data.supported` | `test_older_protocol_version_rejected_400_32022` |

درخواست معتبر `tools/list` بالا، بدون `Mcp-Name`، است
`test_tools_list_without_mcp_name_passes`.

برای `resources/read`, `Mcp-Name` URI را حمل می‌کند، برای مثال
`Mcp-Name: forecast://regions`. مقداری که نمی‌تواند به‌صورت ASCII ساده منتقل شود، از
نشانگر ویژهٔ `=?base64?...?=` استفاده می‌کند و درگاه پیش از مقایسه آن را رمزگشایی می‌کند.

درگاه بررسی‌هایش را با ترتیبی ثابت انجام می‌دهد و هر خطا درخواست را متوقف می‌کند تا
چیزی ارسال نشود:

1. درخواست مرورگر را رد کنید `Origin` (403)، بدنهٔ غیر JSON را (415)یا بدنه‌ای بزرگ‌تر از
   64 KB (413).
2. توکن حامل را احراز هویت کنید (401).
3. یک درخواست JSON-RPC را تجزیه کنید (`-32700` یا `-32600`).
4. سرآیند مسیریابی تکراری، یک `MCP-Protocol-Version`
   (`-32020`)مفقود یا نسخه‌ای را که درگاه پشتیبانی نمی‌کند رد کنید (`-32022`).
5. را بررسی کنید `Mcp-Method` و `Mcp-Name` را با بدنه تطبیق دهید (`-32020`).
6. ابزار یا روش را در سیاست درگاه جست‌وجو کنید. هر موردی که فهرست نشده باشد،
   403 `access_denied`.
7. هر `Mcp-Param-*` سرآیند را با آرگومان‌های ابزار تطبیق دهید (`-32020`).
8. دامنه‌ها را بررسی کنید (403 `insufficient_scope`).
9. یک بازهٔ رهگیری درگاه ثبت کنید و بایت‌های اعتبارسنجی‌شده را ارسال کنید.

سرآیندی که با بدنه مغایرت داشته باشد، با HTTP 400 و یک خطای JSON-RPC رد می‌شود؛
برای مثال:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## یک آرگومان غیرمحرمانه را با `Mcp-Param-Region`

همسان کنید `Mcp-Param-{Name}`
سرور می‌تواند از کلاینت‌ها بخواهد یک آرگومان ابزار را در یک

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` سرآیند کپی کنند. منطقهٔ پیش‌بینی محرمانه نیست، بنابراین سرور پایتون آن را حاشیه‌نویسی می‌کند:
`Mcp-Param-Region: north` سپس این شِمای ویژگی را برمی‌گرداند و کلاینت با هر فراخوانی این مورد را ارسال می‌کند:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

طبق مشخصات، حاشیه‌نویسی وقتی نامعتبر است که مقدار آن خالی باشد، یک توکن RFC 9110
نباشد یا با حاشیه‌نویسی دیگری که از نظر بزرگی و کوچکی حروف یکسان است تکرار شود. همچنین
حاشیه‌نویسی روی یک `number`, `object`یا `array` پارامتر، یا روی یک ویژگی
که از طریق `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
یا `$ref`به آن می‌رسند نیز نامعتبر است. کلاینت‌ها باید ابزاری را که حاشیه‌نویسی نامعتبر دارد از فهرست ابزارهای خود حذف کنند.
SDK پایتون فراتر می‌رود و از ثبت ابزار جلوگیری می‌کند.

> [!IMPORTANT]
> پروکسی‌ها، متعادل‌کننده‌های بار و گزارش‌ها می‌توانند مقادیر سرآیند را ببینند. هرگز
> گذرواژه، کلید API، توکن یا دادهٔ شخصی را حاشیه‌نویسی نکنید. مشخصات می‌گوید سرورها
> **نباید** این کار را انجام دهند.

درگاه همچنین یک `Mcp-Param-*` سرآیند ناشناخته را طبق الزامات
مشخصات ارسال می‌کند، اما آن سرآیند هرگز تصمیم سیاستی را تغییر نمی‌دهد.

## ابتدا احراز هویت کنید، سپس بر اساس بدنه مجازسازی کنید

درگاه دو بررسی جداگانه اجرا می‌کند و برای هرکدام آزمونی وجود دارد که خطا را به‌طور
مستقل پوشش می‌دهد.

**احراز هویت** به این پرسش پاسخ می‌دهد: «چه کسی تماس می‌گیرد؟» درگاه
امضا، `iss`, `aud`و `exp`را تأیید می‌کند. توکنی از صادرکننده‌ای دیگر، حتی
اگر همهٔ دامنه‌ها را داشته باشد، رد می‌شود؛ توکنی که برای منبع دیگری صادر شده نیز رد می‌شود،
چون مخاطب باید نشانی اینترنتی همین درگاه باشد. هر دو با 401 رد می‌شوند. `invalid_token`.
درخواست بدون توکن با 401 و بدون کد خطا پاسخ داده می‌شود، به‌علاوهٔ `scope` و
`resource_metadata` تا کلاینت بداند از کجا شروع کند:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**مجازسازی** به این پرسش پاسخ می‌دهد: «آیا این فراخواننده مجاز است کاری را که بدنه درخواست می‌کند انجام دهد؟» درگاه
نام ابزار را از بدنه می‌خواند (پس از اطمینان از تطابق سرآیندها با آن) و
دامنهٔ موردنیاز را جست‌وجو می‌کند. `slots:admin` شامل `slots:book`می‌شود، زیرا
سرورها باید سلسله‌مراتب دامنه‌ها را در نظر بگیرند. اگر دامنه‌ای وجود نداشته باشد، یک
چالش واحد برمی‌گردد که همهٔ دامنه‌های موردنیاز عملیات را فهرست می‌کند:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

سرآیندهای نگاشت‌شده هرگز مجوز نمی‌دهند. درخواستی که سرآیندهایش نام
`get_forecast` را دارند، درحالی‌که بدنه `book_slot` را فراخوانی می‌کند، پیش از اجرای
هرگونه منطق دامنه‌ای، در بررسی سرآیند رد می‌شود. هویت فراخواننده فقط از ادعای `sub`
توکن می‌آید. درگاه `clientInfo` را نادیده می‌گیرد و فقط یک فهرست مجاز از
سرآیندها را ارسال می‌کند؛ بنابراین سرآیندی مانند `X-User: admin` هرگز به سرور نمی‌رسد.

سرور MCP همان توکن را دوباره اعتبارسنجی و دامنه‌ها را دوباره بررسی می‌کند، بنابراین درخواستی
که درگاه را دور بزند نیز نمی‌تواند فراتر از مجوز توکن عمل کند. هنگامی که
سرور ارائه‌دهنده را فراخوانی می‌کند، از اعتبارنامهٔ خودش استفاده می‌کند، نه از توکن کاربر.

## وقتی دامنه‌ای کم است، سطح دسترسی را ارتقا دهید

وقتی میزبان `403 insufficient_scope`را دریافت می‌کند، این کارها را انجام می‌دهد:

1. از چالش، `scope` را می‌خواند.
2. مجموع دامنه‌هایی را که پیش‌تر درخواست کرده بود به‌اضافهٔ دامنه‌های
   چالش‌شده درخواست می‌کند. در پایتون، `union_scopes()` از `mcp.client.auth.utils` این کار را انجام می‌دهد.
3. رضایت‌گیری را اجرا می‌کند. صادرکنندهٔ آزمایشگاه تابع بازخورد رضایتی را فراخوانی می‌کند که آزمون می‌تواند تنظیم کند
   تا تأیید کند، رد کند یا فقط برخی دامنه‌ها را اعطا کند.
4. اعتبارسنجی می‌کند `iss` در پاسخ مجوزدهی، در برابر صادرکنندهٔ ثبت‌شده
   پیش از بازخرید کد (RFC 9207).
5. درخواست اصلی را یک بار، با توکن جدید و شناسهٔ درخواست جدید، دوباره امتحان می‌کند.

کلاینت برای هر سرور و عملیات، یک بار ارتقای سطح دسترسی را مجاز می‌داند. اگر کاربر
رد کند، کلاینت خطا `StepUpDeclined`را ایجاد می‌کند، توکن فعلی‌اش را نگه می‌دارد و
برای آن عملیات دوباره درخواست نمی‌کند. فراخوانی‌هایی که توکن قدیمی قبلاً
مجاز کرده بود همچنان کار می‌کنند. اگر صادرکننده فقط بخشی از دامنه‌ها را اعطا کند، تلاش مجدد
دوباره شکست می‌خورد و کلاینت به‌جای ورود به چرخه، متوقف می‌شود.

> [!NOTE]
> صادرکنندهٔ آزمایشگاهی، تغییرمسیر مرورگر، PKCE، کشف یا ثبت کلاینت ندارد.
> فقط منطق رضایت، اجتماع دامنه‌ها، `iss`و تلاش مجدد را نشان می‌دهد. برای
> جریان کامل کد مجوزدهی، از [نمونهٔ مجوزدهی CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> یا یک ارائه‌دهندهٔ هویت واقعی استفاده کنید.

## انتقال ردگیری در سراسر مرحلهٔ MCP

میزبان، زمینهٔ ردگیری W3C را در درخواست، درون `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

هر مرحله یک بازهٔ فرزند با همان شناسهٔ ردگیری و یک شناسهٔ بازهٔ جدید آغاز می‌کند:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

بازه‌های دروازه و سرور هم‌جوارند، چون دروازه بدنهٔ
درخواست را بدون تغییر ارسال می‌کند؛ بنابراین `_meta.traceparent` همچنان به بازهٔ میزبان اشاره می‌کند. برای اینکه
دروازه والد سرور باشد، باید بدنه‌ای را که همین حالا
اعتبارسنجی کرده، بازنویسی کند.

در مرحلهٔ ارائه‌دهنده، سرور ردگیری را در سرآیندهای استاندارد HTTP می‌فرستد. سرور
آن را فقط `tracestate` در صورتی ارسال می‌کند که `traceparent` تجزیه شده باشد، و فقط کلیدهای مجاز فهرست‌مجازِ بار اضافی را نگه می‌دارد.
ویژگی‌های اعضا را که با نقطه‌ویرگول جدا شده‌اند حذف می‌کند،
چون فهرست مجاز کلیدها اجازهٔ این ویژگی‌ها را نمی‌دهد. این کار
`user.email` را هم به‌عنوان عضوی جداگانه و هم به‌عنوان ویژگی‌ای روی `tenant`حذف می‌کند. مقدار نامعتبرِ
`traceparent` باعث شکست فراخوانی نمی‌شود. سرور ردگیری جدیدی آغاز می‌کند و
`tracestate`را حذف می‌کند، همان‌طور که W3C Trace Context ایجاب می‌کند.

## تلاش دوباره برای پاسخ ازدست‌رفته، بدون ایجاد اثر جانبی دوم

در 2026-07-28، یک جریان پاسخ معیوب باعث ازدست‌رفتن درخواستِ در حال اجرا می‌شود. هیچ
بازپخش `Last-Event-ID` خودکاری وجود ندارد. کلاینت باید درخواست را دوباره، با یک شناسهٔ
درخواست جدید بفرستد؛ بنابراین برنامهٔ شما باید تلاش مجدد را ایمن کند.

دروازهٔ آزمایشی یک فراخوانی `book_slot` را عبور می‌دهد، اجازه می‌دهد رزرو ثبت شود و
سپس جریان رویداد خالی‌ای برمی‌گرداند. کلاینت پاسخی نمی‌بیند و خطای
`ResponseLost`را ایجاد می‌کند. سپس همان آرگومان‌ها، از جمله همان
`operation_key`کلید را با شناسهٔ JSON-RPC جدید می‌فرستد. مخزن رزرو بر اساس فراخواننده
و کلید عملیات دسته‌بندی شده است؛ بنابراین رزرو نخست را با `replayed: true`
برمی‌گرداند، نه اینکه دوباره رزرو کند. یک آزمون متناظر نشان می‌دهد که کلید تازه دو بار رزرو می‌کند
و آزمون دیگری نشان می‌دهد که استفادهٔ دوباره از یک کلید با آرگومان‌های متفاوت شکست می‌خورد.

> [!TIP]
> کلید عملیات را برای هر خواست کاربر، پیش از نخستین تلاش، یک بار تولید کنید
> و برای همهٔ تلاش‌های مجددِ همان خواست از آن استفاده کنید.

## الزامات هنجاری و رویهٔ آزمایشگاهی

| قاعده | سطح | منبع | شواهد آزمایشگاهی |
| --- | --- | --- | --- |
| در هر درخواست، `Mcp-Method` را بفرستید و `Mcp-Name` را در `tools/call`, `resources/read`بفرستید، و `prompts/get` | الزامی | [سرآیندهای استاندارد درخواست](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | آزمون‌های مسیریابی |
| اگر سرآیند مسیریابی وجود نداشت یا با مقدار مورد انتظار تطابق نداشت، با 400 رد کنید و `-32020` | باید | [اعتبارسنجی سرور](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | آزمون‌های مسیریابی |
| یک واسطه که به سرآیندهای آینه‌شده متکی است، نسخهٔ غایب یا قدیمی‌تر را رد می‌کند | بهتر است | [اعتبارسنجی سرور](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | آزمون‌های نسخه |
| سرورها می‌توانند پارامترها را حاشیه‌نویسی کنند؛ کلاینت‌ها آن‌ها را آینه می‌کنند و ابزارهایی را که حاشیه‌نویسی نامعتبر دارند حذف می‌کنند | مجاز است / باید | [سرآیندهای سفارشی از پارامترهای ابزار](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` آزمون‌ها |
| پارامترهای حساس را حاشیه‌نویسی نکنید | نباید | [ابزارها: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` تنها مقداری است که حاشیه‌نویسی شده |
| مقادیر سرآیند را با بدنه اعتبارسنجی کنید؛ سرآیندهای ناشناخته را `Mcp-Param-*` عبور دهید | باید | [رفتار سرور برای سرآیندهای سفارشی](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` آزمون‌ها |
| سرآیند `Origin` را اعتبارسنجی کنید و مقدار نامعتبر را با 403 رد کنید | باید | [امنیت و نقطهٔ پایانی](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | آزمون مبدأ |
| مخاطب توکن را اعتبارسنجی کنید؛ برای توکن نامعتبر یا منقضی‌شده 401 برگردانید | باید | [مدیریت توکن](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | آزمون‌های احراز هویت |
| توکن کلاینت را به API بالادستی منتقل نکنید | نباید | [ملاحظات امنیتی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | آزمون اعتبارنامهٔ ارائه‌دهنده |
| 403 را همراه با `insufficient_scope`, `scope`و `resource_metadata`برگردانید و همهٔ دامنه‌های لازم را در یک چالش فهرست کنید | بهتر است | [خطاهای زمان اجرا برای دامنهٔ ناکافی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | آزمون‌های دامنه |
| سلسله‌مراتب دامنه‌ها را در نظر بگیرید | باید | [جریان مجوزدهیِ ارتقای سطح دسترسی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` آزمون |
| اجتماع دامنه‌ها را درخواست کنید، تلاش مجدد را به چند بار محدود کنید و تلاش‌ها را پیگیری کنید | بهتر است | [جریان مجوزدهیِ ارتقای سطح دسترسی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | آزمون‌های ارتقای سطح دسترسی |
| مقدار موجودِ `iss` را پیش از بازخرید کد اعتبارسنجی کنید | باید | [اعتبارسنجی پاسخ مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | آزمون‌های RFC 9207 |
| در صورت وجود، `traceparent`, `tracestate`را بفرستید و `baggage` از قالب‌های W3C پیروی کنید | باید | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | آزمون‌های ردگیری |
| درخواست را از جریان معیوب، با شناسهٔ درخواست جدید، دوباره بفرستید | باید | [مورد 9 در فهرست تغییرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | آزمون‌های پاسخ ازدست‌رفته |
| ابزارهای ناشناخته را رد کنید، سرآیندهای ارسالی را در فهرست مجاز قرار دهید، بار اضافی را پالایش کنید و از کلید عملیات استفاده کنید | رویه | این آزمایشگاه | همهٔ گروه‌های آزمون |

## نگاشت بررسی‌ها به Azure API Management (اختیاری)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) همین بررسی‌ها را به‌صورت طرحی از یک خط‌مشی Azure API
Management ارائه می‌کند که از
[پیکربندی مرز APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
پیروی می‌کند. این طرح از `validate-jwt` برای احراز هویت استفاده می‌کند، بدنه را با
`preserveContent: true`تجزیه می‌کند، `Mcp-Method`, `Mcp-Name`را با بدنه مقایسه می‌کند، و
`Mcp-Param-Region` دامنه‌ها را از توکن اعتبارسنجی‌شده بررسی می‌کند و
درخواست را با `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` عبور می‌دهد. این گزینهٔ اختیاری آزمایش نشده است و پیاده‌سازی یا اجرا نشده. پیش از اتکا به آن،
> آن را در یک نمونهٔ غیرتولیدی از API Management آزمایش کنید. آزمون‌های
> Python و TypeScript رفتار مرجع هستند.

## تفاوت‌هایی در SDK که متوجه خواهید شد

- **حاشیه‌نویسی‌های نامعتبر:** در Python هنگام ثبت ابزار، `InvalidSignature` خطا می‌دهد
  آن را. TypeScript 2.4.0 هشدار ثبت می‌کند و بااین‌حال آن را ثبت می‌کند؛ بنابراین
  آزمون TypeScript، اسکنر حاشیه‌نویسی خودِ دروازه را بررسی می‌کند.
- **بررسی‌های مسیریابی:** در Python، `classify_inbound_request()` بررسی می‌کند `Mcp-Name`.
  SDK در TypeScript بررسی‌های وجود و نام را در داخل خود نگه می‌دارد؛ بنابراین
  `src/gateway.ts` آن‌ها را خودش انجام می‌دهد.
- **چالشِ توکنِ غایب:** هر دو دروازهٔ آزمایشگاهی وقتی
  توکن غایب است، کد خطا نمی‌فرستند؛ همان‌طور که بخش 3.1 از RFC 6750 توصیه می‌کند. SDK در TypeScript،
  به‌طور `requireBearerAuth` خودش نیز `invalid_token`.
- **توپولوژی:** در Python، دروازه، سرور و ارائه‌دهنده را به‌صورت سه شنوندهٔ
  loopback اجرا می‌کند. در TypeScript فقط دروازه روی loopback اجرا می‌شود و به
  سرور و ارائه‌دهنده درون همان فرایند فراخوانی می‌کند.

## رفتار را بررسی کنید

Python در `test_gateway.py`۴۴ آزمون و TypeScript در
`test/gateway.test.ts`۲۷ آزمون دارد. این آزمون‌ها آفلاین‌اند و از درگاه‌های loopback موقت استفاده می‌کنند.

| معیار | آزمون Python | آزمون TypeScript |
| --- | --- | --- |
| درخواست معتبر بدون `Mcp-Name` موفق می‌شود | `test_tools_list_without_mcp_name_passes` | «tools/list بدون Mcp-Name موفق می‌شود» |
| `Mcp-Name` URI در `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | منتقل نشده |
| نبودن یا عدم تطابق `Mcp-Method` با 400 رد می‌شود و `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «نبودن Mcp-Method با 400 و ‎-32020 رد می‌شود»، «ناسازگاری Mcp-Method با بدنه رد می‌شود» |
| نبودن یا عدم تطابق `Mcp-Name` رد می‌شود و ارسال نمی‌شود | `test_missing_mcp_name_on_tools_call_rejected` | «ناسازگاری Mcp-Name با بدنه رد می‌شود و ارسال نمی‌شود»، «فراخوانی tools/بدون Mcp-Name رد می‌شود و ارسال نمی‌شود» |
| نسخهٔ پروتکل بررسی می‌شود | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «نبودن نسخهٔ پروتکل ‎-32020 است و نسخهٔ قدیمی‌تر ‎-32022» |
| سرآیندهای تکراری، `Origin`و GET رد می‌شوند | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «سرآیند مسیریابی تکراری رد می‌شود» |
| حاشیه‌نویسی `Mcp-Param-Region` معتبر آینه می‌شود و اعتبارسنجی می‌شود | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «طرح‌وارهٔ فهرست‌شده x-mcp-header را دارد و کلاینت SDK آن را آینه می‌کند» |
| حاشیه‌نویسی نامعتبر رد می‌شود | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «حاشیه‌نویسی‌های معتبر و نامعتبر x-mcp-header» |
| سرآیند/ناسازگار با بدنه یا سرآیندِ غایب `Mcp-Param` رد می‌شود | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «سرآیند Region که با بدنه ناسازگار است رد می‌شود و ارسال نمی‌شود»، «سرآیند Region غایب رد می‌شود» |
| سرآیند ناشناخته `Mcp-Param` ارسال می‌شود و هیچ مجوزی نمی‌دهد | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | منتقل نشده |
| احراز هویت: توکن، صادرکننده، مخاطب، انقضا و امضا | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «توکن غایب با 401، فرادادهٔ منبع و بدون کد خطا پاسخ می‌گیرد»، «توکن صادرشده از صادرکنندهٔ نادرست حتی با داشتن همهٔ دامنه‌ها با 401 پاسخ می‌گیرد»، «توکنِ مربوط به منبعی دیگر با 401 پاسخ می‌گیرد»، «توکن منقضی‌شده با 401 پاسخ می‌گیرد» |
| مجوزدهی: دامنه‌ها، جدا از صادرکننده نگه داشته می‌شوند | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «نبودن دامنه با 403 پاسخ می‌گیرد insufficient_scope و دامنهٔ موردنیاز را برای درخواست مشخص می‌کند» |
| سرآیندهای نگاشت‌شده و `clientInfo` مجوز صادر نمی‌کنند | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «سرآیندهای نگاشت‌شده مجوز نمی‌دهند: سرآیندها نام یک ابزار مجاز را دارند، اما بدنه نام ابزار دیگری را»، «هویت از توکن گرفته می‌شود، نه از clientInfo یا یک سرآیند» |
| سرور دوباره دامنه‌ها را بررسی می‌کند | `test_server_rechecks_scope_when_gateway_bypassed` | «وقتی دروازه دور زده می‌شود، سرور دوباره دامنه‌ها را بررسی می‌کند» |
| ارتقای سطح دسترسی: چالش، رضایت، اجتماع دامنه‌ها و یک بار تلاش مجدد | `test_step_up_challenge_consent_union_and_single_retry` | «چالش، رضایت، اجتماع دامنه‌ها و یک بار تلاش مجدد» |
| رد درخواست ارتقای سطح دسترسی، دسترسی موجود را حفظ می‌کند و وارد چرخه نمی‌شود | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «رد درخواست، دسترسی موجود را حفظ می‌کند و وارد چرخه نمی‌شود» |
| تلاش‌های مجددِ ارتقای سطح دسترسی محدود هستند | `test_step_up_bounded_when_issuer_grants_subset` | «وقتی صادرکننده فقط بخشی از دامنه‌ها را اعطا می‌کند، تعداد تلاش‌های مجدد محدود است» |
| RFC 9207 `iss` پیش از مبادلهٔ کد بررسی می‌شود | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: مقدار iss نادرست یا غایب، پیش از مبادلهٔ توکن باعث توقف می‌شود» |
| همان شناسهٔ ردگیری و پیوندهای والدِ درست تا ارائه‌دهنده | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «شناسهٔ ردگیری یکسان، شناسه‌های بازهٔ جدید، حفظ tracestate و حذف بار اضافی حساس» |
| `tracestate` حفظ می‌شود، بار اضافی حساس حذف می‌شود و توکن کاربر ارسال نمی‌شود | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «شناسهٔ ردگیری یکسان، شناسه‌های بازهٔ جدید، حفظ tracestate و حذف بار اضافی حساس» |
| مقدار نامعتبرِ `traceparent` ردگیری جدیدی آغاز می‌کند | `test_malformed_traceparent_starts_new_trace_not_rejected` | «traceparent نامعتبر باعث می‌شود ردگیری جدیدی آغاز شود، نه اینکه فراخوانی شکست بخورد» |
| پاسخ ازدست‌رفته: شناسهٔ جدید، همان کلید، یک اثر جانبی و بدون `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «شناسهٔ درخواست جدید، همان کلید عملیات، یک رزرو» |
| پاسخِ ازدست‌رفته، وقتی تلاشی برای ارسال مجدد باقی نمانده باشد، باعث بروز خطای `ResponseLost` | `test_fresh_key_retry_would_double_book` | «وقتی تلاش‌های مجدد تمام می‌شوند، پاسخ ازدست‌رفته به‌صورت ResponseLost ظاهر می‌شود» |
| یک کلید جدید دو بار رزرو انجام می‌دهد، و استفادهٔ دوباره از یک کلید با آرگومان‌های جدید ناموفق است | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | پیاده‌سازی نشده |
| خروجی نمونهٔ مستندشده مطابقت دارد | `test_documented_demo_output` | کاربرد ندارد |

## مواردی که این آزمایشگاه پوشش نمی‌دهد

- یک ارائه‌دهندهٔ هویت واقعی، تغییرمسیرهای مرورگر، PKCE، سرور مجوز
  کشف، ثبت‌نام کلاینت و توکن‌های نوسازی.
- یک SDK و صادرکنندهٔ OpenTelemetry. این آزمایشگاه بازه‌ها را در حافظه ثبت می‌کند تا آزمون‌ها
  بتوانند آن‌ها را بررسی کنند.
- ذخیره‌سازی پاسخ در درگاه. سرآیندِ هر نتیجه را بررسی کنید `cacheScope` پیش از آنکه یک
  میانجی مشترک آن را ذخیره‌سازی کند.
- افزونهٔ Tasks، محدودسازی نرخ و مدیریت کلید در محیط عملیاتی.

## منشأ منابع

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`، و
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (یک مقدار نامعتبر را رد می‌کند `x-mcp-header` هنگام ثبت‌نام) و
  `src/mcp/client/auth/utils.py` (`union_scopes` و
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) و
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- الگوهای این آزمایشگاه از `02-Security/samples/cimd-dcr-auth` در این
  مخزن پیروی می‌کنند، بدون آنکه آن را تغییر دهند.
- [انتقال HTTP قابل‌جریان](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  و [تغییرات ثبت‌شدهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)، و
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

بازگشت به درس‌های [موضوعات پیشرفته](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->