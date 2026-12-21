# Foundry Toolbox प्रयोग गरेर होस्ट गरिएको एजेन्ट बनाउनुहोस्

**वैकल्पिक – क्लाउड आवश्यक.** यो पाठ निःशुल्क शुरुआती मार्गको भाग होइन।

**चरण ५ · उन्नत · वैकल्पिक.** **योजना गरिएको समय:** ६०–९० मिनेट,
क्लाउडको व्यवस्था गर्न लाग्ने समयबाहेक। **पूर्वापेक्षा:**
[Foundry Toolbox के हो?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(पाठ ३.१६) र
[Foundry एजेन्टमा MCP एकीकृत गर्नुहोस्](../mcp-foundry-agent-integration/README.md)
(पाठ ५.१३).

> [!WARNING]
> **Azure आवश्यक छ (सशुल्क स्रोतहरू).** तपाईंलाई Azure सदस्यता, एउटा
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> टुलबक्स भएको परियोजना र डिप्लोय गरिएको मोडेल चाहिन्छ। यी स्रोतहरू उपलब्ध रहँदासम्म
> लागत लाग्न सक्छ। निःशुल्क शुरुआती मार्ग पछ्याउँदै हुनुहुन्छ भने यो पाठ छोड्नुहोस्;
> पाठ्यक्रमका पछिल्ला कुनै पनि कुराका लागि यो आवश्यक छैन। सकिएपछि,
> [सकेपछि स्रोतहरू हटाउनुहोस्](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> यो पाठले लक्षित गर्छ [MCP विनिर्देशन २०२६-०७-२८](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट गरिएको एन्डपोइन्टसम्बन्धी सावधानी:** यो लक्ष्य यस पाठ्यक्रमको स्थानीय कोड र
टुलिङमा लागू हुन्छ, Microsoft को होस्ट गरिएको सेवामा होइन। होस्ट गरिएको Foundry Toolbox एन्डपोइन्टले कुन MCP
संशोधन प्रयोग गर्छ भनेर यस पाठले प्रमाणित गर्दैन, र पाठ्यक्रमले पनि उक्त एन्डपोइन्टलाई
परीक्षण गरेको छैन `2026-07-28`। यहाँका नमुनाहरूले टुलबक्सलाई
Microsoft का एजेन्ट लाइब्रेरीमार्फत प्रयोग गर्छन्, त्यसैले तिनले प्रोटोकल संस्करण देखाउँदैनन्।
कुनै पनि `2026-07-28` व्यवहारमा भर पर्नुअघि
[Foundry Toolbox का कागजातहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
हेर्नुहोस् र
[पाठ ३.१६ को सूची स्क्रिप्ट](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
चलाउनुहोस्; यसले तपाईंको टुलबक्सले सहमति गर्ने संस्करण देखाउँछ। प्रगति यसमा ट्र्याक गर्नुहोस्
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## तपाईंले के सिक्नुहुनेछ

यो पाठको अन्त्यसम्ममा, तपाईंले यी काम गर्न सक्नुहुनेछ:

- Foundry
  टुलबक्सबाट आफ्ना टुलहरू लिने Python वा .NET मा होस्ट गरिएको एजेन्ट चलाउनुहोस्।
- देखाउनुहोस् कि `require_approval=always` ले मात्र टुल कल रोक्दैन, र
  पहिले प्रयोगकर्तालाई सोध्ने कलर-पक्षको स्वीकृति जाँच थप्नुहोस्।
- एजेन्टलाई एउटा टुलबक्स संस्करणमा पिन गर्नुहोस् र संस्करण बढुवा कसरी काम गर्छ भनेर बुझाउनुहोस्।
- ठूलो टुलबक्सका लागि टुल खोजी कहिले सक्षम गर्ने भनेर बुझाउनुहोस्।
- टुलबक्सले प्रयोगकर्ताको तर्फबाट डाउनस्ट्रिम टुलमा कसरी साइन इन गर्छ भनेर वर्णन गर्नुहोस्।

## Toolkit, Toolbox र bridge फरक कुरा हुन्

**Foundry Toolkit** एउटा VS Code एक्सटेन्सन हो, जसले सुरुआती कोड तयार गर्न सक्छ
टुलबक्सका लागि। **Foundry Toolbox** यो पाठले प्रयोग गर्ने व्यवस्थापित MCP एन्डपोइन्ट हो।
**MCP bridge** मा [पाठ ५.१३](../mcp-foundry-agent-integration/README.md) भनेको
तपाईंको आफ्नै कोडले MCP टुलहरू एजेन्टलाई दिने पाठ्यक्रमको एउटा ढाँचा हो। हेर्नुहोस्
[तुलना तालिका](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
र शब्दावलीका यी प्रविष्टिहरू
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) र
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## नमुना कसरी मिलेर काम गर्छ

प्रत्येक नमुनामा दुईवटा प्रोग्राम छन्:

- एउटा **होस्ट गरिएको एजेन्ट** जसले Responses प्रोटोकल उपलब्ध गराउँछ
  `http://localhost:8088`। यो MCP मार्फत तपाईंको टुलबक्समा जडान हुन्छ,
  Microsoft Entra टोकन प्रयोग गर्छ र मोडेललाई टुलहरू छनोट गर्न दिन्छ।
- एउटा सानो **कलर** जसले एजेन्टलाई प्रश्न पठाउँछ। एजेन्टले स्वीकृति चाहिने टुल
  चलाउन खोजेमा, कलरले टुलको नाम र
  आर्गुमेन्ट देखाएर तपाईंलाई `y/N` केही चल्नुअघि सोध्छ।

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*पाठ्य विकल्प:* तपाईंले कलरलाई प्रश्न सोध्नुहुन्छ, र कलरले त्यो
होस्ट गरिएको एजेन्टलाई पठाउँछ। एजेन्टले टुलबक्सका टुलहरूको सूची बनाउँछ। मोडेलले स्वीकृति चाहिने
टुल छनोट गर्दा, एजेन्टले त्यसलाई चलाउनुको सट्टा स्वीकृति अनुरोध फर्काउँछ।
कलरले तपाईंलाई टुलको नाम र आर्गुमेन्ट देखाउँछ र `y`.
तपाईंको जवाफ त्यही कुराकानीमा फर्काउँछ। तपाईंले स्वीकृति दिएमा मात्र एजेन्टले टुल चलाउँछ;
नत्र यसले टुलबिना जवाफ दिन्छ।

| भाषा | होस्ट गरिएको एजेन्ट | कलर | स्वीकृति जाँच |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

सेटअप र चलाउने चरणहरू [Python README](python/README.md) र
[.NET README](dotnet/README.md).

## स्वीकृति जाँच तपाईंको कोडको जिम्मेवारी हो

टुलबक्समा, तपाईं कुनै टुललाई यस्तो रूपमा चिन्ह लगाउन सक्नुहुन्छ `require_approval=always`
([कन्फिगर गर्नुहोस् require_approval कुनै टुलमा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
त्यो सेटिङ **मेटाडेटा**. हो। टुलबक्सको MCP एन्डपोइन्टले त्यस टुलका लागि **रोक्दैन**
`tools/call` , त्यसैले कसैलाई नसोधी पनि एजेन्टले त्यसलाई चलाउन सक्छ। सिस्टम प्रम्प्टमा "सधैँ पहिले सोध्नुहोस्" जस्तो
वाक्य लेख्दैमा पनि यो लागू हुँदैन। एजेन्ट चलाउने कोडले रोक्नुपर्छ, प्रयोगकर्तालाई
सोध्नुपर्छ र स्वीकृति पाएपछि मात्र जारी राख्नुपर्छ। हेर्नुहोस्
।
[टुल स्वीकृति लागू गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

एजेन्ट फ्रेमवर्कले मद्दत गर्छन्, तर तिनै जाँच भने होइनन्:

- Python मा, `FoundryToolbox` टुलको `require_approval` मेटाडेटा
  तपाईंले सेट नगर्दा पढ्छ `approval_mode`, र त्यस टुलको कललाई यस्तो अनुरोधमा बदल्छ
  `mcp_approval_request`.
- .NET मा, `AddFoundryToolboxes` टुलहरूलाई `always` बेरेर, चलाउनुको सट्टा तिनबाट एउटा
  स्वीकृति अनुरोध उत्पन्न गराउँछ।

दुवैले अनुरोध **सिर्जना** मात्र गर्छन्। कसैले अझै पनि त्यो व्यक्तिलाई देखाउनुपर्छ
र जवाफ फर्काउनुपर्छ। यी नमुनाहरूमा त्यो काम कलरले गर्छ, र निर्णय
एउटा सानो, परीक्षण गर्न मिल्ने फङ्सनले गर्छ:

- तपाईंले `y` वा `yes`.
- टाइप गर्दा मात्र यसले स्वीकृति दिन्छ। **यसले** खाली पङ्क्तिसहित अरू जुनसुकै कुरालाई अस्वीकार गर्छ।
- यसले **अस्वीकार गर्छ** सोध्ने कोही नभएको अवस्थामा (उदाहरणका लागि, इनपुट पाइप गरिएको छ वा
  प्रोग्राम CI मा चलिरहेको छ).
- यसले **अस्वीकार गर्छ** नपाएको अनुरोध, वा टुलको नाम नभएको अथवा
  JSON वस्तु नभएका आर्गुमेन्ट भएको अनुरोध।
- यसले जवाफलाई मिल्दो `mcp_approval_response` सहित
  `approval_request_id`त्यही कुराकानीमा पठाउँछ (`previous_response_id`).

Python (`approval.py`संक्षिप्त गरिएको; पूर्ण संस्करणले अस्वीकार गर्नुको कारण पनि देखाउँछ):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) मा पनि यही नियमहरू पालना गर्छ। `ApprovalGate.Decide`.

> [!IMPORTANT]
> **जवाफ भण्डारण बन्द नगर्नुहोस्.** होस्ट गरिएको एजेन्टले प्रत्येक बाँकी
> स्वीकृति अनुरोध राख्छ, ताकि तपाईंको जवाफसँग मिलाउन सकोस्। कलरले
> `"store": false`पठाएमा, Python होस्टले त्यो अवस्था सुरक्षित गर्दैन, र तपाईंको
> `mcp_approval_response` लाई मिलाउन सकिँदैन। नमुनाहरूले कहिल्यै `store`.

सेट गर्दैनन्। Learn ले `require_approval: never` प्रयोग गर्न सिफारिस गर्छ,
जबसम्म तपाईंको रनटाइमले रोक्न, जवाफ सङ्कलन गर्न र फेरि जारी राख्न सक्दैन। यी नमुनाहरूले सक्छन्, त्यसैले तिनले
`always`राख्छन्। यसलाई पाठ्यक्रमका अन्य स्वीकृति सामग्रीसँग तुलना गर्नुहोस्:

- यसमा रहेको स्वीकृतिसम्बन्धी मार्गदर्शन [तपाईंको क्लाइन्टमा LLM थप्नुहोस्](../../03-GettingStarted/03-llm-client/README.md).
- टाइप गरिएको`yes` स्वीकृति [पाठ ५.१३](../mcp-foundry-agent-integration/README.md).
- [स्वीकृति तपाईंको एजेन्टको जिम्मेवारी हो](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  पाठ ३.१६ मा।
- हेर्नुहोस् [सुरक्षा मोड्युल](../../02-Security/README.md).

## टुलबक्स संस्करण पिन गर्नुहोस्

टुलबक्समा हुने प्रत्येक परिवर्तनले नयाँ, अपरिवर्तनीय **संस्करण**
([टुलबक्सका संस्करणहरू व्यवस्थापन गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
पहिलो संस्करण टुलबक्सको `default_version`बन्छ। पछिल्ला संस्करणहरू
एजेन्टहरूमा पुग्दैनन्, जबसम्म तपाईंले कुनै एउटा संस्करणलाई
[पूर्वनिर्धारितमा बढुवा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

टुलबक्सका दुईवटा एन्डपोइन्ट हुन्छन्
([टुलबक्सको MCP एन्डपोइन्ट प्राप्त गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| भूमिका | एन्डपोइन्ट | व्यवहार |
| --- | --- | --- |
| उपभोक्ता | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | सधैँ हालको संस्करण उपलब्ध गराउँछ `default_version` |
| विकासकर्ता | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ठ्याक्कै त्यही संस्करण उपलब्ध गराउँछ |

आफूलाई उपयुक्त हुने विकल्प छान्नुहोस्
([टुलबक्स एन्डपोइन्ट छान्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **पूर्वनिर्धारित संस्करण पछ्याउनुहोस्** (उपभोक्ता एन्डपोइन्ट)। नयाँ संस्करण बढुवा गर्दा
  पुनः डिप्लोय नगरी तपाईंको एजेन्टका टुलहरू परिवर्तन हुन्छन्। दुवै नमुनामा यो पूर्वनिर्धारित रूपमा हुन्छ।
- **संस्करण पिन गर्नुहोस्** (विकासकर्ता एन्डपोइन्ट)। तपाईंको एजेन्टमा उही टुलहरू रहन्छन्
  जबसम्म तपाईं यसको कन्फिगरेसन परिवर्तन गर्नुहुन्न। संस्करण बढुवा गर्नुअघि परीक्षण गर्न, वा
  एकपटकमा एउटा एजेन्टमा परिवर्तन लागू गर्न यो प्रयोग गर्नुहोस्।

Python नमुनामा, सेट गरेर संस्करण पिन गर्नुहोस् `TOOLBOX_ENDPOINT` लाई
विकासकर्ता एन्डपोइन्ट; यसलाई `TOOLBOX_NAME`भन्दा प्राथमिकता दिइन्छ। .NET नमुनाले
प्रयोग गर्छ `AddFoundryToolboxes` टुलबक्सको नामसहित, जसले उपभोक्ता
एन्डपोइन्टमा जडान भई पूर्वनिर्धारित संस्करण पछ्याउँछ।

## ठूलो टुलबक्समा टुलहरू खोज्नुहोस्

टुलबक्समा धेरै टुल हुँदा, तिनका सबै विवरणहरू मोडेलमा पठाउँदा
सन्दर्भ खेर जान्छ र गलत छनोटको सम्भावना बढ्छ।
[टुल खोजी](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
यसलाई समाधान गर्छ। टुलबक्समा `{"type": "toolbox_search"}` थप्नुहोस्, वा Foundry Toolkit मा **टुल
खोजी** छान्नुहोस्। त्यसपछि `tools/list` टुलबक्सका टुलहरू लुकाएर
दुई सहायक टुल फर्काउँछ
([टुल खोजी कसरी काम गर्छ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` प्राकृतिक भाषामा लेखिएको `query` र वैकल्पिक `limit`
  (पूर्वनिर्धारित ५, अधिकतम १०) लिन्छ र BM25 द्वारा क्रमबद्ध, उत्कृष्ट मेल खाने टुल परिभाषाहरू फर्काउँछ।
  ।
- `call_tool` खोजिएको टुललाई नामद्वारा चलाउँछ।

टुलबक्समा १०–१५ भन्दा बढी टुल हुँदा टुल खोजी प्रयोग गर्न Learn ले सुझाव दिन्छ। महत्त्वपूर्ण
टुलहरू सजिलै फेला पार्न, सेट गर्नुहोस् `pin` वा `additional_search_text` कुनै टुलमा
([टुल खोजीलाई सूक्ष्म रूपमा समायोजन गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

स्वीकृति अझै पनि लागू हुन्छ: कलरको जाँचले अनुरोधमा रहेको **वास्तविक** टुलको नाम र
आर्गुमेन्ट देख्छ, त्यसैले अनुरोध स्वीकृत गर्नुअघि ध्यान दिएर पढ्नुहोस्।
`call_tool` टुल खोजी प्रयोग गर्न नमुनाको कोड परिवर्तन गर्नुपर्दैन।

## प्रयोगकर्ताको तर्फबाट साइन इन गर्नुहोस्

तपाईंको एजेन्ट सधैँ आफ्नै Entra पहिचान प्रयोग गरेर टुलबक्समा साइन इन गर्छ (तपाईंको
स्थानीय रूपमा चलाउँदा प्रयोग हुने विकासकर्ता प्रमाणपत्र)। केही डाउनस्ट्रिम टुलहरूलाई यो पनि
थाहा हुनुपर्छ **कुन प्रयोगकर्ता** अनुरोध गर्दैछ, उदाहरणका लागि, त्यस प्रयोगकर्ताको मात्र मेल वा
फाइलहरू पढ्न। यो तपाईंले टुलको **परियोजना जडान**, मा सेटअप गर्नुहुन्छ
एजेन्टको ([कोडमा होइन। Microsoft Entra प्रयोगकर्ता प्रत्यायोजन कन्फिगर गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

जडानका लागि प्रमाणीकरण प्रकार छान्नुहोस्
([प्रमाणीकरण प्रकार छान्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| प्रमाणीकरण प्रकार | कसले काम गर्छ | टिप्पणीहरू |
| --- | --- | --- |
| `UserEntraToken` | Foundry वा एजेन्टको पहिचानले प्रयोगकर्ताको तर्फबाट | आउँदो एजेन्ट अनुरोधबाट प्रयोगकर्ताको सन्दर्भ प्रयोग गर्छ |
| `AgentOnBehalfOfUser` (**पूर्वावलोकन**) | एजेन्टको पहिचानले प्रयोगकर्ताको तर्फबाट | आवश्यक पर्छ `AgentBlueprint` एन्डपोइन्ट स्किम |
| `OAuth2` | प्रयोगकर्ताले कुराकानीका क्रममा टुलमा साइन इन गर्छ | प्रयोगकर्ताले छुट्टै OAuth सहमति प्रक्रिया पूरा गर्छ |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*पाठ्य विकल्प:* प्रयोगकर्ताले क्लाइन्ट एपमा साइन इन गर्छ, जसले
होस्ट गरिएको एजेन्टलाई अनुरोध पठाउँछ। एजेन्टले आफ्नै टोकन र
अनुरोधको कल ID प्रयोग गरेर टुलबक्सलाई कल गर्छ। टुलबक्सले टुलको जडान खोज्छ,
त्यस प्रयोगकर्ताका लागि प्रत्यायोजित टोकन लिन्छ र डाउनस्ट्रिम टुललाई कल गर्छ। टुलले
त्यो प्रयोगकर्ताले हेर्न पाउने डेटा मात्र फर्काउँछ।

यी नियमहरू सम्झनुहोस्:

- होस्ट गरिएको एजेन्टका एकीकरणहरूले अनुरोधको कल ID टुलबक्समा
  तपाईंका लागि (हेडरमा `x-agent-foundry-call-id` дамжуулдаг)। यसलाई कहिलж हार्डकोड गर्न эсвэл дахин бүү ашиглаарай
  өөр хүсэлтээс авсан утгыг.
- [OpenAPI хэрэгслүүд OAuth таних тэмдэг дамжуулахыг дэмждэггүй](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  टुलबक्समै भए पनि। तिनका लागि बेनाम, कुञ्जीमा आधारित वा व्यवस्थापित पहिचान
  प्रमाणीकरण प्रयोग गर्नुहोस्।
- दुई फरक प्रयोगकर्तासँग परीक्षण गर्नुहोस् र प्रत्येकले आफ्नै डेटा मात्र देखेको पुष्टि गर्नुहोस्।
  टोकन वा सहमति लिङ्क लग नगर्नुहोस्।

अवधारणाहरूका लागि हेर्नुहोस्
[प्रयोगकर्ता प्रत्यायोजनका विकल्पहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
र
[एजेन्टलाई टुलबक्समा जडान गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## पूर्वावलोकन सुविधाहरू

यी टुलबक्स सुविधाहरू **पूर्वावलोकनमा**. छन्। ती परिवर्तन हुन सक्छन् र सबै क्षेत्रमा
उपलब्ध नहुन सक्छन्:

- **सीपहरू** (**पूर्वावलोकन**):
  [सीपहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **व्यवस्थित कनेक्टरहरू** (**पूर्वावलोकन**): connector namespaces द्वारा सञ्चालित व्यवस्थित MCP सर्भरहरू
  [कनेक्टर namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **लामो समयसम्म चल्ने कार्यहरू** (**पूर्वावलोकन**):
  [लामो समयसम्म चल्ने सञ्चालनहरू](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn ले यो सुविधालाई MCP specification सँग जोड्छ `2025-11-25`यो पाठ्यक्रमले
  यसको परीक्षण गरेको छैन `2026-07-28`; हेर्नुहोस्
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** प्रमाणीकरण (**पूर्वावलोकन**): हेर्नुहोस्
  [प्रयोगकर्ताको तर्फबाट साइन इन गर्नुहोस्](#sign-in-on-the-users-behalf).

यी नमूनाहरू कुनै पनि पूर्वावलोकन सुविधामा निर्भर गर्दैनन्।

## नमूनाहरू चलाउनुहोस्

1. अनुमोदन जाँचले
   काम गरेको हेर्न `require_approval=always`। पालना गर्नुहोस्
   [toolbox endpoint प्राप्त गर्नुहोस्](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   पाठ 3.16 मा।
2. सेटअप गर्न [Python README](python/README.md) वा
   [.NET README](dotnet/README.md) पालना गर्नुहोस् `.env`, agent सुरु गर्नुहोस् र चलाउनुहोस्
   caller।
3. अनुमोदन tool चाहिने प्रश्न सोध्नुहोस्। जवाफ दिनुहोस् `n` पहिले र पुष्टि गर्नुहोस् कि
   tool चल्दैन। त्यसपछि फेरि सोध्नुहोस् र जवाफ दिनुहोस् `y`.
4. अफलाइन परीक्षणहरू चलाउनुहोस्। तिनले Azure बिना अनुमोदनका नियमहरू जाँच्छन्।

## अन्य भाषाहरू

Microsoft ले toolbox एकीकरणहरू **Python र .NET** का लागि मात्र उपलब्ध गराउँछ, त्यसैले यो
पाठमा TypeScript, Java वा Rust का नमूनाहरू समावेश छैनन्। अर्को भाषाका लागि
साधारण MCP Streamable HTTP client, यसको आफ्नै Entra साइन-इन
`https://ai.azure.com/.default`र hosted-agent को आफ्नै कार्यान्वयन
runtime contract चाहिन्छ
([hosted agent भएको toolbox प्रयोग गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
अन्य भाषाका नमूनाहरूको योजना बनाइएको छ। MCP specification सँग परीक्षण गर्न बाँकी छ
MCP specification `2026-07-28`; प्रगति यहाँ हेर्नुहोस्
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम सकिएपछि सफाइ गर्नुहोस्

तपाईंले सिर्जना गरेका कुराहरू मेटाउनुहोस्, ताकि तिनका लागि शुल्क नलागोस्। प्रयोग गर्नुहोस्
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` १.२५ वा त्यसपछिको संस्करण, साथै `microsoft.foundry` एक्सटेन्सन):

1. स्थानीय agent रोक्नुहोस् (Ctrl+C) र आफ्नो फाइल मेटाउनुहोस्। `.env`
   यदि तपाईंले Python host चलाउनुभएको थियो भने, यसको स्थानीय state फोल्डर पनि मेटाउन सक्नुहुन्छ
   (`~/.agentserver/state_stores`, वा यहाँ रहेको फोल्डर `AGENTSERVER_STATE_ROOT`).
2. toolbox मेटाउनुहोस्। त्यसपछि यसको endpoint ले काम गर्नेछैन:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   यदि toolbox तपाईंको `azure.yaml`, `azd deploy --all`
   मा घोषणा गरिएको छ भने, यसले toolbox फेरि सिर्जना गर्छ; यसबाट हटाउनुहोस् `azure.yaml` पनि।
3. तपाईंले यो पाठका लागि मात्र सिर्जना गरेका जडानहरू मेटाउनुहोस्:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. यदि `azd` तपाईंले यो पाठका लागि Foundry project सिर्जना गर्नुभएको हो भने, चलाउनुहोस् `azd down` त्यो फोल्डरबाट
   यसले project को resource group र त्यसमा भएका
   सबै कुरा स्थायी रूपमा मेटाउँछ, त्यसैले साझा project मा यसलाई नचलाउनुहोस्। यदि तपाईंले
   कुनै **पहिलेदेखि रहेको** project चयन गर्नुभयो भने, `azd down` ले project र यसको resource group
   साथै तपाईंले deploy गर्नुभएको hosted agent लाई यथास्थानमा राख्छ; अब नचाहिने कुराहरू
   छुट्टै (उदाहरणका लागि, Foundry portal मा).
5. यदि तपाईंले यो पाठका लागि मात्र resource group सिर्जना गर्नुभएको थियो भने, त्यसलाई
   Azure portal बाट पनि मेटाउन सक्नुहुन्छ।

हेर्नुहोस् [स्रोतहरू सफा गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## समस्या निवारण

| लक्षण | जाँच गर्नुपर्ने कुरा |
| --- | --- |
| सेटिङ नभएको त्रुटि देखाएर agent बन्द हुन्छ | प्रतिलिपि गर्नुहोस् `.env.example` मा `.env` र प्रत्येक मान भर्नुहोस्। |
| toolbox बाट HTTP 401 वा 403 | फेरि साइन इन गर्नुहोस् `az login`, अनि project मा तपाईंको भूमिका जाँच्नुहोस्। हेर्नुहोस् [agent लाई toolbox मा प्रमाणित गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| agent सुरु हुन्छ तर कुनै tool छैन | जाँच गर्नुहोस् `TOOLBOX_NAME` र default संस्करणमा tool हरू छन् कि छैनन् हेर्नुहोस्। हेर्नुहोस् [जडानको समस्या निवारण गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| अनुमोदनको सूचना देखिँदैन | तपाईंको agent ले प्रयोग गर्ने संस्करणमा tool लाई `require_approval=always` चिन्ह लगाइएको छैन। संस्करण जाँच्नुहोस् वा त्यसलाई निश्चित गर्नुहोस्। |
| अनुमोदनको जवाफ अस्वीकार हुन्छ | caller ले नयाँ conversation मा जवाफ पठाएको छ, वा storage बन्द थियो। जवाफ यससँग पठाउनुहोस् `previous_response_id` र `store` लाई मा सेट नगर्नुहोस् `false`. |
| caller ले सोध्नुअघि नै अस्वीकार गर्छ | इनपुट अन्तरक्रियात्मक छैन (pipe गरिएको वा CI)। caller लाई terminal मा चलाउनुहोस्। |
| अरू कुनै समस्या | हेर्नुहोस् [पाठ 3.16 को समस्या निवारण](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) र [समस्या निवारण गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)सहायता अनुरोधमा कहिल्यै token समावेश नगर्नुहोस्। |

## आफ्नो बुझाइ जाँच्नुहोस्

1. एउटा tool लाई `require_approval=always`चिन्ह लगाइएको छ। अनुमोदन नगरिएको कललाई केले रोक्छ?
   *तपाईंको code: caller ले प्रयोगकर्तालाई सोध्छ र स्पष्ट रूपमा हो भनेको अवस्थामा मात्र अनुमति दिन्छ।
   toolbox endpoint ले कल रोक्दैन.*
2. तपाईंको caller terminal नभएको CI मा चल्छ। अनुमोदन जाँचले के गर्नुपर्छ?
   *कल अस्वीकार गर्नुहोस्.*
3. तपाईंले toolbox को संस्करण ३ सिर्जना गर्नुभयो, तर agent हरूले अझै संस्करण २ नै प्रयोग गर्छन्। किन?
   *संस्करण ३ लाई default बनाइएको छैन। त्यसलाई default बनाउनुहोस्, वा agent हरूलाई
   संस्करण ३ को developer endpoint मा निश्चित गर्नुहोस्.*
4. tool search कहिले सक्षम गर्नुपर्छ? *toolbox मा धेरै tool हुँदा (Learn ले
   १०–१५ भन्दा बढी सुझाव दिन्छ).*

## सारांश र अर्को चरण

तपाईंले Foundry toolbox बाट tool प्राप्त गर्ने hosted agent चलाउनुभयो, र
toolbox ले अनुमोदन लागू नगर्ने भएकाले आफ्नै code मा अनुमोदन जाँच
`require_approval`। संस्करणहरू निश्चित गर्ने, ठूलो toolbox मा खोज्ने
र प्रयोगकर्ताको तर्फबाट साइन इन गर्ने तरिका पनि देख्नुभयो। सम्झनुहोस्, [सफाइ गर्नुहोस्](#clean-up-when-you-finish),
त्यसपछि फर्कनुहोस् [Advanced Topics को अवलोकन](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->