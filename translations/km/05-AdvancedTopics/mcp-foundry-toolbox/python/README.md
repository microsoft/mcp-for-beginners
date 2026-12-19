# ឧទាហរណ៍ Python៖ ភ្នាក់ងារដែលបង្ហោះជាមួយ Foundry Toolbox

**ជាជម្រើស – ត្រូវការពពក.** ឧទាហរណ៍នេះជាផ្នែកមួយនៃ
[មេរៀន 5.18](../README.md)ដែលមិនស្ថិតក្នុងមេរៀនកម្រិតដំបូងឥតគិតថ្លៃទេ។

> [!WARNING]
> **តម្រូវឱ្យមាន Azure (ធនធានដែលត្រូវបង់ប្រាក់).** អ្នកត្រូវមានការជាវ Azure មួយ
> គម្រោង Microsoft Foundry ដែលមាន toolbox មួយ និងម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់។ ធនធានទាំងនេះ
> អាចចំណាយប្រាក់ខណៈពេលដែលវានៅមាន។ សូមអនុវត្តតាម
> [ការសម្អាត](#clean-up) នៅពេលអ្នកបញ្ចប់។

<!-- Separate callouts. -->

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ការកត់សម្គាល់អំពី endpoint ដែលបង្ហោះ:** គោលដៅនេះអនុវត្តចំពោះកូដ
និងឧបករណ៍ក្នុងមូលដ្ឋានរបស់វគ្គសិក្សានេះ មិនមែនចំពោះ endpoint Foundry Toolbox ដែលបង្ហោះនោះទេ។ ឧទាហរណ៍នេះមិន
បញ្ជាក់ថា endpoint នោះប្រើកំណែ MCP ណាមួយទេ។ សូមអានការកត់សម្គាល់ក្នុង
[មេរៀន 5.18](../README.md) មុនពេលអ្នកពឹងផ្អែកលើ `2026-07-28` ឥរិយាបថណាមួយ ហើយ
តាមដានវឌ្ឍនភាពនៅក្នុង [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## មានអ្វីខ្លះនៅទីនេះ

| ឯកសារ | គោលបំណង |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | ភ្នាក់ងារដែលបង្ហោះលើ `http://localhost:8088`. វាទទួលបានឧបករណ៍របស់វាពី toolbox ដែលមាន `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | ផ្ញើសំណួរទៅភ្នាក់ងារ ហើយសួរអ្នកមុនពេលដំណើរការឧបករណ៍ណាមួយដែលត្រូវការការអនុម័ត។ |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | ការត្រួតពិនិត្យការអនុម័ត៖ ប្រើតែបណ្ណាល័យស្តង់ដារប៉ុណ្ណោះ ដូច្នេះងាយស្រួលសាកល្បង។ |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | ការសាកល្បងក្រៅបណ្ដាញសម្រាប់ការត្រួតពិនិត្យការអនុម័ត។ មិនត្រូវការ Azure ទេ។ |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | គំរូសម្រាប់ការកំណត់របស់អ្នក។ ចម្លងវាទៅ `.env`; កុំ commit `.env`. |

## តម្រូវការជាមុន

- Python 3.13 ឬថ្មីជាងនេះ។
- ការជាវ Azure មួយ គម្រោង Foundry ម៉ូដែលជជែកដែលបានដាក់ឱ្យប្រើប្រាស់ និង
  toolbox មួយ។ សម្រាប់ការបង្ហាញការអនុម័ត សូមកំណត់ឧបករណ៍ toolbox មួយជា
  `require_approval=always`. សូមមើល
  [ទទួលបាន endpoint របស់ toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- កម្មវិធី [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  បានចូលដោយប្រើ `az login`ដោយមានសិទ្ធិចូលប្រើគម្រោង។

## រៀបចំ

ដំណើរការពាក្យបញ្ជាទាំងនេះពី `python` ថតនេះ៖

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

កែសម្រួល `.env` ហើយកំណត់៖

- `FOUNDRY_PROJECT_ENDPOINT`៖ endpoint គម្រោងរបស់អ្នក
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`៖ ឈ្មោះ deployment ម៉ូដែលរបស់អ្នក។
- `TOOLBOX_NAME`៖ ឈ្មោះ toolbox របស់អ្នក។ ភ្នាក់ងារប្រើ
  កំណែលំនាំដើមរបស់ toolbox។
- ជាជម្រើស `TOOLBOX_ENDPOINT`៖ កំណត់វាទៅ endpoint ដែលមានកំណែ
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) ដើម្បីកំណត់ឱ្យប្រើ
  កំណែតែមួយ។ វាមានអាទិភាពលើ `TOOLBOX_NAME`.

## ដំណើរការការសាកល្បងក្រៅបណ្ដាញ

ការសាកល្បងទាំងនេះពិនិត្យមើលច្បាប់នៃការអនុម័ត ដោយមិនប្រើ Azure៖

```bash
python -m pytest -q
```

## ដំណើរការភ្នាក់ងារ និងកម្មវិធីហៅ

1. ចាប់ផ្ដើមភ្នាក់ងារដែលបង្ហោះនៅក្នុង terminal មួយ៖

   ```bash
   python main.py
   ```

2. នៅក្នុង terminal ទីពីរ (ខណៈពេលដែលបរិស្ថាននិម្មិតដដែលកំពុងសកម្ម)សូមសួរ
   សំណួរដែលត្រូវការឧបករណ៍អនុម័តរបស់អ្នក៖

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. នៅពេលភ្នាក់ងារចង់ប្រើឧបករណ៍ដែលត្រូវការការអនុម័ត កម្មវិធីហៅនឹងបង្ហាញឈ្មោះឧបករណ៍
   និងអាគុយម៉ង់ ហើយសួរ `Approve this MCP tool call? (y/N):`។ វាយ `n`
   (ឬចុច Enter) ហើយបញ្ជាក់ថាឧបករណ៍មិនដំណើរការទេ។ ដំណើរការកម្មវិធីហៅ
   ម្ដងទៀត ហើយវាយ `y` ដើម្បីអនុញ្ញាតឱ្យវាដំណើរការ។

ប្រសិនបើអ្នកបញ្ជូនបញ្ចូលតាម pipe ទៅកម្មវិធីហៅ ឬដំណើរការវាដោយគ្មាន terminal វានឹងបដិសេធរាល់
សំណើសុំការអនុម័តដោយមិនសួរទេ។ កម្មវិធីហៅមិនដែលផ្ញើ `"store": false`,
ទេ ពីព្រោះ host ត្រូវការស្ថានភាពដែលបានរក្សាទុក ដើម្បីផ្គូផ្គងចម្លើយរបស់អ្នកទៅនឹងសំណើរបស់វា។ សូមមើល
[ការអនុម័តជាការទទួលខុសត្រូវរបស់កូដអ្នក](../README.md#approval-is-your-codes-job).

## សម្អាត

1. បញ្ឈប់ភ្នាក់ងារដោយចុច Ctrl+C លុប `.env`និង
   បិទដំណើរការ និងលុប `.venv` ប្រសិនបើអ្នកមិនត្រូវការវាទេ។
2. លុប toolbox និងធនធានផ្សេងទៀតដែលអ្នកបានបង្កើត។ សូមអនុវត្តតាម
   [ការសម្អាតនៅពេលអ្នកបញ្ចប់](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->