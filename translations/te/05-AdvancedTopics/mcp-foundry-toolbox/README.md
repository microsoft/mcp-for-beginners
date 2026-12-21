# Foundry Toolboxతో హోస్ట్ చేయబడిన ఏజెంట్‌ను రూపొందించండి

**ఐచ్ఛికం – క్లౌడ్ అవసరం.** ఈ పాఠం ఉచిత ప్రారంభ ట్రాక్‌లో భాగం కాదు.

**దశ 5 · అధునాతనం · ఐచ్ఛికం.** **అంచనా సమయం:** 60–90 నిమిషాలు,
క్లౌడ్ ప్రొవిజనింగ్ సమయం మినహా. **ముందస్తు అవసరం:**
[Foundry Toolbox అంటే ఏమిటి?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(పాఠం 3.16) మరియు
[Foundry ఏజెంట్లతో MCPని ఇంటిగ్రేట్ చేయండి](../mcp-foundry-agent-integration/README.md)
(పాఠం 5.13).

> [!WARNING]
> **Azure అవసరం (చెల్లింపు వనరులు).** మీకు Azure సబ్‌స్క్రిప్షన్, ఒక
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> టూల్‌బాక్స్ ఉన్న ప్రాజెక్ట్, మరియు అమలు చేసిన మోడల్ అవసరం. ఈ వనరులు ఉన్నంతకాలం వాటికి ఖర్చు కావచ్చు
> ఉచిత ప్రారంభ ట్రాక్‌ను అనుసరిస్తున్నట్లయితే ఈ పాఠాన్ని వదిలేయండి; కోర్సులోని తర్వాతి ఏ భాగమూ దీనిపై ఆధారపడదు. పూర్తి చేసినప్పుడు, ఈ సూచనలను అనుసరించండి
> మీరు పూర్తి చేసినప్పుడు క్లీన్ అప్ చేయండి
> [మీరు పూర్తి చేసినప్పుడు క్లీన్ అప్ చేయండి](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> ఈ పాఠం లక్ష్యంగా పెట్టుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**హోస్ట్ చేయబడిన ఎండ్‌పాయింట్‌కు సంబంధించిన గమనిక:** ఆ లక్ష్యం ఈ కోర్సులోని స్థానిక కోడ్ మరియు
టూలింగ్‌కు వర్తిస్తుంది; Microsoft హోస్ట్ చేయబడిన సేవకు కాదు. హోస్ట్ చేయబడిన Foundry Toolbox ఎండ్‌పాయింట్ ఏ MCP
రివిజన్‌ను ఉపయోగిస్తుందో ఈ పాఠం నిర్ధారించదు; అలాగే కోర్సు ఆ ఎండ్‌పాయింట్‌ను దీనితో పరీక్షించలేదు
దీనితో పరీక్షించలేదు `2026-07-28`.
ఇక్కడి నమూనాలు Microsoft ఏజెంట్ లైబ్రరీల ద్వారా టూల్‌బాక్స్‌ను పిలుస్తాయి, కాబట్టి అవి ప్రోటోకాల్ వెర్షన్‌ను ముద్రించవు.
ఏదైనా `2026-07-28` ప్రవర్తనపై ఆధారపడే ముందు,
[Foundry Toolbox డాక్యుమెంటేషన్](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
చూడండి, అలాగే
[పాఠం 3.16లోని జాబితా స్క్రిప్ట్‌ను](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
నడపండి; అది మీ టూల్‌బాక్స్ చర్చించి అంగీకరించే వెర్షన్‌ను ముద్రిస్తుంది. మీ పురోగతిని ఇందులో నమోదు చేయండి
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## మీరు ఏమి నేర్చుకుంటారు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- Foundry
  టూల్‌బాక్స్ నుంచి టూల్స్ పొందే హోస్ట్ చేయబడిన ఏజెంట్‌ను Python లేదా .NETలో అమలు చేయడం.
- ఇది `require_approval=always` ఒక్కటే టూల్ కాల్‌ను ఆపదని చూపించి,
  ముందుగా వినియోగదారుని అడిగే కాలర్-వైపు ఆమోద తనిఖీని జోడించడం.
- ఏజెంట్‌ను ఒక టూల్‌బాక్స్ వెర్షన్‌కు పరిమితం చేసి, ప్రమోషన్ ఎలా పనిచేస్తుందో వివరించడం.
- పెద్ద టూల్‌బాక్స్ కోసం టూల్ సెర్చ్‌ను ఎప్పుడు ఆన్ చేయాలో వివరించడం.
- వినియోగదారు తరఫున డౌన్‌స్ట్రీమ్ టూల్‌లో టూల్‌బాక్స్ ఎలా సైన్ ఇన్ చేస్తుందో వివరించడం.

## Toolkit, Toolbox మరియు bridge వేర్వేరు విషయాలు

**Foundry Toolkit** ఇది VS Code ఎక్స్‌టెన్షన్; దీని ద్వారా ఒక
టూల్‌బాక్స్‌ కోసం ప్రారంభ కోడ్‌ను రూపొందించవచ్చు. **Foundry Toolbox** ఈ పాఠంలో ఉపయోగించే నిర్వహిత MCP ఎండ్‌పాయింట్. ఈ
**MCP bridge** అనేది [పాఠం 5.13](../mcp-foundry-agent-integration/README.md) లోని
మీ స్వంత కోడ్ MCP టూల్స్‌ను ఏజెంట్‌కు అందించే కోర్సు విధానం. చూడండి
[పోలిక పట్టికను](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
మరియు ఈ పదకోశ నమోదులను:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) మరియు
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## నమూనా ఎలా పనిచేస్తుంది

ప్రతి నమూనాలో రెండు ప్రోగ్రామ్‌లు ఉంటాయి:

- ఒక **హోస్ట్ చేయబడిన ఏజెంట్** ఇది Responses ప్రోటోకాల్‌ను ఈ చిరునామాలో అందిస్తుంది
  `http://localhost:8088`. ఇది MCP ద్వారా మీ టూల్‌బాక్స్‌కు కనెక్ట్ అవుతుంది; దీనిలో
  Microsoft Entra టోకెన్ ఉపయోగించి, మోడల్ టూల్స్‌ను ఎంచుకునేలా చేస్తుంది.
- ఒక చిన్న **కాలర్** ఇది ఏజెంట్‌కు ప్రశ్న పంపుతుంది. ఏజెంట్ ఆమోదం అవసరమైన టూల్‌ను అమలు చేయాలనుకున్నప్పుడు, కాలర్
  టూల్ పేరు మరియు ఆర్గ్యుమెంట్‌లను చూపించి,
  ఏదైనా అమలు కావడానికి ముందు మిమ్మల్ని అడుగుతుంది `y/N` అమలు చేయడానికి ముందు.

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

*వచన రూప వివరణ:* మీరు కాలర్‌కు ఒక ప్రశ్న అడుగుతారు; కాలర్ దాన్ని
హోస్ట్ చేయబడిన ఏజెంట్‌కు పంపుతుంది. ఏజెంట్ టూల్‌బాక్స్‌లోని టూల్స్ జాబితా చేస్తుంది. మోడల్ ఆమోదం అవసరమైన టూల్‌ను ఎంచుకున్నప్పుడు, ఏజెంట్ దాన్ని
అమలు చేయడానికి బదులుగా ఆమోద అభ్యర్థనను తిరిగి ఇస్తుంది. కాలర్ టూల్ పేరు, ఆర్గ్యుమెంట్‌లను చూపించి మిమ్మల్ని అడుగుతుంది
టూల్‌ను పిలిచే బదులుగా ఆమోద అభ్యర్థనను ఇస్తుంది. కాలర్ టూల్ పేరు, ఆర్గ్యుమెంట్‌లను చూపించి మీ సమాధానం అడుగుతుంది `y`.
అది మీ సమాధానాన్ని అదే సంభాషణలో తిరిగి పంపుతుంది. మీరు ఆమోదిస్తేనే ఏజెంట్ టూల్‌ను పిలుస్తుంది; లేకపోతే టూల్ లేకుండానే సమాధానం ఇస్తుంది.
లేకపోతే టూల్‌ను ఉపయోగించకుండా సమాధానం ఇస్తుంది.

| భాష | హోస్ట్ చేయబడిన ఏజెంట్ | కాలర్ | ఆమోద తనిఖీ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

సెటప్ మరియు రన్ చేసే దశలు ఇక్కడ ఉన్నాయి: [Python README](python/README.md) మరియు
[.NET README](dotnet/README.md).

## ఆమోదం తనిఖీ మీ కోడ్ బాధ్యత

టూల్‌బాక్స్‌లో, మీరు ఒక టూల్‌ను `require_approval=always`
([కాన్ఫిగర్ చేయండి require_approval అని గుర్తించవచ్చు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ఆ సెట్టింగ్ **మెటాడేటా మాత్రమే**. టూల్‌బాక్స్ MCP ఎండ్‌పాయింట్ **దాన్ని నిరోధించదు**
`tools/call` కాబట్టి ఎవరినీ అడగకుండానే ఏజెంట్ ఆ టూల్‌ను పిలవగలదు.
సిస్టమ్ ప్రాంప్ట్‌లో "ఎల్లప్పుడూ ముందుగా అడగండి" వంటి వాక్యం కూడా ఏదీ అమలు చేయించదు.
ఏజెంట్‌ను నడిపే కోడ్ తప్పనిసరిగా ఆగి, వినియోగదారుని అడిగి, అవును అనే సమాధానం వచ్చిన తర్వాతే మళ్లీ కొనసాగాలి. చూడండి
టూల్ ఆమోదాన్ని అమలు చేయండి
[టూల్ ఆమోదాన్ని అమలు చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ఏజెంట్ ఫ్రేమ్‌వర్క్‌లు సహాయపడతాయి, కానీ అవే తనిఖీ కావు:

- Pythonలో, `FoundryToolbox` టూల్ యొక్క `require_approval` మెటాడేటాను
  మీరు సెట్ చేయనప్పుడు చదివి, `approval_mode`ఆ టూల్‌కు వచ్చిన కాల్‌ను ఒక
  `mcp_approval_request`.
- .NETలో, `AddFoundryToolboxes` టూల్స్‌ను `always` చుట్టి
  అమలు చేయకుండా ఆమోద అభ్యర్థనను రూపొందిస్తాయి.

రెండూ **సృష్టించేది** అభ్యర్థన మాత్రమే. దాన్ని ఎవరికైనా చూపించి, సమాధానాన్ని తిరిగి పంపాల్సిన బాధ్యత ఇంకా ఉంటుంది.
ఈ నమూనాల్లో అది కాలర్; నిర్ణయం పరీక్షించగలిగే ఒక చిన్న ఫంక్షన్ ద్వారా తీసుకోబడుతుంది:
ఇది పరీక్షించగలిగే ఒక చిన్న ఫంక్షన్ ద్వారా నిర్ణయం తీసుకుంటుంది:

- మీరు `y` లేదా `yes`.
- ఇది **నిరాకరిస్తుంది** ఖాళీ లైన్‌తో సహా మిగతా ఏదైనా ఇన్‌పుట్‌ను.
- ఇది **నిరాకరిస్తుంది** అడగడానికి ఎవరూ లేనప్పుడు (ఉదాహరణకు, ఇన్‌పుట్ పైప్ చేయబడినప్పుడు లేదా
  ప్రోగ్రామ్ CIలో నడుస్తున్నప్పుడు).
- ఇది **నిరాకరిస్తుంది** అందుకోని అభ్యర్థనను, లేదా టూల్ పేరు లేని అభ్యర్థనను; అలాగే
  JSON ఆబ్జెక్ట్ కాని ఆర్గ్యుమెంట్‌లను కూడా.
- ఇది సమాధానాన్ని ఒక `mcp_approval_response` దానికి సరిపోలే
  `approval_request_id`తో, అదే సంభాషణలో పంపుతుంది (`previous_response_id`).

Python (`approval.py`, సంక్షిప్త రూపం; పూర్తి వెర్షన్ నిరాకరించిన కారణాన్ని కూడా ముద్రిస్తుంది):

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

.NET (`ApprovalGate.cs`) ఇదే నియమాలను అనుసరిస్తుంది `ApprovalGate.Decide`.

> [!IMPORTANT]
> **ప్రతిస్పందనల నిల్వను ఆఫ్ చేయవద్దు.** హోస్ట్ చేయబడిన ఏజెంట్ ప్రతి పెండింగ్‌లో ఉన్న ఆమోద అభ్యర్థనను ఉంచుతుంది
> అందువల్ల అది మీ సమాధానాన్ని దానితో సరిపోల్చగలదు. కాలర్ పంపితే
> `"store": false`, Python హోస్ట్ ఆ స్థితిని సేవ్ చేయదు; అప్పుడు మీ
> `mcp_approval_response` తో సరిపోల్చడం సాధ్యం కాదు. నమూనాలు ఎప్పుడూ సెట్ చేయవు `store`.

Learn సిఫార్సు చేసేది `require_approval: never` అని ఉపయోగించడం; అయితే మీ రన్‌టైమ్ ఆపి,
సమాధానాన్ని సేకరించి, మళ్లీ కొనసాగగలగాలి. ఈ నమూనాలు అలా చేయగలవు; అందుకే అవి
`always`ను అలాగే ఉంచుతాయి. దీన్ని కోర్సులోని ఇతర ఆమోద విషయాలతో పోల్చండి:

- లోని ఆమోద మార్గదర్శకం [మీ క్లయింట్‌కు LLMను జోడించండి](../../03-GettingStarted/03-llm-client/README.md).
- టైప్ చేసిన-`yes` ఆమోదం [పాఠం 5.13](../mcp-foundry-agent-integration/README.md).
- [ఆమోదం మీ ఏజెంట్ బాధ్యత](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  పాఠం 3.16లో.
- ది [భద్రతా మాడ్యూల్](../../02-Security/README.md).

## టూల్‌బాక్స్ వెర్షన్‌ను పరిమితం చేయండి

టూల్‌బాక్స్‌లో ప్రతి మార్పు కొత్త, మార్చలేని **వెర్షన్‌ను సృష్టిస్తుంది**
([టూల్‌బాక్స్ వెర్షన్‌లను నిర్వహించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
మొదటి వెర్షన్ టూల్‌బాక్స్ యొక్క `default_version`గా మారుతుంది. తర్వాతి వెర్షన్‌లు
మీరు ప్రమోట్ చేసే వరకు ఏజెంట్‌లకు చేరవు
[ఒకదాన్ని డిఫాల్ట్‌గా ప్రమోట్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

టూల్‌బాక్స్‌కు రెండు ఎండ్‌పాయింట్‌లు ఉంటాయి
([టూల్‌బాక్స్ MCP ఎండ్‌పాయింట్‌ను పొందండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| పాత్ర | ఎండ్‌పాయింట్ | ప్రవర్తన |
| --- | --- | --- |
| వినియోగదారు | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ఎల్లప్పుడూ ప్రస్తుత `default_version` |
| డెవలపర్ | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ఆ వెర్షన్‌నే ఖచ్చితంగా అందిస్తుంది |

మీ అవసరానికి సరిపోయేదాన్ని ఎంచుకోండి
([టూల్‌బాక్స్ ఎండ్‌పాయింట్‌ను ఎంచుకోండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **డిఫాల్ట్‌ను అనుసరించండి** (వినియోగదారు ఎండ్‌పాయింట్). కొత్త వెర్షన్‌ను ప్రమోట్ చేయడం
  రీడిప్లాయ్ చేయకుండానే మీ ఏజెంట్ టూల్స్‌ను మారుస్తుంది. రెండు నమూనాలూ డిఫాల్ట్‌గా ఇలా పనిచేస్తాయి.
- **ఒక వెర్షన్‌కు పరిమితం చేయండి** (డెవలపర్ ఎండ్‌పాయింట్). మీరు దాని కాన్ఫిగరేషన్‌ను మార్చే వరకు మీ ఏజెంట్‌కు అదే టూల్స్ ఉంటాయి
  దాన్ని ప్రమోట్ చేసే ముందు వెర్షన్‌ను పరీక్షించడానికి, లేదా మార్పులను ఒక్కో ఏజెంట్‌కు విడివిడిగా అమలు చేయడానికి దీన్ని ఉపయోగించండి.
  మార్పులను ఒక్కో ఏజెంట్‌కు విడివిడిగా అమలు చేయండి.

Python నమూనాలో, వెర్షన్‌ను పరిమితం చేయడానికి దీన్ని సెట్ చేయండి `TOOLBOX_ENDPOINT` ను
డెవలపర్ ఎండ్‌పాయింట్‌కు; దీనికి ప్రాధాన్యత ఉంటుంది `TOOLBOX_NAME`కు. .NET నమూనా
ఉపయోగించేది `AddFoundryToolboxes` టూల్‌బాక్స్ పేరుతో; ఇది వినియోగదారు
ఎండ్‌పాయింట్‌కు కనెక్ట్ అయి, డిఫాల్ట్ వెర్షన్‌ను అనుసరిస్తుంది.

## పెద్ద టూల్‌బాక్స్‌లో టూల్స్‌ను కనుగొనండి

టూల్‌బాక్స్‌లో చాలా టూల్స్ ఉన్నప్పుడు, వాటి వివరణలన్నింటినీ మోడల్‌కు పంపడం
కాంటెక్స్ట్‌ను వృథా చేస్తుంది; తప్పు ఎంపికలు జరిగే అవకాశాన్నీ పెంచుతుంది.
[టూల్ సెర్చ్](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
దీనికి పరిష్కారం. దీన్ని టూల్‌బాక్స్‌కు జోడించండి `{"type": "toolbox_search"}` ను, లేదా **టూల్
సెర్చ్** ను Foundry Toolkitలో ఎంచుకోండి. ఆ తర్వాత `tools/list` టూల్‌బాక్స్‌లోని టూల్స్‌ను దాచిపెట్టి, బదులుగా
రెండు సహాయక టూల్స్‌ను అందిస్తుంది
([టూల్ సెర్చ్ ఎలా పనిచేస్తుంది](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` సహజ భాషలోని `query` మరియు ఐచ్ఛికమైన `limit`
  (డిఫాల్ట్ 5, గరిష్ఠం 10) ను తీసుకుని, ఉత్తమంగా సరిపోయే టూల్ నిర్వచనాలను అందిస్తుంది; వాటికి
  BM25తో ర్యాంక్ ఇస్తుంది.
- `call_tool` కనుగొన్న టూల్‌ను పేరుతో అమలు చేస్తుంది.

టూల్‌బాక్స్‌లో 10–15 కంటే ఎక్కువ టూల్స్ ఉన్నప్పుడు టూల్ సెర్చ్‌ను ఉపయోగించాలని Learn సూచిస్తుంది. ముఖ్యమైన టూల్స్‌ను సులభంగా కనుగొనగలిగేలా ఉంచేందుకు, దీన్ని సెట్ చేయండి
లేదా `pin` ను `additional_search_text` టూల్‌లో
([టూల్ గుర్తింపును చక్కదిద్దండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ఆమోదం ఇప్పటికీ వర్తిస్తుంది: కాలర్ తనిఖీలో **నిజమైన** టూల్ పేరు మరియు
ఆమోద అభ్యర్థనలోని ఆర్గ్యుమెంట్‌లు కనిపిస్తాయి; కాబట్టి అభ్యర్థనను ఆమోదించే ముందు వాటిని జాగ్రత్తగా చదవండి.
`call_tool` టూల్ సెర్చ్‌ను ఉపయోగించడానికి నమూనా కోడ్‌లో మార్పులు అవసరం లేదు.

## వినియోగదారు తరఫున సైన్ ఇన్ చేయండి

మీ ఏజెంట్ ఎల్లప్పుడూ తన స్వంత Entra గుర్తింపుతో టూల్‌బాక్స్‌లో సైన్ ఇన్ చేస్తుంది (మీ
స్థానికంగా నడిపేటప్పుడు ഉപയോഗించే డెవலపర్ ఆధారాలు). కొన్ని డౌన్‌ஸ்ட்ரீమ్ టూల్స్‌కు
తెలుసుకోవాల్సి ఉంటుంది **ఏ వినియోగదారు** అడుగుతున్నారో; ఉదాహరణకు, ఆ వినియోగదారుడి మెయిల్ లేదా ఫైళ్లను మాత్రమే చదవడానికి. మీరు దీన్ని టూల్ యొక్క
ప్రాజెక్ట్ కనెక్షన్‌లో **సెట్ చేస్తారు**, ఏజెంట్
కోడ్‌లో కాదు ([Microsoft Entra వినియోగదారు ప్రతినిధిత్వాన్ని కాన్ఫిగర్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

కనెక్షన్ కోసం ప్రామాణీకరణ రకాన్ని ఎంచుకోండి
([ప్రామాణీకరణ రకాన్ని ఎంచుకోండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ప్రామాణీకరణ రకం | ఎవరు చర్య తీసుకుంటారు | గమనికలు |
| --- | --- | --- |
| `UserEntraToken` | Foundry లేదా ఏజెంట్ గుర్తింపు, వినియోగదారు తరఫున | ఇన్‌కమింగ్ ఏజెంట్ అభ్యర్థనలోని వినియోగదారు సందర్భాన్ని ఉపయోగిస్తుంది |
| `AgentOnBehalfOfUser` (**ప్రివ్యూ**) | ఏజెంట్ గుర్తింపు, వినియోగదారు తరఫున | దీనికి అవసరమైనది `AgentBlueprint` ఎండ్‌పాయింట్ స్కీమ్ |
| `OAuth2` | సంభాషణ సమయంలో వినియోగదారు టూల్‌లో సైన్ ఇన్ చేస్తారు | వినియోగదారు ప్రత్యేక OAuth సమ్మతిని పూర్తి చేస్తారు |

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

*వచన రూప వివరణ:* వినియోగదారు క్లయింట్ యాప్‌లో సైన్ ఇన్ చేస్తారు; ఆ యాప్
అభ్యర్థనను హోస్ట్ చేయబడిన ఏజెంట్‌కు పంపుతుంది. ఏజెంట్ తన సొంత టోకెన్‌తో, అభ్యర్థనలోని కాల్ IDను ఉపయోగించి టూల్‌బాక్స్‌ను పిలుస్తుంది.
టూల్‌బాక్స్ టూల్ కనెక్షన్‌ను చూసి, ఆ వినియోగదారుకు ప్రతినిధిత్వ టోకెన్‌ను పొందుతుంది; తర్వాత డౌన్‌స్ట్రీమ్ టూల్‌ను పిలుస్తుంది.
టూల్ ప్రతిస్పందనగా
ఆ వినియోగదారు చూడగలిగే డేటాను మాత్రమే ఇస్తుంది.

ఈ నియమాలను గుర్తుంచుకోండి:

- హోస్ట్ చేయబడిన ఏజెంట్ ఇంటిగ్రేషన్‌లు అభ్యర్థనలోని కాల్ IDను టూల్‌బాక్స్‌కు పంపుతాయి
  మీ కోసం (ది `x-agent-foundry-call-id` హెడర్). దాన్ని ఎప్పుడూ హార్డ్‌కోడ్ చేయవద్దు లేదా మళ్లీ ఉపయోగించవద్దు
  మరొక అభ్యర్థన నుంచి వచ్చినదాన్ని.
- [OpenAPI టూల్స్ OAuth గుర్తింపు పాస్‌త్రూను మద్దతు ఇవ్వవు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  టూల్‌బాక్స్‌లో ఉన్నప్పటికీ. వాటి కోసం అనామక, కీ-ఆధారిత లేదా నిర్వహిత గుర్తింపు
  ప్రామాణీకరణను ఉపయోగించండి.
- రెండు వేర్వేరు వినియోగదారులతో పరీక్షించి, ప్రతి ఒక్కరికీ వారి స్వంత డేటా మాత్రమే కనిపిస్తోందని నిర్ధారించండి.
  టోకెన్‌లు లేదా సమ్మతి లింక్‌లను లాగ్ చేయవద్దు.

భావనల కోసం, చూడండి
[వినియోగదారు ప్రతినిధిత్వ ఎంపికలు](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
మరియు
[ఏజెంట్‌ను టూల్‌బాక్స్‌కు కనెక్ట్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ప్రివ్యూ ఫీచర్‌లు

ఈ టూల్‌బాక్స్ ఫీచర్‌లు **ప్రివ్యూలో**. ఉన్నాయి. అవి మారవచ్చు; అలాగే అవి
ప్రతి ప్రాంతంలో అందుబాటులో ఉండకపోవచ్చు:

- **నైపుణ్యాలు** (**ప్రివ్యూ**):
  [నైపుణ్యాలు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **నిర్వహిత కనెక్టర్లు** (**ప్రివ్యూ**): కనెక్టర్ నేమ్‌స్పేస్‌ల ద్వారా పనిచేసే నిర్వహిత MCP సర్వర్‌లు
  [కనెక్టర్ నేమ్‌స్పేస్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **దీర్ఘకాలిక పనులు** (**ప్రివ్యూ**):
  [దీర్ఘకాలిక కార్యకలాపాలు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn ఈ ఫీచర్‌ను MCP స్పెసిఫికేషన్‌కు లింక్ చేస్తుంది `2025-11-25`. ఈ కోర్సు
  దీనితో దీన్ని పరీక్షించలేదు `2026-07-28`; చూడండి
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ప్రామాణీకరణ (**ప్రివ్యూ**): చూడండి
  [వినియోగదారు తరఫున సైన్ ఇన్ చేయండి](#sign-in-on-the-users-behalf).

నమూనాలు ఏ ప్రివ్యూ ఫీచర్‌పైనా ఆధారపడవు.

## నమూనాలను అమలు చేయండి

1. కనీసం ఒక టూల్ ఉన్న toolboxని సృష్టించండి లేదా మళ్లీ ఉపయోగించండి. ఆమోద తనిఖీ
   పని చేయడాన్ని చూడటానికి, ఒక టూల్‌ను గుర్తించండి `require_approval=always`. అనుసరించండి
   [toolbox ఎండ్‌పాయింట్‌ను పొందండి](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   పాఠం 3.16లో.
2. అనుసరించండి [Python README](python/README.md) లేదా
   [.NET README](dotnet/README.md) సెటప్ చేయడానికి `.env`, ఏజెంట్‌ను ప్రారంభించి అమలు చేయండి
   కాలర్‌ను.
3. ఆమోద సాధనం అవసరమయ్యే ప్రశ్న అడగండి. జవాబివ్వండి `n` ముందుగా, నిర్ధారించండి
   సాధనం అమలుకాదు. తర్వాత మళ్లీ అడిగి జవాబివ్వండి `y`.
4. ఆఫ్‌లైన్ పరీక్షలను అమలు చేయండి. అవి Azure లేకుండానే ఆమోద నియమాలను తనిఖీ చేస్తాయి.

## ఇతర భాషలు

Microsoft వీటి కోసం toolbox ఇంటిగ్రేషన్‌లను నిర్వహిస్తుంది **Python మరియు .NET** మాత్రమే, అందువల్ల ఈ
పాఠంలో TypeScript, Java లేదా Rust నమూనాలు లేవు. మరొక భాషకు
సాధారణ MCP Streamable HTTP క్లయింట్, దాని స్వంత Entra సైన్-ఇన్
`https://ai.azure.com/.default`, అలాగే హోస్ట్ చేసిన ఏజెంట్ యొక్క స్వంత అమలు అవసరం
రన్‌టైమ్ ఒప్పందం
([హోస్ట్ చేసిన ఏజెంట్‌తో toolboxని ఉపయోగించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ఇతర భాషల నమూనాలు ప్రణాళికలో ఉన్నాయి. వాటిని పరీక్షించాల్సి ఉన్నందున వేచి ఉన్నాయి
MCP స్పెసిఫికేషన్ `2026-07-28`; పురోగతిని ఇక్కడ అనుసరించండి
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## పూర్తి చేసినప్పుడు శుభ్రం చేయండి

మీరు సృష్టించిన వాటిని తొలగించి, వాటికి చెల్లింపును ఆపండి. ఉపయోగించండి
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 లేదా తదుపరి వెర్షన్‌లోని `microsoft.foundry` ఎక్స్‌టెన్షన్‌తో):

1. స్థానిక ఏజెంట్‌ను ఆపండి (Ctrl+C) ఫైల్‌ను. Python హోస్ట్‌ను అమలు చేసినట్లయితే, దాని స్థానిక స్థితి ఫోల్డర్‌ను కూడా తొలగించవచ్చు `.env`
   ఫోల్డర్. Python హోస్ట్‌ను అమలు చేసినట్లయితే, దాని స్థానిక స్థితి ఫోల్డర్‌ను కూడా తొలగించవచ్చు
   (`~/.agentserver/state_stores`, లేదా లోని ఫోల్డర్‌ను `AGENTSERVER_STATE_ROOT`).
2. toolboxను తొలగించండి. ఆ తర్వాత దాని ఎండ్‌పాయింట్ పనిచేయదు:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox మీ `azure.yaml`, `azd deploy --all`
   దానిని మళ్లీ సృష్టిస్తుంది; దాన్ని `azure.yaml` నుంచీ కూడా తీసివేయండి.
3. ఈ పాఠం కోసం మాత్రమే మీరు సృష్టించిన కనెక్షన్‌లను తొలగించండి:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. ఒకవేళ `azd` ఈ పాఠం కోసం Foundry ప్రాజెక్ట్‌ను సృష్టించినట్లయితే, దీన్ని `azd down` నుంచి అమలు చేయండి
   ఆ ఫోల్డర్. ఇది ప్రాజెక్ట్ యొక్క రిసోర్స్ గ్రూప్‌ను, అందులోని
   అన్నిటినీ శాశ్వతంగా తొలగిస్తుంది; కాబట్టి భాగస్వామ్య ప్రాజెక్ట్‌పై దీన్ని అమలు చేయవద్దు. మీరు ఎంచుకున్నట్లయితే
   ఒక **ఇప్పటికే ఉన్న** ప్రాజెక్ట్‌ను, `azd down` ప్రాజెక్ట్‌ను, దాని రిసోర్స్ గ్రూప్‌ను
   అలాగే మీరు అమలు చేసిన హోస్ట్ చేసిన ఏజెంట్‌ను అలాగే ఉంచుతుంది; ఇక అవసరం లేనివాటిని తొలగించండి
   విడిగా (ఉదాహరణకు, Foundry పోర్టల్‌లో).
5. ఈ పాఠం కోసం ప్రత్యేకంగా రిసోర్స్ గ్రూప్‌ను సృష్టించినట్లయితే, దాన్ని
   బదులుగా Azure పోర్టల్‌లో తొలగించవచ్చు.

చూడండి [వనరులను శుభ్రం చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ట్రబుల్‌షూటింగ్

| లక్షణం | ఏమి తనిఖీ చేయాలి |
| --- | --- |
| ఏజెంట్ తప్పనిసరి సెట్టింగ్ లేదనే లోపంతో నిష్క్రమిస్తుంది | కాపీ చేయండి `.env.example` కు `.env` మరియు ప్రతి విలువను పూరించండి. |
| toolbox నుంచి HTTP 401 లేదా 403 | మళ్లీ సైన్ ఇన్ చేయండి `az login`తో, అలాగే ప్రాజెక్ట్‌లో మీ పాత్రను తనిఖీ చేయండి. చూడండి [ఏజెంట్‌ను toolboxకి ప్రామాణీకరించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ఏజెంట్ ప్రారంభమవుతుంది, కానీ దానికి టూల్స్ లేవు | తనిఖీ చేయండి `TOOLBOX_NAME` మరియు డిఫాల్ట్ వెర్షన్‌లో టూల్స్ ఉన్నాయని. చూడండి [కనెక్షన్‌ను ట్రబుల్‌షూట్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| ఆమోద ప్రాంప్ట్ కనిపించదు | ఆ టూల్ గుర్తించబడలేదు `require_approval=always` ఏజెంట్ ఉపయోగిస్తున్న వెర్షన్‌లో. వెర్షన్‌ను తనిఖీ చేయండి లేదా దాన్ని పిన్ చేయండి. |
| ఆమోద సమాధానం తిరస్కరించబడింది | కాలర్ కొత్త సంభాషణలో సమాధానాన్ని పంపింది లేదా నిల్వ ఆఫ్‌లో ఉంది. దీన్ని `previous_response_id` తో పంపండి, అలాగే `store` ను ఇలా సెట్ చేయవద్దు `false`. |
| కాలర్ అడగకుండానే తిరస్కరిస్తుంది | ఇన్‌పుట్ ఇంటరాక్టివ్ కాదు (పైప్ ద్వారా లేదా CIలో). కాలర్‌ను టెర్మినల్‌లో అమలు చేయండి. |
| ఇంకేదైనా | చూడండి [పాఠం 3.16 ట్రబుల్‌షూటింగ్](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) మరియు [ట్రబుల్‌షూట్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). మద్దతు అభ్యర్థనల్లో టోకెన్‌లను ఎప్పుడూ చేర్చవద్దు. |

## మీ అవగాహనను తనిఖీ చేయండి

1. ఒక టూల్ గుర్తించబడింది `require_approval=always`. అనుమతి లేని కాల్‌ను ఏది ఆపుతుంది?
   *మీ కోడ్: కాలర్ వినియోగదారుని అడుగుతుంది; స్పష్టంగా అవును అని చెప్పినప్పుడే ఆమోదిస్తుంది.
   toolbox ఎండ్‌పాయింట్ కాల్‌ను నిరోధించదు.*
2. మీ కాలర్ టెర్మినల్ లేని CIలో నడుస్తుంది. ఆమోద తనిఖీ ఏమి చేయాలి?
   *కాల్‌ను తిరస్కరించాలి.*
3. మీరు toolbox యొక్క వెర్షన్ 3ను సృష్టించారు, కానీ ఏజెంట్‌లు ఇంకా వెర్షన్ 2నే ఉపయోగిస్తున్నారు. ఎందుకు?
   *వెర్షన్ 3 డిఫాల్ట్‌గా ప్రమోట్ కాలేదు. దాన్ని ప్రమోట్ చేయండి లేదా ఏజెంట్‌లను
   వెర్షన్ 3 డెవలపర్ ఎండ్‌పాయింట్‌కు పిన్ చేయండి.*
4. టూల్ సెర్చ్‌ను ఎప్పుడు ప్రారంభించాలి? *ఒక toolboxలో చాలా టూల్స్ ఉన్నప్పుడు (Learn
   10–15 కంటే ఎక్కువగా ఉండాలని సూచిస్తుంది).*

## సారాంశం మరియు తదుపరి దశ

Foundry toolbox నుంచి టూల్స్ పొందే హోస్ట్ చేసిన ఏజెంట్‌ను అమలు చేసి,
toolbox అమలు చేయనందున మీ స్వంత కోడ్‌లో ఆమోద తనిఖీని జోడించారు
`require_approval`. వెర్షన్‌లను పిన్ చేయడం, పెద్ద toolboxలలో శోధించడం కూడా చూశారు,
అలాగే వినియోగదారు తరఫున సైన్ ఇన్ చేయడం. గుర్తుంచుకోండి [శుభ్రం చేయండి](#clean-up-when-you-finish),
తర్వాత తిరిగి వెళ్లండి [అధునాతన అంశాల అవలోకనం](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->