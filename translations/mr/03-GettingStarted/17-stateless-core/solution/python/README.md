# Python मधील स्टेटलेस कोर

हा धडा लक्ष्य करतो [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

शोध, प्रत्येक कॉलसाठी मेटाडेटा, स्पष्ट हँडल्स आणि प्रतिकृतींमधील
अधिकृतता. वाचा [धडा आणि फक्त स्थानिक वापरासाठी असलेली ओळख-संबंधी सूचना](../../README.md)
HTTP मोड चालवण्यापूर्वी.

## पूर्वतयारी आणि सेटअप

Python 3.13.17 वापरा. या डिरेक्टरीमध्ये व्हर्च्युअल एन्व्हायर्नमेंट तयार करून सक्रिय करा,
त्यानंतर अचूक आवृत्त्या इन्स्टॉल करा:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux वर सक्रिय करण्यासाठी `source .venv/bin/activate` त्याऐवजी.
आवृत्त्या MCP SDK 2.3.0, Uvicorn 0.54.0 आणि httpx2 2.17.0 आहेत.
SDK ची किमान समर्थित आवृत्ती 2.0.0 आहे; या रिपॉझिटरीचे लक्ष्य 2.3.0 आहे.

## चालवा

```powershell
python -W error client.py
```

यांचा शोध अपेक्षित आहे `2026-07-28`आणि जाणीवपूर्वक असमर्थित
आवृत्ती (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`आणि
`Documents: guide`. दोन्ही STDIO कॉल प्रतिकृतीची नोंद देतात `stdio`.

HTTP साठी, हा सर्व्हर चालू ठेवा:

```powershell
python -W error server.py --http
```

त्याच एन्व्हायर्नमेंटसह दुसऱ्या टर्मिनलमध्ये:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

निर्मिती आणि पुढे चालू ठेवण्यासाठी वेगवेगळ्या प्रतिकृती अपेक्षित आहेत, तसेच `Documents: guide`.
Ctrl+C वापरून सर्व्हर थांबवा.

गेटवे प्रतिसादाचे तुकडे त्वरित पुढे पाठवतो, त्यात सबस्क्रिप्शनच्या
पावत्यांचाही समावेश आहे. फक्त `subscriptions/listen` ला वाचनासाठी टाइमआउट नाही; सामान्य
कॉलसाठी अपस्ट्रीम टाइमआउट पाच सेकंदांचा असतो. डाउनस्ट्रीम स्ट्रीम संपल्यावर ते अपस्ट्रीम प्रतिसाद
बंद करते. पाहा [धडा 3.19](../../../19-subscriptions/README.md)
बदलांच्या घटनांसाठी आणि पुन्हा यादी मिळवण्यासाठी; या बास्केटचा कॅटलॉग बदलत नाही.
सर्व्हरची स्पष्ट आवृत्ती शिफारस केलेला प्रतिसाद-ओळख
मेटाडेटा पुरवते. ही ओळख कधीही शिकवणीतील क्रेडेन्शियलची जागा घेत नाही.

## पडताळा

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

पाच चाचण्या यशस्वी होण्याची आणि दोन साधने यादीत दिसण्याची अपेक्षा करा. चाचण्या स्वतःचे
सर्व्हर सुरू करून थांबवतात. API ची उत्पत्ती आणि पुराव्यांच्या मर्यादा [धड्यात](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->