# نومبر کے ایک پیئر کو منتقل کریں اور ثابت کریں کہ کون سا پروٹوکول چلا

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK کو اپ گریڈ کرنے سے یہ معلوم نہیں ہوتا کہ آپ کا کنکشن کون سا پروٹوکول استعمال کرتا ہے۔ ایک
2026-07-28 کے لیے بنایا گیا کلائنٹ اب بھی کسی پرانے
سرور سے 2025-11-25 پر بات کر سکتا ہے، اور کوئی خرابی بھی نہیں ہوتی۔ اس لیب میں آپ پرانے اور نئے پیئرز کو جانچتے ہیں، صرف اسی وقت پیچھے ہٹتے ہیں
جب آپ نے اس کی اجازت دی ہو، اور ایک وائر ٹریس ریکارڈ کرتے ہیں
جو ثابت کرتا ہے کہ کون سا ریویژن چلا۔

اسے ایک فون کال کی طرح سمجھیں جس کا آغاز آپ یہ پوچھ کر کرتے ہیں، "کیا آپ نئی
بولی بولتے ہیں؟" اگر وہ اسی میں جواب دیں تو بات جاری رکھیں۔ اگر وہ کہیں، "ہاں، مگر صرف
ان ورژنز میں،" تو ان میں سے ایک منتخب کریں اور نئی بولی برقرار رکھیں۔ اگر وہ
الجھن میں ہوں یا جواب نہ دیں تو پرانی بولی پر چلے جائیں، مگر صرف اس صورت میں جب آپ کو
اس کی اجازت ہو۔ اور اگر وہ کہیں، "آپ کو اس نمبر پر کال کرنے کی اجازت نہیں،" تو
بولی نہ بدلیں۔ اجازت حاصل کریں۔

## سیکھنے کے مقاصد

- وائر پر 2025-11-25 اور 2026-07-28 کے کنکشن کا موازنہ کریں۔
- جانچ کریں بذریعہ `server/discover` اور specification میں متعین ہر نتیجے سے نمٹیں۔
- ایسا کلائنٹ بنائیں جسے 2026-07-28 درکار ہو اور جو ورژن کم کرنے کے بجائے واضح طور پر ناکام ہو۔
- اجازت سے متعلق خرابیوں کو اپنی فال بیک منطق سے الگ رکھیں۔
- غیر معاون فیچر کی اطلاع ناکام فیچر سے مختلف انداز میں دیں۔
- Python، TypeScript، C#, Java، اور Rust کے لیے منتقلی کے فرق تلاش کریں، اور
  ہر ایک کو ایک مشترکہ وائر ٹرانسکرپٹ کے ساتھ جانچیں۔

## پیشگی تقاضے

پہلے مکمل کریں [اسٹیٹ لیس درخواستیں اور واضح ہینڈلز](../17-stateless-core/README.md)
۔ اس میں متعارف کرائے گئے ہیں `server/discover`، فی درخواست `_meta`، اور مشترکہ
وائر ٹرانسکرپٹ جسے یہ لیب دوبارہ استعمال کرتی ہے۔

| زبان | رن ٹائم | مقررہ SDK | ہدایات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python حل](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript حل](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# حل](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust حل](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2، Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java حل](solution/java/README.md) |

یہ لیب آف لائن ہے۔ ہر پیئر ایک مقامی عمل ہے، اور کسی کلاؤڈ وسیلے یا
اسناد کی ضرورت نہیں۔ بنیادی راستہ Python ہے، اور منجمد Python پیئرز
میں [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) تمام زبانوں کی خدمت کرتے ہیں۔ TypeScript،
C#، Rust، اور Java کے حل اپنے اپنے SDK کے ذریعے انہی پیئرز کو چلاتے ہیں اور
اپنا ٹریس ریکارڈ کرتے ہیں۔ Java SDK 2.2.0 میں خودکار فال بیک نہیں ہے، اس لیے Java
حل ورژن کم کرنے کو ایک واضح انتخاب بناتا ہے۔ ہر زبان کے لیے ایک
[منتقلی کارڈ](#language-deltas)بھی ہے۔ Go صرف حوالہ جاتی نوٹ ہے۔

## ریویژنز کے درمیان کیا بدلا

یہ [2026-07-28 کا چینج لاگ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ہٹا دیتا ہے `initialize` ہینڈ شیک اور سیشنز (SEP-2575، SEP-2567)۔ یہ
قطاریں وہ تبدیلیاں ہیں جو آپ وائر پر دیکھ سکتے ہیں:

| | 2025-11-25 (پہلے) | 2026-07-28 (بعد میں) |
| --- | --- | --- |
| آغاز | `initialize`، پھر `notifications/initialized` | اختیاری `server/discover` جانچ |
| ورژن کہاں ہوتا ہے | ہینڈ شیک میں، فی کنکشن ایک بار | میں `_meta` ہر درخواست پر |
| سرور کی شناخت | `serverInfo` میں `initialize` نتیجہ | `io.modelcontextprotocol/serverInfo` نتیجے میں `_meta` |
| حالت | ہر کنکشن کے لیے ایک سیشن (`Mcp-Session-Id` HTTP پر) | کوئی نہیں؛ ہر درخواست الگ ہوتی ہے ([لائف سائیکل](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| نتائج | سادہ نتیجہ آبجیکٹس | ان میں شامل ہوتا ہے `resultType`، مثلاً `"complete"` (SEP-2322)؛ فہرست کے نتائج میں بھی شامل ہوتا ہے `ttlMs` اور `cacheScope` (SEP-2549) |
| ورژن کا عدم تطابق | سرور اپنے جواب میں ایک ورژن منتخب کرتا ہے | `-32022` `UnsupportedProtocolVersionError` کے ساتھ `data.supported` ([ورژننگ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python میں، سرور کی تبدیلی معمولی ہے۔ `MCPServer` کی جگہ لے لیتا ہے `FastMCP`، اور
وہی عمل اب بھی پرانے کلائنٹ کا ہینڈ شیک قبول کرتا ہے۔ اسی لیے ایک سرور نے
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)، دونوں پہلے اور
بعد کے ٹریس تیار کیے ہیں:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

کلائنٹ کی تبدیلی میں ہی ورژن کم کرنے کا خطرہ چھپا ہوتا ہے۔ خود بنائی گئی تہیں اب بھی
SDK 2.3.0 پر 2025-11-25 بولتی ہیں۔ `Client` بطور ڈیفالٹ جانچ کرتا ہے:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

اس [Python کارڈ](cards/python.md) میں پہلے اور بعد کی مکمل تفصیل،
موڈ ٹیبل اور ریکارڈ کیے گئے ٹریس موجود ہیں۔

## وائر پڑھیں: پہلے، بعد میں، اور فال بیک

یہ لیب کا تشریح شدہ ٹرانسکرپٹ ہے۔ اسے تین کمٹ شدہ
ٹریسز سے بنایا گیا ہے، جو [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)میں ہیں۔ ہر `→` یا `←`
لائن ایک JSON-RPC پیغام ہے، مختصر صورت میں، جس میں `…` ان فیلڈز کی نشاندہی کرتا ہے جنہیں مختصر کیا گیا تھا۔
`→` کلائنٹ سے سرور کی سمت ہے اور `←` سرور سے کلائنٹ کی سمت ہے۔

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

ٹریس فائلوں میں یہ بھی موجود ہیں `event` جیسے ریکارڈز `probe` اور `negotiated`.
یہ کلائنٹ کے نوٹس ہیں، وائر پیغامات نہیں۔ `prove_revision()` انہیں نظر انداز کرتا ہے
اور صرف پیغامات کی بنیاد پر دور کا فیصلہ کرتا ہے۔

> [!TIP]
> یہ ٹرانسکرپٹ پڑھنے کے لیے ہے۔ مشین سے جانچا گیا ٹرانسکرپٹ
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) میں ہے
> اسٹیٹ لیس بنیادی سبق۔ [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> یہ اسے کسی بھی زبان کے سرور کے خلاف دوبارہ چلاتا ہے، جیسا کہ یہاں دکھایا گیا ہے
> [ہر زبان کو ایک ٹرانسکرپٹ کے خلاف جانچیں](#check-every-language-against-one-transcript).

## فیصلہ کریں کہ فال بیک کب کرنا ہے

یہ [stdio کی پسماندہ مطابقت کے قواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
کہتے ہیں کہ دونوں ادوار کو معاونت دینے والا کلائنٹ **چاہیے** کسی بھی دوسری درخواست سے پہلے `server/discover`
کے ذریعے جانچ کرے۔ نتیجہ دور کا تعین کرتا ہے:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

فال بیک **ہرگز نہیں ہونا چاہیے** صرف ایک مخصوص خرابی کو بنیاد بنا کر، کیونکہ پرانے
سرور کسی نامعلوم پہلے سے`initialize` درخواست کا جواب "عمل درآمد کے مطابق متعین
خرابیوں (، عموماً `-32601` یا `-32602`) بالکل جواب نہ دے کر" دیتے ہیں
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio کے نتائج

| جانچ کا نتیجہ | Specification کا فیصلہ | اس لیب کا `negotiate()` | SDK 2.3.0 `mode="auto"` | ٹیسٹ |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | جدید۔ سے ایک ورژن منتخب کریں `supportedVersions`. | جدید | جدید | `test_discover_success_runs_modern` |
| (b) `-32022` باہمی طور پر دستیاب ورژن کے ساتھ | جدید۔ فہرست میں سے ورژن استعمال کریں؛ فال بیک نہ کریں۔ | اسی ورژن پر ایک بار دوبارہ کوشش کرتا ہے | ایک بار دوبارہ کوشش کرتا ہے | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`، باہمی ورژن نہیں | جدید۔ فال بیک نہ کریں۔ | `NoMutualVersionError` | خرابی دیتا ہے اگر `supported` صرف جدید ورژنز درج کرے؛ ورنہ فال بیک کرتا ہے | `test_no_mutual_version_never_falls_back` |
| `-32020` یا `-32021` | تسلیم شدہ جدید خرابیاں جدید سرور کی نشاندہی کرتی ہیں | `ModernPeerError` | فال بیک کرتا ہے | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`، کوئی دوسری خرابی، یا ایسا نتیجہ جو `DiscoverResult` | پرانا۔ فال بیک کریں۔ | صرف اسی صورت میں فال بیک کرتا ہے جب اجازت ہو | فال بیک کرتا ہے | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) ٹائم آؤٹ کے اندر کوئی جواب نہیں | پرانا۔ فال بیک کریں۔ | صرف اجازت ہونے پر فال بیک کرتا ہے؛ ٹائم آؤٹ قابلِ انجیکشن ہے | 10 سیکنڈ بعد فال بیک کرتا ہے | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| اجازت کی خرابی (`-32010`، عمل درآمد کے مطابق متعین ایک کوڈ جسے یہ لیب استعمال کرتی ہے) | لفظی طور پر، "کوئی بھی دوسری خرابی"، اس لیے پرانا | `PermissionDeniedError`؛ کبھی فال بیک نہیں کرتا | فال بیک کرتا ہے | `test_permission_error_on_the_probe_never_falls_back` |

SDK کا کالم ماخوذ ہے `negotiate_auto` سے
`mcp/client/_probe.py` (L52-114)۔ SDK باہمی طور پر دستیاب `-32022` (L72-77)
پر دوبارہ کوشش کرتا ہے اور بھیجتا ہے `initialize` JSON-RPC کی ہر دوسری خرابی کے لیے (L80-81)۔ اس کا جانچ والا
ٹائم آؤٹ ہے `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

اجازت والی قطار specification کے لفظی متن سے اس لیب کا ایک دانستہ انحراف ہے۔
یہ
[ورژننگ صفحہ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
کہتا ہے کہ تسلیم شدہ جدید خرابی کے علاوہ کوئی بھی چیز "ایک پرانے
سرور کی نشاندہی کرتی ہے۔" لیب اجازت کی خرابی کو کسی بھی جانب کا ثبوت نہیں سمجھتی اور
رک جاتی ہے۔ کلائنٹ کو ہمیشہ یہ اختیار حاصل ہے: یہاں جدید ورژن تک محدود کلائنٹ بھی
بہرحال ناکام ہوتا ہے، اور اجازت کے بغیر بھیجی گئی `initialize` سے
اجازت کا مسئلہ حل نہیں ہوتا۔

### Streamable HTTP کے نتائج

HTTP پر، دونوں ادوار کے لیے بنایا گیا کلائنٹ **کر سکتا ہے** پہلے جدید درخواست آزما سکتا ہے۔
`400 Bad Request`پر، اسے **چاہیے** باڈی کا معائنہ کرے: تسلیم شدہ جدید خرابی
کا مطلب ہے کہ درخواست دوبارہ بھیجیں یا درست کریں، جبکہ خالی یا غیر تسلیم شدہ باڈی کا مطلب ہے
فال بیک کریں
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| جواب | یہ لیب | ٹیسٹ |
| --- | --- | --- |
| خالی باڈی کے ساتھ 400 | پرانے سرور کا ممکنہ امیدوار۔ صرف اسی صورت میں فال بیک کرتا ہے جب اجازت ہو۔ | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 یا 403 | `PermissionDeniedError`، خواہ پرانے ورژن کی اجازت ہو | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx، 405، 3xx، یا ٹائم آؤٹ | `PeerUnavailableError`. سروس کی بندش دور کے بارے میں ثبوت نہیں۔ | پالیسی کوڈ میں شامل؛ کوئی منجمد پیئر نہیں |

HTTP کا قاعدہ `400` باڈیز سے متعلق ہے۔ ایک `401` یا `403` آتا ہے
[اجازت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
سے، ورژننگ سے نہیں، اس لیے لیب اسے کبھی کسی دور کا ثبوت نہیں سمجھتی۔ TypeScript SDK کی
جانچ پالیسی بھی یہی فیصلہ کرتی ہے۔ SDK 2.3.0 کا `mode="auto"` ایسا نہیں کرتا: HTTP پر،
سادہ 401 کو JSON-RPC خرابی بنا دیتا ہے اور کلائنٹ ورژن کم کر دیتا ہے۔
`test_sdk_auto_mode_downgrades_on_a_bare_401` اس رویے کو ریکارڈ کرتا ہے تاکہ آپ
دیکھ سکیں کہ لیب اسے کیوں لپیٹتی ہے۔

> [!IMPORTANT]
> غائب ٹوکن کی وجہ سے ورژن کم کرنا اصل مسئلے کو چھپا دیتا ہے۔ کلائنٹ
> 2025-11-25 پر کنیکٹ ہوتا ہے، پھر بعد میں ناکام ہو جاتا ہے یا کم فیچرز کے ساتھ کام کرتا ہے، اور
> کوئی اسناد کی جانچ نہیں کرتا۔ دور پر غور کرنے سے پہلے اجازت کی خرابیاں ظاہر کریں۔
> دور۔

## خاموشی سے ورژن کم ہونے کو ناکام بنائیں

Specification کی مطابقتی میٹرکس کہتی ہے کہ پرانے سرور کے خلاف جدید ورژن تک محدود کلائنٹ
ناکام ہوتا ہے، اور کلائنٹ کو **چاہیے** پہلے جانچ کرے تاکہ وہ
یقینی طور پر ناکام ہو اور "صارف کو قابلِ عمل خرابی دکھائے"
([ورژننگ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
لیب اس اصول کو دو مرتبہ نافذ کرتی ہے:

1. **کنیکٹ ہوتے وقت.** `negotiate(allow_legacy=False)` خرابی دیتا ہے
   `DowngradeRefusedError` جب جانچ بتائے کہ سرور پرانا ہے۔
2. **ٹریس کی بنیاد پر.** `require_modern(records)` خرابی دیتا ہے `SilentDowngradeError`
   الا یہ کہ وائر پر کامیاب `server/discover` اور اس کے بعد کی ہر
   درخواست میں `2026-07-28` موجود ہو `_meta`۔ اسے CI گارڈ کے طور پر استعمال کریں۔

`test_client_requiring_modern_fails_loudly_on_old_peer` دونوں کی جانچ کرتا ہے۔
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` دکھاتا ہے
کہ دوسرا گارڈ کیوں اہم ہے: `Client(mode="2026-07-28")` کوئی جانچ نہیں بھیجتا، اس لیے
پرانا پیئر چلاتا ہے `tools/call` اس سے پہلے کہ SDK جواب مسترد کرے۔ ٹریس
دکھاتا ہے کہ کال چلی تھی، اور `require_modern` اس کی نشاندہی کرتا ہے۔

## غیر معاون ہونا ناکام ہونا نہیں

جب کوئی پیئر کسی قابلیت کا اعلان نہ کرے، یا کسی ٹول کی فہرست نہ دے، تو لیب
رپورٹ کرتا ہے `unsupported` اور کچھ نہیں بھیجتا۔ ایک `failed` نتیجے کا مطلب ہے کہ درخواست
بھیجی گئی اور کچھ خراب ہو گیا: JSON-RPC کی خرابی، `isError`، یا ایسا نتیجہ جو
ٹول کے `outputSchema`کی خلاف ورزی کرتا ہے۔ دونوں کے حل مختلف ہیں۔ غیر معاون
کا مطلب ہے کہ آپ کوئی دوسرا راستہ چنتے ہیں۔ ناکامی کا مطلب ہے کہ آپ تحقیق کرتے ہیں۔

اس [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
میں کہا گیا ہے کہ سرورز **لازماً** ایسے منظم نتائج واپس کریں جو آؤٹ پٹ
اسکیما کے مطابق ہوں، اور کلائنٹس کو **چاہیے کہ وہ** ان کی توثیق کریں۔ SDK 2.3.0 اس کی توثیق
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) پر کرتا ہے اور "ٹول نے ناقص منظم مواد واپس کیا" کی خرابی اٹھاتا ہے (L1154)۔
لیب اسے دونوں ادوار میں `failed`کے طور پر رپورٹ کرتی ہے۔

| کیس | نتیجہ | جانچ |
| --- | --- | --- |
| `structuredContent` مطابقت رکھتا ہے `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` خلاف ورزی کرتا ہے `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| ایسا پرانا ہم مرتبہ جس میں resources کی صلاحیت موجود نہ ہو | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## زبانوں کے فرق

ہر SDK میں کہیں نہ کہیں 2025-11-25 بطور ڈیفالٹ برقرار ہے، اس لیے صرف اپ گریڈ کرنے سے
آپ پرانی ترمیم پر رہ سکتے ہیں۔ یہ جدول دکھاتا ہے کہ کیا تبدیل کرنا ہے۔ ہر کارڈ میں
تفصیلات اور ماخذ کی سطریں ہیں۔

| زبان | پہلے (2025-11-25 طرز) | بعد میں (2026-07-28) | ڈاؤن گریڈ کا پھندا | ماخذ | کارڈ |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` کے ساتھ `mode="auto"` یا `mode="2026-07-28"` | HTTP پر، `mode="auto"` بغیر کسی وجہ کے 401 آنے پر ڈاؤن گریڈ کرتا ہے؛ ورژن پن کرنے سے کوئی پروب نہیں بھیجا جاتا | [v2 پر منتقلی](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x؛ `server.connect(new StdioServerTransport())`; `client.connect(transport)` | کلائنٹ، سرور، اور کور 2.4.0 کے علاوہ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` یا `createMcpHandler()` کے ساتھ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | ایک ڈیفالٹ `connect()` اب بھی 2025 کا ہینڈشیک ہے | [2026-07-28 کی معاونت](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | اسٹیٹ فل HTTP؛ `ProtocolVersion` پہلے کی ترمیم پر رہ گیا | `ProtocolVersion = "2026-07-28"` سرور اور کلائنٹ کے اختیارات میں؛ `WithHttpTransport(o => o.Stateless = true)` | بغیر ورژن پن کیے کلائنٹ 5 سیکنڈ بعد متبادل اختیار کرتا ہے `DiscoverProbeTimeout`، جو سرد آغاز کے دوران چھوٹ سکتا ہے | [v2.0.0 ریلیز](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` اور `.client`، بشمول پرانے اسٹیٹ لیس سرور کے | `io.modelcontextprotocol.modern.server.McpServer` اور `.modern.client.McpClient`؛ Spring AI `protocol=MODERN` | پرانا اسٹیٹ لیس طریقہ 2026-07-28 نہیں ہے؛ ترتیب کے بغیر Spring AI پرانے طریقے پر رہتا ہے | [v2.2.0 ریلیز](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` کے ساتھ `ClientLifecycleMode::Discover` یا `Auto`; `with_legacy_session_mode(false)` | `serve()` اب بھی چلتا ہے `initialize` | [rmcp-v3.0.0 ریلیز](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go اور Ruby اس کورس کے نصاب میں شامل نہیں۔
[Go اور Ruby کے حوالہ جاتی نوٹس](cards/reference-go-ruby.md) Go 1.9.0 کے
`StreamableHTTPOptions.Stateless` اور Ruby 1.13.0 کے سبسکرپشن بس کا احاطہ کرتے ہیں۔

> [!NOTE]
> فرق کی قطاریں ہر SDK کے ٹیگ شدہ ریلیز نوٹس اور ماخذ سے لی گئی ہیں۔ نیچے دیا گیا
> مشترکہ ٹرانسکرپٹ 2026-12-04 کو ہر زبان میں چلایا گیا تھا۔ ہر کارڈ
> بتاتا ہے کہ اس کے مصنف نے اس کے دیگر کون سے اقتباسات چلائے۔

### ایک ٹرانسکرپٹ کے ذریعے ہر زبان کی جانچ کریں

ہر زبان کا اسٹیٹ لیس کور سرور انہی نو مراحل کو دوبارہ چلاتا ہے
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) کے ساتھ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)۔ ہر ایک کو
`03-GettingStarted/17-stateless-core/solution/<language>`:

| زبان | فولڈر | بلڈ | ٹرانسکرپٹ ٹیسٹ | یہاں چلائیں |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ہاں: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` پھر `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ہاں، stdio کے ایک متبادل طریقے کے ساتھ (نیچے دیکھیں) |
| C# | `dotnet` | `dotnet restore` پھر `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ہاں: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ہاں: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ہاں: `Ran 1 test`, `OK` |

کمانڈز میں Windows کے پاتھ استعمال کیے گئے ہیں۔ macOS یا Linux پر فارورڈ سلیش استعمال کریں۔
نمونہ CI تمام پانچ زبانوں کے لیے یہی ٹرانسکرپٹ چلاتا ہے۔

ٹرانسکرپٹ میں SDK کا ایک انحراف سامنے آیا۔ TypeScript SDK 2.4.0 کا `serveStdio`
پہلی جدید درخواست کے بعد پروٹوکول ورژن کی جانچ بند کر دیتا ہے، اس لیے ایک
غیر معاون ورژن سرور تک پہنچ گیا، بجائے اس کے کہ `-32022`واپس کیا جاتا۔
TypeScript کا حل ہر درخواست پر لیبل لگا کر جانچ شامل کرتا ہے۔
[TypeScript کا کارڈ](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
اس کی وضاحت کرتا ہے۔

یہ [صلاحیتوں کا میٹرکس](capability-matrix.md) ہر فیچر اور
زبان کے لیے اس ٹیسٹ کی فہرست دیتا ہے جو اسے ثابت کرتا ہے، ان صورتوں کی جو غیر معاون ہونے کی توقع ہے، اور اس وجہ کی کہ کوئی خانہ UNVERIFIED کیوں ہے۔
زبان کے لیے اس ٹیسٹ کی فہرست دیتا ہے جو اسے ثابت کرتا ہے، ان صورتوں کی جو غیر معاون ہونے کی توقع ہے، اور اس وجہ کی کہ کوئی خانہ UNVERIFIED کیوں ہے۔

اختیاری [تاریخ درج مشاہدہ](remote-observations/README.md) دکھاتا ہے
کہ یہ فرق کیوں اہم ہے: 5 دسمبر کو Microsoft Learn نے جدید دریافت سے انکار کر دیا،
جبکہ الگ سے منتخب کیے گئے پرانے کنکشن نے 2025-06-18 پر گفت و شنید کی۔
ان کیپچرز سے کورس کا جولائی کا ہدف تبدیل نہیں ہوتا۔ معمول کی لیب آف لائن رہتی ہے۔

## درجے اور ٹولز الگ الگ سوالوں کے جواب دیتے ہیں

- **SDK کے درجات.** میں [SDK کی فہرست](https://modelcontextprotocol.io/docs/sdk),
  Rust اور Ruby درجہ 1 میں اور Java درجہ 2 میں ہیں۔ کوئی درجہ
  ایکسٹینشنز کی معاونت کا وعدہ نہیں کرتا: [SDK درجات کا صفحہ](https://modelcontextprotocol.io/community/sdk-tiers)
  کہتا ہے کہ Tasks جیسی ایکسٹینشنز "کسی بھی درجے کے لیے لازمی نہیں ہیں۔"
- **تین جانچیں، تین سوال.** پیکیج بحال کرنے سے یہ جواب ملتا ہے: "کیا پن کیے گئے
  ورژنز حل ہو جاتے ہیں؟" ایک [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  کی کامیابی سے جواب ملتا ہے: "کیا اس سرور نے اس ایک کلائنٹ کو جواب دیا؟" کامیاب
  [اپ اسٹریم مطابقت](https://github.com/modelcontextprotocol/conformance)
  کا منظرنامہ یہ جواب دیتا ہے: "کیا سرور اس طرح برتاؤ کرتا ہے جس کی اس منظرنامے کو توقع ہے؟"
  مطابقت کا v0.1.16 نسخہ 2026-03-27 کو، 2026-07-28 کی ترمیم سے پہلے شائع ہوا تھا،
  اس لیے جانچیں کہ منظرنامہ آپ کے ہدف والی ترمیم کا احاطہ کرتا ہے۔ ان تینوں میں سے کوئی بھی
  یہ نہیں بتاتا کہ کسی خاص کنکشن نے کون سی ترمیم چلائی۔ ٹریس
  یہ بتاتا ہے۔

## لیب چلائیں

سے [`solution/python`](solution/python/README.md)، پن کیا ہوا SDK انسٹال کریں
اور پہلے جدید، پھر پرانے ہم مرتبہ کو آزمائیں:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

متوقع آؤٹ پٹ:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

دوسری کمانڈ جان بوجھ کر کوڈ 1 کے ساتھ ختم ہوتی ہے۔
[Python کا حل](solution/python/README.md) دیگر ہم مرتبہ بھی درج کرتا ہے: ایک خاموش،
ایک بے ترتیب ڈیٹا والا، اور ایک جو اجازت کی خرابی کے ساتھ انکار کرتا ہے۔

## تصدیق کریں

سے `solution/python`، چلائیں:

```powershell
python -W error -m unittest -v test_migration
```

توقع کریں `Ran 25 tests` اور `OK`۔ اس سوٹ کو نیٹ ورک کی ضرورت نہیں، اور ٹیسٹ
جو خاموش ہم مرتبہ کا انتظار کرتے ہیں، سونے کے بجائے 0.5 سیکنڈ کا ٹائم آؤٹ استعمال کرتے ہیں۔ یہ
یہ بھی جانچتا ہے کہ:

- کمٹ کیے گئے پہلے، بعد والے اور متبادل راستے کے ٹریس 2025-11-25،
  2026-07-28 اور جان بوجھ کر اختیار کیے گئے متبادل کی تصدیق کرتے ہیں، اور نئی کیپچر ان سے میل کھاتی ہے
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ایک `x-mcp-header` تشریح کو `float` پیرامیٹر پر
  ٹول رجسٹر کرتے وقت مسترد کرتا ہے (`test_x_mcp_header_is_validated_at_registration`).
  یہ [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  تشریح کی اجازت صرف عددی، اسٹرنگ، اور بولین پیرامیٹرز پر دیتی ہے۔

یہ [Python حل کی README](solution/python/README.md#verify) تمام 25
ٹیسٹوں کو اس بات سے منسلک کرتی ہے جسے وہ ثابت کرتے ہیں۔

## ماخذ کی تفصیلات

- تفصیلات 2026-07-28:
  [stdio کی پسماندہ مطابقت](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP کی پسماندہ مطابقت](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ورژننگ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [لائف سائیکل](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ٹولز](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  اور [تبدیلیوں کی فہرست](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`، اور
  `src/mcp/server/mcpserver/tools/base.py`۔
  [v2.3.0 کے ریلیز نوٹس](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  رجسٹریشن کے وقت کی `x-mcp-header` توثیق کی وضاحت کرتے ہیں (#3620).
- TypeScript، C#، Java، Rust، Go، اور Ruby کے ماخذ ہر
  [کارڈ](#language-deltas).
- میں درج ہیں۔ `solution/python` صرف معیاری لائبریری استعمال کرتے ہیں
  اپنے وائر بائٹس کے لیے، اس لیے SDK اپ گریڈ ان کے بھیجے گئے مواد کو تبدیل نہیں کر سکتا۔

واپس جائیں: [ماڈیول کے تعلیمی راستے پر](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->