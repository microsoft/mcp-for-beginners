# .NET सह बहु-फेरी इनपुट

हा धडा लक्ष्य करतो [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

शिका `InputRequiredException`, कालमर्यादित संरक्षित स्थिती आणि SDK
वास्तविक वापरकर्ता निर्णय विचारणारा elicitation हँडलर. वाचा
[ओळख आणि पुनर्प्रसारणाच्या सीमा](../../README.md#protect-continuation-state).

## पूर्वतयारी आणि सेटअप

मानक लायब्ररी चाचणी रनरसाठी .NET SDK 10.0.404 आणि Python 3.13.17 वापरा.
या निर्देशिकेत:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` आणि `ModelContextProtocol.AspNetCore` यांची आवृत्ती निश्चित केली आहे
2.4.1, लक्ष्यित `net10.0`. SDK समर्थनाची किमान आवृत्ती 2.0.0 आहे; या नमुन्यात
अधिक नवीन रेपॉझिटरी लक्ष्य वापरले आहे. संकलनादरम्यान इशाऱ्यांना त्रुटी मानले जाते.

## चालवा

```powershell
dotnet run --no-build -- --client
```

अपेक्षा करा `input_required: original request has ended`. टाइप करा `brief` यावेळी
सूचित केल्यावर, आणि नंतर अपेक्षा करा `complete: brief note about MCP`. यासह पुन्हा करा `decline`
किंवा `cancel`; कोणतीही नोंद अपेक्षित नाही. SDK स्थिती परत पाठवतो आणि फक्त
हँडलर वापरकर्त्याचा निर्णय परत केल्यानंतरच पुन्हा प्रयत्न करतो.

HTTP साठी, हा सर्व्हर चालू ठेवा:

```powershell
dotnet run --no-build -- --http
```

दुसऱ्या टर्मिनलमध्ये:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

संवाद तोच असतो. Ctrl+C वापरून सर्व्हर थांबवा.

## पडताळा

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

पाच चाचण्या यशस्वी झाल्याची आणि `preview_note` टूलची अपेक्षा करा. चाचण्या स्वतःचे सर्व्हर सुरू करतात आणि थांबवतात.
त्यांचे स्वतःचे सर्व्हर. Inspector शोध तपासतो; SDK क्लायंट चाचण्या
संपूर्ण फेरीची चाचणी करतात. पहा [API स्रोत आणि पुरावे](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->