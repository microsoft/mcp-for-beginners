# Python उदाहरण: Foundry Toolbox के साथ होस्ट किया गया एजेंट

**वैकल्पिक – क्लाउड आवश्यक.** यह नमूना इसका हिस्सा है
[पाठ 5.18](../README.md), जो निःशुल्क शुरुआती पाठ्यक्रम का हिस्सा नहीं है।

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure सदस्यता, एक
> टूलबॉक्स वाला Microsoft Foundry प्रोजेक्ट और एक परिनियोजित मॉडल चाहिए। ये
> संसाधन मौजूद रहने के दौरान पैसे खर्च कर सकते हैं। काम पूरा होने पर
> [संसाधन हटाएँ](#clean-up) ।

<!-- Separate callouts. -->

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट किए गए एंडपॉइंट के बारे में सावधानी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड
और टूलिंग पर लागू होता है, होस्ट किए गए Foundry Toolbox एंडपॉइंट पर नहीं। यह नमूना यह
प्रमाणित नहीं करता कि वह एंडपॉइंट MCP का कौन-सा संशोधन इस्तेमाल करता है। इस बारे में सावधानी पढ़ें
[पाठ 5.18](../README.md) किसी भी `2026-07-28` व्यवहार पर भरोसा करने से पहले, और
इसमें प्रगति दर्ज करें [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## यहाँ क्या है

| फ़ाइल | उद्देश्य |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | इस पर होस्ट किया गया एजेंट `http://localhost:8088`. अपने टूल एक ऐसे टूलबॉक्स से प्राप्त करता है जिसमें `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | एजेंट को एक प्रश्न भेजता है और मंज़ूरी की आवश्यकता वाले किसी भी टूल को चलाने से पहले आपसे पूछता है। |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | मंज़ूरी की जाँच: केवल मानक लाइब्रेरी का उपयोग, इसलिए परीक्षण करना आसान है। |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | मंज़ूरी की जाँच के ऑफ़लाइन परीक्षण। Azure की आवश्यकता नहीं। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | आपकी सेटिंग का टेम्पलेट। इसकी प्रतिलिपि यहाँ बनाएँ `.env`; इसे कभी कमिट न करें `.env`. |

## पूर्वापेक्षाएँ

- Python 3.13 या उसके बाद का संस्करण।
- Azure सदस्यता, Foundry प्रोजेक्ट, परिनियोजित चैट मॉडल और एक
  टूलबॉक्स। मंज़ूरी के डेमो के लिए, टूलबॉक्स के किसी एक टूल को
  `require_approval=always`के रूप में चिह्नित करें। देखें
  [टूलबॉक्स एंडपॉइंट प्राप्त करें](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- आप [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  में साइन इन हों `az login`और प्रोजेक्ट तक आपकी पहुँच हो।

## सेटअप

इन कमांड को इस `python` फ़ोल्डर से चलाएँ:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

संपादित करें `.env` और ये सेट करें:

- `FOUNDRY_PROJECT_ENDPOINT`: आपके प्रोजेक्ट का एंडपॉइंट,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: आपके मॉडल डिप्लॉयमेंट का नाम।
- `TOOLBOX_NAME`: आपके टूलबॉक्स का नाम। एजेंट टूलबॉक्स के डिफ़ॉल्ट
  संस्करण का उपयोग करता है।
- वैकल्पिक `TOOLBOX_ENDPOINT`: इसे संस्करण वाले एंडपॉइंट पर सेट करें
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) एक संस्करण को निश्चित करने के लिए
  संस्करण। इसकी प्राथमिकता इससे अधिक है `TOOLBOX_NAME`.

## ऑफ़लाइन परीक्षण चलाएँ

ये परीक्षण Azure के बिना मंज़ूरी के नियमों की जाँच करते हैं:

```bash
python -m pytest -q
```

## एजेंट और कॉलर चलाएँ

1. एक टर्मिनल में होस्ट किया गया एजेंट शुरू करें:

   ```bash
   python main.py
   ```

2. दूसरे टर्मिनल में (उसी सक्रिय वर्चुअल एनवायरनमेंट के साथ), ऐसा
   प्रश्न पूछें जिसके लिए आपके मंज़ूरी टूल की ज़रूरत हो:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. जब एजेंट को मंज़ूरी वाले टूल की ज़रूरत होती है, तो कॉलर टूल का
   नाम और तर्क दिखाता है और पूछता है `Approve this MCP tool call? (y/N):`। टाइप करें `n`
   (या Enter दबाएँ) और पुष्टि करें कि टूल नहीं चलता। कॉलर को
   फिर से चलाएँ और टाइप करें `y` ताकि वह चल सके।

अगर आप कॉलर में इनपुट पाइप करते हैं या उसे टर्मिनल के बिना चलाते हैं, तो वह हर
मंज़ूरी अनुरोध को बिना पूछे अस्वीकार कर देता है। कॉलर कभी नहीं भेजता `"store": false`,
क्योंकि होस्ट को आपके उत्तर का अनुरोध से मिलान करने के लिए सहेजी गई स्थिति चाहिए। देखें
[मंज़ूरी देना आपके कोड का काम है](../README.md#approval-is-your-codes-job).

## संसाधन हटाएँ

1. एजेंट को Ctrl+C से रोकें, हटाएँ `.env`, और
   डीऐक्टिवेट करके हटाएँ `.venv` अगर आपको इसकी ज़रूरत न हो।
2. टूलबॉक्स और आपके बनाए अन्य सभी संसाधन हटाएँ। काम पूरा होने पर
   [संसाधन हटाएँ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->