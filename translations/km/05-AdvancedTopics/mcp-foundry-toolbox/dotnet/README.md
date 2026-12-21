# គំរូ .NET៖ ភ្នាក់ងារដែលបង្ហោះជាមួយ Foundry Toolbox

**ស្រេចចិត្ត – តម្រូវឱ្យមាន cloud.** គំរូនេះជាផ្នែកមួយនៃ
[មេរៀន 5.18](../README.md)ដែលស្ថិតនៅក្រៅមេរៀនកម្រិតដំបូងឥតគិតថ្លៃ។

> [!WARNING]
> **តម្រូវឱ្យមាន Azure (ធនធានដែលមានតម្លៃ).** អ្នកត្រូវការការជាវ Azure មួយ
> គម្រោង Microsoft Foundry ដែលមាន toolbox និងម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់។
> ធនធានទាំងនេះអាចមានតម្លៃខណៈពេលដែលវានៅមាន។ សូមអនុវត្តតាម
> [ការសម្អាត](#clean-up) នៅពេលអ្នកបញ្ចប់។

<!-- Separate callouts. -->

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ចំណុចគួរប្រុងប្រយ័ត្នអំពី endpoint ដែលបានបង្ហោះ:** គោលដៅនេះអនុវត្តចំពោះកូដ
និងឧបករណ៍ក្នុងមូលដ្ឋានរបស់វគ្គសិក្សានេះ មិនមែនចំពោះ endpoint Foundry Toolbox ដែលបានបង្ហោះទេ។ គំរូនេះមិន
បញ្ជាក់ថា endpoint នោះប្រើ MCP កំណែណាមួយឡើយ។ សូមអានចំណុចគួរប្រុងប្រយ័ត្នក្នុង
[មេរៀន 5.18](../README.md) មុនពេលអ្នកពឹងផ្អែកលើឥរិយាបថណាមួយ ហើយ `2026-07-28` តាមដានវឌ្ឍនភាពក្នុង
។ [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## មានអ្វីខ្លះនៅទីនេះ

| គម្រោង | គោលបំណង |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | ភ្នាក់ងារដែលបានបង្ហោះលើ `http://localhost:8088`។ វាទទួលបានឧបករណ៍របស់វាពី toolbox ដែលមាន `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | ផ្ញើសំណួរទៅភ្នាក់ងារ ហើយសួរអ្នកមុនពេលដំណើរការឧបករណ៍ណាមួយដែលត្រូវការការអនុម័ត។ |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | ការត្រួតពិនិត្យការអនុម័ត។ គ្មានភាពអាស្រ័យលើកញ្ចប់ទេ ដូច្នេះងាយស្រួលសាកល្បង។ |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | ការធ្វើតេស្ត smoke test ក្រៅបណ្ដាញសម្រាប់ការត្រួតពិនិត្យការអនុម័ត។ មិនត្រូវការ Azure ទេ។ |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | គំរូសម្រាប់ការកំណត់របស់អ្នក។ ចម្លងវាទៅ `.env`; កុំដាក់ចូលក្នុង commit ឡើយ `.env`. |

`HostedAgent` ប្រើ `Microsoft.Agents.AI.Foundry` និង
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`ដែលជា
កញ្ចប់កំណែមុនចេញផ្សាយ។

## តម្រូវការជាមុន

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- ការជាវ Azure គម្រោង Foundry ម៉ូដែលជជែកដែលបានដាក់ឱ្យប្រើប្រាស់ និង
  toolbox។ សម្រាប់ការបង្ហាញការអនុម័ត សូមសម្គាល់ឧបករណ៍មួយក្នុង toolbox ថា
  `require_approval=always`។ សូមមើល
  [ទទួលបាន endpoint របស់ toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ឧបករណ៍ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  បានចូលគណនីដោយប្រើ `az login`ដែលមានសិទ្ធិចូលប្រើគម្រោង។

## ដំឡើង

ដំណើរការពាក្យបញ្ជាទាំងនេះពី `dotnet` ថត៖

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

កែសម្រួល `.env` ហើយកំណត់៖

- `FOUNDRY_PROJECT_ENDPOINT`៖ endpoint របស់គម្រោងអ្នក
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`៖ ឈ្មោះ deployment របស់ម៉ូដែលអ្នក
- `TOOLBOX_NAME`៖ ឈ្មោះ toolbox របស់អ្នក។

ភ្នាក់ងារនឹងបញ្ឈប់ដោយមានកំហុស ប្រសិនបើខ្វះតម្លៃណាមួយក្នុងចំណោមតម្លៃទាំងនេះ។ `AddFoundryToolboxes`
ភ្ជាប់ទៅ endpoint សម្រាប់អ្នកប្រើប្រាស់របស់ toolbox ដូច្នេះគំរូនេះតែងតែប្រើ
កំណែលំនាំដើមរបស់ toolbox។ ដើម្បីប្រើកំណែថ្មី សូមដាក់វាឱ្យប្រើប្រាស់; សូមមើល
[កំណត់កំណែ toolbox](../README.md#pin-a-toolbox-version).

## ដំណើរការការធ្វើតេស្តក្រៅបណ្ដាញ

```bash
dotnet run --project tests
```

ការដំណើរការនឹងបង្ហាញ `PASS` សម្រាប់ការត្រួតពិនិត្យនីមួយៗ ហើយចេញដោយប្រើកូដមិនមែនសូន្យ ប្រសិនបើ
ការត្រួតពិនិត្យណាមួយបរាជ័យ។

## ដំណើរការភ្នាក់ងារ និងកម្មវិធីហៅ

1. ចាប់ផ្ដើមភ្នាក់ងារដែលបានបង្ហោះក្នុងស្ថានីយមួយ៖

   ```bash
   dotnet run --project HostedAgent
   ```

2. ក្នុងស្ថានីយទីពីរ សួរសំណួរដែលត្រូវការឧបករណ៍ដែលសុំការអនុម័តពីអ្នក៖

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. នៅពេលភ្នាក់ងារចង់ប្រើឧបករណ៍ដែលត្រូវការការអនុម័ត កម្មវិធីហៅនឹងបង្ហាញឈ្មោះឧបករណ៍
   និងអាគុយម៉ង់ ហើយសួរ `Approve this MCP tool call? (y/N):`។ វាយ `n`
   (ឬចុច Enter) ហើយបញ្ជាក់ថាឧបករណ៍មិនដំណើរការទេ។ ដំណើរការកម្មវិធីហៅ
   ម្ដងទៀត ហើយវាយ `y` ដើម្បីអនុញ្ញាតឱ្យវាដំណើរការ។

ប្រសិនបើអ្នកបញ្ជូនការបញ្ចូលទៅកម្មវិធីហៅតាមរយៈការប្ដូរទិស វានឹងបដិសេធសំណើអនុម័តទាំងអស់
ដោយមិនសួរទេ។ កម្មវិធីហៅមិនដែលផ្ញើ `"store": false`ឡើយ ព្រោះ host ត្រូវការ
ស្ថានភាពដែលបានរក្សាទុក ដើម្បីផ្គូផ្គងចម្លើយរបស់អ្នកទៅនឹងសំណើរបស់វា។ សូមមើល
[ការអនុម័តជាការទទួលខុសត្រូវរបស់កូដអ្នក](../README.md#approval-is-your-codes-job).

## សម្អាត

1. បញ្ឈប់ភ្នាក់ងារដោយចុច Ctrl+C ហើយលុប `.env`.
2. លុប toolbox និងធនធានផ្សេងទៀតដែលអ្នកបានបង្កើត។ សូមអនុវត្តតាម
   [ការសម្អាតនៅពេលអ្នកបញ្ចប់](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->