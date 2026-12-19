# ភស្តុតាងផ្ទៀងផ្ទាត់ម៉ូឌុល 07

**បានពិនិត្យ:** 2026-12-03. **វិសាលភាព:** ប្រភពភាសាអង់គ្លេស និង Python មូលដ្ឋានថ្មី
គំរូក្រោម `07-LessonsfromEarlyAdoption` តែប៉ុណ្ណោះ។ កំណត់ត្រានេះមិនបញ្ជាក់វិញ្ញាបនបត្រសម្រាប់
ម៉ូឌុលផ្សេងៗ ច្បាប់ចម្លងដែលបានបកប្រែ ម៉ាស៊ីនមេខាងក្រៅ ឬការដាក់ពង្រាយក្នុងប្រព័ន្ធផលិតកម្មទេ។

## លទ្ធផល

ម៉ាស៊ីនមេ Python ជំនួស និងកម្មវិធីម៉ាស៊ីនភ្ញៀវដំណើរការជាមួយ
`mcp==2.3.0` កញ្ចប់ផ្លូវការ។ **ការធ្វើតេស្តសមាហរណកម្មចំនួនប្រាំបួនបានជោគជ័យ** បន្ទាប់ពីស្ដារភាពអាស្រ័យផ្ទាល់ដែលបានកំណត់កំណែ
ទៅក្នុងបរិស្ថានថ្មី។ ពួកវាសាកល្បង
ដំណើរការ stdio ជាក់ស្តែង និងសំណើទម្រង់ដើមទំនើប មិនមែន SDK ក្លែងក្លាយទេ។

សេណារីយ៉ូអាជីវកម្មទាំងបីគឺជាឧទាហរណ៍ប៉ុណ្ណោះ។ លទ្ធផលអតិថិជនដែលបានអះអាងពីមុន
និងការធានាអំពីការអនុលោមតាមបទប្បញ្ញត្តិ មិនមានភស្តុតាងគាំទ្រនៅក្នុង
អត្ថបទទេ ហើយត្រូវបានដកចេញ។ លទ្ធផលអតិថិជនពិតប្រាកដនៅតែ **មិនបានផ្ទៀងផ្ទាត់**.

## ភស្តុតាងសម្រាប់ការរកឃើញ និងការជំនួស

តំណភ្ជាប់ប្រភពដើមខាងក្រោមត្រូវបានកំណត់ទៅកំណែមូលដ្ឋានដែលបានពិនិត្យ
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`មិនមែនទៅកាន់សាខាដែលផ្លាស់ប្តូរឥតឈប់ឈរទេ។

| ការរកឃើញ | ភស្តុតាងដើម | ដំណោះស្រាយ និងភស្តុតាង |
| --- | --- | --- |
| 07-01៖ អ្នកប្រើប្រាស់ និងលទ្ធផលជាលេខដែលគ្មានប្រភពយោង | [លទ្ធផលជំនួយ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) អះអាងថាកាត់បន្ថយថ្លៃដើម 30% និងបង្កើនភាពស្របគ្នា 45%; [លទ្ធផលហិរញ្ញវត្ថុ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) អះអាងថាការដាក់ពង្រាយលឿនជាងមុន 40%។ មិនមានការសិក្សា ការបញ្ជាក់អតិថិជន សំណុំទិន្នន័យ ឬវិធីសាស្ត្រវាស់វែងភ្ជាប់មកជាមួយតួលេខទាំងនេះទេ។ | **មិនបានផ្ទៀងផ្ទាត់**, មិនមែនជាលទ្ធផលដែលបានវាស់វែងទេ។ [README.md](README.md) ឥឡូវនេះកំណត់ថាសេណារីយ៉ូទាំងនេះត្រូវបានបង្កើតឡើង រក្សាមេរៀនក្នុងវិស័យរបស់វា និងបញ្ជាក់ពីរបៀបដែលអាចវាស់វែងលទ្ធផលបាន។ មិនមានការអះអាងតួលេខសមិទ្ធផលជំនួសទេ។ |
| 07-02៖ អត្ថបទកូដ Python មិនមែនជាឧទាហរណ៍ SDK ផ្លូវការដែលអាចដំណើរការបានទេ | [ការនាំចូល និងកម្មវិធីដោះស្រាយដើម](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ប្រើ `modelcontextprotocol.create_server`, `ServerConfig`និងកម្មវិធីដោះស្រាយកម្មវិធីដែលមិនបានកំណត់។ ក្នុងបរិស្ថាន SDK ផ្លូវការស្អាត `find_spec("modelcontextprotocol")` បាន `None`; `mcp.server.mcpserver.MCPServer` នាំចូលដោយជោគជ័យ។ | បានជំនួសដោយ [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) និង [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)ផ្អែកលើ [ឧទាហរណ៍ចុះបញ្ជីផ្លូវការ](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)បូកនឹងការធ្វើតេស្ត stdio ជាក់ស្តែង។ |
| 07-03៖ អត្ថបទផ្នែកថែទាំសុខភាព និងការធានាអំពីការអនុលោមខ្វះមូលដ្ឋានដែលអាចដំណើរការបាន | [C ដើម# អត្ថបទកូដ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ប្រើ `MCPHostClient`, `EncryptionLevel.Medical`និង `HIPAACompliantAuthProvider` ដោយគ្មានការអនុវត្តគម្រោងកញ្ចប់/បន្ទាប់មកអះអាងថាអនុលោមតាម HIPAA ទាំងស្រុង។ | បានជំនួសដោយឧបករណ៍យោងផ្នែកថែទាំសុខភាពសំយោគដែលបានដំណើរការសាកល្បង។ អត្ថប្រយោជន៍ផ្នែកព្យាបាល និងការអនុលោមនៅតែ **មិនបានផ្ទៀងផ្ទាត់**; មិនបានធ្វើការវាយតម្លៃផ្នែកព្យាបាល ឬច្បាប់ទេ។ មិនមានការអះអាងថាអត្ថបទកូដដែលបានដកចេញត្រូវបានចងក្រងទេ។ |
| 07-04៖ អត្ថបទកូដផ្នែកហិរញ្ញវត្ថុខ្វះការអនុវត្តដែលអាចដំណើរការបាន | [អត្ថបទកូដ Java ដើម](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) យោងទៅកាន់ `org.mcp`, `SOCCompliantAccessControl`និងអ្នកផ្គត់ផ្គង់ជាក់លាក់របស់កម្មវិធី ដោយគ្មានកូដប្រភព ឬឯកសារបង្ហាញការបង្កើត។ | បានជំនួសដោយនព្វន្ធទសភាគដែលមានដែនកំណត់លើ MCP។ ការធ្វើតេស្តគ្របដណ្តប់លទ្ធផលដែលគេស្គាល់ សូន្យ/ប្រូបាប៊ីលីតេពេញលេញ និងការស្ដារឡើងវិញ កម្រិតអតិបរមានៃការប្រឈម ហើយការបង្គត់កន្លះសេន និងធាតុបញ្ចូលមិនត្រឹមត្រូវ។ ការចងក្រង Java នៃអត្ថបទកូដចាស់គឺ **មិនបានផ្ទៀងផ្ទាត់**; មិនមានគម្រោង Java ពេញលេញនៅក្នុងម៉ូឌុលនេះទេ។ |
| 07-05៖ ឧទាហរណ៍ Playwright និង Azure ដែលបានស្ថាបនាឡើងវិញ មិនមែនជាការអនុវត្តដែលអាចប្រតិបត្តិបានពីអ្នកបោះពុម្ពផ្សាយទេ | [កូដកម្មវិធីរុករកដើម](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ប្រើ `createServer` ពី `modelcontextprotocol`; [ផ្នែក Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) បង្ហាញការបង្ហោះដែលគ្រប់គ្រងដោយសេវាកម្ម និង `mcp.microsoft.com/v1` ធនធានផ្ទាល់ខ្លួន ដោយគ្មានការអនុវត្ត។ | បានជំនួសដោយតំណភ្ជាប់ប្រភពរបស់អ្នកបោះពុម្ពផ្សាយ និងព្រំដែនពិសោធន៍ជាក់ស្តែង។ ប្រភព [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) បញ្ជាក់កញ្ចប់ជាក់ស្តែងរបស់វា។ ប្រភព [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) បែងចែកឧបករណ៍សេវាកម្មពីការបង្ហោះពីចម្ងាយ។ មិនបានដំណើរការការអនុវត្តខាងក្រៅទាំងពីរទេ។ |
| 07-06៖ សេចក្ដីណែនាំដំឡើងមានកញ្ចប់មិនត្រូវគ្នា និងការណែនាំម៉ាស៊ីនចាស់ | [មគ្គុទ្ទេសក៍អ្នកផ្គត់ផ្គង់ដើម](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) បញ្ជូនការកំណត់រចនាសម្ព័ន្ធ VS Code ទៅកាន់ `settings.json`; បន្ទាត់ 278, 319 និង 338 បង្កប់ឈ្មោះកញ្ចប់ MarkItDown, Playwright និង Dev Box ចាស់។ | [មគ្គុទ្ទេសក៍ដែលបានកែសម្រួល](microsoft-mcp-servers.md) ភ្ជាប់ទៅការណែនាំម៉ាស៊ីនបច្ចុប្បន្ន និងភស្តុតាងរបស់អ្នកបោះពុម្ពផ្សាយដែលបានកំណែ។ អត្តសញ្ញាណដែលបានចងក្រងត្រឹមត្រូវគឺ Python `markitdown-mcp`, npm `@playwright/mcp`និងដែលមានក្នុងបញ្ជីថត `@microsoft/devbox-mcp`។ ការដំឡើងនៅតែ **មិនបានផ្ទៀងផ្ទាត់**; ពាក្យបញ្ជាចុចម្ដងដែលគ្មានការកំណត់កំណែត្រូវបានដកចេញ ជំនួសឱ្យការជំនួសដោយមិនប្រាប់។ |
| 07-07៖ ពាក្យបញ្ជា Foundry ចាស់មិនមែនជាការណែនាំសម្រាប់សេវាកម្មបច្ចុប្បន្នទេ | [ការដំឡើង Foundry ដើម](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ដំឡើងការអនុវត្តផ្អែកលើ Git ដែលស្ថិតក្នុងដំណាក់កាលពិសោធន៍។ | សេចក្តីជូនដំណឹងរបស់ [អ្នកបោះពុម្ពផ្សាយ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) បញ្ជាក់ច្បាស់ថាព័ត៌មាននោះហួសសម័យ ហើយណែនាំអ្នកអានទៅកាន់ការមើលសាកល្បងពីចម្ងាយ។ ឥឡូវនេះមគ្គុទ្ទេសក៍រក្សាភាពខុសគ្នានេះ។ ភាពមាននៃការមើលសាកល្បង និងការគាំទ្រពិធីការនៅតែ **មិនបានផ្ទៀងផ្ទាត់**. |
| 07-08៖ ការពិពណ៌នាម៉ាស៊ីនមេខាងក្រៅអះអាងលើសពីភាពឆបគ្នា និងលទ្ធផល | [ទិដ្ឋភាពទូទៅដើម](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) អះអាងពីផលប៉ះពាល់ជាក់ស្តែងដោយគ្មានការវាស់វែង; [រឿងរ៉ាវពីកម្មវិធីរុករក](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) អះអាងថាការធ្វើតេស្តដែលបានបង្កើតបានជោគជ័យតាំងពីការដំណើរការដំបូង ដោយគ្មានវត្ថុប្រតិបត្តិ។ | រាល់ការរួមបញ្ចូលខាងក្រៅឥឡូវនេះមានព្រំដែន **មិនបានផ្ទៀងផ្ទាត់** ពិធីការ/និងការប្រតិបត្តិជាក់លាក់។ ការពិពណ៌នាប្រភពមិនមែនជាលទ្ធផលនៃការរកឃើញ វិញ្ញាបនបត្រសុវត្ថិភាព ឬភស្តុតាងផលិតភាពដែលបានវាស់វែងទេ។ ការយោងប្លុក SQL ដែលមិនអាចរកបាន និងរឿងរ៉ាវគ្មានការគាំទ្រត្រូវបានដកចេញ។ |

ទាំងនេះជាការរកឃើញអំពីឯកសារ និងភាពអាចបង្កើតឡើងវិញបាននៃគំរូ។ កំណត់ត្រានេះ
មិនបង្ហោះព័ត៌មានអំពីភាពងាយរងគ្រោះឯកជន ឬអះអាងថាបានធ្វើការវាយតម្លៃ
សុវត្ថិភាពយ៉ាងទូលំទូលាយទេ។

## ប្រភព និងការត្រួតពិនិត្យកំណែ

អាសយដ្ឋាន URL របស់ [លក្ខណៈបច្ចេកទេសចុងក្រោយបំផុត](https://modelcontextprotocol.io/specification/latest)
បានបញ្ជូនបន្តទៅកាន់ `2026-07-28.md` ក្នុងអំឡុងពេលពិនិត្យនេះ។ កំណត់ហេតុផ្លាស់ប្តូរតាមកំណែ
[ដែលបានកំណត់កំណែ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
កំណត់សំណើគ្មានស្ថានភាព ការរកឃើញ ទិន្នន័យមេតាលទ្ធផល វាលឃ្លាំងសម្ងាត់ និង
ការផ្លាស់ប្តូរកូដកំហុសដែលបានប្រើក្នុងការធ្វើតេស្ត។

ស្លាក SDK Python ផ្លូវការ `v2.3.0` ត្រូវបានកំណត់តាមរយៈ Git reference API របស់ GitHub
ទៅកាន់ commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
កញ្ចប់ដែលបានដំឡើងបង្ហាញកំណែ `2.3.0`។ តំណប្រភពសម្រាប់ការចុះបញ្ជី សំណើសួរ
ការរកឃើញ និងការទទួលយកមាននៅក្នុង [README របស់គំរូ](samples/python/README.md).
ឯកសារទិន្នន័យដែន និងរូបមន្តគឺជាកូដបង្រៀនដើម។

ការពិពណ៌នាសមត្ថភាពខាងក្រៅត្រូវបានផ្ទៀងផ្ទាត់ជាមួយប្រភពអ្នកបោះពុម្ពផ្សាយទាំងនេះ៖

| ឃ្លាំងអ្នកបោះពុម្ពផ្សាយ | កំណែដែលបានពិនិត្យ | ប្រភព |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ថត](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) និង [README របស់ Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README របស់ MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [សេចក្តីជូនដំណឹងអំពីការបញ្ឈប់](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

ការពិពណ៌នា Dev Box, SQL និង Microsoft 365 Agents Toolkit យោងតាម
ថត Microsoft មិនមែនការពិនិត្យមើលការអនុវត្តរបស់ពួកវាទេ។
មិនមានការអះអាងថាបានដំណើរការការរួមបញ្ចូលខាងក្រៅទាំងដប់ទេ។

## បង្កើតការត្រួតពិនិត្យមូលដ្ឋានឡើងវិញ

ពីថតឫសគល់របស់ឃ្លាំងក្នុង PowerShell៖

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

ក្នុងការដំណើរការដែលបានកត់ត្រា បរិស្ថាននិម្មិតត្រូវបានដាក់ក្នុងកន្លែង
ផ្ទុកវត្ថុសម័យ ជំនួសឱ្យការដាក់បញ្ចូលក្នុងឃ្លាំង។ ពាក្យបញ្ជាបានប្រើ
ឯកសារប្រតិបត្តិ Python ដែលមានផ្លូវដាច់ខាតរបស់បរិស្ថាននោះ; កំណែដែលប្រើ
ផ្លូវទាក់ទងខាងលើគឺជាលំហូរការងារសមមូលសម្រាប់អ្នករួមចំណែក។

| ការត្រួតពិនិត្យ | លទ្ធផលដែលបានសង្កេត |
| --- | --- |
| បរិស្ថានពេលដំណើរការ | Windows x64, CPython `3.13.17` |
| ការស្ដារភាពអាស្រ័យថ្មី | ចេញ 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ចេញ 0; `No broken requirements found.` |
| ការចងក្រង Python | ចេញ 0 |
| Pytest | ចេញ 0; `9 passed` |
| ម៉ាស៊ីនភ្ញៀវដែលបានចងក្រងក្នុងឯកសារ | ចេញ 0; វាលដែលបានសង្កេតខាងក្រោម |
| ការត្រួតពិនិត្យ Markdown | ចេញ 0; CLI `0.24.2`, ម៉ាស៊ីន `0.42.2` |

វាលម៉ាស៊ីនភ្ញៀវដែលបានសង្កេត (ដកស្រង់ មិនមែនលទ្ធផលទាំងស្រុងទេ):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ការ [ធ្វើតេស្តសមាហរណកម្ម](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) បញ្ជាក់ថា៖

- ការរកឃើញជាក់ស្តែងពីម៉ាស៊ីនមេ ដោយបិទឃ្លាំងសម្ងាត់ បន្ទាប់មកពិនិត្យ
  សមត្ថភាពតាមប្រភេទ ឧបករណ៍ ធនធាន និងសំណើសួរ។
- ប្រធានបទជំនួយទាំងពីរ និងសញ្ញាសម្គាល់ពិនិត្យដោយមនុស្ស ឯកសារទិន្នន័យថែទាំសុខភាពថេរ
  និង `"12.00"` លទ្ធផលខាតបង់ដែលរំពឹងទុក។
- ករណីព្រំដែនហិរញ្ញវត្ថុចំនួនប្រាំ រួមទាំងប្រូបាប៊ីលីតេសូន្យ/ព្រំដែនខាតបង់ពេញលេញ កម្រិតអតិបរមានៃ
  ការប្រឈម និងឥរិយាបថបង្គត់ឡើងពាក់កណ្តាលនៅតម្លៃកន្លះសេន។
- កំហុសជាក់លាក់សម្រាប់/អាគុយម៉ង់ឯកសារទិន្នន័យដែលបាត់ និងតម្លៃហិរញ្ញវត្ថុមិនត្រឹមត្រូវចំនួនដប់បួន
  រួមទាំងតម្លៃមិនមែនលេខកំណត់ តម្លៃអវិជ្ជមាន ក្រៅដែន
  ភាពជាក់លាក់លើសកំណត់ ប្រភេទខុស សញ្ញាវិទ្យាសាស្ត្រ និងធាតុបញ្ចូលមានបន្ទាត់ថ្មីខាងចុង។
- JSON-RPC សម្រាប់ធនធានដែលបាត់ `-32602`.
- ម៉ាស៊ីនភ្ញៀវដែលបានចងក្រងក្នុងឯកសារពេញលេញជាដំណើរការដាច់ដោយឡែក។
- ការរកឃើញ និងការរាយបញ្ជី stdio ទម្រង់ដើម **ដោយគ្មានការចាប់ផ្ដើម**, តម្រូវឱ្យមានលទ្ធផល
  និងវាលឃ្លាំងសម្ងាត់ ទិន្នន័យមេតាអត្តសញ្ញាណម៉ាស៊ីនមេ និងកំណែដែលមិនគាំទ្រ `-32022`.

សំណើទម្រង់ដើមមិនពឹងផ្អែកលើការបំប្លែងស៊េរីរបស់ម៉ាស៊ីនភ្ញៀវកម្រិតខ្ពស់ទេ។
នេះមិនមែនជាការធ្វើតេស្តអនុលោមតាមពិធីការដ៏ទូលំទូលាយទេ។

## ការត្រួតពិនិត្យដោយ CLI Inspector ឯករាជ្យ

នៅថ្ងៃទី 2026-12-03, CLI Inspector ផ្លូវការបានរាយការណ៍កំណែ `2.17.0` និង
បានរាយឧបករណ៍របស់ម៉ាស៊ីនមេថ្មីដោយជោគជ័យ និងហៅវាក្នុង **របៀប** ទំនើប។
ការទាញយកកូដប្រភពសម្រាប់អានតែប៉ុណ្ណោះត្រូវបានផ្ទៀងផ្ទាត់នៅ
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js បានរាយការណ៍ `v26.14.0`។ នេះជាភស្តុតាងសម្រាប់ **CLI ដែលបានបង្កើតពីប្រភពកូដ**,
មិនមែនកញ្ចប់ npm ដែលបានបោះពុម្ព ចំណុចប្រទាក់អ្នកប្រើកម្មវិធីរុករក ឬការត្រួតពិនិត្យមែកធាង Inspector ទេ។

ការហៅទាំងពីរបញ្ចប់ដោយលេខសូន្យ។ `tools/list` បានត្រឡប់ឧបករណ៍ចំនួនបី៖
`lookup_support_article`, `get_training_case`, និង `estimate_demo_expected_loss`.
ការហៅ `estimate_demo_expected_loss` បានត្រឡប់ `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, និង `formula_version="demo-el-v1"`.

ពាក្យបញ្ជាខាងក្រោមប្រើបរិស្ថាន Python ដូចខាងលើ។ កំណត់ `$node` ជា
ឯកសារប្រតិបត្តិ Node `$inspector` ទៅជា
`clients\cli\build\index.js`របស់កំណែបង្កើតពីប្រភពកូដ និង `$artifacts` ទៅកាន់ថតសាកល្បងឯកជនដែលមានរួច
ដែលមាន `inspector-client.json` ជាមួយ `{}`។ ការកំណត់រចនាសម្ព័ន្ធ និងស្ថានភាពនៅតែស្ថិត
ក្នុងថតសាកល្បងនោះ មិនមែនក្នុងការកំណត់ Inspector របស់អ្នកប្រើផ្សេងទេ។

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` រក្សាទុកធាតុបញ្ចូលទសភាគជាខ្សែអក្សរ ជំនួសឱ្យការពឹងផ្អែកលើការបង្ខំប្រភេទ
គន្លឹះ/តម្លៃ។ ពាក្យបញ្ជានីមួយៗបើកដំណើរការម៉ាស៊ីនមេ stdio ផ្ទាល់ខ្លួន។
ការដំណើរការដែលបានកត់ត្រាទុកឯកសារ JSON លទ្ធផលពេញលេញ បូកនឹង
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, និង
`module07-inspector-loss.stderr.log` ក្នុងកន្លែងផ្ទុកវត្ថុសម័យ។ លទ្ធផលដែលបានញែក
ត្រូវបានពិនិត្យថាមានឧបករណ៍ចំនួនបីជាក់លាក់ និងលទ្ធផលសំយោគដែលជោគជ័យ
នៃ `"12.00"`.

នេះបន្ថែមភស្តុតាងឆ្លងម៉ាស៊ីនភ្ញៀវសម្រាប់តែម៉ាស៊ីនមេមូលដ្ឋានប៉ុណ្ណោះ។ វាមិនផ្ទៀងផ្ទាត់
ការរួមបញ្ចូលខាងក្រៅ HTTP លំហូរការងារ UI ឬការអនុលោមពិធីការពេញលេញទេ។

## ដែនកំណត់ និងការផ្ទៀងផ្ទាត់បន្ត

**មិនបានផ្ទៀងផ្ទាត់:** ការដឹកជញ្ជូន HTTP និងបឋមកថា ការអនុញ្ញាត OAuth ពីចម្ងាយ/ការដាក់ពង្រាយលើពពក
លំហូរការងារកម្មវិធីរុករក ការរួមបញ្ចូល EHR/មូលដ្ឋានទិន្នន័យ ការហៅអ្នកផ្គត់ផ្គង់
ប្រសិទ្ធភាពផ្នែកព្យាបាល សុពលភាពនៃគំរូហានិភ័យ ការអនុលោម កំណែ
ម៉ាស៊ីនមេខាងក្រៅ ការប្រតិបត្តិមិនមែន Windows និងកំណែពេលដំណើរការផ្សេងពី CPython
`3.13.17`។ គ្មានចំណុចណាមួយត្រូវការដោយ ឬត្រូវបានសាកល្បងក្នុងការធ្វើតេស្តឯកសារទិន្នន័យមូលដ្ឋានទេ។

ភាពអាស្រ័យត្រូវបានកំណត់កំណែដោយផ្ទាល់ មិនមែនជាឯកសារចាក់សោភាពអាស្រ័យបន្តពេញលេញទេ។
ភាពមានកញ្ចប់នាពេលអនាគត និងការស្ដារឡើងវិញពីបរិស្ថានស្អាតនាពេលអនាគត ត្រូវការភស្តុតាងថ្មី។
ការឆ្លងកាត់ការត្រួតពិនិត្យទាំងនេះមិនបញ្ជាក់ពីភាពទាន់សម័យ ឬសុវត្ថិភាពនាពេលអនាគតទេ។

កិច្ចសន្យាផ្ទៀងផ្ទាត់រួមមាន `requirements-test.txt`, ពាក្យបញ្ជា pytest
ខាងលើ និងពាក្យបញ្ជាម៉ាស៊ីនភ្ញៀវដែលបានចងក្រងក្នុងឯកសារ។ វាត្រូវបានផ្ដល់ជូន
ម្ចាស់ CI ឫសគល់ដែលសម្របសម្រួល; ការផ្លាស់ប្តូរត្រឹមម៉ូឌុលនេះមិនកែសម្រួលលំហូរការងារឫសគល់
ឬអះអាងថាលំហូរការងារទាំងនោះបានដំណើរការទេ។

ការផ្លាស់ប្តូរភាសាអង់គ្លេសដែលត្រូវការការបកប្រែស្វ័យប្រវត្តិឡើងវិញជាធម្មតា៖
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, និង
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
គ្មានឯកសារនៅក្រោម `translations/` ឬ `translated_images/` ត្រូវបានផ្លាស់ប្តូរទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->