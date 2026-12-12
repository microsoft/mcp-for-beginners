# Foundry Toolboxతో హోస్ట్ చేయబడిన ఏజెంట్‌ను రూపొందించండి

**ఐచ్ఛికం – క్లౌడ్ అవసరం.** ఈ పాఠం ఉచిత ప్రారంభకుల ట్రాక్‌లో భాగం కాదు.

**దశ 5 · అధునాతనం · ఐచ్ఛికం.** **అంచనా సమయం:** 60–90 నిమిషాలు,
క్లౌడ్ ప్రొవిజనింగ్ సమయం మినహా. **ముందస్తు అవసరం:**
[Foundry Toolbox అంటే ఏమిటి?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(పాఠం 3.16) మరియు
[Foundry ఏజెంట్లతో MCPను అనుసంధానించండి](../mcp-foundry-agent-integration/README.md)
(పాఠం 5.13).

> [!WARNING]
> **Azure అవసరం (చెల్లింపు వనరులు).** మీకు Azure subscription, ఒక
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ఉన్న ప్రాజెక్ట్, అలాగే అమలు చేసిన మోడల్ అవసరం. ఈ వనరులు అందుబాటులో ఉన్నంతకాలం వాటికి ఖర్చు కావచ్చు
> ఉచిత ప్రారంభకుల ట్రాక్‌ను అనుసరిస్తుంటే ఈ పాఠాన్ని దాటవేయండి; కోర్సులో తర్వాతి దేనికీ ఇది అవసరం లేదు
> కోర్సు ముగించినప్పుడు, సూచనలను అనుసరించండి
> [పూర్తయ్యాక వనరులను శుభ్రం చేయండి](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**హోస్ట్ చేసిన ఎండ్‌పాయింట్‌పై గమనిక:** ఆ లక్ష్యం ఈ కోర్సులోని స్థానిక కోడ్ మరియు
టూలింగ్‌కు వర్తిస్తుంది; Microsoft హోస్ట్ చేసిన సేవకు కాదు. హోస్ట్ చేసిన Foundry Toolbox ఎండ్‌పాయింట్ ఏ MCP
సవరణను అమలు చేస్తుందో ఈ పాఠం నిర్ధారించదు; అలాగే కోర్సు ఆ ఎండ్‌పాయింట్‌ను దీనితో
పరీక్షించలేదు `2026-07-28`. ఇక్కడి నమూనాలు toolboxను Microsoft ఏజెంట్ లైబ్రరీల ద్వారా పిలుస్తాయి, కాబట్టి అవి ప్రోటోకాల్ వెర్షన్‌ను ముద్రించవు.
ఎలాంటి
ప్రవర్తనపై ఆధారపడే ముందు, `2026-07-28` Foundry Toolbox డాక్యుమెంటేషన్‌ను
[తనిఖీ చేసి](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
పాఠం 3.16 జాబితా స్క్రిప్ట్‌ను
[అమలు చేయండి](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
అది మీ toolbox చర్చించి నిర్ణయించిన వెర్షన్‌ను ముద్రిస్తుంది. ప్రగతిని ఇక్కడ ట్రాక్ చేయండి
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## మీరు ఏమి నేర్చుకుంటారు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- Foundry
  toolbox నుంచి టూల్స్ పొందే హోస్ట్ చేసిన ఏజెంట్‌ను Python లేదా .NETలో అమలు చేయడం.
- ఇది `require_approval=always` టూల్ కాల్‌ను స్వయంగా ఆపదని చూపించడం, అలాగే
  ముందుగా వినియోగదారుని అడిగేలా కాలర్ వైపు ఆమోద తనిఖీని జోడించడం.
- ఏజెంట్‌ను ఒక toolbox వెర్షన్‌కు పరిమితం చేయడం, అలాగే ప్రమోషన్ ఎలా పనిచేస్తుందో వివరించడం.
- పెద్ద toolbox కోసం టూల్ శోధనను ఎప్పుడు ప్రారంభించాలో వివరించడం.
- వినియోగదారు తరఫున దిగువ టూల్‌లోకి toolbox ఎలా సైన్ ఇన్ చేస్తుందో వివరించడం.

## Toolkit, Toolbox, bridge వేర్వేరు విషయాలు

**Foundry Toolkit** అనేది ఒక
toolbox కోసం ప్రారంభ కోడ్‌ను రూపొందించగల VS Code ఎక్స్‌టెన్షన్. **Foundry Toolbox** అనేది ఈ పాఠంలో ఉపయోగించే నిర్వహిత MCP ఎండ్‌పాయింట్.
**MCP bridge** లోని [పాఠం 5.13](../mcp-foundry-agent-integration/README.md) అనేది
మీ స్వంత కోడ్ MCP టూల్స్‌ను ఏజెంట్‌కు అందించే కోర్సు విధానం. చూడండి
[పోలిక పట్టిక](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
మరియు పదకోశంలోని ఈ అంశాలు:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) మరియు
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## నమూనా ఎలా కలిసి పనిచేస్తుంది

ప్రతి నమూనాలో రెండు ప్రోగ్రామ్‌లు ఉంటాయి:

- ఒక **హోస్ట్ చేసిన ఏజెంట్** Responses ప్రోటోకాల్‌ను అందిస్తుంది
  `http://localhost:8088`. ఇది MCP ద్వారా మీ toolboxకు అనుసంధానమై
  Microsoft Entra టోకెన్‌ను ఉపయోగిస్తుంది; టూల్స్‌ను మోడల్ ఎంచుకునేలా చేస్తుంది.
- ఒక చిన్న **కాలర్** ఏజెంట్‌కు ప్రశ్న పంపుతుంది. ఆమోదం అవసరమైన టూల్‌ను ఏజెంట్ అమలు చేయాలనుకున్నప్పుడు, కాలర్
  టూల్ పేరును, ఆర్గ్యుమెంట్‌లను చూపించి
  ఏదైనా అమలయ్యే ముందు మిమ్మల్ని అడుగుతుంది. `y/N` ఇది మీ సమాధానాన్ని అదే సంభాషణలో తిరిగి పంపుతుంది. మీరు ఆమోదిస్తేనే ఏజెంట్ టూల్‌ను అమలు చేస్తుంది; లేకపోతే టూల్ లేకుండానే సమాధానం ఇస్తుంది.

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

*వచన వివరణ:* మీరు కాలర్‌కు ప్రశ్న అడుగుతారు; కాలర్ దాన్ని
హోస్ట్ చేసిన ఏజెంట్‌కు పంపుతుంది. ఏజెంట్ toolboxలోని టూల్స్ జాబితాను పొందుతుంది. మోడల్ ఆమోదం అవసరమైన
టూల్‌ను ఎంచుకున్నప్పుడు, ఏజెంట్ దాన్ని అమలు చేయడానికి బదులుగా ఆమోద అభ్యర్థనను తిరిగి ఇస్తుంది.
కాలర్ మీకు టూల్ పేరు, ఆర్గ్యుమెంట్‌లను చూపించి `y`.
మీ సమాధానాన్ని అడుగుతుంది. అది మీ సమాధానాన్ని అదే సంభాషణలో తిరిగి పంపుతుంది. మీరు ఆమోదిస్తేనే ఏజెంట్ టూల్‌ను అమలు చేస్తుంది; లేకపోతే టూల్ లేకుండానే సమాధానం ఇస్తుంది.
లేకపోతే టూల్ లేకుండానే సమాధానం ఇస్తుంది.

| భాష | హోస్ట్ చేసిన ఏజెంట్ | కాలర్ | ఆమోద తనిఖీ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

సెటప్, అమలు సూచనలు ఇక్కడ ఉన్నాయి: [Python README](python/README.md) మరియు
[.NET README](dotnet/README.md).

## ఆమోదం మీ కోడ్ బాధ్యత

toolboxలో, మీరు ఒక టూల్‌ను ఇలా గుర్తించవచ్చు `require_approval=always`
([Configure require_approval టూల్‌పై](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ఆ సెట్టింగ్ ఒక **మెటాడేటా**. toolbox MCP ఎండ్‌పాయింట్ **నిరోధించదు**
`tools/call` ఆ టూల్ కోసం, కాబట్టి ఎవరినీ
అడగకుండానే ఏజెంట్ దాన్ని పిలవగలదు. “ఎల్లప్పుడూ ముందుగా అడుగు” వంటి సిస్టమ్ ప్రాంప్ట్‌లోని వాక్యం కూడా
ఏమీ అమలు చేయదు. ఏజెంట్‌ను నడిపే కోడ్ తప్పనిసరిగా ఆగి, వినియోగదారుని అడిగి,
అవును అని సమాధానం ఇచ్చిన తర్వాతే కొనసాగాలి. చూడండి
[టూల్ ఆమోదాన్ని అమలు చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ఏజెంట్ ఫ్రేమ్‌వర్క్‌లు సహాయపడతాయి, కానీ అవే తనిఖీ కావు:

- Pythonలో, `FoundryToolbox` టూల్‌కి సంబంధించిన `require_approval` మెటాడేటాను
  మీరు సెట్ చేయనప్పుడు చదివి `approval_mode`ఆ టూల్‌కు సంబంధించిన కాల్‌ను ఒక
  `mcp_approval_request`.
- .NETలో, `AddFoundryToolboxes` టూల్స్‌ను చుట్టి `always` అవి ఒక
  అమలు చేయడానికి బదులుగా ఆమోద అభ్యర్థనను సృష్టించేలా చేస్తుంది.

రెండూ కేవలం అభ్యర్థనను **సృష్టిస్తాయి** . దాన్ని ఇంకా ఎవరో ఒకరు వ్యక్తికి చూపించి
సమాధానాన్ని తిరిగి పంపాలి. ఈ నమూనాల్లో ఆ పని కాలర్ చేస్తుంది; నిర్ణయం
మీరు పరీక్షించగల ఒక చిన్న ఫంక్షన్ ద్వారా తీసుకోబడుతుంది:

- మీరు టైప్ చేసినప్పుడు మాత్రమే ఇది ఆమోదిస్తుంది `y` లేదా `yes`.
- ఇది **తిరస్కరిస్తుంది** ఖాళీ లైన్‌తో సహా మిగతా అన్నింటినీ.
- ఇది **తిరస్కరిస్తుంది** అడగడానికి ఎవరూ లేనప్పుడు (ఉదాహరణకు, ఇన్‌పుట్ పైప్ చేయబడినప్పుడు లేదా
  ప్రోగ్రామ్ CIలో నడుస్తున్నప్పుడు).
- ఇది **తిరస్కరిస్తుంది** తనకు అందని అభ్యర్థనను, లేదా టూల్ పేరు లేని, లేదా
  JSON ఆబ్జెక్ట్ కాని ఆర్గ్యుమెంట్‌లు ఉన్న అభ్యర్థనను.
- ఇది సమాధానాన్ని సరిపోలే `mcp_approval_response` తో ఒక
  `approval_request_id`అదే సంభాషణలో పంపుతుంది (`previous_response_id`).

Python (`approval.py`, సంక్షిప్త రూపం; పూర్తి వెర్షన్ తిరస్కరణకు కారణాన్ని కూడా ముద్రిస్తుంది):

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

.NET (`ApprovalGate.cs`) అదే నియమాలను అనుసరిస్తుంది `ApprovalGate.Decide`.

> [!IMPORTANT]
> **ప్రతిస్పందన నిల్వను ఆపివేయకండి.** హోస్ట్ చేసిన ఏజెంట్ ప్రతి పెండింగ్‌లో ఉన్న
> ఆమోద అభ్యర్థనను నిల్వ ఉంచుతుంది, తద్వారా మీ సమాధానాన్ని దానితో సరిపోల్చగలదు. కాలర్
> `"store": false`ను పంపితే, Python హోస్ట్ ఆ స్థితిని సేవ్ చేయదు; మీ
> `mcp_approval_response` ను సరిపోల్చడం సాధ్యం కాదు. నమూనాలు ఎప్పుడూ `store`.

Learn ఈ ఎంపికను ఉపయోగించమని సిఫార్సు చేస్తుంది `require_approval: never` మీ రన్‌టైమ్ ఆగి,
సమాధానాన్ని సేకరించి తిరిగి కొనసాగించగలిగితే తప్ప. ఈ నమూనాలు అలా చేయగలవు, అందుకే అవి
`always`ను అలాగే ఉంచుతాయి. కోర్సులోని ఇతర ఆమోద సంబంధిత విషయాలతో దీన్ని పోల్చండి:

- ఇందులోని ఆమోద మార్గదర్శకం [మీ క్లయింట్‌కు LLMను జోడించండి](../../03-GettingStarted/03-llm-client/README.md).
- టైప్ చేసిన-`yes` ఆమోదం [పాఠం 5.13](../mcp-foundry-agent-integration/README.md).
- [ఆమోదం మీ ఏజెంట్ బాధ్యత](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  పాఠం 3.16లో.
- ఈ [భద్రతా మాడ్యూల్](../../02-Security/README.md).

## toolbox వెర్షన్‌ను నిర్దిష్టంగా ఎంచుకోండి

toolboxలో చేసే ప్రతి మార్పు కొత్త, మార్చలేని **వెర్షన్‌ను సృష్టిస్తుంది**
([toolbox వెర్షన్‌లను నిర్వహించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
మొదటి వెర్షన్ toolbox యొక్క `default_version`గా మారుతుంది. తర్వాతి వెర్షన్‌లు
మీరు ఒకదాన్ని డిఫాల్ట్‌గా
[ప్రమోట్ చేసే వరకు ఏజెంట్‌లకు అందవు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolboxలో రెండు ఎండ్‌పాయింట్‌లు ఉంటాయి
([toolbox MCP ఎండ్‌పాయింట్‌ను పొందండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| పాత్ర | ఎండ్‌పాయింట్ | ప్రవర్తన |
| --- | --- | --- |
| వినియోగదారు | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ఎల్లప్పుడూ ప్రస్తుత `default_version` |
| డెవలపర్ | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ఖచ్చితంగా ఆ వెర్షన్‌నే అందిస్తుంది |

మీకు సరిపోయేదాన్ని ఎంచుకోండి
([toolbox ఎండ్‌పాయింట్‌ను ఎంచుకోండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **డిఫాల్ట్‌ను అనుసరించండి** (వినియోగదారు ఎండ్‌పాయింట్). కొత్త వెర్షన్‌ను ప్రమోట్ చేయడం వల్ల
  రీడిప్లాయ్ చేయకుండానే మీ ఏజెంట్ టూల్స్ మారతాయి. రెండు నమూనాలూ డిఫాల్ట్‌గా ఇలా చేస్తాయి.
- **ఒక వెర్షన్‌ను నిర్దిష్టంగా ఎంచుకోండి** (డెవలపర్ ఎండ్‌పాయింట్). మీరు దాని కాన్ఫిగరేషన్‌ను మార్చేంతవరకు మీ ఏజెంట్ అదే టూల్స్‌ను ఉంచుతుంది.
  వెర్షన్‌ను ప్రమోట్ చేయడానికి ముందు పరీక్షించడానికి, లేదా మార్పులను ఒక్కో ఏజెంట్‌కు విడివిడిగా
  అమలు చేయడానికి దీన్ని ఉపయోగించండి.

Python నమూనాలో, దీన్ని సెట్ చేయడం ద్వారా వెర్షన్‌ను నిర్దిష్టంగా ఎంచుకోండి `TOOLBOX_ENDPOINT` ను
డెవలపర్ ఎండ్‌పాయింట్‌కు; ఇది `TOOLBOX_NAME`పై ప్రాధాన్యత పొందుతుంది. .NET నమూనా
ను ఉపయోగిస్తుంది `AddFoundryToolboxes` toolbox పేరుతో, ఇది వినియోగదారు ఎండ్‌పాయింట్‌కు అనుసంధానమై
డిఫాల్ట్ వెర్షన్‌ను అనుసరిస్తుంది.

## పెద్ద toolboxలో టూల్స్‌ను కనుగొనండి

toolboxలో చాలా టూల్స్ ఉన్నప్పుడు, వాటి వివరణలన్నింటినీ మోడల్‌కు పంపడం
సందర్భాన్ని వృథా చేస్తుంది; తప్పు ఎంపికలు చేసే అవకాశాన్నీ పెంచుతుంది.
[టూల్ శోధన](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
దీన్ని పరిష్కరిస్తుంది. toolboxకు `{"type": "toolbox_search"}` ను జోడించండి, లేదా Foundry Toolkitలో **టూల్
శోధన** ను ఎంచుకోండి. అప్పుడు `tools/list` toolboxలోని టూల్స్‌ను దాచిపెట్టి,
బదులుగా రెండు సహాయక టూల్స్‌ను అందిస్తుంది
([టూల్ శోధన ఎలా పనిచేస్తుంది](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` సహజ భాషలోని `query` ను, ఐచ్ఛిక `limit`
  (డిఫాల్ట్ 5, గరిష్ఠం 10) ను తీసుకుని, అత్యంత సరిపోలే టూల్ నిర్వచనాలను అందిస్తుంది; వాటికి
  BM25తో ర్యాంక్ కేటాయిస్తుంది.
- `call_tool` కనుగొన్న టూల్‌ను దాని పేరుతో అమలు చేస్తుంది.

toolboxలో 10–15 కంటే ఎక్కువ టూల్స్ ఉన్నప్పుడు టూల్ శోధనను ఉపయోగించాలని Learn సూచిస్తుంది. ముఖ్యమైన టూల్స్ సులభంగా కనుగొనడానికి,
లేదా `pin` ను `additional_search_text` టూల్‌పై సెట్ చేయండి
([టూల్ ఆవిష్కరణను సర్దుబాటు చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ఆమోదం ఇప్పటికీ వర్తిస్తుంది: కాలర్ తనిఖీ అభ్యర్థనలోని **నిజమైన** టూల్ పేరు,
ఆర్గ్యుమెంట్‌లను చూస్తుంది; కాబట్టి అభ్యర్థనను ఆమోదించే ముందు వాటిని జాగ్రత్తగా చదవండి.
`call_tool` టూల్ శోధనను ఉపయోగించడానికి నమూనాల్లో కోడ్ మార్పులు అవసరం లేదు.

## వినియోగదారు తరఫున సైన్ ఇన్ చేయండి

మీ ఏజెంట్ ఎల్లప్పుడూ తన స్వంత Entra గుర్తింపుతో toolboxలోకి సైన్ ఇన్ చేస్తుంది (మీ
స్థానికంగా అమలు చేసినప్పుడు డెవలపర్ ఆధారాలు). కొన్ని దిగువ టూల్స్‌కు కూడా
తెలుసుకోవాలి **ఏ వినియోగదారు** అభ్యర్థిస్తున్నారో; ఉదాహరణకు, ఆ వినియోగదారు మెయిల్‌ను లేదా
ఫైళ్లను మాత్రమే చదవడానికి. దీన్ని మీరు టూల్ యొక్క **ప్రాజెక్ట్ కనెక్షన్‌లో**, సెట్ చేస్తారు; ఏజెంట్
కోడ్‌లో కాదు ([Microsoft Entra వినియోగదారు ప్రతినిధిత్వాన్ని కాన్ఫిగర్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

కనెక్షన్ కోసం ప్రామాణీకరణ రకాన్ని ఎంచుకోండి
([ప్రామాణీకరణ రకాన్ని ఎంచుకోండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ప్రామాణీకరణ రకం | ఎవరు చర్య తీసుకుంటారు | గమనికలు |
| --- | --- | --- |
| `UserEntraToken` | వినియోగదారు తరఫున Foundry లేదా ఏజెంట్ గుర్తింపు | ఏజెంట్‌కు వచ్చిన అభ్యర్థనలోని వినియోగదారు సందర్భాన్ని ఉపయోగిస్తుంది |
| `AgentOnBehalfOfUser` (**ప్రివ్యూ**) | వినియోగదారు తరఫున ఏజెంట్ గుర్తింపు | దీనికి అవసరం `AgentBlueprint` ఎండ్‌పాయింట్ స్కీమ్ |
| `OAuth2` | సంభాషణ సమయంలో వినియోగదారు టూల్‌లోకి సైన్ ఇన్ చేస్తారు | వినియోగదారు వేరుగా OAuth సమ్మతిని ఇస్తారు |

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

*వచన వివరణ:* వినియోగదారు క్లయింట్ యాప్‌లోకి సైన్ ఇన్ చేస్తారు; అది
అభ్యర్థనను హోస్ట్ చేసిన ఏజెంట్‌కు పంపుతుంది. ఏజెంట్ తన సొంత టోకెన్‌తో,
అభ్యర్థన కాల్ IDతో toolboxను పిలుస్తుంది. toolbox టూల్ కనెక్షన్‌ను చూసి,
ఆ వినియోగదారు కోసం ప్రతినిధిత్వ టోకెన్‌ను పొంది, దిగువ టూల్‌ను పిలుస్తుంది. ఆ టూల్
ఆ వినియోగదారు చూడగలిగే డేటాను మాత్రమే తిరిగి ఇస్తుంది.

ఈ నియమాలను గుర్తుంచుకోండి:

- హోస్ట్ చేసిన ఏజెంట్ ఇంటిగ్రేషన్‌లు అభ్యర్థన కాల్ IDను toolboxకు
  మీ కోసం (ఆ `x-agent-foundry-call-id` హెడర్‌కు)పంపుతాయి. దాన్ని ఎప్పుడూ హార్డ్‌కோడ్ చేయకండి లేదా మళ్లీ ఉపయోగించకండి
  మరొక అభ్యర్థన నుంచి.
- [OpenAPI టూల్స్ OAuth గుర్తింపు పాస్‌త్రూను మద్దతు ఇవ్వవు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolboxలో కూడా. వాటికి అనామక, కీ-ఆధారిత లేదా నిర్వహిత గుర్తింపు
  ప్రామాణీకరణను ఉపయోగించండి.
- వేర్వేరు ఇద్దరు వినియోగదారులతో పరీక్షించి, ప్రతి ఒక్కరూ తమ సొంత డేటానే చూస్తున్నారని నిర్ధారించండి.
  టోకెన్‌లను లేదా సమ్మతి లింక్‌లను లాగ్ చేయకండి.

భావనల గురించి తెలుసుకోవడానికి, చూడండి
[వినియోగదారు ప్రతినిధిత్వ ఎంపికలు](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
మరియు
[ఏజెంట్‌ను toolboxకు అనుసంధానించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ప్రివ్యూ ఫీచర్లు

ఈ toolbox ఫీచర్లు **ప్రివ్యూ**. లో ఉన్నాయి. అవి మారవచ్చు; అలాగే
ప్రతి ప్రాంతంలో అందుబాటులో ఉండకపోవచ్చు:

- **నైపుణ్యాలు** (**ప్రివ్యూ**):
  [నైపుణ్యాలు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **నిర్వహిత కనెక్టర్లు** (**ప్రివ్యూ**): కనెక్టర్ నేమ్‌స్పేస్‌ల ద్వారా పనిచేసే నిర్వహిత
  [కనెక్టర్ నేమ్‌స్పేస్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **దీర్ఘకాలం నడిచే పనులు** (**ప్రివ్యూ**):
  [దీర్ఘకాలం నడిచే కార్యకలాపాలు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  ఈ ఫీచర్‌ను MCP స్పెసిఫికేషన్‌కు అనుసంధానిస్తుంది `2025-11-25`. ఈ కోర్సు
  దీనితో పరీక్షించలేదు `2026-07-28`; చూడండి
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ప్రామాణీకరణ (**ప్రివ్యూ**): చూడండి
  [వినియోగదారు తరఫున సైన్ ఇన్ చేయండి](#sign-in-on-the-users-behalf).

ఈ నమూనాలు ఏ ప్రివ్యూ ఫీచర్‌పైనా ఆధారపడవు.

## నమూనాలను అమలు చేయండి

1. కనీసం ఒక టూల్ ఉన్న టూల్‌బాక్స్‌ను సృష్టించండి లేదా మళ్లీ ఉపయోగించండి. ఆమోద తనిఖీ
   పనిచేస్తుందో చూడటానికి, ఒక టూల్‌ను `require_approval=always`గా గుర్తించండి. అనుసరించండి
   [టూల్‌బాక్స్ ఎండ్‌పాయింట్‌ను పొందండి](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   పాఠం 3.16లో.
2. దీన్ని అనుసరించండి [Python README](python/README.md) లేదా
   [.NET README](dotnet/README.md) సెటప్ చేయడానికి `.env`, ఏజెంట్‌ను ప్రారంభించి, అమలు చేయండి
   కాల్ చేసే ప్రోగ్రామ్‌ను.
3. ఆమోద టూల్ అవసరమయ్యే ప్రశ్న అడగండి. ముందుగా `n` సమాధానం ఇచ్చి,
   టూల్ అమలు కాలేదని నిర్ధారించండి. తర్వాత మళ్లీ అడిగి సమాధానం ఇవ్వండి `y`.
4. ఆఫ్‌లైన్ పరీక్షలను అమలు చేయండి. అవి Azure లేకుండానే ఆమోద నియమాలను తనిఖీ చేస్తాయి.

## ఇతర భాషలు

Microsoft ఈ భాషల కోసం టూల్‌బాక్స్ ఇంటిగ్రేషన్‌లను నిర్వహిస్తుంది: **Python మరియు .NET** మాత్రమే, కాబట్టి ఈ
పాఠంలో TypeScript, Java లేదా Rust నమూనాలు లేవు. మరో భాషకు
సాధారణ MCP Streamable HTTP క్లయింట్, దాని స్వంత Entra సైన్-ఇన్
`https://ai.azure.com/.default`కోసం, అలాగే హోస్ట్ చేసిన ఏజెంట్‌
రన్‌టైమ్ కాంట్రాక్ట్‌కు స్వంత అమలు అవసరం
([హోస్ట్ చేసిన ఏజెంట్‌తో టూల్‌బాక్స్‌ను ఉపయోగించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ఇతర భాషల నమూనాలు ప్రణాళికలో ఉన్నాయి. వాటిని దీనితో పరీక్షించాల్సి ఉండటంతో అవి వేచి ఉన్నాయి
MCP స్పెసిఫికేషన్ `2026-07-28`; పురోగతిని ఇక్కడ చూడండి
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## పూర్తయ్యాక శుభ్రపరచండి

మీరు సృష్టించిన వాటిని తొలగించండి, అప్పుడు వాటి కోసం చెల్లించాల్సిన అవసరం ఉండదు. దీన్ని ఉపయోగించండి
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 లేదా తదుపరి వెర్షన్‌ను `microsoft.foundry` ఎక్స్‌టెన్షన్‌తో):

1. స్థానిక ఏజెంట్‌ను ఆపండి (Ctrl+C) ఫైల్‌ను. మీరు Python హోస్ట్‌ను అమలు చేసి ఉంటే, దాని స్థానిక స్థితి ఫోల్డర్‌ను కూడా తొలగించవచ్చు `.env`
   దాని స్థానిక స్థితి ఫోల్డర్‌ను కూడా తొలగించవచ్చు
   (`~/.agentserver/state_stores`, లేదా `AGENTSERVER_STATE_ROOT`).
2. టూల్‌బాక్స్‌ను తొలగించండి. ఆ తర్వాత దాని ఎండ్‌పాయింట్ పనిచేయదు:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   టూల్‌బాక్స్ మీ `azure.yaml`, `azd deploy --all`
   లో ప్రకటించబడి ఉంటే, అది దాన్ని మళ్లీ సృష్టిస్తుంది; దానిని `azure.yaml` నుంచి కూడా తీసివేయండి.
3. ఈ పాఠం కోసం మాత్రమే సృష్టించిన ఏవైనా కనెక్షన్‌లను తొలగించండి:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. ఒకవేళ `azd` ఈ పాఠం కోసం Foundry ప్రాజెక్ట్‌ను సృష్టించి ఉంటే, ఈ ఆదేశాన్ని `azd down` నుంచి అమలు చేయండి
   ఆ ఫోల్డర్‌లో. ఇది ప్రాజెక్ట్ యొక్క రిసోర్స్ గ్రూప్‌ను, అందులోని
   ప్రతిదానితో సహా శాశ్వతంగా తొలగిస్తుంది; కాబట్టి భాగస్వామ్య ప్రాజెక్ట్‌పై దీన్ని అమలు చేయవద్దు. మీరు
   ఒక **ఇప్పటికే ఉన్న** ప్రాజెక్ట్‌ను ఎంచుకుని ఉంటే, `azd down` ప్రాజెక్ట్‌ను, దాని రిసోర్స్ గ్రూప్‌ను
   మరియు మీరు అమలు చేసిన హోస్ట్ చేసిన ఏజెంట్‌ను అలాగే ఉంచుతుంది; ఇక అవసరం లేని వాటిని
   విడిగా (ఉదాహరణకు, Foundry పోర్టల్‌లో).
5. ఈ పాఠం కోసం మాత్రమే రిసోర్స్ గ్రూప్‌ను సృష్టించి ఉంటే, దాన్ని
   బదులుగా Azure పోర్టల్‌లో తొలగించవచ్చు.

చూడండి [రిసోర్స్‌లను శుభ్రపరచండి](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## సమస్య పరిష్కారం

| లక్షణం | ఏమి తనిఖీ చేయాలి |
| --- | --- |
| సెట్టింగ్ లేనందున ఏజెంట్ నిష్క్రమిస్తుంది | దీన్ని కాపీ చేసి `.env.example` లోకి `.env` ప్రతి విలువను పూరించండి. |
| టూల్‌బాక్స్ నుంచి HTTP 401 లేదా 403 వస్తోంది | మళ్లీ సైన్ ఇన్ చేయండి `az login`, అలాగే ప్రాజెక్ట్‌లో మీ పాత్రను తనిఖీ చేయండి. చూడండి [టూల్‌బాక్స్‌కు ఏజెంట్‌ను ప్రామాణీకరించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ఏజెంట్ ప్రారంభమవుతుంది, కానీ దానికి టూల్స్ లేవు | దీన్ని తనిఖీ చేయండి `TOOLBOX_NAME` మరియు డిఫాల్ట్ వెర్షన్‌లో టూల్స్ ఉన్నాయో చూడండి. చూడండి [కనెక్షన్ సమస్యను పరిష్కరించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| ఆమోద ప్రాంప్ట్ కనిపించదు | టూల్‌ను ఇలా గుర్తించలేదు `require_approval=always` మీ ఏజెంట్ ఉపయోగించే వెర్షన్‌లో. వెర్షన్‌ను తనిఖీ చేయండి లేదా దాన్ని నిర్దిష్టంగా ఎంచుకోండి. |
| ఆమోద సమాధానం తిరస్కరించబడింది | కాల్ చేసే ప్రోగ్రామ్ కొత్త సంభాషణలో సమాధానం పంపింది లేదా స్టోరేజ్ ఆఫ్‌లో ఉంది. దాన్ని దీనితో పంపండి `previous_response_id` మరియు `store` ను సెట్ చేయవద్దు `false`. |
| అడగకుండానే కాల్ చేసే ప్రోగ్రామ్ తిరస్కరిస్తుంది | ఇన్‌పుట్ ఇంటరాక్టివ్‌గా లేదు (పైప్ ద్వారా అందించబడింది లేదా CI). కాల్ చేసే ప్రోగ్రామ్‌ను టెర్మినల్‌లో అమలు చేయండి. |
| మిగతావి ఏమైనా | చూడండి [పాఠం 3.16లోని సమస్య పరిష్కారం](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) మరియు [సమస్యను పరిష్కరించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). మద్దతు అభ్యర్థనల్లో టోకెన్‌లను ఎప్పుడూ చేర్చవద్దు. |

## మీ అవగాహనను తనిఖీ చేసుకోండి

1. ఒక టూల్‌ను `require_approval=always`గా గుర్తించారు. ఆమోదం లేని కాల్‌ను ఏది ఆపుతుంది?
   *మీ కోడ్: కాల్ చేసే ప్రోగ్రామ్ వినియోగదారుని అడుగుతుంది; స్పష్టమైన అంగీకారం మాత్రమే దాన్ని ఆమోదిస్తుంది.
   టూల్‌బాక్స్ ఎండ్‌పాయింట్ కాల్‌ను నిరోధించదు.*
2. మీ కాల్ చేసే ప్రోగ్రామ్ టెర్మినల్ లేని CIలో నడుస్తోంది. ఆమోద తనిఖీ ఏమి చేయాలి?
   *కాల్‌ను తిరస్కరించాలి.*
3. మీరు టూల్‌బాక్స్ వెర్షన్ 3ను సృష్టించారు, కానీ ఏజెంట్‌లు ఇప్పటికీ వెర్షన్ 2నే ఉపయోగిస్తున్నారు. ఎందుకు?
   *వెర్షన్ 3ను డిఫాల్ట్‌గా ప్రమోట్ చేయలేదు. దాన్ని ప్రమోట్ చేయండి లేదా ఏజెంట్‌లను దీనికి నిర్దిష్టంగా కేటాయించండి
   వెర్షన్ 3 డెవలపర్ ఎండ్‌పాయింట్.*
4. టూల్ సెర్చ్‌ను ఎప్పుడు ప్రారంభించాలి? *టూల్‌బాక్స్‌లో చాలా టూల్స్ ఉన్నప్పుడు (నేర్చుకోండి
   10–15 కంటే ఎక్కువ టూల్స్‌ను సూచిస్తుంది).*

## సారాంశం మరియు తదుపరి దశ

Foundry టూల్‌బాక్స్ నుంచి టూల్స్ పొందే హోస్ట్ చేసిన ఏజెంట్‌ను మీరు అమలు చేశారు, అలాగే
టూల్‌బాక్స్ దాన్ని అమలు చేయదు కాబట్టి మీ స్వంత కోడ్‌లో ఆమోద తనిఖీని
`require_approval`జోడించారు. వెర్షన్‌లను నిర్దిష్టంగా ఎంచుకోవడం, పెద్ద టూల్‌బాక్స్‌లలో శోధించడం కూడా చూశారు,
వినియోగదారు తరఫున సైన్ ఇన్ చేయడం కూడా చూశారు. గుర్తుంచుకోండి, [శుభ్రపరచి](#clean-up-when-you-finish),
తర్వాత తిరిగి వెళ్లండి [అధునాతన అంశాల అవలోకనానికి](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->