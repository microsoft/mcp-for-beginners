# ការធ្វើតេស្ត និងបំបាត់កំហុស

មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** មធ្យម។ **ការប៉ាន់ស្មានពេលវេលា:** 45–90 នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំ។
**តម្រូវការជាមុន:** [Inspector](../13-mcp-inspector/README.md) និងផ្នែកសុវត្ថិភាព
ដែលបានពិពណ៌នាក្នុង [ផ្លូវសិក្សា](../README.md#your-learning-path).

**ដំណើរសិក្សា:**
[មុន៖ Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[បន្ទាប់៖ Deployment](../09-deployment/README.md).

មុននឹងចាប់ផ្តើមធ្វើតេស្តម៉ាស៊ីនមេ MCP របស់អ្នក វាសំខាន់ណាស់ដែលត្រូវយល់អំពីឧបករណ៍ដែលមាន និងវិធីសាស្ត្រល្អបំផុតសម្រាប់បំបាត់កំហុស។ ការធ្វើតេស្តប្រកបដោយប្រសិទ្ធភាពធានាថាម៉ាស៊ីនមេរបស់អ្នកដំណើរការដូចការរំពឹងទុក ហើយជួយឱ្យអ្នកកំណត់អត្តសញ្ញាណ និងដោះស្រាយបញ្ហាបានយ៉ាងឆាប់រហ័ស។ ផ្នែកខាងក្រោមនេះរៀបរាប់អំពីវិធីសាស្ត្រដែលបានណែនាំសម្រាប់ផ្ទៀងផ្ទាត់ការអនុវត្ត MCP របស់អ្នក។

## ទិដ្ឋភាពទូទៅ

មេរៀននេះនិយាយអំពីរបៀបជ្រើសរើសវិធីសាស្ត្រធ្វើតេស្តដែលសមស្រប និងឧបករណ៍ធ្វើតេស្តដែលមានប្រសិទ្ធភាពបំផុត។

ច្រកត្រួតពិនិត្យ upstream ដែលបានកំណត់ [ច្រកត្រួតពិនិត្យ upstream ដែលបានកំណត់](../../.github/conformance/README.md) ឥឡូវនេះធ្វើតេស្ត
តួនាទីទាំងពីរ៖ សេណារីយ៉ូម៉ាស៊ីនមេចំនួន 37 ដែលតម្រូវឱ្យមាន និងសេណារីយ៉ូអតិថិជន Python SDK ចំនួន 32 ដែលតម្រូវឱ្យមាន
ជាមួយនឹងការត្រួតពិនិត្យអវិជ្ជមាន និងភស្តុតាង wire ដែលបានរក្សាទុក។ ការដំណើរការ
ម៉ាស៊ីនមេដែលយោងតាម baseline នៅតែរាយការណ៍ពីបញ្ហាដែលដឹងរួចហើយរបស់វា; វាមិនមែនជាការផ្ទៀងផ្ទាត់អនុលោមតាមស្តង់ដារដែលគ្មានបញ្ហានោះទេ។
ច្រកត្រួតពិនិត្យអតិថិជនមិនមាន baseline នៃការបរាជ័យទេ ហើយករណីលើកលែង legacy-mock ដែលបានកត់ត្រា
មិនមែនជាភស្តុតាង wire ខែកក្កដាទេ។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពណ៌នាវិធីសាស្ត្រផ្សេងៗសម្រាប់ការធ្វើតេស្ត។
- ប្រើឧបករណ៍ផ្សេងៗដើម្បីធ្វើតេស្តកូដរបស់អ្នកប្រកបដោយប្រសិទ្ធភាព។


## ការធ្វើតេស្តម៉ាស៊ីនមេ MCP

MCP ផ្តល់ឧបករណ៍ដើម្បីជួយអ្នកធ្វើតេស្ត និងបំបាត់កំហុសម៉ាស៊ីនមេរបស់អ្នក៖

- **MCP Inspector**: ឧបករណ៍បន្ទាត់ពាក្យបញ្ជាដែលអាចដំណើរការបានទាំងជាឧបករណ៍ CLI និងជាឧបករណ៍ដែលមានចំណុចប្រទាក់មើលឃើញ។
- **ការធ្វើតេស្តដោយដៃ**: អ្នកអាចប្រើឧបករណ៍ដូចជា curl ដើម្បីផ្ញើសំណើតាមបណ្ដាញ ប៉ុន្តែឧបករណ៍ណាក៏ដោយដែលអាចប្រើ HTTP បានក៏អាចប្រើបានដែរ។
- **ការធ្វើតេស្តឯកតា**: អ្នកអាចប្រើក្របខណ្ឌធ្វើតេស្តដែលអ្នកពេញចិត្ត ដើម្បីធ្វើតេស្តមុខងាររបស់ទាំងម៉ាស៊ីនមេ និងអតិថិជន។

### ការប្រើ MCP Inspector

Inspector ត្រូវបានបង្កើតឡើងដោយប្រើ Node.js។ ពាក្យបញ្ជា `npx` អាចទាញយកកញ្ចប់មួយ
នៅពេលដែលវាមិនទាន់មានក្នុងមូលដ្ឋានទេ; npm អាចរក្សាទុកកញ្ចប់ដែលបានទាញយកក្នុងឃ្លាំងសម្ងាត់។

ឧបករណ៍ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ជួយអ្នកឱ្យ៖

- **ស្វែងរកសមត្ថភាពរបស់ម៉ាស៊ីនមេ**: រកឃើញធនធាន ឧបករណ៍ និងប្រអប់បញ្ចូលដែលមានដោយស្វ័យប្រវត្តិ
- **ធ្វើតេស្តការប្រតិបត្តិឧបករណ៍**: សាកល្បងប៉ារ៉ាម៉ែត្រផ្សេងៗ និងមើលចម្លើយតបភ្លាមៗ
- **មើលទិន្នន័យមេតារបស់ម៉ាស៊ីនមេ**: ពិនិត្យព័ត៌មានម៉ាស៊ីនមេ ស្គីម៉ា និងការកំណត់រចនាសម្ព័ន្ធ

បង្កើត [ម៉ាស៊ីនមេ TypeScript ដំបូង](../01-first-server/solution/typescript/README.md)
ហើយដំណើរការពាក្យបញ្ជាខាងក្រោមពីថតរបស់វា៖

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ពាក្យបញ្ជានេះចាប់ផ្តើម Inspector និងម៉ាស៊ីនមេមូលដ្ឋានដែលបានជ្រើសរើស។ អនុវត្តតាម
តំណដែលបង្ហាញទៅកាន់ចំណុចប្រទាក់គេហទំព័រ ជ្រើសរើសជំនាន់ពិធីការទំនើប ហើយ
ភ្ជាប់ដើម្បីពិនិត្យឧបករណ៍ ធនធាន និងប្រអប់បញ្ចូលរបស់ម៉ាស៊ីនមេ។

រូបភាពខាងក្រោមបង្ហាញ Inspector 0.10.2 មុនពេលភ្ជាប់ទៅម៉ាស៊ីនមេមូលដ្ឋាន;
ចំណុចប្រទាក់បច្ចុប្បន្នអាចខុសគ្នា។

![Inspector ជំនាន់មុនបង្ហាញម៉ាស៊ីនមេ Node stdio ដែលមិនទាន់ភ្ជាប់។](../../../../translated_images/km/connect.141db0b2bd05f096.webp)

អ្នកក៏អាចដំណើរការឧបករណ៍នេះក្នុងរបៀប CLI បានដែរ ក្នុងករណីនោះអ្នកបន្ថែម `--cli` គុណលក្ខណៈ។ នេះជាឧទាហរណ៍នៃការដំណើរការឧបករណ៍ក្នុងរបៀប "CLI" ដែលរាយបញ្ជីឧបករណ៍ទាំងអស់នៅលើម៉ាស៊ីនមេ៖

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ប្រសិនបើ registry npm របស់អ្នកមិនអាចរកឃើញ Inspector 2.18.0 សូមប្រើ
[សេចក្តីណែនាំសម្រាប់បង្កើតពីកូដប្រភព](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ជាជម្រើស CLI តែមួយគត់។

### ការធ្វើតេស្តដោយដៃ

ក្រៅពីដំណើរការឧបករណ៍ inspector ដើម្បីធ្វើតេស្តសមត្ថភាពម៉ាស៊ីនមេ វិធីសាស្ត្រស្រដៀងគ្នាមួយទៀតគឺដំណើរការអតិថិជនដែលអាចប្រើ HTTP ដូចជា curl ជាឧទាហរណ៍។

សំណើ HTTP ទំនើបដំណើរការដោយឯករាជ្យពីគ្នា។ មិនមានការចាប់ដៃដើម្បីចាប់ផ្តើម ឬ
លេខសម្គាល់សម័យពិធីការទេ។ ចាប់ផ្តើម [ម៉ាស៊ីនមេ TypeScript ដែលមានការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវមូលដ្ឋាន](../11-simple-auth/code/basic/typescript/README.md)
នៅ `http://127.0.0.1:8000/mcp`ដោយកំណត់ `MCP_TOKEN` ទៅជាតម្លៃសម្ងាត់ដែលបង្កើតក្នុងមូលដ្ឋាន
នៅក្នុងសែលទាំងពីរ។ ឧទាហរណ៍ Bash ខាងក្រោមប្រើ curl; នៅក្នុង PowerShell,
ប្រើ `curl.exe` និងទម្រង់វាក្យសម្ព័ន្ធអថេរបរិស្ថានដែលត្រូវគ្នា។

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

លទ្ធផល wire ដែលជោគជ័យមាន `resultType: "complete"`។ ការស្វែងរក និងបញ្ជី
ក៏មានទិន្នន័យមេតាឃ្លាំងសម្ងាត់ដូចជា `ttlMs` និង `cacheScope`។ វិធីសាស្ត្រងាយស្រួលរបស់ Inspector និង SDK
អាចលុប ឬធ្វើឱ្យវាលទាំងនេះទៅជាទម្រង់ស្តង់ដារ៖ ពិនិត្យចម្លើយតបឆៅ
នៅពេលផ្ទៀងផ្ទាត់កិច្ចសន្យា wire។ កំណែដែលមិនគាំទ្រនឹងត្រឡប់កំហុស
`-32022`។ បើគ្មានព័ត៌មានសម្គាល់ខ្លួន នឹងត្រឡប់ HTTP 401; Host និង Origin ដែលត្រូវបានបដិសេធ
នឹងត្រឡប់ 403។ គំរូនេះមិនបង្ហាញ GET stream ដាច់ដោយឡែកទេ។

ប្រើ [ឈុតពិធីការ JS/TS ស្វ័យប្រវត្តិ](../tests/javascript/README.md) ដើម្បី
ត្រួតពិនិត្យកិច្ចសន្យាទាំងនេះឡើងវិញបានដោយគ្មានព័ត៌មានសម្ងាត់ cloud។

### ការធ្វើតេស្តឯកតា

បង្កើតតេស្តឯកតាសម្រាប់ឧបករណ៍ និងធនធានរបស់អ្នក ដើម្បីធានាថាវាដំណើរការដូចការរំពឹងទុក។ នេះជាកូដឧទាហរណ៍សម្រាប់ការធ្វើតេស្ត។
ដំឡើង [តម្រូវការធ្វើតេស្ត Python ដែលបានចែករំលែក](../tests/python/README.md),
រក្សាទុកឧទាហរណ៍នេះជា `test_example.py`ហើយដំណើរការវាក្នុងបរិស្ថានដូចគ្នា៖

```sh
python -m pytest -q test_example.py
```

ការដំណើរការដែលជោគជ័យនឹងរាយការណ៍ថាមានតេស្តមួយ។

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

កូដខាងលើធ្វើដូចខាងក្រោម៖

- ប្រើក្របខណ្ឌ pytest ដែលអនុញ្ញាតឱ្យអ្នកបង្កើតតេស្តជាមុខងារ និងប្រើសេចក្តីថ្លែងការណ៍ assert។
- បង្កើតម៉ាស៊ីនមេ MCP ដែលមាន `add` ឧបករណ៍។
- ប្រើ `assert` សេចក្តីថ្លែងការណ៍ដើម្បីពិនិត្យថាលក្ខខណ្ឌជាក់លាក់ត្រូវបានបំពេញ។

សម្រាប់ឧទាហរណ៍បន្ថែម សូមមើល [តេស្តវិធីសាស្ត្របញ្ជីរបស់ Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

ដោយប្រើឯកសារខាងលើ អ្នកអាចធ្វើតេស្តម៉ាស៊ីនមេរបស់អ្នក ដើម្បីធានាថាសមត្ថភាពត្រូវបានបង្កើតដូចដែលគួរតែមាន។

SDK សំខាន់ៗទាំងអស់មានផ្នែកធ្វើតេស្តស្រដៀងគ្នា ដូច្នេះអ្នកអាចកែសម្រួលឱ្យសមនឹង runtime ដែលអ្នកបានជ្រើសរើស។

### ឧបករណ៍បី សំណួរបី

លទ្ធផលពណ៌បៃតងពីឧបករណ៍មួយ មិនអាចឆ្លើយសំណួររបស់ឧបករណ៍មួយទៀតបានទេ៖

| ភស្តុតាង | សំណួរដែលវាឆ្លើយ | អ្វីដែលវាមិនអាចបញ្ជាក់បាន |
| --- | --- | --- |
| ការហៅដែលជោគជ័យក្នុង Inspector 2.18.0 | តើអតិថិជននេះអាចភ្ជាប់ទៅម៉ាស៊ីនមេនេះ ហើយទទួលបានលទ្ធផលម្តងដែរឬទេ? | តើកំណែពិធីការណាមួយបានដំណើរការ ឬម៉ាស៊ីនមេដោះស្រាយការបញ្ចូលមិនត្រឹមត្រូវយ៉ាងដូចម្តេច |
| ការស្តារកញ្ចប់ | តើកំណែ SDK ដែលបានកំណត់អាចដំឡើងបានឬទេ? | ថាកូដប្រើ API ទំនើប ឬចរចា `2026-07-28` |
| សេណារីយ៉ូអនុលោមតាមស្តង់ដារ upstream ដែលជោគជ័យ | តើម៉ាស៊ីនមេបំពេញតាមតម្រូវការជាក់លាក់មួយនៃ spec ដែរឬទេ? | ថាឧបករណ៍របស់អ្នកត្រឹមត្រូវ ឬសេណារីយ៉ូដែលអ្នកមិនបានដំណើរការនឹងជោគជ័យ |

ឃ្លាំងកូដនេះដំណើរការច្រកត្រួតពិនិត្យអនុលោមតាមស្តង់ដារ upstream ដែលបានកំណត់ក្នុង CI។
[មគ្គុទ្ទេសក៍ច្រកត្រួតពិនិត្យអនុលោមតាមស្តង់ដារ](../../.github/conformance/README.md) បញ្ជាក់យ៉ាងច្បាស់អំពី
កំណែកញ្ចប់ commit និងសេណារីយ៉ូ ហើយរួមបញ្ចូលម៉ាស៊ីនមេដែលមានកំហុសដោយចេតនា
ដែលត្រូវធ្វើឱ្យ job បរាជ័យ។ ប្រើវាជាគំរូសម្រាប់ CI របស់អ្នក៖ កំណត់
ឈុតតេស្ត កត់ត្រាសេណារីយ៉ូដែលបានដំណើរការ និងរក្សាទុក fixture អវិជ្ជមានមួយ។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីត្រូវធ្វើតេស្តអាគុយម៉ង់ឧបករណ៍មិនត្រឹមត្រូវ? វាពិនិត្យថាតើការបញ្ចូលមិនត្រឹមត្រូវបង្កើតជា
កំហុស ជាជាងត្រូវបានចាត់ទុកខុសថាជាលទ្ធផលជោគជ័យ។

## សេចក្តីសង្ខេប

ប្រើ Inspector សម្រាប់ការស្វែងយល់អន្តរកម្ម, HTTP ឆៅសម្រាប់ព័ត៌មានលម្អិត wire និង
តេស្តស្វ័យប្រវត្តិសម្រាប់ការត្រួតពិនិត្យដែលអាចធ្វើម្តងទៀតបាន។

## គំរូ 

- [ម៉ាស៊ីនគិតលេខ Java](../samples/java/calculator/README.md)
- [ម៉ាស៊ីនគិតលេខ .NET](../samples/csharp/README.md)
- [ម៉ាស៊ីនគិតលេខ JavaScript](../samples/javascript/README.md)
- [ម៉ាស៊ីនគិតលេខ TypeScript](../samples/typescript/README.md)
- [ម៉ាស៊ីនគិតលេខ Python](../samples/python/README.md)

## ធនធានបន្ថែម

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## បន្ទាប់ជាអ្វី

- បន្ទាប់៖ [Deployment](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->