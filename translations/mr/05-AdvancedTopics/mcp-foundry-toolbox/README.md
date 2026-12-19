# Foundry Toolbox वापरून होस्टेड एजंट तयार करा

**ऐच्छिक – क्लाउड आवश्यक.** हा धडा विनामूल्य नवशिक्या अभ्यासक्रमाचा भाग नाही.

**टप्पा 5 · प्रगत · ऐच्छिक.** **नियोजनासाठी अंदाज:** 60–90 मिनिटे,
क्लाउडची तरतूद करण्याचा वेळ वगळून. **पूर्वअट:**
[Foundry Toolbox म्हणजे काय?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(धडा 3.16) आणि
[Foundry एजंट्ससोबत MCP समाकलित करा](../mcp-foundry-agent-integration/README.md)
(धडा 5.13).

> [!WARNING]
> **Azure आवश्यक (सशुल्क संसाधने).** तुमच्याकडे Azure सदस्यता, एक
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox असलेला प्रकल्प आणि उपयोजित मॉडेल असणे आवश्यक आहे. ही संसाधने अस्तित्वात असताना त्यांचा खर्च होऊ शकतो
> हा विनामूल्य नवशिक्या अभ्यासक्रम करत असल्यास हा धडा वगळा;
> अभ्यासक्रमातील पुढील कशावरही हा अवलंबून नाही. पूर्ण झाल्यावर, पुढील सूचनांचे पालन करा
> [पूर्ण झाल्यावर संसाधने साफ करा](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> या धड्यात वापरलेली आवृत्ती [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**होस्टेड एंडपॉइंटबद्दल महत्त्वाची सूचना:** ही आवृत्ती या अभ्यासक्रमातील स्थानिक कोड आणि
साधनांनाच लागू होते; Microsoft च्या होस्टेड सेवेला नाही. होस्टेड Foundry Toolbox एंडपॉइंट कोणती MCP
आवृत्ती वापरतो याची या धड्यात खात्री दिलेली नाही, तसेच अभ्यासक्रमाने त्या एंडपॉइंटची
चाचणी केलेली नाही `2026-07-28`. नमुन्यांमध्ये toolbox ला कॉल करण्यासाठी
Microsoft च्या एजंट लायब्ररी वापरल्या आहेत, त्यामुळे ते प्रोटोकॉल आवृत्ती दाखवत नाहीत.
कोणत्याही `2026-07-28` वर्तनावर अवलंबून राहण्यापूर्वी,
[Foundry Toolbox दस्तऐवज](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
पाहा आणि
[धडा 3.16 मधील यादीची स्क्रिप्ट](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
चालवा; ती तुमचा toolbox ज्या आवृत्तीवर सहमती करतो ती दाखवते. प्रगतीचा मागोवा घ्या
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## तुम्ही काय शिकाल

हा धडा पूर्ण झाल्यावर, तुम्हाला पुढील गोष्टी करता येतील:

- Foundry
  toolbox मधून साधने मिळवणारा होस्टेड एजंट Python किंवा .NET मध्ये चालवणे.
- हे दाखवणे की `require_approval=always` स्वतःहून साधनाचा कॉल थांबवत नाही, आणि
  वापरकर्त्याला आधी विचारणारी कॉलर-साइड मंजुरी तपासणी जोडणे.
- एजंटला एका toolbox आवृत्तीशी जोडून ठेवणे आणि आवृत्ती पुढे कशी आणली जाते हे समजावणे.
- मोठ्या toolbox साठी साधन शोध कधी सुरू करायचे हे समजावणे.
- वापरकर्त्याच्या वतीने डाउनस्ट्रीम साधनात toolbox कसे साइन इन करते हे वर्णन करणे.

## Toolkit, Toolbox आणि bridge या वेगवेगळ्या गोष्टी आहेत

**Foundry Toolkit** हा VS Code विस्तार आहे, जो सुरुवातीचा कोड तयार करू शकतो
toolbox साठी. **Foundry Toolbox** हा या धड्यात वापरलेला व्यवस्थापित MCP एंडपॉइंट आहे. The
**MCP bridge** मधील [धडा 5.13](../mcp-foundry-agent-integration/README.md) हा
अभ्यासक्रमातील असा नमुना आहे ज्यात तुमचा स्वतःचा कोड MCP साधने एजंटकडे पाठवतो. पाहा
[तुलना तक्ता](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
आणि यांसाठीच्या शब्दकोश नोंदी
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) आणि
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## नमुना एकत्र कसा काम करतो

प्रत्येक नमुन्यात दोन प्रोग्राम आहेत:

- एक **होस्टेड एजंट** जो Responses प्रोटोकॉल चालवतो
  `http://localhost:8088`. तो तुमच्या toolbox शी MCP द्वारे जोडतो, यासाठी
  Microsoft Entra टोकन वापरतो आणि मॉडेलला साधने निवडू देतो.
- एक छोटा **कॉलर** जो एजंटला प्रश्न पाठवतो. एजंटला मंजुरी आवश्यक असलेले साधन
  चालवायचे असल्यास, कॉलर साधनाचे नाव आणि
  युक्तिवाद दाखवतो आणि तुम्हाला विचारतो `y/N` काहीही चालवण्यापूर्वी.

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

*मजकूर पर्याय:* तुम्ही कॉलरला प्रश्न विचारता आणि कॉलर तो
होस्टेड एजंटकडे पाठवतो. एजंट toolbox मधील साधनांची यादी घेतो. मॉडेलने मंजुरी आवश्यक असलेले
साधन निवडल्यास, एजंट ते कॉल करण्याऐवजी मंजुरीची विनंती परत करतो.
कॉलर साधनाचे नाव आणि युक्तिवाद दाखवतो आणि तुमची `y`.
संमती मागतो. तो तुमचे उत्तर त्याच संभाषणात परत पाठवतो. तुम्ही मंजुरी दिली तरच एजंट साधन कॉल करतो;
अन्यथा तो साधन न वापरता उत्तर देतो.

| भाषा | होस्टेड एजंट | कॉलर | मंजुरी तपासणी |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

सेटअप आणि चालवण्याच्या सूचना येथे आहेत: [Python README](python/README.md) आणि
[.NET README](dotnet/README.md).

## मंजुरीची जबाबदारी तुमच्या कोडची आहे

toolbox मध्ये, तुम्ही एखाद्या साधनावर `require_approval=always`
([कॉन्फिगर करा require_approval अशी खूण करू शकता](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ही सेटिंग म्हणजे **मेटाडेटा**. toolbox MCP एंडपॉइंट **अडवत नाही**
`tools/call` त्या साधनासाठीचे कॉल, त्यामुळे एजंट कोणालाही न
विचारता ते साधन कॉल करू शकतो. “नेहमी आधी विचारा” असे सिस्टम प्रॉम्प्टमधील वाक्य
देखील काही अंमलात आणत नाही. एजंट चालवणाऱ्या कोडने थांबून वापरकर्त्याला विचारले
पाहिजे आणि होकार मिळाल्यावरच पुढे सुरू केले पाहिजे. पाहा
[साधन मंजुरी लागू करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

एजंट फ्रेमवर्क मदत करतात, पण ती तपासणी करत नाहीत:

- Python मध्ये, `FoundryToolbox` साधनाचे `require_approval` मेटाडेटा
  तुम्ही सेट केले नसल्यास वाचते `approval_mode`आणि त्या साधनाचा कॉल मंजुरीच्या विनंतीत रूपांतरित करते.
  `mcp_approval_request`.
- .NET मध्ये, `AddFoundryToolboxes` साधनांना `always` गुंडाळते, जेणेकरून ती
  चालण्याऐवजी मंजुरीची विनंती तयार करतात.

दोन्ही फक्त **तयार** विनंती करतात. तरीही ती एखाद्या व्यक्तीला दाखवून
उत्तर परत पाठवावे लागते. या नमुन्यांमध्ये ते काम कॉलर करतो आणि निर्णय
तुम्ही तपासू शकणाऱ्या एका छोट्या फंक्शनद्वारे घेतला जातो:

- तुम्ही `y` किंवा `yes`.
- टाइप केल्यावरच ते **नाकारते** इतर काहीही, रिकामी ओळसुद्धा.
- ते **नाकारते** कोणालाही विचारता येत नसल्यास (उदाहरणार्थ, इनपुट पाइपद्वारे दिले असल्यास किंवा
  प्रोग्राम CI मध्ये चालत असल्यास).
- ते **नाकारते** न मिळालेली विनंती, किंवा जिच्यात साधनाचे नाव नाही अथवा
  युक्तिवाद JSON ऑब्जेक्टच्या स्वरूपात नाहीत अशी विनंती.
- ते उत्तर `mcp_approval_response` जुळणाऱ्या
  `approval_request_id`सह त्याच संभाषणात पाठवते. (`previous_response_id`).

Python (`approval.py`, संक्षिप्त रूप; पूर्ण आवृत्तीत नकाराचे कारणही दाखवले जाते):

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

.NET (`ApprovalGate.cs`) मध्येही हेच नियम लागू होतात `ApprovalGate.Decide`.

> [!IMPORTANT]
> **रिस्पॉन्स स्टोरेज बंद करू नका.** होस्टेड एजंट प्रत्येक प्रलंबित मंजुरी
> विनंती जतन करतो, जेणेकरून तो तुमचे उत्तर तिच्याशी जुळवू शकेल. कॉलरने
> `"store": false`सेट केल्यास, Python होस्ट ती स्थिती जतन करत नाही आणि तुमची
> `mcp_approval_response` जुळवता येत नाही. नमुने कधीही सेट करत नाहीत `store`.

Learn वापरण्याची शिफारस करते `require_approval: never` जोपर्यंत तुमचे रनटाइम थांबू शकत नाही,
उत्तर गोळा करून पुन्हा सुरू करू शकत नाही. हे नमुने तसे करू शकतात, म्हणून ते
`always`ठेवतात. याची तुलना अभ्यासक्रमातील इतर मंजुरी-संबंधित सामग्रीशी करा:

- मंजुरीविषयक मार्गदर्शन [तुमच्या क्लायंटमध्ये LLM जोडा](../../03-GettingStarted/03-llm-client/README.md).
- टाइप केलेली-`yes` मंजुरी [धडा 5.13](../mcp-foundry-agent-integration/README.md).
- [मंजुरीची जबाबदारी तुमच्या एजंटची आहे](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  धडा 3.16 मध्ये.
- हे [सुरक्षा मॉड्यूल](../../02-Security/README.md).

## toolbox आवृत्ती निश्चित करा

toolbox मधील प्रत्येक बदलामुळे नवीन, अपरिवर्तनीय **आवृत्ती**
([toolbox आवृत्त्या व्यवस्थापित करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
पहिली आवृत्ती toolbox ची `default_version`बनते. नंतरच्या आवृत्त्या
तुम्ही त्यांना
[डीफॉल्ट म्हणून पुढे आणेपर्यंत](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox चे दोन एंडपॉइंट असतात
([toolbox MCP एंडपॉइंट मिळवा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| भूमिका | एंडपॉइंट | वर्तन |
| --- | --- | --- |
| ग्राहक | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | नेहमी सध्याची `default_version` |
| विकसक | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | अगदी तीच आवृत्ती देते |

योग्य पर्याय निवडा
([toolbox एंडपॉइंट निवडा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **डीफॉल्टचे अनुसरण करा** (ग्राहक एंडपॉइंट). नवीन आवृत्ती पुढे आणल्याने
  पुन्हा उपयोजन न करता तुमच्या एजंटची साधने बदलतात. दोन्ही नमुने डीफॉल्टनुसार असे करतात.
- **एखादी आवृत्ती निश्चित करा** (विकसक एंडपॉइंट). तुमच्या एजंटची साधने तीच राहतात
  जोपर्यंत तुम्ही त्याचे कॉन्फिगरेशन बदलत नाही. एखादी आवृत्ती पुढे आणण्यापूर्वी
  तिची चाचणी घेण्यासाठी किंवा एका वेळी एका एजंटमध्ये बदल लागू करण्यासाठी हे वापरा.

Python नमुन्यात, सेट करून आवृत्ती निश्चित करा `TOOLBOX_ENDPOINT` ला
विकसक एंडपॉइंट; त्याला `TOOLBOX_NAME`पेक्षा प्राधान्य दिले जाते. .NET नमुना
वापरतो `AddFoundryToolboxes` toolbox नावासह; हे ग्राहक एंडपॉइंटशी जोडते आणि
डीफॉल्ट आवृत्तीचे अनुसरण करते.

## मोठ्या toolbox मधील साधने शोधा

toolbox मध्ये अनेक साधने असताना, त्यांची सर्व वर्णने मॉडेलकडे पाठवल्याने
संदर्भ वाया जातो आणि चुकीच्या निवडी होण्याची शक्यता वाढते.
[साधन शोध](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ही समस्या सोडवतो. toolbox मध्ये जोडा `{"type": "toolbox_search"}` किंवा निवडा **साधन
शोध** Foundry Toolkit मध्ये. त्यानंतर `tools/list` toolbox मधील साधने लपवतो आणि
त्याऐवजी दोन मदतनीस साधने परत करतो
([साधन शोध कसे कार्य करते](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` नैसर्गिक भाषेतील `query` आणि पर्यायी `limit`
  (डीफॉल्ट 5, कमाल 10) घेते आणि सर्वाधिक जुळणाऱ्या साधनांच्या व्याख्या परत करते,
  BM25 नुसार क्रम लावून.
- `call_tool` नावाने शोधलेले साधन चालवते.

toolbox मध्ये 10–15 पेक्षा जास्त साधने असल्यास साधन शोध वापरण्याची Learn शिफारस करते. महत्त्वाची साधने सहज सापडण्यासाठी, सेट करा
किंवा `pin` एखाद्या साधनावर `additional_search_text` वर
([साधन शोध सुधारित करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

मंजुरीचे नियम तरीही लागू होतात: कॉलरची तपासणी मंजुरीच्या विनंतीतील **प्रत्यक्ष** साधनाचे नाव आणि
युक्तिवाद पाहते, म्हणून मंजुरी देण्यापूर्वी ते काळजीपूर्वक वाचा
`call_tool` . साधन शोध वापरण्यासाठी नमुन्यांमध्ये कोड बदलण्याची गरज नाही.

## वापरकर्त्याच्या वतीने साइन इन करा

तुमचा एजंट नेहमी स्वतःची Entra ओळख वापरून toolbox मध्ये साइन इन करतो (तुमचे
स्थानिकरीत्या चालवताना वापरलेले विकसक क्रेडेन्शियल). काही डाउनस्ट्रीम साधनांनाही हे जाणून घेणे आवश्यक असते
की **कोणता वापरकर्ता** विनंती करत आहे; उदाहरणार्थ, फक्त त्या वापरकर्त्याचे मेल किंवा
फाइल्स वाचण्यासाठी. हे तुम्ही साधनाच्या **प्रकल्प कनेक्शनमध्ये**, सेट करता; एजंटच्या
कोडमध्ये नाही ([Microsoft Entra वापरकर्ता प्रतिनिधीकरण कॉन्फिगर करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

कनेक्शनसाठी प्रमाणीकरण प्रकार निवडा
([प्रमाणीकरण प्रकार निवडा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| प्रमाणीकरण प्रकार | कोणाच्या वतीने कार्य करते | टिपा |
| --- | --- | --- |
| `UserEntraToken` | वापरकर्त्याच्या वतीने Foundry किंवा एजंटची ओळख | येणाऱ्या एजंट विनंतीतील वापरकर्ता संदर्भ वापरते |
| `AgentOnBehalfOfUser` (**पूर्वावलोकन**) | वापरकर्त्याच्या वतीने एजंटची ओळख | यासाठी आवश्यक `AgentBlueprint` एंडपॉइंट योजना |
| `OAuth2` | संभाषणादरम्यान वापरकर्ता साधनात साइन इन करतो | वापरकर्ता स्वतंत्र OAuth संमती देतो |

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

*मजकूर पर्याय:* वापरकर्ता क्लायंट अॅपमध्ये साइन इन करतो; ते
विनंती होस्टेड एजंटकडे पाठवते. एजंट स्वतःचे टोकन आणि विनंतीचा कॉल ID वापरून toolbox ला कॉल करतो.
toolbox साधनाचे कनेक्शन शोधतो, त्या वापरकर्त्यासाठी
प्रतिनिधीकृत टोकन मिळवतो आणि डाउनस्ट्रीम साधनाला कॉल करतो. साधन फक्त
त्या वापरकर्त्याला पाहण्याची परवानगी असलेला डेटा परत करते.

हे नियम लक्षात ठेवा:

- होस्टेड-एजंट समाकलने विनंतीचा कॉल ID toolbox कडे पाठवतात, जेणेकरून तो
  तुमच्यासाठी (हे `x-agent-foundry-call-id` शीर्षक)वापरू शकेल. तो कधीही हार्ड-कोड करू नका किंवा दुसऱ्या विनंतीतील ID पुन्हा वापरू नका
  .
- [OpenAPI साधने OAuth ओळख पुढे पाठवण्यास समर्थन देत नाहीत](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox मध्येही. त्यांच्यासाठी अनामिक, की-आधारित किंवा व्यवस्थापित ओळख
  प्रमाणीकरण वापरा.
- दोन वेगवेगळ्या वापरकर्त्यांसह चाचणी करा आणि प्रत्येकाला फक्त स्वतःचा डेटा दिसतो याची खात्री करा.
  टोकन किंवा संमतीच्या लिंक नोंदवू नका.

संकल्पनांसाठी, पाहा
[वापरकर्ता प्रतिनिधीकरणाचे पर्याय](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
आणि
[एजंटला toolbox शी जोडा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## पूर्वावलोकन वैशिष्ट्ये

ही toolbox वैशिष्ट्ये **पूर्वावलोकनात**. आहेत. त्यात बदल होऊ शकतात आणि ती कदाचित
प्रत्येक प्रदेशात उपलब्ध नसतील:

- **कौशल्ये** (**पूर्वावलोकन**):
  [कौशल्ये](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **व्यवस्थापित कनेक्टर** (**पूर्वावलोकन**): द्वारे समर्थित व्यवस्थापित MCP सर्व्हर
  [कनेक्टर नेमस्पेसेस](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **दीर्घकाळ चालणारी कार्ये** (**पूर्वावलोकन**):
  [दीर्घकाळ चालणाऱ्या ऑपरेशन्स](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn मध्ये या वैशिष्ट्याचा MCP specification शी दुवा दिला आहे `2025-11-25`. या अभ्यासक्रमाने याची चाचणी
  याच्या विरुद्ध केलेली नाही `2026-07-28`; पहा
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** प्रमाणीकरण (**पूर्वावलोकन**): पहा
  [वापरकर्त्याच्या वतीने साइन इन करा](#sign-in-on-the-users-behalf).

नमुन्यांमध्ये कोणत्याही पूर्वावलोकन वैशिष्ट्यावर अवलंबून राहिलेले नाही.

## नमुने चालवा

1. किमान एक साधन असलेला टूलबॉक्स तयार करा किंवा पुन्हा वापरा. मंजुरीची तपासणी
   कार्य करताना पाहण्यासाठी, एका साधनाला `require_approval=always`असे चिन्हांकित करा. अनुसरण करा
   [टूलबॉक्सचा एंडपॉइंट मिळवा](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   धडा 3.16 मध्ये.
2. सेटअप करण्यासाठी [Python README](python/README.md) किंवा
   [.NET README](dotnet/README.md) चे अनुसरण करा `.env`, एजंट सुरू करा आणि चालवा
   कॉलर.
3. मंजुरी साधनाची गरज असलेला प्रश्न विचारा. उत्तर द्या `n` आधी आणि
   साधन चालत नाही याची खात्री करा. मग पुन्हा विचारा आणि उत्तर द्या `y`.
4. ऑफलाइन चाचण्या चालवा. त्या Azure शिवाय मंजुरीचे नियम तपासतात.

## इतर भाषा

Microsoft यासाठी टूलबॉक्स इंटिग्रेशन्स सांभाळते **फक्त Python आणि .NET** , त्यामुळे या
धड्यात TypeScript, Java किंवा Rust चे नमुने समाविष्ट नाहीत. दुसऱ्या भाषेसाठी
साधा MCP Streamable HTTP क्लायंट, स्वतःचे Entra साइन-इन
`https://ai.azure.com/.default`, आणि होस्ट केलेल्या एजंटच्या
रनटाइम कराराची
([होस्ट केलेल्या एजंटसह टूलबॉक्स वापरा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
आवश्यक असेल. इतर भाषांसाठीचे नमुने नियोजित आहेत. त्यांची चाचणी
MCP specification विरुद्ध होण्याची प्रतीक्षा आहे `2026-07-28`; प्रगतीचा मागोवा येथे घ्या
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## काम पूर्ण झाल्यावर साफसफाई करा

तुम्ही तयार केलेल्या गोष्टी हटवा, म्हणजे त्यासाठीचे शुल्क थांबेल. वापरा
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 किंवा त्यानंतरची आवृत्ती आणि `microsoft.foundry` एक्स्टेंशन):

1. स्थानिक एजंट थांबवा (Ctrl+C) आणि तुमची `.env`
   फाइल हटवा. तुम्ही Python होस्ट चालवला असल्यास, त्याचे स्थानिक स्थिती फोल्डरही हटवू शकता
   (`~/.agentserver/state_stores`, किंवा मधील फोल्डर `AGENTSERVER_STATE_ROOT`).
2. टूलबॉक्स हटवा. त्यानंतर त्याचा एंडपॉइंट काम करणार नाही:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   टूलबॉक्स तुमच्या `azure.yaml`, `azd deploy --all`
   मध्ये घोषित केला असल्यास, तो पुन्हा तयार होईल; तो `azure.yaml` मधूनही काढून टाका.
3. फक्त या धड्यासाठी तयार केलेली कोणतीही कनेक्शन्स हटवा:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. जर `azd` तुम्ही या धड्यासाठी Foundry प्रोजेक्ट तयार केला असेल, तर `azd down` मधून चालवा
   त्या फोल्डरमधून. यामुळे प्रोजेक्टचा रिसोर्स ग्रुप आणि त्यातील
   सर्व काही कायमचे हटवले जाईल, त्यामुळे शेअर केलेल्या प्रोजेक्टवर हे चालवू नका. तुम्ही निवडलेला
   एखादा **विद्यमान** प्रोजेक्ट असल्यास, `azd down` प्रोजेक्ट आणि त्याचा रिसोर्स ग्रुप
   तसेच तुम्ही डिप्लॉय केलेला कोणताही होस्ट केलेला एजंट तसाच ठेवतो; यापुढे गरज नसलेले हटवा
   स्वतंत्रपणे (उदाहरणार्थ, Foundry पोर्टलमध्ये).
5. तुम्ही फक्त या धड्यासाठी रिसोर्स ग्रुप तयार केला असल्यास, तो
   त्याऐवजी Azure पोर्टलमध्ये हटवू शकता.

पहा [रिसोर्सेसची साफसफाई करा](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## समस्या निवारण

| लक्षण | काय तपासावे |
| --- | --- |
| सेटिंग नसल्याच्या त्रुटीसह एजंट बंद होतो | कॉपी करा `.env.example` मध्ये `.env` आणि प्रत्येक मूल्य भरा. |
| टूलबॉक्सकडून HTTP 401 किंवा 403 | पुन्हा साइन इन करा `az login`, आणि प्रोजेक्टवरील तुमची भूमिका तपासा. पहा [टूलबॉक्समध्ये एजंटचे प्रमाणीकरण करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| एजंट सुरू होतो, पण त्याच्याकडे कोणतीही साधने नसतात | तपासा `TOOLBOX_NAME` आणि डीफॉल्ट आवृत्तीत साधने आहेत याची खात्री करा. पहा [कनेक्शनमधील समस्यांचे निवारण करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| मंजुरीची सूचना दिसत नाही | एजंट वापरत असलेल्या आवृत्तीत साधनाला `require_approval=always` असे चिन्हांकित केलेले नाही. आवृत्ती तपासा किंवा ती निश्चित करा. |
| मंजुरीचे उत्तर नाकारले जाते | कॉलरने उत्तर नव्या संभाषणात पाठवले, किंवा स्टोरेज बंद होते. ते यासह पाठवा `previous_response_id` आणि `store` ला सेट करू नका `false`. |
| कॉलर विचारल्याशिवाय नकार देतो | इनपुट परस्परसंवादी नाही (पाइपद्वारे दिलेले किंवा CI). कॉलर टर्मिनलमध्ये चालवा. |
| इतर काहीही | पहा [धडा 3.16 मधील समस्या निवारण](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) आणि [समस्या निवारण करा](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). समर्थन विनंत्यांमध्ये टोकन्स कधीही समाविष्ट करू नका. |

## तुमची समज तपासा

1. एका साधनाला `require_approval=always`असे चिन्हांकित केले आहे. मंजुरी नसलेला कॉल कशामुळे थांबतो?
   *तुमचा कोड: कॉलर वापरकर्त्याला विचारतो आणि फक्त स्पष्ट होकार मिळाल्यावरच मंजुरी देतो.
   टूलबॉक्स एंडपॉइंट कॉल रोखत नाही.*
2. तुमचा कॉलर टर्मिनल नसलेल्या CI मध्ये चालतो. मंजुरी तपासणीने काय करावे?
   *कॉल नाकारा.*
3. तुम्ही टूलबॉक्सची आवृत्ती 3 तयार केली, पण एजंट अजूनही आवृत्ती 2 वापरतात. का?
   *आवृत्ती 3 डीफॉल्ट म्हणून प्रमोट केलेली नाही. ती प्रमोट करा किंवा एजंटना
   आवृत्ती 3 चा डेव्हलपर एंडपॉइंट.*
4. टूल सर्च कधी सुरू करावे? *टूलबॉक्समध्ये अनेक साधने असताना (Learn
   १०–१५ पेक्षा जास्त सुचवते).*

## सारांश आणि पुढील पायरी

तुम्ही Foundry टूलबॉक्समधून साधने मिळवणारा होस्ट केलेला एजंट चालवला आणि
टूलबॉक्स ही अट लागू करत नसल्यामुळे स्वतःच्या कोडमध्ये मंजुरी तपासणी जोडली
`require_approval`. आवृत्त्या निश्चित करणे, मोठ्या टूलबॉक्समध्ये शोध घेणे,
आणि वापरकर्त्याच्या वतीने साइन इन करणे हेही तुम्ही पाहिले. लक्षात ठेवा, [साफसफाई करा](#clean-up-when-you-finish),
आणि नंतर येथे परत जा [प्रगत विषयांच्या आढाव्याकडे](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->