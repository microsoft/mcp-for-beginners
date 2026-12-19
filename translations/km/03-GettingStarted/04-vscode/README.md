# ការប្រើប្រាស់ម៉ាស៊ីនមេពី GitHub Copilot Agent mode

មេរៀននេះគោលដៅលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្តើម។ **ការប៉ាន់ប្រមាណរយៈពេល:** ៤៥–៩០ នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំ។
**តម្រូវការជាមុន:** [ការបង្កើត client](../02-client/README.md), MCP ក្នុងមូលដ្ឋាន
server, Visual Studio Code និងផ្នែកបន្ថែម GitHub Copilot។
លំហាត់នេះប្រើ Node.js 26.14.0 LTS និងក្លូនឃ្លាំងកូដទាំងមូល។

**ដំណើរមេរៀន:** [មុននេះ៖ Client ជាមួយ LLM](../03-llm-client/README.md) |
[បន្ទាប់៖ stdio transport](../05-stdio-server/README.md).

Visual Studio Code ជាមួយ GitHub Copilot គឺជា MCP host។ Host បង្កើត
MCP client មួយសម្រាប់ server នីមួយៗ ដែលធ្វើឱ្យ tools របស់ server នោះអាចប្រើបានក្នុង
កម្មវិធីកែសម្រួលរបស់អ្នក។ ឧទាហរណ៍ GitHub MCP server អាចឱ្យអ្នកធ្វើការជាមួយ GitHub តាមរយៈ
prompt ជំនួសឱ្យការវាយពាក្យបញ្ជាទាំងអស់នៅក្នុង terminal។

## ទិដ្ឋភាពទូទៅ

មេរៀននេះរៀបរាប់អំពីរបៀបភ្ជាប់ MCP server ទៅកាន់ Copilot session ក្នុង
Visual Studio Code។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ប្រើ MCP Server តាមរយៈ Visual Studio Code។
- ដំណើរការសមត្ថភាពដូចជា tools តាមរយៈ GitHub Copilot។
- កំណត់រចនាសម្ព័ន្ធ Visual Studio Code ដើម្បីស្វែងរក និងគ្រប់គ្រង MCP Server របស់អ្នក។

## ការប្រើប្រាស់

ប្រើចំណុចប្រទាក់ VS Code ដើម្បីបន្ថែម server ទៅ Copilot session។ ពិនិត្យមើល
ពាក្យបញ្ជា និងសិទ្ធិអនុញ្ញាតរបស់ server មុនពេលចាប់ផ្ដើមវា។

### ឧទាហរណ៍ចំណុចប្រទាក់ពីមុន

រូបថតអេក្រង់ទាំងនេះបង្ហាញចំណុចប្រទាក់ពីមុន។ សូមអនុវត្តតាមជំហានបច្ចុប្បន្ន
ខាងក្រោមសម្រាប់ Copilot sessions។

![ម៉ឺនុយ chat mode ពីមុនដែលបានជ្រើសរើស Agent។](../../../../translated_images/km/chat-mode-agent.729a22473f822216.webp)
![ឧបករណ៍ជ្រើសរើសពីមុនដែលរាយបញ្ជី tools របស់ fetch និង memory server។](../../../../translated_images/km/agent-mode-select-tools.522c7ba5df0848f8.webp)
![បញ្ជី server ពីមុនដែលបង្ហាញ fetch និង memory server ដែលបានបញ្ឈប់។](../../../../translated_images/km/mcp-list-servers.fce89eefe3f30032.webp)

ចូរពិភាក្សាបន្ថែមអំពីរបៀបប្រើចំណុចប្រទាក់ក្រាហ្វិកក្នុងផ្នែកបន្ទាប់។

## វិធីសាស្រ្ត

នេះជាវិធីសាស្រ្តកម្រិតខ្ពស់ដែលយើងត្រូវអនុវត្ត៖

- កំណត់រចនាសម្ព័ន្ធឯកសារមួយដើម្បីស្វែងរក MCP Server របស់យើង។
- ចាប់ផ្ដើម/ភ្ជាប់ទៅ server នោះ ដើម្បីឱ្យវារាយបញ្ជីសមត្ថភាពរបស់វា។
- ប្រើសមត្ថភាពទាំងនោះតាមរយៈចំណុចប្រទាក់ GitHub Copilot Chat។

ល្អណាស់ ឥឡូវយើងយល់ពីលំហូរហើយ តោះសាកល្បងប្រើ MCP Server តាមរយៈ Visual Studio Code ជាមួយលំហាត់មួយ។

## លំហាត់៖ ការប្រើប្រាស់ server

ក្នុងលំហាត់នេះ យើងនឹងកំណត់រចនាសម្ព័ន្ធ Visual Studio Code ដើម្បីស្វែងរក MCP server របស់អ្នក ដូច្នេះវាអាចប្រើបានពីចំណុចប្រទាក់ GitHub Copilot Chat។

### -1- បង្កើត server

ឧទាហរណ៍នេះសន្មតថាអ្នកបានបើកឃ្លាំងកូដនេះនៅក្នុង VS Code ហើយវាចាប់ផ្ដើម
[TypeScript first server](../01-first-server/solution/typescript/README.md).
សូមបង្កើត server នោះជាមុន នៅក្នុងថតគម្រោងផ្ទាល់ខ្លួនរបស់វា៖

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- បន្ថែម server ទៅ Copilot

1. ក្នុងសម័យ chat របស់ VS Code សូមជ្រើសរើស **Copilot** ជាគោលដៅ session។
1. បើក Command Palette ហើយដំណើរការ **MCP: Add Server**, បន្ទាប់មកជ្រើសរើស **Command
   (stdio)**.
1. បញ្ចូល `node` បន្ទាប់មកបញ្ចូលផ្លូវដាច់ខាតទៅកាន់ឯកសារដែលបានបង្កើត
   `01-first-server/solution/typescript/build/index.js` ក្នុង checkout របស់អ្នក។
   ដាក់ផ្លូវក្នុងសញ្ញាដកស្រង់ ប្រសិនបើវាមានដកឃ្លា។
1. ដាក់ឈ្មោះ server `hello-mcp`ហើយជ្រើសរើស **Global** > **Copilot Global**.
   ពិនិត្យប្រអប់ស្នើសុំទុកចិត្ត server មុនពេលយល់ព្រម។

ការដំឡើងតាមការណែនាំប្រើការកំណត់រចនាសម្ព័ន្ធដើមរបស់ Copilot។ ទម្រង់ចាស់
`.vscode/mcp.json` `servers` ត្រូវបានគ្រប់គ្រងដោយកម្មវិធីកែសម្រួល ហើយជារបស់
Local harness ដែលលែងប្រើហើយ។ ធាតុដែលមានស្រាប់ និងមានលក្ខណៈសម្បត្តិគ្រប់គ្រាន់អាចត្រូវបានបញ្ជូនបន្ត ប៉ុន្តែ
មិនគួរប្រើជាលំនាំដើមសម្រាប់ការដំឡើង Copilot ថ្មីទេ។ សូមមើល
[ឯកសារយោងការកំណត់រចនាសម្ព័ន្ធ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
សម្រាប់ការចែករំលែកក្នុង workspace និងភាពឆបគ្នា។

### -3- ដំណើរការ tool

1. ស្នើឱ្យ Copilot ប្រើ `hello-mcp` addition tool ដើម្បីបូក ២២ និង ១។
1. ពិនិត្យ និងអនុម័តការហៅ tool ប្រសិនបើមានការស្នើសុំ។ ពិនិត្យព័ត៌មានលម្អិតនៃការហៅ tool
   ដើម្បីបញ្ជាក់ថាវាបានប្រើ `add` tool ហើយបានត្រឡប់លទ្ធផល ២៣។

ប្រសិនបើ server មិនចាប់ផ្ដើម សូមពិនិត្យផ្លូវដាច់ខាត និងបញ្ជាក់ថា `node` ស្ថិតនៅលើ
PATH របស់អ្នក ហើយពិនិត្យលទ្ធផលរបស់ server តាមរយៈ **MCP: List Servers**. សម្រាប់
ជំនួយបន្ថែម សូមមើល [ការដោះស្រាយបញ្ហា MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## កិច្ចការអនុវត្ត

បន្ថែម server ទៅ Copilot ហៅ `add` tool របស់វា ហើយពិនិត្យលទ្ធផល។
បន្ទាប់មកបិទ server នៅពេលអ្នកលែងត្រូវការវា។

## ដំណោះស្រាយ

[ដំណោះស្រាយ](./solution/README.md)

## ចំណុចសំខាន់ៗ

ចំណុចសំខាន់ៗពីជំពូកនេះមានដូចខាងក្រោម៖

- Visual Studio Code ជាមួយ GitHub Copilot គឺជា host ដែលបង្កើត client សម្រាប់
  MCP server នីមួយៗដែលវាភ្ជាប់ទៅ។
- ចំណុចប្រទាក់ GitHub Copilot Chat គឺជាមធ្យោបាយដែលអ្នកធ្វើអន្តរកម្មជាមួយ server។
- ការកំណត់រចនាសម្ព័ន្ធដើមរបស់ Copilot ខុសពីទម្រង់ចាស់ដែលកម្មវិធីកែសម្រួលគ្រប់គ្រង។
  កុំដាក់ API keys នៅក្នុងឯកសារកំណត់រចនាសម្ព័ន្ធដែលចែករំលែក។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីត្រូវពិនិត្យការហៅ tool ព្រមទាំងចម្លើយក្នុង chat? ព័ត៌មានលម្អិតនៃការហៅ tool
បង្ហាញថា MCP tool មួយណាត្រូវបានហៅ និងវាបានត្រឡប់លទ្ធផលអ្វី។

## ឧទាហរណ៍

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## ធនធានបន្ថែម

- [ឯកសារ Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## បន្ទាប់ទៅណា

- បន្ទាប់៖ [ការបង្កើត stdio Server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->