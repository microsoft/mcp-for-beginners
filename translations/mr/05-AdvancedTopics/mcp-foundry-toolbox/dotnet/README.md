# .NET नमुना: Foundry Toolbox सह होस्ट केलेला एजंट

**ऐच्छिक – क्लाउड आवश्यक.** हा नमुना
[धडा 5.18](../README.md)या धड्याचा भाग आहे, जो विनामूल्य नवशिक्या अभ्यासक्रमाच्या बाहेर आहे.

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधने).** तुमच्याकडे Azure सदस्यता, एक
> टूलबॉक्ससह Microsoft Foundry प्रोजेक्ट आणि डिप्लॉय केलेले मॉडेल असणे आवश्यक आहे. ही
> संसाधने अस्तित्वात असताना त्यांचा खर्च होऊ शकतो. पूर्ण झाल्यावर
> [साफसफाई](#clean-up) करा.

<!-- Separate callouts. -->

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट केलेल्या एंडपॉइंटबाबतची सूचना:** हे लक्ष्य या कोर्समधील स्थानिक कोडला
आणि टूलिंगला लागू होते, होस्ट केलेल्या Foundry Toolbox एंडपॉइंटला नाही. हा नमुना
त्या एंडपॉइंटद्वारे कोणती MCP आवृत्ती वापरली जाते याची खात्री देत नाही. यातील सूचनेबद्दल वाचा
[धडा 5.18](../README.md) कोणत्याही `2026-07-28` वर्तनावर अवलंबून राहण्यापूर्वी, आणि
येथे प्रगतीचा मागोवा घ्या [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## येथे काय आहे

| प्रोजेक्ट | उद्देश |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | यावर होस्ट केलेला एजंट `http://localhost:8088`. याला टूलबॉक्समधून टूल्स मिळतात, ज्यामध्ये `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | एजंटला प्रश्न पाठवतो आणि मंजुरी आवश्यक असलेले कोणतेही टूल चालण्यापूर्वी तुम्हाला विचारतो. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | मंजुरीची तपासणी. पॅकेज अवलंबित्वे नाहीत, त्यामुळे चाचणी करणे सोपे आहे. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | मंजुरीच्या तपासणीच्या ऑफलाइन स्मोक चाचण्या. Azure ची गरज नाही. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | तुमच्या सेटिंग्जसाठीचा साचा. त्याची प्रत येथे करा `.env`; कधीही कमिट करू नका `.env`. |

`HostedAgent` वापरते `Microsoft.Agents.AI.Foundry` आणि
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, जी पूर्व-प्रकाशन पॅकेजेस आहेत
पूर्व-प्रकाशन पॅकेजेस आहेत.

## पूर्वअटी

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure सदस्यता, Foundry प्रोजेक्ट, डिप्लॉय केलेले चॅट मॉडेल आणि एक
  टूलबॉक्स. मंजुरीचे प्रात्यक्षिक दाखवण्यासाठी, टूलबॉक्समधील एका टूलला असे चिन्हांकित करा
  `require_approval=always`. पहा
  [टूलबॉक्स एंडपॉइंट मिळवा](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- द [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  याद्वारे साइन इन केलेले `az login`, आणि प्रोजेक्टचा प्रवेश असलेले.

## सेटअप

हे आदेश या `dotnet` फोल्डरमधून चालवा:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

संपादित करा `.env` आणि हे सेट करा:

- `FOUNDRY_PROJECT_ENDPOINT`: तुमचा प्रोजेक्ट एंडपॉइंट,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: तुमच्या मॉडेल डिप्लॉयमेंटचे नाव.
- `TOOLBOX_NAME`: तुमच्या टूलबॉक्सचे नाव.

यांपैकी काहीही नसल्यास एजंट त्रुटीसह थांबतो. `AddFoundryToolboxes`
टूलबॉक्सच्या ग्राहक एंडपॉइंटशी जोडतो, त्यामुळे हा नमुना नेहमी
टूलबॉक्सची डीफॉल्ट आवृत्ती वापरतो. नवीन आवृत्ती वापरण्यासाठी तिचे प्रमोशन करा; पहा
[टूलबॉक्सची आवृत्ती निश्चित करा](../README.md#pin-a-toolbox-version).

## ऑफलाइन चाचण्या चालवा

```bash
dotnet run --project tests
```

रन प्रत्येक तपासणीसाठी `PASS` दाखवतो आणि कोणतीही तपासणी अयशस्वी झाल्यास शून्येतर कोडसह बाहेर पडतो.
तपासणी अयशस्वी होते.

## एजंट आणि कॉलर चालवा

1. एका टर्मिनलमध्ये होस्ट केलेला एजंट सुरू करा:

   ```bash
   dotnet run --project HostedAgent
   ```

2. दुसऱ्या टर्मिनलमध्ये, तुमच्या मंजुरीची गरज असलेला प्रश्न विचारा:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. मंजुरी आवश्यक असलेले टूल वापरण्याची एजंटला गरज पडल्यास, कॉलर टूलचे
   नाव आणि युक्तिवाद दाखवतो आणि विचारतो `Approve this MCP tool call? (y/N):`. टाइप करा `n`
   (किंवा Enter दाबा) आणि टूल चालत नाही याची खात्री करा. कॉलर
   पुन्हा चालवा आणि टाइप करा `y` ते चालवण्यासाठी.

तुम्ही इनपुट कॉलरकडे रीडायरेक्ट केल्यास, तो न विचारता मंजुरीच्या प्रत्येक विनंतीला नकार देतो.
कॉलर कधीही `"store": false`पाठवत नाही, कारण होस्टला
तुमचे उत्तर त्याच्या विनंतीशी जुळवण्यासाठी साठवलेली स्थिती आवश्यक असते. पहा
[मंजुरी देणे हे तुमच्या कोडचे काम आहे](../README.md#approval-is-your-codes-job).

## साफसफाई

1. Ctrl+C दाबून एजंट थांबवा आणि हटवा `.env`.
2. टूलबॉक्स आणि तुम्ही तयार केलेली इतर संसाधने हटवा. पूर्ण झाल्यावर
   [पूर्ण झाल्यावर साफसफाई करा](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->