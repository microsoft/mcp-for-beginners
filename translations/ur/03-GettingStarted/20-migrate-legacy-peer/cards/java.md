# جاوا مائیگریشن کارڈ

> یہ سبق ہدف رکھتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اس کارڈ کو Java MCP peer کو 2025-11-25 revision سے
2026-07-28 پر منتقل کرنے کے لیے استعمال کریں۔ اس میں صرف بنیادی فیچر کی برابری شامل ہے اور ایکسٹینشن کی کوئی مشقیں نہیں ہیں۔

## لائبریری منتخب کریں

- **آفیشل SDK.** MCP Java SDK 2.2.0 استعمال کریں (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API اس میں ہے `io.modelcontextprotocol.modern.server` (انٹری
  پوائنٹ `McpServer`) اور `io.modelcontextprotocol.modern.client` (انٹری پوائنٹ
  `McpClient`)۔ لیگیسی `io.modelcontextprotocol.server` اور
  `io.modelcontextprotocol.client` پیکیجز بدستور وہی ہیں اور اب بھی
  پرانے revisions پر کام کرتے ہیں۔ پروٹوکول کا انتخاب پیکیج منتخب کر کے کیا جاتا ہے۔ دیکھیں
  [2.2.0 کے ریلیز نوٹس](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  اور
  [جدید سرور گائیڈ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** جدید پروٹوکول کو واضح طور پر منتخب کریں۔
  اس ترتیب کے بغیر، سرور یا کنکشن لیگیسی پروٹوکول پر ہی رہتا ہے:
  - سرور: `spring.ai.mcp.server.protocol=MODERN`۔ دیکھیں
    [MCP 2026-07-28 ("جدید") سرورز](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - کلائنٹ: اسے ہر `protocol: MODERN` انٹری پر سیٹ کریں۔ دیکھیں
    `spring.ai.mcp.client.streamable-http.connections.<name>` ۔ دیکھیں
    [MCP 2026-07-28 ("جدید") کنکشنز](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** آفیشل MCP SDK نہیں ہے۔
  [SDK کی فہرست](https://modelcontextprotocol.io/docs/sdk) جاوا کے لیے
  `modelcontextprotocol/java-sdk` کا نام دیتی ہے۔ LangChain4j کا نمونہ
  2026-07-28 سے مطابقت نہیں دکھاتا۔

## لیگیسی اسٹیٹ لیس، جولائی کا اسٹیٹ لیس نہیں ہے

SDK کا لیگیسی اسٹیٹ لیس سرور (`McpStatelessSyncServer` کے ساتھ
`HttpServletStatelessServerTransport`) 2025-11-25 اور اس سے پہلے کے
revisions پر کام کرتا ہے۔ سیشنز کے بغیر چلانے سے یہ 2026-07-28 سرور نہیں بن جاتا۔
2.2.0 کے ریلیز نوٹس میں نیا پروٹوکول اپنے الگ پیکیج میں رکھا گیا ہے، تاکہ
اس ’جدید، اسٹیٹ لیس‘ پروٹوکول کو ’لیگیسی، اسٹیٹ لیس‘
عمل درآمد سے الگ پہچانا جا سکے۔

## کیا تبدیل ہوتا ہے

- کوئی `initialize` ہینڈشیک نہیں ہوتا۔ جدید سرور `initialize`
  غیر معاون ورژن کی خرابی کے ساتھ مسترد کرتا ہے۔ کلائنٹس یہ کال کرتے ہیں `server/discover`، یا براہِ راست ایک
  درخواست بھیجتے ہیں۔
- ہر درخواست میں پروٹوکول ورژن، کلائنٹ کی صلاحیتیں، اور کلائنٹ کی
  معلومات شامل ہوتی ہیں `_meta`۔ غائب envelope پر Invalid Params (`-32602`)ملتا ہے، اور
  غیر معاون ورژن پر `-32022`.
- کوئی `Mcp-Session-Id` ہیڈر نہیں ہوتا۔ اسٹیٹ سرور کے جاری کردہ handles میں ہوتی ہے
  جو کال کرنے والے سے منسلک ہوتے ہیں۔
- HTTP کلائنٹس یہ بھیجتے ہیں `Mcp-Method` اور `Mcp-Name`، اور سرور انہیں
  باڈی کے مقابل جانچتا ہے (`-32020` عدم مطابقت کی صورت میں).
- سرور کی طرف سے شروع کی گئی درخواستوں کی جگہ متعدد round-trip والی درخواستیں آتی ہیں:
  سرور نتیجہ واپس کرتا ہے جس میں `resultType: "input_required"`Roots،
  sampling اور logging کو
  [متروک قرار دیا گیا ہے](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  دیکھیں
  [تبدیلیوں کا لاگ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## درجہ اور ایکسٹینشنز

Java، [SDK کی فہرست](https://modelcontextprotocol.io/docs/sdk).
پر Tier 2 میں ہے۔ [SDK tiers کا صفحہ](https://modelcontextprotocol.io/community/sdk-tiers) کہتا ہے کہ
Tier 2 SDKs "فعال طور پر برقرار رکھے جاتے ہیں اور مکمل specification کی معاونت کی جانب
بڑھ رہے ہیں"۔ کوئی درجہ ایکسٹینشن کی معاونت کی ضمانت نہیں دیتا: اسی صفحے کے مطابق
Tasks جیسی پروٹوکول ایکسٹینشنز "کسی بھی درجے کے لیے ضروری نہیں" ہیں۔ Java SDK
2.2.0 میں Tasks کو سرور کے لیے "ابھی معاونت یافتہ نہیں" کے تحت درج کیا گیا ہے
[سرور](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
اور کلائنٹ کے لیے "ایکسٹینشنز، بشمول Tasks" درج ہیں
[کلائنٹ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
اس کارڈ کی بنیاد پر Java میں ایکسٹینشن کی معاونت کا دعویٰ نہ کریں۔

## برابری کی جانچ چلائیں

Java میں منتقل کیا گیا
[اسٹیٹ لیس بنیادی سبق](../../17-stateless-core/solution/java/README.md) وہی
زبان سے غیر وابستہ ٹیسٹ چلاتا ہے جو Python، TypeScript، اور C کے# حل چلاتے ہیں۔
Temurin JDK 25.0.5.1+2، Maven 3.9.x، اور Python 3.13.17 استعمال کریں۔ یہاں سے
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

توقع کریں:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **پروٹوکول ٹیسٹ:** `Ran 5 tests` اور `OK`.
- **ٹرانسکرپٹ ٹیسٹ:** `Ran 1 test` اور `OK`۔ یہ ٹیسٹ مشترکہ wire transcript کے تمام نو مراحل دوبارہ چلاتا ہے
  ۔

یہ جانچیں discovery، ہر درخواست کے envelope اور ورژن کی خرابیوں،
مقررہ tool ترتیب کے ساتھ cache hints، اور دو replicas میں کال کرنے والے سے منسلک handle کا احاطہ کرتی ہیں۔
یہ متعدد round-trip والی درخواستوں،
`subscriptions/listen`resources یا کسی ایکسٹینشن کا احاطہ نہیں کرتیں۔

## پرانے peer کی مشق چلائیں

یہ [Java پرانی-peer کی مشق](../solution/java/README.md) SDK 2.2.0 کے
جدید اور لیگیسی کلائنٹس کو اسی منجمد Python peers سے جوڑتی ہے جو Python
حل میں استعمال ہوتے ہیں، اور wire کی جانچ کرتی ہے۔ وہی JDK اور Maven، اور Python 3.10 یا
اس سے بعد کا ورژن بطور `python`استعمال کریں۔ یہاں سے
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

توقع کریں `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`۔ ٹیسٹوں نے
SDK 2.2.0 کے بارے میں یہ مشاہدہ کیا:

- **خودکار طور پر واپس جانے کا کوئی طریقہ نہیں.** جدید کلائنٹ کبھی بھی یہ نہیں بھیجتا
  `initialize`، جبکہ لیگیسی کلائنٹ ہمیشہ بھیجتا ہے۔ پیکیج کا انتخاب
  دور کا انتخاب ہے، اس لیے حل صرف اسی وقت واپس جاتا ہے جب آپ اس کی اجازت دیتے ہیں۔
- **جدید کلائنٹ خود سے جانچ نہیں کرتا.** پہلے `discover()` کال کریں۔
  اس کے بغیر، `tools/call` 2025-11-25 peer کو کامیابی سے مکمل ہوتی ہے اور کوئی خرابی نہیں آتی،
  کیونکہ کلائنٹ غیر موجود `resultType` کو مکمل سمجھتا ہے۔ صرف ایک trace
  guard اس کا پتا لگاتا ہے۔
- **جدید کلائنٹ `structuredContent`** کو اس کے
  `outputSchema`کے مقابل جانچتا نہیں ہے۔ حل، SDK کے
  `JsonSchemaValidator`سے تصدیق کرتا ہے۔ لیگیسی کلائنٹ صرف اسی وقت تصدیق کرتا ہے جب آپ
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 اور 403 اس صورت میں موصول ہوتے ہیں `McpHttpStatusException`** کہ ان میں status،
  headers، اور body موجود ہوں، اس لیے `WWW-Authenticate` challenge برقرار رہتا ہے۔
  حل ان کے بعد کبھی بھی `initialize` نہیں بھیجتا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->