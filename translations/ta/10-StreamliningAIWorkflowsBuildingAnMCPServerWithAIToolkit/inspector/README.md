# பட்டறை சேவையகங்களை ஆய்வு செய்யவும்

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector என்பது சேவையகத்தின் திறன்களைப் பட்டியலிடவும் அழைக்கவும் பயன்படும் விருப்பத் தேர்வான கிளையன்ட் ஆகும்.
திறன்கள். இதை [ஆய்வகங்கள் 2–4](../README.md#learning-path) பிறகு
தொகுதியின் Python சூழலை நிறுவியதும் பயன்படுத்தவும். உங்களுக்கு Inspector தேவைப்படும் **2.18.0**,
Node.js **26.14.0 LTS**, Git, மூலக் குறியீட்டுக் களஞ்சியத்திற்கான அணுகல் மற்றும் npm தேவை.
Inspector-ஐ Python சேவையகங்களின் இயக்கநேரச் சார்புகளிலிருந்து தனியாக வைத்திருக்கவும்.
இந்த நடைமுறை, மாறாத திருத்தத்தில் உள்ள அதிகாரப்பூர்வ மூலக் குறியீட்டைப் பயன்படுத்துகிறது
`20660ba5501e9a2637f46301782fdb4c595cad7e`, எனக் குறியிடப்பட்டுள்ளது `2.18.0`.

இந்த மூலக் குறியீட்டு உருவாக்கம், பொருந்தும்
Inspector தொகுப்பு பதிவகத்தில் கிடைப்பதைச் சார்ந்திருக்காது. சார்பு மதிப்பாய்வு அல்லது நிறுவல் தோல்வியடைந்தால், பழைய Inspector-ஐ மாற்றாகப் பயன்படுத்தாமல், தொடர்வதற்கு முன் அந்தச் சிக்கலைத் தீர்க்கவும்.
தொடர்வதற்கு முன் அந்தச் சிக்கலைத் தீர்க்கவும்; பழைய Inspector-ஐ மாற்றாகப் பயன்படுத்த வேண்டாம்.

## அதிகாரப்பூர்வ CLI-ஐ உருவாக்கவும்

PowerShell-இல் Module 10 கோப்பகத்திலிருந்து இயக்கவும். உங்கள் Windows checkout
அதிகபட்சப் பாதை வரம்பை நெருங்கினால், அதற்குப் பதிலாகச் சுருக்கமான checkout பாதையைப் பயன்படுத்தவும்:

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

எதிர்பார்க்கவும் `2.18.0`. மூலத் திருத்தம் மாறாமல் இருக்கும். வெளிப்படையாகக் குறிப்பிடப்பட்ட உள்ளூர்
சார்பு மேலெழுதல்கள், பட்டறையின் மாறாத அதிகாரப்பூர்வ cross-spawn
7.1.1 மூலக் குறியீட்டு பதிப்பையும் shell-quote பதிப்பையும் தக்கவைத்து, minimatch-ஐப் புதுப்பிக்கின்றன. வரையறுக்கப்பட்ட அளவிலான
பூட்டு புதுப்பிப்பு, அவற்றின் கலைப்பொருள் ஒருமைப்பாட்டைப் பதிவு செய்கிறது; அதற்கு முன் `npm ci`; உருவான
உள்ளூர் பூட்டுக் கோப்பைத் தக்கவைக்கவும். நிறுவல்கள் வாழ்க்கைச் சுழற்சி ஸ்கிரிப்டுகளை முடக்குகின்றன; உருவாக்கம்
மதிப்பாய்வு செய்யப்பட்ட வெளிப்படையான படியாகும். இயக்க வேண்டாம் `npm audit fix` அல்லது அமைப்பு வெற்றிபெற ஒருமைப்பாட்டுச் சரிபார்ப்புகளைத் தளர்த்த வேண்டாம்
அமைப்பை வெற்றிபெறச் செய்ய. தணிக்கை தோல்வியடைந்தாலோ கிடைக்காவிட்டாலோ, மதிப்பாய்வு தேவை; வெற்றிகரமான முடிவு என்று கூற முடியாது. அதிகாரப்பூர்வ பதிவகம்
அணுக முடியாவிட்டால், அங்கீகரிக்கப்பட்ட npm பதிவகத்தைப் பயன்படுத்தவும்.
அணுகக்கூடியதாக இருக்க வேண்டும்.

## stdio வழியாக மூன்று ஆய்வகங்களையும் சோதிக்கவும்

அமைக்கவும் `$python` என [தொகுதி சரிபார்ப்புச் சூழல்](../README.md#install-and-test-the-complete-module).
இந்த ஆவணக் கோப்பகத்திலிருந்து அல்லாமல், Module 10-இலிருந்து `inspector` இயக்கவும்:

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

நவீன சகாப்தம் பயன்படுத்துவது `server/discover`அல்ல; `initialize`உலாவி முடிவு
இவற்றை உள்ளடக்கும் என எதிர்பார்க்கவும் `MCP browser lesson`, மேலும் வானிலை முடிவு அடையாளம் காட்டும்
சியாட்டிலுக்கான செயற்கை வானிலையை. Inspector, CLI முடிவுகளைச் சீரமைத்து, wire envelope-இல் உள்ள
`resultType: "complete"`ஐ விடுபடுத்தக்கூடும்; உண்மையான SDK சோதனைகள் அந்த மூலப் புலத்தைச் சரிபார்க்கின்றன. இந்த
Git/எடிட்டர் எடுத்துக்காட்டு
பக்க விளைவுகளை அனுமதிக்காமல் கருவிகளைப் பட்டியலிடுகிறது. அதன்
[தனிமைப்படுத்தப்பட்ட சோதனைகள்](../lab4/code/github_mcp_server/README.md#debug-and-test)
தற்காலிக மாதிரிக் கோப்பகத்தை உண்மையில் நகலெடுப்பதையும் எடிட்டர் தொடக்கத்தைப் பதிவுசெய்வதையும் சோதிக்கின்றன.

## Streamable HTTP-ஐச் சோதிக்கவும்

ஆவணப்படுத்தப்பட்ட அதன் `http` கட்டளையைப் பயன்படுத்தி, ஒரு நேரத்தில் ஒரு சேவையகத்தைத் தொடங்கவும். மற்றொரு
முனையத்தில், மீண்டும் Module 10-க்குச் சென்று அமைக்கவும் `$inspector` மற்றும் `$modern` மீண்டும்; பின்னர்
இயக்கவும்:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

உலாவி, வானிலை மற்றும் Git/எடிட்டர் சேவையகங்களுக்கும் இதையே செய்யவும். ஒவ்வொரு கேட்பியையும் நிறுத்தவும்
அதே துறைமுகத்தை மீண்டும் பயன்படுத்துவதற்கு முன். வழிமாற்றுத் தலைப்புகளையும் மெட்டாடேட்டாவையும்
[உண்மையான SDK HTTP சோதனைகளில்](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)பார்க்கவும்; HTTP 200 பதில் மட்டும்
நெறிமுறை இணக்கத்தை உறுதிப்படுத்தாது.

## விருப்பத் தேர்வான வலை UI மற்றும் காட்சிப் பிழைத்திருத்தம்

மேலே உள்ள CLI-மட்டும் உருவாக்கத்தில் வலை UI அல்லது தொடக்கி சேர்க்கப்படவில்லை. அவற்றை
அதே சரிபார்க்கப்பட்ட மூலத்திலிருந்து உருவாக்க, அவற்றின் துணைத்திட்டங்களை நிறுவி, மேல்நிலை
உருவாக்க ஸ்கிரிப்டுகளை இயக்கவும்:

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

Inspector அச்சிடும் முழு உள்ளூர் URL-ஐ, அதில் உள்ள எந்தவொரு token-உடனும் திறக்கவும். அந்த
token மற்றும் proxy-ஐத் தனிப்பட்டதாக வைத்திருந்து, loopback
முகவரியுடன் இணைக்கவும்; திறன்களைப் பட்டியலிட்டு, மாதிரிக் கருவியை அழைக்கவும். Inspector அங்கீகாரத்தை முடக்கவோ
proxy-ஐப் பொதுவில் வெளிப்படுத்தவோ வேண்டாம்.

npm அந்தக் கோப்பகத்தைத் தனித் திட்டமாகக் கருதுவதால், வலை மேலெழுதல்கள்
root மேலெழுதல்களிலிருந்து தனித்தவை. விருப்பத் தேர்வான UI கிடைக்காவிட்டால்,
மேலே உள்ள CLI கட்டளைகளைப் பயன்படுத்தவும். முடித்ததும் தொடக்கியையும் சேவையகத்தையும் நிறுத்தவும்.

## சிக்கல் தீர்த்தல்

- மூலத் திருத்தம் வேறுபட்டிருந்தால், நிறுத்திவிட்டு tag மற்றும் பிணைய மூலத்தைச் சரிபார்க்கவும்.
- நிறுவல் அல்லது தணிக்கை தோல்வியடைந்தால், தெரிவிக்கப்பட்ட சார்பு அல்லது பதிவகப்
  பிழையை மதிப்பாய்வு செய்யவும்; சரிபார்ப்புகளைத் தவிர்க்க வேண்டாம்.
- HTTP வழியாகக் கிளையன்ட் இணைக்க முடியாவிட்டால், காட்டப்பட்ட URL-இல் சேவையகம் இயங்குகிறதா என்றும்
  அந்தத் துறைமுகத்தை வேறொரு செயல்முறை பயன்படுத்தவில்லையா என்றும் சரிபார்க்கவும்.

திரும்பிச் செல்லவும் [ஆய்வகம் 2](../lab2/README.md), [ஆய்வகம் 3](../lab3/README.md)அல்லது
[ஆய்வகம் 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->