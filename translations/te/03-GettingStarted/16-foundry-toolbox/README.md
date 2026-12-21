# Foundry Toolbox అంటే ఏమిటి?

**ఐచ్ఛికం – క్లౌడ్ అవసరం.** ఈ పాఠం ఉచిత ప్రారంభ స్థాయి అభ్యాస మార్గంలో భాగం కాదు.

**స్థాయి:** మధ్యస్థం; ఐచ్ఛికం. **ప్రణాళికా అంచనా:** దీనికి 15 నిమిషాలు
మీ వద్ద ఇప్పటికే టూల్‌బాక్స్ ఉంటే చేతితో చేసే దశలకు, ఇందులోని
పఠనంతో కలిపి 30–45 నిమిషాలు పడుతుంది. **ముందస్తు అవసరాలు:** [క్లయింట్‌ను సృష్టించండి](../02-client/README.md),
[సర్వర్‌ను తనిఖీ చేసి డీబగ్ చేయండి](../13-mcp-inspector/README.md), అలాగే
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ఐచ్ఛిక మార్గం:** తర్వాత [సర్వర్‌ను తనిఖీ చేసి డీబగ్ చేయండి](../13-mcp-inspector/README.md);
తిరిగి [అభ్యాస మార్గానికి](../README.md#your-learning-path).

> [!WARNING]
> **Azure అవసరం (చెల్లింపు వనరులు).** మీకు Azure సబ్‌స్క్రిప్షన్, ఒక
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> టూల్‌బాక్స్‌తో కూడిన ప్రాజెక్ట్, అలాగే అమలు చేసిన మోడల్ అవసరం. ఈ వనరులు ఉన్నంతకాలం వాటికి ఖర్చు కావచ్చు
> ఉచిత ప్రారంభ స్థాయి అభ్యాస మార్గాన్ని అనుసరిస్తుంటే ఈ పాఠాన్ని వదిలేయండి; కోర్సులోని తర్వాతి భాగాలేవీ దీనిపై ఆధారపడవు.
> దీనిపై ఆధారపడవు.

<!-- Separate callouts. -->

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**హోస్ట్ చేసిన ఎండ్‌పాయింట్ గురించిన గమనిక:** ఆ లక్ష్యం ఈ కోర్సులోని స్థానిక కోడ్,
సాధనాలకు వర్తిస్తుంది; Microsoft హోస్ట్ చేసిన సేవకు కాదు. హోస్ట్ చేసిన Foundry Toolbox ఎండ్‌పాయింట్ ఏ MCP
రివిజన్‌ను ఉపయోగిస్తుందో ఈ పాఠం ధృవీకరించదు; అలాగే కోర్సు ఆ ఎండ్‌పాయింట్‌ను
దీనితో పరీక్షించలేదు `2026-07-28`. ఏదైనా `2026-07-28`
ప్రవర్తనపై ఆధారపడే ముందు,
[Foundry Toolbox డాక్యుమెంటేషన్‌ను](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
మరియు మీ క్లయింట్ వాస్తవంగా చర్చించి అంగీకరించే ప్రోటోకాల్ వెర్షన్‌ను తనిఖీ చేయండి;
[దశ 3 స్క్రిప్ట్](#step-3-list-tools-with-python) దాన్ని ప్రింట్ చేస్తుంది. పురోగతిని ఇక్కడ ట్రాక్ చేయండి:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## పని పూర్తయ్యాక వనరులను తొలగించండి

ఈ పాఠం టూల్‌బాక్స్ నుంచి సమాచారాన్ని మాత్రమే చదువుతుంది కాబట్టి, వనరులను సృష్టించదు. ఈ పాఠం కోసమే మీరు
టూల్‌బాక్స్ లేదా ప్రాజెక్ట్‌ను సృష్టించి ఉంటే, దానికి చెల్లించడం ఆపేందుకు తర్వాత దాన్ని తొలగించండి:
దాన్ని తొలగించండి:

1. మీ షెల్ నుంచి యాక్సెస్ టోకెన్‌ను తొలగించండి (చూడండి [దశ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShellలో, లేదా `unset TOKEN` bashలో.
2. దీనితో టూల్‌బాక్స్‌ను తొలగించండి
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 లేదా ఆ తర్వాతి వెర్షన్‌తో పాటు `microsoft.foundry` ఎక్స్‌టెన్షన్‌ను), లేదా దీన్ని తొలగించండి
   Foundry Toolkitలోని Toolboxes ట్యాబ్ నుంచి:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   టూల్‌బాక్స్‌ను తొలగించిన తర్వాత, దాని ఎండ్‌పాయింట్ పనిచేయడం ఆగిపోతుంది.
3. ఈ పాఠం కోసమే మీరు రిసోర్స్ గ్రూప్‌ను సృష్టించి ఉంటే, Azure పోర్టల్‌లో ఆ రిసోర్స్
   గ్రూప్‌ను తొలగించండి, లేదా ప్రాజెక్ట్ ఫోల్డర్ నుంచి `azd down` దీన్ని అమలు చేయండి; ఆ ఫోల్డర్
   దాన్ని సృష్టించింది. `azd down` ఇది ఆ రిసోర్స్ గ్రూప్‌లోని ప్రతిదాన్నీ శాశ్వతంగా తొలగిస్తుంది
   కాబట్టి షేర్ చేసిన లేదా ఇప్పటికే ఉన్న ప్రాజెక్ట్‌పై దీన్ని అమలు చేయవద్దు. చూడండి
   [వనరులను శుభ్రపరచండి](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## మీరు నేర్చుకునేది

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- Foundry toolbox అంటే ఏమిటో, అది ఏ రకాల టూల్‌లను సమూహపరచగలదో వివరించగలరు.
- ఏజెంట్లు టూల్‌బాక్స్‌కు ఎలా కనెక్ట్ అవుతారో వివరించగలరు.
- Microsoft Entra IDతో సైన్ ఇన్ చేసి, MCP Inspectorతో టూల్‌బాక్స్ టూల్‌లను జాబితా చేయగలరు
  అలాగే Python MCP క్లయింట్‌తోనూ జాబితా చేయగలరు.
- ఎందుకు `require_approval=always` అనేది ఒక్కటే టూల్ కాల్‌ను ఆపదో వివరించగలరు.

## Toolkit, Toolbox, bridge వేర్వేరు విషయాలు

**Foundry Toolkit** ఒక VS Code ఎక్స్‌టెన్షన్. **Foundry Toolbox** ఒక నిర్వహిత
Foundry ప్రాజెక్ట్‌లోని MCP ఎండ్‌పాయింట్; ఈ పాఠం ఇందులోని అంశం. అయితే
**MCP bridge** లోని [పాఠం 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
మీ స్వంత కోడ్ MCP టూల్‌లను ఏజెంట్‌కు అందించే కోర్సు నమూనా. చూడండి
దీనిని [పోలిక పట్టికలో](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) మరియు
పదకోశంలో [చూడండి](../../00-Introduction/glossary.md#foundry-toolbox).

## టూల్‌బాక్స్ అంటే ఏమిటి?

ఒక [టూల్‌బాక్స్](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
అనేది Foundry అందించే ఎంపిక చేసిన టూల్‌ల సమాహారం; వీటిని **ఒక MCP-అనుకూల
ఎండ్‌పాయింట్**. ద్వారా అందిస్తుంది. Foundry ప్రాజెక్ట్‌లో దాన్ని ఒకసారి రూపొందిస్తే, యాక్సెస్ ఉన్న ఏ ఏజెంట్ లేదా MCP క్లయింట్ అయినా
దాని టూల్‌లను కనుగొని ఉపయోగించగలదు. ప్రతి టూల్‌కు సంబంధించిన క్రెడెన్షియల్స్ మీ ఏజెంట్ కోడ్‌లో కాకుండా
ప్రాజెక్ట్ కనెక్షన్‌లలో ఉంటాయి.

టూల్‌బాక్స్‌లో చేసే ప్రతి మార్పు ఒక మార్పులేని **వెర్షన్‌ను సృష్టిస్తుంది**. మొదటి వెర్షన్
అవుతుంది `default_version`; ఏజెంట్లు వాటిని చూడాలంటే, తర్వాతి వెర్షన్‌లను ప్రమోట్ చేయాలి
.

### టూల్‌బాక్స్‌లో సమూహపరచగల టూల్ రకాలు

దీనిలోని [మద్దతు ఉన్న టూల్‌ల జాబితా ప్రకారం](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ఒక టూల్‌బాక్స్‌లో ఇవి కలపవచ్చు:

- [MCP సర్వర్లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  వీటితో పాటు [కనెక్టర్ నేమ్‌స్పేస్‌లతో పనిచేసే నిర్వహిత MCP సర్వర్లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**ప్రివ్యూ**)
- [OpenAPI టూల్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ఏజెంట్-టు-ఏజెంట్ (A2A) టూల్‌లు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [వెబ్ శోధన](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), కోడ్ ఇంటర్‌ప్రెటర్, ఫైల్ శోధన, బ్రౌజర్
  ఆటోమేషన్, Fabric IQ, Work IQ, రిమైండర్ టూల్
- [టూల్ శోధన](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  జోడించేది `tool_search` మరియు `call_tool` పెద్ద టూల్‌బాక్స్‌ల కోసం సహాయకాలు
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**ప్రివ్యూ**)

కొన్ని ఏజెంట్ టూల్‌లను టూల్‌బాక్స్‌లో చేర్చలేరు; వాటిలో
[ఫంక్షన్ కాలింగ్](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ప్రతి ప్రాంతంలోనూ లేదా ప్రతి మోడల్‌తోనూ అన్ని టూల్ రకాలు అందుబాటులో ఉండవు.

## ఏజెంట్లకు టూల్‌బాక్స్ ఎలా కనెక్ట్ అవుతుంది

టూల్‌బాక్స్ అనేది Streamable HTTP ద్వారా చేరుకునే MCP సర్వర్. కాలర్లు
స్కోప్ కోసం Microsoft Entra బేరర్ టోకెన్‌ను పంపుతారు `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*వచన రూపాంతరం:* ఏజెంట్ లేదా MCP క్లయింట్, Entra
టోకెన్‌తో ఒక టూల్‌బాక్స్ ఎండ్‌పాయింట్‌కు MCP అభ్యర్థనలను పంపుతుంది. టూల్‌బాక్స్ ప్రతి కాల్‌ను సంబంధిత
MCP సర్వర్, OpenAPI టూల్, A2A ఏజెంట్ లేదా అంతర్నిర్మిత టూల్‌కు, ప్రాజెక్ట్ కనెక్షన్‌లలో
నిల్వ చేసిన క్రెడెన్షియల్స్‌ను ఉపయోగించి పంపుతుంది.

కనెక్ట్ అయ్యే సాధారణ మార్గాలు:

- **హోస్ట్ చేసిన ఏజెంట్లు** Microsoft నిర్వహించే
  [Python మరియు .NET అనుసంధానాలతో](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (చూడండి [హోస్ట్ చేసిన ఏజెంట్లు](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** తో [Foundry Toolboxను LangChainతో ఉపయోగించండి](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ఏదైనా MCP క్లయింట్**, ఉదాహరణకు MCP Inspector లేదా ఈ
  పాఠంలోని Python క్లయింట్—టూల్‌బాక్స్ ఏ టూల్‌లను అందిస్తుందో తనిఖీ చేయడానికి.

టూల్‌బాక్స్‌లో రెండు [ఎండ్‌పాయింట్ నమూనాలు ఉన్నాయి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| పాత్ర | ఎండ్‌పాయింట్ | దీన్ని ఉపయోగించండి |
| --- | --- | --- |
| వినియోగదారు | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ఏజెంట్లను కనెక్ట్ చేయండి; ఎల్లప్పుడూ `default_version` |
| డెవలపర్ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | ప్రమోట్ చేయడానికి ముందు నిర్దిష్ట వెర్షన్‌ను పరీక్షించండి |

`{project_endpoint}` ఇలా కనిపిస్తుంది
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ఆమోదం పొందడం మీ ఏజెంట్ బాధ్యత

టూల్‌బాక్స్ ఒక టూల్‌ను ఇలా గుర్తించవచ్చు: `require_approval=always`. అయితే ఎండ్‌పాయింట్ **ఆ టూల్ కోసం
నిలిపివేయదు** `tools/call` : ఎవరినీ అడగకుండానే ఏజెంట్ దాన్ని పిలవగలదు. మీ ఏజెంట్ కోడ్ వినియోగదారుకు టూల్ పేరు, దాని
ఆర్గ్యుమెంట్‌లను చూపించి, సమ్మతి కోసం వేచి ఉండి, ఆ తర్వాతే కాల్ చేయాలి. సిస్టమ్ ప్రాంప్ట్ ఒక్కటే
దీన్ని అమలు చేయదు. చూడండి
దీన్ని అమలు చేయదు. చూడండి
[టూల్ ఆమోదాన్ని అమలు చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
లోని ఆమోద మార్గదర్శకత్వం [మీ క్లయింట్‌కు LLMను జోడించండి](../03-llm-client/README.md),
మరియు టైప్ చేసిన`yes` ఆమోదం, ఇందులో
[పాఠం 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

టూల్‌లను జాబితా చేయడం వల్ల అవి అమలు కావు. ఈ పాఠంలోని ఉదాహరణలు టూల్‌లను జాబితా చేయడం మాత్రమే చేస్తాయి.

## ప్రారంభించడానికి ముందు

మీకు ఇవి అవసరం:

- ఇప్పటికే టూల్‌బాక్స్ ఉన్న Foundry ప్రాజెక్ట్. కొత్తదాన్ని సృష్టించడానికి, ఈ సూచనలను అనుసరించండి:
  [టూల్‌బాక్స్‌ను సృష్టించి నిర్వహించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  లేదా [టూల్‌బాక్స్ త్వరితప్రారంభ మార్గదర్శిని.](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- ప్రాజెక్ట్‌లో **Foundry User** పాత్ర
  ([ముందస్తు అవసరాలు](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ప్రాజెక్ట్‌కు సైన్ ఇన్ చేసిన [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  తో `az login` ప్రాజెక్ట్‌కు చెందిన టెనెంట్‌లోకి.
- MCP Inspector కోసం Node.js 26.14.0 LTS, Python క్లయింట్ కోసం Python 3.13.

### టూల్‌బాక్స్ ఎండ్‌పాయింట్‌ను పొందండి

వినియోగదారు **ఎండ్‌పాయింట్‌ను ఉపయోగించండి. ఈ రెండింటిలో ఏదో ఒకటి:** ఎండ్‌పాయింట్‌ను ఉపయోగించండి. ఈ రెండింటిలో ఏదో ఒకటి:

- VS Codeలో, ఎంచుకోండి **Foundry Toolkit** Activity Barలో. My Resources కింద
  **మీ ప్రాజెక్ట్‌ను విస్తరించి, తర్వాత**, మీ ప్రాజెక్ట్‌ను విస్తరించి, తర్వాత **Tools**. ట్యాబ్‌లోని **Toolboxes**
  ట్యాబ్‌లో **Endpoint URL** కాలమ్‌లోని విలువను కాపీ చేయండి.
- లేదా దీన్ని అమలు చేయండి `azd ai toolbox show <toolbox-name>` మరియు పై వినియోగదారు నమూనా నుంచి URLను రూపొందించండి.
  మరియు పై వినియోగదారు నమూనా నుంచి URLను రూపొందించండి.

దాన్ని ఎన్విరాన్‌మెంట్ వేరియబుల్‌లో భద్రపరచండి. PowerShellలో:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bashలో:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## దశ 1: సైన్ ఇన్ చేసి టోకెన్ పొందండి

Inspectorకు బేరర్ టోకెన్ అవసరం. Foundry కోసం స్వల్పకాలిక Entra టోకెన్‌ను పొంది,
దాన్ని ఎన్విరాన్‌మెంట్ వేరియబుల్‌లో ఉంచండి. టోకెన్‌ను URLలో ఎప్పుడూ పెట్టవద్దు.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> టోకెన్‌ను పాస్‌వర్డ్‌లా పరిగణించండి. దాన్ని ప్రింట్ చేయవద్దు, షేర్ చేయవద్దు లేదా కమిట్ చేయవద్దు.
> కమాండ్ లైన్‌లో టైప్ చేసిన టోకెన్‌లు షెల్ హిస్టరీలో లేదా ప్రాసెస్
> జాబితాల్లో చేరవచ్చు. కాబట్టి పని పూర్తయ్యాక వేరియబుల్‌ను తొలగించండి (చూడండి
> [శుభ్రపరచండి](#clean-up-when-you-finish)).

## దశ 2: MCP Inspectorతో టూల్‌లను జాబితా చేయండి

పిన్ చేసిన Inspector CLIని టూల్‌బాక్స్‌పై అమలు చేయండి. అది `tools/list` ను పంపి
ఫలితాన్ని ప్రింట్ చేస్తుంది.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

ఫలితంలోని ప్రతి టూల్‌కు ఒక `name`, ఒక `description`, ఒక `inputSchema`, మరియు
టూల్‌బాక్స్ టూల్‌ల కోసం ఒక `_meta.tool_configuration.require_approval` విలువ ఉంటాయి. వాటిని ప్రింట్ చేసేటప్పుడు Inspector సున్నితమైన హెడర్‌లను
మరుగు చేస్తుంది. మరిన్ని Inspector ఎంపికల కోసం చూడండి
మరిన్ని Inspector ఎంపికల కోసం చూడండి [సర్వర్‌ను తనిఖీ చేసి డీబగ్ చేయండి](../13-mcp-inspector/README.md).

## దశ 3: Pythonతో టూల్‌లను జాబితా చేయండి

ఈ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) స్క్రిప్ట్ దీనితో సైన్ ఇన్ చేస్తుంది
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ఇది మీ `az login` సెషన్‌ను తిరిగి ఉపయోగిస్తుంది. ఇది టూల్‌బాక్స్‌కు కనెక్ట్ అయి, ప్రతి
టూల్‌ను జాబితా చేసి, ప్రతి టూల్ పేరు, ఆమోద సెట్టింగ్, వివరణను ప్రింట్ చేస్తుంది. ఇది ఎప్పుడూ
టూల్‌ను పిలవదు; టోకెన్‌ను కూడా ప్రింట్ చేయదు.

ఈ `16-foundry-toolbox/python` ఫోల్డర్ నుంచి:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

స్క్రిప్ట్ చదివేది `TOOLBOX_ENDPOINT` ఎన్విరాన్‌మెంట్ నుంచి. ప్రత్యామ్నాయంగా, కాపీ చేయవచ్చు
`.env.example` దీనికి `.env` అక్కడ ఎండ్‌పాయింట్‌ను అతికించవచ్చు; `.env` దీనిని
Git పట్టించుకోదు. వేరియబుల్ లేకపోతే, సైన్ ఇన్ చేయడానికి ముందే స్క్రిప్ట్ ఆగిపోతుంది.

స్క్రిప్ట్‌లోని ప్రధాన భాగం టోకెన్‌ను హెడర్‌గా పంపి, టూల్‌లను అడుగుతుంది:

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

`mode="auto"` సర్వర్‌కు అవసరమైనప్పుడు క్లయింట్ పాత కనెక్షన్ హ్యాండ్‌షేక్‌కు తిరిగి వెళ్లేందుకు
అనుమతిస్తుంది. క్లయింట్ వాస్తవంగా చర్చించి అంగీకరించిన ప్రోటోకాల్ వెర్షన్‌ను స్క్రిప్ట్ ప్రింట్ చేస్తుంది;
కాబట్టి మీ టూల్‌బాక్స్ ఏ వెర్షన్‌ను ఉపయోగించిందో చూడవచ్చు.

ఉదాహరణ అవుట్‌పుట్ (కేవలం ఉదాహరణ కోసం; మీ టూల్ పేర్లు, వెర్షన్, వివరణలు
వేరుగా ఉంటాయి):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

ఒకవేళ `send_email` ను ఏజెంట్ ఉపయోగిస్తే, దాన్ని పిలిచే ముందు వినియోగదారును అడగాల్సిన బాధ్యత
ఏజెంట్ కోడ్‌పై ఉంటుంది.

## ఇతర భాషలు

Microsoft టూల్‌బాక్స్ అనుసంధానాలను **Python, .NET** కోసం మాత్రమే నిర్వహిస్తుంది; అందువల్ల ఈ
పాఠంలో TypeScript, Java లేదా Rust ఉదాహరణలు లేవు. మరో భాష నుంచి టూల్‌బాక్స్‌ను పిలవడానికి, సాధారణ MCP Streamable HTTP క్లయింట్‌ను ఉపయోగించి, మీ స్వంత
భాష నుంచి టూల్‌బాక్స్‌ను పిలవడానికి, సాధారణ MCP Streamable HTTP క్లయింట్‌ను ఉపయోగించి, మీ స్వంత
Entra టోకెన్‌ను `https://ai.azure.com/.default`కోసం పొంది, హోస్ట్ చేసిన ఏజెంట్
రన్‌టైమ్ కాంట్రాక్ట్‌ను మీరే అమలు చేయాలి
([హోస్ట్ చేసిన ఏజెంట్‌తో టూల్‌బాక్స్‌ను ఉపయోగించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
కస్టమ్ సైన్-ఇన్ కోడ్ లేకుండా చూపగలిగిన తర్వాత ఇతర భాషల నమూనాలు ప్రణాళికలో ఉన్నాయి.
కస్టమ్ సైన్-ఇన్ కోడ్ లేకుండా చూపగలిగిన తర్వాత ఇతర భాషల నమూనాలు ప్రణాళికలో ఉన్నాయి.

## సమస్యల పరిష్కారం

| లక్షణం | తనిఖీ చేయాల్సింది |
| --- | --- |
| HTTP 401 | టోకెన్ గడువు ముగిసింది లేదా తప్పు స్కోప్‌ను ఉపయోగించింది. దీని కోసం కొత్త టోకెన్ పొందండి `https://ai.azure.com/.default`. |
| HTTP 403 | రెండు యాక్సెస్ తనిఖీలు ఉంటాయి: టూల్‌బాక్స్‌ను పిలిచే మీ గుర్తింపు, అలాగే ప్రతి దిగువ స్థాయి టూల్‌ను పిలిచే టూల్‌బాక్స్. మొదట ప్రాజెక్ట్, వెర్షన్, మీ పాత్రను తనిఖీ చేయండి; చూడండి [టూల్‌బాక్స్ ప్రామాణీకరణ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| టూల్‌లు లేవు లేదా ఊహించిన దానికంటే తక్కువ ఉన్నాయి | టూల్‌బాక్స్ పేరు, అలాగే డిఫాల్ట్ వెర్షన్‌లో టూల్‌లు ఉన్నాయో తనిఖీ చేయండి. MCP, A2A లేదా OpenAPI టూల్‌ల కోసం వాటి కనెక్షన్‌లు, అనుమతులను తనిఖీ చేయండి. అంతర్నిర్మిత టూల్‌లు ఇంకా సిద్ధమవుతూ ఉండవచ్చు; కొన్ని సెకన్లు వేచి ఉండి మళ్లీ ప్రయత్నించండి. |
| కొత్త వెర్షన్‌లోని సాధనాలు కనిపించడం లేదు | వినియోగదారు ఎండ్‌పాయింట్ డిఫాల్ట్ వెర్షన్‌ను మాత్రమే అందిస్తుంది. [వెర్షన్‌ను ప్రమోట్ చేయండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)లేదా డెవలపర్ ఎండ్‌పాయింట్‌తో దాన్ని పరీక్షించండి. |
| ఇంకేమైనా | అనుసరించండి [సమస్యలను పరిష్కరించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) మరియు [డిస్కవరీ వైఫల్యాలను నిర్ధారించండి](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). మద్దతు అభ్యర్థనల్లో టోకెన్‌లను ఎప్పుడూ చేర్చవద్దు. |

## మీ అవగాహనను తనిఖీ చేయండి

1. నిర్వహిత MCP ఎండ్‌పాయింట్ ఏది: Foundry Toolkit లేదా Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit అనేది VS Code ఎక్స్‌టెన్షన్.*
2. ఒక సాధనం ఇలా గుర్తించబడింది `require_approval=always`. టూల్‌బాక్స్
   `tools/call` ను ఎవరూ ఆమోదించకపోతే తిరస్కరిస్తుందా? *లేదు. మీ ఏజెంట్ కోడ్ వినియోగదారుని అడగాలి
   ముందుగా.*
3. ఏజెంట్లలో వినియోగదారు ఎండ్‌పాయింట్‌ను ఎందుకు ఉపయోగించాలి? *ఇది ఎల్లప్పుడూ డిఫాల్ట్
   వెర్షన్‌ను అందిస్తుంది, కాబట్టి ఏజెంట్ కోడ్‌ను మార్చకుండానే కొత్త వెర్షన్‌ను ప్రమోట్ చేయవచ్చు.*

## సారాంశం మరియు తదుపరి దశ

Foundry toolbox అనేక రకాల సాధనాలను ఒకే MCP ఎండ్‌పాయింట్ వెనుక ఉంచుతుంది; దీనిలో Microsoft Entra IDతో సైన్ ఇన్ చేసి
ఉంటారు. మీరు Inspector మరియు Python ఉపయోగించి, దాని సాధనాల్లో దేనినీ
అమలు చేయకుండానే వాటిని జాబితా చేశారు. వీటిని [శుభ్రపరచి](#clean-up-when-you-finish),
తర్వాత [నేర్చుకునే మార్గానికి తిరిగి వెళ్లండి](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->