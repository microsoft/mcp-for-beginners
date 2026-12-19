# OAuth سے محفوظ MCP greeting

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS استعمال کریں (Temurin 25.0.5.1+2)، Maven 3.9.16، Spring AI 2.1.0،
اور MCP Java SDK 2.2.0۔ Spring Boot کا ورژن یہاں تلاش کریں: [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**مرحلہ 3 · درمیانی · اندازاً 60–120 منٹ**, سیٹ اپ کے
ڈاؤن لوڈز اور کلاؤڈ کی فراہمی کے وقت کے علاوہ۔ پہلے مکمل کریں [Module 02 security](../../02-Security/README.md)
اور [simple authentication](../../03-GettingStarted/11-simple-auth/README.md).

OAuth کے ذریعے کلائنٹ محفوظ وسائل کے لیے ایک رسائی ٹوکن حاصل کر سکتا ہے۔ یہاں
وسیلہ MCP اینڈپوائنٹ ہے، اور ٹوکن کے آڈیئنس سے اس
اینڈپوائنٹ کی شناخت ہوتی ہے۔ اس مثال میں کسی پروگرام کے لیے کلائنٹ اسناد کی گرانٹ استعمال کی گئی ہے جو
اپنی طرف سے کام کرتا ہے؛ اس میں صارف کا سائن اِن کرنا نہیں دکھایا گیا۔
رسائی ٹوکن ایک JSON Web Token ہے (JWT): دعووں کا ایک دستخط شدہ مجموعہ، جس میں شامل ہیں
اس کا جاری کنندہ، مطلوبہ آڈیئنس اور اجازتیں۔ اسکوپ کلائنٹ کی درخواست کردہ
اجازت کا نام بتاتا ہے۔

یہ **جاری کنندہ** وہ اجازت سرور ہے جو ٹوکن جاری کرتا ہے۔ ایک
**بیئرر ٹوکن** کلائنٹ کی جانب سے اپنے مطلوبہ وسیلے تک رسائی کے لیے پیش کیا جاتا ہے،
اس لیے اسے خفیہ رکھیں۔ محفوظ وسیلے کا میٹاڈیٹا کلائنٹ کو بتاتا ہے کہ کون سا
وسیلہ محفوظ ہے اور اس کے اجازت سرور کو کہاں تلاش کیا جا سکتا ہے۔

> [!WARNING]
> یہ مشین سے مشین تک رابطے کے لیے مقامی تعلیمی نمونہ ہے، پیداواری شناختی
> فراہم کنندہ نہیں۔ کلائنٹس اور ٹوکن میموری میں محفوظ ہوتے ہیں، اور دستخطی کلیدیں
> آغاز کے وقت بدل جاتی ہیں۔ مشترکہ یا سورس کنٹرول میں رکھی کلائنٹ سیکرٹ کبھی بھی تعینات نہ کریں۔

## آپ کیا سیکھیں گے

- OAuth کلائنٹ اسناد کی گرانٹ سے رسائی ٹوکن جاری کریں۔
- RFC 9728 استعمال کرتے ہوئے محفوظ وسیلے کا میٹاڈیٹا دریافت کریں۔
- RFC 8707 کے `resource` پیرامیٹر کا استعمال کرتے ہوئے MCP وسیلے کے لیے ٹوکن کی درخواست کریں۔
- MCP درخواستوں پر JWT کے جاری کنندہ، آڈیئنس اور `mcp.access` اسکوپ کی توثیق کریں۔
- آفیشل SDK اور بیئرر توثیق کا استعمال کرتے ہوئے ایک حقیقی MCP ٹول چلائیں۔

یہ `hello` MCP ٹول یہاں دستیاب ہے `/mcp`۔ کوئی سیشن یا ابتدائی
مصافحہ نہیں ہوتا۔ SDK ہر درخواست کے لیے میٹاڈیٹا اور HTTP ہیڈرز فراہم کرتا ہے۔

## سیٹ اپ

PowerShell اس مقام پر کھولیں `05-AdvancedTopics\mcp-oauth2-demo`۔
`OAUTH_CLIENT_SECRET` کو ایک منفرد مقامی قدر پر سیٹ کریں، اور اسے سورس
فائلوں اور شیل کی ہسٹری سے دور رکھیں۔ پرامپٹ پر قدر درج کریں:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` ترتیبات دکھاتا ہے؛
Spring Boot خودکار طور پر `.env` فائلیں لوڈ نہیں کرتا۔

```powershell
mvn clean verify
```

ٹیسٹ عارضی مقامی سیکرٹ فراہم کرتے ہیں، ایک بے ترتیب مقامی پورٹ شروع کرتے ہیں، ٹوکن حاصل کرتے ہیں،
اور greeting ٹول دریافت کرنے اور چلانے کے لیے آفیشل SDK استعمال کرتے ہیں۔
Azure کی اسناد یا بیرونی اجازت فراہم کنندہ استعمال نہیں ہوتے۔
بلڈ کا اختتام `BUILD SUCCESS`پر ہونا چاہیے۔ اگر Maven یا Java نہیں ملتا،
تو اوپر درج ورژن انسٹال کریں اور ٹرمینل دوبارہ کھولیں؛ اگر بلڈ ناکام ہو،
تو سرور کمانڈ چلانے کے بجائے Maven کی پہلی خرابی پڑھیں۔

## مقامی طور پر چلائیں

اس ڈائریکٹری میں، `OAUTH_CLIENT_SECRET` سیٹ ہونے کے ساتھ:

```powershell
mvn spring-boot:run
```

سروس اس پر بندھتی ہے `127.0.0.1:8081`۔ MCP ٹرانسپورٹ صرف لوپ بیک
Host اور Origin ہیڈرز کی اجازت دیتا ہے۔ بیئرر ٹوکن نہ ہونے پر 401 جواب آتا ہے، جس میں
`WWW-Authenticate` محفوظ وسیلے کے میٹاڈیٹا کا لنک دینے والا چیلنج شامل ہوتا ہے:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

کسی دوسرے PowerShell ٹرمینل میں وہی مقامی `OAUTH_CLIENT_SECRET`,
قدر سیٹ کریں، پھر ٹوکن کو فائل میں لکھے بغیر اس کی درخواست کریں:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

اجازت سرور، وسیلے کے غائب یا مختلف اشاریوں کو مسترد کرتا ہے۔
وسیلہ سرور صرف اس ڈیمو کی کلید سے دستخط شدہ JWT قبول کرتا ہے، جس میں
ترتیب شدہ جاری کنندہ، آڈیئنس کے طور پر MCP وسیلہ، اور مطلوبہ اسکوپ ہو۔

`OAuthMcpProtocolTest.java` دکھاتا ہے کہ ہر آفیشل
SDK درخواست کے ساتھ ٹوکن کیسے منسلک کیا جائے:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

چلائیں `client.discover()`, `client.tools().list()`، پھر
`client.tool("hello").arguments(Map.of()).call()`۔ greeting
`Hello from MCP OAuth2 Demo!`ہے؛ ٹول کا نتیجہ `resultType: "complete"`.
وسائل اور پرامپٹس خالی ہیں۔

اسی میموری میں موجود `$token`کے ساتھ، Inspector کے ذریعے greeting چیک کریں:
اس اختیاری مرحلے کے لیے Node.js **26.14.0** اور متعین کردہ Inspector پیکیج حاصل کرنے کے لیے
نیٹ ورک تک رسائی درکار ہے۔

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

پروٹوکول کا دور واضح طور پر دیں اور ٹوکن کو فائلوں اور سورس
کنٹرول سے باہر رکھیں۔ `--stored-auth-only` غیر متوقع انٹرایکٹو سائن اِن کو روکتا ہے؛ یہ
کمانڈ براؤزر OAuth کے بجائے براہ راست بیئرر ٹوکن فراہم کرتی ہے۔
توقع کریں کہ `Hello from MCP OAuth2 Demo!` مکمل شدہ ٹول کے نتیجے میں آئے گا۔ اگر آپ کو
401 ملے تو چیک کریں کہ سرور چل رہا ہے، دونوں ٹرمینلز میں ایک ہی سیکرٹ استعمال ہو رہا ہے،
اور ٹوکن کی درخواست `http://127.0.0.1:8081/mcp`کے لیے کی گئی تھی۔ سرور مکمل ہونے پر
Ctrl+C دبا کر روکیں۔

## اپنی سمجھ جانچیں

یہاں کسی دوسرے API کے لیے رسائی ٹوکن کافی کیوں نہیں ہے؟ سرور ٹوکن کے آڈیئنس کا اپنے MCP وسیلے سے
موازنہ کرتا ہے۔ مقامی نمونہ اس حد کی توثیق کرتا ہے؛ یہ پیداواری شناختی سروس قائم نہیں کرتا۔
یہ حد مقامی نمونے کے ذریعے جانچی جاتی ہے؛ اس سے پیداواری شناختی سروس قائم نہیں ہوتی۔

## کنٹینر

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

کنٹینر Java 25 استعمال کرتا ہے۔ شائع کردہ ہوسٹ پورٹ صرف لوپ بیک تک محدود رہتا ہے۔
کنٹینر کا عمل Maven ٹیسٹوں سے الگ ہے۔ اسے اس ٹرمینل میں چلائیں
جہاں `OAUTH_CLIENT_SECRET` ابھی بھی سیٹ ہے، اور Ctrl+C دبا کر اسے روکیں۔

مقامی یا اختیاری کنٹینر مشق کے بعد، ہر PowerShell ٹرمینل میں متغیرات اور
ماحولیاتی ترتیب صاف کریں:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## پیداواری استعمال اور انٹرایکٹو سائن اِن

انٹرایکٹو کلائنٹس کے لیے ایک بیرونی OAuth 2.1 اجازت سرور استعمال کریں، جس میں
PKCE کے ساتھ اجازت کوڈ، جاری کنندہ کی جانچ، مستقل کلیدیں، مختصر مدت کے
وسیلے سے منسلک ٹوکن اور منظم اسناد شامل ہوں۔ اس نمونے کی کلائنٹ
اسناد کی گرانٹ براؤزر سائن اِن، PKCE، CIMD یا DCR نافذ نہیں کرتی۔
متحرک کلائنٹ رجسٹریشن (DCR) کلائنٹ کو اجازت
سرور کے ساتھ رجسٹر کرتا ہے۔ یہ ڈیمو ماڈل فراہم کنندہ کے ٹوکن MCP سرور تک نہیں بھیجتا۔
PKCE اجازت کوڈ کو اس کلائنٹ سے منسلک کرتا ہے جس نے اس کی درخواست کی تھی؛ اس کا S256
طریقہ SHA-256 ہیش فنکشن استعمال کر کے چیلنج بناتا ہے۔ CIMD
(کلائنٹ ID میٹاڈیٹا دستاویزات) شائع شدہ میٹاڈیٹا کے ذریعے کلائنٹ کی وضاحت کرتی ہیں۔
یہ [Entra سبق](../mcp-security-entra/README.md) انٹرایکٹو
فلو کی مزید تفصیل بیان کرتا ہے۔

اگر مقامی ایڈریس تبدیل کریں، تو `DEMO_OAUTH_ISSUER` اور
`DEMO_OAUTH_RESOURCE` کو ٹوکن کی درخواست اور میٹاڈیٹا کے ساتھ ہم آہنگی سے ترتیب دیں، اور
HTTP کی اجازت فہرستوں کا جائزہ لیں۔ اس عمل کے اندر موجود اجازت سرور کو پیداواری سروس کے طور پر ظاہر نہ کریں۔
لائیو Entra ID، بیرونی فراہم کنندہ، Azure تعیناتی
اور کنٹینر فلو اسناد پر منحصر علیحدہ توثیق کے مراحل ہیں۔

دیکھیں [موجودہ اجازت کے تقاضے](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## اگلا کیا ہے

**پچھلا:** [simple authentication](../../03-GettingStarted/11-simple-auth/README.md) ·
**اگلا:** [Microsoft Entra ID اور MCP اجازت](../mcp-security-entra/README.md).
یہ [Azure تعیناتی ڈیزائن](./apimoauth.md) ایک اختیاری اعلیٰ درجے کی مشق ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->