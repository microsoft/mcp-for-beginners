# हवामान MCP सर्व्हर

टाइप केलेली साधने, संसाधने आणि प्रॉम्प्ट जाणून घ्या.
हा धडा लक्ष्यित करतो [MCP तपशील 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython वापरा **3.13.17**, MCP SDK **2.3.0**, पर्यायी debugpy **1.8.22**,
आणि पर्यायी Inspector **2.18.0**. हवामान डेटा हा निश्चित fixture आहे,
प्रत्यक्ष अंदाज नाही; बाह्य हवामान खात्याची गरज नाही.

हे यासोबत चालवता येणारे पूरक साधन आहे [प्रयोगशाळा 3](../../README.md). एक साधन
हवामानाचा शोध घेते, एक resource fixture स्पष्ट करते, आणि एक prompt
मॉडेलसाठी पुन्हा वापरता येणारी विनंती पुरवतो.

## इन्स्टॉल करा आणि चालवा

या डिरेक्टरीतून PowerShell मध्ये:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

सर्व्हर चालू ठेवा. त्याचा endpoint आहे `http://127.0.0.1:3001/mcp`.
त्याऐवजी stdio वापरण्यासाठी, चालवा `& $python .\src\__init__.py stdio` MCP
क्लायंटद्वारे; stdout फक्त प्रोटोकॉल संदेशांसाठी राखीव आहे. पूर्ण झाल्यावर HTTP सर्व्हर थांबवण्यासाठी
Ctrl+C दाबा.

uv साठी, सेट करा `UV_PROJECT_ENVIRONMENT` उदाहरणार्थ, खास यासाठीचा छोटा path
`$env:TEMP\mcp10-weather-uv`कमिट केलेले transitive resolution वापरण्यासाठी, चालवा
`uv sync --frozen --extra dev
--python 3.13.17`, त्यानंतर `uv run --frozen python src/__init__.py http`.
पाहा [मॉड्यूलच्या सेटअप आणि प्लॅटफॉर्मविषयक नोंदी](../../../README.md#install-and-test-the-complete-module).

## सर्व क्षमता वापरून पाहा

अनुसरण करा [सामायिक Inspector सेटअपचे](../../../inspector/README.md) ऐवजी
जुना Inspector 2.0 dependency bundle इन्स्टॉल करणे. हे ऐच्छिक आहे आणि
सर्व्हरच्या रनटाइम dependencies चा भाग नाही.

| क्रिया | इनपुट | अपेक्षित परिणाम |
| --- | --- | --- |
| `server/discover` | कोणतेही arguments नाहीत | यात समाविष्ट आहे `2026-07-28` आणि सर्व्हरची ओळख |
| `tools/list` | कोणतेही arguments नाहीत | `get_weather` इनपुट आणि आउटपुट schemas सह |
| `tools/call` | `get_weather`, सिएटल | `temperature_c: 21`, `condition: Sunny`, आणि कृत्रिम डेटा स्रोत |
| `resources/read` | `weather://guide` | fixture डेटा स्पष्ट करते |
| `prompts/get` | `weather_report`, सिएटल | कृत्रिम डेटाविषयीची सूचना |

वाचण्यापूर्वी संसाधने आणि प्रॉम्प्टची यादी करा. रिकाम्या locations मुळे
tool result मिळतो, ज्यामध्ये `isError: true`असते; गहाळ संसाधनांसाठी JSON-RPC error वापरला जातो
`-32602`. SDK आवश्यक `resultType`, ओळख मेटाडेटा आणि
सानुकूल प्रोटोकॉल serialization शिवाय cache hints पुरवते.

Agent Builder साठी, स्थानिक Streamable HTTP endpoint स्वतः जोडा आणि
तुमच्यासाठी उपलब्ध असलेले deployment निवडा. कोणतेही `.aitk` configuration किंवा स्वयंचलित
connection दिलेले नाही. क्लाउडवर होस्ट केलेला agent तुमच्या loopback सर्व्हरपर्यंत पोहोचू शकत नाही.

## डीबग करा आणि चाचणी घ्या

सध्याचा listener थांबवा, VS Code मध्ये हे environment निवडा आणि सुरू करा:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Python Debugger ला जोडण्यासाठी `127.0.0.1:5678`, मध्ये breakpoint सेट करा `get_weather`,
आणि Inspector स्वतंत्रपणे जोडा. आधीपासून कॉन्फिगर केलेला compound launch
profile नाही. स्वयंचलित पडताळणीसाठी, इन्स्टॉल करा
[मॉड्यूल-रूट चाचणी environment](../../../README.md#install-and-test-the-complete-module),
आणि नंतर मॉड्यूल डिरेक्टरीतून चालवा:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

चाचण्यांमध्ये खऱ्या SDK द्वारे हवामान साधन, resource आणि prompt तपासले जातात.
दृश्य डीबगिंग आणि Agent Builder connections साठी परस्परसंवादी तपासणी आवश्यक आहे.

## HTTP सुरक्षितपणे कॉन्फिगर करा

सेट करा `PORT` दुसरा port निवडण्यासाठी सुरू करण्यापूर्वी, आणि client URL अपडेट करा.
सर्व्हर फक्त संबंधित loopback Host स्वीकारतो/Origin. त्यात
authentication नाही: ते tunnel द्वारे प्रकाशित करू नका किंवा सार्वजनिकरीत्या bind करू नका.
उत्पादनासाठी authorization, TLS, isolation आणि प्रति-वापरकर्ता परवानग्यांसाठी, पाहा
ही [deployment ची मर्यादा](../../../README.md#connect-and-deploy-safely).

## समस्यानिवारण

- port 3001 वापरात असल्यामुळे listener सुरू होत नसेल, तर दुसरा
  सर्व्हर थांबवा किंवा सेट करा `PORT` आणि तुमचा client URL अपडेट करा.
- Inspector कनेक्ट होत नसेल, तर सर्व्हर चालू आहे आणि तुम्ही
  loopback URL साठी HTTP किंवा Python command साठी stdio निवडले आहे का ते तपासा.
- एखादे साधन अवैध location दाखवत असल्यास, जास्तीत जास्त
  120 अक्षरांची, रिकामी नसलेली string द्या. गहाळ resource ही प्रोटोकॉल त्रुटी आहे, हवामान डेटा नाही.

परत जा [प्रयोगशाळा 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->