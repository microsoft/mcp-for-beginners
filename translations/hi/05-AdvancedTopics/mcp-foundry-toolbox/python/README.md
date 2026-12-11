# Python नमूना: Foundry Toolbox वाला होस्ट किया गया एजेंट

**वैकल्पिक – क्लाउड आवश्यक.** यह नमूना इसका हिस्सा है
[पाठ 5.18](../README.md), जो मुफ़्त शुरुआती ट्रैक के बाहर है।

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure सदस्यता चाहिए, एक
> toolbox वाला Microsoft Foundry प्रोजेक्ट और एक परिनियोजित मॉडल। ये
> संसाधन मौजूद रहने के दौरान पैसे खर्च कर सकते हैं। पूरा होने पर
> [साफ़ करें](#clean-up) ।

<!-- Separate callouts. -->

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट किए गए एंडपॉइंट के बारे में सावधानी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड
और टूलिंग पर लागू होता है, होस्ट किए गए Foundry Toolbox एंडपॉइंट पर नहीं। यह नमूना
यह प्रमाणित नहीं करता कि वह एंडपॉइंट MCP का कौन-सा संशोधन उपयोग करता है। इस पर भरोसा करने से पहले
[पाठ 5.18](../README.md) में दी गई सावधानी पढ़ें और किसी भी `2026-07-28` व्यवहार पर भरोसा करने से पहले,
में प्रगति दर्ज करें [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## यहाँ क्या है

| फ़ाइल | उद्देश्य |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | होस्ट किया गया एजेंट `http://localhost:8088`. इसे अपने टूल एक ऐसे toolbox से मिलते हैं जिसमें `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | एजेंट को एक प्रश्न भेजता है और अनुमति की आवश्यकता वाले किसी भी टूल के चलने से पहले आपसे पूछता है। |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | अनुमति जाँच: केवल मानक लाइब्रेरी का उपयोग करती है, इसलिए इसे जाँचना आसान है। |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | अनुमति जाँच के ऑफ़लाइन परीक्षण। Azure की आवश्यकता नहीं। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | आपकी सेटिंग का टेम्पलेट। इसे कॉपी करके `.env`में रखें; इसे कभी कमिट न करें। `.env`. |

## पूर्वापेक्षाएँ

- Python 3.13 या बाद का संस्करण।
- एक Azure सदस्यता, एक Foundry प्रोजेक्ट, एक परिनियोजित चैट मॉडल और एक
  toolbox। अनुमति डेमो के लिए, toolbox के एक टूल को
  `require_approval=always`के रूप में चिह्नित करें। देखें
  [toolbox एंडपॉइंट प्राप्त करें](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- आपका [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  में साइन इन होना चाहिए `az login`और प्रोजेक्ट तक पहुँच होनी चाहिए।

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
- `TOOLBOX_NAME`: आपके toolbox का नाम। एजेंट toolbox के डिफ़ॉल्ट
  संस्करण का उपयोग करता है।
- वैकल्पिक `TOOLBOX_ENDPOINT`: इसे संस्करण वाले एंडपॉइंट पर सेट करें
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) किसी एक
  संस्करण को निश्चित करने के लिए। इसे प्राथमिकता मिलती है `TOOLBOX_NAME`.

## ऑफ़लाइन परीक्षण चलाएँ

ये परीक्षण Azure के बिना अनुमति नियमों की जाँच करते हैं:

```bash
python -m pytest -q
```

## एजेंट और उसे कॉल करने वाला प्रोग्राम चलाएँ

1. एक टर्मिनल में होस्ट किया गया एजेंट शुरू करें:

   ```bash
   python main.py
   ```

2. दूसरे टर्मिनल में (उसी वर्चुअल एनवायरनमेंट को सक्रिय रखते हुए), एक ऐसा
   प्रश्न पूछें जिसके लिए आपके अनुमति टूल की ज़रूरत हो:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. जब एजेंट को अनुमति की आवश्यकता वाला कोई टूल चाहिए होता है, तो कॉलर टूल का
   नाम और आर्ग्युमेंट दिखाता है और आपसे `Approve this MCP tool call? (y/N):`अनुमति माँगता है। टाइप करें `n`
   (या Enter दबाएँ) और पुष्टि करें कि टूल नहीं चलता। कॉलर को
   दोबारा चलाएँ और टाइप करें `y` ताकि उसे चलने दें।

अगर आप कॉलर में इनपुट पाइप करते हैं या उसे टर्मिनल के बिना चलाते हैं, तो वह हर
अनुमति अनुरोध को पूछे बिना अस्वीकार कर देता है। कॉलर कभी भी `"store": false`,
नहीं भेजता, क्योंकि होस्ट को आपके उत्तर को उसके अनुरोध से मिलाने के लिए सहेजी गई स्थिति चाहिए। देखें
[अनुमति देना आपके कोड का काम है](../README.md#approval-is-your-codes-job).

## साफ़ करें

1. एजेंट को Ctrl+C से रोकें, हटाएँ `.env`, और
   यदि इसकी ज़रूरत न हो तो वर्चुअल एनवायरनमेंट को निष्क्रिय करके हटाएँ। `.venv` यदि आपको इसकी आवश्यकता न हो।
2. आपके द्वारा बनाए गए toolbox और अन्य सभी संसाधन हटाएँ। पूरा होने पर
   [साफ़ करें](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->