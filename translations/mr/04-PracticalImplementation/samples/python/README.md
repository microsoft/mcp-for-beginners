# Python सर्व्हर आणि क्लायंटचा व्यावहारिक अभ्यास

हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

वापरा CPython `3.13.17`, अधिकृत `mcp` SDK `2.3.0`, आणि pytest `9.2.0`.
हा एक पर्याय आहे [व्यावहारिक अंमलबजावणीच्या धड्यातील](../../README.md):
सेटअप आणि डाउनलोड वगळून, या धड्यासाठी ६०–१२० मिनिटे राखून ठेवा. तुम्हाला
Python चालवण्याची सवय असावी आणि tools व resources समजत असावेत.
तुम्ही क्लायंट चालवाल, tool call चा मागोवा घ्याल आणि prompt व
मॉडेलच्या प्रतिसादातील फरक ओळखाल.
SDK ही MCP ॲप्लिकेशन तयार करण्यासाठीची लायब्ररी आहे. Resource template
resource पत्त्यांच्या एका समूहाचे वर्णन करतो, उदाहरणार्थ `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) ही वैशिष्ट्ये उपलब्ध करून देतो:

| प्रकार | नाव किंवा URI | उद्देश |
| --- | --- | --- |
| Tool | `completion` | याकडून अनुकरण केलेला प्रतिसाद परत करा `demo-model` |
| Tool | `add` | दोन पूर्णांकांची बेरीज करा |
| Resource | `models://` | स्थानिक प्रात्यक्षिक मॉडेलचे वर्णन करा |
| Resource template | `greeting://{name}` | वैयक्तिकृत अभिवादन परत करा |
| Prompt | `review_code` | कोड पुनरावलोकनासाठी prompt तयार करा |

कोणत्याही मॉडेल प्रदात्याशी संपर्क साधला जात नाही. Temperature आणि token पॅरामीटर्स ही
केवळ उदाहरणादाखलची इनपुट्स आहेत; ती प्रत्यक्ष मॉडेल निर्मिती किंवा वापराचा पुरावा नाहीत.
Tokens म्हणजे मॉडेलद्वारे वापरले जाणारे मजकुराचे तुकडे; temperature सहसा
मॉडेलचे प्रतिसाद किती विविध असतील यावर प्रभाव टाकते. या दोन्ही सेटिंग्जमुळे हे सिम्युलेशन बदलत नाही.

## इन्स्टॉल करा आणि चालवा

या डिरेक्टरीतून, लक्ष्य Python इंटरप्रिटर वापरून:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) स्वतःची सर्व्हर उपप्रक्रिया सुरू करतो आणि बंद करतो; त्यासाठी
तोच Python इंटरप्रिटर वापरला जातो. दुसऱ्या टर्मिनलमध्ये आणखी एक सर्व्हर सुरू करू नका.
तो शोधलेली आवृत्ती, tool नावे, बेरीज आणि `12`,
अनुकरण केलेली completion, मॉडेलचे वर्णन, अभिवादन आणि पुनरावलोकन prompt असलेला JSON छापतो.
उदाहरणार्थ, शोधा `"sum": "12"` आणि `"greeting": "Hello, MCP Explorer!"`.

सक्रियकरण अवरोधित असल्यास, चालवा
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
त्यानंतर `.\.venv\Scripts\python.exe client.py` सक्रिय न करता. तोच
इंटरप्रिटर खालील चाचण्यांसाठी वापरा. Import अयशस्वी झाल्यास, क्लायंट चालवणाऱ्या इंटरप्रिटरसाठी
इन्स्टॉलेशन यशस्वी झाले आहे का ते तपासा.

**Windows मर्यादा:** Python वापरून चाचणी करताना discovery ची वेळ संपली
`3.13.14` आणि `mcp` `2.3.0`SDK पुढे पाठवत नाही
सर्व्हर उपप्रक्रियेकडे. वरील सेटिंग क्लायंटला unbuffered चालवते, पण `PYTHONUNBUFFERED` त्या प्रक्रियेला unbuffered चालवण्यासाठी
यामध्ये स्पष्टपणे कॉन्फिगर करा `env={"PYTHONUNBUFFERED": "1"}` किंवा
`StdioServerParameters` जोडा `-u` सर्व्हर स्क्रिप्टच्या आधी त्याच्या Python आर्ग्युमेंट्समध्ये. यापैकी कोणताही बदल pagination timeout साठी खात्रीशीर उपाय नाही.
या pagination timeout साठी यापैकी कोणताही बदल खात्रीशीर उपाय नाही.

दुसऱ्या stdio क्लायंटला सर्व्हर सुरू करू देण्यासाठी, कॉन्फिगर करा `python server.py`.
तो आदेश थेट सुरू केल्यास, standard
इनपुट/आउटपुट ((stdio) वरील MCP संदेशांची प्रतीक्षा केली जाते. सर्व्हरचे लॉग standard error)वर पाठवले जातात ((stderr)), कधीही
standard output ((stdout))वर नाही; त्यातून protocol संदेश वाहून नेले जातात. या नमुन्यात remote listener
किंवा OAuth नाही. OAuth ही सेवांमध्ये प्रवेश देण्यासाठीची
एक चौकट आहे.

## सध्याच्या protocol मधील discovery समजून घ्या

Discovery मुळे क्लायंटला सर्व्हर कोणत्या गोष्टी समर्थित करतो हे कळते. क्लायंट निवडतो
`mode="2026-07-28"` आवृत्ती, त्यामुळे तो शांतपणे जुनी
आवृत्ती वापरू शकत नाही. SDK मध्ये `2.3.0`आवृत्ती निवडल्यावर स्थानिक discovery
निकालही आधीच भरला जातो. केवळ `session.discover()` कॉल केल्यास, सर्व्हरला न विचारता तो जतन केलेला निकाल परत मिळू शकतो.
प्रत्यक्ष सर्व्हर तपासण्यासाठी क्लायंट पाठवतो
`session.send_discover`प्रतिसादाची पडताळणी करतो, उपलब्ध करून दिलेली आवृत्ती तपासतो,
आणि मग तो प्रतिसाद वापरतो.

त्यानंतरच्या विनंत्यांमध्ये त्यांची protocol आवृत्ती आणि क्लायंटचा metadata असतो;
म्हणजे क्लायंटची ओळख सांगणारी माहिती. या आधुनिक प्रक्रियेत `initialize` /
`notifications/initialized` exchange होत नाही.

## चाचण्या चालवा

```powershell
python -m pytest -q tests
```

या पाच तपासण्या प्रत्यक्ष SDK सर्व्हर सुरू करतात, प्रत्येक वैशिष्ट्याची चाचणी घेतात,
असमर्थित मॉडेल आणि चुकीचे आर्ग्युमेंट्स नाकारतात, दस्तऐवजीकरण केलेले दोन्ही क्लायंट चालवतात,
आणि raw stdio निकालाचा metadata तसेच असमर्थित आवृत्तीच्या त्रुटी तपासतात.
या चाचणी संचात
[pagination सर्व्हर आणि क्लायंटची](../../pagination/README.md)तसेच सर्व
पृष्ठे, कालबाह्य आणि अवैध cursors, तसेच न सापडणारी resources यांचीही चाचणी होते.

## सर्व्हरची तपासणी करा

पुढील [Inspector CLI सेटअप](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

virtual environment सक्रिय ठेवा, जेणेकरून Inspector तोच इंटरप्रिटर
आणि इन्स्टॉल केलेला SDK सुरू करेल.

## तपासा आणि पुढे जा

शोधा `add` यामध्ये [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) आणि त्याचा कॉल [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
का `review_code` स्वतः कोड पुनरावलोकन नाही? तो prompt परत करतो; तो
मॉडेलला कॉल करत नाही.

क्लायंट सर्व्हरचा शोध घेतो आणि त्याची tools, resources आणि prompt वापरतो.
completion प्रतिसाद अनुकरण केलेला असतो; तो मॉडेलने तयार केलेला नसतो. परत
या [धड्याच्या सरावाकडे](../../README.md#exercise) किंवा वापरून पाहा
[पृष्ठांकन](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->