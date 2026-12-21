# .NET नमूना: Foundry Toolbox वाला होस्टेड एजेंट

**वैकल्पिक – क्लाउड आवश्यक.** यह नमूना इसका हिस्सा है
[पाठ 5.18](../README.md), जो मुफ़्त शुरुआती ट्रैक के बाहर है।

> [!WARNING]
> **Azure आवश्यक है (सशुल्क संसाधन).** आपको Azure सदस्यता, एक
> Microsoft Foundry प्रोजेक्ट जिसमें टूलबॉक्स हो, और एक परिनियोजित मॉडल चाहिए। इन
> संसाधनों के मौजूद रहने तक उनसे लागत आ सकती है। समाप्त करने पर
> [साफ़-सफ़ाई करें](#clean-up) ।

<!-- Separate callouts. -->

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्टेड एंडपॉइंट संबंधी चेतावनी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड
और टूलिंग पर लागू होता है, होस्टेड Foundry Toolbox एंडपॉइंट पर नहीं। यह नमूना यह
प्रमाणित नहीं करता कि वह एंडपॉइंट MCP का कौन-सा संशोधन उपयोग करता है। इस चेतावनी को पढ़ें
[पाठ 5.18](../README.md) किसी भी `2026-07-28` व्यवहार पर भरोसा करें, और
प्रगति देखें [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## यहाँ क्या है

| प्रोजेक्ट | उद्देश्य |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | पर होस्टेड एजेंट `http://localhost:8088`। इसके टूल ऐसे टूलबॉक्स से आते हैं जिसमें `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | एजेंट को एक प्रश्न भेजता है और अनुमोदन की आवश्यकता वाले किसी भी टूल के चलने से पहले आपसे पूछता है। |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | अनुमोदन जाँच। कोई पैकेज निर्भरताएँ नहीं, इसलिए परीक्षण करना आसान है। |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | अनुमोदन जाँच के ऑफ़लाइन स्मोक टेस्ट। Azure की ज़रूरत नहीं। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | आपकी सेटिंग के लिए टेम्पलेट। इसे कॉपी करें `.env`; इसे कभी कमिट न करें `.env`. |

`HostedAgent` उपयोग करता है `Microsoft.Agents.AI.Foundry` और
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, जो
प्रीरिलीज़ पैकेज हैं।

## पूर्वापेक्षाएँ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- एक Azure सदस्यता, एक Foundry प्रोजेक्ट, एक परिनियोजित चैट मॉडल और एक
  टूलबॉक्स। अनुमोदन डेमो के लिए, टूलबॉक्स के किसी एक टूल को
  `require_approval=always`के रूप में चिह्नित करें। देखें
  [टूलबॉक्स एंडपॉइंट प्राप्त करें](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- यह [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  से साइन इन किया हुआ हो `az login`, और उसे प्रोजेक्ट का ऐक्सेस हो।

## सेटअप करें

इन आदेशों को इस `dotnet` फ़ोल्डर से चलाएँ:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

संपादित करें `.env` और ये सेट करें:

- `FOUNDRY_PROJECT_ENDPOINT`: आपके प्रोजेक्ट का एंडपॉइंट,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: आपके मॉडल की परिनियोजन का नाम।
- `TOOLBOX_NAME`: आपके टूलबॉक्स का नाम।

इनमें से कोई भी मौजूद न होने पर एजेंट त्रुटि के साथ रुक जाता है। `AddFoundryToolboxes`
टूलबॉक्स के उपभोक्ता एंडपॉइंट से जुड़ता है, इसलिए यह नमूना हमेशा
टूलबॉक्स के डिफ़ॉल्ट संस्करण का अनुसरण करता है। नया संस्करण उपयोग करने के लिए, उसे प्रमोट करें; देखें
[टूलबॉक्स संस्करण पिन करें](../README.md#pin-a-toolbox-version).

## ऑफ़लाइन टेस्ट चलाएँ

```bash
dotnet run --project tests
```

रन प्रत्येक जाँच के लिए `PASS` दिखाता है और यदि कोई भी
जाँच विफल होती है, तो नॉन-ज़ीरो कोड के साथ बाहर निकलता है।

## एजेंट और कॉलर चलाएँ

1. एक टर्मिनल में होस्टेड एजेंट शुरू करें:

   ```bash
   dotnet run --project HostedAgent
   ```

2. दूसरे टर्मिनल में, ऐसा प्रश्न पूछें जिसके लिए आपके अनुमोदन वाले टूल की ज़रूरत हो:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. जब एजेंट को अनुमोदन की आवश्यकता वाला कोई टूल चाहिए होता है, तो कॉलर टूल का
   नाम और आर्ग्युमेंट दिखाता है और पूछता है `Approve this MCP tool call? (y/N):`। टाइप करें `n`
   (या Enter दबाएँ) और पुष्टि करें कि टूल नहीं चलता। कॉलर को
   फिर से चलाएँ और टाइप करें `y` ताकि वह चल सके।

यदि आप कॉलर में इनपुट रीडायरेक्ट करते हैं, तो वह हर अनुमोदन अनुरोध को
पूछे बिना अस्वीकार कर देता है। कॉलर कभी `"store": false`नहीं भेजता, क्योंकि होस्ट को
आपके उत्तर को उसके अनुरोध से मिलाने के लिए संग्रहीत स्थिति की आवश्यकता होती है। देखें
[अनुमोदन देना आपके कोड का काम है](../README.md#approval-is-your-codes-job).

## साफ़-सफ़ाई करें

1. एजेंट को Ctrl+C से रोकें और हटाएँ `.env`.
2. टूलबॉक्स और आपके बनाए गए अन्य सभी संसाधन हटाएँ। निर्देशों के लिए देखें
   [समाप्त करने पर साफ़-सफ़ाई करें](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->