# C# منتقلی کارڈ

> اس سبق کا ہدف [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اس کارڈ کو استعمال کرکے اپنے C# MCP پیئر کو 2025-11-25 کی نظرثانی سے
سرکاری C کے ساتھ 2026-07-28 پر منتقل کریں# SDK 2.4.1۔ اس میں 2.4.0 سے 2.4.1 تک کی
پیچ ریلیز، اسٹیٹ لیس HTTP، دریافت کو ترجیح دینے والے کلائنٹس، فرسودہ APIs، اور یہ شامل ہے کہ
Tasks ایکسٹینشن کہاں موجود ہے۔

## لائبریری منتخب کریں

- **سرکاری SDK.** C استعمال کریں# .NET SDK 10.0.404 پر C SDK 2.4.1 (رن ٹائم 10.0.15),
  کو ہدف بناتے ہوئے `net10.0`۔ C# کو اس
  [SDK فہرست میں Tier 1 کا درجہ حاصل ہے](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: ہوسٹنگ، ڈیپینڈنسی انجیکشن، اور stdio۔
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP سرورز
    (`WithHttpTransport` اور `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 دونوں پیکیجز کے ذریعے شامل ہوتا ہے۔
- **ایک پیکیج، دونوں نظرثانیاں.** Java کے برعکس، کوئی الگ "جدید"
  پیکیج نہیں ہے۔ نظرثانی کا انتخاب `ProtocolVersion` سرور پر اور
  کلائنٹ کے اختیارات میں کریں۔

## 2.4.0 سے 2.4.1 تک

[ورژن 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 کو جاری ہوا۔ یہ سیریلائزیشن پیچ ہے، پروٹوکول کی تبدیلی نہیں۔
[موازنہ منظر](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
کلائنٹ کے دریافت یا مذاکراتی کوڈ کو نہیں بدلتا۔ تین تبدیلیاں یہ ہیں:

- **تشریح شدہ مواد
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 میں، ایسا مواد جس میں `annotations` اور وسائل کے ایسے لنکس جن میں `icons`
  سیریلائز نہیں ہو پاتے تھے۔ کلائنٹ کو یہ ملا: `-32603` "ایک خرابی پیش آئی۔" 2.4.1
  اسے درست کرتا ہے۔
- **Null خصوصیات
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  اب ڈیفالٹ سیریلائزر کے اختیارات `null` صارف کی متعین کردہ خصوصیات
  میں `structuredContent` اور کلائنٹس کی جانب سے بھیجے گئے ٹول آرگیومنٹس میں لکھتے ہیں۔ پروٹوکول
  اقسام اب بھی null اراکین کو خارج رکھتی ہیں۔ Tasks سرور اب ہمیشہ `ttlMs`
  (`null` کا مطلب لامحدود ہے)، اور 2.4.0 کا Tasks کلائنٹ اسے نہیں پڑھ سکتا
  `"ttlMs": null`۔ پہلے Tasks کلائنٹس کو اپ گریڈ کریں، یا اسٹور کو محدود
  `DefaultTimeToLive`.
- **سیمپلنگ میڈیا
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  سیمپلنگ میں تصویری اور آڈیو ڈیٹا اب دو بار base64-encoded نہیں ہوتا۔

ان تبدیلیوں میں سے کوئی بھی ان کالز کو متاثر نہیں کرتی جو اس سبق کے نمونے کرتے ہیں۔ ہر C# نمونہ
کے ساتھ بنایا گیا `0 Warning(s)` اور `0 Error(s)` اور دونوں
ورژنز پر اس کا ٹیسٹ سوٹ کامیاب رہا۔ اس میں موجود معاہدے کی جانچ
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) یہ ثابت کرتی ہے کہ دونوں
درستگیاں کام کرتی ہیں۔ 2.4.0 میں یہ درست وجہ سے ناکام ہوتی ہیں:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## سرور: اسٹیٹ لیس HTTP ڈیفالٹ ہے

`HttpServerTransportOptions.SessionMode` ڈیفالٹ طور پر
`HttpServerSessionMode.Stateless` 2026-07-28 سے (SEP-2567). `Stateless` ہے
پر ایک سہولت بخش پراپرٹی `SessionMode`: `Stateless = true` منتخب کرتا ہے
`HttpServerSessionMode.Stateless`۔ سبق کے نمونے اسے واضح طور پر سیٹ کرتے ہیں تاکہ
ارادہ واضح ہو:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 کی درخواستیں | `initialize` کلائنٹس |
| --- | --- | --- |
| `Stateless` (ڈیفالٹ) | ہر درخواست کے لیے فراہم کیا جاتا ہے۔ کوئی `Mcp-Session-Id`نہیں؛ GET، DELETE، اور `/sse` بند ہیں۔ | کوئی سیشن نہیں؛ ہر درخواست خود کفیل ہے۔ |
| `Stateful` | اس کے ساتھ مسترد کیا جاتا ہے `-32022`، اس لیے دوہری راہ والا کلائنٹ کم صلاحیت والے طریقے پر آ جاتا ہے۔ | ایک سیشن حاصل کریں۔ |
| `StatefulForInitializeClients` | اسی اینڈپوائنٹ پر ہر درخواست کے لیے فراہم کیا جاتا ہے۔ | ایک سیشن حاصل کریں۔ کلائنٹس کو بتدریج منتقل کرنے کے لیے اسے استعمال کریں۔ |

اسٹیٹ لیس موڈ سرور سے کلائنٹ کو درخواستیں نہیں بھیج سکتا۔ اس کے بجائے متعدد راؤنڈ ٹرپ والی
درخواستیں استعمال کریں (`input_required`) ؛ مزید معلومات کے لیے دیکھیں
[سبق 18](../../18-multi-round-trip/README.md)۔ وہ اختیارات جو صرف سیشنز کے ساتھ
موزوں ہیں، مثلاً `IdleTimeout`, `MaxIdleSessionCount`، اور
`EventStreamStore`، اب متروک ہیں۔ `MCP9006`.

`McpServerOptions.ProtocolVersion` یہ طے کرتا ہے کہ سرور کیا قبول کرتا ہے:

- `null`: تمام پانچ نظرثانیاں۔ `initialize` کلائنٹس کو وہ ورژن ملتا ہے جس کی وہ درخواست کرتے
  ہیں، ورنہ `2025-11-25`۔ دریافت کرنے والے کلائنٹس کو ملتا ہے `2026-07-28`.
- `"2026-07-28"`: سرور مسترد کرتا ہے `initialize`.
- اس سے پہلے کا ورژن: سرور فی درخواست میٹاڈیٹا کے لیے 2026-07-28 کو مسترد کرتا ہے۔

## کلائنٹ: پہلے دریافت، پھر متبادل طریقہ

`McpClientOptions.ProtocolVersion` مذاکرات کو کنٹرول کرتا ہے:

- **`null` (ڈیفالٹ).** کلائنٹ 2026-07-28 کو ترجیح دیتا ہے اور جانچ کے لیے
  `server/discover`کے ساتھ درخواست بھیجتا ہے۔ اگر جانچ میں خرابی ہو یا وقت ختم ہو جائے، تو یہ
  `initialize` ہینڈشیک پر واپس جا کر سرور کے پیش کردہ ورژن پر آ جاتا ہے۔
- **`"2026-07-28"`.** یہی درخواست کردہ اور کم از کم ورژن ہے۔
  کلائنٹ کبھی متبادل ورژن پر نہیں جاتا؛ اس کے بجائے `McpException` خرابی دیتا ہے۔ ہر
  درخواست کے ساتھ یہ ہوتا ہے `io.modelcontextprotocol/protocolVersion` میں `_meta`.
- **پہلے کا کوئی ورژن، مثلاً `"2025-11-25"`.** کلائنٹ جانچ چھوڑ دیتا ہے
  اور استعمال کرتا ہے `initialize`.

جانچ کے لیے انتظار کا وقت `DiscoverProbeTimeout`ہے، ڈیفالٹ طور پر 5 سیکنڈ۔ سرد آغاز والا
stdio چائلڈ، جیسے `dotnet` مصروف بلڈ ایجنٹ پر DLL لوڈ کرنے میں،
وقت سے محروم ہو سکتا ہے۔ پھر ایک مقررہ ورژن والا کلائنٹ یہ خرابی دیتا ہے: "سرور مطلوبہ
پروٹوکول ورژن '2026-07-28' کو سپورٹ نہیں کرتا"، اور غیر مقررہ ورژن والا کلائنٹ خاموشی سے
`initialize`پر واپس چلا جاتا ہے۔ سرد آغاز والے پیئرز کے لیے وقت بڑھائیں:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 کی توثیق کے دوران ایسا ہوا۔ جب کئی ٹیسٹ سوٹس بیک وقت چل رہے تھے،
تو اس خرابی کے ساتھ اسباق 17 اور 18 کے stdio SDK کلائنٹ ٹیسٹ ناکام ہوئے۔ انہیں
اکیلے چلانے پر، دونوں سوٹس دو بار کامیاب ہوئے۔

## فرسودہ APIs کمپائل کے وقت تنبیہ دیتے ہیں

Roots، sampling، اور logging ایک تشخیصی `MCP9005`پیغام استعمال کرتے ہیں۔ ہر پیغام میں لکھا ہے
"یہ *فیچر* فیچر specification ورژن 2026-07-28 سے فرسودہ ہے
اور آئندہ ورژن میں ہٹایا جا سکتا ہے۔ مزید معلومات کے لیے SEP-2577 دیکھیں۔"
متاثرہ اراکین یہ ہیں:

- Roots: `McpClientHandlers.RootsHandler` اور `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`، دونوں `McpServer.SampleAsync`
  اوورلوڈز، `McpServer.AsSamplingChatClient`، اور
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ہر تنبیہ کو منتقلی کا کام سمجھیں۔ تنبیہ دبانے کے بجائے سرور سے کلائنٹ کی درخواستوں کو
متعدد راؤنڈ ٹرپ والی درخواستوں میں منتقل کریں۔ اگر آپ کو
پرانے پیئرز کے لیے کال برقرار رکھنی ہو، تو صرف اسی کال کے گرد `MCP9005` دبائیں۔ دیگر
متروک APIs جنہیں تلاش کرنا چاہیے: `MCP9004` (پرانا SSE), `MCP9006` (صرف سیشن والے
HTTP اختیارات)، اور `MCP9007` (`AuthorizationRedirectDelegate`؛ استعمال کریں
`AuthorizationCallbackHandler`)۔ دیکھیں
[تشخیصی پیغامات کی فہرست](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
اس ریپوزٹری کے C# نمونے بغیر کسی تنبیہ کے بنتے ہیں، اس لیے ان میں سے کوئی بھی
ان APIs کو کال نہیں کرتا۔

## Tasks ایک الگ پیکیج ہے

Tasks ایکسٹینشن اس طرح جاری ہوتا ہے
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
اس کا پیکیج بالکل اسی پر منحصر ہے `ModelContextProtocol [2.4.1]`، اس لیے دونوں کو ایک ساتھ اپ گریڈ کریں۔ اسے تجرباتی نشان زد نہیں کیا گیا۔
ایک ساتھ۔

- سرور: `WithTasks(store)` کا اعلان کرتا ہے `io.modelcontextprotocol/tasks` اور
  فراہم کرتا ہے `tasks/get`, `tasks/update`، اور `tasks/cancel`.
- کلائنٹ: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`، اور
  `CallToolWithPollingAsync`.

دو خامیاں جنہیں آپ کو خود دور کرنا ہوگا:

- `InMemoryMcpTaskStore` کسی ٹاسک کو اس کے درخواست گزار سے منسلک نہیں کرتا۔
- یہ `tasks/cancel` ہینڈلر درخواست کو تسلیم کرتا ہے، چاہے اسٹور
  اسے مسترد کر دے۔ منسوخی سے انکار کرنے کے لیے اسٹور کو استثنا دینا ہوگا۔

یہ [C# Tasks نمونہ](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
اختیاری شمولیت، پولنگ، منسوخی، اور ایسا اسٹور دکھاتا ہے جو ہر ٹاسک کو اس کے درخواست گزار سے منسلک کرتا ہے۔

## اسے چلائیں

.NET SDK 10.0.404 اور Python 3.13.17 استعمال کریں۔ Python ٹیسٹ صرف
معیاری لائبریری استعمال کرتے ہیں۔ ہر بلاک ریپوزٹری کی روٹ ڈائریکٹری سے شروع ہوتا ہے۔

اسٹیٹ لیس بنیادی حصہ
([سبق 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

متعدد راؤنڈ ٹرپ
([سبق 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

ماڈیول 03 کے اسموک ٹیسٹ اور SDK معاہدے کی جانچ: درج کردہ سات پروجیکٹس بنائیں
میں [.NET ٹیسٹ گائیڈ](../../tests/dotnet/README.md)، پھر چلائیں:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 پر ان نتائج کی توقع کریں:

- **ہر پروجیکٹ کے لیے:** `0 Warning(s)` اور `0 Error(s)` بنیں گے۔
- **سبق 17 کا پروٹوکول ٹیسٹ:** `Ran 5 tests` اور `OK`.
- **سبق 17 کا ٹرانسکرپٹ ٹیسٹ:** `Ran 1 test` اور `OK`۔ ٹیسٹ مشترکہ وائر ٹرانسکرپٹ کے تمام
  نو مراحل کو دوبارہ چلاتا ہے،
  `first-request-without-discovery` سے لے کر `missing-envelope`.
- **سبق 18 کا پروٹوکول ٹیسٹ:** `Ran 5 tests` اور `OK`.
- **اسموک ٹیسٹ:** تین `PASS contract` سطریں (پروٹوکول پن، nullable
  ساختہ آؤٹ پٹ، اور تشریح شدہ مواد)، پھر
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** پانچ `PASS` جانچیں، پھر
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

یہ جانچ دریافت، فی درخواست انویلپ اور ورژن کی خرابیوں،
کیش اشاروں، درخواست گزار سے منسلک ہینڈلز، متعدد راؤنڈ ٹرپ والی درخواستوں، اور Tasks
ایکسٹینشن کا احاطہ کرتی ہیں۔ ان میں `subscriptions/listen` یا اجازت کا احاطہ شامل نہیں ہے۔

## پرانے پیئر کی مشق چلائیں

یہ [C# منتقلی کا خودکار ٹیسٹ](../solution/csharp/README.md) منجمد شدہ
میں موجود Python پیئرز چلاتا ہے [`solution/python`](../solution/python/README.md) SDK
2.4.1 کے ساتھ۔ یہ وائر ریکارڈ کرتا اور ثابت کرتا ہے کہ کون سی نظرثانی چلی۔ آپ کو Python
3.10 یا اس کے بعد کا ورژن اپنے سسٹم پر درکار ہے `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

سات `PASS` جانچیں، پھر
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

یہ رن اوپر بیان کردہ کلائنٹ کے رویے کی تصدیق کرتا ہے، اور ایسی تفصیلات دکھاتا ہے جن کا
اس کارڈ میں ورنہ احاطہ نہیں کیا گیا:

- **جانچ کے دوران JSON-RPC کی ہر خرابی متبادل طریقے پر جاتی ہے,** بشمول `-32601`,
  `-32602`, `-32000`، اور اجازت سے متعلق خرابی `-32010`۔ stdio پر،
  غیر مقررہ ورژن والا کلائنٹ بھیجتا ہے `initialize` ایک `-32010`کے بعد۔ لیب کا
  `ConnectAsync` ریپر اسے روک دیتا ہے `initialize` تاکہ یہ وائر تک نہ پہنچے۔
- **HTTP 401 اور 403 متبادل طریقے پر نہیں جاتے.** یہ خرابیاں سامنے آتی ہیں
  `HttpRequestException`، اور صرف `server/discover` بھیجا جاتا ہے۔ خالی
  HTTP 400 متبادل طریقے پر جاتا ہے۔
- **جانچ کا وقت ختم ہونے پر یہ بھیجتا ہے `notifications/cancelled`,** پھر `initialize`.
- **مقررہ ورژن والا کلائنٹ پھر بھی جانچ کرتا ہے,** پھر خرابی دیتا ہے `McpException` اس سے پہلے کہ
  `initialize`۔ ایک `-32010`کے بعد بھی، پیغام یہی کہتا ہے کہ سرور "بظاہر
  initialize ہینڈشیک کا تقاضا کرتا ہے"، اس لیے اصل وجہ جاننے کے لیے ٹریس پڑھیں۔
- **خالی `{}` دریافت کا نتیجہ خرابی دیتا ہے `JsonException`** متبادل طریقے پر جانے
  کے بجائے۔
- **کلائنٹ توثیق نہیں کرتا `structuredContent` کے خلاف `outputSchema`.**
  خود توثیق کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->