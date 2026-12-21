# Python नमुना: Foundry Toolbox असलेला होस्ट केलेला एजंट

**पर्यायी – क्लाउड आवश्यक.** हा नमुना याचा भाग आहे
[धडा 5.18](../README.md), जो मोफत नवशिक्या अभ्यासक्रमाच्या बाहेर आहे.

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधने).** तुमच्याकडे Azure सदस्यता,
> टूलबॉक्स असलेला Microsoft Foundry प्रोजेक्ट आणि तैनात केलेले मॉडेल असणे आवश्यक आहे. ही
> संसाधने अस्तित्वात असताना त्यांचा खर्च होऊ शकतो. पूर्ण झाल्यावर
> [स्वच्छता करा](#clean-up) .

<!-- Separate callouts. -->

> हा धडा याला लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट केलेल्या एंडपॉइंटबद्दलची सूचना:** हे लक्ष्य या अभ्यासक्रमातील स्थानिक कोडला
आणि टूलिंगला लागू होते; होस्ट केलेल्या Foundry Toolbox एंडपॉइंटला नाही. हा नमुना
तो एंडपॉइंट MCP ची कोणती आवृत्ती वापरतो हे प्रमाणित करत नाही. यावर अवलंबून राहण्यापूर्वी
[धडा 5.18](../README.md) कोणत्याही `2026-07-28` वर्तनावर अवलंबून राहा, आणि
यामध्ये प्रगती नोंदवा [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## यामध्ये काय आहे

| फाइल | उद्देश |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | यावर होस्ट केलेला एजंट `http://localhost:8088`. त्याची साधने असलेल्या टूलबॉक्समधून मिळतात `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | एजंटला प्रश्न पाठवतो आणि मंजुरी आवश्यक असलेले कोणतेही साधन चालण्यापूर्वी तुम्हाला विचारतो. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | मंजुरीची तपासणी: फक्त मानक लायब्ररी, त्यामुळे चाचणी करणे सोपे. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | मंजुरी तपासणीच्या ऑफलाइन चाचण्या. Azure आवश्यक नाही. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | तुमच्या सेटिंग्जसाठीचा टेम्पलेट. याची प्रत येथे करा `.env`; हे कधीही कमिट करू नका `.env`. |

## पूर्वअटी

- Python 3.13 किंवा त्यानंतरची आवृत्ती.
- Azure सदस्यता, Foundry प्रोजेक्ट, तैनात केलेले चॅट मॉडेल आणि
  टूलबॉक्स. मंजुरीच्या प्रात्यक्षिकासाठी, टूलबॉक्समधील एका साधनाला असे चिन्हांकित करा
  `require_approval=always`. पहा
  [टूलबॉक्स एंडपॉइंट मिळवा](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- हा [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  यामध्ये साइन इन केलेला `az login`, आणि प्रोजेक्टचा प्रवेश असलेला.

## सेटअप

या कमांड्स या `python` फोल्डरमधून चालवा:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

संपादित करा `.env` आणि खालील सेट करा:

- `FOUNDRY_PROJECT_ENDPOINT`: तुमचा प्रोजेक्ट एंडपॉइंट,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: तुमच्या मॉडेल डिप्लॉयमेंटचे नाव.
- `TOOLBOX_NAME`: तुमच्या टूलबॉक्सचे नाव. एजंट टूलबॉक्सची डीफॉल्ट
  आवृत्ती वापरतो.
- पर्यायी `TOOLBOX_ENDPOINT`: आवृत्ती असलेल्या एंडपॉइंटवर सेट करा
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) एखादी आवृत्ती निश्चित करण्यासाठी
  आवृत्ती. याला प्राधान्य दिले जाते `TOOLBOX_NAME`.

## ऑफलाइन चाचण्या चालवा

या चाचण्या Azure शिवाय मंजुरीचे नियम तपासतात:

```bash
python -m pytest -q
```

## एजंट आणि कॉलर चालवा

1. एका टर्मिनलमध्ये होस्ट केलेला एजंट सुरू करा:

   ```bash
   python main.py
   ```

2. दुसऱ्या टर्मिनलमध्ये (तेच व्हर्च्युअल एन्व्हायर्नमेंट सक्रिय असताना), असा
   तुमच्या मंजुरी साधनाची गरज असलेला प्रश्न विचारा:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. एजंटला मंजुरी आवश्यक असलेले साधन वापरायचे असेल, तेव्हा कॉलर साधनाचे
   नाव आणि आर्ग्युमेंट्स दाखवतो आणि विचारतो `Approve this MCP tool call? (y/N):`. टाइप करा `n`
   (किंवा Enter दाबा) आणि साधन चालत नाही याची खात्री करा. कॉलर
   पुन्हा चालवा आणि टाइप करा `y` ते चालवण्यासाठी.

तुम्ही कॉलरला इनपुट पाइपद्वारे दिले किंवा टर्मिनलशिवाय चालवले, तर तो प्रत्येक
मंजुरी विनंती न विचारता नाकारतो. कॉलर कधीही पाठवत नाही `"store": false`,
कारण होस्टला तुमच्या उत्तराची त्याच्या विनंतीशी जुळवणी करण्यासाठी साठवलेली स्थिती आवश्यक असते. पहा
[मंजुरी देणे ही तुमच्या कोडची जबाबदारी आहे](../README.md#approval-is-your-codes-job).

## स्वच्छता करा

1. Ctrl+C वापरून एजंट थांबवा, हटवा `.env`, आणि
   गरज नसल्यास निष्क्रिय करा आणि हटवा `.venv` .
2. टूलबॉक्स आणि तुम्ही तयार केलेली इतर संसाधने हटवा. पूर्ण झाल्यावर
   [स्वच्छता करा](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->