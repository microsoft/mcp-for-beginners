# ឧទាហរណ៍ភ្នាក់ងារកម្មវិធីរុករក

ប្រើ CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, និង debugpy ជាជម្រើស **1.8.22**.
មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ម៉ាស៊ីនមេនេះរុំ Playwright ដោយផ្ទាល់ ជំនួសឱ្យការចាប់ផ្តើម
ម៉ាស៊ីនមេ MCP ខាងក្រៅដែលមិនបានកំណត់កំណែ។

នេះជាគម្រោងដៃគូដែលអាចដំណើរការបានជាមួយ [មន្ទីរពិសោធន៍ 2](../README.md)។ វាចាប់ផ្តើម
ម៉ាស៊ីនមេ MCP សម្រាប់ទំព័រដែលបានបញ្ចូលមកជាមួយ និងកម្មវិធី client ដែលហៅឧបករណ៍តែមួយគត់របស់វា ដែលអនុញ្ញាតតែការអានប៉ុណ្ណោះ។
ដំឡើង Python 3.13.17 មុនពេលដំណើរការពាក្យបញ្ជាខាងក្រោម។

## ដំឡើង និងដំណើរការ

ពីថតនេះក្នុង PowerShell៖

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ការកំណត់លំនាំដើមដែលមិនត្រូវការព័ត៌មានសម្ងាត់ប្រើ stdio។ វាស្វែងរកម៉ាស៊ីនមេយ៉ាងច្បាស់លាស់
បង្ហាញពិធីការ `2026-07-28`ហើយត្រឡប់សេចក្តីសង្ខេបទំព័រដែលមានចំណងជើង
`MCP browser lesson` និងចំណងជើងរងបី។ Chromium ចូលទៅកាន់
`https://lesson.invalid/`ប៉ុន្តែ Playwright បំពេញសំណើនោះពី
`lesson.html`; សំណើបណ្តាញផ្សេងទៀតទាំងអស់ត្រូវបានបោះបង់។

សម្រាប់ uv កំណត់ `UV_PROJECT_ENVIRONMENT` ទៅកាន់ផ្លូវខ្លីដែលបែងចែកជាពិសេស
`$env:TEMP\mcp10-browser-uv` មុនពេលធ្វើសមកាលកម្ម។ ដំណើរការពាក្យបញ្ជាទាំងនេះ៖

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

សូមមើល
[កំណត់ចំណាំអំពីការរៀបចំ និងវេទិការបស់ម៉ូឌុល](../../README.md#install-and-test-the-complete-module).

## ប្រើ Streamable HTTP

ក្នុង terminal មួយ សូមត្រឡប់ទៅថតឧទាហរណ៍នេះ ហើយកំណត់ `$python` ទៅកាន់
interpreter សម្រាប់ environment ដែលអ្នកបានបង្កើត។ សម្រាប់ pip៖

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

សម្រាប់ uv កំណត់ environment របស់គម្រោងទៅផ្លូវដូចគ្នាដែលអ្នកបានប្រើសម្រាប់ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ចាប់ផ្តើមម៉ាស៊ីនមេ៖

```powershell
& $python .\browser_server.py http
```

ក្នុង terminal ទីពីរ សូមត្រឡប់ទៅថតឧទាហរណ៍នេះ ហើយកំណត់ `$python` ទៅកាន់
interpreter សម្រាប់ environment ដែលអ្នកបានបង្កើត។ សម្រាប់ pip៖

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

សម្រាប់ uv កំណត់ environment របស់គម្រោងទៅផ្លូវដូចគ្នាដែលអ្នកបានប្រើសម្រាប់ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

បន្ទាប់មកចាប់ផ្តើម client ដោយប្រើ environment ណាមួយ៖

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ផ្លាស់ប្តូរ listener និង Host/allowlist របស់ Origin ជាមួយគ្នា។ ធ្វើបច្ចុប្បន្នភាព
URL របស់ client ផងដែរ។ ម៉ាស៊ីនមេចងភ្ជាប់តែទៅ loopback ប៉ុណ្ណោះ; កុំបង្ហាញម៉ាស៊ីនមេបង្រៀននេះដែលគ្មានការផ្ទៀងផ្ទាត់ជាសាធារណៈ។
បញ្ឈប់វាដោយចុច Ctrl+C នៅពេលបញ្ចប់។

## ការសន្និដ្ឋានដោយ Microsoft Foundry ជាជម្រើស

ប្រើ deployment ដែលមានស្រាប់ និងអាចប្រើឧបករណ៍បាន។ Endpoint ត្រូវតែជា HTTPS
URL មូលដ្ឋានរបស់ resource មិនមែនជា URL របស់ project ឬ URL ដែលបញ្ចប់ដោយ `/openai/v1/`.
កំណត់ព័ត៌មានសម្ងាត់ក្នុង terminal របស់អ្នក ឬកម្មវិធីគ្រប់គ្រងសម្ងាត់ដែលបានអនុម័ត មិនមែនក្នុងកូដប្រភពទេ
។ ឧទាហរណ៍៖

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

នេះជាការបើកប្រើការសន្និដ្ឋានដែលមានការគិតថ្លៃ។ client ហៅ
[API v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
ដោយប្រើឈ្មោះ deployment របស់អ្នក ការហៅអសមកាល គ្មានការសាកល្បងការសន្និដ្ឋានឡើងវិញដោយស្វ័យប្រវត្តិ
និងរង្វិលជុំឧបករណ៍ដែលមានដែនកំណត់។ វាមិនប្រើ MCP Sampling ឬ endpoint GitHub Models ដែលលែងប្រើទៀតទេ
។ រាយការណ៍កំហុសរបស់អ្នកផ្តល់សេវា ជំនួសឱ្យការជំនួសព័ត៌មានសម្ងាត់ដែលបាត់
ឬ deployment ដែលមិនមាន ដោយប្រើម៉ូដែលដែលបានសរសេរកូដរឹងទុក។

## ពិនិត្យ បំបាត់កំហុស និងសាកល្បង

ប្រើ [សេចក្តីណែនាំ Inspector ដែលបានចែករំលែក](../../inspector/README.md) ជាមួយ
`browser_server.py stdio` ឬ endpoint HTTP។ ហៅ `inspect_lesson_page`
ជាមួយ `{}`។ ប្រសិនបើខ្វះ Chromium នោះឧបករណ៍នឹងបង្ហាញកំហុស៖ ដំណើរការពាក្យបញ្ជាដំឡើង browser
ជំនួសឱ្យការសន្មតថា browser របស់ប្រព័ន្ធអាចប្រើបាន។

សម្រាប់ breakpoint របស់ Python សូមជ្រើស environment និម្មិតនេះក្នុង VS Code ហើយ
បើកដំណើរការស្គ្រីបតាមរយៈ Python Debugger ឬដំណើរការ៖

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

ភ្ជាប់ debugger ទៅកាន់ port 5678 ហើយភ្ជាប់ client ដោយឡែក។
មិនមាន profile បំបាត់កំហុស Toolkit ដែលបានកំណត់ជាមុនរួមមកជាមួយទេ។

សម្រាប់ការសាកល្បងទាំងអស់ សូមបង្កើត [environment សម្រាប់ផ្ទៀងផ្ទាត់នៅថត root របស់ម៉ូឌុល](../../README.md#install-and-test-the-complete-module),
បន្ទាប់មកដំណើរការពីថតម៉ូឌុល៖

```powershell
& $python -m pytest -q tests
```

វាគ្របដណ្តប់លើការប្រតិបត្តិ browser ពិតប្រាកដ, stdio ទំនើប/ការស្វែងរក HTTP និង wire
metadata សារ tool របស់អ្នកផ្តល់សេវាដែលមានប្រភេទច្បាស់លាស់ និងការហៅរបស់អ្នកផ្តល់សេវាដែលមិនត្រឹមត្រូវ។ ការសន្និដ្ឋាន Foundry ផ្ទាល់ និង host ដែលមើលឃើញ
ត្រូវការការផ្ទៀងផ្ទាត់អន្តរកម្មដាច់ដោយឡែក។

## ការដោះស្រាយបញ្ហា

- ប្រសិនបើឧបករណ៍ browser រាយការណ៍ថាខ្វះ Chromium សូមដំណើរការ
  `& $python -m playwright install chromium` ក្នុង environment ដូចគ្នា។
- ប្រសិនបើ HTTP ភ្ជាប់មិនបាន សូមចាប់ផ្តើមម៉ាស៊ីនមេជាមុន ពិនិត្យ URL និង port
  ហើយបញ្ឈប់ម៉ាស៊ីនមេផ្សេងទៀតដែលកំពុងប្រើ port នោះ។
- ប្រសិនបើ `server/discover` អស់ពេលរង់ចាំ សូមពិនិត្យកំណែ Python ដែលបានជ្រើសរើស និង
  environment ហើយពិនិត្យរកកំហុសរបស់ម៉ាស៊ីនមេ។ ការអស់ពេលរង់ចាំមានន័យថាការស្វែងរកមិនបាន
  បញ្ចប់ទេ; កុំចាត់ទុកវាជាការដំណើរការដោយជោគជ័យ ឬប្រើពិធីការចាស់ជាងនេះដោយស្ងាត់ៗ។ ប្រសិនបើ
  stdio នៅតែមិនអាចប្រើបាន សូមសាកល្បង
  [ជំហាន Streamable HTTP ក្នុងមូលដ្ឋាន](#use-streamable-http) ជំនួសវិញ។
- ប្រសិនបើ `--model` រាយការណ៍ថាបាត់អថេរ environment សូមកំណត់តម្លៃទាំងបី
  `AZURE_OPENAI_...` ដែលបានរៀបរាប់ខាងលើ។ ពិនិត្យសិទ្ធិចូលប្រើ deployment និង
  ព័ត៌មានលម្អិតអំពីកំហុសរបស់អ្នកផ្តល់សេវា ជាជាងដាក់ព័ត៌មានសម្ងាត់ក្នុងឯកសារកូដប្រភព។

ត្រឡប់ទៅកាន់ [មន្ទីរពិសោធន៍ 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->