# C# SDK کے ساتھ نومبر کے پیئر کو

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اسی منجمد پرانے اور نئے MCP پیئر کو چلائیں جو
[Python حل](../python/README.md) میں استعمال ہوتے ہیں، باضابطہ C# SDK،
`ModelContextProtocol` 2.4.1 کے ساتھ، اور وائر سے ثابت کریں کہ کون سا ورژن چلا۔ پڑھیں
پہلے [سبق کا جائزہ](../../README.md) اور [C# کارڈ](../../cards/csharp.md)
۔

خود آزمائش C کے لیے انہی سوالوں کے جواب دیتی ہے# جن کے جواب Python ٹیسٹ دیتے ہیں
Python کے لیے:

- کیا کلائنٹ ہینڈشیک کے بغیر 2026-07-28 تک پہنچتا ہے `initialize` ؟
- کیا یہ صرف اسی وقت 2025-11-25 پر واپس جاتا ہے جب آپ اجازت دیں؟
- کیا خاموشی سے ورژن گھٹانا واضح طور پر ناکام ہوتا ہے؟
- کیا "unsupported" اور "failed" کو الگ رکھا جاتا ہے؟

## ضروریات

- **.NET SDK 10.0.404.** پروجیکٹ کا ہدف ہے `net10.0`.
- **Python 3.10 یا اس کے بعد کا ورژن** آپ کے `PATH` کے طور پر `python`۔ CI میں 3.13.17 استعمال ہوتا ہے۔
  پیئر صرف Python کی معیاری لائبریری استعمال کرتے ہیں، اس لیے انسٹال کرنے کے لیے کچھ نہیں
  کسی اور انٹرپریٹر کو استعمال کرنے کے لیے، متعین کریں `PYTHON` ماحولیاتی متغیر،
  مثلاً `$env:PYTHON = "py"`.

واحد NuGet پیکیج ہے `ModelContextProtocol` 2.4.1۔ `dotnet restore`,
خود آزمائش کو نیٹ ورک کی ضرورت نہیں: ہر پیئر آپ کی مشین پر چلتا ہے، اور HTTP
پیئر اس پورٹ پر سنتا ہے `127.0.0.1`.

## اس فولڈر میں کیا ہے

| فائل | کردار |
| --- | --- |
| `MigrationLab.csproj` | کنسول ایپ۔ انتباہات کو خرابیوں کے طور پر لیتی ہے۔ |
| `Program.cs` | داخلے کا نقطہ۔ خود آزمائش چلاتا ہے۔ `--trace-dir <folder>` ہر منظرنامے کے لیے ایک JSON Lines ٹریس بھی لکھتا ہے۔ |
| `SelfTest.cs` | سات جانچیں۔ ہر ایک کے لیے `PASS` یا `FAIL` پرنٹ کرتا ہے، اور اگر کوئی جانچ ناکام ہو تو کوڈ 1 کے ساتھ ختم ہوتا ہے۔ |
| `LabPolicy.cs` | SDK کے اوپر لیب کے اصول: `ProveRevision`, ٹریس گارڈ، `RequireModern` ، اور ایک مختصر `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`، اور ایک چھوٹا `outputSchema` چیکر۔ |
| `Wire.cs` | ریکارڈرز اور پیئر لانچرز۔ |

پیئرز کی نقل نہیں بنائی جاتی۔ خود آزمائش منجمد پیئرز کو
[`../python`](../python/README.md) میں `python`کے ساتھ شروع کرتی ہے، تاکہ ہر زبان
ایک ہی بائٹس سے بات کرے:

| پیئر | بطور استعمال |
| --- | --- |
| `auth_error_peer.py` | جدید پیئر: سخت 2026-07-28 سرور۔ اس کے ساتھ `WEATHER_TOKEN=let-me-in`, `get_forecast` کام کرتا ہے۔ اس کے بغیر کال ناکام ہوتی ہے اور `-32010`. `--guard-discover` پروب سے بھی انکار کرتا ہے۔ |
| `legacy_peer.py` | منجمد 2025-11-25 سرور۔ `--discover-error` طے کرتا ہے کہ یہ کیسے جواب دے `server/discover`. |
| `broken_peer.py` | ایک مردہ پیئر جو کبھی جواب نہیں دیتا (`--mode silent`) یا غیر JSON لکھتا ہے (`--mode garbage`). |
| `http_peer.py` | منجمد 2025-11-25 Streamable HTTP سرور جو جواب دیتا ہے `server/discover` 400، 401، یا 403 کے ساتھ۔ |

## چلائیں

ریپوزٹری کی جڑ سے:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

متوقع آؤٹ پٹ۔ پہلی سطر آپ کی مشین پر مکمل راستہ دکھاتی ہے، جبکہ
اوقات مختلف ہو سکتے ہیں:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

چلنے میں تقریباً 10 سیکنڈ لگتے ہیں، زیادہ تر Python پراسیس شروع کرنے میں۔ ہر انتظار
کی ایک حد ہے: خاموش پیئرز کے پروب کا ٹائم آؤٹ 0.5 سیکنڈ ہے، مردہ پیئرز
6 سیکنڈ کے اندر ناکام ہو جاتے ہیں، اور ہر منظرنامے کی آخری حد 30 سیکنڈ ہے۔

وائر ٹریس محفوظ رکھنے کے لیے ایک فولڈر دیں:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ہر فائل میں ہر پیغام کے لیے ایک JSON آبجیکٹ ہوتا ہے، جس میں `seq`, `dir`
(`client->server` یا `server->client`)، HTTP منظرناموں کے لیے HTTP اسٹیٹس،
اور JSON-RPC `message`شامل ہیں۔ C# ٹریسز کمیٹ نہیں کیے جاتے، کیونکہ ہر رن
انہی حقائق کی جانچ کرتا ہے۔ کام مکمل ہونے پر فولڈر حذف کر دیں۔

## وائر کیسے ریکارڈ ہوتی ہے

SDK آپ کے لیے وائر لاگ نہیں کرتا، اس لیے لیب کلائنٹ کے نیچے اسے ریکارڈ کرتی ہے:

- **stdio.** `RecordingClientTransport` کو لپیٹتا ہے `StdioClientTransport`۔ یہ
  ہر `JsonRpcMessage` کو ریکارڈ کرتا ہے جو کلائنٹ بھیجتا ہے، اور ہر اس پیغام کو جو SDK
  واپس پڑھتا ہے۔
- **HTTP.** `RecordingHandler`، ایک `DelegatingHandler` پر `HttpClient` جو استعمال کرتا ہے، ہر درخواست کا باڈی اور جواب کا
  `HttpClientTransport` اسٹیٹس اور باڈی ریکارڈ کرتا ہے۔
  اسٹیٹس اور باڈی۔

`ProveRevision` پھر صرف ان پیغامات کی بنیاد پر دور کا تعین کرتا ہے۔ کامیاب
`initialize` ثابت کرتا ہے کہ یہ لیگیسی ہے۔ کامیاب `server/discover`، جس کے بعد صرف
درخواستیں ہوں جن میں `io.modelcontextprotocol/protocolVersion` شامل ہو `_meta`,
تو جدید ہونے کا ثبوت ملتا ہے۔ باقی صورتوں میں کوئی ثبوت نہیں۔

جدید ٹریس، مختصر شکل میں۔ کوئی `initialize` باہر نہیں بھیجا جاتا، اور ہر درخواست
ورژن ساتھ لے کر جاتی ہے:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

کے خلاف فال بیک ٹریس `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ہر جانچ کیا ثابت کرتی ہے

میں قواعد **موٹے حروف** میں دیے گئے اقتباسات وضاحت *عملی طریقہ* اس
لیب کے انجینئرنگ فیصلے ہیں، وضاحتِ معیار کی ضروریات نہیں۔

| جانچ | یہ کیا ثابت کرتی ہے | قاعدہ |
| --- | --- | --- |
| 1۔ جدید پیئر، بغیر `initialize` | کے `ProtocolVersion` موجود ہونے پر `null`، کلائنٹ `auth_error_peer.py`کے ساتھ 2026-07-28 پر گفت و شنید کرتا ہے۔ وائر بالکل `server/discover`, `tools/list`, `tools/call`ہے۔ ہر درخواست میں ورژن `_meta`. `structuredContent` ، `outputSchema`سے مطابقت رکھتا ہے، اور `RequireModern` کامیاب ہوتا ہے۔ | ایک ایسا کلائنٹ جو دونوں ادوار کو سپورٹ کرتا ہو **کو چاہیے** کہ وہ پروب کرے `server/discover` کسی بھی دوسری درخواست سے پہلے ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2۔ پرانا پیئر فال بیک کرتا ہے | `-32601`, `-32602`، اور پروب پر `-32000` کی وجہ سے ہر ایک کے نتیجے میں `initialize`. `NegotiatedProtocolVersion` ہوتا ہے `2025-11-25`, `get_forecast` پھر بھی کام کرتا ہے، `ProveRevision` لیگیسی بتاتا ہے، اور `RequireModern` کو پھینکتا ہے `SilentDowngradeException`خالی `{}` دریافت کا نتیجہ پھینکتا ہے `JsonException` اور کوئی `initialize`. | فال بیک **کو نہیں کرنا چاہیے** صرف ایک مخصوص خرابی کے کوڈ کی بنیاد پر ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3۔ پن کیا ہوا کلائنٹ ورژن گھٹانے سے انکار کرتا ہے | کے ساتھ `ProtocolVersion = "2026-07-28"`، کلائنٹ پھینکتا ہے `McpException` ("درخواست کردہ پروٹوکول ورژن '2026-07-28' سپورٹ نہیں کرتا") پروب کے بعد اور `initialize`سے پہلے۔ وائر میں صرف `server/discover`موجود ہے، اور ثبوت غیر ثابت شدہ ہے۔ | صرف جدید کلائنٹ کو **چاہیے** کہ پہلے پروب کرے تاکہ یہ یقینی طور پر ناکام ہو اور "صارف کو قابلِ عمل خرابی دکھائے" ([ورژن بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4۔ خاموش اور مردہ پیئرز کی مدت محدود ہے | جو پیئر پروب کو نظرانداز کرتا ہے، اسے `notifications/cancelled` 0.5 سیکنڈ کے `DiscoverProbeTimeout`بعد ملتا ہے، پھر `initialize`، اور 2025-11-25 پر ختم ہوتا ہے۔ پن شدہ حالت میں، یہی پیئر `McpException`کے ساتھ ناکام ہوتا ہے۔ مردہ پیئر، خواہ خاموش ہو یا بے ربط مواد لکھے، `TimeoutException` 6 سیکنڈ کے اندر ناکام ہوتا ہے، اور اس کا ٹریس غیر ثابت شدہ رہتا ہے۔ | لیگیسی سرورز "عمل درآمد کے مطابق متعین کردہ خرابیوں کا جواب دیتے ہیں (عموماً `-32601` یا `-32602`) یا بالکل جواب نہیں دیتے" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))۔ 6 سیکنڈ کی حد *عملی طریقہ*. |
| 5۔ توثیق کبھی دور کا انتخاب نہیں کرتی | HTTP پر، پروب کے جواب میں 401 اور 403، `HttpRequestException`پھینکتے ہیں، اور صرف `server/discover` بھیجا جاتا ہے۔ خالی 400، 2025-11-25 پر فال بیک کرتا ہے، اور پن شدہ کلائنٹ اس سے انکار کرتا ہے۔ stdio پر، SDK، ایک `-32010` پروب کا جواب بھیج کر دیتا ہے `initialize`. `LabPolicy.ConnectAsync` جو اسے `initialize` وائر تک پہنچنے سے پہلے روکتا ہے، اور پھر بھی ایک `-32601` پیئر کو فال بیک کرنے دیتا ہے۔ | دو ادوار کو سپورٹ کرنے والا کلائنٹ **کر سکتا ہے** کہ پہلے جدید درخواست آزمائے، اور اگر `400 Bad Request` یہ **تو اسے چاہیے** کہ باڈی کا معائنہ کرے ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))۔ 401 اور 403 [اختیار دہی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)سے آتے ہیں، ورژن بندی سے نہیں۔ بعد میں فال بیک سے انکار کرنا `-32010` ہے *عملی طریقہ*: لیب کا وضاحتِ معیار کے متن سے دانستہ انحراف۔ |
| 6۔ Unsupported، failed نہیں ہے | پرانے پیئر کے خلاف، `resources` unsupported ہے کیونکہ `ServerCapabilities.Resources` ہے `null`، اور کوئی `resources/list` باہر نہیں بھیجا جاتا۔ `get_alerts` unsupported ہے کیونکہ `tools/list` اس میں یہ شامل نہیں، اور کوئی `tools/call` باہر نہیں بھیجا جاتا۔ ایک `get_forecast` ٹوکن کے بغیر کال `-32010`کے ساتھ ناکام ہوتی ہے، اور کلائنٹ 2026-07-28 پر رہتا ہے، بغیر کسی `initialize`. | *عملی طریقہ.* Unsupported کا مطلب ہے دوسرا راستہ اختیار کریں۔ Failed کا مطلب ہے تحقیق کریں۔ |
| 7۔ آؤٹ پٹ اسکیما کا منفی کیس | کے ساتھ `--bad-output`، دونوں پیئرز `"temperature_c": "warm"` واپس کرتے ہیں اور کوئی `conditions`. `CallToolAsync` دونوں ادوار میں یہ نتیجہ بغیر خرابی کے واپس کرتا ہے۔ `TryToolAsync` اسے `outputSchema` کے خلاف جانچتا ہے اور رپورٹ کرتا ہے `failed`. | سرورز کو **لازماً** ایسے ساختہ نتائج واپس کرنے چاہییں جو آؤٹ پٹ اسکیما کے مطابق ہوں، اور کلائنٹس کو **چاہیے** کہ ان کی توثیق کریں ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ہر جانچ درست وجہ سے ناکام ہوتی ہے۔ جب
`RefusePermissionDowngrade` میں اجازت کی جانچ اور اسکیما کی جانچ بند کی گئیں، تو جانچیں 5 اور 7
ناکام ہوئیں اور رن کوڈ 1 کے ساتھ ختم ہوا:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 کیا کرتا ہے

یہ رویے اوپر دیے گئے رنز اور
[`McpClientImpl.cs` v2.4.1 پر](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
سے سامنے آتے ہیں۔ خود آزمائش ہر ایک کی تصدیق کرتی ہے، اس لیے SDK میں ایسی تبدیلی جو ان رویوں کو بدل دے،
رن کو ناکام کر دیتی ہے۔

- **پروب پر کوئی بھی JSON-RPC خرابی فال بیک کرتی ہے,** سوائے `-32020`, `-32021`,
  اور `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  اس میں شامل ہے `-32010`۔ SDK اجازت کی خرابی کو خاص نہیں سمجھتا،
  اسی لیے لیب `ConnectAsync`.
- **HTTP 400 اور 404 فال بیک کرتے ہیں۔ دوسرے اسٹیٹس ایسا نہیں کرتے**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 یا 403، `HttpRequestException`کے طور پر ظاہر ہوتے ہیں، اس لیے HTTP پر SDK
  اجازت کی خرابی کو دور کے طور پر پڑھنے سے پہلے ہی انکار کرتا ہے۔
- **پروب کا ٹائم آؤٹ فال بیک کرتا ہے**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  کلائنٹ پروب کے لیے `notifications/cancelled` بھی بھیجتا ہے۔
- **پن کیا ہوا کلائنٹ پھر بھی پروب کرتا ہے,** پھر پھینکتا ہے `McpException` سے پہلے
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  پیغام کہتا ہے کہ سرور "شاید initialize ہینڈشیک کا تقاضا کرتا ہے"،
  یہاں تک کہ جب پروب کو `-32010`کے ساتھ مسترد کیا گیا ہو۔ اصل
  وجہ معلوم کرنے کے لیے ٹریس پڑھیں۔
- **خالی discover نتیجہ فال بیک کا اشارہ نہیں ہے.** `{}` پھینکتا ہے
  `JsonException` کیونکہ لازمی `DiscoverResult` ارکان غائب ہیں۔
  سبق کی stdio جدول میں "ایسا نتیجہ جو `DiscoverResult`" نہ ہو" کو
  لیگیسی سمجھا گیا ہے، اور Python لیب فال بیک کرتی ہے۔ C# کلائنٹ اس کے بجائے واضح طور پر ناکام ہوتا ہے۔
- **کلائنٹ توثیق نہیں کرتا `structuredContent`.** `CallToolAsync`
  ایسا مواد واپس کرتا ہے جو `outputSchema` کو توڑتا ہے، بغیر کسی خرابی کے۔ اس کی توثیق
  خود کریں، جیسا کہ `TryToolAsync` کرتا ہے۔
- **stdio ریڈر ایسی سطریں خارج کر دیتا ہے جو JSON نہیں ہوتیں**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  خراب ڈیٹا لکھنے والا پیئر بھی خاموش پیئر جیسا ہی دکھائی دیتا ہے، اور ریکارڈر
  ان سطروں کو نہیں دیکھ سکتا کیونکہ وہ پارسر سے اوپر کی سطح پر کام کرتا ہے۔

`SchemaCheck` میں `LabPolicy.cs` صرف ان کلیدی الفاظ کا احاطہ کرتا ہے جو لیب کے اسکیما استعمال کرتے ہیں:
`type`, `enum`, `required`, `properties`, `items`، اور `false` اسکیما۔
پروڈکشن میں، مکمل JSON Schema 2020-12 توثیق کار استعمال کریں۔

## غیر مصدقہ

ان صورتوں کی آزمائش نہیں کی گئی، اس لیے یہ README ان کے بارے میں کوئی دعویٰ نہیں کرتا، سوائے
اس بات کے جو SDK کے سورس میں درج ہے:

- **`-32022` باہمی طور پر موافق ورژن کے ساتھ، یا کسی بھی مشترک ورژن کے بغیر.** منجمد
  پیئرز صرف ایک جدید ورژن کو سپورٹ کرتے ہیں، اس لیے وہ SDK کا
  دوبارہ کوشش کرنے والا راستہ فعال نہیں کر سکتے
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` اور `-32021` پروب پر.** کوئی منجمد پیئر انہیں نہیں بھیجتا۔
  سورس دونوں کو بغیر کسی فال بیک کے دوبارہ تھرو کرتا ہے
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404، 405، 5xx، ری ڈائریکٹس، اور HTTP ٹائم آؤٹس.** `http_peer.py` صرف
  400، 401، اور 403 کا جواب دیتا ہے۔
- **لینکس اور macOS.** سیلف ٹیسٹ صرف Windows پر کامیاب ہوا۔ CI اسے
  `ubuntu-24.04`پر چلاتا ہے، جس کا اس پروجیکٹ کے لیے ابھی تک مشاہدہ نہیں کیا گیا۔
- **کولڈ اسٹارٹس.** جواب دینے والے پیئرز کو 10 سیکنڈ کا
  `DiscoverProbeTimeout`ملتا ہے، جیسا کہ [C# کارڈ](../../cards/csharp.md) تجویز کرتا ہے۔
  لوڈ والے بلڈ ایجنٹ پر سیلف ٹیسٹ کی پیمائش نہیں کی گئی۔
- **OAuth اور `subscriptions/listen`.** لیب ان دونوں کا احاطہ نہیں کرتی۔

واپس جائیں [سبق کے جائزے](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->