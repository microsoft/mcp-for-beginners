# តើ Foundry Toolbox ជាអ្វី?

**ជាជម្រើស – ត្រូវការពពក.** មេរៀននេះមិនស្ថិតក្នុងវគ្គសិក្សាឥតគិតថ្លៃសម្រាប់អ្នកចាប់ផ្តើមទេ។

**កម្រិត:** មធ្យម; ជាជម្រើស។ **ការប៉ាន់ស្មានពេលវេលា:** ១៥ នាទីសម្រាប់
ជំហានអនុវត្តផ្ទាល់ ប្រសិនបើអ្នកមាន toolbox រួចហើយ; ៣០–៤៥ នាទី បើរាប់បញ្ចូល
ការអាន។ **តម្រូវការជាមុន:** [បង្កើត client](../02-client/README.md),
[ពិនិត្យ និងបំបាត់កំហុស server](../13-mcp-inspector/README.md), និង
[Toolkit ទល់នឹង Toolbox ទល់នឹង bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ផ្លូវសិក្សាជាជម្រើស:** បន្ទាប់ពី [ពិនិត្យ និងបំបាត់កំហុស server](../13-mcp-inspector/README.md);
បន្ទាប់មកត្រឡប់ទៅកាន់ [ផ្លូវសិក្សា](../README.md#your-learning-path).

> [!WARNING]
> **តម្រូវឱ្យមាន Azure (ដែលមានតម្លៃសេវា).** អ្នកត្រូវការការជាវ Azure មួយ
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project ដែលមាន toolbox និងម៉ូដែលដែលបានដាក់ឱ្យប្រើ។ ធនធានទាំងនេះអាចមានការគិតថ្លៃ
> ខណៈពេលដែលវានៅមាន។ រំលងមេរៀននេះ ប្រសិនបើអ្នកកំពុងសិក្សាតាមវគ្គឥតគិតថ្លៃសម្រាប់អ្នកចាប់ផ្តើម
> ព្រោះគ្មានមេរៀនបន្ទាប់ណាមួយក្នុងវគ្គនេះពឹងផ្អែកលើវាទេ។

<!-- Separate callouts. -->

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ការកត់សម្គាល់អំពី endpoint ដែលបង្ហោះ:** គោលដៅនេះអនុវត្តចំពោះកូដក្នុងម៉ាស៊ីនមូលដ្ឋាន និងឧបករណ៍
របស់វគ្គសិក្សានេះ មិនមែនចំពោះសេវាដែល Microsoft បង្ហោះទេ។ មេរៀននេះមិនបញ្ជាក់ថា endpoint របស់ Foundry Toolbox ដែលបានបង្ហោះនិយាយតាមកំណែ MCP
ណាមួយទេ ហើយវគ្គសិក្សានេះក៏មិនបាន
សាកល្បង endpoint នោះជាមួយ `2026-07-28`ដែរ។ មុនពេលអ្នកពឹងផ្អែកលើឥរិយាបថណាមួយ `2026-07-28`
សូមពិនិត្យមើល
[ឯកសារ Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
និងកំណែ protocol ដែល client របស់អ្នកចរចាប្រើប្រាស់ពិតប្រាកដ;
[ស្គ្រីបជំហានទី ៣](#step-3-list-tools-with-python) បង្ហាញវា។ តាមដានវឌ្ឍនភាពនៅក្នុង
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## សម្អាតនៅពេលបញ្ចប់

មេរៀននេះអានតែពី toolbox ប៉ុណ្ណោះ ដូច្នេះវាមិនបង្កើតធនធានទេ។ ប្រសិនបើអ្នក
បានបង្កើត toolbox ឬ project សម្រាប់តែមេរៀននេះ សូមលុបវាចោលនៅពេលក្រោយ ដើម្បី
ឈប់បង់ថ្លៃសេវា៖

1. សម្អាត access token ចេញពី shell របស់អ្នក (សូមមើល [ជំហានទី ១](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` នៅក្នុង PowerShell ឬ `unset TOKEN` នៅក្នុង bash។
2. លុប toolbox ដោយប្រើ
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` កំណែ 1.25 ឬថ្មីជាងនេះ ជាមួយ `microsoft.foundry` extension), ឬលុបវា
   ពីផ្ទាំង Toolboxes ក្នុង Foundry Toolkit៖

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   បន្ទាប់ពីលុប toolbox នោះ endpoint របស់វានឹងឈប់ដំណើរការ។
3. ប្រសិនបើអ្នកបានបង្កើត resource group សម្រាប់តែមេរៀននេះ សូមលុប resource
   group នៅក្នុង Azure portal ឬដំណើរការ `azd down` ពីថត project ដែល
   បានបង្កើតវា។ `azd down` នឹងលុបអ្វីៗទាំងអស់ក្នុង resource group នោះជាអចិន្ត្រៃយ៍
   ដូច្នេះកុំដំណើរការវាលើ project ដែលប្រើរួមគ្នា ឬ project ដែលមានស្រាប់។ សូមមើល
   [សម្អាតធនធាន](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## អ្វីដែលអ្នកនឹងរៀន

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពន្យល់ថា Foundry toolbox ជាអ្វី និងប្រភេទឧបករណ៍ណាខ្លះដែលវាអាចដាក់ជាក្រុមបាន។
- ពិពណ៌នាអំពីរបៀបដែល agent ភ្ជាប់ទៅ toolbox។
- ចូលដោយប្រើ Microsoft Entra ID និងរាយបញ្ជីឧបករណ៍របស់ toolbox ដោយប្រើ MCP Inspector
  និង Python MCP client។
- ពន្យល់ពីមូលហេតុដែល `require_approval=always` មិនអាចបញ្ឈប់ការហៅឧបករណ៍ដោយខ្លួនឯងបាន។

## Toolkit, Toolbox និង bridge ជារបស់ខុសគ្នា

**Foundry Toolkit** គឺជា VS Code extension។ **Foundry Toolbox** គឺជា endpoint MCP ដែលគ្រប់គ្រងដោយ
នៅក្នុង Foundry project; នេះជាអ្វីដែលមេរៀននេះពន្យល់។
**MCP bridge** ក្នុង [មេរៀន 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
គឺជាគំរូក្នុងវគ្គសិក្សា ដែលកូដផ្ទាល់ខ្លួនរបស់អ្នកបញ្ជូនឧបករណ៍ MCP ទៅឱ្យ agent។ សូមមើល
តារាង [ប្រៀបធៀប](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) និង
សទ្ទានុក្រម [ផងដែរ](../../00-Introduction/glossary.md#foundry-toolbox).

## តើ toolbox ជាអ្វី?

ជា [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
គឺជាសំណុំឧបករណ៍ដែលបានជ្រើសរើសយ៉ាងម៉ត់ចត់ ហើយ Foundry បង្ហាញតាមរយៈ **endpoint ដែលអនុលោមតាម MCP តែមួយ
ប៉ុណ្ណោះ**. អ្នកបង្កើតវាម្តងក្នុង Foundry project ហើយ agent ឬ MCP client ណាមួយ
ដែលមានសិទ្ធិចូលប្រើ អាចស្វែងរក និងប្រើឧបករណ៍របស់វាបាន។ ព័ត៌មានសម្គាល់សម្រាប់ឧបករណ៍នីមួយៗស្ថិតនៅ
ក្នុង project connections មិនមែនក្នុងកូដ agent របស់អ្នកទេ។

រាល់ការផ្លាស់ប្តូរទៅ toolbox បង្កើត **កំណែថ្មីដែលមិនអាចកែប្រែបាន**. កំណែដំបូង
ក្លាយជា `default_version`; កំណែក្រោយៗត្រូវដំឡើងឱ្យប្រើជាមុន ទើប agent
អាចមើលឃើញវា។

### ប្រភេទឧបករណ៍ដែល toolbox អាចដាក់ជាក្រុម

យោងតាមបញ្ជី [ឧបករណ៍ដែលគាំទ្រ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
toolbox មួយអាចរួមបញ្ចូល៖

- [MCP servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  រួមទាំង [MCP servers ដែលគ្រប់គ្រងដោយសេវា និងដំណើរការដោយ connector namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**កំណែមើលសាកល្បង**)
- [ឧបករណ៍ OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-to-agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [ការស្វែងរកតាមបណ្ដាញ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  ស្វ័យប្រវត្តិកម្ម, Fabric IQ, Work IQ និងឧបករណ៍រំលឹក
- [ការស្វែងរកឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ដែលបន្ថែម `tool_search` និង `call_tool` ឧបករណ៍ជំនួយសម្រាប់ toolbox ដែលមានឧបករណ៍ច្រើន
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**កំណែមើលសាកល្បង**)

ឧបករណ៍ agent មួយចំនួនមិនអាចដាក់ក្នុង toolbox បានទេ រួមមាន
[ការហៅ function](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ប្រភេទឧបករណ៍មិនមែនទាំងអស់សុទ្ធតែមាននៅគ្រប់តំបន់ ឬប្រើបានជាមួយគ្រប់ម៉ូដែលទេ។

## របៀបដែល toolbox ភ្ជាប់ទៅ agent

toolbox គឺជា MCP server ដែលចូលប្រើតាម Streamable HTTP។ អ្នកហៅផ្ញើ
Microsoft Entra bearer token សម្រាប់ scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*អត្ថបទពិពណ៌នាជំនួស:* agent ឬ MCP client ផ្ញើសំណើ MCP ដោយប្រើ Entra
token ទៅកាន់ toolbox endpoint តែមួយ។ toolbox បញ្ជូនការហៅនីមួយៗទៅកាន់
MCP server, ឧបករណ៍ OpenAPI, A2A agent ឬឧបករណ៍ដែលមានស្រាប់ដែលត្រូវគ្នា ដោយប្រើព័ត៌មានសម្គាល់
ដែលបានរក្សាទុកក្នុង connections របស់ project។

វិធីភ្ជាប់ទូទៅ៖

- **Hosted agents** ជាមួយនឹងការរួមបញ្ចូលដែល Microsoft ថែទាំ
  [សម្រាប់ Python និង .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (សូមមើល [hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ជាមួយ [ប្រើ Foundry Toolbox ជាមួយ LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **MCP client ណាមួយ**, ដូចជា MCP Inspector ឬ Python client ក្នុង
  មេរៀននេះ សម្រាប់ពិនិត្យថា toolbox បង្ហាញឧបករណ៍អ្វីខ្លះ។

toolbox មាន [លំនាំ endpoint ពីរប្រភេទ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| តួនាទី | Endpoint | ប្រើសម្រាប់ |
| --- | --- | --- |
| អ្នកប្រើប្រាស់ | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ភ្ជាប់ agent; តែងតែបម្រើ `default_version` |
| អ្នកអភិវឌ្ឍន៍ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | សាកល្បងកំណែជាក់លាក់ មុនពេលដំឡើងឱ្យប្រើ |

`{project_endpoint}` មានរូបរាងដូច
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ការអនុម័តគឺជាការទទួលខុសត្រូវរបស់ agent របស់អ្នក

toolbox អាចកំណត់ឧបករណ៍ថា `require_approval=always`. endpoint **មិន
រារាំង** `tools/call` ការហៅឧបករណ៍នោះទេ៖ agent នៅតែអាចហៅវាបាន ដោយគ្មាននរណាម្នាក់
ត្រូវបានសួរឡើយ។ កូដផ្ទាល់ខ្លួនរបស់ agent អ្នកត្រូវបង្ហាញឈ្មោះឧបករណ៍ និង
អាគុយម៉ង់ឱ្យអ្នកប្រើប្រាស់ រង់ចាំការយល់ព្រម ហើយទើបធ្វើការហៅ។ system prompt តែមួយមុខ
មិនអាចអនុវត្តការនេះបានទេ។ សូមមើល
[អនុវត្តការអនុម័តឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
ការណែនាំអំពីការអនុម័តក្នុង [បន្ថែម LLM ទៅ client របស់អ្នក](../03-llm-client/README.md),
និងការអនុម័តដែលកំណត់ប្រភេទ`yes` ក្នុង
[មេរៀន 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ការរាយបញ្ជីឧបករណ៍មិនដំណើរការឧបករណ៍ទេ។ ឧទាហរណ៍ក្នុងមេរៀននេះគ្រាន់តែរាយបញ្ជីឧបករណ៍ប៉ុណ្ណោះ។

## មុនពេលចាប់ផ្តើម

អ្នកត្រូវការ៖

- Foundry project ដែលមានស្រាប់ និងមាន toolbox រួចហើយ។ ដើម្បីបង្កើតវា សូមអនុវត្តតាម
  [បង្កើត និងគ្រប់គ្រង toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ឬ [ការណែនាំរហ័សអំពី toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- តួនាទី **Foundry User** លើ project
  ([តម្រូវការជាមុន](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- កម្មវិធី [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ដែលបានចូលគណនីជា `az login` tenant ដែលជាម្ចាស់ project។
- Node.js 26.14.0 LTS សម្រាប់ MCP Inspector និង Python 3.13 សម្រាប់ Python client។

### យក toolbox endpoint

ប្រើ endpoint **សម្រាប់អ្នកប្រើប្រាស់** អាចជ្រើសរើសវិធីណាមួយ៖

- ក្នុង VS Code ជ្រើសរើស **Foundry Toolkit** នៅក្នុង Activity Bar។ ក្រោម
  **My Resources**, ពង្រីក project របស់អ្នក បន្ទាប់មក **Tools**. នៅលើផ្ទាំង **Toolboxes**
  ចម្លងតម្លៃក្នុងជួរឈរ **Endpoint URL** .
- ឬដំណើរការ `azd ai toolbox show <toolbox-name>` ហើយបង្កើត URL ពី
  លំនាំអ្នកប្រើប្រាស់ខាងលើ។

រក្សាទុកវាក្នុងអថេរបរិស្ថាន។ ក្នុង PowerShell៖

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

ក្នុង bash៖

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ជំហានទី ១៖ ចូលគណនី និងយក token

Inspector ត្រូវការប្រើ bearer token។ យក Entra token ដែលមានសុពលភាពរយៈពេលខ្លីសម្រាប់ Foundry ហើយ
រក្សាទុកវាក្នុងអថេរបរិស្ថាន។ កុំដាក់ token ក្នុង URL ដាច់ខាត។

PowerShell៖

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash៖

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ចាត់ទុក token ដូចពាក្យសម្ងាត់។ កុំបង្ហាញ ចែករំលែក ឬបញ្ចូលវាទៅក្នុង commit។
> Token ដែលវាយបញ្ចូលនៅលើបន្ទាត់ពាក្យបញ្ជាអាចចូលទៅក្នុងប្រវត្តិ shell ឬបញ្ជី
> process បាន ដូច្នេះសូមសម្អាតអថេរនេះនៅពេលអ្នកបញ្ចប់ (សូមមើល
> [សម្អាត](#clean-up-when-you-finish)).

## ជំហានទី ២៖ រាយបញ្ជីឧបករណ៍ដោយប្រើ MCP Inspector

ដំណើរការ Inspector CLI ដែលបានកំណត់កំណែរួចហើយ ដោយភ្ជាប់ទៅ toolbox។ វាផ្ញើ `tools/list` ហើយ
បង្ហាញលទ្ធផល។

PowerShell៖

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash៖

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

ឧបករណ៍នីមួយៗក្នុងលទ្ធផលមាន `name`មួយ, `description`មួយ, `inputSchema`មួយ និង,
សម្រាប់ឧបករណ៍ toolbox គឺជា `_meta.tool_configuration.require_approval` តម្លៃ។
Inspector លាក់ព័ត៌មានសម្ងាត់ក្នុង header នៅពេលបង្ហាញវា។ សម្រាប់ជម្រើស Inspector បន្ថែម
សូមមើល [ពិនិត្យ និងបំបាត់កំហុស server](../13-mcp-inspector/README.md).

## ជំហានទី ៣៖ រាយបញ្ជីឧបករណ៍ដោយប្រើ Python

ស្គ្រីប [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) ចូលគណនីដោយប្រើ
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ដែលប្រើសម័យចូលគណនីរបស់អ្នកឡើងវិញ។ វាភ្ជាប់ទៅ toolbox រាយបញ្ជីឧបករណ៍ `az login` ទាំងអស់ ហើយបង្ហាញឈ្មោះឧបករណ៍ ការកំណត់ការអនុម័ត និងការពិពណ៌នារបស់វានីមួយៗ។ វាមិនដែល
ហៅឧបករណ៍ណាមួយ និងមិនដែលបង្ហាញ token ឡើយ។
—

ពីថត `16-foundry-toolbox/python` ៖

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

ស្គ្រីបអាន `TOOLBOX_ENDPOINT` ពីបរិស្ថាន។ អ្នកក៏អាចចម្លង
`.env.example` ទៅកាន់ `.env` ហើយបិទភ្ជាប់ endpoint នៅទីនោះបានដែរ; `.env` ត្រូវបានមិនអើពើដោយ
Git។ ប្រសិនបើគ្មានអថេរនេះ ស្គ្រីបនឹងឈប់មុនពេលចូលគណនី។

ផ្នែកស្នូលនៃស្គ្រីបផ្ញើ token ជា header ហើយស្នើសុំបញ្ជីឧបករណ៍៖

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

`mode="auto"` អនុញ្ញាតឱ្យ client ប្រើវិធីចាប់ដៃភ្ជាប់ចាស់ជាងនេះ នៅពេល
server ត្រូវការវា។ ស្គ្រីបបង្ហាញកំណែ protocol ដែល client បានចរចាប្រើប្រាស់ពិតប្រាកដ
ដើម្បីឱ្យអ្នកដឹងថា toolbox របស់អ្នកបានប្រើកំណែណា។

លទ្ធផលឧទាហរណ៍ (គ្រាន់តែជាឧទាហរណ៍ប៉ុណ្ណោះ; ឈ្មោះឧបករណ៍ កំណែ និងការពិពណ៌នារបស់អ្នក
នឹងខុសគ្នា):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

ប្រសិនបើ `send_email` ត្រូវបានប្រើដោយ agent នោះកូដរបស់ agent នឹងត្រូវសួរ
អ្នកប្រើប្រាស់មុនពេលហៅវា។

## ភាសាផ្សេងៗទៀត

Microsoft ថែទាំការរួមបញ្ចូល toolbox សម្រាប់ **Python និង .NET** តែប៉ុណ្ណោះ ដូច្នេះ
មេរៀននេះមិនរួមបញ្ចូលឧទាហរណ៍ TypeScript, Java ឬ Rust ទេ។ ដើម្បីហៅ toolbox ពី
ភាសាផ្សេង អ្នកត្រូវប្រើ MCP Streamable HTTP client ធម្មតា យក
Entra token ផ្ទាល់ខ្លួនសម្រាប់ `https://ai.azure.com/.default`ហើយអនុវត្តកិច្ចសន្យា
runtime របស់ hosted-agent ដោយខ្លួនឯង
([ប្រើ toolbox ជាមួយ hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
គ្រោងនឹងមានឧទាហរណ៍សម្រាប់ភាសាផ្សេងទៀត នៅពេលអាចបង្ហាញបានដោយមិនចាំបាច់
ប្រើកូដចូលគណនីផ្ទាល់ខ្លួន។

## ការដោះស្រាយបញ្ហា

| រោគសញ្ញា | អ្វីដែលត្រូវពិនិត្យ |
| --- | --- |
| HTTP 401 | token ផុតកំណត់ ឬប្រើ scope មិនត្រឹមត្រូវ។ យក token ថ្មីសម្រាប់ `https://ai.azure.com/.default`. |
| HTTP 403 | មានការត្រួតពិនិត្យសិទ្ធិចូលប្រើពីរដំណាក់កាល៖ អត្តសញ្ញាណរបស់អ្នកដែលហៅ toolbox និង toolbox ដែលហៅឧបករណ៍បន្តនីមួយៗ។ ពិនិត្យ project, កំណែ និងតួនាទីរបស់អ្នកជាមុន; សូមមើល [ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| គ្មានឧបករណ៍ ឬមានតិចជាងការរំពឹងទុក | ពិនិត្យឈ្មោះ toolbox និងថាកំណែលំនាំដើមមានឧបករណ៍ទាំងនោះឬអត់។ សម្រាប់ឧបករណ៍ MCP, A2A ឬ OpenAPI សូមពិនិត្យ connections និងសិទ្ធិរបស់វា។ ឧបករណ៍ដែលមានស្រាប់អាចនៅកំពុងរៀបចំដំណើរការ; រង់ចាំពីរបីវិនាទី រួចព្យាយាមម្តងទៀត។ |
| ឧបករណ៍របស់កំណែថ្មីមិនបង្ហាញទេ | consumer endpoint ផ្តល់តែកំណែលំនាំដើមប៉ុណ្ណោះ។ [ដាក់កំណែឱ្យប្រើប្រាស់](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ឬសាកល្បងវាដោយប្រើ developer endpoint។ |
| មានអ្វីផ្សេងទៀត | តាមដាន [ដោះស្រាយបញ្ហា](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) និង [វិនិច្ឆ័យការបរាជ័យក្នុងការរកឃើញ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). កុំបញ្ចូល token ក្នុងសំណើសុំជំនួយ។ |

## ពិនិត្យមើលថាអ្នកយល់ហើយឬនៅ

1. តើមួយណាជា managed MCP endpoint៖ Foundry Toolkit ឬ Foundry Toolbox?
   *Foundry Toolbox។ Foundry Toolkit គឺជាផ្នែកបន្ថែមរបស់ VS Code.*
2. ឧបករណ៍មួយត្រូវបានសម្គាល់ថា `require_approval=always`។ តើ toolbox នឹងបដិសេធ
   `tools/call` ដែលគ្មាននរណាម្នាក់បានអនុម័តឬ? *ទេ។ កូដរបស់ agent របស់អ្នកត្រូវសួរអ្នកប្រើប្រាស់
   ជាមុនសិន.*
3. ហេតុអ្វីត្រូវប្រើ consumer endpoint ក្នុង agent? *វាផ្តល់តែកំណែលំនាំដើមជានិច្ច
   ដូច្នេះ អ្នកអាចដាក់កំណែថ្មីឱ្យប្រើប្រាស់ដោយមិនចាំបាច់ផ្លាស់ប្តូរកូដ agent.*

## សេចក្តីសង្ខេប និងជំហានបន្ទាប់

Foundry toolbox ដាក់ឧបករណ៍ជាច្រើនប្រភេទនៅពីក្រោយ MCP endpoint តែមួយ ដោយបានចូលគណនី
ដោយប្រើ Microsoft Entra ID។ អ្នកបានរាយបញ្ជីឧបករណ៍របស់វាដោយប្រើ Inspector និង Python
ដោយមិនបានដំណើរការឧបករណ៍ណាមួយក្នុងចំណោមនោះទេ។ សូមចងចាំថាត្រូវ [សម្អាត](#clean-up-when-you-finish),
បន្ទាប់មកត្រឡប់ទៅ [ផ្លូវសិក្សា](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->