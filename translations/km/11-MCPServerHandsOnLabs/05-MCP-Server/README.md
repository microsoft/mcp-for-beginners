# ការអនុវត្ត MCP server

មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ប្រើ CPython **3.13.17**, **mcp 2.3.0**, និង Inspector ជាជម្រើស **2.18.0**.
កូដ [ប្រភពរួម](../../../../11-MCPServerHandsOnLabs/solution/server.py) ប្រើ
កម្រិតខ្ពស់ `MCPServer` class ផ្លូវការរបស់ SDK។
ទុកពេល 45–90 នាទី ដោយមិនរាប់បញ្ចូលការដំឡើង។ បញ្ចប់ [lab 04](../04-Database/README.md)
ហើយកំណត់រចនាសម្ព័ន្ធការចូល database ដែលមានសិទ្ធិកំណត់ ដើម្បីដំណើរការ client ពិត។
ការធ្វើតេស្ត protocol ក្រៅបណ្តាញត្រូវការ [ការដំឡើងក្នុងម៉ាស៊ីនមូលដ្ឋាន](../solution/README.md#run-without-external-services).

## គោលបំណងនៃការសិក្សា

- បង្កើត MCP server ដែលមានរចនាសម្ព័ន្ធល្អ ដោយប្រើ SDK ផ្លូវការបច្ចុប្បន្ន។
- រួមបញ្ចូល connection pooling និងការដោះស្រាយកំហុសយ៉ាងច្បាស់លាស់។
- បង្កើត tools សម្រាប់ពិនិត្យ schema និងប្រតិបត្តិសំណួរ។
- កំណត់វិសាលភាពបរិបទ RLS ឱ្យមានត្រឹមប្រតិបត្តិការតែមួយ។
- បន្ថែមការត្រួតពិនិត្យសុខភាព និង observability។
- ធ្វើតេស្តក្នុងម៉ាស៊ីនមូលដ្ឋាន ហើយភ្ជាប់ទៅ host VS Code ដែលឆបគ្នា។

## ស្វែងយល់ពីឫសគល់នៃការផ្គុំសមាសភាគ

រោងចក្រ [server](../../../../11-MCPServerHandsOnLabs/solution/server.py) ទទួលយក `Repository`មួយ និង
`Embedder`មួយទៀត ហើយនិង `Principal`ដែលទុកចិត្ត។ វាចុះឈ្មោះ tools ចំនួនប្រាំតាមលំដាប់ថេរ។
កូដ `main` សម្រាប់ production បង្កើត dependency ទាំងនោះក្នុង SDK lifespan;
ការធ្វើតេស្តបញ្ចូលព្រំដែនខាងក្រៅ ប៉ុន្តែនៅតែប្រើ SDK router ពិត។

ការនាំចូលសំខាន់ពីរ ដែលចម្លងពីប្រភពកូដដែលបានធ្វើតេស្ត គឺ៖

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` មានវិសាលភាពកំណត់ត្រឹម request មួយ។ វាផ្ដល់ metadata protocol បច្ចុប្បន្ន និងការឆ្លើយតប
MRTR សម្រាប់ input។ វាមិនមែនជាកន្លែងសម្រាប់រក្សាទុកជម្រើស/store របស់អ្នកប្រើ សម្រាប់
ការហៅនៅពេលអនាគតទេ ហើយ helper សម្រាប់ការជូនដំណឹងអំពីកំណត់ហេតុ protocol របស់វាត្រូវបានលែងប្រើនៅ
2026-07-28; សូមកត់កំណត់ហេតុតាមរយៈ `logging` module របស់ Python ទៅកាន់ stderr ជំនួសវិញ។

`dependencies` នៅក្នុង [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) បើក និងបិទ
pool, Entra credential និង HTTP client ជា async។ នៅពេលចាប់ផ្ដើម វាបដិសេធតួនាទី superuser និង
`BYPASSRLS` តួនាទី runtime។ អនុវត្តតាម [lab 04](../04-Database/README.md) ដើម្បីធានាថា
តួនាទីនេះក៏មិនមែនជាម្ចាស់ ហើយមានតែសិទ្ធិដែលបានកំណត់ប៉ុណ្ណោះ។

## ស្វែងរកមុនពេលហៅ tools

ដំណើរការ [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)មិនមែនលំដាប់ចាប់ផ្ដើមបែបចាស់ទេ។
វាប្រើ `Client(..., mode="2026-07-28")` ហើយផ្ញើជាក់លាក់
`client.session.send_discover("2026-07-28")` មុនពេល `client.call_tool`.
វាផ្ទៀងផ្ទាត់ការឆ្លើយតបដោយប្រើ `types.DiscoverResult.model_validate`យកលទ្ធផលនោះមកប្រើ ហើយ
ពិនិត្យថា `client.session.protocol_version` គឺ `2026-07-28`.
នៅក្នុង SDK 2.3.0 របៀប fixed ផ្ទុកទិន្នន័យ discovery សិប្បនិម្មិតជាមុន៖ ការហៅ
`client.session.discover()` តែមួយអាចត្រឡប់ cache នោះវិញ ដោយមិនទាក់ទងទៅ
server។ ការផ្ញើ request នេះដោយច្បាស់លាស់ បញ្ជាក់ថា server ពិតជាគាំទ្រវា។

SDK បង្កើត metadata ដែលបានបម្រុងទុកសម្រាប់ request នីមួយៗ ហើយបម្លែង
snake_case fields របស់ Python ទៅជាឈ្មោះ protocol។ ការឆ្លើយតប wire ដែលជោគជ័យមាន
`resultType: "complete"`; ការឆ្លើយតប MRTR មាន `resultType: "input_required"`.
កំណែដែលមិនគាំទ្រនឹងបរាជ័យដោយ `-32022`ដូចដែលបានឃើញក្នុងការធ្វើតេស្ត wire។

កុំបន្ថែមជម្រើសចាប់ផ្ដើម/session សម្រាប់ connection។ អាគុយម៉ង់ store និងកាលបរិច្ឆេទ
ជាផ្នែកនៃ request នីមួយៗ។ កម្មវិធីនេះប្រើ stdio ដោយចេតនាសម្រាប់លំហាត់ក្នុងម៉ាស៊ីនមូលដ្ឋាន;
Streamable HTTP ពីចម្ងាយត្រូវការព្រំដែន
[សម្រាប់ការផ្ទៀងផ្ទាត់សិទ្ធិដោយឡែក](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## ដំណើរការកម្មវិធី

បញ្ចប់ [ការដំឡើង](../solution/README.md) ហើយរៀបចំ database ជាមុន។
ពី `solution`ដោយផ្ដល់តម្លៃ environment ដែលទុកចិត្ត៖

```powershell
.\.venv\Scripts\python.exe client.py
```

វាបើក server ជា child process ស្វែងរកវា ហើយស្នើសុំរបាយការណ៍
Seattle សម្រាប់ `[2026-01-01, 2027-01-01)`។ ជាមួយទិន្នន័យ seed សិប្បនិម្មិត
របាយការណ៍មាន Rain jacket ចំនួនពីរ និងប្រាក់ចំណូល `"160.00"`។ កំហុសធ្វើឱ្យ
client បរាជ័យ ជំនួសឱ្យការបង្ហាញលទ្ធផល «ជោគជ័យ» ដែលទទេ។

ដើម្បីអនុញ្ញាតឱ្យ host ផ្សេងបើកដំណើរការ process នេះ សូមកំណត់រចនាសម្ព័ន្ធឱ្យវាប្រតិបត្តិ `server.py`
ដោយប្រើ virtual environment ដូចគ្នា។ កុំបោះពុម្ពបដា ឬព័ត៌មានវិភាគបញ្ហាដោយដៃ
ទៅ stdout ឡើយ; stdio transport គ្រប់គ្រង stdout។ ការកត់កំណត់ហេតុប្រើ stderr។

## ពិនិត្យសុខភាព និងកំហុស

`health(store_id)` ផ្ទៀងផ្ទាត់ store និងពិនិត្យ database ដោយប្រើផ្លូវដូចគ្នាដែលមាន
វិសាលភាពតាម transaction ដូច tools ទិន្នន័យ។ វាមិនមែនជា endpoint សម្រាប់ការគ្រប់គ្រងសាធារណៈដែលគ្មានការផ្ទៀងផ្ទាត់
សិទ្ធិនោះទេ។ `schema(store_id)` ត្រឡប់ metadata របស់តារាង/និងជួរឈរ
ដែលតួនាទីមានសិទ្ធិកំណត់អាចមើលឃើញ មិនមែនមាតិកានៃកំណត់ត្រាអតិថិជនទេ។

ដំណើរការការធ្វើតេស្ត protocol ក្រៅបណ្តាញ មុនពេលភ្ជាប់សេវាខាងក្រៅ៖

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

ការធ្វើតេស្តដំណើរការ tool នីមួយៗតាមរយៈ routing របស់ SDK ផ្លូវការ ហើយពិនិត្យ raw
stdio protocol ដោយឯករាជ្យ។ វាមិនបញ្ជាក់ពីភាពរួចរាល់នៃ database ផ្ទាល់ទេ។

## អនុវត្ត

តាមដាន `sales_summary` decorator, schema, ការផ្ទៀងផ្ទាត់ argument, ការត្រួតពិនិត្យ principal
ការហៅ repository និងលទ្ធផលដែលបាន serialize។ ពី `solution`សូមដំណើរការ
ការធ្វើតេស្តសំណើមិនត្រឹមត្រូវដែលមានស្រាប់៖

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

ពិនិត្យករណីចន្លោះកាលបរិច្ឆេទរបស់វា ហើយបញ្ជាក់ថាការធ្វើតេស្តអះអាងថាគ្មានការហៅ dependency ណាមួយទេ។
ប្រៀបធៀបកំហុស tool ជាមួយកំហុស protocol សម្រាប់ revision ដែលមិនគាំទ្រ។

ពិនិត្យការយល់ដឹងរបស់អ្នក៖ ចន្លោះកាលបរិច្ឆេទមិនត្រឹមត្រូវគឺជាកំហុស tool; កំណែ
protocol ដែលមិនគាំទ្រត្រូវបានបដិសេធនៅព្រំដែន protocol ដោយ `-32022`.

## អ្វីដែលអ្នកបានរៀន

SDK ផ្ដល់មេកានិច protocol; កូដកម្មវិធីផ្ដល់
ប្រតិបត្តិការ និងការផ្ទៀងផ្ទាត់សិទ្ធិដែលមានដែនកំណត់។ [មុន៖ ការរចនា database](../04-Database/README.md) |
[បន្ទាប់៖ ការអភិវឌ្ឍ tool](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->