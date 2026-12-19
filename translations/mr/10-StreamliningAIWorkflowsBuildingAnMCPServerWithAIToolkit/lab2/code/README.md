# ब्राउझर एजंटचे नमुना उदाहरण

CPython वापरा **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, आणि पर्यायी debugpy **1.8.22**.
हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
सर्व्हर थेट Playwright वापरतो; आवृत्ती निश्चित नसलेला बाह्य
MCP सर्व्हर सुरू करण्याऐवजी.

हे यासोबत चालवता येणारे उदाहरण आहे: [प्रयोगशाळा 2](../README.md). हे सुरू करते एक MCP
बंडल केलेल्या पृष्ठासाठी सर्व्हर आणि त्याच्या एकमेव केवळ-वाचन साधनाला कॉल करणारा क्लायंट.
खालील कमांड चालवण्यापूर्वी Python 3.13.17 इन्स्टॉल करा.

## इन्स्टॉल करा आणि चालवा

या डिरेक्टरीमधून PowerShell मध्ये:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

प्रमाणपत्रांची गरज नसलेला डीफॉल्ट stdio वापरतो. तो सर्व्हरचा स्पष्टपणे शोध घेतो,
प्रोटोकॉल दाखवतो `2026-07-28`, आणि शीर्षकासह पृष्ठाचा सारांश परत करतो
`MCP browser lesson` आणि तीन शीर्षके. Chromium नेव्हिगेट करते
`https://lesson.invalid/`, पण Playwright ती विनंती येथून पूर्ण करतो
`lesson.html`; इतर प्रत्येक नेटवर्क विनंती रद्द केली जाते.

uv साठी, सेट करा `UV_PROJECT_ENVIRONMENT` लहान, स्वतंत्र पाथवर
`$env:TEMP\mcp10-browser-uv` सिंक करण्यापूर्वी. या कमांड चालवा:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

पाहा
[मॉड्यूलच्या सेटअपविषयक आणि प्लॅटफॉर्मविषयक नोंदी](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP वापरा

एका टर्मिनलमध्ये, या नमुना डिरेक्टरीत परत जा आणि सेट करा `$python` तुम्ही तयार केलेल्या पर्यावरणासाठी
इंटरप्रिटर. pip साठी:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv साठी, प्रोजेक्टचे पर्यावरण तुम्ही यासाठी वापरलेल्या त्याच पाथवर सेट करा `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

सर्व्हर सुरू करा:

```powershell
& $python .\browser_server.py http
```

दुसऱ्या टर्मिनलमध्ये, या नमुना डिरेक्टरीत परत जा आणि सेट करा `$python` यासाठी
तुम्ही तयार केलेल्या पर्यावरणाचा इंटरप्रिटर. pip साठी:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv साठी, प्रोजेक्टचे पर्यावरण तुम्ही यासाठी वापरलेल्या त्याच पाथवर सेट करा `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

त्यानंतर यापैकी कोणतेही पर्यावरण वापरून क्लायंट सुरू करा:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` लिसनर आणि Host/Origin allowlist एकत्र बदलते. तसेच
क्लायंट URL अपडेट करा. सर्व्हर फक्त loopback वर bind होतो; हा
प्रमाणीकरण नसलेला शिक्षणासाठीचा सर्व्हर सार्वजनिक करू नका. काम झाल्यावर Ctrl+C ने तो थांबवा.

## पर्यायी Microsoft Foundry अनुमान

साधने वापरण्यास सक्षम असलेली विद्यमान डिप्लॉयमेंट वापरा. एंडपॉइंट हा HTTPS
रिसोर्सचा बेस URL असणे आवश्यक आहे; प्रोजेक्ट URL किंवा शेवटी आधीच `/openai/v1/`.
असलेला URL नको. क्रेडेन्शियल्स टर्मिनलमध्ये किंवा मान्यताप्राप्त सिक्रेट मॅनेजरमध्ये सेट करा; कधीही सोर्स
कोडमध्ये ठेवू नका. उदाहरणार्थ:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

यामुळे सशुल्क अनुमान सुरू होते. क्लायंट कॉल करतो
[v1 chat-completions API ला](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
तुमच्या डिप्लॉयमेंटच्या नावासह, असिंक्रोनस कॉल्ससह, स्वयंचलित अनुमान पुनःप्रयत्नांशिवाय,
आणि मर्यादित टूल लूपसह. हे MCP Sampling किंवा निवृत्त GitHub Models
एंडपॉइंट वापरत नाही. क्रेडेन्शियल्स नसणे किंवा डिप्लॉयमेंट उपलब्ध नसणे याऐवजी
हार्डकोड केलेले मॉडेल वापरू नका; प्रदात्याच्या त्रुटी कळवा.

## तपासणी, डीबग आणि चाचणी

वापरा [Inspector साठीच्या सामायिक सूचना](../../inspector/README.md) यासह
`browser_server.py stdio` किंवा HTTP एंडपॉइंट. कॉल करा `inspect_lesson_page`
यासह `{}`. Chromium नसल्यास टूल त्रुटी दाखवते: सिस्टम ब्राउझर सुसंगत आहे असे गृहीत धरण्याऐवजी ब्राउझर-इन्स्टॉल
कमांड चालवा.

Python ब्रेकपॉइंटसाठी, VS Code मध्ये हे व्हर्च्युअल एन्व्हायर्नमेंट निवडा आणि
Python Debugger द्वारे स्क्रिप्ट सुरू करा, किंवा चालवा:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

डीबगरला पोर्ट 5678 शी जोडा आणि क्लायंट स्वतंत्रपणे कनेक्ट करा.
आधीपासून कॉन्फिगर केलेले Toolkit डीबग प्रोफाइल समाविष्ट केलेले नाही.

सर्व चाचण्यांसाठी, तयार करा [मॉड्यूल-रूट पडताळणीचे पर्यावरण](../../README.md#install-and-test-the-complete-module),
त्यानंतर मॉड्यूल डिरेक्टरीमधून चालवा:

```powershell
& $python -m pytest -q tests
```

यामध्ये प्रत्यक्ष ब्राउझर चालवणे, आधुनिक stdio/HTTP शोध आणि वायर
मेटाडेटा, टाइप केलेले प्रदाता टूल संदेश आणि अवैध प्रदाता कॉल समाविष्ट आहेत. प्रत्यक्ष
Foundry अनुमान आणि दृश्य होस्टसाठी स्वतंत्र परस्परसंवादी पडताळणी आवश्यक आहे.

## समस्यानिवारण

- ब्राउझर टूलने Chromium नसल्याचे सांगितल्यास, चालवा
  `& $python -m playwright install chromium` त्याच पर्यावरणात.
- HTTP कनेक्ट होत नसल्यास, आधी सर्व्हर सुरू करा, URL आणि पोर्ट तपासा,
  आणि तो पोर्ट वापरणारा अन्य सर्व्हर थांबवा.
- जर `server/discover` टाइमआउट होत असेल, तर निवडलेली Python आवृत्ती आणि
  पर्यावरण तपासा आणि सर्व्हरच्या त्रुटी शोधा. टाइमआउट म्हणजे शोध पूर्ण
  झाला नाही; यशस्वी रन समजू नका किंवा जुन्या
  प्रोटोकॉलचा गुपचूप वापर करू नका. stdio उपलब्ध नसेल, तर स्थानिक
  [Streamable HTTP पद्धती](#use-streamable-http) वापरून पाहा.
- जर `--model` ने पर्यावरणीय व्हेरिएबल्स नसल्याचे कळवले, तर वर सांगितलेली तीन
  `AZURE_OPENAI_...` मूल्ये सेट करा. डिप्लॉयमेंटचा प्रवेश आणि
  प्रदात्याच्या त्रुटींचे तपशील तपासा; क्रेडेन्शियल्स सोर्स फाइल्समध्ये ठेवू नका.

परत जा [प्रयोगशाळा 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->