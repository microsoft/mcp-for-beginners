# Python मधील बहु-फेरी राउंड-ट्रिप इनपुट

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

परत करायला शिका `input_required`, स्थिती सुरक्षित ठेवा, वापरकर्त्याचा निर्णय मिळवा आणि
स्थितीचा तंतोतंत प्रतिध्वनी देऊन पुन्हा प्रयत्न करा. यातील
[धड्याची ओळख आणि रीप्लेच्या मर्यादा](../../README.md#protect-continuation-state).

## पूर्वतयारी आणि सेटअप

Python 3.13.17 वापरा. या निर्देशिकेत:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS वर/Linux वर, सक्रिय करण्यासाठी वापरा `source .venv/bin/activate` त्याऐवजी.
आवृत्त्या निश्चित केल्या आहेत: MCP SDK 2.3.0, Uvicorn 0.54.0 आणि httpx2 2.17.0.
SDK साठी किमान समर्थित आवृत्ती 2.0.0 आहे; या नमुन्यात रिपॉझिटरीचे अधिक नवीन लक्ष्य वापरले आहे.

## चालवा

```powershell
python -W error client.py
```

अपेक्षा ठेवा `input_required: original request has ended`. टाइप करा `brief` तेव्हा
विचारल्यावर, त्यानंतर अपेक्षा ठेवा `complete: brief note about MCP`यासह पुन्हा करा `decline`
किंवा `cancel`; कोणतीही नोंद येणार नाही अशी अपेक्षा ठेवा. क्लायंट कधीही संमती आपोआप देत नाही.

HTTP साठी, हा सर्व्हर चालू ठेवा:

```powershell
python -W error server.py --http
```

त्याच वातावरणासह दुसऱ्या टर्मिनलमध्ये:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

परस्परसंवाद तोच आहे. Ctrl+C वापरून सर्व्हर थांबवा.

## URL-मोड प्रयोगशाळा चालवा

`url_server.py` उघड करते `demo_forecast`, जी बनावट API की गोळा करते
स्वतःच्या लूपबॅक पृष्ठावर. `url_client.py` अचूक URL दाखवते आणि ते उघडण्यापूर्वी विचारते
ब्राउझर उघडते, URL स्वतः मिळवत नाही आणि मूळ कॉलचा पुन्हा प्रयत्न करते
परिणामासाठी. आधी वाचा
[धड्याचे मार्गदर्शन](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

टाइप करा `open`, पृष्ठावर साइन इन करा `local-process`, आणि
`demo-key-12345`, मग टर्मिनलमध्ये Enter दाबा. अपेक्षा ठेवा
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
टाइप करा `decline` त्याऐवजी हे पाहण्यासाठी
`error: decline: the demo service isn't connected, so no forecast was fetched`.
जोडा `--no-browser` ब्राउझर उघडण्याऐवजी URL छापण्यासाठी.

HTTP साठी, चालू ठेवा `python -W error url_server.py --http` चालू ठेवून, नंतर चालवा:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

पृष्ठावर साइन इन करा `local-alice`, हीच ओळख क्लायंट पाठवतो.

दोन्ही क्लायंट त्यांना ओळखता न येणारा `resultType` पूर्ण झाल्यासारखे न मानता नाकारतात;
पूर्ण म्हणून; पहा
[कृती करण्यापूर्वी resultType तपासा](../../README.md#check-resulttype-before-you-act).

## पडताळा

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

पाच प्रोटोकॉल चाचण्या यशस्वी झाल्याची अपेक्षा ठेवा, `Ran 27 tests` यासह `OK` URL-मोडसाठी
आणि `resultType` चाचण्यांसाठी, तसेच `preview_note` टूलसाठी. चाचण्या स्वतःचे सर्व्हर सुरू करतात आणि थांबवतात
आणि सुरू होण्यापूर्वी प्रत्येक HTTP सर्व्हरने उत्तर देण्याची वाट पाहतात.
Inspector शोधक्षमता तपासतो; SDK क्लायंट चाचण्या संपूर्ण राउंड-ट्रिप तपासतात.
पहा [API स्रोत आणि पुरावे](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->