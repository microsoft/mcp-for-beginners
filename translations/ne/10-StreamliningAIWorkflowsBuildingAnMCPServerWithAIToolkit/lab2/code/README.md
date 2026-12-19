# ब्राउजर एजेन्ट नमुना

CPython प्रयोग गर्नुहोस् **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, र वैकल्पिक debugpy **1.8.22**.
यो पाठले लक्ष्य राखेको छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
सर्भरले बाह्य, संस्करण नतोकिएको
MCP सर्भर सुरु गर्नुको सट्टा Playwright लाई सिधै समेट्छ।

यो चलाउन मिल्ने सहायक सामग्री हो [प्रयोगशाला २](../README.md)को। यसले एउटा MCP
सर्भर सुरु गर्छ, जसले बन्डल गरिएको पृष्ठका लागि क्लाइन्ट उपलब्ध गराउँछ र त्यसको एक मात्र पढ्न-मात्र मिल्ने टुल चलाउँछ।
तलका आदेशहरू चलाउनुअघि Python 3.13.17 स्थापना गर्नुहोस्।

## स्थापना र चलाउनुहोस्

PowerShell मा यस डाइरेक्टरीबाट:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

प्रमाणीकरण विवरण नचाहिने पूर्वनिर्धारित सेटअपले stdio प्रयोग गर्छ। यसले सर्भरलाई स्पष्ट रूपमा पत्ता लगाउँछ,
प्रोटोकल प्रिन्ट गर्छ `2026-07-28`र शीर्षक
`MCP browser lesson` र तीनवटा शीर्षकसहित पृष्ठको सारांश फर्काउँछ। Chromium ले नेभिगेट गर्छ
`https://lesson.invalid/`तर Playwright ले त्यो अनुरोध
`lesson.html`बाट पूरा गर्छ; अन्य सबै नेटवर्क अनुरोधहरू रद्द हुन्छन्।

uv का लागि, सिंक गर्नुअघि `UV_PROJECT_ENVIRONMENT` छोटो, छुट्टै पथमा सेट गर्नुहोस्
`$env:TEMP\mcp10-browser-uv` । यी आदेशहरू चलाउनुहोस्:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

हेर्नुहोस्
[मोड्युलको सेटअप र प्लेटफर्मसम्बन्धी टिप्पणीहरू](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP प्रयोग गर्नुहोस्

एउटा टर्मिनलमा, यो नमुना डाइरेक्टरीमा फर्कनुहोस् र `$python` मा सेट गर्नुहोस्
तपाईंले सिर्जना गरेको वातावरणको इन्टरप्रेटरमा। pip का लागि:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv का लागि, परियोजनाको वातावरणलाई `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

मा प्रयोग गर्नुभएको उही पथमा सेट गर्नुहोस्। सर्भर सुरु गर्नुहोस्:

```powershell
& $python .\browser_server.py http
```

अर्को टर्मिनलमा, यो नमुना डाइरेक्टरीमा फर्कनुहोस् र `$python` मा सेट गर्नुहोस्
तपाईंले सिर्जना गरेको वातावरणको इन्टरप्रेटरमा। pip का लागि:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv का लागि, परियोजनाको वातावरणलाई `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

मा प्रयोग गर्नुभएको उही पथमा सेट गर्नुहोस्। त्यसपछि यीमध्ये कुनै पनि वातावरणबाट क्लाइन्ट सुरु गर्नुहोस्:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ले listener र Host/Origin अनुमति सूची दुवैलाई एकैसाथ परिवर्तन गर्छ।
क्लाइन्ट URL पनि अद्यावधिक गर्नुहोस्। सर्भरले केवल loopback मा bind गर्छ; यो
प्रमाणीकरण नगरिएको शिक्षण सर्भरलाई सार्वजनिक रूपमा नदेखाउनुहोस्। काम सकिएपछि Ctrl+C थिचेर बन्द गर्नुहोस्।

## वैकल्पिक Microsoft Foundry अनुमान

टुल चलाउन सक्ने विद्यमान deployment प्रयोग गर्नुहोस्। Endpoint HTTPS
स्रोतको base URL हुनुपर्छ, project URL वा अन्त्यमा `/openai/v1/`.
भएको URL होइन। स्रोत कोडमा होइन, आफ्नो टर्मिनल वा स्वीकृत गोप्य-जानकारी व्यवस्थापकमा प्रमाणपत्रहरू सेट गर्नुहोस्
। उदाहरणका लागि:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

यसले शुल्क लाग्ने inference सक्षम गर्छ। क्लाइन्टले
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
तपाईंको deployment नाम, एसिन्क्रोनस कलहरू, स्वचालित inference पुनःप्रयास नगर्ने व्यवस्था,
र सीमित tool loop प्रयोग गर्छ। यसले MCP Sampling वा बन्द गरिएको GitHub Models
endpoint प्रयोग गर्दैन। प्रमाणपत्रहरू नभएको वा deployment उपलब्ध नभएको अवस्थामा
हार्डकोड गरिएको मोडेल प्रयोग गर्नुको सट्टा प्रदायकका त्रुटिहरू देखाउनुहोस्।

## जाँच, डिबग र परीक्षण

प्रयोग गर्नुहोस् [साझा Inspector निर्देशनहरू](../../inspector/README.md) सँग
`browser_server.py stdio` वा HTTP endpoint। चलाउनुहोस् `inspect_lesson_page`
सँग `{}`। Chromium नभएमा tool त्रुटि आउँछ: प्रणालीको ब्राउजर मिल्छ भनेर अनुमान नगरी browser-install
आदेश चलाउनुहोस्।

Python breakpoint का लागि, VS Code मा यो virtual environment चयन गर्नुहोस् र
Python Debugger मार्फत स्क्रिप्ट सुरु गर्नुहोस्, वा चलाउनुहोस्:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

डिबगरलाई पोर्ट 5678 मा जोड्नुहोस् र क्लाइन्टलाई छुट्टै जडान गर्नुहोस्।
पहिल्यै कन्फिगर गरिएको Toolkit डिबग प्रोफाइल समावेश गरिएको छैन।

सबै परीक्षणका लागि, [मोड्युलको मूल डाइरेक्टरीमा validation वातावरण सिर्जना गर्नुहोस्](../../README.md#install-and-test-the-complete-module),
त्यसपछि मोड्युल डाइरेक्टरीबाट चलाउनुहोस्:

```powershell
& $python -m pytest -q tests
```

यसले वास्तविक ब्राउजर कार्यान्वयन, आधुनिक stdio/HTTP discovery र wire
metadata, टाइप गरिएका प्रदायक tool सन्देशहरू, र अमान्य प्रदायक कलहरू समेट्छ। Live
Foundry inference र visual host हरूका लागि छुट्टै अन्तरक्रियात्मक validation आवश्यक हुन्छ।

## समस्या निवारण

- ब्राउजर tool ले Chromium नभएको बताउँछ भने,
  `& $python -m playwright install chromium` त्यही वातावरणमा चलाउनुहोस्।
- HTTP जडान हुन नसकेमा, पहिले सर्भर सुरु गर्नुहोस्, URL र पोर्ट जाँच गर्नुहोस्,
  र त्यो पोर्ट प्रयोग गरिरहेको अर्को कुनै सर्भर बन्द गर्नुहोस्।
- यदि `server/discover` को समयसीमा सकिन्छ भने, चयन गरिएको Python संस्करण र
  वातावरण जाँच्नुहोस् र सर्भरका त्रुटिहरू हेर्नुहोस्। समयसीमा सकिनुको अर्थ discovery पूरा
  भएन भन्ने हो; यसलाई सफल रन नठान्नुहोस् र चुपचाप पुरानो
  प्रोटोकल प्रयोग नगर्नुहोस्। stdio अझै उपलब्ध नभएमा, स्थानीय
  [Streamable HTTP का चरणहरू](#use-streamable-http) बरु प्रयोग गर्नुहोस्।
- यदि `--model` ले वातावरणका चरहरू नभएको बताउँछ भने, माथि वर्णन गरिएका तीनवटा
  `AZURE_OPENAI_...` मानहरू सेट गर्नुहोस्। deployment पहुँच जाँच्नुहोस् र
  प्रमाणपत्रहरू स्रोत फाइलहरूमा राख्नुको सट्टा प्रदायकका त्रुटि विवरणहरू हेर्नुहोस्।

फर्कनुहोस् [प्रयोगशाला २](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->