# Foundry Toolbox के साथ होस्टेड एजेंट बनाएँ

**वैकल्पिक – क्लाउड आवश्यक.** यह पाठ मुफ़्त शुरुआती ट्रैक का हिस्सा नहीं है।

**चरण 5 · उन्नत · वैकल्पिक.** **अनुमानित समय:** 60–90 मिनट,
क्लाउड प्रावधान के समय को छोड़कर। **पूर्वापेक्षा:**
[Foundry Toolbox क्या है?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(पाठ 3.16) और
[Foundry एजेंटों के साथ MCP इंटीग्रेट करें](../mcp-foundry-agent-integration/README.md)
(पाठ 5.13).

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure सदस्यता, एक
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> प्रोजेक्ट चाहिए जिसमें toolbox और डिप्लॉय किया गया मॉडल हो। इन संसाधनों के मौजूद रहने तक इनका खर्च हो सकता है
> । यदि आप मुफ़्त शुरुआती ट्रैक कर रहे हैं, तो यह पाठ छोड़ दें; पाठ्यक्रम का आगे का कोई हिस्सा इस पर निर्भर नहीं है। काम पूरा होने पर
> समाप्त करने के बाद सफ़ाई करें
> [पूरा होने पर साफ़-सफ़ाई करें](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> यह पाठ इनके लिए है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्टेड एंडपॉइंट संबंधी सावधानी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड और
टूलिंग पर लागू होता है, Microsoft की होस्टेड सेवा पर नहीं। यह पाठ यह प्रमाणित नहीं करता कि होस्टेड Foundry Toolbox एंडपॉइंट MCP का कौन-सा
संशोधन इस्तेमाल करता है, और पाठ्यक्रम ने उस एंडपॉइंट का परीक्षण
के विरुद्ध नहीं किया है `2026-07-28`।
यहाँ दिए गए उदाहरण Microsoft की एजेंट लाइब्रेरी के ज़रिए toolbox को कॉल करते हैं, इसलिए वे प्रोटोकॉल संस्करण प्रिंट नहीं करते।
किसी भी `2026-07-28` व्यवहार पर भरोसा करने से पहले
[Foundry Toolbox के दस्तावेज़](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
देखें और
[पाठ 3.16 की सूची वाली स्क्रिप्ट](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
चलाएँ, जो आपके toolbox द्वारा तय किए गए संस्करण को प्रिंट करती है। प्रगति यहाँ दर्ज करें
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## आप क्या सीखेंगे

इस पाठ के अंत तक, आप यह कर सकेंगे:

- Python या .NET में ऐसा होस्टेड एजेंट चलाना, जो अपने टूल Foundry
  toolbox से प्राप्त करता हो।
- दिखाना कि `require_approval=always` अपने आप किसी टूल कॉल को नहीं रोकता, और
  पहले उपयोगकर्ता से पूछने वाली कॉलर-साइड अनुमति जाँच जोड़ना।
- किसी एजेंट को एक toolbox संस्करण पर पिन करना और बताना कि प्रमोशन कैसे काम करता है।
- बड़े toolbox के लिए टूल खोज कब चालू करनी है, यह समझाना।
- वर्णन करना कि toolbox किसी उपयोगकर्ता की ओर से डाउनस्ट्रीम टूल में कैसे साइन इन करता है।

## Toolkit, Toolbox और bridge अलग-अलग चीज़ें हैं

**Foundry Toolkit** एक VS Code एक्सटेंशन है, जो किसी
toolbox के लिए शुरुआती कोड बना सकता है। **Foundry Toolbox** इस पाठ में इस्तेमाल किया गया प्रबंधित MCP एंडपॉइंट है।
**MCP bridge** में [पाठ 5.13](../mcp-foundry-agent-integration/README.md) एक
पाठ्यक्रम का पैटर्न है, जिसमें आपका अपना कोड MCP टूल एजेंट को देता है। देखें
[तुलना तालिका](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
और इन शब्दों की शब्दावली प्रविष्टियाँ:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) और
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## उदाहरण आपस में कैसे जुड़े हैं

हर उदाहरण में दो प्रोग्राम हैं:

- एक **होस्टेड एजेंट** जो
  `http://localhost:8088`पर Responses प्रोटोकॉल उपलब्ध कराता है। यह MCP के ज़रिए आपके toolbox से जुड़ता है,
  Microsoft Entra टोकन इस्तेमाल करता है और मॉडल को टूल चुनने देता है।
- एक छोटा **कॉलर** जो एजेंट को एक सवाल भेजता है। जब एजेंट ऐसा टूल चलाना चाहता है जिसके लिए अनुमति चाहिए,
  तो कॉलर टूल का नाम और
  आर्ग्युमेंट दिखाकर आपसे `y/N` कुछ चलने से पहले पूछता है।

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

*पाठ्य विकल्प:* आप कॉलर से सवाल पूछते हैं और कॉलर उसे
होस्टेड एजेंट को भेजता है। एजेंट toolbox के टूल की सूची प्राप्त करता है। जब मॉडल ऐसा
टूल चुनता है जिसके लिए अनुमति चाहिए, तो एजेंट उसे चलाने के बजाय अनुमति का अनुरोध
लौटाता है। कॉलर आपको टूल का नाम और आर्ग्युमेंट दिखाकर `y`.
आपका जवाब माँगता है। यह उसी बातचीत में आपका जवाब वापस भेजता है। एजेंट टूल को तभी चलाता है
जब आपने अनुमति दी हो; अन्यथा वह टूल के बिना जवाब देता है।

| भाषा | होस्टेड एजेंट | कॉलर | अनुमति जाँच |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

सेटअप और चलाने के चरण यहाँ दिए गए हैं: [Python README](python/README.md) और
[.NET README](dotnet/README.md).

## अनुमति देना आपके कोड का काम है

toolbox में, आप किसी टूल को `require_approval=always`
([कॉन्फ़िगर करें require_approval के रूप में चिह्नित कर सकते हैं](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
यह सेटिंग **मेटाडेटा**. है। toolbox का MCP एंडपॉइंट **उस टूल के लिए**
`tools/call` रोक नहीं लगाता, इसलिए एजेंट बिना किसी से
पूछे भी उसे कॉल कर सकता है। सिस्टम प्रॉम्प्ट में "हमेशा पहले पूछें" जैसा वाक्य भी
कुछ लागू नहीं करता। एजेंट चलाने वाले कोड को रुकना होगा, उपयोगकर्ता से पूछना होगा और
हाँ मिलने के बाद ही आगे बढ़ना होगा। देखें
[टूल की अनुमति लागू करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

एजेंट फ़्रेमवर्क मदद करते हैं, लेकिन वे जाँच नहीं हैं:

- Python में, `FoundryToolbox` टूल का `require_approval` मेटाडेटा
  पढ़ता है, जब आप `approval_mode`सेट नहीं करते, और उस टूल की कॉल को
  `mcp_approval_request`.
- .NET में, `AddFoundryToolboxes` टूल को `always` ऐसे रैपर में लपेटता है जो
  चलाने के बजाय अनुमति का अनुरोध करते हैं।

दोनों केवल **अनुरोध** बनाते हैं। फिर भी किसी को उसे किसी व्यक्ति को दिखाना और
जवाब वापस भेजना होता है। इन उदाहरणों में यह काम कॉलर करता है, और फ़ैसला
एक छोटे से फ़ंक्शन में लिया जाता है, जिसकी जाँच आप कर सकते हैं:

- यह तभी अनुमति देता है जब आप `y` या `yes`.
- टाइप करते हैं। यह **अस्वीकार** करता है—खाली पंक्ति समेत—बाकी सब कुछ।
- यह **अस्वीकार** करता है, जब पूछने के लिए कोई मौजूद न हो (उदाहरण के लिए, इनपुट पाइप किया गया हो या
  प्रोग्राम CI में चल रहा हो).
- यह **अस्वीकार** करता है ऐसे अनुरोध को जो उसे मिला ही न हो, या जिसमें टूल का नाम न हो या
  ऐसे आर्ग्युमेंट हों जो JSON ऑब्जेक्ट न हों।
- यह जवाब को `mcp_approval_response` के रूप में, मेल खाते
  `approval_request_id`के साथ उसी बातचीत में भेजता है (`previous_response_id`).

Python (`approval.py`(संक्षिप्त रूप); पूरे संस्करण में यह भी प्रिंट होता है कि अनुरोध क्यों अस्वीकार किया गया):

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

.NET (`ApprovalGate.cs`) में भी यही नियम लागू हैं `ApprovalGate.Decide`.

> [!IMPORTANT]
> **रिस्पॉन्स स्टोरेज बंद न करें.** होस्टेड एजेंट हर लंबित अनुमति
> अनुरोध को सहेजकर रखता है, ताकि वह आपके जवाब का उससे मिलान कर सके। यदि कॉलर
> `"store": false`भेजता है, तो Python होस्ट उस स्थिति को सहेजता नहीं है और आपका
> `mcp_approval_response` मिलान नहीं किया जा सकता। उदाहरण कभी भी `store`.

Learn, `require_approval: never` का इस्तेमाल करने की सलाह देता है,
जब तक आपका रनटाइम रुकने, जवाब इकट्ठा करने और फिर से शुरू होने में सक्षम न हो। ये उदाहरण ऐसा कर सकते हैं, इसलिए वे
`always`इस्तेमाल करते रहते हैं। इसकी तुलना पाठ्यक्रम की अनुमति संबंधी अन्य सामग्री से करें:

- यहाँ अनुमति संबंधी मार्गदर्शन: [अपने क्लाइंट में LLM जोड़ें](../../03-GettingStarted/03-llm-client/README.md).
- टाइप की गई`yes` अनुमति, [पाठ 5.13](../mcp-foundry-agent-integration/README.md).
- [अनुमति देना आपके एजेंट का काम है](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  पाठ 3.16 में।
- यह [सुरक्षा मॉड्यूल](../../02-Security/README.md).

## toolbox संस्करण पिन करें

toolbox में हर बदलाव से एक नया, अपरिवर्तनीय **संस्करण**
([बनता है। toolbox संस्करण प्रबंधित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
पहला संस्करण toolbox का `default_version`बन जाता है। बाद के संस्करण एजेंटों तक तब तक
नहीं पहुँचते, जब तक आप किसी को
[डिफ़ॉल्ट पर प्रमोट](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

न करें। toolbox के दो एंडपॉइंट होते हैं
([toolbox का MCP एंडपॉइंट प्राप्त करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| भूमिका | एंडपॉइंट | व्यवहार |
| --- | --- | --- |
| उपभोक्ता | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | हमेशा वर्तमान `default_version` |
| डेवलपर | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ठीक उसी संस्करण को उपलब्ध कराता है |

वह चुनें जो आपके लिए उपयुक्त हो
([toolbox एंडपॉइंट चुनें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **डिफ़ॉल्ट का अनुसरण करें** (उपभोक्ता एंडपॉइंट)। नया संस्करण प्रमोट करने से
  बिना दोबारा डिप्लॉय किए आपके एजेंट के टूल बदल जाते हैं। दोनों उदाहरणों में यही डिफ़ॉल्ट है।
- **कोई संस्करण पिन करें** (डेवलपर एंडपॉइंट)। आपका एजेंट वही टूल इस्तेमाल करता रहेगा
  जब तक आप उसका कॉन्फ़िगरेशन नहीं बदलते। संस्करण को प्रमोट करने से पहले जाँचने के लिए, या
  बदलावों को एक समय में एक एजेंट तक पहुँचाने के लिए इसका इस्तेमाल करें।

Python उदाहरण में, `TOOLBOX_ENDPOINT` को
डेवलपर एंडपॉइंट पर सेट करके कोई संस्करण पिन करें; इसे `TOOLBOX_NAME`पर प्राथमिकता मिलती है। .NET उदाहरण
नाम वाले `AddFoundryToolboxes` का इस्तेमाल करता है, जो उपभोक्ता एंडपॉइंट से जुड़ता है
और डिफ़ॉल्ट संस्करण का अनुसरण करता है।

## बड़े toolbox में टूल ढूँढ़ें

जब toolbox में बहुत सारे टूल हों, तो उनके सभी विवरण मॉडल को भेजना
कॉन्टेक्स्ट बर्बाद करता है और गलत चुनाव की संभावना बढ़ाता है।
[टूल खोज](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
इस समस्या को हल करती है। toolbox में `{"type": "toolbox_search"}` जोड़ें या Foundry Toolkit में **टूल
खोज** चुनें। फिर `tools/list` toolbox के टूल छिपा देती है और
इसके बजाय दो सहायक टूल लौटाती है
([टूल खोज कैसे काम करती है](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` प्राकृतिक भाषा में `query` और वैकल्पिक `limit`
  ((डिफ़ॉल्ट 5, अधिकतम 10)) लेती है और सबसे उपयुक्त टूल परिभाषाएँ लौटाती है, जिन्हें
  BM25 के आधार पर क्रमबद्ध किया जाता है।
- `call_tool` खोजे गए टूल को नाम से चलाता है।

Learn, toolbox में 10–15 से अधिक टूल होने पर टूल खोज का सुझाव देता है। ज़रूरी टूल आसानी से ढूँढ़ने के लिए,
या `pin` सेट करें `additional_search_text` किसी टूल पर
([टूल खोज को बेहतर बनाएँ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

अनुमति फिर भी लागू होती है: कॉलर की जाँच में **असली** टूल का नाम और
अनुमति अनुरोध के आर्ग्युमेंट दिखते हैं, इसलिए अनुरोध को मंज़ूरी देने से पहले उन्हें ध्यान से पढ़ें।
`call_tool` टूल खोज इस्तेमाल करने के लिए उदाहरणों में कोड बदलने की ज़रूरत नहीं है।

## उपयोगकर्ता की ओर से साइन इन करें

आपका एजेंट हमेशा अपनी Entra पहचान से toolbox में साइन इन करता है (आपके
डेवलपर क्रेडेंशियल से, जब आप स्थानीय रूप से चलाते हैं)। कुछ डाउनस्ट्रीम टूल को यह भी
जानना होता है **कि कौन-सा उपयोगकर्ता** अनुरोध कर रहा है—उदाहरण के लिए, केवल उसी उपयोगकर्ता के मेल या
फ़ाइलों को पढ़ने के लिए। आप इसे टूल के **प्रोजेक्ट कनेक्शन**, में सेट करते हैं, एजेंट के
कोड में नहीं ([Microsoft Entra उपयोगकर्ता प्रतिनिधिमंडल कॉन्फ़िगर करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

कनेक्शन के लिए एक प्रमाणीकरण प्रकार चुनें
([प्रमाणीकरण प्रकार चुनें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| प्रमाणीकरण प्रकार | कौन कार्रवाई करता है | टिप्पणियाँ |
| --- | --- | --- |
| `UserEntraToken` | उपयोगकर्ता की ओर से Foundry या एजेंट की पहचान | आने वाले एजेंट अनुरोध से उपयोगकर्ता का संदर्भ इस्तेमाल करता है |
| `AgentOnBehalfOfUser` (**पूर्वावलोकन**) | उपयोगकर्ता की ओर से एजेंट की पहचान | इसके लिए आवश्यक है `AgentBlueprint` एंडपॉइंट स्कीम |
| `OAuth2` | बातचीत के दौरान उपयोगकर्ता टूल में साइन इन करता है | उपयोगकर्ता अलग OAuth सहमति देता है |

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

*पाठ्य विकल्प:* उपयोगकर्ता क्लाइंट ऐप में साइन इन करता है, जो
अनुरोध होस्टेड एजेंट को भेजता है। एजेंट अपने टोकन और अनुरोध की कॉल ID से toolbox को कॉल करता है।
toolbox टूल का कनेक्शन ढूँढ़ता है, उस उपयोगकर्ता के लिए एक
प्रतिनिधिमंडित टोकन प्राप्त करता है और डाउनस्ट्रीम टूल को कॉल करता है। टूल
केवल वही डेटा लौटाता है जिसे देखने की अनुमति उस उपयोगकर्ता को है।

इन नियमों को ध्यान में रखें:

- होस्टेड-एजेंट इंटीग्रेशन अनुरोध की कॉल ID toolbox को
  आपकी ओर से (हेडर `x-agent-foundry-call-id` के लिए भेजते हैं)। इसे कभी भी हार्ड-कोड न करें या
  किसी दूसरे अनुरोध वाली ID का दोबारा इस्तेमाल न करें।
- [OpenAPI टूल OAuth पहचान पासथ्रू का समर्थन नहीं करते](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox में भी नहीं। इनके लिए अनाम, कुंजी-आधारित या प्रबंधित पहचान वाला
  प्रमाणीकरण इस्तेमाल करें।
- दो अलग-अलग उपयोगकर्ताओं से परीक्षण करें और पुष्टि करें कि हर व्यक्ति को केवल अपना डेटा दिखे।
  टोकन या सहमति लिंक लॉग न करें।

इन अवधारणाओं के लिए देखें
[उपयोगकर्ता प्रतिनिधिमंडल के विकल्प](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
और
[एजेंट को toolbox से कनेक्ट करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## पूर्वावलोकन सुविधाएँ

ये toolbox सुविधाएँ अभी **पूर्वावलोकन**. में हैं। इनमें बदलाव हो सकता है और ये शायद हर क्षेत्र में
उपलब्ध न हों:

- **कौशल** (**पूर्वावलोकन**):
  [कौशल](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **प्रबंधित कनेक्टर** (**पूर्वावलोकन**): इनके पीछे
  [कनेक्टर नेमस्पेस](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **दीर्घकालिक कार्य** (**पूर्वावलोकन**):
  [दीर्घकालिक ऑपरेशन](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn इस सुविधा को MCP विनिर्देश से जोड़ता है `2025-11-25`। इस पाठ्यक्रम
  ने इसके साथ इसका परीक्षण नहीं किया है `2026-07-28`; देखें
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** प्रमाणीकरण (**पूर्वावलोकन**): देखें
  [उपयोगकर्ता की ओर से साइन इन करें](#sign-in-on-the-users-behalf).

नमूनों की निर्भरता किसी भी पूर्वावलोकन सुविधा पर नहीं है।

## नमूने चलाएँ

1. कम-से-कम एक टूल वाला टूलबॉक्स बनाएँ या उसका पुनः उपयोग करें। स्वीकृति जाँच को काम करते देखने के लिए
   किसी एक टूल को चिह्नित करें `require_approval=always`। अनुसरण करें
   [टूलबॉक्स एंडपॉइंट प्राप्त करें](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   पाठ 3.16 में।
2. अनुसरण करें [Python README](python/README.md) या
   [.NET README](dotnet/README.md) से सेटअप करने के लिए `.env`एजेंट शुरू करें और चलाएँ
   कॉलर।
3. ऐसा प्रश्न पूछें जिसके लिए स्वीकृति टूल की ज़रूरत हो। उत्तर दें `n` पहले और पुष्टि करें कि
   टूल नहीं चलता। फिर दोबारा पूछें और उत्तर दें `y`.
4. ऑफ़लाइन परीक्षण चलाएँ। ये Azure के बिना स्वीकृति नियमों की जाँच करते हैं।

## अन्य भाषाएँ

Microsoft टूलबॉक्स इंटीग्रेशन केवल **Python और .NET** के लिए रखता है, इसलिए इस
पाठ में TypeScript, Java या Rust के नमूने शामिल नहीं हैं। किसी अन्य भाषा
के लिए एक साधारण MCP Streamable HTTP क्लाइंट, Entra में अपना साइन-इन
`https://ai.azure.com/.default`के लिए, और होस्ट किए गए एजेंट के
रनटाइम अनुबंध का
([होस्ट किए गए एजेंट के साथ टूलबॉक्स का उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
अन्य भाषाओं के नमूनों की योजना है। वे परीक्षण की प्रतीक्षा कर रहे हैं
MCP विनिर्देश के साथ `2026-07-28`; प्रगति देखें
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम पूरा होने पर साफ़-सफ़ाई करें

आपने जो बनाया है उसे मिटा दें, ताकि उसका शुल्क देना बंद हो जाए। इसका उपयोग करें
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 या उसके बाद के संस्करण का, जिसमें `microsoft.foundry` एक्सटेंशन हो):

1. स्थानीय एजेंट रोकें (Ctrl+C) और अपनी `.env`
   फ़ाइल मिटाएँ। अगर आपने Python होस्ट चलाया था, तो उसका स्थानीय स्थिति फ़ोल्डर भी मिटा सकते हैं
   (`~/.agentserver/state_stores`, या `AGENTSERVER_STATE_ROOT`).
2. टूलबॉक्स मिटाएँ। इसके बाद उसका एंडपॉइंट काम करना बंद कर देगा:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   अगर टूलबॉक्स आपके `azure.yaml`, `azd deploy --all`
   में घोषित है, तो यह उसे फिर से बनाता है; इसे वहाँ से हटाएँ `azure.yaml` भी।
3. केवल इस पाठ के लिए बनाए गए सभी कनेक्शन मिटाएँ:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. अगर `azd` ने इस पाठ के लिए Foundry प्रोजेक्ट बनाया था, तो चलाएँ `azd down` से
   उस फ़ोल्डर में। यह प्रोजेक्ट के संसाधन समूह और उसमें मौजूद
   हर चीज़ को स्थायी रूप से मिटा देता है, इसलिए इसे किसी साझा प्रोजेक्ट पर न चलाएँ। अगर आपने
   कोई **मौजूदा** प्रोजेक्ट चुना था, तो `azd down` प्रोजेक्ट, उसका संसाधन समूह
   और आपके द्वारा तैनात कोई भी होस्ट किया गया एजेंट वहीं रहने देता है; जिनकी अब ज़रूरत नहीं है उन्हें
   अलग से (उदाहरण के लिए, Foundry पोर्टल में).
5. अगर आपने केवल इस पाठ के लिए संसाधन समूह बनाया था, तो आप उसे इसके बजाय
   Azure पोर्टल में मिटा सकते हैं।

देखें [संसाधनों की सफ़ाई करें](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## समस्या निवारण

| लक्षण | क्या जाँचें |
| --- | --- |
| सेटिंग गायब होने की त्रुटि के साथ एजेंट बंद हो जाता है | कॉपी करें `.env.example` में `.env` और हर मान भरें। |
| टूलबॉक्स से HTTP 401 या 403 | फिर से साइन इन करें `az login`और प्रोजेक्ट पर अपनी भूमिका जाँचें। देखें [एजेंट को टूलबॉक्स से प्रमाणित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| एजेंट शुरू होता है, लेकिन उसके पास कोई टूल नहीं है | जाँचें `TOOLBOX_NAME` और यह भी कि डिफ़ॉल्ट संस्करण में टूल हैं। देखें [कनेक्शन की समस्या का निवारण करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| स्वीकृति का संकेत नहीं दिखाई देता | इस टूल को चिह्नित नहीं किया गया है `require_approval=always` उस संस्करण में जिसका आपका एजेंट उपयोग करता है। संस्करण जाँचें या उसे पिन करें। |
| स्वीकृति वाला उत्तर अस्वीकार कर दिया जाता है | कॉलर ने उत्तर नई बातचीत में भेजा, या स्टोरेज बंद था। इसे इसके साथ भेजें `previous_response_id` और सेट न करें `store` को `false`. |
| कॉलर बिना पूछे ही अस्वीकार कर देता है | इनपुट इंटरैक्टिव नहीं है (पाइप किया गया या CI)। कॉलर को टर्मिनल में चलाएँ। |
| कोई और समस्या | देखें [पाठ 3.16 का समस्या निवारण](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) और [समस्या निवारण करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)। सहायता अनुरोधों में कभी भी टोकन शामिल न करें। |

## अपनी समझ जाँचें

1. किसी टूल को चिह्नित किया गया है `require_approval=always`। बिना स्वीकृति के कॉल को कौन रोकता है?
   *आपका कोड: कॉलर उपयोगकर्ता से पूछता है और केवल स्पष्ट हाँ को स्वीकृति मानता है।
   टूलबॉक्स एंडपॉइंट कॉल को ब्लॉक नहीं करता.*
2. आपका कॉलर CI में चलता है और वहाँ कोई टर्मिनल नहीं है। स्वीकृति जाँच को क्या करना चाहिए?
   *कॉल अस्वीकार करें.*
3. आपने टूलबॉक्स का संस्करण 3 बनाया, लेकिन एजेंट अब भी संस्करण 2 का उपयोग करते हैं। क्यों?
   *संस्करण 3 को डिफ़ॉल्ट के रूप में प्रचारित नहीं किया गया है। इसे प्रचारित करें, या एजेंटों को इस पर पिन करें
   संस्करण 3 का डेवलपर एंडपॉइंट.*
4. टूल खोज कब चालू करनी चाहिए? *जब टूलबॉक्स में कई टूल हों (सीखने के लिए
   10–15 से अधिक का सुझाव देता है).*

## सारांश और अगला कदम

आपने एक होस्ट किया गया एजेंट चलाया, जो अपने टूल Foundry टूलबॉक्स से प्राप्त करता है, और
टूलबॉक्स द्वारा इसे लागू न किए जाने के कारण आपने अपने कोड में स्वीकृति जाँच जोड़ी
`require_approval`। आपने यह भी देखा कि संस्करणों को कैसे पिन करें, बड़े टूलबॉक्स में कैसे खोजें,
और किसी उपयोगकर्ता की ओर से साइन इन कैसे करें। याद रखें कि [साफ़-सफ़ाई करें](#clean-up-when-you-finish),
और फिर लौटें [उन्नत विषयों के अवलोकन पर](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->