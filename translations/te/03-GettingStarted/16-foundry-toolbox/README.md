# Foundry Toolbox అంటే ఏమిటి?

**ఐచ్ఛికం – క్లౌడ్ అవసరం.** ఈ పాఠం ఉచిత ప్రారంభ స్థాయి అభ్యాస మార్గంలో భాగం కాదు.

**స్థాయి:** మధ్యస్థం; ఐచ్ఛికం. **అంచనా సమయం:** దీనికి 15 నిమిషాలు
మీ వద్ద ఇప్పటికే టూల్‌బాక్స్ ఉంటే ప్రాయోగిక దశలకు, దీనితో సహా 30–45 నిమిషాలు
చదవడానికి. **ముందస్తు అవసరాలు:** [క్లయింట్‌ను సృష్టించండి](../02-client/README.md),
[సర్వర్‌ను పరిశీలించి డీబగ్ చేయండి](../13-mcp-inspector/README.md), మరియు
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ఐచ్ఛిక అభ్యాస మార్గం:** తర్వాత [సర్వర్‌ను పరిశీలించి డీబగ్ చేయండి](../13-mcp-inspector/README.md);
తర్వాత తిరిగి [అభ్యాస మార్గానికి వెళ్లండి](../README.md#your-learning-path).

> [!WARNING]
> **Azure అవసరం (చెల్లింపు వనరులు).** మీకు Azure subscription, ఒక
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> టూల్‌బాక్స్ ఉన్న ప్రాజెక్ట్, అలాగే అమలు చేసిన మోడల్ అవసరం. ఈ వనరులు ఉన్నంతకాలం వాటికి ఛార్జీలు విధించబడవచ్చు
> ఉచిత ప్రారంభ స్థాయి అభ్యాస మార్గాన్ని అనుసరిస్తుంటే ఈ పాఠాన్ని దాటవేయండి; కోర్సులో తర్వాతి దేనికీ
> ఇది అవసరం లేదు.

<!-- Separate callouts. -->

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**హోస్ట్ చేసిన ఎండ్‌పాయింట్ గురించి గమనిక:** ఈ లక్ష్యం ఈ కోర్సులోని స్థానిక కోడ్,
టూలింగ్‌కు వర్తిస్తుంది; Microsoft హోస్ట్ చేసిన సేవకు కాదు. హోస్ట్ చేసిన Foundry Toolbox ఎండ్‌పాయింట్ ఏ MCP
రివిజన్‌ను ఉపయోగిస్తుందో ఈ పాఠం ధృవీకరించదు; అలాగే కోర్సు ఆ ఎండ్‌పాయింట్‌ను
దీనితో పరీక్షించలేదు `2026-07-28`. దేనిపైనైనా ఆధారపడే ముందు `2026-07-28`
ప్రవర్తనను,
[Foundry Toolbox డాక్యుమెంటేషన్‌లో](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
అలాగే మీ క్లయింట్ వాస్తవంగా సంప్రదింపులో కుదుర్చుకునే ప్రోటోకాల్ వెర్షన్‌ను తనిఖీ చేయండి;
[దశ 3 స్క్రిప్ట్](#step-3-list-tools-with-python) దాన్ని చూపిస్తుంది. మీ పురోగతిని ఇందులో నమోదు చేయండి
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## పూర్తయ్యాక వనరులను తొలగించండి

ఈ పాఠం టూల్‌బాక్స్ నుంచి సమాచారాన్ని మాత్రమే చదువుతుంది, కాబట్టి వనరులను సృష్టించదు. ఈ పాఠం కోసం
టూల్‌బాక్స్ లేదా ప్రాజెక్ట్ సృష్టించి ఉంటే, దాని కోసం చెల్లించడం ఆపడానికి తర్వాత దాన్ని తొలగించండి:
కింది విధంగా:

1. మీ షెల్ నుంచి యాక్సెస్ టోకెన్‌ను తొలగించండి (చూడండి [దశ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShellలో, లేదా `unset TOKEN` bashలో.
2. దీనితో టూల్‌బాక్స్‌ను తొలగించండి
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 లేదా తదుపరి వెర్షన్, దీనితో `microsoft.foundry` ఎక్స్‌టెన్షన్), లేదా దాన్ని తొలగించండి
   Foundry Toolkitలోని Toolboxes ట్యాబ్ నుంచి:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   టూల్‌బాక్స్‌ను తొలగించిన తర్వాత, దాని ఎండ్‌పాయింట్ పనిచేయడం ఆగిపోతుంది.
3. ఈ పాఠం కోసం మాత్రమే వనరుల సమూహాన్ని సృష్టించి ఉంటే, Azure పోర్టల్‌లో ఆ వనరుల
   సమూహాన్ని తొలగించండి, లేదా ప్రాజెక్ట్ ఫోల్డర్ నుంచి ఈ ఆదేశాన్ని అమలు చేయండి `azd down` దాన్ని సృష్టించిన
   ప్రాజెక్ట్‌లో. `azd down` ఇది ఆ వనరుల సమూహంలోని ప్రతిదాన్నీ శాశ్వతంగా తొలగిస్తుంది,
   కాబట్టి భాగస్వామ్య లేదా ఇప్పటికే ఉన్న ప్రాజెక్ట్‌పై దీన్ని అమలు చేయవద్దు. చూడండి
   [వనరులను తొలగించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## మీరు ఏమి నేర్చుకుంటారు

ఈ పాఠం ముగిసేసరికి, మీరు చేయగలిగేవి:

- Foundry toolbox అంటే ఏమిటో, అది ఏయే రకాల టూల్‌లను సమూహపరచగలదో వివరించడం.
- ఏజెంట్లు టూల్‌బాక్స్‌కు ఎలా కనెక్ట్ అవుతారో వివరించడం.
- Microsoft Entra IDతో సైన్ ఇన్ చేసి, MCP Inspectorతో టూల్‌బాక్స్‌లోని టూల్‌లను జాబితా చేయడం
  మరియు Python MCP క్లయింట్‌తో జాబితా చేయడం.
- ఎందుకు `require_approval=always` స్వయంగా టూల్ కాల్‌ను ఆపదో వివరించడం.

## Toolkit, Toolbox, bridge వేర్వేరు అంశాలు

**Foundry Toolkit** ఒక VS Code ఎక్స్‌టెన్షన్. **Foundry Toolbox** ఒక నిర్వహిత
Foundry ప్రాజెక్ట్‌లోని MCP ఎండ్‌పాయింట్; ఈ పాఠంలో వివరించేది ఇదే. అయితే
**MCP bridge** లోని [పాఠం 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
మీ స్వంత కోడ్ MCP టూల్‌లను ఏజెంట్‌కు అందించే కోర్సు నమూనా. చూడండి
దీనిని [పోలిక పట్టికలో](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) మరియు
పదకోశంలో [కూడా చూడండి](../../00-Introduction/glossary.md#foundry-toolbox).

## టూల్‌బాక్స్ అంటే ఏమిటి?

ఒక [టూల్‌బాక్స్](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
అనేది Foundry అందించే ఎంపిక చేసిన టూల్‌ల సమూహం; అవి దీని ద్వారా అందుబాటులో ఉంటాయి **ఒకే MCP-అనుకూల
ఎండ్‌పాయింట్.**. దీన్ని Foundry ప్రాజెక్ట్‌లో ఒకసారి నిర్మిస్తే, యాక్సెస్ ఉన్న ఏ ఏజెంట్ లేదా MCP క్లయింట్ అయినా
దాని టూల్‌లను కనుగొని ఉపయోగించగలదు. ప్రతి టూల్‌కు సంబంధించిన ఆధారాలు మీ ఏజెంట్ కోడ్‌లో కాకుండా
ప్రాజెక్ట్ కనెక్షన్‌లలో ఉంటాయి.

టూల్‌బాక్స్‌లో చేసే ప్రతి మార్పు మార్చలేని ఒక **వెర్షన్‌ను సృష్టిస్తుంది.**. మొదటి వెర్షన్
అవుతుంది `default_version`; తర్వాతి వెర్షన్‌లను ఏజెంట్‌లు చూడకముందు ప్రమోట్
చేయాలి.

### టూల్‌బాక్స్ సమూహపరచగల టూల్ రకాలు

మద్దతు ఉన్న టూల్‌ల జాబితా [ప్రకారం](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ఒక టూల్‌బాక్స్‌లో ఇవి కలపవచ్చు:

- [MCP సర్వర్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  వీటితో సహా [కనెక్టర్ నేమ్‌స్పేస్‌ల ద్వారా పనిచేసే నిర్వహిత MCP సర్వర్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**ప్రివ్యూ**)
- [OpenAPI టూల్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ఏజెంట్-టు-ఏజెంట్ (A2A) టూల్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [వెబ్ శోధన](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), కోడ్ ఇంటర్‌ప్రెటర్, ఫైల్ శోధన, బ్రౌజర్
  ఆటోమేషన్, Fabric IQ, Work IQ మరియు రిమైండర్ టూల్
- [టూల్ శోధన](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ఇది జోడిస్తుంది `tool_search` మరియు `call_tool` పెద్ద టూల్‌బాక్స్‌ల కోసం సహాయకాలను
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**ప్రివ్యూ**)

కొన్ని ఏజెంట్ టూల్‌లను టూల్‌బాక్స్‌లో చేర్చలేరు; ఉదాహరణకు
[ఫంక్షన్ కాలింగ్](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ప్రతి ప్రాంతంలో లేదా ప్రతి మోడల్‌తోనూ అన్ని టూల్ రకాలు అందుబాటులో ఉండవు.

## టూల్‌బాక్స్ ఏజెంట్‌లకు ఎలా కనెక్ట్ అవుతుంది

టూల్‌బాక్స్ అనేది Streamable HTTP ద్వారా చేరుకునే MCP సర్వర్. కాలర్లు
scope కోసం Microsoft Entra bearer tokenను పంపుతారు `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*వచన రూప వివరణ:* ఒక ఏజెంట్ లేదా MCP క్లయింట్ Entra
టోకెన్‌తో ఒక టూల్‌బాక్స్ ఎండ్‌పాయింట్‌కు MCP అభ్యర్థనలను పంపుతుంది. టూల్‌బాక్స్ ప్రతి కాల్‌ను సంబంధిత
MCP సర్వర్, OpenAPI టూల్, A2A ఏజెంట్ లేదా అంతర్నిర్మిత టూల్‌కు పంపుతుంది; ఇందుకు
ప్రాజెక్ట్ కనెక్షన్‌లలో నిల్వ చేసిన ఆధారాలను ఉపయోగిస్తుంది.

కనెక్ట్ అయ్యే సాధారణ మార్గాలు:

- **హోస్ట్ చేసిన ఏజెంట్‌లు** Microsoft నిర్వహించే
  [Python మరియు .NET ఇంటిగ్రేషన్‌లతో](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (చూడండి [హోస్ట్ చేసిన ఏజెంట్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** దీనితో [LangChainతో Foundry Toolboxను ఉపయోగించండి](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ఏ MCP క్లయింట్ అయినా**, ఉదాహరణకు MCP Inspector లేదా ఈ
  పాఠంలోని Python క్లయింట్; టూల్‌బాక్స్ ఏ టూల్‌లను అందిస్తుందో తనిఖీ చేయడానికి.

టూల్‌బాక్స్‌కు రెండు [ఎండ్‌పాయింట్ నమూనాలు ఉన్నాయి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| పాత్ర | ఎండ్‌పాయింట్ | దీన్ని ఉపయోగించేది |
| --- | --- | --- |
| వినియోగదారు | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ఏజెంట్‌లను కనెక్ట్ చేస్తుంది; ఎల్లప్పుడూ అందించేది `default_version` |
| డెవలపర్ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | ప్రమోట్ చేయడానికి ముందు నిర్దిష్ట వెర్షన్‌ను పరీక్షించండి |

`{project_endpoint}` ఇలా కనిపిస్తుంది
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### అనుమతిని నిర్వహించాల్సింది మీ ఏజెంట్

టూల్‌బాక్స్ ఒక టూల్‌ను ఇలా గుర్తించవచ్చు `require_approval=always`. ఎండ్‌పాయింట్ **ఆ టూల్ కోసం
నిరోధించదు** `tools/call` : ఎవరినీ అడగకుండానే ఏజెంట్ దాన్ని కాల్ చేయగలదు. మీ ఏజెంట్ కోడ్‌లోనే టూల్ పేరు,
ఆర్గ్యుమెంట్‌లను వినియోగదారుకు చూపించి, అవును అనే సమాధానం కోసం వేచి ఉండి, ఆ తర్వాతే కాల్ చేయాలి. సిస్టమ్ ప్రాంప్ట్ ఒక్కటే
దీన్ని అమలు చేయదు. చూడండి
ఇంకా
[టూల్ అనుమతిని అమలు చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
లోని అనుమతి మార్గదర్శకం [మీ క్లయింట్‌కు LLMను జోడించండి](../03-llm-client/README.md),
మరియు టైప్ చేసిన`yes` అనుమతి
[పాఠం 5.13లో](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

టూల్‌లను జాబితా చేయడం వల్ల అవి నడవవు. ఈ పాఠంలోని ఉదాహరణలు టూల్‌లను జాబితా చేయడం మాత్రమే చేస్తాయి.

## ప్రారంభించడానికి ముందు

మీకు ఇవి అవసరం:

- ఇప్పటికే టూల్‌బాక్స్ ఉన్న Foundry ప్రాజెక్ట్. టూల్‌బాక్స్ సృష్టించడానికి, అనుసరించండి
  [టూల్‌బాక్స్‌ను సృష్టించి నిర్వహించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  లేదా [టూల్‌బాక్స్ త్వరిత ప్రారంభ మార్గదర్శకాన్ని](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- ప్రాజెక్ట్‌లో **Foundry User** పాత్ర
  ([ముందస్తు అవసరాలు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- తో పాటు [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  దీనితో సైన్ ఇన్ చేసి ఉండాలి `az login` ప్రాజెక్ట్ ఉన్న టెనెంట్‌కు.
- MCP Inspector కోసం Node.js 26.14.0 LTS, Python క్లయింట్ కోసం Python 3.13.

### టూల్‌బాక్స్ ఎండ్‌పాయింట్‌ను పొందండి

దీన్ని ఉపయోగించండి **వినియోగదారు** ఎండ్‌పాయింట్. ఈ రెండింటిలో ఏదో ఒకటి:

- VS Codeలో, ఎంచుకోండి **Activity Barలోని Foundry Toolkitను.** My Resources కింద
  **మీ ప్రాజెక్ట్‌ను విస్తరించి, ఆపై**, Toolsను ఎంచుకోండి **.**. Toolboxes **ట్యాబ్‌లో,**
  కాలమ్‌లోని విలువను కాపీ చేయండి **Endpoint URL** .
- లేదా అమలు చేయండి `azd ai toolbox show <toolbox-name>` పై వినియోగదారు నమూనా నుంచి URLను రూపొందించండి.
  దాన్ని ఎన్విరాన్‌మెంట్ వేరియబుల్‌లో నిల్వ చేయండి. PowerShellలో:

bashలో:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

దశ 1: సైన్ ఇన్ చేసి టోకెన్ పొందండి

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspectorకు bearer token అవసరం. Foundry కోసం స్వల్పకాలిక Entra tokenను పొంది,

దాన్ని ఎన్విరాన్‌మెంట్ వేరియబుల్‌లో ఉంచండి. URLలో టోకెన్‌ను ఎప్పుడూ ఉంచవద్దు.
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

టోకెన్‌ను పాస్‌వర్డ్‌లా పరిగణించండి. దాన్ని ప్రింట్ చేయవద్దు, పంచుకోవద్దు లేదా కమిట్ చేయవద్దు.

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> కమాండ్ లైన్‌లో టైప్ చేసిన టోకెన్‌లు షెల్ హిస్టరీలో లేదా ప్రాసెస్
> జాబితాల్లో చేరవచ్చు; కాబట్టి పని పూర్తయ్యాక వేరియబుల్‌ను క్లియర్ చేయండి
> చూడండి (శుభ్రపరచండి
> [దశ 2: MCP Inspectorతో టూల్‌లను జాబితా చేయండి](#clean-up-when-you-finish)).

## పిన్ చేసిన Inspector CLIని టూల్‌బాక్స్‌పై అమలు చేయండి. ఇది పంపేది

మరియు `tools/list` ఫలితాన్ని ప్రింట్ చేస్తుంది.
PowerShell:

bash:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

ఫలితంలోని ప్రతి టూల్‌లో ఇవి ఉంటాయి:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, ఒక `name`, ఒక `description`, అలాగే `inputSchema`,
టూల్‌బాక్స్ టూల్‌ల కోసం ఒక `_meta.tool_configuration.require_approval` విలువ. Inspector వాటిని ప్రింట్ చేసేటప్పుడు సున్నితమైన హెడర్‌లను దాచిపెడుతుంది.
Inspector ఎంపికల గురించి మరింత తెలుసుకోవడానికి, చూడండి
సర్వర్‌ను పరిశీలించి డీబగ్ చేయండి [దశ 3: Pythonతో టూల్‌లను జాబితా చేయండి](../13-mcp-inspector/README.md).

## ఈ

స్క్రిప్ట్ దీనితో సైన్ ఇన్ చేస్తుంది [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) ఇది మీ
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
సెషన్‌ను మళ్లీ ఉపయోగిస్తుంది. ఇది టూల్‌బాక్స్‌కు కనెక్ట్ అయి, ప్రతి `az login` టూల్‌ను జాబితా చేసి, టూల్ పేరు, అనుమతి సెట్టింగ్, వివరణను ప్రింట్ చేస్తుంది. ఇది ఎప్పుడూ
టూల్‌ను కాల్ చేయదు; టోకెన్‌ను కూడా ప్రింట్ చేయదు.
ఫోల్డర్ నుంచి

కింది విధంగా: `16-foundry-toolbox/python` స్క్రిప్ట్ చదివేది

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

ఎన్విరాన్‌మెంట్ నుంచి. బదులుగా మీరు కాపీ చేయవచ్చు `TOOLBOX_ENDPOINT` దీనికి
`.env.example` మరియు అక్కడ ఎండ్‌పాయింట్‌ను అతికించవచ్చు; `.env` దీనిని `.env` Git పట్టించుకోదు. వేరియబుల్ లేకపోతే, సైన్ ఇన్ చేయడానికి ముందే స్క్రిప్ట్ ఆగిపోతుంది.
స్క్రిప్ట్‌లోని ప్రధాన భాగం టోకెన్‌ను హెడర్‌గా పంపి, టూల్‌లను అడుగుతుంది:

దీనివల్ల సర్వర్‌కు అవసరమైతే క్లయింట్ పాత కనెక్షన్ హ్యాండ్‌షేక్‌కు తిరిగి మారగలదు.

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` క్లయింట్ వాస్తవంగా కుదుర్చుకున్న ప్రోటోకాల్ వెర్షన్‌ను స్క్రిప్ట్ ప్రింట్ చేస్తుంది,
కాబట్టి మీ టూల్‌బాక్స్ ఏది ఉపయోగించిందో చూడవచ్చు.
ఉదాహరణ అవుట్‌పుట్

కేవలం ఉదాహరణ కోసం; మీ టూల్ పేర్లు, వెర్షన్, వివరణలు (భిన్నంగా ఉంటాయి
ఒకవేళ):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

ను ఏజెంట్ ఉపయోగిస్తే, దాన్ని కాల్ చేయడానికి ముందు వినియోగదారుని `send_email` అడగాల్సిన బాధ్యత ఏజెంట్ కోడ్‌దే.
ఇతర భాషలు

## Microsoft టూల్‌బాక్స్ ఇంటిగ్రేషన్‌లను

Python మరియు .NET **కోసం మాత్రమే నిర్వహిస్తుంది; అందువల్ల ఈ** పాఠంలో TypeScript, Java లేదా Rust ఉదాహరణలు లేవు. మరో భాష నుంచి టూల్‌బాక్స్‌ను కాల్ చేయడానికి,
సాధారణ MCP Streamable HTTP క్లయింట్‌ను ఉపయోగించి, మీ స్వంత
Entra tokenను పొందాలి
, అలాగే హోస్ట్ చేసిన ఏజెంట్ `https://ai.azure.com/.default`రన్‌టైమ్ కాంట్రాక్ట్‌ను మీరే అమలు చేయాలి
హోస్ట్ చేసిన ఏజెంట్‌తో టూల్‌బాక్స్‌ను ఉపయోగించండి
([ఇతర భాషల కోసం ఉదాహరణలు, అనుకూల సైన్-ఇన్ కోడ్ లేకుండా చూపగలిగినప్పుడు ప్రణాళికలో ఉన్నాయి.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
సమస్య పరిష్కారం
లక్షణం

## తనిఖీ చేయాల్సింది

| HTTP 401 | టోకెన్ గడువు ముగిసింది లేదా తప్పు scopeను ఉపయోగించింది. దీని కోసం కొత్త టోకెన్ పొందండి |
| --- | --- |
| HTTP 403 | రెండు యాక్సెస్ తనిఖీలు ఉంటాయి: టూల్‌బాక్స్‌ను పిలిచే మీ గుర్తింపు, అలాగే టూల్‌బాక్స్ ప్రతి దిగువ స్థాయి టూల్‌ను పిలవడం. ముందుగా ప్రాజెక్ట్, వెర్షన్, మీ పాత్రను తనిఖీ చేయండి; చూడండి `https://ai.azure.com/.default`. |
| టూల్‌బాక్స్ ప్రామాణీకరణ | టూల్‌లు లేవు లేదా ఆశించిన దానికంటే తక్కువగా ఉన్నాయి [టూల్‌బాక్స్ పేరు, అలాగే డిఫాల్ట్ వెర్షన్‌లో టూల్‌లు ఉన్నాయో లేదో తనిఖీ చేయండి. MCP, A2A లేదా OpenAPI టూల్‌ల కోసం, వాటి కనెక్షన్‌లు, అనుమతులను తనిఖీ చేయండి. అంతర్నిర్మిత టూల్‌లు ఇంకా సిద్ధమవుతూ ఉండవచ్చు; కొన్ని సెకన్లు వేచి మళ్లీ ప్రయత్నించండి.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| సమస్య | తనిఖీ చేయాల్సింది |
| కొత్త వెర్షన్‌కు చెందిన సాధనాలు కనిపించవు | వినియోగదారు ఎండ్‌పాయింట్ డిఫాల్ట్ వెర్షన్‌ను మాత్రమే అందిస్తుంది. [వెర్షన్‌ను ప్రమోట్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), లేదా డెవలపర్ ఎండ్‌పాయింట్‌తో దాన్ని పరీక్షించండి. |
| మరేదైనా | అనుసరించండి [సమస్యలను పరిష్కరించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) మరియు [డిస్కవరీ వైఫల్యాలను నిర్ధారించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). మద్దతు అభ్యర్థనల్లో టోకెన్‌లను ఎప్పుడూ చేర్చవద్దు. |

## మీ అవగాహనను పరీక్షించుకోండి

1. నిర్వహిత MCP ఎండ్‌పాయింట్ ఏది: Foundry Toolkit లేదా Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit అనేది VS Code ఎక్స్‌టెన్షన్.*
2. ఒక సాధనానికి ఇలా గుర్తు పెట్టారు `require_approval=always`. toolbox ఒక
   `tools/call` ఎవరూ ఆమోదించని దాన్ని తిరస్కరిస్తుందా? *కాదు. మీ ఏజెంట్ కోడ్ వినియోగదారుని
   ముందుగా అడగాలి.*
3. ఏజెంట్లలో వినియోగదారు ఎండ్‌పాయింట్‌ను ఎందుకు ఉపయోగించాలి? *ఇది ఎల్లప్పుడూ డిఫాల్ట్
   వెర్షన్‌ను అందిస్తుంది, కాబట్టి ఏజెంట్ కోడ్‌ను మార్చకుండా కొత్త వెర్షన్‌ను ప్రమోట్ చేయవచ్చు.*

## సారాంశం మరియు తదుపరి దశ

Foundry toolbox అనేక రకాల సాధనాలను ఒకే MCP ఎండ్‌పాయింట్ వెనుక ఉంచుతుంది; సైన్ ఇన్ చేసేది
Microsoft Entra IDతో. మీరు Inspector మరియు Pythonతో దాని సాధనాలను జాబితా చేశారు
వాటిలో దేనినీ అమలు చేయకుండా. శుభ్రం చేయాలని గుర్తుంచుకోండి [శుభ్రం చేయండి](#clean-up-when-you-finish),
ఆపై తిరిగి వెళ్లండి [అభ్యాస మార్గానికి](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->