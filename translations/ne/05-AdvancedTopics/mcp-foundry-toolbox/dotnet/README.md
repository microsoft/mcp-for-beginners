# .NET नमुना: Foundry Toolbox सहितको होस्ट गरिएको एजेन्ट

**वैकल्पिक – क्लाउड आवश्यक.** यो नमुना सम्बन्धित छ
[पाठ 5.18](../README.md), जुन निःशुल्क शुरुआती ट्र्याकभन्दा बाहिर छ।

> [!WARNING]
> **Azure आवश्यक (सशुल्क स्रोतहरू).** तपाईंलाई Azure subscription चाहिन्छ, एउटा
> toolbox सहितको Microsoft Foundry परियोजना, र deployed model। यी
> स्रोतहरू उपलब्ध रहुन्जेल शुल्क लाग्न सक्छ। पालना गर्नुहोस्
> [सफाइ गर्नुहोस्](#clean-up) काम सकेपछि।

<!-- Separate callouts. -->

> यो पाठले लक्ष्य राख्छ [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट गरिएको endpoint सम्बन्धी सावधानी:** त्यो लक्ष्य यस पाठ्यक्रमको स्थानीय कोडमा लागू हुन्छ
र टुलिङमा, होस्ट गरिएको Foundry Toolbox endpoint मा होइन। यो नमुनाले
त्यो endpoint ले कुन MCP संशोधन प्रयोग गर्छ भनेर प्रमाणित गर्दैन। सावधानीसम्बन्धी जानकारी पढ्नुहोस्
[पाठ 5.18](../README.md) कुनै पनि `2026-07-28` व्यवहारमा भर पर्नुअघि, र
प्रगति ट्र्याक गर्नुहोस् [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## यहाँ के छ

| परियोजना | उद्देश्य |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | होस्ट गरिएको एजेन्ट `http://localhost:8088`। यसले आफ्ना उपकरणहरू यस्तो toolbox बाट लिन्छ जसमा `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | एजेन्टलाई प्रश्न पठाउँछ र स्वीकृति चाहिने कुनै पनि उपकरण चल्नुअघि तपाईंलाई सोध्छ। |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | स्वीकृति जाँच। कुनै प्याकेज निर्भरता छैन, त्यसैले परीक्षण गर्न सजिलो। |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | स्वीकृति जाँचका अफलाइन smoke tests। Azure आवश्यक छैन। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | तपाईंका सेटिङहरूको टेम्प्लेट। यसलाई प्रतिलिपि गरेर `.env`मा राख्नुहोस्; कहिल्यै commit नगर्नुहोस् `.env`. |

`HostedAgent` प्रयोग गर्छ `Microsoft.Agents.AI.Foundry` र
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`जुन हुन्
पूर्व-रिलिज प्याकेजहरू।

## पूर्वापेक्षाहरू

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure subscription, Foundry परियोजना, deployed chat model र एउटा
  toolbox। स्वीकृति प्रदर्शनका लागि, toolbox को एउटा उपकरणलाई
  `require_approval=always`। हेर्नुहोस्
  [Toolbox endpoint प्राप्त गर्नुहोस्](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- यो [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  मार्फत साइन इन गरिएको `az login`हुनुपर्छ, र परियोजनामा पहुँच हुनुपर्छ।

## सेटअप

यी आदेशहरू चलाउनुहोस् `dotnet` फोल्डरबाट:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

सम्पादन गर्नुहोस् `.env` र सेट गर्नुहोस्:

- `FOUNDRY_PROJECT_ENDPOINT`: तपाईंको project endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: तपाईंको model deployment name।
- `TOOLBOX_NAME`: तपाईंको toolbox name।

यीमध्ये कुनै कुरा छुटेको छ भने एजेन्ट त्रुटिसहित रोकिन्छ। `AddFoundryToolboxes`
toolbox को consumer endpoint मा जडान हुन्छ, त्यसैले यो नमुनाले सधैं
toolbox को पूर्वनिर्धारित संस्करण प्रयोग गर्छ। नयाँ संस्करण प्रयोग गर्न, त्यसलाई promote गर्नुहोस्; हेर्नुहोस्
[Toolbox संस्करण पिन गर्नुहोस्](../README.md#pin-a-toolbox-version).

## अफलाइन परीक्षणहरू चलाउनुहोस्

```bash
dotnet run --project tests
```

चलाउँदा प्रत्येक जाँचका लागि `PASS` प्रिन्ट हुन्छ र कुनै जाँच
असफल भए non-zero code सहित बाहिरिन्छ।

## एजेन्ट र caller चलाउनुहोस्

1. एउटा टर्मिनलमा होस्ट गरिएको एजेन्ट सुरु गर्नुहोस्:

   ```bash
   dotnet run --project HostedAgent
   ```

2. दोस्रो टर्मिनलमा, तपाईंको स्वीकृति उपकरण चाहिने प्रश्न सोध्नुहोस्:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. एजेन्टले स्वीकृति चाहिने उपकरण चलाउन खोज्दा, caller ले उपकरणको
   नाम र arguments देखाउँछ र सोध्छ `Approve this MCP tool call? (y/N):`। टाइप गर्नुहोस् `n`
   (वा Enter थिच्नुहोस्) र उपकरण नचल्ने कुरा पुष्टि गर्नुहोस्। caller लाई
   फेरि चलाउनुहोस् र टाइप गर्नुहोस् `y` त्यसलाई चल्न दिन।

caller मा input redirect गर्दा, यसले नसोधीकनै हरेक स्वीकृति अनुरोध अस्वीकार गर्छ।
caller ले कहिल्यै पठाउँदैन `"store": false`, किनभने host लाई आवश्यक हुन्छ
तपाईंको उत्तरलाई यसको अनुरोधसँग मिलाउन भण्डारित अवस्था। हेर्नुहोस्
[स्वीकृति दिनु तपाईंको कोडको काम हो](../README.md#approval-is-your-codes-job).

## सफाइ गर्नुहोस्

1. एजेन्टलाई Ctrl+C थिचेर रोक्नुहोस् र मेटाउनुहोस् `.env`.
2. तपाईंले सिर्जना गरेको toolbox र अन्य स्रोतहरू मेटाउनुहोस्। पालना गर्नुहोस्
   [काम सकेपछि सफाइ गर्नुहोस्](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->