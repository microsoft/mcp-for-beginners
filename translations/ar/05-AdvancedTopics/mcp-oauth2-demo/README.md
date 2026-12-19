# تحية MCP محمية بـOAuth

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
استخدم Java 25 LTS (Temurin 25.0.5.1+2), وMaven 3.9.16 وSpring AI 2.1.0،
وMCP Java SDK 2.2.0. اعثر على إصدار Spring Boot في [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**المرحلة 3 · متوسط · المدة المقدرة من 60 إلى 120 دقيقة**, باستثناء الإعداد،
والتنزيلات وتوفير الخدمات السحابية. أكمل أولاً [الوحدة 02 للأمان](../../02-Security/README.md)
و [المصادقة البسيطة](../../03-GettingStarted/11-simple-auth/README.md).

يتيح OAuth للعميل الحصول على رمز وصول لمورد محمي. في هذا المثال،
المورد هو نقطة نهاية MCP، وتحدد قيمة الجمهور للرمز المميز تلك
النقطة. يستخدم هذا المثال تدفق منح بيانات اعتماد العميل لبرنامج يعمل
بالنيابة عن نفسه؛ ولا يعرض تسجيل دخول مستخدم.
رمز الوصول هو رمز ويب JSON (JWT): مجموعة موقعة من المطالبات، تتضمن
جهة الإصدار والجمهور المقصود والأذونات. والنطاق هو اسم لإذن
يطلبه العميل.

إن **جهة الإصدار** هي خادم التفويض الذي يصدر الرمز المميز. أما
**رمز الحامل** فيقدمه العميل للوصول إلى المورد المقصود،
لذا احرص على سريته. وتخبر بيانات تعريف المورد المحمي العميل بالمورد المحمي
ومكان العثور على خادم التفويض الخاص به.

> [!WARNING]
> هذا مثال تعليمي محلي للتواصل بين الآلات، وليس موفر هوية للإنتاج.
> تُخزّن العملاء والرموز المميزة في الذاكرة، وتتغير مفاتيح التوقيع
> عند بدء التشغيل. لا تنشر مطلقاً سراً مشتركاً أو محفوظاً في التحكم بالمصدر.

## ما ستتعلمه

- إصدار رمز وصول باستخدام منح بيانات اعتماد عميل OAuth.
- اكتشاف بيانات تعريف المورد المحمي باستخدام RFC 9728.
- طلب رمز مميز لمورد MCP باستخدام `resource` المعلمة الواردة في RFC 8707.
- التحقق من جهة إصدار JWT والجمهور و `mcp.access` النطاق في طلبات MCP.
- استدعاء أداة MCP فعلية باستخدام SDK الرسمي ومصادقة رمز الحامل.

تتوفر أداة `hello` MCP على `/mcp`. لا توجد جلسة أو مصافحة عند بدء التشغيل.
يوفر SDK بيانات التعريف ورؤوس HTTP لكل طلب.

## الإعداد

افتح PowerShell في `05-AdvancedTopics\mcp-oauth2-demo`. عيّن
`OAUTH_CLIENT_SECRET` إلى قيمة محلية فريدة، مع إبقائها خارج ملفات المصدر
وسجل الأوامر. أدخل القيمة عند المطالبة:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` يسرد الإعدادات؛
لا يحمّل Spring Boot تلقائياً `.env` الملفات.

```powershell
mvn clean verify
```

توفر الاختبارات سراً محلياً مؤقتاً، وتشغّل الخدمة على منفذ محلي عشوائي، وتحصل على
رمز مميز، ثم تستخدم SDK الرسمي لاكتشاف أداة الترحيب واستدعائها.
لا تُستخدم بيانات اعتماد Azure أو موفر تفويض خارجي.
ينبغي أن ينتهي البناء بـ `BUILD SUCCESS`. إذا لم يتم العثور على Maven أو Java،
فثبّت الإصدارات المذكورة أعلاه وأعد فتح الطرفية؛ وإذا فشل البناء،
فاقرأ أول خطأ من Maven بدلاً من الانتقال إلى أمر تشغيل الخادم.

## التشغيل محلياً

من هذا المجلد، مع تعيين `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

ترتبط الخدمة بالعنوان `127.0.0.1:8081`. ولا يسمح ناقل MCP إلا برؤوس Host وOrigin الخاصة بالواجهة المحلية.
يؤدي غياب رمز الحامل إلى استجابة 401 مع
`WWW-Authenticate` تحدٍ يربط ببيانات تعريف المورد المحمي:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

في طرفية PowerShell أخرى، عيّن القيمة المحلية نفسها `OAUTH_CLIENT_SECRET`,
ثم اطلب رمزاً مميزاً دون كتابته في ملف:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

يرفض خادم التفويض مؤشرات الموارد المفقودة أو المختلفة.
لا يقبل خادم الموارد إلا رموز JWT الموقعة بمفتاح هذا العرض التوضيحي، مع
جهة الإصدار المضبوطة ومورد MCP بوصفه الجمهور والنطاق المطلوب.

`OAuthMcpProtocolTest.java` يوضح إرفاق الرمز المميز بكل طلب من طلبات
SDK الرسمي:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

استدعِ `client.discover()`, `client.tools().list()`، ثم
`client.tool("hello").arguments(Map.of()).call()`؛ تكون التحية
`Hello from MCP OAuth2 Demo!`؛ وتتضمن نتيجة الأداة `resultType: "complete"`.
الموارد والمطالبات فارغة.

باستخدام `$token`المخزّن في الذاكرة نفسه، تحقق من التحية عبر Inspector:
تتطلب هذه الخطوة الاختيارية Node.js **26.14.0** واتصالاً بالشبكة للحصول على
حزمة Inspector المحددة.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

مرّر حقبة البروتوكول صراحةً وأبقِ الرمز المميز خارج الملفات
ونظام التحكم بالمصدر. `--stored-auth-only` يمنع تسجيل الدخول التفاعلي غير المتوقع؛ ويقدّم هذا
الأمر رمز الحامل مباشرةً بدلاً من استخدام OAuth عبر المتصفح.
توقع ظهور `Hello from MCP OAuth2 Demo!` في نتيجة أداة مكتملة. إذا تلقيت
استجابة 401، فتحقق من أن الخادم يعمل، وأن الطرفيتين تستخدمان السر نفسه،
وأن الرمز المميز طُلب من أجل `http://127.0.0.1:8081/mcp`. أوقف الخادم
باستخدام Ctrl+C عند الانتهاء.

## اختبر فهمك

لماذا لا يكفي رمز وصول مخصص لواجهة برمجية مختلفة هنا؟ يتحقق الخادم من
مطابقة جمهور الرمز المميز لمورد MCP الخاص به. ويتحقق المثال المحلي
من هذا الحد الفاصل؛ لكنه لا ينشئ خدمة هوية للإنتاج.

## الحاوية

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

تستخدم الحاوية Java 25. ويظل منفذ المضيف المنشور متاحاً على الواجهة المحلية فقط.
يُنفّذ تشغيل الحاوية بشكل منفصل عن اختبارات Maven. شغّله في الطرفية
التي لا يزال فيها `OAUTH_CLIENT_SECRET` مُعيّناً، وأوقفه باستخدام Ctrl+C.

بعد التمرين المحلي أو الاختياري باستخدام الحاوية، امسح المتغيرات
وإعداد البيئة في كل طرفية PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## تسجيل الدخول للإنتاج والتفاعلي

استخدم خادم تفويض OAuth 2.1 خارجياً للعملاء التفاعليين، مع
رمز التفويض مع PKCE، والتحقق من جهة الإصدار، والمفاتيح الدائمة، والرموز
المقيّدة بالمورد وقصيرة العمر، وبيانات الاعتماد المُدارة. لا يطبّق منح
بيانات اعتماد العميل في هذا المثال تسجيل الدخول عبر المتصفح أو PKCE أو CIMD أو DCR.
تسجيل العميل الديناميكي (DCR) يسجّل عميلاً لدى خادم
التفويض. ولا يمرّر هذا العرض التوضيحي رموز موفر النموذج إلى خادم MCP.
يربط PKCE رمز التفويض بالعميل الذي طلبه؛ وتُشتق تحدّيات طريقة S256
باستخدام دالة التجزئة SHA-256. أما CIMD، أي
(مستندات بيانات تعريف معرّف العميل،) فتصف العميل من خلال بيانات تعريف منشورة.
يشرح [درس Entra](../mcp-security-entra/README.md) التفاعلي
بمزيد من التفصيل.

إذا غيّرت العنوان المحلي، فاضبط `DEMO_OAUTH_ISSUER` و
`DEMO_OAUTH_RESOURCE` بما يتوافق مع طلب الرمز المميز وبيانات التعريف، و
راجع قوائم السماح لـHTTP. لا تكشف خادم التفويض المضمّن في العملية هذه
بوصفه خدمة إنتاجية. وتظل تدفقات Entra ID المباشر والموفر الخارجي ونشر Azure
والحاوية عمليات تحقق منفصلة تعتمد على بيانات الاعتماد.

راجع [متطلبات التفويض الحالية](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## ما الخطوة التالية؟

**السابق:** [المصادقة البسيطة](../../03-GettingStarted/11-simple-auth/README.md) ·
**التالي:** [Microsoft Entra ID وتفويض MCP](../mcp-security-entra/README.md).
إن [تصميم نشر Azure](./apimoauth.md) هو مراجعة متقدمة اختيارية.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->