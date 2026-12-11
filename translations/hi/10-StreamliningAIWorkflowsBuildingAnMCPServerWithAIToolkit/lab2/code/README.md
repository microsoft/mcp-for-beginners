# ब्राउज़र एजेंट का नमूना

CPython का उपयोग करें **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, और वैकल्पिक debugpy **1.8.22**.
यह पाठ इन लक्ष्यों के लिए है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
सर्वर किसी अनपिन किए गए बाहरी
MCP सर्वर को शुरू करने के बजाय सीधे Playwright को रैप करता है।

यह इसका चलाया जा सकने वाला सहायक उदाहरण है [लैब 2](../README.md)। यह एक MCP
सर्वर शुरू करता है, जो बंडल किए गए पेज के लिए है, और एक क्लाइंट, जो इसके केवल-पढ़ने योग्य एकमात्र टूल को कॉल करता है।
नीचे दिए गए कमांड चलाने से पहले Python 3.13.17 इंस्टॉल करें।

## इंस्टॉल करें और चलाएँ

PowerShell में इस डायरेक्टरी से:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

बिना क्रेडेंशियल वाला डिफ़ॉल्ट stdio का उपयोग करता है। यह स्पष्ट रूप से सर्वर की खोज करता है,
प्रोटोकॉल `2026-07-28`को प्रिंट करता है, और शीर्षक
`MCP browser lesson` तथा तीन शीर्षकों वाला पेज सारांश लौटाता है। Chromium नेविगेट करता है
`https://lesson.invalid/`पर Playwright उस अनुरोध को यहाँ से पूरा करता है
`lesson.html`; अन्य सभी नेटवर्क अनुरोध निरस्त कर दिए जाते हैं।

uv के लिए, सेट करें `UV_PROJECT_ENVIRONMENT` छोटे, समर्पित पथ पर
`$env:TEMP\mcp10-browser-uv` सिंक करने से पहले। ये कमांड चलाएँ:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

देखें
[मॉड्यूल के सेटअप और प्लेटफ़ॉर्म संबंधी नोट्स](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP का उपयोग करें

एक टर्मिनल में, इस नमूना डायरेक्टरी पर लौटें और सेट करें `$python` को
आपके बनाए गए एनवायरनमेंट के इंटरप्रेटर पर। pip के लिए:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv के लिए, प्रोजेक्ट एनवायरनमेंट को उसी पथ पर सेट करें जिसका आपने उपयोग किया था `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

सर्वर शुरू करें:

```powershell
& $python .\browser_server.py http
```

दूसरे टर्मिनल में, इस नमूना डायरेक्टरी पर लौटें और सेट करें `$python` को
आपके बनाए गए एनवायरनमेंट के इंटरप्रेटर पर। pip के लिए:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv के लिए, प्रोजेक्ट एनवायरनमेंट को उसी पथ पर सेट करें जिसका आपने उपयोग किया था `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

फिर इनमें से किसी भी एनवायरनमेंट के साथ क्लाइंट शुरू करें:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` लिसनर और Host/Origin की अनुमति-सूची, दोनों को एक साथ बदलता है।
क्लाइंट URL भी अपडेट करें। सर्वर केवल loopback पर बाइंड होता है; इस
बिना प्रमाणीकरण वाले शिक्षण सर्वर को सार्वजनिक रूप से उजागर न करें। काम पूरा होने पर Ctrl+C से इसे रोकें।

## वैकल्पिक Microsoft Foundry अनुमान

टूल-सक्षम मौजूदा डिप्लॉयमेंट का उपयोग करें। एंडपॉइंट HTTPS
संसाधन का बेस URL होना चाहिए, न कि प्रोजेक्ट URL या ऐसा URL जो पहले से `/openai/v1/`.
क्रेडेंशियल अपने टर्मिनल या स्वीकृत सीक्रेट मैनेजर में सेट करें, सोर्स
कंट्रोल में कभी नहीं। उदाहरण के लिए:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

इससे सशुल्क अनुमान का विकल्प चालू होता है। क्लाइंट
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
को आपके डिप्लॉयमेंट नाम, एसिंक्रोनस कॉल, स्वचालित अनुमान पुनः-प्रयास के बिना,
और सीमित टूल लूप के साथ कॉल करता है। यह MCP Sampling या पुराने GitHub Models
एंडपॉइंट का उपयोग नहीं करता। अनुपलब्ध क्रेडेंशियल या अनुपलब्ध डिप्लॉयमेंट की जगह
हार्डकोड किया हुआ मॉडल इस्तेमाल करने के बजाय, प्रदाता की त्रुटियाँ रिपोर्ट करें।

## निरीक्षण, डीबग और परीक्षण करें

इनका उपयोग करें [Inspector के साझा निर्देश](../../inspector/README.md) के साथ
`browser_server.py stdio` या HTTP एंडपॉइंट। कॉल करें `inspect_lesson_page`
को `{}`। Chromium उपलब्ध न होने पर टूल त्रुटि देता है: ब्राउज़र-इंस्टॉल
कमांड चलाएँ, यह न मानें कि कोई सिस्टम ब्राउज़र संगत होगा।

Python ब्रेकपॉइंट के लिए, VS Code में इस वर्चुअल एनवायरनमेंट को चुनें और
Python Debugger के ज़रिए स्क्रिप्ट लॉन्च करें, या चलाएँ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

डीबगर को पोर्ट 5678 से अटैच करें और क्लाइंट को अलग से कनेक्ट करें।
पहले से कॉन्फ़िगर किया हुआ Toolkit डीबग प्रोफ़ाइल शामिल नहीं है।

सभी परीक्षणों के लिए, बनाएँ [मॉड्यूल-रूट सत्यापन एनवायरनमेंट](../../README.md#install-and-test-the-complete-module),
फिर मॉड्यूल डायरेक्टरी से चलाएँ:

```powershell
& $python -m pytest -q tests
```

इसमें वास्तविक ब्राउज़र निष्पादन, आधुनिक stdio/HTTP खोज और वायर
मेटाडेटा, टाइप किए गए प्रदाता टूल संदेश और अमान्य प्रदाता कॉल शामिल हैं। लाइव
Foundry अनुमान और विज़ुअल होस्ट के लिए अलग से इंटरैक्टिव सत्यापन आवश्यक है।

## समस्या निवारण

- यदि ब्राउज़र टूल बताए कि Chromium मौजूद नहीं है, तो चलाएँ
  `& $python -m playwright install chromium` उसी एनवायरनमेंट में।
- यदि HTTP कनेक्ट नहीं हो पाता, तो पहले सर्वर शुरू करें, URL और पोर्ट जाँचें,
  और उस पोर्ट का उपयोग कर रहे किसी अन्य सर्वर को रोकें।
- यदि `server/discover` का समय समाप्त हो जाए, तो चुने गए Python संस्करण और
  एनवायरनमेंट की जाँच करें और सर्वर त्रुटियाँ देखें। समय समाप्त होने का अर्थ है कि खोज पूरी नहीं हुई;
  इसे सफल रन न मानें और चुपचाप पुराने
  प्रोटोकॉल का उपयोग न करें। यदि stdio उपलब्ध न हो, तो स्थानीय
  [Streamable HTTP के चरण](#use-streamable-http) इसके बजाय आज़माएँ।
- यदि `--model` अनुपलब्ध एनवायरनमेंट वेरिएबल की रिपोर्ट करे, तो ऊपर बताए गए तीन
  `AZURE_OPENAI_...` मान सेट करें। डिप्लॉयमेंट की पहुँच और
  प्रदाता की त्रुटि के विवरण जाँचें; क्रेडेंशियल को सोर्स फ़ाइलों में न रखें।

लौटें [लैब 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->