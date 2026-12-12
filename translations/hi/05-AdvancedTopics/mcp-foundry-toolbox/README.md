# Foundry Toolbox के साथ होस्ट किया गया एजेंट बनाएँ

**वैकल्पिक – क्लाउड आवश्यक.** यह पाठ निःशुल्क शुरुआती ट्रैक का हिस्सा नहीं है।

**चरण 5 · उन्नत · वैकल्पिक.** **अनुमानित समय:** 60–90 मिनट,
क्लाउड प्रावधान के समय को छोड़कर। **पूर्वापेक्षा:**
[Foundry Toolbox क्या है?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(पाठ 3.16) और
[Foundry एजेंटों के साथ MCP एकीकृत करें](../mcp-foundry-agent-integration/README.md)
(पाठ 5.13).

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधन).** आपको Azure सदस्यता, एक
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> प्रोजेक्ट, जिसमें एक toolbox और परिनियोजित मॉडल हो। इन संसाधनों के मौजूद रहने के दौरान इनकी लागत हो सकती है
> । अगर आप निःशुल्क शुरुआती ट्रैक का अनुसरण कर रहे हैं, तो इस पाठ को छोड़ दें
> ; पाठ्यक्रम के आगे के किसी भी हिस्से के लिए इसकी आवश्यकता नहीं है। पूरा होने पर, निर्देशों का पालन करें
> [पूरा होने पर साफ़-सफ़ाई करें](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्ट किए गए एंडपॉइंट से जुड़ी चेतावनी:** यह लक्ष्य इस पाठ्यक्रम के स्थानीय कोड और
टूलिंग पर लागू होता है, Microsoft की होस्ट की गई सेवा पर नहीं। यह पाठ इस बात की पुष्टि नहीं करता कि होस्ट किया गया Foundry Toolbox एंडपॉइंट MCP का कौन-सा
संशोधन बोलता है, और पाठ्यक्रम ने उस एंडपॉइंट का परीक्षण
इसके विरुद्ध नहीं किया है `2026-07-28`। यहाँ दिए नमूने toolbox को
Microsoft की एजेंट लाइब्रेरी के ज़रिए कॉल करते हैं, इसलिए वे प्रोटोकॉल संस्करण नहीं दिखाते।
किसी भी `2026-07-28` व्यवहार पर भरोसा करने से पहले, जाँचें
[Foundry Toolbox का दस्तावेज़](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
और चलाएँ
[पाठ 3.16 की सूची स्क्रिप्ट](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
जो वह संस्करण दिखाती है जिस पर आपका toolbox सहमति करता है। प्रगति यहाँ ट्रैक करें
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## आप क्या सीखेंगे

इस पाठ के अंत तक, आप यह कर सकेंगे:

- Python या .NET में ऐसा होस्ट किया गया एजेंट चलाना, जो अपने टूल Foundry
  toolbox से प्राप्त करता है।
- दिखाना कि `require_approval=always` अपने आप किसी टूल कॉल को नहीं रोकता, और
  कॉलर की तरफ़ से अनुमोदन जाँच जोड़ना, जो पहले उपयोगकर्ता से पूछती है।
- किसी एजेंट को एक toolbox संस्करण पर पिन करना और समझाना कि उसे आगे बढ़ाना कैसे काम करता है।
- समझाना कि बड़े toolbox के लिए टूल खोज कब चालू करनी चाहिए।
- वर्णन करना कि toolbox किसी उपयोगकर्ता की ओर से डाउनस्ट्रीम टूल में कैसे साइन इन करता है।

## Toolkit, Toolbox और bridge अलग-अलग चीज़ें हैं

**Foundry Toolkit** एक VS Code एक्सटेंशन है, जो इसके लिए शुरुआती कोड बना सकता है
toolbox। **Foundry Toolbox** यह प्रबंधित MCP एंडपॉइंट है जिसका उपयोग यह पाठ करता है।
**MCP bridge** में [पाठ 5.13](../mcp-foundry-agent-integration/README.md) एक
पाठ्यक्रम का पैटर्न है, जिसमें आपका अपना कोड MCP टूल एजेंट को देता है। देखें
[तुलना तालिका](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
और शब्दावली में दी गई प्रविष्टियाँ
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) और
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## नमूना कैसे काम करता है

हर नमूने में दो प्रोग्राम हैं:

- एक **होस्ट किया गया एजेंट** जो Responses प्रोटोकॉल को इस पर उपलब्ध कराता है
  `http://localhost:8088`। यह MCP के ज़रिए आपके toolbox से जुड़ता है और
  Microsoft Entra टोकन का उपयोग करके मॉडल को टूल चुनने देता है।
- एक छोटा **कॉलर** जो एजेंट को प्रश्न भेजता है। जब एजेंट ऐसा टूल चलाना चाहता है
  जिसके लिए अनुमोदन चाहिए, तो कॉलर टूल का नाम और
  तर्क दिखाता है और आपसे पूछता है `y/N` कि कुछ भी चलने से पहले अनुमति देते हैं या नहीं।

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

*पाठ्य रूप:* आप कॉलर से एक प्रश्न पूछते हैं, और कॉलर उसे
होस्ट किए गए एजेंट को भेजता है। एजेंट toolbox के टूल सूचीबद्ध करता है। जब मॉडल ऐसा टूल चुनता है
जिसके लिए अनुमोदन चाहिए, तो एजेंट उसे कॉल करने के बजाय अनुमोदन अनुरोध लौटाता है।
कॉलर आपको टूल का नाम और तर्क दिखाता है और अनुमति माँगता है। `y`.
यह उसी बातचीत में आपका उत्तर वापस भेजता है। एजेंट टूल को तभी कॉल करता है
जब आपने अनुमति दी हो; अन्यथा वह टूल के बिना उत्तर देता है।

| भाषा | होस्ट किया गया एजेंट | कॉलर | अनुमोदन जाँच |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

सेटअप और चलाने के निर्देश यहाँ हैं [Python README](python/README.md) और
[.NET README](dotnet/README.md).

## अनुमोदन की ज़िम्मेदारी आपके कोड की है

toolbox में, आप किसी टूल को इस रूप में चिह्नित कर सकते हैं `require_approval=always`
([कॉन्फ़िगर करें require_approval किसी टूल पर](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
यह सेटिंग **मेटाडेटा है**. toolbox का MCP एंडपॉइंट **रोकता नहीं है**
`tools/call` उस टूल के लिए, इसलिए एजेंट उसे किसी से पूछे बिना भी कॉल कर सकता है। सिस्टम प्रॉम्प्ट में लिखा कोई वाक्य, जैसे “हमेशा पहले पूछें”,
कुछ भी लागू नहीं करता। एजेंट चलाने वाले कोड को रुकना, उपयोगकर्ता से पूछना और
हाँ मिलने के बाद ही आगे बढ़ना होगा। देखें
टूल अनुमोदन लागू करें
[एजेंट फ़्रेमवर्क मदद करते हैं, लेकिन वे जाँच नहीं हैं:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Python में,

- टूल का `FoundryToolbox` पढ़ता है `require_approval` मेटाडेटा
  जब आप सेट नहीं करते `approval_mode`, और उस टूल की कॉल को एक
  `mcp_approval_request`.
- .NET में, `AddFoundryToolboxes` लपेटता है `always` टूल को ताकि वे एक
  चलाने के बजाय अनुमोदन अनुरोध दें।

दोनों केवल **बनाते** अनुरोध हैं। फिर भी किसी को इसे किसी व्यक्ति को दिखाना
और उत्तर वापस भेजना होता है। इन नमूनों में यह काम कॉलर करता है, और निर्णय
एक छोटे फ़ंक्शन से लिया जाता है, जिसका परीक्षण आप कर सकते हैं:

- यह तभी अनुमति देता है जब आप लिखें `y` या `yes`.
- यह **अस्वीकार करता है** बाकी सब कुछ, खाली पंक्ति समेत।
- यह **अस्वीकार करता है** जब पूछने के लिए कोई मौजूद न हो (उदाहरण के लिए, इनपुट पाइप किया गया हो या
  प्रोग्राम CI में चल रहा हो).
- यह **अस्वीकार करता है** ऐसा अनुरोध जो इसे मिला ही न हो, या जिसमें टूल का नाम न हो या
  तर्क JSON ऑब्जेक्ट न हों।
- यह उत्तर को एक `mcp_approval_response` के रूप में, मिलते-जुलते
  `approval_request_id`के साथ, उसी बातचीत में भेजता है (`previous_response_id`).

Python (`approval.py`, संक्षिप्त रूप; पूरा संस्करण यह भी दिखाता है कि उसने क्यों अस्वीकार किया):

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

.NET (`ApprovalGate.cs`) में समान नियमों का पालन करता है `ApprovalGate.Decide`.

> [!IMPORTANT]
> **प्रतिक्रिया संग्रहण बंद न करें.** होस्ट किया गया एजेंट हर लंबित
> अनुमोदन अनुरोध को सहेजता है, ताकि वह आपके उत्तर का मिलान उससे कर सके। अगर कॉलर भेजता है
> `"store": false`, तो Python होस्ट वह स्थिति सहेजता नहीं है, और आपका
> `mcp_approval_response` उससे मिलान नहीं किया जा सकता। नमूने कभी भी सेट नहीं करते `store`.

Learn उपयोग करने की सलाह देता है `require_approval: never` जब तक आपका रनटाइम रुकने,
उत्तर लेने और फिर से शुरू करने में सक्षम न हो। ये नमूने ऐसा कर सकते हैं, इसलिए वे
`always`को बनाए रखते हैं। इसकी तुलना पाठ्यक्रम की अन्य अनुमोदन सामग्री से करें:

- यहाँ दिए अनुमोदन निर्देश [अपने क्लाइंट में LLM जोड़ें](../../03-GettingStarted/03-llm-client/README.md).
- टाइप किया हुआ-`yes` अनुमोदन, यहाँ [पाठ 5.13](../mcp-foundry-agent-integration/README.md).
- [अनुमोदन की ज़िम्मेदारी आपके एजेंट की है](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  पाठ 3.16 में।
- यह [सुरक्षा मॉड्यूल](../../02-Security/README.md).

## toolbox संस्करण पिन करें

toolbox में हर बदलाव एक नया, अपरिवर्तनीय **संस्करण बनाता है**
([toolbox संस्करण प्रबंधित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
पहला संस्करण toolbox का `default_version`बन जाता है। बाद के संस्करण एजेंटों तक तब तक नहीं
पहुँचते, जब तक आप किसी एक को
[डिफ़ॉल्ट के रूप में आगे नहीं बढ़ाते](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox के दो एंडपॉइंट होते हैं
([toolbox MCP एंडपॉइंट प्राप्त करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| भूमिका | एंडपॉइंट | व्यवहार |
| --- | --- | --- |
| उपभोक्ता | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | हमेशा मौजूदा संस्करण उपलब्ध कराता है `default_version` |
| डेवलपर | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ठीक वही संस्करण उपलब्ध कराता है |

अपनी ज़रूरत के अनुसार चुनें
([toolbox एंडपॉइंट चुनें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **डिफ़ॉल्ट का अनुसरण करें** (उपभोक्ता एंडपॉइंट). नया संस्करण आगे बढ़ाने से बदलाव होता है
  आपके एजेंट के टूल में, बिना दोबारा परिनियोजन किए। दोनों नमूने डिफ़ॉल्ट रूप से ऐसा करते हैं।
- **एक संस्करण पिन करें** (डेवलपर एंडपॉइंट)। आपका एजेंट उन्हीं टूल का उपयोग करता रहेगा
  जब तक आप उसका कॉन्फ़िगरेशन नहीं बदलते। किसी संस्करण को आगे बढ़ाने से पहले उसका परीक्षण करने के लिए इसका उपयोग करें, या
  बदलावों को एक-एक करके एजेंट तक पहुँचाने के लिए।

Python नमूने में, इसे सेट करके एक संस्करण पिन करें `TOOLBOX_ENDPOINT` को
डेवलपर एंडपॉइंट पर; इसे प्राथमिकता मिलती है `TOOLBOX_NAME`से। .NET नमूना
उपयोग करता है `AddFoundryToolboxes` toolbox नाम के साथ, जो उपभोक्ता एंडपॉइंट से जुड़ता है
और डिफ़ॉल्ट संस्करण का अनुसरण करता है।

## बड़े toolbox में टूल ढूँढ़ें

जब toolbox में बहुत सारे टूल हों, तो उनके सभी विवरण मॉडल को भेजने से
कॉन्टेक्स्ट बर्बाद होता है और गलत चुनाव होने की संभावना बढ़ती है।
[टूल खोज](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
इस समस्या को हल करती है। toolbox में जोड़ें `{"type": "toolbox_search"}` या चुनें **टूल
खोज** Foundry Toolkit में। फिर `tools/list` toolbox के टूल छिपा देती है और
इसके बजाय दो सहायक टूल लौटाती है
([टूल खोज कैसे काम करती है](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` एक प्राकृतिक भाषा का `query` और एक वैकल्पिक `limit`
  (डिफ़ॉल्ट 5, अधिकतम 10) लेती है और सबसे उपयुक्त टूल परिभाषाएँ लौटाती है,
  जिन्हें BM25 के अनुसार क्रमबद्ध किया जाता है।
- `call_tool` खोजे गए टूल को नाम से चलाता है।

Learn सुझाव देता है कि जब toolbox में 10–15 से अधिक टूल हों, तो टूल खोज का उपयोग करें। महत्वपूर्ण टूल आसानी से ढूँढ़ने के लिए, सेट करें
या `pin` किसी टूल पर `additional_search_text` ।
([टूल खोज को बेहतर बनाएँ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

अनुमोदन फिर भी लागू होता है: कॉलर की जाँच में **वास्तविक** टूल का नाम और
अनुमोदन अनुरोध के तर्क दिखते हैं, इसलिए अनुमति देने से पहले उन्हें ध्यान से पढ़ें।
`call_tool` टूल खोज का उपयोग करने के लिए नमूनों में कोड बदलने की ज़रूरत नहीं है।

## उपयोगकर्ता की ओर से साइन इन करें

आपका एजेंट हमेशा अपनी Entra पहचान के साथ toolbox में साइन इन करता है (आपके
डेवलपर क्रेडेंशियल के साथ, जब आप स्थानीय रूप से चलाते हैं)। कुछ डाउनस्ट्रीम टूल को यह भी
जानना होता है **कि कौन-सा उपयोगकर्ता** अनुरोध कर रहा है; उदाहरण के लिए, केवल उसी उपयोगकर्ता के मेल या
फ़ाइलों को पढ़ने के लिए। आप यह टूल के **प्रोजेक्ट कनेक्शन**, पर सेट करते हैं, एजेंट के
कोड में नहीं ([Microsoft Entra उपयोगकर्ता प्रतिनिधिमंडल कॉन्फ़िगर करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

कनेक्शन के लिए प्रमाणीकरण प्रकार चुनें
([प्रमाणीकरण प्रकार चुनें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| प्रमाणीकरण प्रकार | कौन कार्रवाई करता है | टिप्पणियाँ |
| --- | --- | --- |
| `UserEntraToken` | Foundry या एजेंट की पहचान, उपयोगकर्ता की ओर से | आने वाले एजेंट अनुरोध से उपयोगकर्ता का संदर्भ इस्तेमाल करता है |
| `AgentOnBehalfOfUser` (**पूर्वावलोकन**) | एजेंट की पहचान, उपयोगकर्ता की ओर से | इसके लिए आवश्यक है `AgentBlueprint` एंडपॉइंट स्कीम |
| `OAuth2` | बातचीत के दौरान उपयोगकर्ता टूल में साइन इन करता है | उपयोगकर्ता अलग से OAuth सहमति देता है |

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

*पाठ्य रूप:* उपयोगकर्ता क्लाइंट ऐप में साइन इन करता है, जो
अनुरोध होस्ट किए गए एजेंट को भेजता है। एजेंट अपने टोकन और अनुरोध की
कॉल ID के साथ toolbox को कॉल करता है। toolbox टूल का कनेक्शन ढूँढ़ता है, उस उपयोगकर्ता के लिए
प्रतिनिधिकृत टोकन प्राप्त करता है और डाउनस्ट्रीम टूल को कॉल करता है। टूल
केवल वही डेटा लौटाता है जिसे देखने की अनुमति उस उपयोगकर्ता को है।

ये नियम याद रखें:

- होस्ट किए गए एजेंट इंटीग्रेशन अनुरोध की कॉल ID toolbox को आपके
  लिए भेजते हैं (हेडर `x-agent-foundry-call-id` में)। इसे कभी हार्ड-कोड न करें या दोबारा इस्तेमाल न करें
  किसी दूसरे अनुरोध से।
- [OpenAPI टूल OAuth पहचान पासथ्रू का समर्थन नहीं करते](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox में भी नहीं। उनके लिए अनाम, कुंजी-आधारित या प्रबंधित पहचान वाला
  प्रमाणीकरण इस्तेमाल करें।
- दो अलग-अलग उपयोगकर्ताओं के साथ परीक्षण करें और पुष्टि करें कि हर उपयोगकर्ता केवल अपना डेटा देखता है।
  टोकन या सहमति लिंक लॉग न करें।

इन अवधारणाओं के लिए देखें
[उपयोगकर्ता प्रतिनिधिमंडल के विकल्प](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
और
[एजेंट को toolbox से कनेक्ट करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## पूर्वावलोकन सुविधाएँ

ये toolbox सुविधाएँ **पूर्वावलोकन में हैं**. ये बदल सकती हैं और शायद
हर क्षेत्र में उपलब्ध न हों:

- **कौशल** (**पूर्वावलोकन**):
  [कौशल](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **प्रबंधित कनेक्टर** (**पूर्वावलोकन**): इनके द्वारा संचालित प्रबंधित MCP सर्वर
  [कनेक्टर नेमस्पेस](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **लंबे समय तक चलने वाले कार्य** (**पूर्वावलोकन**):
  [लंबे समय तक चलने वाले ऑपरेशन](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn इस सुविधा को MCP विनिर्देश से जोड़ता है `2025-11-25`। इस पाठ्यक्रम
  ने इसके साथ इसका परीक्षण नहीं किया है `2026-07-28`; देखें
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** प्रमाणीकरण (**पूर्वावलोकन**): देखें
  [उपयोगकर्ता की ओर से साइन इन करें](#sign-in-on-the-users-behalf).

इन नमूनों में किसी भी पूर्वावलोकन सुविधा पर निर्भरता नहीं है।

## नमूने चलाएँ

1. कम से कम एक टूल वाला toolbox बनाएँ या मौजूदा toolbox का उपयोग करें। स्वीकृति जाँच को काम करते हुए देखने के लिए
   एक टूल को चिह्नित करें `require_approval=always`। इसका पालन करें
   [toolbox का एंडपॉइंट प्राप्त करें](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   पाठ 3.16 में।
2. इनका पालन करें [Python README](python/README.md) या
   [.NET README](dotnet/README.md) से सेटअप करने के लिए `.env`, एजेंट शुरू करें और चलाएँ
   कॉलर।
3. ऐसा प्रश्न पूछें जिसके लिए स्वीकृति टूल की ज़रूरत हो। उत्तर दें `n` पहले, और पुष्टि करें कि
   टूल नहीं चलता। फिर दोबारा पूछें और उत्तर दें `y`.
4. ऑफ़लाइन परीक्षण चलाएँ। ये Azure के बिना स्वीकृति नियमों की जाँच करते हैं।

## अन्य भाषाएँ

Microsoft इनके लिए toolbox इंटीग्रेशन का रखरखाव करता है **Python और .NET** केवल, इसलिए इस
पाठ में TypeScript, Java या Rust के नमूने शामिल नहीं हैं। किसी अन्य भाषा
के लिए साधारण MCP Streamable HTTP क्लाइंट, अपना Entra साइन-इन
`https://ai.azure.com/.default`के लिए, और होस्ट किए गए एजेंट के अपने कार्यान्वयन की ज़रूरत होगी
रनटाइम अनुबंध
([होस्ट किए गए एजेंट के साथ toolbox का उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
अन्य भाषाओं के नमूनों की योजना है। वे इसके साथ परीक्षण की प्रतीक्षा कर रहे हैं
MCP विनिर्देश `2026-07-28`; प्रगति यहाँ देखें
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम पूरा होने पर संसाधन साफ़ करें

आपने जो बनाया है उसे हटाएँ, ताकि उसके लिए भुगतान न करना पड़े। इसका उपयोग करें
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 या उसके बाद के संस्करण के साथ `microsoft.foundry` एक्सटेंशन):

1. स्थानीय एजेंट रोकें (Ctrl+C) और अपनी `.env`
   फ़ाइल हटाएँ। यदि आपने Python होस्ट चलाया था, तो आप उसका स्थानीय स्थिति फ़ोल्डर भी हटा सकते हैं
   (`~/.agentserver/state_stores`, या इसमें मौजूद फ़ोल्डर `AGENTSERVER_STATE_ROOT`).
2. toolbox हटाएँ। इसके बाद उसका एंडपॉइंट काम नहीं करेगा:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   यदि toolbox आपके में घोषित है `azure.yaml`, `azd deploy --all`
   उसे फिर से बनाता है; इसे वहाँ से भी हटाएँ `azure.yaml` भी।
3. इस पाठ के लिए केवल बनाए गए किसी भी कनेक्शन को हटाएँ:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. यदि `azd` ने इस पाठ के लिए Foundry प्रोजेक्ट बनाया था, तो चलाएँ `azd down` से
   उस फ़ोल्डर में। इससे प्रोजेक्ट का संसाधन समूह और उसमें मौजूद
   सब कुछ स्थायी रूप से हट जाता है, इसलिए इसे साझा प्रोजेक्ट पर न चलाएँ। यदि आपने
   कोई **मौजूदा** प्रोजेक्ट चुना था, तो `azd down` प्रोजेक्ट, उसका संसाधन समूह
   और आपके द्वारा तैनात कोई भी होस्ट किया गया एजेंट वहीं छोड़ देता है; जिनकी अब ज़रूरत न हो, उन्हें
   अलग से (उदाहरण के लिए, Foundry पोर्टल में).
5. यदि आपने केवल इस पाठ के लिए कोई संसाधन समूह बनाया था, तो आप उसे इसके बजाय
   Azure पोर्टल में हटा सकते हैं।

देखें [संसाधन साफ़ करें](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## समस्या निवारण

| लक्षण | क्या जाँचें |
| --- | --- |
| सेटिंग अनुपलब्ध होने की त्रुटि के साथ एजेंट बंद हो जाता है | कॉपी करें `.env.example` में `.env` और हर मान भरें। |
| toolbox से HTTP 401 या 403 त्रुटि | फिर से साइन इन करें `az login`, और प्रोजेक्ट में अपनी भूमिका जाँचें। देखें [एजेंट को toolbox से प्रमाणित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| एजेंट शुरू होता है, लेकिन उसके पास कोई टूल नहीं है | जाँचें `TOOLBOX_NAME` और पुष्टि करें कि डिफ़ॉल्ट संस्करण में टूल मौजूद हैं। देखें [कनेक्शन की समस्या का निवारण करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| स्वीकृति प्रॉम्प्ट दिखाई नहीं देता | टूल को चिह्नित नहीं किया गया है `require_approval=always` उस संस्करण में जिसका आपका एजेंट उपयोग करता है। संस्करण जाँचें या उसे पिन करें। |
| स्वीकृति उत्तर अस्वीकार किया जाता है | कॉलर ने उत्तर एक नई बातचीत में भेजा, या स्टोरेज बंद था। इसे इसके साथ भेजें `previous_response_id` और `store` को इस पर सेट न करें `false`. |
| कॉलर पूछे बिना ही अस्वीकार करता है | इनपुट इंटरैक्टिव नहीं है (पाइप किया गया या CI)। कॉलर को टर्मिनल में चलाएँ। |
| कुछ और | देखें [पाठ 3.16 का समस्या निवारण](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) और [समस्या निवारण करें](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)। सहायता अनुरोधों में कभी भी टोकन शामिल न करें। |

## अपनी समझ जाँचें

1. किसी टूल को चिह्नित किया गया है `require_approval=always`। बिना स्वीकृति वाली कॉल को कौन रोकता है?
   *आपका कोड: कॉलर उपयोगकर्ता से पूछता है और केवल स्पष्ट ‘हाँ’ मिलने पर ही अनुमति देता है।
   toolbox एंडपॉइंट कॉल को नहीं रोकता.*
2. आपका कॉलर बिना टर्मिनल वाले CI में चलता है। स्वीकृति जाँच को क्या करना चाहिए?
   *कॉल अस्वीकार करें.*
3. आपने toolbox का संस्करण 3 बनाया, लेकिन एजेंट अभी भी संस्करण 2 का उपयोग करते हैं। ऐसा क्यों?
   *संस्करण 3 को डिफ़ॉल्ट के रूप में प्रमोट नहीं किया गया है। इसे प्रमोट करें या एजेंट को इस पर पिन करें
   संस्करण 3 डेवलपर एंडपॉइंट.*
4. टूल खोज कब चालू करनी चाहिए? *जब toolbox में कई टूल हों (सीखें
   10–15 से अधिक का सुझाव देता है).*

## सारांश और अगला चरण

आपने एक होस्ट किया गया एजेंट चलाया, जो Foundry toolbox से अपने टूल प्राप्त करता है, और आपने
अपने कोड में स्वीकृति जाँच जोड़ी, क्योंकि toolbox इसे लागू नहीं करता
`require_approval`। आपने यह भी देखा कि संस्करणों को कैसे पिन करें, बड़े toolbox में खोज कैसे करें,
और उपयोगकर्ता की ओर से साइन इन कैसे करें। याद रखें कि [संसाधन साफ़ करें](#clean-up-when-you-finish),
और फिर लौटें [उन्नत विषयों के अवलोकन](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->