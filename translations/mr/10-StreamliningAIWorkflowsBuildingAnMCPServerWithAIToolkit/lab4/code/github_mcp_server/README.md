# GitHub वर्कफ्लो MCP सर्व्हर

Git क्लोनिंग आणि एडिटर सुरू करण्यासाठी स्पष्ट अधिकृतता कशी द्यावी ते शिका.
हा धडा लक्ष्यित आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython वापरा **3.13.17**, MCP SDK **2.3.0**, पर्यायी debugpy **1.8.22**,
आणि पर्यायी Inspector **2.18.0**. ही स्थानिक शिकवणीची साधने
प्रमाणीकृत उत्पादन सेवा नाहीत.

ही चालवता येणारी पूरक सामग्री आहे [Lab 4](../../README.md). सर्व्हर उघड करतो
दोन साधने, पण ऑपरेटरने त्यांच्या दुष्परिणामांना स्पष्टपणे अधिकृत केले पाहिजे.
अनुमतिसूची म्हणजे ऑपरेटरने परवानगी दिलेल्या repository URL चा संच.

## स्थापित करा आणि चालवा

या निर्देशिकेतून PowerShell मध्ये:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

एंडपॉइंट आहे `http://127.0.0.1:3001/mcp`. stdio क्लायंटसाठी, तोच
इंटरप्रिटर वापरा `src\__init__.py stdio`. दोन्ही साधने लगेच सूचीबद्ध होतात,
परंतु ऑपरेटरने परवानग्या कॉन्फिगर करेपर्यंत दुष्परिणाम नाकारले जातात.
काम झाल्यावर HTTP सर्व्हर Ctrl+C ने थांबवा.

uv साठी, सेट करा `UV_PROJECT_ENVIRONMENT` उदा. एखाद्या लहान, स्वतंत्र पथावर
`$env:TEMP\mcp10-github-uv`. कमिट केलेले transitive resolution मिळवण्यासाठी, चालवा
`uv sync --frozen --extra dev
--python 3.13.17`, त्यानंतर `uv run --frozen python src/__init__.py http`.
पाहा [मॉड्यूलमधील सेटअप आणि प्लॅटफॉर्मविषयक टिपा](../../../README.md#install-and-test-the-complete-module).

## विशिष्ट वर्कफ्लोला अधिकृतता द्या

त्याच्या वातावरणात बदल करण्यापूर्वी listener थांबवा. तुमच्या स्वतःच्या टर्मिनलमध्ये,
अभ्यासक्रमाच्या checkout व्यतिरिक्त अस्तित्वात असलेले स्वतंत्र workspace निवडा.
तुम्हाला वाचण्याची अधिकृतता असलेले HTTPS GitHub repository वापरा:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

स्वतः आधी तयार करा `C:\mcp-workshop` ; सर्व्हर workspace निवडणार नाही
तुमच्यासाठी. macOS/Linux वर,
शेल wrapper ऐवजी VS Code executable चा मूळ, absolute path वापरा. Insiders वापरते `MCP_VSCODE_INSIDERS_EXE` आणि
`use_insiders: true` tool argument.

| साधन | आर्ग्युमेंट्स | यशस्वी संरचित परिणाम |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | फोल्डर आणि URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | फोल्डर आणि एडिटर |

क्लोनिंगसाठी अनुमतिसूचीतील अचूक URL आणि नवीन relative target folder वापरा.
एडिटर सुरू करण्यासाठी आधीपासून अस्तित्वात असलेला relative folder आणि ऐच्छिक `use_insiders`.
एकापेक्षा अधिक मंजूर repository URL स्वल्पविरामाने विभक्त करून देता येतात. वाइल्डकार्ड,
URL मधील credentials, स्थानिक Git URL किंवा मनमानी hosts स्वीकारले जात नाहीत.
Submodule चे पुनरावर्ती क्लोनिंग होत नाही. फोल्डरचे आर्ग्युमेंट काटेकोरपणे
workspace च्या आतच असले पाहिजेत. अविश्वसनीय स्थानिक वापरकर्त्यांना त्या
workspace मध्ये लेखन-अधिकार देऊ नका: समांतर फाइलसिस्टम बदलांपासून पथ तपासण्या sandbox देत नाहीत.

प्रथम शोध आणि नकाराची वर्तणूक तपासा
[सामायिक Inspector सूचनांसह](../../../inspector/README.md). प्रत्यक्ष क्लोनसाठी
ऑपरेटरची मंजुरी आणि नेटवर्क प्रवेश आवश्यक आहे. एडिटर
सुरू झाल्याची पुष्टी देणारा tool result म्हणजे त्याचा GUI दिसला किंवा प्रकल्प विश्वासार्ह आहे याचा पुरावा नाही.
क्लोन केलेल्या कोडचे पुनरावलोकन करा आणि extensions सक्षम करण्यापूर्वी VS Code Workspace Trust वापरा,
tasks किंवा प्रकल्पाच्या scripts.

## डीबग करा आणि चाचणी करा

listener थांबवा आणि debugpy अंतर्गत सुरू करा:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Code मध्ये, वातावरण निवडा आणि पोर्ट 5678 शी Python Debugger जोडून घ्या.
MCP क्लायंट स्वतंत्रपणे कनेक्ट करा; Toolkit साठी कोणतेही स्वयंचलित launch profile उपलब्ध नाही.

बाह्य GitHub किंवा डेस्कटॉप कृती न करता साधनांची चाचणी घेण्यासाठी, वापरा
[मॉड्यूल-रूट validation environment](../../../README.md#install-and-test-the-complete-module).
मॉड्यूल निर्देशिकेतून:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

चाचण्यांमध्ये तात्पुरते Git repository, नोंदवलेली editor प्रक्रिया आणि प्रत्यक्ष MCP
tool dispatch वापरले जातात. त्या GitHub वरून क्लोन करत नाहीत, अभ्यासक्रमाच्या checkout मध्ये बदल करत नाहीत,
किंवा प्रत्यक्ष editor सुरू करत नाहीत.

## डिप्लॉयमेंटची मर्यादा

HTTP loopback वर, अचूक Host/Origin अनुमतिसूचीसह bind होते. बदल करण्यासाठी सेट करा `PORT` आणि
सर्व क्लायंट URL अद्ययावत करा. विनाप्रमाणीकरण listener सार्वजनिक करू नका.
डेस्कटॉप अनुप्रयोगांसाठी stdio ला प्राधान्य द्या. उत्पादनातील वापरासाठी आवश्यक आहेत
[अधिकृतता आणि विलगीकरण नियंत्रणे](../../../README.md#connect-and-deploy-safely)
मॉड्यूलच्या आढाव्यात वर्णन केलेली.

## समस्यानिवारण

- क्लोनिंग नाकारले गेल्यास, URL मधील नोंद जुळते का ते तपासा
  `MCP_ALLOWED_REPOSITORIES`, आणि `MCP_WORKSPACE` अस्तित्वात आहे का तेही तपासा. वातावरणातील चल बदलल्यानंतर
  सर्व्हर पुन्हा सुरू करा.
- लक्ष्य आधीपासून अस्तित्वात असल्यास, दुसरा relative folder निवडा. एखाद्या
  वेळमर्यादा संपल्यानंतर, पुन्हा प्रयत्न करण्यापूर्वी अर्धवट तयार झालेले लक्ष्य तपासा.
- एडिटर सुरू करण्यास नकार दिल्यास, तुमची मंजुरी, `MCP_ALLOW_EDITOR`,
  मूळ executable path आणि अस्तित्वात असलेला फोल्डर यांची खात्री करा. सुरू करण्याचा प्रयत्न
  म्हणजे एडिटरची विंडो उघडली याचा पुरावा नाही.
- पोर्ट 3001 व्यस्त असल्यास, दुसरा listener थांबवा किंवा सेट करा `PORT` आणि
  क्लायंट URL अद्ययावत करा.

परत जा [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->