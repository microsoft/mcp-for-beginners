# ब्राउज़र एजेंट नमूना

CPython का उपयोग करें **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, और वैकल्पिक debugpy **1.8.22**.
यह पाठ लक्ष्य करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
सर्वर, बिना पिन किए गए बाहरी
MCP सर्वर को शुरू करने के बजाय, सीधे Playwright को रैप करता है।

यह इसका चलने योग्य साथी है [लैब 2](../README.md)। यह एक MCP
सर्वर शुरू करता है, जो बंडल किए गए पेज के लिए है, और एक क्लाइंट जो इसके एकमात्र केवल-पढ़ने योग्य टूल को कॉल करता है।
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

क्रेडेंशियल-रहित डिफ़ॉल्ट stdio का उपयोग करता है। यह स्पष्ट रूप से सर्वर की खोज करता है,
प्रोटोकॉल प्रिंट करता है `2026-07-28`, और शीर्षक
`MCP browser lesson` और तीन शीर्षकों वाला पेज सारांश लौटाता है। Chromium नेविगेट करता है
`https://lesson.invalid/`, लेकिन Playwright इस अनुरोध को
`lesson.html`से पूरा करता है; बाकी सभी नेटवर्क अनुरोध निरस्त कर दिए जाते हैं।

uv के लिए, सिंक करने से पहले `UV_PROJECT_ENVIRONMENT` को छोटे, समर्पित पाथ पर सेट करें
`$env:TEMP\mcp10-browser-uv` । ये कमांड चलाएँ:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

देखें
[मॉड्यूल के सेटअप और प्लेटफ़ॉर्म संबंधी नोट्स](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP का उपयोग करें

एक टर्मिनल में, इस नमूना डायरेक्टरी पर वापस जाएँ और `$python` को उस
इंटरप्रेटर पर सेट करें जो आपके बनाए हुए एनवायरनमेंट के लिए है। pip के लिए:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv के लिए, प्रोजेक्ट एनवायरनमेंट को उसी पाथ पर सेट करें जिसका आपने `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

के लिए उपयोग किया था। सर्वर शुरू करें:

```powershell
& $python .\browser_server.py http
```

दूसरे टर्मिनल में, इस नमूना डायरेक्टरी पर वापस जाएँ और `$python` को
उस इंटरप्रेटर पर सेट करें जो आपके बनाए हुए एनवायरनमेंट के लिए है। pip के लिए:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv के लिए, प्रोजेक्ट एनवायरनमेंट को उसी पाथ पर सेट करें जिसका आपने `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

के लिए उपयोग किया था। फिर किसी भी एनवायरनमेंट से क्लाइंट शुरू करें:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` एक साथ listener और Host/Origin allowlist बदलता है।
क्लाइंट URL भी अपडेट करें। सर्वर केवल loopback पर bind होता है; इस
बिना प्रमाणीकरण वाले शिक्षण सर्वर को सार्वजनिक रूप से उजागर न करें। काम पूरा होने पर Ctrl+C से इसे रोकें।

## वैकल्पिक Microsoft Foundry अनुमान

किसी मौजूदा tool-capable deployment का उपयोग करें। endpoint HTTPS
resource base URL होना चाहिए, न कि project URL या ऐसा URL जिसका अंत `/openai/v1/`.
में पहले से होता हो। क्रेडेंशियल अपने टर्मिनल या स्वीकृत secret manager में सेट करें, कभी भी सोर्स
कंट्रोल में नहीं। उदाहरण के लिए:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

इससे सशुल्क अनुमान सक्षम होता है। क्लाइंट
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
को आपके deployment नाम के साथ, asynchronous calls, बिना स्वचालित inference retries
और सीमित tool loop के साथ कॉल करता है। यह MCP Sampling या किसी अप्रचलित GitHub Models
endpoint का उपयोग नहीं करता। प्रदाता की त्रुटियों की सूचना दें, न कि अनुपलब्ध क्रेडेंशियल
या अनुपलब्ध deployment के बदले हार्डकोड किया हुआ मॉडल दें।

## जाँचें, डिबग करें और परीक्षण करें

इनका उपयोग करें [साझा Inspector निर्देशों](../../inspector/README.md) का
`browser_server.py stdio` या HTTP endpoint के साथ। कॉल करें `inspect_lesson_page`
को `{}`के साथ। Chromium अनुपलब्ध होने पर टूल त्रुटि देता है: ब्राउज़र-इंस्टॉल
कमांड चलाएँ, यह न मानें कि सिस्टम ब्राउज़र संगत है।

Python breakpoints के लिए, VS Code में इस वर्चुअल एनवायरनमेंट को चुनें और
स्क्रिप्ट को Python Debugger के ज़रिए लॉन्च करें, या चलाएँ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

डिबगर को पोर्ट 5678 से जोड़ें और क्लाइंट को अलग से कनेक्ट करें।
पहले से कॉन्फ़िगर किया हुआ Toolkit debug profile शामिल नहीं है।

सभी परीक्षणों के लिए, बनाएँ [मॉड्यूल-रूट सत्यापन एनवायरनमेंट](../../README.md#install-and-test-the-complete-module),
और फिर मॉड्यूल डायरेक्टरी से चलाएँ:

```powershell
& $python -m pytest -q tests
```

यह वास्तविक ब्राउज़र निष्पादन, आधुनिक stdio/HTTP खोज और wire
मेटाडेटा, टाइप किए गए प्रदाता टूल संदेश और अमान्य प्रदाता कॉल को कवर करता है। लाइव
Foundry अनुमान और दृश्य होस्ट के लिए अलग से इंटरैक्टिव सत्यापन आवश्यक है।

## समस्या-निवारण

- अगर ब्राउज़र टूल बताए कि Chromium अनुपलब्ध है, तो चलाएँ
  `& $python -m playwright install chromium` उसी एनवायरनमेंट में।
- अगर HTTP कनेक्ट नहीं होता है, तो पहले सर्वर शुरू करें, URL और पोर्ट जाँचें,
  और उस पोर्ट का उपयोग कर रहे किसी अन्य सर्वर को रोकें।
- अगर `server/discover` का समय समाप्त हो जाए, तो चुने गए Python संस्करण और
  एनवायरनमेंट की जाँच करें और सर्वर त्रुटियाँ देखें। समय समाप्त होने का अर्थ है कि खोज पूरी नहीं हुई;
  इसे सफल रन न मानें और चुपचाप पुराने
  प्रोटोकॉल का उपयोग न करें। अगर stdio फिर भी अनुपलब्ध हो, तो इसके बजाय स्थानीय
  [Streamable HTTP चरणों](#use-streamable-http) को आज़माएँ।
- अगर `--model` बताए कि एनवायरनमेंट वेरिएबल अनुपलब्ध हैं, तो ऊपर बताए गए तीन
  `AZURE_OPENAI_...` मान सेट करें। deployment तक पहुँच की जाँच करें और
  क्रेडेंशियल को सोर्स फ़ाइलों में रखने के बजाय प्रदाता की त्रुटि का विवरण देखें।

वापस जाएँ [लैब 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->