# ពិនិត្យមើលម៉ាស៊ីនមេរបស់សិក្ខាសាលា

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector គឺជាកម្មវិធី client ស្រេចចិត្តសម្រាប់រាយបញ្ជី និងហៅ
សមត្ថភាពរបស់ម៉ាស៊ីនមេ។ ប្រើវាជាមួយ [មន្ទីរពិសោធន៍ 2–4](../README.md#learning-path) បន្ទាប់ពី
ដំឡើងបរិស្ថាន Python របស់ម៉ូឌុល។ អ្នកត្រូវការ Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git និងសិទ្ធិចូលប្រើឃ្លាំងកូដប្រភព និង npm។
រក្សា Inspector ឱ្យដាច់ដោយឡែកពីភាពអាស្រ័យពេលដំណើរការរបស់ម៉ាស៊ីនមេ Python។
នីតិវិធីនេះប្រើកូដប្រភពផ្លូវការនៅកំណែដែលមិនអាចកែប្រែបាន
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ដាក់ស្លាកជា `2.18.0`.

ការបង្កើតពីកូដប្រភពនេះ ជៀសវាងការពឹងផ្អែកលើភាពអាចរកបាននៃកញ្ចប់ Inspector ដែលត្រូវគ្នានៅក្នុង registry។ ប្រសិនបើការពិនិត្យភាពអាស្រ័យ ឬការដំឡើងបរាជ័យ សូមដោះស្រាយបញ្ហានោះ
មុននឹងបន្ត ជាជាងជំនួសដោយ Inspector កំណែចាស់។
។

## បង្កើត CLI ផ្លូវការ

ដំណើរការពីថត Module 10 ក្នុង PowerShell។ ប្រសិនបើ checkout របស់អ្នកនៅលើ Windows
ជិតដល់កម្រិតកំណត់ប្រវែងផ្លូវអតិបរមា សូមប្រើផ្លូវ checkout ខ្លីជាងនេះ៖

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

រំពឹងថានឹងបាន `2.18.0`។ កំណែប្រភពនៅតែថេរ។ ការកំណត់ជំនួសភាពអាស្រ័យក្នុងមូលដ្ឋានដែលបានបញ្ជាក់ច្បាស់
រក្សាទុកការកំណត់កំណែកូដប្រភព cross-spawn 7.1.1 ផ្លូវការ និងមិនអាចកែប្រែបានរបស់សិក្ខាសាលា ព្រមទាំងធ្វើបច្ចុប្បន្នភាព minimatch។ ការធ្វើបច្ចុប្បន្នភាព lock ដែលមានវិសាលភាពកំណត់ចង្អៀត
កត់ត្រាភាពត្រឹមត្រូវនៃឯកសារសម្រាប់បណ្ណសាររបស់វាមុន
។ រក្សាទុក `npm ci`ឯកសារ lock ក្នុងមូលដ្ឋានដែលបានបង្កើតឡើង។ ការដំឡើងបិទស្គ្រីប lifecycle; ការបង្កើតគឺជា
ជំហានដែលត្រូវពិនិត្យយ៉ាងច្បាស់។ កុំដំណើរការ
ឬបន្ធូរការត្រួតពិនិត្យភាពត្រឹមត្រូវ `npm audit fix` ដើម្បីធ្វើឱ្យការរៀបចំដំណើរការបាន។ ប្រសិនបើការធ្វើសវនកម្មបរាជ័យ ឬមិនអាចប្រើបាន ត្រូវពិនិត្យឡើងវិញ មិនមែនអះអាងថាលទ្ធផលស្អាតទេ។ ប្រើ registry npm ដែលបានអនុម័ត ប្រសិនបើមិនអាច
ភ្ជាប់ទៅ registry ផ្លូវការបាន។
។
។

## សាកល្បងមន្ទីរពិសោធន៍ទាំងបីតាម stdio

កំណត់ `$python` ទៅជា [បរិស្ថានផ្ទៀងផ្ទាត់របស់ម៉ូឌុល](../README.md#install-and-test-the-complete-module).
ដំណើរការពី Module 10 មិនមែនពីថតឯកសារ `inspector` នេះទេ៖

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

សម័យទំនើបប្រើ `server/discover`មិនមែន `initialize`ទេ។ រំពឹងថាលទ្ធផលក្នុង browser
នឹងរួមមាន `MCP browser lesson`ហើយលទ្ធផលអាកាសធាតុនឹងបញ្ជាក់ថាជា
អាកាសធាតុសំយោគសម្រាប់ Seattle។ Inspector ធ្វើឱ្យលទ្ធផល CLI មានទម្រង់ស្តង់ដារ ហើយអាចលុបចោលស្រោមទិន្នន័យតាមខ្សែរបស់
`resultType: "complete"`; ការធ្វើតេស្ត real-SDK ផ្ទៀងផ្ទាត់វាលដើមនោះ។ ឧទាហរណ៍
Git/របស់កម្មវិធីកែសម្រួល
មានចេតនារាយតែឧបករណ៍ ដោយមិនអនុញ្ញាតឱ្យមានផលប៉ះពាល់ទេ។ ការធ្វើតេស្ត
[ដែលដាច់ដោយឡែក](../lab4/code/github_mcp_server/README.md#debug-and-test)
សាកល្បងការក្លូនជាក់ស្តែងនៃ fixture បណ្ដោះអាសន្ន និងចាប់យកការបើកដំណើរការកម្មវិធីកែសម្រួល។

## សាកល្បង Streamable HTTP

ចាប់ផ្ដើមម៉ាស៊ីនមេមួយក្នុងពេលតែមួយ ដោយប្រើ `http` ពាក្យបញ្ជាដែលបានចងក្រងជាឯកសារ។ នៅក្នុង terminal មួយទៀត
ត្រឡប់ទៅ Module 10 ហើយកំណត់ `$inspector` និង `$modern` ម្ដងទៀត បន្ទាប់មក
ដំណើរការ៖

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ធ្វើម្ដងទៀតសម្រាប់ម៉ាស៊ីនមេ browser, weather និង/កម្មវិធីកែសម្រួល Git។ បញ្ឈប់ listener នីមួយៗ
មុនពេលប្រើច្រករបស់វាឡើងវិញ។ ពិនិត្យ header នៃការបញ្ជូន និងទិន្នន័យមេតានៅក្នុង
[ការធ្វើតេស្ត HTTP real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); ការឆ្លើយតប HTTP 200 ដោយខ្លួនវា
មិនបញ្ជាក់ថាអនុលោមតាមពិធីការទេ។

## ចំណុចប្រទាក់គេហទំព័រ និងការបំបាត់កំហុសដោយមើលឃើញ (ស្រេចចិត្ត)

ការបង្កើត CLI តែប៉ុណ្ណោះខាងលើ មិនរួមបញ្ចូលចំណុចប្រទាក់គេហទំព័រ ឬកម្មវិធីបើកដំណើរការទេ។ ដើម្បីបង្កើតវា
ពីកូដប្រភពដែលបានផ្ទៀងផ្ទាត់ដដែល សូមដំឡើងគម្រោងរងរបស់វា ហើយដំណើរការ
ស្គ្រីបបង្កើតរបស់គម្រោងដើម៖

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

បើក URL ក្នុងមូលដ្ឋានពេញលេញដែល Inspector បង្ហាញ រួមទាំង token ប្រសិនបើមាន។ រក្សា
token និង proxy ជាឯកជន ហើយភ្ជាប់ទៅ endpoint រង្វិលត្រឡប់ក្នុងមូលដ្ឋាន
រាយបញ្ជីសមត្ថភាព ហើយហៅឧបករណ៍ fixture។ កុំបិទការផ្ទៀងផ្ទាត់អត្តសញ្ញាណរបស់
Inspector ឬបង្ហាញ proxy ជាសាធារណៈ។

ការកំណត់ជំនួសរបស់ web ដាច់ដោយឡែកពីការកំណត់ជំនួសនៅថត root ព្រោះ npm ចាត់ទុក
ថតនោះជាគម្រោងផ្សេងមួយ។ ប្រសិនបើចំណុចប្រទាក់ស្រេចចិត្តមិនអាចប្រើបាន
សូមប្រើពាក្យបញ្ជា CLI ខាងលើ។ បញ្ឈប់កម្មវិធីបើកដំណើរការ និងម៉ាស៊ីនមេនៅពេលបញ្ចប់។

## ការដោះស្រាយបញ្ហា

- ប្រសិនបើកំណែកូដប្រភពខុស សូមបញ្ឈប់ ហើយពិនិត្យ tag និងប្រភពបណ្តាញ។
- ប្រសិនបើការដំឡើង ឬការធ្វើសវនកម្មបរាជ័យ សូមពិនិត្យភាពអាស្រ័យ ឬកំហុស registry
  ដែលបានរាយការណ៍; កុំរំលងការត្រួតពិនិត្យ។
- ប្រសិនបើ client មិនអាចភ្ជាប់តាម HTTP បាន សូមផ្ទៀងផ្ទាត់ថាម៉ាស៊ីនមេកំពុងដំណើរការនៅ
  URL ដែលបានបង្ហាញ ហើយគ្មានដំណើរការផ្សេងកំពុងប្រើច្រកនោះទេ។

ត្រឡប់ទៅ [មន្ទីរពិសោធន៍ 2](../lab2/README.md), [មន្ទីរពិសោធន៍ 3](../lab3/README.md)ឬ
[មន្ទីរពិសោធន៍ 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->