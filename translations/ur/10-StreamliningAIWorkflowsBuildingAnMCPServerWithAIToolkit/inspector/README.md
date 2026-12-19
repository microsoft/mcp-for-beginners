# ورکشاپ سرورز کا معائنہ کریں

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector سرور کی صلاحیتوں کی فہرست بنانے اور انہیں کال کرنے کے لیے ایک اختیاری کلائنٹ ہے
صلاحیتیں۔ اسے استعمال کریں [لیبز 2–4](../README.md#learning-path) کے بعد
ماڈیول کا Python ماحول انسٹال کرنے کے بعد۔ آپ کو Inspector، **2.18.0**,
Node.js **26.14.0 LTS**, Git، اور سورس ریپوزٹری اور npm تک رسائی درکار ہے۔
Inspector کو Python سرورز کے رن ٹائم انحصارات سے الگ رکھیں۔
اس طریقۂ کار میں سرکاری سورس کو immutable revision پر استعمال کیا گیا ہے
`20660ba5501e9a2637f46301782fdb4c595cad7e`، جس پر ٹیگ لگا ہے `2.18.0`.

یہ سورس بلڈ مماثل
Inspector پیکیج کی registry میں دستیابی پر انحصار کرنے سے بچاتا ہے۔ اگر dependency review یا install ناکام ہو، تو اس
مسئلے کو آگے بڑھنے کے بجائے پہلے حل کریں۔

## سرکاری CLI بنائیں

PowerShell میں Module 10 ڈائریکٹری سے چلائیں۔ اگر آپ کا Windows checkout
زیادہ سے زیادہ path limit کے قریب پہنچ رہا ہو، تو اس کے بجائے مختصر checkout path استعمال کریں:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

توقع کریں کہ `2.18.0`۔ سورس revision مقررہ رہتا ہے۔ واضح مقامی
dependency overrides ورکشاپ کے immutable official cross-spawn
7.1.1 سورس پن اور shell-quote پن برقرار رکھتے ہیں، اور minimatch کو اپ ڈیٹ کرتے ہیں۔ محدود دائرے کی
lock اپ ڈیٹ ان کے artifact integrity کو درج کرتی ہے، اس سے پہلے کہ `npm ci`؛ حاصل شدہ
مقامی lockfile برقرار رکھیں۔ انسٹال lifecycle scripts کو دباتے ہیں؛ build ایک واضح طور پر جائزہ لیا گیا مرحلہ ہے۔ نہ چلائیں
یا setup کامیاب کرانے کے لیے integrity checks کو نرم نہ کریں `npm audit fix` ۔ ناکام یا غیر دستیاب audit کے لیے جائزہ درکار ہے، کامیابی کا بے عیب دعویٰ نہیں۔ اگر سرکاری registry
تک رسائی ممکن نہ ہو تو منظور شدہ npm registry استعمال کریں
۔
تینوں لیبز کو stdio پر آزمائیں

## مقرر کریں

کو `$python` ماڈیول کے validation ماحول [Module 10 سے چلائیں، اس](../README.md#install-and-test-the-complete-module).
دستاویزات کی ڈائریکٹری سے نہیں: `inspector` جدید دور میں استعمال ہوتا ہے

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

، نہ کہ `server/discover`۔ browser `initialize`نتیجے میں شامل ہونا چاہیے
، اور weather نتیجے میں شناخت ہونا چاہیے `MCP browser lesson`سیئٹل کے لیے مصنوعی موسم۔ Inspector CLI نتائج کو معمول پر لاتا ہے اور wire envelope کا
فیلڈ چھوڑ سکتا ہے؛ real-SDK ٹیسٹ اس خام فیلڈ کی تصدیق کرتے ہیں۔
`resultType: "complete"`Git
ایڈیٹر کی مثال/جان بوجھ کر ضمنی اثرات پیدا کیے بغیر tools کی فہرست دیتی ہے۔ اس کے
الگ تھلگ ٹیسٹ
[عارضی fixture کی حقیقی cloning آزماتے ہیں اور ایڈیٹر کے آغاز کو capture کرتے ہیں۔](../lab4/code/github_mcp_server/README.md#debug-and-test)
Streamable HTTP آزمائیں

## ایک وقت میں ایک سرور اس کے دستاویزی

command کے ذریعے شروع کریں۔ دوسرے `http` terminal میں واپس Module 10 جائیں اور مقرر کریں
اور `$inspector` دوبارہ، پھر `$modern` چلائیں:
browser، weather اور Git

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

editor سرورز کے لیے دہرائیں۔ ہر listener کو/اس کا port دوبارہ استعمال کرنے سے پہلے بند کریں۔ routing headers اور metadata کو
میں دیکھیں
[؛ صرف HTTP 200 جواب](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)پروٹوکول کی مطابقت ثابت نہیں کرتا۔
اختیاری web UI اور بصری debugging

## اوپر والا CLI-only build، web UI یا launcher شامل نہیں کرتا۔ انہیں اسی تصدیق شدہ سورس سے بنانے کے لیے

ان کے subprojects انسٹال کریں اور upstream
build scripts چلائیں:
Inspector کی دکھائی ہوئی مکمل مقامی URL کھولیں، بشمول کسی بھی token کے۔

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

token اور proxy کو نجی رکھیں، loopback
endpoint سے منسلک ہوں، صلاحیتوں کی فہرست بنائیں، اور fixture tool چلائیں۔ Inspector authentication کو غیر فعال نہ کریں
اور proxy کو عوامی طور پر ظاہر نہ کریں۔
web overrides جڑ والے overrides سے الگ ہیں کیونکہ npm

اس ڈائریکٹری کو الگ project سمجھتا ہے۔ اگر اختیاری UI دستیاب نہ ہو، تو
اوپر دیے گئے CLI commands استعمال کریں۔ کام ختم ہونے پر launcher اور server روک دیں۔
خرابیوں کا ازالہ

## اگر سورس revision مختلف ہو، تو رکیں اور tag اور network source چیک کریں۔

- اگر install یا audit ناکام ہو، تو رپورٹ کردہ dependency یا registry
- کی خرابی کا جائزہ لیں؛ checks کو بائی پاس نہ کریں۔
  اگر client HTTP پر connect نہ کر سکے، تو تصدیق کریں کہ server دکھائے گئے
- URL پر چل رہا ہے اور کوئی دوسرا process اس port کو استعمال نہیں کر رہا۔
  واپس جائیں

لیب 2 [لیب 3](../lab2/README.md), [، یا](../lab3/README.md)لیب 4
[لیب 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->