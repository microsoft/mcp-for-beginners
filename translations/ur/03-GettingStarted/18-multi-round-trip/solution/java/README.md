# Java میں URL-mode elicitation کلائنٹ

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ Java میں `url_client.py`کا پورٹ ہے، جو سبق کے
[URL-mode لیب](../../README.md#run-the-url-mode-lab)کا کلائنٹ ہے۔ یہ صرف جدید
API (`io.modelcontextprotocol.modern`) استعمال کرتا ہے، جو آفیشل
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
اور Python `url_server.py`حل سے بات کرتا ہے۔ اس لیب کے لیے کوئی Java سرور نہیں ہے۔

کلائنٹ سرور کا نام، پورا URL اور منزل کا ہوسٹ دکھاتا ہے، پھر
کسی چیز کو کھولنے سے پہلے پوچھتا ہے۔ یہ خود URL پر کبھی درخواست نہیں بھیجتا، اور
نتیجہ صرف اصل درخواست دوبارہ بھیج کر معلوم کرتا ہے `tools/call`.

## ضروریات

- Temurin JDK 25 (25.0.5.1+2 کے ساتھ جانچا گیا) اور Maven 3.9.x۔
- یہ [Python حل](../python/README.md) کا ماحول، جو چلاتا ہے
  `url_server.py` اور مطابقت کی جانچ۔

## بنائیں اور آزمائیں

میں `solution/java`:

```powershell
mvn -B -ntp verify
```

توقع کریں `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` اور
`BUILD SUCCESS`۔ build اس جگہ لکھتا ہے `target/url-client.jar`.

## چلائیں

STDIO کے ذریعے، کلائنٹ شروع کرتا ہے `../python/url_server.py` کے ساتھ `python` سے
آپ کے `PATH`۔ Python ماحول فعال کریں، پھر `solution/java`:

```powershell
java -jar target/url-client.jar
```

شامل کریں `--python <path>` تاکہ کوئی دوسرا interpreter استعمال کیا جا سکے، `--no-browser` پرنٹ کرنے کے لیے
براؤزر کھولنے کے بجائے URL، یا `--city` شہر تبدیل کرنے کے لیے۔

ٹائپ کریں `open`۔ آپ کا طے شدہ براؤزر صفحہ کھولتا ہے۔ بطور `local-process`,
ایک فرضی کلید درج کریں، مثلاً `demo-key-12345`، اور منتخب کریں **کنیکٹ**. واپس جائیں
ٹرمینل پر اور Enter دبائیں۔

HTTP کے لیے، سرور شروع کریں `solution/python` فعال ماحول کے ساتھ:

```powershell
python -W error url_server.py --http
```

پھر، ایک دوسرے ٹرمینل میں `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

کلائنٹ بھیجتا ہے `Bearer local-alice`، اس لیے صفحے میں بطور سائن اِن کریں `local-alice`.
اس بار استعمال کیا گیا `--no-browser`، اور براؤزر کا
مرحلہ مکمل ہونے سے پہلے Enter ایک بار دبایا گیا۔ ہر بار پورٹ اور لنک ID مختلف ہوتے ہیں:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

سرور دوبارہ شروع کریں، کلائنٹ پھر چلائیں، اور ٹائپ کریں `decline` تاکہ واضح
ناکامی دکھائی دے:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python کلائنٹ سے مطابقت کی تصدیق کریں

Python ماحول فعال ہونے پر، `solution/java`میں، build کے بعد:

```powershell
python -W error parity_check.py
```

توقع کریں `Ran 6 tests` اور `OK`۔ ہر منظرنامے میں ایک نیا `url_server.py`,
شروع ہوتا ہے، کیونکہ سرور ایک منسلک کلید یاد رکھتا ہے۔ اسکرپٹ اس شخص کے
جوابات ٹائپ کرتا ہے اور براؤزر کی طرح کام کرتا ہے: یہ صفحہ لوڈ کرتا ہے، پھر فارم اس کے
اپنے `Origin`کے ساتھ جمع کراتا ہے۔ کوئی حقیقی براؤزر نہیں کھلتا۔ ٹیسٹ یہ ثابت کرتے ہیں:

- `test_http_open_connect_and_retry`: پورٹس اور لنک IDs چھپا دینے کے بعد،
  Java اور Python کے ٹرانسکرپٹس یکساں ہوتے ہیں۔ دونوں میں رضامندی، جلد
  دوبارہ کوشش، براؤزر کا مرحلہ، اور پھر `complete:`.
- `test_http_decline`: یکساں ٹرانسکرپٹس جن کا اختتام `error: decline:`.
- `test_http_unrecognized_answer_cancels`پر ہوتا ہے: یکساں ٹرانسکرپٹس؛ ایک
  نامعلوم جواب منسوخی کرتا ہے اور براؤزر کبھی نہیں کھولتا۔
- `test_stdio_open_connect_and_retry`: STDIO پر یکساں ٹرانسکرپٹس، جن میں
  کے `local-process` سائن اِن شامل ہے۔
- `test_unknown_result_type_is_invalid_not_complete`: ایک پراکسی
  آخری `resultType` کو `mystery`میں بدلتی ہے، اور Java کلائنٹ نتیجہ
  پرنٹ کرنے کے بجائے ناکام ہو جاتا ہے۔
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ایک پراکسی
  آخری `resultType`ہٹا دیتی ہے، اور Java کلائنٹ نتیجے کو مکمل سمجھ کر قبول کرتا ہے۔
  دیکھیں [یہاں Java SDK کیا کرتا ہے اور کیا نہیں کرتا](#what-the-java-sdk-does-and-doesnt-do-here).

میں موجود JUnit ٹیسٹ `UrlClientTest` کنٹرول اور مشابہ حروف کی جانچ،
رضامندی، اور کسی لنک کو دو بار نہ کھولنے کا احاطہ کرتے ہیں۔

## مشق کے مراحل اور شواہد

یہ سبق کی Java مطابقتی مشق کے چھ مراحل ہیں۔

1. **درج کریں `elicitation.url` ہر درخواست پر.** کلائنٹ صرف
   ایک URL handler رجسٹر کرتا ہے، `ToolSpec.urlElicitation`اور SDK ہر
   درخواست کی کلائنٹ صلاحیتیں رجسٹر شدہ handlers سے بناتا ہے۔ `url_server.py`
   درخواست کو `elicitation.url` کے بغیر مسترد کرتا ہے، `-32021` لنک بنانے سے پہلے
   ، اس لیے پہلی کال اور جلد کی گئی دوبارہ کوشش دونوں اس بات کا ثبوت ہیں۔
2. **سرور، پورا URL اور ہوسٹ دکھائیں، پھر پوچھیں.** دیکھیں
   `UrlModeUser.consent`؛ ٹرانسکرپٹس Python کلائنٹ کے ٹرانسکرپٹس سے میل کھاتے ہیں۔
3. **صرف اس کے بعد کھولیں `open`.** صرف `open` کال کرتا ہے `java.awt.Desktop.browse` (یا
   URL کو `--no-browser`)کے ساتھ پرنٹ کرتا ہے۔ کلائنٹ میں ایسا کوئی کوڈ راستہ نہیں جو
   URL پر درخواست بھیجے۔ `onlyOpenStartsTheBrowser` رضامندی کے اصول کی جانچ کرتا ہے۔
4. **اصل کال دوبارہ بھیجیں.** ہر `callOnce()` نئی ID کے ساتھ ایک نیا JSON-RPC درخواست بھیجتا ہے
   ۔ دوبارہ کوشش میں وہی دلائل، بالکل وہی `requestState`,
   اور `inputResponses.connect`برقرار رہتے ہیں۔ سرور محفوظ حالت قبول کرتا ہے، جسے وہ
   درخواست کرنے والے اور دلائل سے منسلک کرتا ہے، اور کارروائی مکمل کرتا ہے۔
5. **نامعلوم کو مسترد کریں `resultType`.** SDK یہ کام کرتا ہے، جیسا کہ
   `test_unknown_result_type_is_invalid_not_complete` دکھاتا ہے۔ غیر موجود
   `resultType` ایک معلوم کمی ہے، جس کی وضاحت آگے ہے۔
6. **Python کلائنٹ جیسی ہی سطریں پرنٹ کریں.** چار ٹرانسکرپٹ ٹیسٹ
   مکمل آؤٹ پٹ کا موازنہ کرتے ہیں، بشمول `complete:` اور `error: decline:` سطریں۔

## یہاں Java SDK کیا کرتا ہے اور کیا نہیں کرتا

- **کرتا ہے:** `ToolSpec.callOnce()` یہ یا تو ایک `CallToolResult` یا ایک
  `InputRequiredResult`واپس کرتا ہے، اس لیے کلائنٹ خود راؤنڈز چلاتا ہے اور ہر
  `input_required` سطر پرنٹ کرتا ہے، Python کلائنٹ کی طرح۔ `call()` راؤنڈز چلائے گا
  آپ کے لیے رجسٹر شدہ handler کے ذریعے؛ دیکھیں
  [راؤنڈز خود چلانا](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **کرتا ہے:** ہر درخواست صرف ان elicitation طریقوں کا اعلان کرتی ہے جن کے لیے ایک
  handler موجود ہو۔ یہ کلائنٹ صرف URL mode کا اعلان کرتا ہے۔ Python کلائنٹ form
  اور URL دونوں کا اعلان کرتا ہے، کیونکہ اس کا SDK ایک callback کے لیے دونوں کی تشہیر کرتا ہے۔
- **نہیں کرتا:** غیر موجود `resultType`کو مسترد کریں۔ 2026-07-28 سے، ایک نتیجے میں
  شامل ہوتا ہے `resultType`، اور کلائنٹ غیر موجود قدر کو `complete` صرف
  پرانے ورژنز کے سرورز کے لیے سمجھتا ہے۔ Java SDK 2.2.0 ہر سرور کے لیے غیر موجود قدر کو
  `complete` میں تبدیل کرتا ہے، اور decode شدہ ریکارڈ یہ نہیں بتاتے کہ آیا یہ
  غیر موجود تھی، اس لیے یہ کلائنٹ یہ جانچ شامل نہیں کر سکتا۔ `url_client.py` اسے مسترد کرتا ہے۔
- **ڈیزائن کے لحاظ سے مختلف:** ٹرمینل میں ان پٹ ختم ہونا شمار ہوتا ہے بطور `cancel`.
  Python کلائنٹ `EOFError`.
- **ڈیزائن کے لحاظ سے مختلف:** کلائنٹ URLs کو `java.net.URI`کے ذریعے parse کرتا ہے، جو
  Python کے `urlsplit`سے زیادہ سخت ہے۔ یہ ایسا URL منسوخ کرتا ہے جسے `URI` parse نہیں کیا جا سکتا۔
  یہ خام authority سے ہوسٹ پڑھتا ہے، اس لیے غیر ASCII ہوسٹس پر بھی
  Punycode کی تنبیہ دکھائی دیتی ہے۔
- **غیر تصدیق شدہ:** حقیقی براؤزر کھولنا بذریعہ `Desktop.browse`۔ خودکار
  استعمال کرتے ہیں `--no-browser`، اس لیے کوئی براؤزر شروع نہیں ہوتا۔
- **شامل نہیں:** Java URL-mode سرور، form mode، Tasks اور دیگر
  ایکسٹینشنز۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->