# .NET सह स्टेटलेस कोर

हा धडा यासाठी आहे [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

प्रत्यक्ष शोध, प्रत्येक विनंतीसाठी मेटाडेटा, स्पष्ट हँडल्स आणि प्रतिकृतींमधील
अधिकृतता शिका. HTTP मोड चालवण्यापूर्वी [धडा आणि केवळ स्थानिक वापरासाठी असलेल्या ओळखीबद्दलची सूचना](../../README.md)
वाचा.

## पूर्वतयारी आणि सेटअप

मानक लायब्ररीतील चाचणी रनरसाठी .NET SDK 10.0.404 आणि Python 3.13.17 वापरा.
या निर्देशिकेत:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` आणि `ModelContextProtocol.AspNetCore` यांची आवृत्ती निश्चित केली आहे
2.4.1, लक्ष्यित `net10.0`. SDK साठीची किमान समर्थित आवृत्ती 2.0.0 आहे; या नमुन्यात
रिपॉझिटरीचे अधिक नवीन लक्ष्य वापरले आहे. संकलन करताना इशाऱ्यांना त्रुटी मानले जाते.

## चालवा

```powershell
dotnet run --no-build -- --client
```

अपेक्षित परिणाम: `Discovered 2026-07-28`, दोन्ही टूलची नावे आणि पुढील गोष्ट असलेला परिणाम `guide`.
क्लायंट आवृत्ती निश्चित करतो आणि जुन्या पर्यायाचा आधार न घेता प्रत्यक्ष शोध करतो.

HTTP साठी, हा सर्व्हर चालू ठेवा:

```powershell
dotnet run --no-build -- --http
```

दुसऱ्या टर्मिनलमध्ये:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

पुढील गोष्ट असलेला JSON परिणाम अपेक्षित आहे `guide`. निर्मिती आणि
पुढे चालू ठेवण्यासाठी वेगवेगळ्या प्रतिकृती वापरल्या जातात याची चाचण्या खात्री करतात. Ctrl+C दाबून सर्व्हर थांबवा.

## पडताळा

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

पाच चाचण्या यशस्वी झालेल्या आणि दोन टूलची नावे सूचीबद्ध केलेली अपेक्षित आहेत. चाचण्या त्यांचे स्वतःचे सर्व्हर सुरू करून थांबवतात. API चा उगम आणि पुराव्यांच्या मर्यादा
यात दिल्या आहेत [धडा](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->