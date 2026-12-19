# वर्कशप सर्भरहरू निरीक्षण गर्नुहोस्

यो पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector सर्भरका
क्षमताहरू सूचीबद्ध गर्न र कल गर्न प्रयोग गरिने वैकल्पिक क्लाइन्ट हो। यसलाई [Labs 2–4](../README.md#learning-path) मा
मोड्युलको Python वातावरण स्थापना गरेपछि प्रयोग गर्नुहोस्। तपाईंलाई Inspector का लागि **2.18.0**,
Node.js **26.14.0 LTS**, , Git, र स्रोत रिपोजिटरी तथा npm मा पहुँच चाहिन्छ।
Inspector लाई Python सर्भरहरूको रनटाइम निर्भरताबाट अलग राख्नुहोस्।
यो प्रक्रियाले अपरिवर्तनीय संशोधनमा रहेको आधिकारिक स्रोत प्रयोग गर्छ
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ट्याग गरिएको `2.18.0`.

यो स्रोतबाट निर्माण गर्दा मिल्दो
Inspector प्याकेज रजिस्ट्रीमा उपलब्ध हुनेमा निर्भर रहनु पर्दैन। निर्भरता समीक्षा वा स्थापना असफल भएमा, पुरानो Inspector प्रयोग गर्नुको सट्टा अगाडि बढ्नुअघि समस्या समाधान गर्नुहोस्।
यो समस्या अगाडि बढ्नुअघि समाधान गर्नुहोस्; पुरानो Inspector प्रयोग गरेर विकल्प नछान्नुहोस्।

## आधिकारिक CLI निर्माण गर्नुहोस्

PowerShell मा Module 10 निर्देशिकाबाट चलाउनुहोस्। तपाईंको Windows चेकआउट
अधिकतम पथ सीमाको नजिक पुगेमा, यसको सट्टा छोटो चेकआउट पथ प्रयोग गर्नुहोस्:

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

अपेक्षा गर्नुहोस् `2.18.0`। स्रोत संशोधन स्थिर रहन्छ। स्पष्ट स्थानीय
निर्भरता ओभरराइडहरूले वर्कशपको अपरिवर्तनीय आधिकारिक cross-spawn
7.1.1 स्रोत पिन र shell-quote पिन कायम राख्छन्, र minimatch अद्यावधिक गर्छन्। सीमित दायराको
लक अद्यावधिकले तिनको आर्टिफ्याक्ट अखण्डता रेकर्ड गर्छ, त्यसपछि `npm ci`; बनेको
स्थानीय लकफाइल कायम राख्नुहोस्। स्थापनाका क्रममा लाइफसाइकल स्क्रिप्टहरू बन्द हुन्छन्; निर्माण
स्पष्ट रूपमा समीक्षा गरेर गरिने चरण हो। चलाएर `npm audit fix` वा सेटअप सफल गराउन अखण्डता जाँच खुकुलो नपार्नुहोस्
। अडिट असफल भएमा वा उपलब्ध नभएमा समीक्षा आवश्यक हुन्छ; त्यसलाई सफल भएको दाबी नगर्नुहोस्।
आधिकारिक रजिस्ट्री पहुँचयोग्य नभए स्वीकृत npm रजिस्ट्री प्रयोग गर्नुहोस्
।

## stdio मार्फत तीनैवटा ल्याब चलाएर जाँच्नुहोस्

सेट गर्नुहोस् `$python` लाई [मोड्युलको प्रमाणीकरण वातावरण](../README.md#install-and-test-the-complete-module).
बाट चलाउनुहोस्, यो `inspector` दस्तावेजीकरण निर्देशिकाबाट होइन:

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

आधुनिक संस्करणले `server/discover`प्रयोग गर्छ, `initialize`होइन। ब्राउजरको
नतिजामा `MCP browser lesson`समावेश भएको अपेक्षा गर्नुहोस्, र मौसमको नतिजामा
सिएटलको कृत्रिम मौसम भनेर चिनाइएको हुन्छ। Inspector ले CLI का नतिजाहरूलाई सामान्यीकृत गर्छ र वायर इनभेलपको
`resultType: "complete"`छोड्न सक्छ; वास्तविक-SDK परीक्षणहरूले त्यो कच्चा फिल्ड जाँच्छन्।
Git/सम्पादकको उदाहरणले
जानाजानी साइड इफेक्ट गराउन अनुमति नदिई टुलहरू मात्र सूचीबद्ध गर्छ। यसका
[अलग राखिएका परीक्षणहरूले](../lab4/code/github_mcp_server/README.md#debug-and-test)
अस्थायी फिक्स्चरको वास्तविक क्लोनिङ गरेर सम्पादक सुरु भएको अभिलेख राख्छन्।

## Streamable HTTP चलाएर जाँच्नुहोस्

एकपटकमा एउटा मात्र सर्भर यसको दस्तावेजीकृत `http` आदेश प्रयोग गरेर सुरु गर्नुहोस्। अर्को
टर्मिनलमा Module 10 मा फर्कनुहोस् र `$inspector` र `$modern` फेरि सेट गर्नुहोस्, त्यसपछि
चलाउनुहोस्:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ब्राउजर, मौसम र Git/सम्पादक सर्भरहरूका लागि दोहोर्याउनुहोस्। प्रत्येक लिसनर
यसको पोर्ट फेरि प्रयोग गर्नुअघि बन्द गर्नुहोस्।
[वास्तविक-SDK HTTP परीक्षणहरूमा](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)रूटिङ हेडर र मेटाडेटा निरीक्षण गर्नुहोस्; HTTP 200 प्रतिक्रिया मात्रले
प्रोटोकल अनुरूपता पुष्टि गर्दैन।

## वैकल्पिक वेब UI र दृश्य डिबगिङ

माथिको CLI-मात्र निर्माणमा वेब UI वा लन्चर समावेश छैन। तिनलाई
उही प्रमाणीकरण गरिएको स्रोतबाट निर्माण गर्न, तिनका सबप्रोजेक्टहरू स्थापना गरेर अपस्ट्रिम
निर्माण स्क्रिप्टहरू चलाउनुहोस्:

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

Inspector ले देखाएको पूरा स्थानीय URL खोल्नुहोस्, टोकनसहित।
टोकन र प्रोक्सी गोप्य राख्नुहोस्, लुपब्याक
एन्डपोइन्टमा जडान गर्नुहोस्, क्षमताहरू सूचीबद्ध गर्नुहोस् र फिक्स्चर टुल चलाउनुहोस्। Inspector प्रमाणीकरण बन्द नगर्नुहोस् वा प्रोक्सी सार्वजनिक रूपमा खुला नगर्नुहोस्।
Inspector प्रमाणीकरण बन्द नगर्नुहोस् वा प्रोक्सी सार्वजनिक रूपमा खुला नगर्नुहोस्।

वेबका ओभरराइडहरू रुटका ओभरराइडहरूबाट स्वतन्त्र हुन्छन्, किनकि npm ले
त्यो निर्देशिकालाई छुट्टै प्रोजेक्ट मान्छ। वैकल्पिक UI उपलब्ध नभएमा,
माथिका CLI आदेशहरू प्रयोग गर्नुहोस्। काम सकिएपछि लन्चर र सर्भर बन्द गर्नुहोस्।

## समस्या निवारण

- स्रोत संशोधन फरक भएमा, रोक्नुहोस् र ट्याग तथा नेटवर्क स्रोत जाँच्नुहोस्।
- स्थापना वा अडिट असफल भएमा, रिपोर्ट गरिएको निर्भरता वा रजिस्ट्री
  त्रुटिको समीक्षा गर्नुहोस्; जाँचहरू छल्ने प्रयास नगर्नुहोस्।
- क्लाइन्ट HTTP मार्फत जडान हुन नसकेमा, सर्भर देखाइएको
  URL मा चलिरहेको छ र अर्को कुनै प्रक्रियाले पोर्ट ओगटेको छैन भन्ने पुष्टि गर्नुहोस्।

फर्कनुहोस् [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), वा
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->