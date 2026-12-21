# Foundry Toolbox என்றால் என்ன?

**விருப்பத்தேர்வு – மேகச் சேவை தேவை.** இந்தப் பாடம் இலவச தொடக்கநிலைப் பயிற்சித் தொடருக்கு வெளியே உள்ளது.

**நிலை:** இடைநிலை; விருப்பத்தேர்வு. **திட்டமிட்ட நேரம்:** இதற்கான 15 நிமிடங்கள்
உங்களிடம் ஏற்கெனவே toolbox இருந்தால் செய்முறைப் படிகள்;
வாசிப்பையும் சேர்த்தால் 30–45 நிமிடங்கள். **முன்தேவை:** [ஒரு client-ஐ உருவாக்கவும்](../02-client/README.md),
[ஒரு server-ஐ ஆய்வு செய்து பிழைத்திருத்தவும்](../13-mcp-inspector/README.md)மேலும்
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**விருப்பப் பாதை:** பிறகு [ஒரு server-ஐ ஆய்வு செய்து பிழைத்திருத்தவும்](../13-mcp-inspector/README.md);
பின்னர் திரும்பவும் [கற்றல் பாதைக்கு](../README.md#your-learning-path).

> [!WARNING]
> **Azure தேவை (கட்டண வளங்கள்).** உங்களுக்கு Azure சந்தாவும், ஒரு
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox கொண்ட project-உம், பயன்படுத்தப்பட்ட model-உம் தேவை. இந்த வளங்கள் இருக்கும் வரை
> கட்டணம் விதிக்கப்படலாம். இலவச தொடக்கநிலைப் பயிற்சித் தொடரைப் பின்பற்றினால் இந்தப் பாடத்தைத் தவிர்க்கவும்;
> பாடத்திட்டத்தின் பிற்பகுதியில் எதுவும் இதைச் சார்ந்திருக்காது.

<!-- Separate callouts. -->

> இந்தப் பாடம் குறிவைப்பது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint குறித்த எச்சரிக்கை:** இந்தக் குறிப்பு, இந்தப் பாடநெறியின் உள்ளகக் குறியீடு மற்றும்
கருவிகளுக்குப் பொருந்தும்; Microsoft-இன் hosted service-க்குப் பொருந்தாது. Hosted Foundry Toolbox endpoint எந்த MCP
திருத்தத்தைப் பயன்படுத்துகிறது என்பதை இந்தப் பாடம் உறுதிப்படுத்தவில்லை; மேலும் பாடநெறி அந்த endpoint-ஐ
சோதிக்கவில்லை `2026-07-28`என்பதை. எந்தவொரு `2026-07-28`
நடத்தையையும் நம்புவதற்கு முன்,
[Foundry Toolbox ஆவணங்களைப்](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
பார்த்து, உங்கள் client உண்மையில் ஒப்புக்கொள்ளும் protocol பதிப்பையும் சரிபார்க்கவும்;
[படி 3 ஸ்கிரிப்ட்](#step-3-list-tools-with-python) அதைக் காட்டும். முன்னேற்றத்தைக் கண்காணிக்கவும்
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## முடித்ததும் சுத்தம் செய்யவும்

இந்தப் பாடம் toolbox-இலிருந்து மட்டும் படிப்பதால், வளங்களை உருவாக்காது. இந்தப் பாடத்துக்காக மட்டும்
toolbox அல்லது project உருவாக்கியிருந்தால், அதற்கான கட்டணம்
நிறுத்தியபின் அதை நீக்கவும்:

1. உங்கள் shell-இலிருந்து அணுகல் token-ஐ அழிக்கவும் (பார்க்கவும் [படி 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell-இல், அல்லது `unset TOKEN` bash-இல்.
2. இதன் மூலம் toolbox-ஐ நீக்கவும்
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 அல்லது அதற்குப் பிந்தைய பதிப்பையும் `microsoft.foundry` extension-ஐயும் பயன்படுத்தி); அல்லது அதை நீக்கவும்
   Foundry Toolkit-இல் உள்ள Toolboxes தாவலிலிருந்து:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox-ஐ நீக்கியதும், அதன் endpoint வேலை செய்யாது.
3. இந்தப் பாடத்துக்காக மட்டும் resource group உருவாக்கியிருந்தால், Azure portal-இல் அந்த resource
   group-ஐ நீக்கவும் அல்லது இயக்கவும் `azd down` அதை உருவாக்கிய project கோப்புறையிலிருந்து
   . `azd down` இது அந்த resource group-இல் உள்ள அனைத்தையும் நிரந்தரமாக நீக்கும்,
   எனவே பகிரப்பட்ட அல்லது ஏற்கெனவே உள்ள project-இல் இதை இயக்க வேண்டாம். பார்க்கவும்
   [வளங்களைச் சுத்தம் செய்யவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## நீங்கள் கற்றுக்கொள்வது

இந்தப் பாடத்தின் முடிவில், உங்களால் பின்வருவன செய்ய முடியும்:

- Foundry toolbox என்றால் என்ன, அதில் எந்த வகையான கருவிகளைச் சேர்க்கலாம் என்பதை விளக்குதல்.
- Agents toolbox-உடன் எவ்வாறு இணைகின்றன என்பதை விவரித்தல்.
- Microsoft Entra ID மூலம் உள்நுழைந்து, MCP Inspector-ஐப் பயன்படுத்தி toolbox-இன் கருவிகளைப் பட்டியலிடுதல்
  மற்றும் Python MCP client-ஐப் பயன்படுத்தியும் பட்டியலிடுதல்.
- ஏன் `require_approval=always` என்பது மட்டும் கருவி அழைப்பை நிறுத்தாது என்பதை விளக்குதல்.

## Toolkit, Toolbox, bridge ஆகியவை வெவ்வேறு விஷயங்கள்

**Foundry Toolkit** என்பது VS Code extension ஆகும். **Foundry Toolbox** என்பது நிர்வகிக்கப்படும்
Foundry project-இல் உள்ள MCP endpoint; இந்தப் பாடம் இதைப் பற்றியது. அதேசமயம்
**MCP bridge** என்பது [பாடம் 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
இல் உள்ள பாடநெறி நடைமுறை; இதில் உங்கள் சொந்தக் குறியீடு MCP கருவிகளை agent-க்கு வழங்கும். பார்க்கவும்
அந்த [ஒப்பீட்டு அட்டவணையையும்](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) மற்றும்
அந்த [சொற்களஞ்சியத்தையும்](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox என்றால் என்ன?

ஒரு [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
என்பது, Foundry வழங்கும் தேர்ந்தெடுக்கப்பட்ட கருவிகளின் தொகுப்பு; அவை **ஒரே MCP-உடன் இணக்கமான
endpoint வழியாகக்**. கிடைக்கும். அதை Foundry project-இல் ஒருமுறை உருவாக்கினால், அணுகல் உள்ள எந்த agent அல்லது MCP client-உம்
அதன் கருவிகளைக் கண்டறிந்து பயன்படுத்தலாம். ஒவ்வொரு கருவிக்குமான சான்றுகள்
உங்கள் agent-இன் குறியீட்டில் அல்ல; project connections-இல் இருக்கும்.

toolbox-இல் செய்யப்படும் ஒவ்வொரு மாற்றமும் மாற்றமுடியாத ஒரு **பதிப்பை உருவாக்கும்.**. முதல் பதிப்பு
ஆகும் `default_version`; பின்னர் வரும் பதிப்புகளை agents
பார்ப்பதற்கு முன், அவற்றை promote செய்ய வேண்டும்.

### toolbox-இல் சேர்க்கக்கூடிய கருவி வகைகள்

இதன்படி [ஆதரிக்கப்படும் கருவிகள் பட்டியல்](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ஒரு toolbox-இல் பின்வருவனவற்றை இணைக்கலாம்:

- [MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  இதில் அடங்குபவை [connector namespaces மூலம் இயக்கப்படும் managed MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**முன்னோட்டம்**)
- [OpenAPI கருவிகள்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) கருவிகள்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [இணையத் தேடல்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ மற்றும் reminder கருவி
- [கருவித் தேடல்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  இது சேர்க்கிறது `tool_search` மற்றும் `call_tool` பெரிய toolbox-களுக்கான உதவிக் கருவிகள்
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**முன்னோட்டம்**)

சில agent கருவிகளை toolbox-இல் சேர்க்க முடியாது; அவற்றில் அடங்குவது
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
எல்லாப் பகுதிகளிலும் அல்லது எல்லா model-களிலும் ஒவ்வொரு கருவி வகையும் கிடைப்பதில்லை.

## toolbox, agents-உடன் எவ்வாறு இணைகிறது

toolbox என்பது Streamable HTTP வழியாக அணுகப்படும் MCP server ஆகும். அழைப்பாளர்கள் ஒரு
Microsoft Entra bearer token-ஐ scope-க்காக அனுப்புகிறார்கள் `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*உரை வடிவ மாற்று:* ஒரு agent அல்லது MCP client, Entra
token-ஐப் பயன்படுத்தி ஒரு toolbox endpoint-க்கு MCP கோரிக்கைகளை அனுப்புகிறது. toolbox ஒவ்வொரு அழைப்பையும் பொருத்தமான
MCP server, OpenAPI கருவி, A2A agent அல்லது உள்ளமைக்கப்பட்ட கருவிக்கு அனுப்புகிறது; இதற்காக
project-இன் connections-இல் சேமிக்கப்பட்டுள்ள சான்றுகளைப் பயன்படுத்துகிறது.

இணைப்பதற்கான பொதுவான வழிகள்:

- **Hosted agents** Microsoft பராமரிக்கும்
  [Python மற்றும் .NET ஒருங்கிணைப்புகளுடன்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (பார்க்கவும் [hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** உடன் [Foundry Toolbox-ஐ LangChain-உடன் பயன்படுத்தவும்](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **எந்த MCP client-ஐயும்**, MCP Inspector அல்லது இந்தப் பாடத்தில் உள்ள Python client போன்றவற்றைப் பயன்படுத்தி,
  ஒரு toolbox எந்தக் கருவிகளை வழங்குகிறது என்பதைச் சரிபார்க்கலாம்.

ஒரு toolbox-க்கு இரண்டு [endpoint வடிவங்கள் உள்ளன](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| பங்கு | Endpoint | பயன்பாடு |
| --- | --- | --- |
| பயனாளர் | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | agents-ஐ இணைக்கவும்; எப்போதும் `default_version` |
| உருவாக்குநர் | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | குறிப்பிட்ட பதிப்பை promote செய்வதற்கு முன் சோதிக்கவும் |

`{project_endpoint}` இப்படித் தோன்றும்
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ஒப்புதல் பெறுவது உங்கள் agent-இன் பொறுப்பு

ஒரு toolbox கருவியை இவ்வாறு குறிக்கலாம் `require_approval=always`. இருப்பினும் endpoint **அந்தக் கருவிக்கான அழைப்பை
தடுக்காது** `tools/call` : யாரிடமும் கேட்காமல் agent அதைக் கூப்பிடலாம். உங்கள் agent-இன் சொந்தக் குறியீடு, கருவியின் பெயரையும்
வாதங்களையும் பயனருக்குக் காட்டி, ஆம் என்று கூறும் வரை காத்திருந்து, அதன் பிறகே அழைப்பைச் செய்ய வேண்டும். System prompt மட்டும்
இதைச் செயல்படுத்துவதை உறுதிசெய்யாது. பார்க்கவும்
கருவி ஒப்புதலைச் செயல்படுத்துதல்
[அங்கீகாரத்தைச் செயல்படுத்தவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
இல் உள்ள ஒப்புதல் வழிகாட்டுதலையும் [உங்கள் client-இல் LLM-ஐச் சேர்க்கவும்](../03-llm-client/README.md),
மற்றும் வகை அடிப்படையிலான`yes` ஒப்புதலை
[பாடம் 5.13-இல்](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

கருவிகளைப் பட்டியலிடுவது அவற்றை இயக்காது. இந்தப் பாடத்தின் எடுத்துக்காட்டுகள் கருவிகளை மட்டும் பட்டியலிடுகின்றன.

## தொடங்குவதற்கு முன்

உங்களுக்குத் தேவை:

- ஏற்கெனவே toolbox உள்ள Foundry project. ஒன்றை உருவாக்க, இதைப் பின்பற்றவும்
  [toolbox-ஐ உருவாக்கி நிர்வகிக்கவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  அல்லது [toolbox விரைவு தொடக்க வழிகாட்டியைப் பார்க்கவும்.](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Project-இல் **Foundry User** பங்கு
  ([முன்தேவைகள்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- மேலும் [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  இதன் மூலம் உள்நுழைந்திருக்க வேண்டும் `az login` project-ஐ வைத்திருக்கும் tenant-இல்.
- MCP Inspector-க்கு Node.js 26.14.0 LTS, Python client-க்கு Python 3.13 தேவை.

### toolbox endpoint-ஐப் பெறவும்

இதனைப் பயன்படுத்தவும் **consumer** endpoint. பின்வருவனவற்றில் ஒன்றைச் செய்யவும்:

- VS Code-இல், இதைத் தேர்ந்தெடுக்கவும் **செயல்பாட்டுப் பட்டியில் உள்ள Foundry Toolkit-ஐ.** My Resources என்பதன் கீழ்
  **உங்கள் project-ஐ**, விரிவாக்கி, பின்னர் **Tools-ஐத் தேர்ந்தெடுக்கவும்**. Toolboxes **தாவலில்**
  Endpoint URL **நெடுவரிசையில் உள்ள மதிப்பை நகலெடுக்கவும்.** அல்லது கட்டளையை இயக்கி
- மேலே உள்ள `azd ai toolbox show <toolbox-name>` consumer pattern-இலிருந்து URL-ஐ உருவாக்கவும்.
  அதைச் சூழல் மாறியில் சேமிக்கவும். PowerShell-இல்:

bash-இல்:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

படி 1: உள்நுழைந்து token-ஐப் பெறவும்

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector-க்கு bearer token தேவை. Foundry-க்கான குறுகியகால Entra token-ஐப் பெற்று,

அதைச் சூழல் மாறியில் வைத்திருக்கவும். URL-இல் token-ஐ ஒருபோதும் சேர்க்க வேண்டாம்.
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

token-ஐ கடவுச்சொல் போலக் கருதவும். அதை அச்சிடவோ, பகிரவோ, commit செய்யவோ வேண்டாம்.

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> கட்டளை வரியில் தட்டச்சு செய்யப்படும் token-கள் shell வரலாற்றிலோ செயல்முறைப்
> பட்டியல்களிலோ இடம்பெறலாம்; எனவே முடித்ததும் மாறியை அழிக்கவும்
> பார்க்கவும் (சுத்தம் செய்யவும்
> [படி 2: MCP Inspector மூலம் கருவிகளைப் பட்டியலிடவும்](#clean-up-when-you-finish)).

## toolbox-க்கு எதிராகப் பொருத்தப்பட்ட Inspector CLI-ஐ இயக்கவும். அது

அனுப்பி `tools/list` முடிவை
அச்சிடும்.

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

முடிவில் உள்ள ஒவ்வொரு கருவிக்கும் `name`ஒரு `description`ஒரு `inputSchema`மற்றும்,
toolbox கருவிகளுக்கு, ஒரு `_meta.tool_configuration.require_approval` மதிப்பு இருக்கும். Inspector
அச்சிடும்போது முக்கியமான தலைப்புகளை மறைக்கிறது. மேலும் Inspector விருப்பங்களுக்கு, பார்க்கவும்
ஒரு server-ஐ ஆய்வு செய்து பிழைத்திருத்தவும் [படி 3: Python மூலம் கருவிகளைப் பட்டியலிடவும்](../13-mcp-inspector/README.md).

## அந்த

ஸ்கிரிப்ட் இதைப் பயன்படுத்தி உள்நுழைகிறது [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) இது உங்கள்
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
அமர்வை மீண்டும் பயன்படுத்துகிறது. இது toolbox-உடன் இணைந்து, ஒவ்வொரு `az login` கருவியையும் பட்டியலிட்டு, அதன் பெயர், ஒப்புதல் அமைப்பு மற்றும் விளக்கத்தை அச்சிடுகிறது. இது ஒருபோதும்
கருவியை அழைக்காது; token-ஐயும் அச்சிடாது.
இதிலிருந்து

கோப்புறையில்: `16-foundry-toolbox/python` ஸ்கிரிப்ட் இதைப் படிக்கிறது

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

சூழலிலிருந்து. அதற்கு பதிலாக, நீங்கள் நகலெடுக்கலாம் `TOOLBOX_ENDPOINT` அதை
`.env.example` இல் ஒட்டி, அங்கு endpoint-ஐ உள்ளிடலாம்; `.env` என்பது `.env` Git-ஆல் புறக்கணிக்கப்படும். மாறி இல்லையெனில், உள்நுழைவதற்கு முன்பே ஸ்கிரிப்ட் நிறுத்தப்படும்.
ஸ்கிரிப்டின் மையப் பகுதி token-ஐ தலைப்பாக அனுப்பி, கருவிகளைக் கோருகிறது:

இது தேவைப்படும் server-களில், பழைய இணைப்பு handshake-க்கு client மாறிச் செல்ல அனுமதிக்கிறது.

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

`mode="auto"` உண்மையில் client ஒப்புக்கொண்ட protocol பதிப்பை ஸ்கிரிப்ட் அச்சிடுகிறது; இதனால் உங்கள் toolbox பயன்படுத்திய பதிப்பைப் பார்க்கலாம்.
எடுத்துக்காட்டு வெளியீடு
விளக்கத்துக்காக மட்டுமே; உங்கள் கருவிப் பெயர்கள், பதிப்பு மற்றும் விளக்கங்கள்

வேறுபடும் (இதை
ஒரு agent பயன்படுத்தினால், அதை அழைப்பதற்கு முன் பயனரிடம் கேட்குமாறு agent-இன் குறியீடு அமைக்கப்பட வேண்டும்.):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

பிற மொழிகள் `send_email` Microsoft, toolbox ஒருங்கிணைப்புகளை
Python மற்றும் .NET-க்கு மட்டும் பராமரிக்கிறது; எனவே இந்த

## பாடத்தில் TypeScript, Java அல்லது Rust எடுத்துக்காட்டுகள் இல்லை. வேறொரு மொழியிலிருந்து toolbox-ஐ அழைக்க,

எளிய MCP Streamable HTTP client-ஐப் பயன்படுத்தி, உங்கள் சொந்த **Entra token-ஐப் பெற்று** hosted-agent runtime contract-ஐ நீங்களே செயல்படுத்த வேண்டும்
hosted agent-உடன் toolbox-ஐப் பயன்படுத்தவும்
தனிப்பயன் உள்நுழைவுக் குறியீடு இல்லாமல் அதைச் செய்துகாட்டும் வழி கிடைத்ததும், பிற மொழிகளுக்கான மாதிரிகள் திட்டமிடப்பட்டுள்ளன.
சிக்கல் தீர்த்தல் `https://ai.azure.com/.default`அறிகுறி
சரிபார்க்க வேண்டியது
([HTTP 401](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
token காலாவதியாகிவிட்டது அல்லது தவறான scope-ஐப் பயன்படுத்தியது. இதற்கான புதிய token-ஐப் பெறவும்
HTTP 403

## இரண்டு அணுகல் சரிபார்ப்புகள் உள்ளன: toolbox-ஐ அழைக்கும் உங்கள் அடையாளமும், ஒவ்வொரு downstream கருவியையும் அழைக்கும் toolbox-உம். முதலில் project, பதிப்பு மற்றும் உங்கள் பங்கைச் சரிபார்க்கவும்; பார்க்கவும்

| toolbox அங்கீகாரம் | கருவிகள் இல்லை அல்லது எதிர்பார்த்ததைவிடக் குறைவாக உள்ளன |
| --- | --- |
| toolbox பெயரும், இயல்புநிலைப் பதிப்பில் கருவிகள் உள்ளனவா என்பதையும் சரிபார்க்கவும். MCP, A2A அல்லது OpenAPI கருவிகளுக்கு, அவற்றின் connections மற்றும் அனுமதிகளைச் சரிபார்க்கவும். உள்ளமைக்கப்பட்ட கருவிகள் இன்னும் அமைக்கப்பட்டுக்கொண்டிருக்கலாம்; சில வினாடிகள் காத்திருந்து மீண்டும் முயற்சிக்கவும். | The token expired or used the wrong scope. Get a new token for `https://ai.azure.com/.default`. |
| HTTP 403 | There are two access checks: your identity calling the toolbox, and the toolbox calling each downstream tool. Check the project, version and your role first; see [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| No tools, or fewer than expected | Check the toolbox name and that the default version has the tools. For MCP, A2A or OpenAPI tools, check their connections and permissions. Built-in tools might still be provisioning; wait a few seconds and retry. |
| புதிய பதிப்பின் கருவிகள் தோன்றவில்லை | நுகர்வோர் முனைப்புள்ளி இயல்புநிலைப் பதிப்பை மட்டுமே வழங்குகிறது. [பதிப்பை உயர்த்தவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), அல்லது டெவலப்பர் முனைப்புள்ளியைப் பயன்படுத்திச் சோதிக்கவும். |
| வேறு ஏதேனும் | பின்தொடரவும் [சிக்கல்களைத் தீர்க்கவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) மற்றும் [கண்டறிதல் தோல்விகளைக் கண்டறியவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). ஆதரவு கோரிக்கைகளில் ஒருபோதும் டோக்கன்களைச் சேர்க்காதீர்கள். |

## உங்கள் புரிதலைச் சரிபார்க்கவும்

1. நிர்வகிக்கப்படும் MCP முனைப்புள்ளி எது: Foundry Toolkit அல்லது Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit என்பது VS Code நீட்டிப்பு.*
2. ஒரு கருவி இவ்வாறு குறிக்கப்பட்டுள்ளது `require_approval=always`. கருவிப்பெட்டி ஒரு
   `tools/call` யாரும் அங்கீகரிக்காததை மறுக்குமா? *இல்லை. உங்கள் முகவரின் குறியீடு பயனரிடம் கேட்க வேண்டும்
   முதலில்.*
3. முகவர்களில் நுகர்வோர் முனைப்புள்ளியை ஏன் பயன்படுத்த வேண்டும்? *அது எப்போதும் இயல்புநிலைப்
   பதிப்பை வழங்கும்; எனவே முகவரின் குறியீட்டை மாற்றாமல் புதிய பதிப்பை உயர்த்தலாம்.*

## சுருக்கமும் அடுத்த படியும்

Foundry கருவிப்பெட்டி பல வகையான கருவிகளை ஒரு MCP முனைப்புள்ளிக்குப் பின்னால் ஒன்றிணைக்கிறது; அதில் உள்நுழைவது
Microsoft Entra ID மூலம். Inspector மற்றும் Python மூலம் அதன் கருவிகளைப் பட்டியலிட்டீர்கள்
அவற்றில் எதையும் இயக்காமல். இதை நினைவில் கொண்டு [சுத்தம் செய்யவும்](#clean-up-when-you-finish),
பிறகு திரும்பிச் செல்லவும் [கற்றல் பாதைக்கு](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->