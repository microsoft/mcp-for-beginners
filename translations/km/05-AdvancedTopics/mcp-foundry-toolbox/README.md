# បង្កើតភ្នាក់ងារដែលបង្ហោះលើសេវាដោយប្រើ Foundry Toolbox

**ជាជម្រើស – ត្រូវការក្លោដ.** មេរៀននេះមិនស្ថិតក្នុងកម្មវិធីសិក្សាឥតគិតថ្លៃសម្រាប់អ្នកចាប់ផ្តើមទេ។

**ដំណាក់កាលទី 5 · កម្រិតខ្ពស់ · ជាជម្រើស.** **ការប៉ាន់ស្មានពេលវេលា:** 60–90 នាទី,
មិនរាប់បញ្ចូលពេលរៀបចំធនធានក្លោដទេ។ **លក្ខខណ្ឌតម្រូវជាមុន:**
[តើ Foundry Toolbox ជាអ្វី?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(មេរៀន 3.16) និង
[បញ្ចូល MCP ជាមួយភ្នាក់ងារ Foundry](../mcp-foundry-agent-integration/README.md)
(មេរៀន 5.13).

> [!WARNING]
> **ត្រូវការ Azure (ធនធានដែលមានតម្លៃសេវា).** អ្នកត្រូវការការជាវ Azure, គម្រោង
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> ដែលមាន toolbox និងម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់។ ធនធានទាំងនេះអាចមានតម្លៃសេវា
> ខណៈពេលដែលវានៅមាន។ រំលងមេរៀននេះ ប្រសិនបើអ្នកកំពុងរៀនតាមកម្មវិធីសិក្សាឥតគិតថ្លៃ
> សម្រាប់អ្នកចាប់ផ្តើម; មេរៀនបន្ទាប់ៗមិនអាស្រ័យលើវាទេ។ នៅពេលបញ្ចប់ សូមធ្វើតាម
> [សម្អាតធនធាននៅពេលបញ្ចប់](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ចំណាំអំពី endpoint ដែលបង្ហោះលើសេវា:** គោលដៅនោះអនុវត្តចំពោះកូដមូលដ្ឋាន និងឧបករណ៍
របស់វគ្គសិក្សានេះ មិនមែនចំពោះសេវាដែល Microsoft បង្ហោះទេ។ មេរៀននេះមិនបញ្ជាក់ថា endpoint របស់ Foundry Toolbox ដែលបង្ហោះលើសេវាប្រើ MCP
កំណែណានោះទេ ហើយវគ្គសិក្សានេះក៏មិនបាន
សាកល្បង endpoint នោះជាមួយ `2026-07-28`ដែរ។ ឧទាហរណ៍នៅទីនេះហៅ toolbox
តាមរយៈបណ្ណាល័យភ្នាក់ងាររបស់ Microsoft ដូច្នេះវាមិនបង្ហាញកំណែពិធីការទេ។
មុនពេលអ្នកពឹងផ្អែកលើ `2026-07-28` ឥរិយាបថណាមួយ សូមពិនិត្យមើល
[ឯកសារ Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ហើយដំណើរការ
[ស្គ្រីបរាយបញ្ជីក្នុងមេរៀន 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ដែលបង្ហាញកំណែដែល toolbox របស់អ្នកចរចាយល់ព្រម។ តាមដានវឌ្ឍនភាពក្នុង
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## អ្វីដែលអ្នកនឹងរៀន

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ដំណើរការភ្នាក់ងារដែលបង្ហោះលើសេវាក្នុង Python ឬ .NET ដែលទទួលឧបករណ៍ពី
  toolbox។
- បង្ហាញថា `require_approval=always` មិនបញ្ឈប់ការហៅឧបករណ៍ដោយខ្លួនឯងទេ ហើយ
  បន្ថែមការត្រួតពិនិត្យការអនុម័តនៅផ្នែកអ្នកហៅ ដែលសួរអ្នកប្រើប្រាស់ជាមុន។
- កំណត់ភ្នាក់ងារឱ្យប្រើកំណែ toolbox តែមួយ ហើយពន្យល់ពីរបៀបដំឡើងកំណែ។
- ពន្យល់ថាពេលណាត្រូវបើកការស្វែងរកឧបករណ៍សម្រាប់ toolbox ដែលមានឧបករណ៍ច្រើន។
- រៀបរាប់ពីរបៀបដែល toolbox ចូលប្រើឧបករណ៍បន្ទាប់ក្នុងនាមអ្នកប្រើប្រាស់។

## Toolkit, Toolbox និង bridge ជារបស់ផ្សេងគ្នា

**Foundry Toolkit** គឺជាផ្នែកបន្ថែមរបស់ VS Code ដែលអាចបង្កើតកូដចាប់ផ្ដើមសម្រាប់
toolbox។ **Foundry Toolbox** គឺជា endpoint MCP ដែលគ្រប់គ្រងដោយសេវា និងត្រូវបានប្រើក្នុងមេរៀននេះ។
**MCP bridge** ក្នុង [មេរៀន 5.13](../mcp-foundry-agent-integration/README.md) គឺជា
លំនាំនៃវគ្គសិក្សា ដែលកូដផ្ទាល់ខ្លួនរបស់អ្នកបញ្ជូនឧបករណ៍ MCP ទៅភ្នាក់ងារ។ សូមមើល
[តារាងប្រៀបធៀប](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
និងធាតុក្នុងសទ្ទានុក្រមសម្រាប់
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) និង
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## របៀបដែលឧទាហរណ៍នេះដំណើរការជាមួយគ្នា

ឧទាហរណ៍នីមួយៗមានកម្មវិធីពីរ៖

- មួយ **ភ្នាក់ងារដែលបង្ហោះលើសេវា** ដែលផ្ដល់សេវាពិធីការ Responses នៅលើ
  `http://localhost:8088`. វាភ្ជាប់ទៅ toolbox របស់អ្នកតាម MCP ដោយប្រើ
  ថូខិន Microsoft Entra ហើយអនុញ្ញាតឱ្យម៉ូដែលជ្រើសរើសឧបករណ៍។
- កម្មវិធី **ហៅ** តូចមួយ ដែលផ្ញើសំណួរទៅភ្នាក់ងារ។ នៅពេលភ្នាក់ងារចង់
  ដំណើរការឧបករណ៍ដែលត្រូវការការអនុម័ត កម្មវិធីហៅនឹងបង្ហាញឈ្មោះឧបករណ៍ និង
  អាគុយម៉ង់ ហើយសួរអ្នក `y/N` មុនពេលមានអ្វីដំណើរការ។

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

*អត្ថបទពិពណ៌នារូបភាព:* អ្នកសួរសំណួរទៅកម្មវិធីហៅ ហើយកម្មវិធីហៅបញ្ជូនសំណួរនោះទៅ
ភ្នាក់ងារដែលបង្ហោះលើសេវា។ ភ្នាក់ងាររាយឧបករណ៍របស់ toolbox។ នៅពេលម៉ូដែលជ្រើសឧបករណ៍
ដែលត្រូវការការអនុម័ត ភ្នាក់ងារនឹងត្រឡប់សំណើសុំការអនុម័ត ជំនួសឱ្យការ
ហៅវា។ កម្មវិធីហៅបង្ហាញឈ្មោះឧបករណ៍ និងអាគុយម៉ង់ រួចសុំការអនុម័តពីអ្នក។ `y`.
វាបញ្ជូនចម្លើយរបស់អ្នកត្រឡប់ក្នុងការសន្ទនាដដែល។ ភ្នាក់ងារហៅឧបករណ៍
តែបើអ្នកបានអនុម័តប៉ុណ្ណោះ; បើមិនដូច្នោះទេ វាឆ្លើយដោយមិនប្រើឧបករណ៍។

| ភាសា | ភ្នាក់ងារដែលបង្ហោះលើសេវា | កម្មវិធីហៅ | ការត្រួតពិនិត្យការអនុម័ត |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

ជំហានរៀបចំ និងដំណើរការមាននៅក្នុង [README របស់ Python](python/README.md) និង
[README របស់ .NET](dotnet/README.md).

## ការអនុម័តជាការទទួលខុសត្រូវរបស់កូដអ្នក

ក្នុង toolbox អ្នកអាចសម្គាល់ឧបករណ៍ថា `require_approval=always`
([កំណត់រចនាសម្ព័ន្ធ require_approval លើឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ការកំណត់នេះគឺជា **ទិន្នន័យមេតា**. endpoint MCP របស់ toolbox **មិនរារាំង**
`tools/call` ការហៅឧបករណ៍នោះទេ ដូច្នេះភ្នាក់ងារនៅតែអាចហៅវាបាន ដោយមិនចាំបាច់មាននរណាម្នាក់ត្រូវបាន
សួរឡើយ។ ប្រយោគក្នុងប្រអប់បញ្ចូលប្រព័ន្ធ ដូចជា «សួរជានិច្ចជាមុន» ក៏មិន
អាចបង្ខំឱ្យអនុវត្តដែរ។ កូដដែលដំណើរការភ្នាក់ងារត្រូវផ្អាក សួរ
អ្នកប្រើប្រាស់ ហើយបន្តដំណើរការឡើងវិញតែបន្ទាប់ពីទទួលបានការយល់ព្រម។ សូមមើល
[អនុវត្តការអនុម័តឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ក្របខ័ណ្ឌភ្នាក់ងារជួយបាន ប៉ុន្តែវាមិនមែនជាការត្រួតពិនិត្យទេ៖

- ក្នុង Python, `FoundryToolbox` អាន `require_approval` ទិន្នន័យមេតា
  របស់ឧបករណ៍ នៅពេលអ្នកមិនកំណត់ `approval_mode`ទេ ហើយបម្លែងការហៅឧបករណ៍នោះទៅជា
  `mcp_approval_request`.
- ក្នុង .NET, `AddFoundryToolboxes` រុំ `always` ឧបករណ៍ ដើម្បីឱ្យវាបង្កើត
  សំណើសុំការអនុម័ត ជំនួសឱ្យការដំណើរការ។

ទាំងពីរគ្រាន់តែ **បង្កើត** សំណើប៉ុណ្ណោះ។ នៅតែត្រូវមានអ្វីមួយបង្ហាញវាដល់មនុស្សម្នាក់
ហើយបញ្ជូនចម្លើយត្រឡប់មកវិញ។ ក្នុងឧទាហរណ៍ទាំងនេះ គឺជាកម្មវិធីហៅ ហើយការសម្រេចចិត្ត
ធ្វើឡើងដោយមុខងារតូចមួយដែលអ្នកអាចសាកល្បងបាន៖

- វាអនុម័តតែពេលអ្នកវាយបញ្ចូល `y` ឬ `yes`.
- វា **បដិសេធ** អ្វីផ្សេងទៀតទាំងអស់ រួមទាំងបន្ទាត់ទទេ។
- វា **បដិសេធ** នៅពេលគ្មាននរណាម្នាក់ឱ្យសួរ (ឧទាហរណ៍ ពេលបញ្ចូលត្រូវបានបញ្ជូនតាមបំពង់ ឬ
  កម្មវិធីដំណើរការក្នុង CI).
- វា **បដិសេធ** សំណើដែលវាមិនបានទទួល ឬសំណើដែលខ្វះឈ្មោះឧបករណ៍ ឬមាន
  អាគុយម៉ង់ដែលមិនមែនជាវត្ថុ JSON។
- វាបញ្ជូនចម្លើយជាសារ `mcp_approval_response` ដែលមាន
  `approval_request_id`ត្រូវគ្នា ក្នុងការសន្ទនាដដែល (`previous_response_id`).

Python (`approval.py`, កំណែសង្ខេប; កំណែពេញក៏បង្ហាញមូលហេតុដែលវាបដិសេធផងដែរ):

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

.NET (`ApprovalGate.cs`) អនុវត្តតាមច្បាប់ដូចគ្នានៅក្នុង `ApprovalGate.Decide`.

> [!IMPORTANT]
> **កុំបិទការរក្សាទុកការឆ្លើយតប.** ភ្នាក់ងារដែលបង្ហោះលើសេវារក្សាទុកសំណើសុំ
> ការអនុម័តនីមួយៗដែលកំពុងរង់ចាំ ដើម្បីផ្គូផ្គងចម្លើយរបស់អ្នកទៅនឹងសំណើនោះ។ ប្រសិនបើកម្មវិធីហៅផ្ញើ
> `"store": false`នោះ Python host មិនរក្សាទុកស្ថានភាពនោះទេ ហើយ
> `mcp_approval_response` របស់អ្នកមិនអាចផ្គូផ្គងបានទេ។ ឧទាហរណ៍ទាំងនេះមិនដែលកំណត់ `store`.

Learn ណែនាំឱ្យប្រើ `require_approval: never` លុះត្រាតែ runtime របស់អ្នកអាចផ្អាក
ប្រមូលចម្លើយ ហើយបន្តដំណើរការឡើងវិញ។ ឧទាហរណ៍ទាំងនេះអាចធ្វើបាន ដូច្នេះវារក្សាទុក
`always`។ ប្រៀបធៀបរឿងនេះជាមួយឯកសារផ្សេងទៀតក្នុងវគ្គសិក្សាស្តីពីការអនុម័ត៖

- ការណែនាំអំពីការអនុម័តក្នុង [បន្ថែម LLM ទៅកម្មវិធី client របស់អ្នក](../../03-GettingStarted/03-llm-client/README.md).
- ការអនុម័តបែប`yes` កំណត់ប្រភេទក្នុង [មេរៀន 5.13](../mcp-foundry-agent-integration/README.md).
- [ការអនុម័តជាការទទួលខុសត្រូវរបស់ភ្នាក់ងារអ្នក](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ក្នុងមេរៀន 3.16។
- ម៉ូឌុល [សុវត្ថិភាព](../../02-Security/README.md).

## កំណត់កំណែ toolbox

រាល់ការផ្លាស់ប្ដូរទៅលើ toolbox បង្កើត **កំណែ**
([គ្រប់គ្រងកំណែ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
កំណែដំបូងក្លាយជា `default_version`របស់ toolbox។ កំណែក្រោយៗមិន
ទៅដល់ភ្នាក់ងារទេ រហូតដល់អ្នក
[ដំឡើងកំណែមួយជាកំណែលំនាំដើម](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox មាន endpoint ពីរ
([ទទួលយក endpoint MCP របស់ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| តួនាទី | Endpoint | ឥរិយាបថ |
| --- | --- | --- |
| អ្នកប្រើប្រាស់ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | តែងតែផ្ដល់កំណែបច្ចុប្បន្ន `default_version` |
| អ្នកអភិវឌ្ឍន៍ | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ផ្ដល់កំណែនោះតែមួយគត់ |

ជ្រើសរើសប្រភេទដែលសមស្រប
([ជ្រើសរើស endpoint របស់ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ប្រើកំណែលំនាំដើម** (endpoint សម្រាប់អ្នកប្រើប្រាស់). ការដំឡើងកំណែថ្មីផ្លាស់ប្ដូរ
  ឧបករណ៍របស់ភ្នាក់ងារអ្នក ដោយមិនចាំបាច់ដាក់ឱ្យប្រើឡើងវិញ។ តាមលំនាំដើម ឧទាហរណ៍ទាំងពីរធ្វើដូច្នេះ។
- **កំណត់កំណែជាក់លាក់** (endpoint អ្នកអភិវឌ្ឍន៍). ភ្នាក់ងាររបស់អ្នករក្សាឧបករណ៍ដដែល
  រហូតដល់អ្នកផ្លាស់ប្ដូរការកំណត់របស់វា។ ប្រើវាដើម្បីសាកល្បងកំណែមួយ មុនពេលអ្នក
  ដំឡើងវា ឬដាក់ចេញការផ្លាស់ប្ដូរម្ដងមួយភ្នាក់ងារ។

ក្នុងឧទាហរណ៍ Python កំណត់កំណែជាក់លាក់ដោយកំណត់ `TOOLBOX_ENDPOINT` ទៅជា
endpoint អ្នកអភិវឌ្ឍន៍; វាមានអាទិភាពជាង `TOOLBOX_NAME`។ ឧទាហរណ៍ .NET
ប្រើ `AddFoundryToolboxes` ជាមួយឈ្មោះ toolbox ដែលភ្ជាប់ទៅ endpoint
សម្រាប់អ្នកប្រើប្រាស់ ហើយប្រើកំណែលំនាំដើម។

## ស្វែងរកឧបករណ៍ក្នុង toolbox ដែលមានឧបករណ៍ច្រើន

នៅពេល toolbox មានឧបករណ៍ច្រើន ការផ្ញើការពិពណ៌នាទាំងអស់របស់វាទៅម៉ូដែល
ធ្វើឱ្យបរិបទខ្ជះខ្ជាយ ហើយបង្កើនលទ្ធភាពជ្រើសរើសខុស។
[ការស្វែងរកឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ដោះស្រាយបញ្ហានេះ។ បន្ថែម `{"type": "toolbox_search"}` ទៅ toolbox ឬជ្រើសរើស **ឧបករណ៍
ស្វែងរក** ក្នុង Foundry Toolkit។ បន្ទាប់មក `tools/list` លាក់ឧបករណ៍របស់ toolbox ហើយ
ត្រឡប់ឧបករណ៍ជំនួយពីរជំនួសវិញ
([របៀបដំណើរការរបស់ការស្វែងរកឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` ទទួល `query` ជាភាសាធម្មជាតិ និង `limit`
  (លំនាំដើម 5 អតិបរមា 10) ជាជម្រើស ហើយត្រឡប់និយមន័យឧបករណ៍ដែលត្រូវគ្នាបំផុត
  ដោយរៀបចំលំដាប់តាម BM25។
- `call_tool` ដំណើរការឧបករណ៍ដែលបានរកឃើញតាមឈ្មោះ។

Learn ណែនាំឱ្យប្រើការស្វែងរកឧបករណ៍ នៅពេល toolbox មានឧបករណ៍លើសពី 10–15។ ដើម្បីរក្សា
ឧបករណ៍សំខាន់ៗឱ្យងាយស្វែងរក សូមកំណត់ `pin` ឬ `additional_search_text` លើឧបករណ៍ណាមួយ
([កែសម្រួលការស្វែងរកឧបករណ៍](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ការអនុម័តនៅតែអនុវត្តដដែល៖ ការត្រួតពិនិត្យរបស់កម្មវិធីហៅនឹងឃើញឈ្មោះឧបករណ៍ **ពិតប្រាកដ** និង
អាគុយម៉ង់ក្នុងសំណើសុំការអនុម័ត ដូច្នេះសូមអានវាដោយប្រុងប្រយ័ត្ន មុនពេលអ្នកអនុម័ត
`call_tool` សំណើ។ ឧទាហរណ៍ទាំងនេះមិនត្រូវការការផ្លាស់ប្ដូរកូដ ដើម្បីប្រើការស្វែងរកឧបករណ៍ទេ។

## ចូលប្រើក្នុងនាមអ្នកប្រើប្រាស់

ភ្នាក់ងាររបស់អ្នកតែងតែចូលប្រើ toolbox ដោយប្រើអត្តសញ្ញាណ Entra ផ្ទាល់ខ្លួនរបស់វា (ព័ត៌មានសម្ងាត់
របស់អ្នកអភិវឌ្ឍន៍ នៅពេលអ្នកដំណើរការក្នុងមូលដ្ឋាន). ឧបករណ៍បន្ទាប់ខ្លះក៏ត្រូវការ
ដឹង **ថាអ្នកប្រើប្រាស់ណា** កំពុងស្នើសុំផងដែរ ឧទាហរណ៍ ដើម្បីអានតែសំបុត្រអ៊ីមែលរបស់អ្នកប្រើប្រាស់នោះ ឬ
ឯកសារ។ អ្នករៀបចំវានៅក្នុង **ការតភ្ជាប់គម្រោង**, របស់ឧបករណ៍ មិនមែននៅក្នុង
កូដភ្នាក់ងារទេ ([កំណត់រចនាសម្ព័ន្ធការបញ្ជូនអត្តសញ្ញាណអ្នកប្រើប្រាស់ Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

ជ្រើសរើសប្រភេទការផ្ទៀងផ្ទាត់សម្រាប់ការតភ្ជាប់
([ជ្រើសរើសប្រភេទការផ្ទៀងផ្ទាត់](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ប្រភេទការផ្ទៀងផ្ទាត់ | អ្នកណាជាអ្នកធ្វើសកម្មភាព | ចំណាំ |
| --- | --- | --- |
| `UserEntraToken` | Foundry ឬអត្តសញ្ញាណរបស់ភ្នាក់ងារ ក្នុងនាមអ្នកប្រើប្រាស់ | ប្រើបរិបទរបស់អ្នកប្រើប្រាស់ពីសំណើភ្នាក់ងារចូល |
| `AgentOnBehalfOfUser` (**មើលជាមុន**) | អត្តសញ្ញាណរបស់ភ្នាក់ងារ ក្នុងនាមអ្នកប្រើប្រាស់ | ត្រូវការ `AgentBlueprint` គ្រោងការណ៍ endpoint |
| `OAuth2` | អ្នកប្រើប្រាស់ចូលប្រើឧបករណ៍អំឡុងពេលសន្ទនា | អ្នកប្រើប្រាស់បញ្ចប់ការយល់ព្រម OAuth ដាច់ដោយឡែក |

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

*អត្ថបទពិពណ៌នារូបភាព:* អ្នកប្រើប្រាស់ចូលក្នុងកម្មវិធី client ដែលបញ្ជូនសំណើ
ទៅភ្នាក់ងារដែលបង្ហោះលើសេវា។ ភ្នាក់ងារហៅ toolbox ដោយប្រើថូខិនផ្ទាល់ខ្លួន និង
លេខសម្គាល់ការហៅរបស់សំណើ។ toolbox ស្វែងរកការតភ្ជាប់របស់ឧបករណ៍ ទទួលបាន
ថូខិនដែលបានប្រគល់សិទ្ធិសម្រាប់អ្នកប្រើប្រាស់នោះ ហើយហៅឧបករណ៍បន្ទាប់។ ឧបករណ៍នោះត្រឡប់
តែទិន្នន័យដែលអ្នកប្រើប្រាស់នោះអាចមើលឃើញប៉ុណ្ណោះ។

សូមចងចាំច្បាប់ទាំងនេះ៖

- ការរួមបញ្ចូលរបស់ភ្នាក់ងារដែលបង្ហោះលើសេវាបញ្ជូនលេខសម្គាល់ការហៅក្នុងសំណើទៅ toolbox ជំនួស
  អ្នក (បឋមកថា `x-agent-foundry-call-id` របស់)។ កុំដាក់វាជាតម្លៃថេរក្នុងកូដ ឬប្រើវាឡើងវិញ
  ពីសំណើផ្សេង។
- [ឧបករណ៍ OpenAPI មិនគាំទ្រការបញ្ជូនបន្តអត្តសញ្ញាណ OAuth ទេ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  សូម្បីតែក្នុង toolbox ក៏ដោយ។ សម្រាប់ពួកវា សូមប្រើការផ្ទៀងផ្ទាត់អនាមិក ផ្អែកលើសោ ឬអត្តសញ្ញាណដែលគ្រប់គ្រង។
  ។
- សាកល្បងជាមួយអ្នកប្រើប្រាស់ពីរនាក់ផ្សេងគ្នា ហើយបញ្ជាក់ថាម្នាក់ៗមើលឃើញតែទិន្នន័យរបស់ខ្លួន។
  កុំកត់ត្រាថូខិន ឬតំណយល់ព្រម។

សម្រាប់គោលគំនិតទាំងនេះ សូមមើល
[ជម្រើសការប្រគល់សិទ្ធិអ្នកប្រើប្រាស់](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
និង
[ភ្ជាប់ភ្នាក់ងារទៅ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## មុខងារមើលជាមុន

មុខងារទាំងនេះរបស់ toolbox ស្ថិតក្នុងស្ថានភាព **មើលជាមុន**. វាអាចផ្លាស់ប្ដូរ ហើយប្រហែលជាមិន
មាននៅគ្រប់តំបន់ទេ៖

- **ជំនាញ** (**មើលជាមុន**):
  [ជំនាញ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **កម្មវិធីតភ្ជាប់ដែលគ្រប់គ្រង** (**មើលជាមុន**): ម៉ាស៊ីនមេ MCP ដែលដំណើរការដោយ
  [ចន្លោះឈ្មោះរបស់កម្មវិធីតភ្ជាប់](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **កិច្ចការដែលដំណើរការយូរ** (**មើលជាមុន**):
  [ប្រតិបត្តិការដែលដំណើរការយូរ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn ភ្ជាប់មុខងារនេះទៅនឹងលក្ខណៈបច្ចេកទេស MCP `2025-11-25`។ វគ្គសិក្សានេះ
  មិនទាន់បានសាកល្បងវាជាមួយ `2026-07-28`; សូមមើល
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ (**មើលជាមុន**): សូមមើល
  [ចូលគណនីជំនួសអ្នកប្រើប្រាស់](#sign-in-on-the-users-behalf).

គំរូទាំងនេះមិនពឹងផ្អែកលើមុខងារមើលជាមុនណាមួយទេ។

## ដំណើរការគំរូ

1. បង្កើត ឬប្រើ toolbox ដែលមានឧបករណ៍យ៉ាងតិចមួយឡើងវិញ។ ដើម្បីឱ្យការត្រួតពិនិត្យការអនុម័ត
   ដំណើរការ សូមសម្គាល់ឧបករណ៍មួយ `require_approval=always`។ សូមអនុវត្តតាម
   [ទទួលបានចំណុចបញ្ចប់របស់ toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ក្នុងមេរៀន 3.16។
2. សូមអនុវត្តតាមឯកសារ [Python README](python/README.md) ឬ
   [.NET README](dotnet/README.md) ដើម្បីរៀបចំ `.env`, ចាប់ផ្តើមភ្នាក់ងារ ហើយដំណើរការ
   កម្មវិធីហៅ។
3. សួរសំណួរដែលត្រូវការឧបករណ៍អនុម័ត។ ឆ្លើយ `n` ជាមុន ហើយបញ្ជាក់ថា
   ឧបករណ៍មិនដំណើរការទេ។ បន្ទាប់មកសួរម្តងទៀត ហើយឆ្លើយ `y`.
4. ដំណើរការការសាកល្បងក្រៅបណ្តាញ។ វាពិនិត្យច្បាប់អនុម័តដោយមិនប្រើ Azure។

## ភាសាផ្សេងទៀត

Microsoft ថែទាំការរួមបញ្ចូល toolbox សម្រាប់ **Python និង .NET** តែប៉ុណ្ណោះ ដូច្នេះ
មេរៀននេះមិនរួមបញ្ចូលគំរូ TypeScript, Java ឬ Rust ទេ។ ភាសាផ្សេងទៀត
ត្រូវការកម្មវិធីម៉ាស៊ីនភ្ញៀវ MCP Streamable HTTP ធម្មតា ការចូល Entra ផ្ទាល់ខ្លួនសម្រាប់
`https://ai.azure.com/.default`និងការអនុវត្តកិច្ចសន្យាពេលដំណើរការរបស់ភ្នាក់ងារដែលបានបង្ហោះដោយខ្លួនឯង
កិច្ចសន្យាពេលដំណើរការ
([ប្រើ toolbox ដែលមានភ្នាក់ងារដែលបានបង្ហោះ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
គំរូសម្រាប់ភាសាផ្សេងទៀតគ្រោងនឹងមាន។ គេកំពុងរង់ចាំការសាកល្បងជាមួយ
លក្ខណៈបច្ចេកទេស MCP `2026-07-28`; តាមដានវឌ្ឍនភាពនៅ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## សម្អាតនៅពេលបញ្ចប់

លុបអ្វីដែលអ្នកបានបង្កើត ដើម្បីឈប់ចំណាយប្រាក់លើវា។ ប្រើ
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` កំណែ 1.25 ឬថ្មីជាងនេះ ជាមួយ `microsoft.foundry` ផ្នែកបន្ថែម):

1. បញ្ឈប់ភ្នាក់ងារមូលដ្ឋាន (Ctrl+C) ហើយលុប `.env`
   ឯកសាររបស់អ្នក។ ប្រសិនបើអ្នកបានដំណើរការម៉ាស៊ីនភ្ញៀវ Python អ្នកក៏អាចលុបថតស្ថានភាពមូលដ្ឋានរបស់វាបានដែរ
   (`~/.agentserver/state_stores`, ឬថតនៅក្នុង `AGENTSERVER_STATE_ROOT`).
2. លុប toolbox។ បន្ទាប់ពីនោះ ចំណុចបញ្ចប់របស់វានឹងឈប់ដំណើរការ៖

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ប្រសិនបើ toolbox ត្រូវបានប្រកាសនៅក្នុង `azure.yaml`, `azd deploy --all`
   វានឹងបង្កើតវាឡើងវិញ។ ដកវាចេញពី `azure.yaml` ផងដែរ។
3. លុបការតភ្ជាប់ណាមួយដែលអ្នកបានបង្កើតសម្រាប់តែមេរៀននេះ៖

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. ប្រសិនបើ `azd` បានបង្កើតគម្រោង Foundry សម្រាប់មេរៀននេះ សូមដំណើរការ `azd down` ពី
   ថតនោះ។ វានឹងលុបក្រុមធនធានរបស់គម្រោង និង
   អ្វីៗទាំងអស់នៅក្នុងនោះជាអចិន្ត្រៃយ៍ ដូច្នេះកុំដំណើរការវាលើគម្រោងដែលចែករំលែកគ្នា។ ប្រសិនបើអ្នកបានជ្រើសរើស
   គម្រោង **ដែលមានស្រាប់** នោះ `azd down` នឹងទុកគម្រោង ក្រុមធនធានរបស់វា
   និងភ្នាក់ងារដែលបានបង្ហោះណាមួយដែលអ្នកបានដាក់ឱ្យប្រើប្រាស់ ឱ្យនៅដដែល។ លុបវត្ថុដែលអ្នកលែងត្រូវការទាំងនោះ
   ដោយឡែក (ឧទាហរណ៍ នៅក្នុងវិបផតថល Foundry).
5. ប្រសិនបើអ្នកបានបង្កើតក្រុមធនធានសម្រាប់តែមេរៀននេះ អ្នកអាចលុបវានៅក្នុង
   វិបផតថល Azure ជំនួសវិញ។

សូមមើល [សម្អាតធនធាន](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ការដោះស្រាយបញ្ហា

| រោគសញ្ញា | អ្វីដែលត្រូវពិនិត្យ |
| --- | --- |
| ភ្នាក់ងារបិទដោយសារកំហុសខ្វះការកំណត់ | ចម្លង `.env.example` ទៅកាន់ `.env` ហើយបំពេញតម្លៃទាំងអស់។ |
| HTTP 401 ឬ 403 ពី toolbox | ចូលគណនីម្តងទៀតដោយប្រើ `az login`, ហើយពិនិត្យតួនាទីរបស់អ្នកនៅលើគម្រោង។ សូមមើល [ផ្ទៀងផ្ទាត់អត្តសញ្ញាណភ្នាក់ងារទៅកាន់ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ភ្នាក់ងារចាប់ផ្តើម ប៉ុន្តែមិនមានឧបករណ៍ទេ | ពិនិត្យ `TOOLBOX_NAME` ហើយថាកំណែលំនាំដើមមានឧបករណ៍។ សូមមើល [ដោះស្រាយបញ្ហាការតភ្ជាប់](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| មិនបង្ហាញសំណើអនុម័តទេ | ឧបករណ៍មិនត្រូវបានសម្គាល់ថា `require_approval=always` នៅក្នុងកំណែដែលភ្នាក់ងាររបស់អ្នកប្រើទេ។ ពិនិត្យកំណែ ឬកំណត់វាឱ្យប្រើកំណែជាក់លាក់។ |
| ចម្លើយអនុម័តត្រូវបានបដិសេធ | កម្មវិធីហៅបានផ្ញើចម្លើយក្នុងការសន្ទនាថ្មី ឬការផ្ទុកទិន្នន័យត្រូវបានបិទ។ ផ្ញើវាជាមួយ `previous_response_id` ហើយកុំកំណត់ `store` ទៅជា `false`. |
| កម្មវិធីហៅបដិសេធដោយមិនសួរ | ការបញ្ចូលមិនមែនជាអន្តរកម្មទេ (បានបញ្ជូនតាមបំពង់ ឬ CI)។ ដំណើរការកម្មវិធីហៅក្នុងស្ថានីយ។ |
| បញ្ហាផ្សេងទៀត | សូមមើល [ការដោះស្រាយបញ្ហាមេរៀន 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) និង [ដោះស្រាយបញ្ហា](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)។ កុំបញ្ចូលសញ្ញាសម្ងាត់ក្នុងសំណើសុំជំនួយ។ |

## ពិនិត្យការយល់ដឹងរបស់អ្នក

1. ឧបករណ៍មួយត្រូវបានសម្គាល់ថា `require_approval=always`។ តើអ្វីរារាំងការហៅដែលមិនបានអនុម័ត?
   *កូដរបស់អ្នក៖ កម្មវិធីហៅសួរអ្នកប្រើប្រាស់ ហើយអនុម័តតែពេលឆ្លើយថាបាទ/ចាសយ៉ាងច្បាស់ប៉ុណ្ណោះ។
   ចំណុចបញ្ចប់របស់ toolbox មិនរារាំងការហៅទេ.*
2. កម្មវិធីហៅរបស់អ្នកដំណើរការក្នុង CI ដោយគ្មានស្ថានីយ។ តើការត្រួតពិនិត្យការអនុម័តគួរធ្វើអ្វី?
   *បដិសេធការហៅ.*
3. អ្នកបានបង្កើតកំណែ 3 នៃ toolbox ប៉ុន្តែភ្នាក់ងារនៅតែប្រើកំណែ 2។ ហេតុអ្វី?
   *កំណែ 3 មិនទាន់ត្រូវបានកំណត់ជាលំនាំដើមទេ។ កំណត់វាជាលំនាំដើម ឬកំណត់ឱ្យភ្នាក់ងារប្រើ
   ចំណុចបញ្ចប់សម្រាប់អ្នកអភិវឌ្ឍន៍នៃកំណែ 3.*
4. តើពេលណាគួរបើកការស្វែងរកឧបករណ៍? *នៅពេល toolbox មានឧបករណ៍ច្រើន (សិក្សា
   ណែនាំឱ្យមានច្រើនជាង 10–15).*

## សេចក្ដីសង្ខេប និងជំហានបន្ទាប់

អ្នកបានដំណើរការភ្នាក់ងារដែលបានបង្ហោះមួយ ដែលទទួលឧបករណ៍របស់វាពី toolbox របស់ Foundry ហើយអ្នក
បានបន្ថែមការត្រួតពិនិត្យការអនុម័តក្នុងកូដរបស់អ្នក ព្រោះ toolbox មិនអនុវត្តការត្រួតពិនិត្យ
`require_approval`។ អ្នកក៏បានឃើញពីរបៀបកំណត់កំណែជាក់លាក់ ស្វែងរកក្នុង toolbox ធំៗ
និងចូលគណនីជំនួសអ្នកប្រើប្រាស់។ សូមចងចាំថាត្រូវ [សម្អាត](#clean-up-when-you-finish),
បន្ទាប់មកត្រឡប់ទៅ [ទិដ្ឋភាពទូទៅនៃប្រធានបទកម្រិតខ្ពស់](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->