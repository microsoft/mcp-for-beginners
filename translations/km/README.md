# ពិធីការបរិបទម៉ូដែល (MCP) សម្រាប់អ្នកចាប់ផ្តើមដំបូង

![MCP-for-beginners](../../translated_images/km/mcp-beginners.2ce2b317996369ff.webp) 

[![អ្នករួមចំណែក GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![បញ្ហា GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![សំណើទាញយក GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![សូមស្វាគមន៍សំណើ PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![បញ្ជីកំពូល MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![អ្នកតាមដាន GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![សាខា GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![ផ្កាយ GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord របស់ Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

កម្មវិធីសិក្សាប្រភពបើកចំហនេះណែនាំអំពីមូលដ្ឋានគ្រឹះនៃពិធីការបរិបទម៉ូដែល (MCP) តាមរយៈឧទាហរណ៍ពហុភាសាក្នុងពិភពជាក់ស្តែង ដោយប្រើ .NET (C#), Java, TypeScript, JavaScript, Rust និង Python។ វាត្រូវបានរៀបចំឡើងសម្រាប់អ្នកអភិវឌ្ឍន៍ ហើយផ្តោតលើបច្ចេកទេសជាក់ស្តែងសម្រាប់បង្កើតលំហូរការងារ AI ដែលមានលក្ខណៈម៉ូឌុល អាចពង្រីកបាន និងមានសុវត្ថិភាព ចាប់ពីម៉ាស៊ីនមេដំបូងរបស់អ្នកដែលផ្អែកលើសំណើ រហូតដល់ការស្វែងរក ការផ្ដល់សិទ្ធិ ការធ្វើតេស្ត ការដាក់ឱ្យប្រើប្រាស់ ការបញ្ជូន និងការពង្រីកទំហំ។

## អ្វីដែលអ្នកនឹងរៀន

- ពន្យល់អំពី MCP hosts, clients, servers និងសមត្ថភាពរបស់ពួកវា។
- ពន្យល់ពីរបៀបដំណើរការម៉ូដែល MCP ដែលគ្មានស្ថានភាព និងផ្អែកលើសំណើ៖ មិនចាំបាច់រៀបចំ session ទេ ហើយ servers ពិពណ៌នាអំពីខ្លួនឯងដោយប្រើ `server/discover`, ហើយសំណើនីមួយៗមានទិន្នន័យមេតាផ្ទាល់ខ្លួន។
- បង្កើត និងធ្វើតេស្ត MCP server ហើយភ្ជាប់ client មួយ។
- អនុវត្តការអនុវត្តសុវត្ថិភាពសម្រាប់កម្មវិធី MCP។
- ប្រើ MCP ក្នុងគម្រោងជាក់ស្តែង និងស្វែងយល់ពីលំនាំកម្រិតខ្ពស់។

## ចាប់ផ្ដើមរហ័ស

អ្នកត្រូវការចំណេះដឹងសរសេរកម្មវិធីមូលដ្ឋាន [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)និង [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)ដែលរួមមាន npm។

1. ក្លូនឃ្លាំងកូដ ហើយបើកវានៅក្នុង VS Code៖

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   ដើម្បីទាញយកដោយមិនយកការបកប្រែ សូមប្រើការណែនាំ sparse-checkout នៅក្នុង [ការគាំទ្រពហុភាសា](#multi-language-support).
2. ដំឡើង និងបង្កើត [ឧទាហរណ៍ TypeScript first-server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. ដំណើរការ `npm run inspector` ដូចដែលបានពិពណ៌នានៅក្នុងឧទាហរណ៍។ ប្រើការចេញផ្សាយ Inspector 2.18.0 ដែលបានជួសជុល ជ្រើសរើសពិធីការទំនើប ភ្ជាប់ ហើយហៅ `add` ដោយប្រើ `1` និង `2`; លទ្ធផលគួរតែជា `3`. សៀវភៅណែនាំ [Inspector](./03-GettingStarted/13-mcp-inspector/README.md) ពន្យល់អំពីឧបករណ៍នេះ និងសេចក្តីជូនដំណឹងសុវត្ថិភាព 2.17.0។

   ប្រសិនបើកញ្ចប់ Inspector មិនមានពី registry របស់អ្នកទេ សូមអនុវត្តតាម [ការណែនាំបង្កើតពីប្រភពកូដ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), បន្ទាប់មកដំណើរការពាក្យបញ្ជានេះពីថតឧទាហរណ៍ ដោយជំនួស `<inspector-cli-path>` ដោយផ្លូវទៅកាន់ CLI ដែលបានបង្កើត៖

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. បន្តទៅ [មេរៀន first-server](./03-GettingStarted/01-first-server/README.md) និង [ដំណើរនៃការរៀន](#your-learning-journey). ដើម្បីប្រើភាសាផ្សេង សូមជ្រើសរើស [ឧទាហរណ៍ calculator](#basic-mcp-calculator-samples), ដូចជា [Python calculator](./03-GettingStarted/samples/python/README.md).

## កំណែ MCP

កម្មវិធីសិក្សានេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). កំណែពិធីការ MCP ប្រើកាលបរិច្ឆេទ; សូមមើល [ការកំណត់លេខកំណែលក្ខណៈបច្ចេកទេស](https://modelcontextprotocol.io/specification/versioning) និង [អ្វីដែលបានផ្លាស់ប្តូរនៅក្នុង MCP](./01-CoreConcepts/mcp-2026-07-28.md) សម្រាប់ព័ត៌មានលម្អិត។

កំណែ `2026-07-28` លុបចេញនូវ `initialize` handshake និង `Mcp-Session-Id` protocol session។ អ្នកមិនចាំបាច់បើក session មុនពេលហៅឧបករណ៍ទេ៖ សំណើនីមួយៗរួមមានកំណែពិធីការ និងសមត្ថភាពរបស់ client ហើយ client អាចហៅ `server/discover` ជាមុន ដើម្បីស្វែងយល់ថា server គាំទ្រអ្វីខ្លះ។ កម្មវិធីនៅតែអាចរក្សាស្ថានភាពផ្ទាល់ខ្លួនបាន; MCP គ្រាន់តែមិនតម្រូវឱ្យពិធីការផ្ទុកវាប៉ុណ្ណោះ។ មេរៀនដែលចេតនារក្សាឥរិយាបថចាស់ នឹងដាក់ស្លាកថាជាកេរ្តិ៍ដំណែល។

## ស្ថានភាពបច្ចុប្បន្ន

គិតត្រឹមថ្ងៃទី 4 ខែធ្នូ ឆ្នាំ 2026 មេរៀន និងឧទាហរណ៍ផ្លូវការនៅក្នុងម៉ូឌុល 00-12 គាំទ្រ MCP `2026-07-28`. ម៉ាស៊ីនមេ hosts និងអ្នកផ្តល់សេវាខាងក្រៅដែលមានរៀបរាប់ក្នុងមេរៀន អាចគាំទ្រកំណែផ្សេងទៀត។

- **ការត្រួតពិនិត្យស្វ័យប្រវត្តិ:** និយមន័យនៃ [លំហូរការងារផ្ទៀងផ្ទាត់ឧទាហរណ៍](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([នៃ](../../.github/workflows/samples-ci.yml)) បានឆ្លងកាត់ការងារចំនួន 60 នៅលើ `main` នៅ commit `7977ad14`; ការងារតាមលក្ខខណ្ឌមួយត្រូវបានរំលង។ វារួមមាន Rust, Java, JavaScript និង TypeScript, .NET និង Python។ ការងារខ្លះជាសំណុំតេស្តរួមដែលគ្របដណ្ដប់លើឧទាហរណ៍ជាច្រើន។ ការផ្លាស់ប្តូរបន្ទាប់ៗត្រូវបានផ្ទៀងផ្ទាត់នៅក្នុងសំណើទាញយកផ្ទាល់ខ្លួន។
- **អ្វីដែលការត្រួតពិនិត្យមិនបញ្ជាក់:** វាដំណើរការបង្កើត និងតេស្តដោយគ្មានអ៊ីនធឺណិត។ វាមិនដំណើរការរាល់កូដឧទាហរណ៍ក្នុងមេរៀនទេ ហើយក៏មិនសាកល្បងអ្នកផ្តល់សេវាម៉ូដែល ឬ cloud ផ្ទាល់ ដំណើរការចូលគណនី ឬឧបករណ៍ក្រាហ្វិកដែរ។ សូមពិនិត្យមើលលក្ខខណ្ឌតម្រូវរបស់មេរៀននីមួយៗ ដើម្បីដឹងពីជំហានដែលត្រូវការគណនី ឬធនធានផ្ទាល់ខ្លួន។
- **ព័ត៌មានលម្អិត និងប្រវត្តិ:** ឯកសារ [កំណត់ហេតុការផ្លាស់ប្តូរ](./changelog.md) រាយបញ្ជីការផ្លាស់ប្តូរកម្មវិធីសិក្សាតាមកាលបរិច្ឆេទ។ [របាយការណ៍ដោះស្រាយបញ្ហា](./REMEDIATION_REPORT.md) កត់ត្រាវិសាលភាពនៃការផ្ទៀងផ្ទាត់ និងចំណុចខ្វះខាតដែលនៅសល់ ហើយ [របាយការណ៍សវនកម្ម](./AUDIT_REPORT.md) គឺជាមូលដ្ឋានប្រវត្តិសាស្ត្រនៅថ្ងៃទី 2 ខែធ្នូ។
- **ការបកប្រែ:** មានតែឯកសារភាសាអង់គ្លេសទេដែលត្រូវបានធ្វើបច្ចុប្បន្នភាពដោយដៃ។ ច្បាប់ចម្លងដែលបានបកប្រែត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ ហើយអាចមិនទាន់មានការផ្លាស់ប្តូរភាសាអង់គ្លេសថ្មីៗ។

## ដំណើរនៃការរៀនរបស់អ្នក

អនុវត្តតាមដំណាក់កាលទាំងនេះតាមលំដាប់ ឬប្រើតារាងកម្មវិធីសិក្សាដើម្បីជ្រើសរើសប្រធានបទ។

1. **ស្វែងយល់:** ចាប់ផ្ដើមជាមួយ [សេចក្តីផ្ដើម](./00-Introduction/README.md) និង [គោលគំនិតស្នូល](./01-CoreConcepts/README.md).
2. **បង្កើត:** បង្កើត [server ដំបូង](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md)និង [LLM client](./03-GettingStarted/03-llm-client/README.md). បន្ទាប់មកស្វែងយល់ពី [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)និង [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). ជាជម្រើស សាកល្បង [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) និង [MCP hosts ផ្សេងទៀត](./03-GettingStarted/12-mcp-hosts/README.md).
3. **ធ្វើឱ្យមានសុវត្ថិភាព:** សិក្សា [សុវត្ថិភាព](./02-Security/README.md), [ការផ្ទៀងផ្ទាត់សាមញ្ញ](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)និង [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **អនុវត្ត:** ស្វែងយល់អំពី [ការធ្វើតេស្ត](./03-GettingStarted/08-testing/README.md), [ការដាក់ឱ្យប្រើប្រាស់](./03-GettingStarted/09-deployment/README.md), [ការអនុវត្តជាក់ស្តែង](./04-PracticalImplementation/README.md), [ការអនុវត្តល្អបំផុត](./08-BestPractices/README.md)និង [ករណីសិក្សា](./09-CaseStudy/README.md).
5. **ស្វែងយល់បន្ថែម:** ជ្រើសរើសពី [ប្រធានបទកម្រិតខ្ពស់](./05-AdvancedTopics/README.md), [ការរួមចំណែកពីសហគមន៍](./06-CommunityContributions/README.md), [មេរៀនសាកល្បងប្រើដំបូង](./07-LessonsfromEarlyAdoption/README.md), [សិក្ខាសាលា](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [មន្ទីរពិសោធន៍មូលដ្ឋានទិន្នន័យ](./11-MCPServerHandsOnLabs/README.md)និង [ឧបករណ៍](./12-tooling/README.md). ជាជម្រើស ស្វែងយល់អំពី [ការប្រើប្រាស់ server កម្រិតខ្ពស់](./03-GettingStarted/10-advanced/README.md), [ការស្នើសុំ MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)និង [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## កម្មវិធីសិក្សាពេញលេញ

រយៈពេលគឺជាការប៉ាន់ស្មានសម្រាប់គ្រោងផែនការ មិនមែនជារយៈពេលដែលបានវាស់វែងទេ ហើយមិនរាប់បញ្ចូលការរៀបចំ ការទាញយក និងការផ្ដល់ធនធាន cloud ឡើយ។ លេខរៀងមានសម្រាប់ការរុករក មិនមែនជាមេរៀនដែលត្រូវចំណាយពេលបន្ថែមទេ។ **អ្នកចាប់ផ្ដើមដំបូង** សន្មតថាមិនធ្លាប់ប្រើ MCP; **កម្រិតមធ្យម** សន្មតថាអ្នកអាចបង្កើតឧបករណ៍ក្នុងមូលដ្ឋានបាន; **កម្រិតខ្ពស់** សន្មតថាអ្នកអាចធានាសុវត្ថិភាព និងធ្វើតេស្តឧបករណ៍មួយបាន។ មេរៀនដែលភ្ជាប់នីមួយៗមានលក្ខខណ្ឌតម្រូវរៀងៗខ្លួន។

| ម៉ូឌុល | ប្រធានបទ | ការពិពណ៌នា | តំណ | កម្រិត | រយៈពេលប៉ាន់ស្មាន |
|--------|-------|-------------|------|-------|----------------|
| 00 | សេចក្តីផ្ដើមអំពី MCP | ទិដ្ឋភាពទូទៅអំពីពិធីការបរិបទម៉ូដែល និងសារៈសំខាន់របស់វាក្នុងបំពង់ AI | [អានបន្ថែម](./00-Introduction/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 20–40 នាទី |
| 0.1 | សទ្ទានុក្រម MCP | និយមន័យជាភាសាសាមញ្ញអំពី hosts, clients, servers, ការស្វែងរក ការផ្ដល់សិទ្ធិ និងពាក្យសំខាន់ៗផ្សេងទៀត | [សទ្ទានុក្រម](./00-Introduction/glossary.md) | អ្នកចាប់ផ្ដើមដំបូង | ឯកសារយោង |
| 01 | ការពន្យល់អំពីគោលគំនិតស្នូល | ការសិក្សាស៊ីជម្រៅអំពីគោលគំនិតស្នូលរបស់ MCP | [អានបន្ថែម](./01-CoreConcepts/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 20–40 នាទី |
| 1.1 | អ្វីដែលបានផ្លាស់ប្តូរនៅក្នុង MCP (2026-07-28) | ពិធីការគ្មានស្ថានភាព ក្របខណ្ឌ Extensions និងមុខងារដែលត្រូវបានលុបចេញក្នុងលក្ខណៈបច្ចេកទេសបច្ចុប្បន្ន | [សៀវភៅណែនាំ](./01-CoreConcepts/mcp-2026-07-28.md) | អ្នកចាប់ផ្ដើមដំបូង | 20–40 នាទី |
| 02 | សុវត្ថិភាពក្នុង MCP | ការគំរាមកំហែងផ្នែកសុវត្ថិភាព និងការអនុវត្តល្អបំផុត; បញ្ជីត្រួតពិនិត្យសហគ្រាសគឺជាជម្រើស | [អានបន្ថែម](./02-Security/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 20–40 នាទី |
| 2.1 | ការផ្ដល់សិទ្ធិ CIMD និង DCR | ប្រៀបធៀបការចុះឈ្មោះ CIMD ដែលពេញចិត្ត ជាមួយនឹងការបម្រុងទុក DCR ដែលត្រូវបានលែងប្រើ ដោយប្រើ MCP server ដែលមានការការពារ | [ឧទាហរណ៍](./02-Security/samples/cimd-dcr-auth/README.md) | កម្រិតខ្ពស់ | 60–120 នាទី |
| 03 | ចាប់ផ្ដើមប្រើ MCP | ការរៀបចំបរិស្ថាន និង servers មូលដ្ឋាន/clients, ការរួមបញ្ចូល | [អានបន្ថែម](./03-GettingStarted/README.md) | អ្នកចាប់ផ្ដើមដំបូង | ការរុករក |
| 3.1 | Server ដំបូង | បង្កើត MCP server ដំបូងរបស់អ្នក | [សៀវភៅណែនាំ](./03-GettingStarted/01-first-server/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.2 | Client ដំបូង | បង្កើត MCP client មូលដ្ឋាន | [សៀវភៅណែនាំ](./03-GettingStarted/02-client/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.3 | Client ដែលប្រើ LLM | រួមបញ្ចូលម៉ូដែលភាសាធំ | [សៀវភៅណែនាំ](./03-GettingStarted/03-llm-client/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.4 | ការរួមបញ្ចូលជាមួយ VS Code | ប្រើប្រាស់ MCP servers នៅក្នុង VS Code | [សៀវភៅណែនាំ](./03-GettingStarted/04-vscode/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.5 | stdio Server | បង្កើត servers ដោយប្រើការដឹកជញ្ជូន stdio | [សៀវភៅណែនាំ](./03-GettingStarted/05-stdio-server/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.6 | ការផ្សាយបន្តផ្ទាល់តាម HTTP | អនុវត្តការផ្សាយបន្តផ្ទាល់តាម HTTP ក្នុង MCP | [សៀវភៅណែនាំ](./03-GettingStarted/06-http-streaming/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.7 | Microsoft Foundry Toolkit | ប្រើ Microsoft Foundry Toolkit ជាមួយ MCP | [សៀវភៅណែនាំ](./03-GettingStarted/07-aitk/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.8 | ការធ្វើតេស្ត | ធ្វើតេស្តការអនុវត្ត MCP server របស់អ្នក | [សៀវភៅណែនាំ](./03-GettingStarted/08-testing/README.md) | កម្រិតមធ្យម | 45–90 នាទី |
| 3.9 | ការដាក់ឱ្យប្រើប្រាស់ | ដាក់ MCP servers ឱ្យដំណើរការក្នុងបរិស្ថានផលិតកម្ម | [សៀវភៅណែនាំ](./03-GettingStarted/09-deployment/README.md) | កម្រិតមធ្យម | 60–120 នាទី |
| 3.10 | ការប្រើប្រាស់ server កម្រិតខ្ពស់ | ប្រើ servers កម្រិតខ្ពស់ ដើម្បីប្រើមុខងារកម្រិតខ្ពស់ និងកែលម្អស្ថាបត្យកម្ម | [សៀវភៅណែនាំ](./03-GettingStarted/10-advanced/README.md) | កម្រិតខ្ពស់ | 60–120 នាទី |
| 3.11 | ការផ្ទៀងផ្ទាត់សាមញ្ញ | ជំពូកដែលបង្ហាញពីការផ្ទៀងផ្ទាត់តាំងពីដំបូង និង RBAC | [សៀវភៅណែនាំ](./03-GettingStarted/11-simple-auth/README.md) | កម្រិតមធ្យម | 60–120 នាទី |
| 3.12 | MCP Hosts | កំណត់រចនាសម្ព័ន្ធ Claude Desktop, Cursor, Cline និង MCP hosts ផ្សេងទៀត | [សៀវភៅណែនាំ](./03-GettingStarted/12-mcp-hosts/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 45–90 នាទី |
| 3.13 | MCP Inspector | បំបាត់កំហុស និងធ្វើតេស្ត MCP servers ដោយប្រើឧបករណ៍ Inspector | [សៀវភៅណែនាំ](./03-GettingStarted/13-mcp-inspector/README.md) | អ្នកចាប់ផ្ដើមដំបូង | 30–45 នាទី |
| 3.14 | សួរអ្នកប្រើប្រាស់ ឬម៉ូដែល (បានផ្លាស់ទី) | រក្សាទុកសម្រាប់ចំណាំចាស់ៗ៖ សួរអ្នកប្រើប្រាស់នៅ 3.18 សួរម៉ូដែលនៅ 5.6 ឬ 3.3 | [តើត្រូវទៅណាបន្ទាប់](./03-GettingStarted/14-sampling/README.md) | ឯកសារយោង | 5 នាទី |
| 3.15 | MCP Apps | បង្កើត MCP Apps | [សៀវភៅណែនាំ](./03-GettingStarted/15-mcp-apps/README.md) | កម្រិតខ្ពស់ | 60–120 នាទី |
| 3.16 | តើ Foundry Toolbox ជាអ្វី? | **ជាជម្រើស – ត្រូវការសេវា cloud.** រាយបញ្ជីឧបករណ៍នៅក្នុង Microsoft Foundry toolbox ដោយប្រើ MCP Inspector និង Python; ត្រូវការ Azure (ធនធានដែលមានតម្លៃ) | [សៀវភៅណែនាំ](./03-GettingStarted/16-foundry-toolbox/README.md) | កម្រិតមធ្យម | 30–45 នាទី |
| 3.17 | សំណើគ្មានស្ថានភាព និងសញ្ញាយោងច្បាស់លាស់ | ការរកឃើញ ទិន្នន័យមេតា កន្ត្រកដែលភ្ជាប់នឹងអ្នកហៅ និងរ៉េប្លីកាពីរនៅពីក្រោយការបញ្ជូនតាមវិធីរាងមូល; Python, TypeScript, C#, ព្រមទាំងការបញ្ចូលពី Java និង Rust សម្រាប់ការផ្លាស់ប្តូរទិន្នន័យស្នូល | [មគ្គុទ្ទេសក៍](./03-GettingStarted/17-stateless-core/README.md) | កម្រិតមធ្យម | ៤៥–៦០ នាទី |
| 3.18 | ការបញ្ចូលព័ត៌មានពីអ្នកប្រើប្រាស់ច្រើនជុំ | ការស្នើសុំព័ត៌មាន ការយល់ព្រមច្បាស់លាស់ ស្ថានភាពបន្តដែលត្រូវបានការពារ និងការសាកល្បងម្តងទៀតដោយសុវត្ថិភាព; របៀប URL សួរនៅក្នុងកម្មវិធីរុករក ដោយមិនបង្ហាញព័ត៌មានសម្ងាត់; Python, TypeScript, C#, ព្រមទាំងកម្មវិធី Java សម្រាប់ភាពស្របគ្នានៃរបៀប URL | [មគ្គុទ្ទេសក៍](./03-GettingStarted/18-multi-round-trip/README.md) | កម្រិតមធ្យម | ៤៥–៦០ នាទី |
| 3.19 | ការជាវ និងព្រឹត្តិការណ៍ផ្លាស់ប្តូរ | ស្តាប់ការផ្លាស់ប្តូរ ទទួលស្គាល់ ត្រង ស្តាប់ម្តងទៀតបន្ទាប់ពីស្ទ្រីមដាច់ និងលុបការសាកល្បងម្តងទៀតស្ទួនដោយប្រើសោប្រតិបត្តិការ; Python | [មគ្គុទ្ទេសក៍](./03-GettingStarted/19-subscriptions/README.md) | កម្រិតមធ្យម | ៣០–៤៥ នាទី |
| 3.20 | ផ្លាស់ប្តូរពី peer កំណែខែវិច្ឆិកា | ស្ទង់ peer ចាស់ និងថ្មី ត្រឡប់ទៅប្រើជម្រើសបម្រុងតែពេលអនុញ្ញាត និងមិនធ្វើដូច្នេះទេនៅពេលមានកំហុសការអនុញ្ញាត ហើយបញ្ជាក់ថាកំណែណាបានដំណើរការដោយប្រើ wire trace; មន្ទីរពិសោធន៍ Python ជាមួយកាតផ្លាស់ប្តូរសម្រាប់ Python, TypeScript, C#, Java និង Rust | [មគ្គុទ្ទេសក៍](./03-GettingStarted/20-migrate-legacy-peer/README.md) | កម្រិតខ្ពស់ | ៦០–៧៥ នាទី |
| 04 | ការអនុវត្តជាក់ស្តែង | SDK ការបំបាត់កំហុស ការធ្វើតេស្ត គំរូសេចក្តីជំរុញដែលអាចប្រើឡើងវិញ | [អានបន្ថែម](./04-PracticalImplementation/README.md) | កម្រិតមធ្យម | ៦០–១២០ នាទី |
| 4.1 | ការបែងចែកទំព័រ | គ្រប់គ្រងសំណុំលទ្ធផលធំៗដោយប្រើការបែងចែកទំព័រផ្អែកលើ cursor | [មគ្គុទ្ទេសក៍](./04-PracticalImplementation/pagination/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |
| 4.2 | ការរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ | រក្សាកាតាឡុកក្នុងឃ្លាំងសម្ងាត់ ដោយមិនចែករំលែកទិន្នន័យរបស់ tenant៖ `ttlMs`, `cacheScope`ឃ្លាំងសម្ងាត់ឯកជនតាមបរិបទការអនុញ្ញាត និងការលុបសុពលភាពនៅពេលមានការផ្លាស់ប្តូរ | [មគ្គុទ្ទេសក៍](./04-PracticalImplementation/caching/README.md) | កម្រិតមធ្យម | ៣០–៤៥ នាទី |
| 05 | ប្រធានបទកម្រិតខ្ពស់ក្នុង MCP | AI ពហុមធ្យោបាយ ការពង្រីកទំហំ ការប្រើប្រាស់ក្នុងសហគ្រាស | [អានបន្ថែម](./05-AdvancedTopics/README.md) | កម្រិតខ្ពស់ | ការរុករក |
| 5.1 | ការរួមបញ្ចូល Azure | ការរួមបញ្ចូល MCP ជាមួយ Azure | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-integration/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.2 | ពហុមធ្យោបាយ | ធ្វើការជាមួយមធ្យោបាយច្រើនប្រភេទ | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-multi-modality/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.3 | ការបង្ហាញ OAuth2 | អនុវត្តការផ្ទៀងផ្ទាត់ OAuth2 | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | កម្រិតមធ្យម | ៦០–១២០ នាទី |
| 5.4 | បរិបទច្បាស់លាស់ | ប្រើ arguments, resource URIs និង handles ដែលចេញដោយ server; Roots ចាស់ត្រូវបានលែងប្រើក្នុង MCP `2026-07-28` | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-root-contexts/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.5 | ការបញ្ជូនត | យុទ្ធសាស្ត្របញ្ជូនត MCP | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-routing/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.6 | ហៅម៉ូដែលដោយផ្ទាល់ | បង្កើតដោយផ្ទាល់ជាមួយអ្នកផ្តល់សេវាម៉ូដែល ដោយមានដែនកំណត់ចំណាយ និងការយល់ព្រមដាច់ដោយឡែក; Sampling ចាស់ត្រូវបានលែងប្រើក្នុង MCP `2026-07-28` | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-sampling/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.7 | ការពង្រីកទំហំ | ពង្រីកទំហំការអនុវត្ត MCP | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-scaling/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.8 | សុវត្ថិភាព | ការពិចារណាផ្នែកសុវត្ថិភាពកម្រិតខ្ពស់ | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-security/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.9 | ការស្វែងរកតាមបណ្តាញ | អនុវត្តសមត្ថភាពស្វែងរកតាមបណ្តាញ | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/web-search-mcp/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.10 | ការផ្សាយស្ទ្រីមពេលជាក់ស្តែង | បង្កើតមុខងារផ្សាយស្ទ្រីមពេលជាក់ស្តែង | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.11 | ការស្វែងរកពេលជាក់ស្តែង | អនុវត្តការស្វែងរកពេលជាក់ស្តែង | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-realtimesearch/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.12 | ការផ្ទៀងផ្ទាត់ Entra ID | ការផ្ទៀងផ្ទាត់ជាមួយ Microsoft Entra ID | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-security-entra/README.md) | កម្រិតមធ្យម | ៦០–១២០ នាទី |
| 5.13 | ការរួមបញ្ចូល Foundry | រួមបញ្ចូលជាមួយ Microsoft Foundry | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.14 | វិស្វកម្មបរិបទ | បច្ចេកទេសសម្រាប់វិស្វកម្មបរិបទប្រកបដោយប្រសិទ្ធភាព | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-contextengineering/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.15 | ការដឹកជញ្ជូនផ្ទាល់ខ្លួនរបស់ MCP | ការអនុវត្តការដឹកជញ្ជូនផ្ទាល់ខ្លួន | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-transport/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.16 | លក្ខណៈពិសេសនៃពិធីការ | ការជូនដំណឹងអំពីវឌ្ឍនភាព ការលុបចោល គំរូធនធាន | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-protocol-features/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.17 | ការវែកញែកពហុភ្នាក់ងារបែបប្រឈមមុខ | ភ្នាក់ងារពីរជជែកគាំទ្រទស្សនៈផ្ទុយគ្នាដោយប្រើឧបករណ៍ MCP រួម ហើយភ្នាក់ងារវាយតម្លៃជាអ្នកកាត់សេចក្តី | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | កម្រិតខ្ពស់ | ៦០–១២០ នាទី |
| 5.18 | ភ្នាក់ងារដែលបង្ហោះជាមួយ Foundry Toolbox | **ជាជម្រើស – ត្រូវការពពក.** ភ្នាក់ងារដែលបង្ហោះលើ Python ឬ .NET ប្រើ Foundry toolbox ជាមួយការត្រួតពិនិត្យការអនុម័តពីភាគីអ្នកហៅ ការកំណត់កំណែ និងការស្វែងរកឧបករណ៍; ត្រូវការ Azure (ធនធានដែលមានការគិតថ្លៃ) | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | កម្រិតខ្ពស់ | ៦០–៩០ នាទី |
| 5.19 | ផ្នែកបន្ថែមបេតា | **ជម្រើសសិក្សា.** ប្រៀបធៀប Skills, Server Cards និង Events តាមដំណាក់កាលនៃវដ្តជីវិត; ដំណើរការឧទាហរណ៍ Events មូលដ្ឋានក្នុងរបៀប poll | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-beta-extensions/README.md) | កម្រិតខ្ពស់ | ៤៥–៦០ នាទី |
| 5.20 | ផ្នែកបន្ថែម Tasks | បញ្ជូន task មិនមែនការសន្យា៖ ជ្រើសចូល poll ផ្តល់ធាតុបញ្ចូល លុបចោល និងបន្តបន្ទាប់ពីចាប់ផ្តើមឡើងវិញ (ផ្នែកបន្ថែមបេតា); Python, C# | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-tasks/README.md) | កម្រិតខ្ពស់ | ៦០–៧៥ នាទី |
| 5.21 | គោលការណ៍ gateway | អនុញ្ញាតសំណើដែល gateway បញ្ជូនបន្តជាក់ស្តែង៖ ពិនិត្យការបញ្ជូន និង `Mcp-Param-*` headers ធៀបនឹង body អនុញ្ញាតដោយផ្អែកលើ token បន្ថែម scopes តាមតម្រូវការ ផ្សព្វផ្សាយបរិបទ W3C trace និងសាកល្បងការសរសេរដែលបាត់បង់ឡើងវិញដោយសុវត្ថិភាព; Python, TypeScript; គោលការណ៍ APIM ជាជម្រើស | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-gateway-policy/README.md) | កម្រិតខ្ពស់ | ៧៥–៩០ នាទី |
| 5.22 | ការផ្ទៀងផ្ទាត់សហគ្រាស (ជម្រើសសិក្សា) | តើអ្នកណាបានចេញ token នេះ ហើយចេញឲ្យអ្នកណា? ប្រៀបធៀបការផ្ទេរសិទ្ធិអ្នកប្រើប្រាស់ និងព័ត៌មានសម្គាល់អត្តសញ្ញាណ client (M2M) និងការផ្លាស់ប្តូរ Enterprise-Managed Authorization ID-JAG តាមអ្នកចេញ និងអ្នកទទួល ដោយប្រើតែអ្នកចេញមូលដ្ឋានប៉ុណ្ណោះ; Python, TypeScript | [មគ្គុទ្ទេសក៍](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | កម្រិតខ្ពស់ | ៦០–៩០ នាទី |
| 06 | ការរួមចំណែករបស់សហគមន៍ | របៀបរួមចំណែកដល់ប្រព័ន្ធអេកូ MCP | [មគ្គុទ្ទេសក៍](./06-CommunityContributions/README.md) | កម្រិតមធ្យម | ២០–៤០ នាទី |
| 6.1 | ការរកឃើញមិនដូចគ្នានឹងការជឿទុកចិត្តទេ | ផ្ទៀងផ្ទាត់ការចុះបញ្ជីក្នុង registry កំណត់និយមន័យឧបករណ៍ឲ្យថេរ និងបំបែកការរកឃើញចេញពីការអនុញ្ញាត | [មគ្គុទ្ទេសក៍](./06-CommunityContributions/discover-vs-trust/README.md) | កម្រិតមធ្យម | ៤៥–៦០ នាទី |
| 07 | ចំណេះដឹងពីការទទួលយកដំបូង | រឿងរ៉ាវនៃការអនុវត្តក្នុងពិភពពិត | [មគ្គុទ្ទេសក៍](./07-LessonsfromEarlyAdoption/README.md) | កម្រិតមធ្យម | ២០–៤០ នាទី |
| 7.1 | ម៉ាស៊ីនមេ MCP របស់ Microsoft | ស្វែងយល់ពីឧទាហរណ៍ម៉ាស៊ីនមេ MCP របស់ Microsoft | [មគ្គុទ្ទេសក៍](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | កម្រិតមធ្យម | ២០–៤០ នាទី |
| 08 | ការអនុវត្តល្អបំផុតសម្រាប់ MCP | ដំណើរការ ភាពអត់ធន់នឹងកំហុស ភាពធន់ | [មគ្គុទ្ទេសក៍](./08-BestPractices/README.md) | កម្រិតមធ្យម | ២០–៤០ នាទី |
| 8.1 | sidecar សម្រាប់ភាពជឿទុកចិត្ត | ស្វែងយល់ពីលំនាំភាពជឿទុកចិត្ត | [មគ្គុទ្ទេសក៍](./08-BestPractices/reliability-sidecars/README.md) | កម្រិតមធ្យម | ៦០–១២០ នាទី |
| 8.2 | ការរចនាឧបករណ៍ | រចនាឧបករណ៍ដែលម៉ូដែលអាចជ្រើសរើស និង client អាចទុកចិត្តបាន៖ លទ្ធផលមានរចនាសម្ព័ន្ធ ដែនកំណត់ schema និយមន័យដែលបានកំណត់ថេរ | [មគ្គុទ្ទេសក៍](./08-BestPractices/tool-design/README.md) | កម្រិតមធ្យម | ៦០–៩០ នាទី |
| 09 | ករណីសិក្សា MCP | ឧទាហរណ៍នៃការអនុវត្តជាក់ស្តែង | [មគ្គុទ្ទេសក៍](./09-CaseStudy/README.md) | កម្រិតមធ្យម | ២០–៤០ នាទី |
| 9.1 | ករណីសិក្សា MCP សម្រាប់ឯកសារ | ស្វែងយល់ពីសេណារីយ៉ូម៉ាស៊ីនមេឯកសារ | [មគ្គុទ្ទេសក៍](./09-CaseStudy/docs-mcp/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |
| 10 | សិក្ខាសាលាអនុវត្តផ្ទាល់ | បង្កើតម៉ាស៊ីនមេ MCP ជាមួយ Microsoft Foundry Toolkit | [សិក្ខាសាលា](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | កម្រិតមធ្យម | ការរុករក |
| 10.1 | ម៉ូដែល និងភ្នាក់ងារ | ស្វែងយល់ពីម៉ូដែល និងភ្នាក់ងារ | [មន្ទីរពិសោធន៍ ១](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |
| 10.2 | ភ្នាក់ងារកម្មវិធីរុករក | ភ្ជាប់ភ្នាក់ងារកម្មវិធីរុករក | [មន្ទីរពិសោធន៍ ២](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |
| 10.3 | ម៉ាស៊ីនមេអាកាសធាតុ | បង្កើតម៉ាស៊ីនមេអាកាសធាតុ | [មន្ទីរពិសោធន៍ ៣](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |
| 10.4 | លំហូរការងារអភិវឌ្ឍន៍ | ស្វ័យប្រវត្តិកម្មលំហូរការងារ Git និងកម្មវិធីកែសម្រួល | [មន្ទីរពិសោធន៍ ៤](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |
| 11 | ការរួមបញ្ចូលមូលដ្ឋានទិន្នន័យជាមួយម៉ាស៊ីនមេ MCP | ផ្លូវសិក្សាអនុវត្តផ្ទាល់ ១៣ មន្ទីរពិសោធន៍ដ៏ពេញលេញ សម្រាប់ការរួមបញ្ចូល PostgreSQL | [មន្ទីរពិសោធន៍](./11-MCPServerHandsOnLabs/README.md) | កម្រិតខ្ពស់ | ការរុករក |
| 11.1 | សេចក្តីផ្តើម | ទិដ្ឋភាពទូទៅនៃ MCP ជាមួយការរួមបញ្ចូលមូលដ្ឋានទិន្នន័យ និងករណីប្រើប្រាស់វិភាគការលក់រាយ | [មន្ទីរពិសោធន៍ 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.2 | ស្ថាបត្យកម្មស្នូល | ស្វែងយល់ពីស្ថាបត្យកម្មម៉ាស៊ីនមេ MCP ស្រទាប់មូលដ្ឋានទិន្នន័យ និងលំនាំសុវត្ថិភាព | [មន្ទីរពិសោធន៍ 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.3 | សុវត្ថិភាព និងពហុអ្នកជួល | Row Level Security ការផ្ទៀងផ្ទាត់ និងការចូលប្រើទិន្នន័យពហុអ្នកជួល | [មន្ទីរពិសោធន៍ 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.4 | ការរៀបចំបរិស្ថាន | រៀបចំបរិស្ថានអភិវឌ្ឍន៍ Docker និងធនធាន Azure | [មន្ទីរពិសោធន៍ 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.5 | ការរចនាមូលដ្ឋានទិន្នន័យ | ការរៀបចំ PostgreSQL ការរចនា schema សម្រាប់ការលក់រាយ និងទិន្នន័យគំរូ | [មន្ទីរពិសោធន៍ 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.6 | ការអនុវត្តម៉ាស៊ីនមេ MCP | បង្កើតម៉ាស៊ីនមេដែលរួមបញ្ចូលមូលដ្ឋានទិន្នន័យ | [មន្ទីរពិសោធន៍ 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.7 | ការអភិវឌ្ឍឧបករណ៍ | បង្កើតឧបករណ៍សម្រាប់សំណួរមូលដ្ឋានទិន្នន័យ និងការត្រួតពិនិត្យ schema | [មន្ទីរពិសោធន៍ 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.8 | ការស្វែងរកន័យ | អនុវត្ត vector embeddings ជាមួយ Azure OpenAI និង pgvector | [មន្ទីរពិសោធន៍ 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.9 | ការធ្វើតេស្ត និងបំបាត់កំហុស | យុទ្ធសាស្ត្រធ្វើតេស្ត ឧបករណ៍បំបាត់កំហុស និងវិធីសាស្ត្រផ្ទៀងផ្ទាត់ | [មន្ទីរពិសោធន៍ 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.10 | ការរួមបញ្ចូល VS Code | កំណត់រចនាសម្ព័ន្ធការរួមបញ្ចូល VS Code MCP និងការប្រើប្រាស់ AI Chat | [មន្ទីរពិសោធន៍ 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.11 | យុទ្ធសាស្ត្រដាក់ឲ្យប្រើប្រាស់ | ការដាក់ឲ្យប្រើប្រាស់ Docker, Azure Container Apps និងការពិចារណាអំពីការពង្រីកទំហំ | [មន្ទីរពិសោធន៍ 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.11a | រ៉េប្លីកាពិតពីរ | **ជម្រើសសិក្សា.** ដំណើរការការហៅដូចគ្នាលើដំណើរការរ៉េប្លីកាពីរ ដោយប្រើឃ្លាំងផ្ទុករួម ចាប់ផ្តើមមួយឡើងវិញ សាកល្បងឡើងវិញដោយសុវត្ថិភាព និងផ្គូផ្គង traces; គំរូ Azure ដែលកំណត់ថវិកាជាជម្រើស | [មគ្គុទ្ទេសក៍](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | កម្រិតខ្ពស់ | ៤៥–៦០ នាទី |
| 11.12 | ការត្រួតពិនិត្យ | Application Insights ការកត់ត្រា និងការត្រួតពិនិត្យប្រសិទ្ធភាព | [មន្ទីរពិសោធន៍ 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 11.13 | ការអនុវត្តល្អបំផុត | ការបង្កើនប្រសិទ្ធភាព ការពង្រឹងសុវត្ថិភាព និងគន្លឹះសម្រាប់ប្រព័ន្ធផលិតកម្ម | [មន្ទីរពិសោធន៍ 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | កម្រិតខ្ពស់ | ៤៥–៩០ នាទីក្នុងមួយមន្ទីរពិសោធន៍ |
| 12 | ឧបករណ៍ | ភ្ជាប់ម៉ាស៊ីនមេ MCP ទៅកម្មវិធី host | [មគ្គុទ្ទេសក៍](./12-tooling/README.md) | កម្រិតមធ្យម | ២០–៤០ នាទី |
| 12.1 | កម្មវិធី Copilot | ប្រើម៉ាស៊ីនមេ MCP នៅក្នុងកម្មវិធី Copilot | [មគ្គុទ្ទេសក៍](./12-tooling/01-copilot-app/README.md) | កម្រិតមធ្យម | ៤៥–៩០ នាទី |

## គម្រោងកូដគំរូ

ជ្រើសរើសគំរូម៉ាស៊ីនគិតលេខមួយដើម្បីចាប់ផ្តើម បន្ទាប់មកស្វែងយល់ពីការអនុវត្តជាក់ស្តែង។

### គំរូម៉ាស៊ីនគិតលេខ MCP មូលដ្ឋាន

| ភាសា | ការពិពណ៌នា | តំណភ្ជាប់ |
|----------|-------------|------|
| C# | ឧទាហរណ៍ម៉ាស៊ីនមេ MCP | [មើលកូដ](./03-GettingStarted/samples/csharp/README.md) |
| Java | ម៉ាស៊ីនគិតលេខ MCP | [មើលកូដ](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | ការបង្ហាញ MCP | [មើលកូដ](./03-GettingStarted/samples/javascript/README.md) |
| Python | ម៉ាស៊ីនមេ MCP | [មើលកូដ](./03-GettingStarted/samples/python/README.md) |
| TypeScript | ឧទាហរណ៍ MCP | [មើលកូដ](./03-GettingStarted/samples/typescript/README.md) |
| Rust | ឧទាហរណ៍ MCP | [មើលកូដ](./03-GettingStarted/samples/rust/README.md) |

### ការអនុវត្ត MCP កម្រិតខ្ពស់

| ភាសា | ការពិពណ៌នា | តំណ |
|----------|-------------|------|
| C# | គំរូកម្រិតខ្ពស់ | [មើលកូដ](./04-PracticalImplementation/samples/csharp/README.md) |
| Java ជាមួយ Spring | ឧទាហរណ៍កម្មវិធីកុងតឺន័រ | [មើលកូដ](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | គំរូកម្រិតខ្ពស់ | [មើលកូដ](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | ការអនុវត្តស្មុគស្មាញ | [មើលកូដ](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | គំរូកុងតឺន័រ | [មើលកូដ](./04-PracticalImplementation/samples/typescript/README.md) |

## ចំណេះដឹងមូលដ្ឋានសំខាន់ៗ

MCP គឺជាពិធីការ៖ សំណុំច្បាប់រួមសម្រាប់ការផ្លាស់ប្តូរព័ត៌មាន។ MCP **ហូស្ត** គឺជាកម្មវិធីដែលគ្រប់គ្រងការប្រាស្រ័យទាក់ទងជាមួយម៉ូដែល ហើយបង្កើត MCP **ម៉ាស៊ីនភ្ញៀវ** សម្រាប់ MCP នីមួយៗ **ម៉ាស៊ីនមេ** ដែលវាភ្ជាប់ទៅ។ ម៉ាស៊ីនភ្ញៀវនីមួយៗទាក់ទងជាមួយម៉ាស៊ីនមេតែមួយគត់។ ម៉ាស៊ីនមេផ្ដល់សមត្ថភាពដូចជា ឧបករណ៍ ធនធាន និងប្រអប់បញ្ចូល។ ម៉ូដែលខ្លួនវាមិនមែនជាម៉ាស៊ីនភ្ញៀវ MCP ទេ។

## ជំនួយ និងធនធាន

- ប្រើ [មគ្គុទ្ទេសក៍សិក្សា](./study_guide.md) សម្រាប់ផែនទីជារូបភាព និងផ្លូវសិក្សាដែលបានណែនាំ [សទ្ទានុក្រម](./00-Introduction/glossary.md) សម្រាប់ពាក្យដែលមិនស្គាល់ និង [កំណត់ហេតុនៃការផ្លាស់ប្តូរ](./changelog.md) សម្រាប់បច្ចុប្បន្នភាពកម្មវិធីសិក្សា។
- ចូលរួម [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) ដើម្បីពិភាក្សាអំពី MCP ឬចូលទៅកាន់ [វេទិកាអ្នកអភិវឌ្ឍន៍ Microsoft Foundry](https://aka.ms/foundry/forum) ដើម្បីផ្ដល់មតិកែលម្អ និងរាយការណ៍កំហុសផលិតផល។
- ស្វែងយល់ពី [ឯកសារ MCP](https://modelcontextprotocol.io/) និង [សហគមន៍ MCP](https://modelcontextprotocol.io/community/communication).

### ការគាំទ្រច្រើនភាសា

#### ការបកប្រែដែលថែរក្សាដោយ [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ភាសាអារ៉ាប់](../ar/README.md) | [ភាសាបង់ក្លាដែស](../bn/README.md) | [ភាសាប៊ុលហ្គារី](../bg/README.md) | [ភាសាភូមា (មីយ៉ាន់ម៉ា)](../my/README.md) | [ភាសាចិន (អក្សរកាត់)](../zh-CN/README.md) | [ភាសាចិន (អក្សរបុរាណ ហុងកុង)](../zh-HK/README.md) | [ភាសាចិន (អក្សរបុរាណ ម៉ាកាវ)](../zh-MO/README.md) | [ភាសាចិន (អក្សរបុរាណ តៃវ៉ាន់)](../zh-TW/README.md) | [ភាសាក្រូអាត](../hr/README.md) | [ភាសាឆេក](../cs/README.md) | [ភាសាដាណឺម៉ាក](../da/README.md) | [ភាសាហូឡង់](../nl/README.md) | [ភាសាអេស្តូនី](../et/README.md) | [ភាសាហ្វាំងឡង់](../fi/README.md) | [ភាសាបារាំង](../fr/README.md) | [ភាសាអាល្លឺម៉ង់](../de/README.md) | [ភាសាក្រិក](../el/README.md) | [ភាសាហេប្រឺ](../he/README.md) | [ភាសាហិណ្ឌី](../hi/README.md) | [ភាសាហុងគ្រី](../hu/README.md) | [ភាសាឥណ្ឌូណេស៊ី](../id/README.md) | [ភាសាអ៊ីតាលី](../it/README.md) | [ភាសាជប៉ុន](../ja/README.md) | [ភាសាកណ្ណដា](../kn/README.md) | [ភាសាខ្មែរ](./README.md) | [ភាសាកូរ៉េ](../ko/README.md) | [ភាសាលីទុយអានី](../lt/README.md) | [ភាសាម៉ាឡេ](../ms/README.md) | [ភាសាម៉ាឡាយ៉ាឡាម](../ml/README.md) | [ភាសាម៉ារ៉ាធី](../mr/README.md) | [ភាសានេប៉ាល់](../ne/README.md) | [ភាសាណៃជីរីយ៉ានពីជីន](../pcm/README.md) | [ភាសាន័រវែស](../no/README.md) | [ភាសាពែរ្ស (ហ្វាស៊ី)](../fa/README.md) | [ភាសាប៉ូឡូញ](../pl/README.md) | [ភាសាព័រទុយហ្គាល់ (ប្រេស៊ីល)](../pt-BR/README.md) | [ភាសាព័រទុយហ្គាល់ (ព័រទុយហ្គាល់)](../pt-PT/README.md) | [ភាសាពុនចាប៊ី (អក្សរគួមុខី)](../pa/README.md) | [ភាសារ៉ូម៉ានី](../ro/README.md) | [ភាសារុស្ស៊ី](../ru/README.md) | [ភាសាស៊ែប៊ី (អក្សរស៊ីរីលីក)](../sr/README.md) | [ភាសាស្លូវ៉ាគី](../sk/README.md) | [ភាសាស្លូវេនី](../sl/README.md) | [ភាសាអេស្ប៉ាញ](../es/README.md) | [ភាសាស្វាហ៊ីលី](../sw/README.md) | [ភាសាស៊ុយអែត](../sv/README.md) | [ភាសាតាហ្គាឡុក (ភាសាហ្វីលីពីន)](../tl/README.md) | [ភាសាតាមីល](../ta/README.md) | [ភាសាតេលូហ្គូ](../te/README.md) | [ភាសាថៃ](../th/README.md) | [ភាសាទួរគី](../tr/README.md) | [ភាសាអ៊ុយក្រែន](../uk/README.md) | [ភាសាអ៊ូឌូ](../ur/README.md) | [ភាសាវៀតណាម](../vi/README.md)

> **ចូលចិត្តក្លូនទៅក្នុងម៉ាស៊ីនមូលដ្ឋាន?**
>
> ឃ្លាំងកូដនេះមានការបកប្រែជាង ៥០ ភាសា ដែលធ្វើឱ្យទំហំទាញយកកើនឡើងយ៉ាងច្រើន។ ដើម្បីក្លូនដោយមិនយកការបកប្រែ សូមប្រើ sparse checkout៖
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> វិធីនេះផ្ដល់ឱ្យអ្នកនូវអ្វីៗគ្រប់យ៉ាងដែលអ្នកត្រូវការដើម្បីបញ្ចប់វគ្គសិក្សា ដោយទាញយកបានលឿនជាងមុនច្រើន។
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 ការរួមចំណែកដល់សហគមន៍សិក្សា

កម្មវិធីសិក្សានេះកាន់តែរឹងមាំឡើង ដោយសារការរួមចំណែកពីអ្នកសិក្សាដូចជាអ្នក! មិនថាអ្នកកំពុងកែអក្ខរាវិរុទ្ធខុស ផ្ដល់យោបល់ឱ្យការពន្យល់កាន់តែច្បាស់ ឬបន្ថែមឧទាហរណ៍ថ្មីទេ ការរួមចំណែករបស់អ្នកជួយឱ្យអ្នកចាប់ផ្ដើមផ្សេងទៀតទទួលបានជោគជ័យ។

សូមអរគុណដល់ Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) ចំពោះការរួមចំណែកផ្ដល់គំរូកូដ។

ដំណើរការរួមចំណែកត្រូវបានរៀបចំឡើង ដើម្បីឱ្យមានភាពរួសរាយរាក់ទាក់ និងគាំទ្រអ្នកចូលរួម។ ការរួមចំណែកភាគច្រើនតម្រូវឱ្យមានកិច្ចព្រមព្រៀងអាជ្ញាបណ្ណអ្នករួមចំណែក (CLA)ប៉ុន្តែឧបករណ៍ស្វ័យប្រវត្តិនឹងណែនាំអ្នកឱ្យឆ្លងកាត់ដំណើរការនេះយ៉ាងរលូន។

## 📜 ការរៀនសូត្រប្រភពបើកចំហ

កម្មវិធីសិក្សាទាំងមូលនេះស្ថិតក្រោមអាជ្ញាបណ្ណ MIT [អាជ្ញាបណ្ណ](../../LICENSE)មានន័យថា អ្នកអាចប្រើ កែប្រែ និងចែករំលែកវាបានដោយសេរី។ វាគាំទ្របេសកកម្មរបស់យើងក្នុងការធ្វើឱ្យចំណេះដឹងអំពី MCP អាចចូលប្រើបានសម្រាប់អ្នកអភិវឌ្ឍន៍គ្រប់ទីកន្លែង។
## 🤝 គោលការណ៍ណែនាំសម្រាប់ការរួមចំណែក

គម្រោងនេះស្វាគមន៍ការរួមចំណែក និងសំណើផ្សេងៗ។ ការរួមចំណែកភាគច្រើនតម្រូវឱ្យអ្នកយល់ព្រមលើ
កិច្ចព្រមព្រៀងអាជ្ញាបណ្ណអ្នករួមចំណែក (CLA) ដោយប្រកាសថា អ្នកមានសិទ្ធិផ្ដល់ ហើយពិតជាផ្ដល់ឱ្យយើងនូវ
សិទ្ធិប្រើប្រាស់ការរួមចំណែករបស់អ្នក។ សម្រាប់ព័ត៌មានលម្អិត សូមចូលទៅកាន់ <https://cla.opensource.microsoft.com>.

នៅពេលអ្នកដាក់សំណើទាញយកការផ្លាស់ប្ដូរ (pull request) បូត CLA នឹងកំណត់ដោយស្វ័យប្រវត្តិថាតើអ្នកត្រូវផ្ដល់
CLA ហើយរៀបចំ PR ឱ្យសមស្រប (ឧ. ការត្រួតពិនិត្យស្ថានភាព មតិយោបល់)។ គ្រាន់តែធ្វើតាមការណែនាំ
ដែលបូតបានផ្ដល់ឱ្យ។ អ្នកត្រូវធ្វើបែបនេះតែម្តងប៉ុណ្ណោះ សម្រាប់ឃ្លាំងកូដទាំងអស់ដែលប្រើ CLA របស់យើង។

គម្រោងនេះបានអនុម័ត [ក្រមសីលធម៌ប្រភពបើកចំហរបស់ Microsoft](https://opensource.microsoft.com/codeofconduct/).
សម្រាប់ព័ត៌មានបន្ថែម សូមមើល [សំណួរដែលសួរញឹកញាប់អំពីក្រមសីលធម៌](https://opensource.microsoft.com/codeofconduct/faq/) ឬ
ទាក់ទង [opencode@microsoft.com](mailto:opencode@microsoft.com) ប្រសិនបើមានសំណួរ ឬមតិយោបល់បន្ថែម។

---

*ត្រៀមចាប់ផ្ដើមដំណើររបស់អ្នកជាមួយ MCP ហើយឬនៅ? ចាប់ផ្ដើមពី [ម៉ូឌុល 00 - សេចក្ដីណែនាំអំពី MCP](./00-Introduction/README.md) ហើយចាប់ផ្ដើមជំហានដំបូងរបស់អ្នកក្នុងពិភពនៃការអភិវឌ្ឍ Model Context Protocol!*



## 🎒 វគ្គសិក្សាផ្សេងទៀត
ក្រុមរបស់យើងផលិតវគ្គសិក្សាផ្សេងៗទៀត! សូមមើល៖

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ភ្នាក់ងារ
[![AZD សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ភ្នាក់ងារ AI សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ស៊េរី Generative AI
[![Generative AI សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### ការសិក្សាមូលដ្ឋាន
[![Machine Learning សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![វិទ្យាសាស្ត្រទិន្នន័យសម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![សន្តិសុខសាយប័រសម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ការអភិវឌ្ឍវេបសម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ការអភិវឌ្ឍ XR សម្រាប់អ្នកចាប់ផ្ដើម](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ស៊េរី Copilot
[![Copilot សម្រាប់ការសរសេរកម្មវិធីរួមគ្នាជាមួយ AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot សម្រាប់ C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![ដំណើរផ្សងព្រេង Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->