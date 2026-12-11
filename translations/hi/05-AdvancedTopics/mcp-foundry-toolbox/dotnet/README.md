# .NET नमूना: Foundry Toolbox के साथ होस्ट किया गया एजेंट

**वैकल्पिक – क्लाउड आवश्यक.** यह नमूना इसका हिस्सा है
[पाठ 5.18](../README.md), जो मुफ़्त शुरुआती ट्रैक के दायरे से बाहर है।

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure सदस्यता, एक
> toolbox वाला Microsoft Foundry प्रोजेक्ट और एक डिप्लॉय किया गया मॉडल चाहिए। इन
> संसाधनों के मौजूद रहने के दौरान इनकी लागत आ सकती है। पूरा करने पर
> [साफ़ करें](#clean-up) का पालन करें।

<!-- Separate callouts. -->

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट किए गए एंडपॉइंट के बारे में चेतावनी:** यह लक्ष्य इस कोर्स के स्थानीय कोड
और टूलिंग पर लागू होता है, होस्ट किए गए Foundry Toolbox एंडपॉइंट पर नहीं। यह नमूना
यह प्रमाणित नहीं करता कि वह एंडपॉइंट MCP का कौन-सा संशोधन बोलता है। इस पर भरोसा करने से पहले
[पाठ 5.18](../README.md) में दी गई चेतावनी पढ़ें `2026-07-28` और
में प्रगति ट्रैक करें [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## यहाँ क्या है

| प्रोजेक्ट | उद्देश्य |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | पर होस्ट किया गया एजेंट `http://localhost:8088`। यह अपने टूल ऐसे toolbox से प्राप्त करता है जिसमें `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | एजेंट को एक प्रश्न भेजता है और मंज़ूरी आवश्यक करने वाले किसी भी टूल के चलने से पहले आपसे पूछता है। |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | मंज़ूरी की जाँच। कोई पैकेज निर्भरताएँ नहीं, इसलिए इसे जाँचना आसान है। |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | मंज़ूरी की जाँच के ऑफ़लाइन स्मोक टेस्ट। Azure की ज़रूरत नहीं। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | आपकी सेटिंग्स के लिए टेम्पलेट। इसे यहाँ कॉपी करें `.env`; इसे कभी कमिट न करें `.env`. |

`HostedAgent` उपयोग करता है `Microsoft.Agents.AI.Foundry` और
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, जो
प्रीरिलीज़ पैकेज हैं।

## पूर्वापेक्षाएँ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- एक Azure सदस्यता, Foundry प्रोजेक्ट, डिप्लॉय किया गया चैट मॉडल और एक
  toolbox। मंज़ूरी डेमो के लिए, किसी एक toolbox टूल को
  `require_approval=always`के रूप में चिह्नित करें। देखें
  [toolbox एंडपॉइंट प्राप्त करें](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- यह [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  के साथ साइन इन किया हुआ हो `az login`, और उसे प्रोजेक्ट तक पहुँच प्राप्त हो।

## सेटअप

ये कमांड इस `dotnet` फ़ोल्डर से चलाएँ:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

संपादित करें `.env` और ये सेट करें:

- `FOUNDRY_PROJECT_ENDPOINT`: आपके प्रोजेक्ट का एंडपॉइंट,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: आपके मॉडल डिप्लॉयमेंट का नाम।
- `TOOLBOX_NAME`: आपके toolbox का नाम।

इनमें से कोई भी चीज़ मौजूद न होने पर एजेंट त्रुटि के साथ रुक जाता है। `AddFoundryToolboxes`
toolbox के उपभोक्ता एंडपॉइंट से जुड़ता है, इसलिए यह नमूना हमेशा
toolbox के डिफ़ॉल्ट संस्करण का अनुसरण करता है। नया संस्करण इस्तेमाल करने के लिए उसे प्रमोट करें; देखें
[toolbox संस्करण पिन करें](../README.md#pin-a-toolbox-version).

## ऑफ़लाइन टेस्ट चलाएँ

```bash
dotnet run --project tests
```

चलाने पर हर जाँच के लिए `PASS` प्रिंट होता है और किसी भी
जाँच के विफल होने पर नॉन-ज़ीरो कोड के साथ बाहर निकलता है।

## एजेंट और कॉलर चलाएँ

1. एक टर्मिनल में होस्ट किया गया एजेंट शुरू करें:

   ```bash
   dotnet run --project HostedAgent
   ```

2. दूसरे टर्मिनल में ऐसा प्रश्न पूछें जिसके लिए आपके मंज़ूरी टूल की ज़रूरत हो:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. जब एजेंट ऐसे टूल का उपयोग करना चाहे जिसके लिए मंज़ूरी आवश्यक है, तो कॉलर टूल का
   नाम और आर्ग्युमेंट दिखाता है और पूछता है `Approve this MCP tool call? (y/N):`। टाइप करें `n`
   (या Enter दबाएँ) और पुष्टि करें कि टूल नहीं चलता। कॉलर को
   फिर से चलाएँ और टाइप करें `y` ताकि उसे चलने दें।

अगर आप कॉलर में इनपुट रीडायरेक्ट करते हैं, तो वह पूछे बिना हर मंज़ूरी अनुरोध अस्वीकार कर देता है।
कॉलर कभी नहीं भेजता `"store": false`, क्योंकि होस्ट को
आपके उत्तर को उसके अनुरोध से मिलाने के लिए संग्रहीत स्थिति की ज़रूरत होती है। देखें
[मंज़ूरी देना आपके कोड का काम है](../README.md#approval-is-your-codes-job).

## साफ़ करें

1. Ctrl+C से एजेंट रोकें और हटाएँ `.env`.
2. toolbox और आपके बनाए अन्य संसाधन हटाएँ। पूरा करने पर
   [साफ़ करें का पालन करें](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->