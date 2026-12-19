# عميل الاستثارة بوضع URL في Java

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

هذا نقل إلى Java لـ `url_client.py`، العميل الوارد في درس
[مختبر وضع URL](../../README.md#run-the-url-mode-lab). يستخدم فقط
واجهة API (`io.modelcontextprotocol.modern`) الخاصة بـ
[حزمة MCP Java SDK الرسمية بالإصدار 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ويتصل بـ Python `url_server.py`. لا يوجد خادم Java لهذا المختبر.

يعرض العميل اسم الخادم وعنوان URL الكامل والمضيف الوجهة، ثم
يطلب الإذن قبل فتح أي شيء. ولا يرسل مطلقًا طلبًا إلى عنوان URL نفسه، ولا
يعرف النتيجة إلا بإعادة المحاولة الأصلية `tools/call`.

## المتطلبات الأساسية

- Temurin JDK 25 (تم التحقق باستخدام 25.0.5.1+2) وMaven 3.9.x.
- بيئة [حل Python](../python/README.md) التي تشغّل
  `url_server.py` وفحص التكافؤ.

## البناء والاختبار

في `solution/java`:

```powershell
mvn -B -ntp verify
```

توقع `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` و
`BUILD SUCCESS`. يكتب البناء `target/url-client.jar`.

## التشغيل

عبر STDIO، يبدأ العميل `../python/url_server.py` باستخدام `python` من
الخاص بك `PATH`. فعّل بيئة Python، ثم في `solution/java`:

```powershell
java -jar target/url-client.jar
```

أضف `--python <path>` لاستخدام مفسر آخر، `--no-browser` لطباعة
URL بدلًا من فتح متصفح، أو `--city` لتغيير المدينة.

اكتب `open`. يفتح متصفحك الافتراضي الصفحة. سجّل الدخول باسم `local-process`,
وأدخل مفتاحًا مختلقًا مثل `demo-key-12345`، ثم اختر **اتصال**. عُد إلى
الطرفية واضغط Enter.

لـ HTTP، ابدأ الخادم في `solution/python` مع تفعيل بيئته:

```powershell
python -W error url_server.py --http
```

ثم، في طرفية أخرى ضمن `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

يرسل العميل `Bearer local-alice`، لذا سجّل الدخول إلى الصفحة باسم `local-alice`.
استخدم هذا التشغيل `--no-browser`، وضُغط Enter مرة واحدة قبل انتهاء
خطوة المتصفح. يختلف المنفذ ومعرّف الرابط في كل تشغيل:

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

أعِد تشغيل الخادم، وشغّل العميل مجددًا، واكتب `decline` لرؤية نتيجة واضحة
غير ناجحة:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## تحقّق من التكافؤ مع عميل Python

بعد تفعيل بيئة Python، في `solution/java`، بعد البناء:

```powershell
python -W error parity_check.py
```

توقع `Ran 6 tests` و `OK`. يبدأ كل سيناريو `url_server.py`,
لأن الخادم يتذكر مفتاحًا متصلًا. يكتب البرنامج النصي
إجابات المستخدم ويتصرف مثل المتصفح: يحمّل الصفحة، ثم يرسل النموذج مع
الخاص بالصفحة `Origin`. لا يُفتح أي متصفح حقيقي. تثبت الاختبارات ما يلي:

- `test_http_open_connect_and_retry`: بعد إخفاء المنافذ ومعرّفات الروابط، يكون
  النصان المسجلان لـ Java وPython متطابقين. ويعرض كلاهما الموافقة، ومحاولة مبكرة
  لإعادة المحاولة، وخطوة المتصفح، ثم `complete:`.
- `test_http_decline`: نصان مسجلان متطابقان ينتهيان بـ `error: decline:`.
- `test_http_unrecognized_answer_cancels`: نصان مسجلان متطابقان؛ إذ يؤدي
  إدخال إجابة غير معروفة إلى الإلغاء ولا يفتح المتصفح مطلقًا.
- `test_stdio_open_connect_and_retry`: نصان مسجلان متطابقان عبر STDIO، مع
  عملية `local-process` تسجيل الدخول.
- `test_unknown_result_type_is_invalid_not_complete`: يغيّر وكيل وسيط
  النهائي `resultType` إلى `mystery`، ويفشل عميل Java بدلًا من
  طباعة نتيجة.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: يزيل وكيل وسيط
  النهائي `resultType`، ويقبل عميل Java النتيجة على أنها مكتملة.
  راجع [ما تفعله حزمة Java SDK هنا وما لا تفعله](#what-the-java-sdk-does-and-doesnt-do-here).

تغطي اختبارات JUnit في `UrlClientTest` فحص عناوين URL، وتهريب محارف التحكم
والمحارف المشابهة، والموافقة، وعدم فتح الرابط مرتين.

## خطوات التمرين والأدلة

هذه هي الخطوات الست لتمرين التكافؤ في Java ضمن الدرس.

1. **الإعلان عن `elicitation.url` في كل طلب.** لا يسجّل العميل سوى
   معالج لعناوين URL باستخدام `ToolSpec.urlElicitation`، وتبني SDK إمكانات العميل لكل
   طلب استنادًا إلى المعالجات المسجلة. `url_server.py`
   يرفض `elicitation.url` طلبًا من دون `-32021` باستخدام
   إنشاء رابط، لذا تثبت المكالمة الأولى وإعادة المحاولة المبكرة ذلك معًا.
2. **اعرض الخادم وعنوان URL الكامل والمضيف، ثم اطلب الإذن.** راجع
   `UrlModeUser.consent`؛ تتطابق النصوص المسجلة مع نص عميل Python.
3. **الفتح فقط بعد `open`.** فقط `open` تستدعي `java.awt.Desktop.browse` (أو
   تطبع URL باستخدام `--no-browser`). لا يحتوي العميل على أي مسار برمجي يرسل
   طلبًا إلى عنوان URL. `onlyOpenStartsTheBrowser` تتحقق من قاعدة الموافقة.
4. **أعِد المحاولة الأصلية.** يرسل كل `callOnce()` طلب JSON-RPC جديدًا
   بمعرّف جديد. وتُبقي إعادة المحاولة الوسيطات نفسها، و `requestState`,
   بالضبط، و `inputResponses.connect`. يقبل الخادم الحالة المختومة التي
   يربطها بالمتصل والوسيطات، ثم يُكمل العملية.
5. **ارفض قيمة `resultType`.** مجهولة. تتولى SDK ذلك، كما
   `test_unknown_result_type_is_invalid_not_complete` يوضح. أما غياب قيمة
   `resultType` فهو فجوة معروفة، موضحة لاحقًا.
6. **اطبع الأسطر نفسها التي يطبعها عميل Python.** تقارن اختبارات النصوص المسجلة الأربعة
   المخرجات كاملة، بما فيها سطرا `complete:` و `error: decline:` .

## ما تفعله حزمة Java SDK هنا وما لا تفعله

- **هل تُرجع:** `ToolSpec.callOnce()` إما `CallToolResult` أو
  `InputRequiredResult`، لذا ينفّذ العميل الجولات بنفسه ويطبع كل
  `input_required` سطر، مثل عميل Python. `call()` كانت ستنفّذ الجولات
  بالنيابة عنك عبر المعالج المسجل؛ راجع
  [تنفيذ الجولات بنفسك](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **هل تعلن:** كل طلب عن أنماط الاستثارة التي لها
  معالج فقط. يعلن هذا العميل عن وضع URL فقط. أما عميل Python فيعلن عن وضعي النموذج
  وURL معًا، لأن SDK لديه تعلن عنهما لمعاودة اتصال واحدة.
- **لا ترفض:** قيمة `resultType`غائبة. اعتبارًا من 2026-07-28، تتضمن النتيجة
  قيمة `resultType`، ويعامل العميل القيمة الغائبة على أنها `complete` فقط
  للخوادم التي تستخدم إصدارات أقدم. تفك حزمة Java SDK 2.2.0 ترميز القيمة الغائبة على أنها
  `complete` لكل الخوادم، ولا تشير السجلات المفكوكة إلى ما إذا كانت القيمة
  غائبة، لذا لا يمكن لهذا العميل إضافة هذا الفحص. `url_client.py` يرفضها.
- **اختلاف مقصود:** يُحتسب انتهاء الإدخال في الطرفية على أنه `cancel`.
  يتوقف عميل Python مع `EOFError`.
- **اختلاف مقصود:** يحلل العميل عناوين URL باستخدام `java.net.URI`، وهي طريقة
  أشد صرامة من طريقة Python `urlsplit`. ويلغي أي عنوان URL `URI` يتعذر تحليله.
  يقرأ المضيف من السلطة الأولية، لذا تظل المضيفات ذات المحارف غير ASCII مشمولة بتحذير
  Punycode.
- **غير متحقق منه:** فتح متصفح حقيقي باستخدام `Desktop.browse`. تستخدم الاختبارات الآلية
  الدالة `--no-browser`، لذا لا يبدأ أي متصفح.
- **غير مشمول:** خادم Java بوضع URL، ووضع النموذج، وTasks، وامتدادات
  أخرى.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->