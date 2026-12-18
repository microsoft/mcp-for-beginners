# ការចាប់ផ្តើមប្រើ MCP

មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្តើម។ **ការប៉ាន់ប្រមាណរយៈពេល:** ៤៥–៩០ នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំបរិស្ថាន។
**តម្រូវការជាមុន:** [គោលគំនិតស្នូល](../../01-CoreConcepts/README.md) និងមូលដ្ឋាននៃ
ការសរសេរកម្មវិធីជាភាសាដែលអ្នកបានជ្រើសរើស។

**ដំណើររៀន:** [មុន៖ គោលគំនិតស្នូល](../../01-CoreConcepts/README.md) |
[បន្ទាប់៖ បង្កើត client](../02-client/README.md).

សូមស្វាគមន៍មកកាន់ជំហានដំបូងរបស់អ្នកជាមួយ Model Context Protocol (MCP)! មិនថាអ្នកទើបចាប់ផ្តើមប្រើ MCP ឬចង់ពង្រឹងការយល់ដឹងរបស់អ្នកទេ មគ្គុទ្ទេសក៍នេះនឹងណែនាំអ្នកឆ្លងកាត់ដំណើរការរៀបចំ និងអភិវឌ្ឍសំខាន់ៗ។ អ្នកនឹងស្វែងយល់ពីរបៀបដែល MCP អាចឱ្យម៉ូដែល AI និងកម្មវិធីរួមបញ្ចូលគ្នាយ៉ាងរលូន ព្រមទាំងរៀនរៀបចំបរិស្ថានរបស់អ្នកឱ្យរួចរាល់យ៉ាងឆាប់រហ័ស ដើម្បីបង្កើត និងសាកល្បងដំណោះស្រាយដែលប្រើ MCP។

> សរុបខ្លី៖ ប្រសិនបើអ្នកបង្កើតកម្មវិធី AI អ្នកដឹងថាអាចបន្ថែមឧបករណ៍ និងធនធានផ្សេងៗទៅក្នុង LLM របស់អ្នក (ម៉ូដែលភាសាធំ)ដើម្បីធ្វើឱ្យ LLM កាន់តែមានចំណេះដឹង។ ប៉ុន្តែ ប្រសិនបើអ្នកដាក់ឧបករណ៍ និងធនធានទាំងនោះនៅលើ server នោះកម្មវិធី និងសមត្ថភាពរបស់ server អាចត្រូវបានប្រើដោយ client ណាមួយ/ទោះគ្មាន LLM ក៏ដោយ។

## ទិដ្ឋភាពទូទៅ

មេរៀននេះណែនាំអ្នកអំពីការបង្កើត និងសាកល្បង MCP server មូលដ្ឋាន។
មេរៀនបន្ទាប់នឹងណែនាំ client ដែលភ្ជាប់ទៅវា។

Model Context Protocol (MCP) គឺជាពិធីការបើកចំហដែលកំណត់ស្តង់ដារអំពីរបៀបដែលកម្មវិធីផ្តល់បរិបទទៅ LLM។ សូមគិតថា MCP ដូចជារន្ធ USB-C សម្រាប់កម្មវិធី AI — វាផ្តល់វិធីស្តង់ដារមួយដើម្បីភ្ជាប់ម៉ូដែល AI ទៅនឹងប្រភពទិន្នន័យ និងឧបករណ៍ផ្សេងៗ។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- រៀបចំបរិស្ថានអភិវឌ្ឍន៍ MCP សម្រាប់ C#, Java, Python, TypeScript និង Rust
- បង្កើត MCP server ក្នុងម៉ាស៊ីនមូលដ្ឋាន ដែលមានឧបករណ៍ និងធនធានជាក់លាក់តាមភាសា
- សាកល្បង server និងដោះស្រាយបញ្ហារៀបចំបរិស្ថានដែលជួបញឹកញាប់

## ការរៀបចំបរិស្ថាន MCP របស់អ្នក

មុនពេលចាប់ផ្តើមធ្វើការជាមួយ MCP វាសំខាន់ណាស់ដែលត្រូវរៀបចំបរិស្ថានអភិវឌ្ឍន៍របស់អ្នក និងយល់ពីដំណើរការមូលដ្ឋាន។ ផ្នែកនេះនឹងណែនាំអ្នកតាមជំហានរៀបចំដំបូង ដើម្បីធានាថាការចាប់ផ្តើមប្រើ MCP របស់អ្នករលូន។

### តម្រូវការជាមុន

មុនពេលចាប់ផ្តើមអភិវឌ្ឍ MCP សូមប្រាកដថាអ្នកមាន៖

- **បរិស្ថានអភិវឌ្ឍន៍**: សម្រាប់ភាសាដែលអ្នកជ្រើសរើស (C#, Java, Python, TypeScript ឬ Rust)
- **IDE/កម្មវិធីកែសម្រួលកូដ**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ឬកម្មវិធីកែសម្រួលកូដទំនើបណាមួយ
- **កម្មវិធីគ្រប់គ្រងកញ្ចប់**: NuGet, Maven/Gradle, pip, npm/yarn ឬ Cargo
- **សោ API**: មិនចាំបាច់សម្រាប់ server មូលដ្ឋានទេ។ ឧទាហរណ៍ដែលហៅសេវា AI
  អាចត្រូវការសោមួយ; កុំបញ្ចូលវាទៅក្នុងប្រព័ន្ធគ្រប់គ្រងកូដប្រភពជាដាច់ខាត។

## រចនាសម្ព័ន្ធ MCP Server មូលដ្ឋាន

MCP server ជាទូទៅមាន៖

- **ការកំណត់រចនាសម្ព័ន្ធ Server**: ការរៀបចំ port, ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងការកំណត់ផ្សេងៗ
- **ធនធាន**: ទិន្នន័យ និងបរិបទដែលផ្តល់ជូន LLM
- **ឧបករណ៍**: មុខងារដែលម៉ូដែលអាចហៅប្រើបាន
- **ប្រអប់បញ្ចូល**: គំរូសម្រាប់បង្កើត ឬរៀបចំអត្ថបទ

ក្នុងលំហាត់នេះ អ្នកនឹងបង្កើត server ចុះបញ្ជីឧបករណ៍មួយ ហើយចាប់ផ្តើមវាដើម្បី
ដោះស្រាយសំណើ។ ឧទាហរណ៍ TypeScript ក៏ចុះបញ្ជីធនធានសម្រាប់ការស្វាគមន៍
និងប្រអប់បញ្ចូលសម្រាប់ពិនិត្យកូដផងដែរ។

### រូបរាងនៃសំណើ និងចម្លើយមួយ

SDK បង្កើតស្រោម JSON-RPC ឱ្យអ្នក ប៉ុន្តែការស្គាល់វាមានប្រយោជន៍នៅពេល
អ្នកអានកំណត់ហេតុ ឬដានរបស់ Inspector។ នេះជាឧទាហរណ៍ `tools/call` សំណើសម្រាប់
`add` ឧបករណ៍ដែលអ្នកនឹងបង្កើត បន្ទាប់មកមានលទ្ធផលរបស់វា។ ទម្រង់នេះស្របតាម
ឯកសារ [កំណត់ត្រាទំនាក់ទំនងរួម](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| វាល | អត្ថន័យ |
| --- | --- |
| `jsonrpc`, `id` | ការរៀបចំទម្រង់ JSON-RPC 2.0។ ចម្លើយបង្ហាញ `id` របស់សំណើដដែលឡើងវិញ ដើម្បីឱ្យ client អាចផ្គូផ្គងវាបាន។ ការសាកល្បងឡើងវិញប្រើ `id`. |
| `method`, `params.name`, `params.arguments` | អ្វីដែលត្រូវធ្វើ៖ ហៅ `add` ឧបករណ៍ជាមួយអាគុយម៉ង់ទាំងនេះ។ |
| `_meta` › `protocolVersion` | តម្រូវឱ្យមានក្នុងរាល់សំណើ។ Server ឆ្លើយតប `-32022` ប្រសិនបើវាមិនគាំទ្រកំណែនេះទេ។ |
| `_meta` › `clientCapabilities` | តម្រូវឱ្យមានក្នុងរាល់សំណើ ទោះបីជាវាទទេក៏ដោយ។ Server មិនត្រូវសន្និដ្ឋានអំពីសមត្ថភាពដោយផ្អែកលើសំណើមុនៗឡើយ។ |
| `_meta` › `clientInfo` | ជាជម្រើស។ Client គួរផ្ញើវា។ វាជាព័ត៌មានដែលរាយការណ៍ដោយខ្លួនឯង និងមិនបានផ្ទៀងផ្ទាត់ ដូច្នេះ server មិនគួរប្រើវាសម្រាប់ការសម្រេចចិត្តផ្នែកសុវត្ថិភាពទេ។ ព័ត៌មានសម្ងាត់ត្រូវផ្ញើតាមមធ្យោបាយដឹកជញ្ជូន ដូចជា `Authorization` header មិនមែននៅទីនេះទេ។ |
| `result.resultType` | តម្រូវឱ្យមានក្នុងលទ្ធផលកំណែ 2026-07-28។ `complete` មានន័យថានេះជាចម្លើយចុងក្រោយ។ |
| `result.content` | លទ្ធផលរបស់ឧបករណ៍។ ការហៅឧបករណ៍ដែលបរាជ័យក៏នៅតែជាលទ្ធផលដែរ ដោយមាន `isError: true`. |
| `result._meta` › `serverInfo` | ជាជម្រើស។ Server គួរផ្ញើវា; វាជាព័ត៌មានដែលរាយការណ៍ដោយខ្លួនឯង ដូចជា `clientInfo`. |

មិនមាន `initialize` ការចាប់ដៃស្វាគមន៍មុនសំណើនេះទេ ហើយក៏គ្មានលេខសម្គាល់សម័យដែរ៖ រាល់
សំណើផ្ទុកកំណែ និងសមត្ថភាពផ្ទាល់ខ្លួន។ តាម HTTP តម្លៃដូចគ្នានេះ
ក៏ត្រូវបានចម្លងទៅក្នុង `Mcp-Method`, `Mcp-Name`និង `MCP-Protocol-Version`
header ដែលអ្នកនឹងស្គាល់ក្នុង [ការផ្សាយ HTTP](../06-http-streaming/README.md).
សម្រាប់បញ្ជីពេញលេញនៃវាលក្នុងរាល់សំណើ សូមមើល
[វាលទូទៅ៖ `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## ការសាកល្បង និងការកែកំហុស

មុនពេលចាប់ផ្តើមសាកល្បង MCP server របស់អ្នក វាសំខាន់ណាស់ដែលត្រូវយល់ពីឧបករណ៍ដែលមាន និងវិធីល្អៗសម្រាប់កែកំហុស។ ការសាកល្បងប្រកបដោយប្រសិទ្ធភាពធានាថា server របស់អ្នកដំណើរការដូចការរំពឹងទុក ហើយជួយឱ្យអ្នកកំណត់ និងដោះស្រាយបញ្ហាបានយ៉ាងឆាប់រហ័ស។ ផ្នែកខាងក្រោមបង្ហាញពីវិធីសាស្ត្រដែលណែនាំសម្រាប់ផ្ទៀងផ្ទាត់ការអនុវត្ត MCP របស់អ្នក។

MCP មានឧបករណ៍ជួយអ្នកសាកល្បង និងកែកំហុស server របស់អ្នក៖

- **ឧបករណ៍ Inspector**, ចំណុចប្រទាក់ក្រាហ្វិកនេះអនុញ្ញាតឱ្យអ្នកភ្ជាប់ទៅ server របស់អ្នក និងសាកល្បងឧបករណ៍ ប្រអប់បញ្ចូល និងធនធានរបស់អ្នក។
- **curl**, អ្នកក៏អាចភ្ជាប់ទៅ server របស់អ្នកដោយប្រើឧបករណ៍បន្ទាត់ពាក្យបញ្ជាដូចជា curl ឬ client ផ្សេងទៀតដែលអាចបង្កើត និងដំណើរការពាក្យបញ្ជា HTTP។

### ការប្រើ MCP Inspector

ឧបករណ៍ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) គឺជាឧបករណ៍សាកល្បងជារូបភាពដែលជួយអ្នក៖

1. **ស្វែងរកសមត្ថភាពរបស់ Server**: រកឃើញធនធាន ឧបករណ៍ និងប្រអប់បញ្ចូលដែលមានដោយស្វ័យប្រវត្តិ
2. **សាកល្បងដំណើរការឧបករណ៍**: សាកល្បងប៉ារ៉ាម៉ែត្រផ្សេងៗ និងមើលចម្លើយភ្លាមៗ
3. **មើលទិន្នន័យមេតារបស់ Server**: ពិនិត្យព័ត៌មាន server គ្រោងការណ៍ និងការកំណត់រចនាសម្ព័ន្ធ

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ដំណើរការវាពីដំណោះស្រាយ [TypeScript ដែលបានបង្កើត](./solution/typescript/README.md).
ជ្រើសរើសសម័យពិធីការទំនើបក្នុង Inspector បន្ទាប់មកភ្ជាប់ទៅ server និង
រាយឧបករណ៍របស់វា។ ប្រសិនបើកំណែ 2.18.0 មិនមាននៅក្នុង npm registry របស់អ្នក សូមមើល
មេរៀន [Inspector](../13-mcp-inspector/README.md#installation) សម្រាប់ជម្រើស
ការចេញផ្សាយផ្លូវការ។

រូបថតអេក្រង់ចាស់របស់ Inspector 0.8.0 នេះបង្ហាញ server stdio ដែលបានភ្ជាប់៖
សញ្ញា **បានភ្ជាប់** ពណ៌បៃតងអាចមើលឃើញ។ ប្លង់ និងផ្ទាំងរបស់វាមិនមែនជា
ឯកសារយោងសម្រាប់ Inspector 2.18.0 ទេ។

![Inspector 0.8.0 បង្ហាញ server stdio ដែលបានភ្ជាប់ និងសញ្ញា បានភ្ជាប់ ពណ៌បៃតង។](../../../../translated_images/km/connected.73d1e042c24075d3.webp)

## បញ្ហារៀបចំបរិស្ថានដែលជួបញឹកញាប់ និងដំណោះស្រាយ

| បញ្ហា | ដំណោះស្រាយដែលអាចធ្វើបាន |
|-------|-------------------|
| ការតភ្ជាប់ត្រូវបានបដិសេធ | ពិនិត្យថា server កំពុងដំណើរការ ហើយ port ត្រឹមត្រូវឬអត់ |
| កំហុសពេលដំណើរការឧបករណ៍ | ពិនិត្យការផ្ទៀងផ្ទាត់ប៉ារ៉ាម៉ែត្រ និងការដោះស្រាយកំហុស |
| ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណបរាជ័យ | ផ្ទៀងផ្ទាត់សោ API និងសិទ្ធិប្រើប្រាស់ |
| កំហុសផ្ទៀងផ្ទាត់គ្រោងការណ៍ | ធានាថាប៉ារ៉ាម៉ែត្រត្រូវនឹងគ្រោងការណ៍ដែលបានកំណត់ |
| Server មិនចាប់ផ្តើម | ពិនិត្យមើលការប៉ះទង្គិច port ឬភាពខ្វះខាតនៃ dependency |
| កំហុស CORS | កំណត់ header CORS ឱ្យបានត្រឹមត្រូវសម្រាប់សំណើឆ្លងប្រភព |
| បញ្ហាការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ | ផ្ទៀងផ្ទាត់សុពលភាព token និងសិទ្ធិប្រើប្រាស់ |

## ការអភិវឌ្ឍក្នុងម៉ាស៊ីនមូលដ្ឋាន

សម្រាប់ការអភិវឌ្ឍក្នុងម៉ាស៊ីនមូលដ្ឋាន client អាចចាប់ផ្តើម server ជា subprocess ហើយ
ផ្លាស់ប្តូរសារតាមរយៈការបញ្ចូល និងលទ្ធផលស្តង់ដារ (stdio)។
[ដំណោះស្រាយ TypeScript](./solution/typescript/README.md) ពន្យល់ពីរបៀបបង្កើត
និងដំណើរការវា។ វារង់ចាំសាររបស់ MCP តាម stdin ហើយមិនបើក port HTTP ទេ;
កុំសាកល្បងភ្ជាប់ទៅវាដោយប្រើ URL ក្នុងកម្មវិធីរុករក។

## បង្កើត MCP Server ដំបូងរបស់អ្នក

យើងបានសិក្សា [គោលគំនិតស្នូល](../../01-CoreConcepts/README.md) ក្នុងមេរៀនមុនហើយ ឥឡូវដល់ពេលយកចំណេះដឹងនោះមកអនុវត្តហើយ។

### អ្វីដែល server អាចធ្វើបាន

មុនពេលចាប់ផ្តើមសរសេរកូដ សូមរំលឹកឡើងវិញថា server អាចធ្វើអ្វីបានខ្លះ៖

ឧទាហរណ៍ MCP server អាច៖

- ចូលប្រើឯកសារ និងមូលដ្ឋានទិន្នន័យក្នុងម៉ាស៊ីនមូលដ្ឋាន
- ភ្ជាប់ទៅ API ពីចម្ងាយ
- ធ្វើការគណនា
- រួមបញ្ចូលជាមួយឧបករណ៍ និងសេវាកម្មផ្សេងៗ
- ផ្តល់ចំណុចប្រទាក់អ្នកប្រើសម្រាប់អន្តរកម្ម

ល្អណាស់ ឥឡូវយើងដឹងហើយថាអាចឱ្យវាធ្វើអ្វីបានខ្លះ ដូច្នេះចាប់ផ្តើមសរសេរកូដ។

## លំហាត់៖ បង្កើត server

ជ្រើសរើសភាសាមួយ ហើយអនុវត្តតាមផ្នែករបស់វានៅក្នុងជំហាននីមួយៗ។ ដើម្បីបង្កើត server៖

- ដំឡើង MCP SDK។
- បង្កើត project និងរៀបចំរចនាសម្ព័ន្ធ project។
- សរសេរកូដ server។
- សាកល្បង server។

### -1- បង្កើត project

#### TypeScript

ប្រើ [ដំណោះស្រាយ TypeScript](solution/typescript/README.md)ដែលបានដាក់ក្នុងឃ្លាំងកូដ ឬបង្កើត project ES module ថ្មី៖

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

សម្រាប់ Java បង្កើត project Spring Boot៖

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

ស្រង់ឯកសារ zip៖

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

បន្ថែមការកំណត់រចនាសម្ព័ន្ធពេញលេញដូចខាងក្រោមទៅក្នុងឯកសារ *pom.xml* របស់អ្នក៖

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

គំរូដែលបានដាក់ក្នុងឃ្លាំងកូដប្រើ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 និង Java 25។ មិនចាំបាច់ប្រើឃ្លាំង snapshot ឬ milestone ទេ។

ជ្រើសរើសពិធីការទំនើបដែលមានដោយខ្លួនឯង ដែលបម្រើនៅ `/mcp`ក្នុង
*src/main/resources/application.properties*. កុំពឹងផ្អែកលើលំនាំដើមនៃមធ្យោបាយដឹកជញ្ជូន
ឬជំនួសវាដោយរបៀប Streamable HTTP ចាស់ដែលផ្អែកលើសម័យ៖

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

សម្រាប់ HTTP server ក្នុងម៉ាស៊ីនមូលដ្ឋាន សូមចម្លងឯកសារ
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ដែលបានដាក់ក្នុងឃ្លាំងកូដទៅកាន់ផ្លូវ package ដូចគ្នាក្នុង project របស់អ្នក។ វាផ្ទៀងផ្ទាត់ header Host និង Origin
សម្រាប់ការចូលប្រើ loopback។ Server នេះជាឧទាហរណ៍សម្រាប់ម៉ាស៊ីនមូលដ្ឋាន មិនមែនជាការដាក់ឱ្យប្រើ
ពីចម្ងាយដែលមានសុវត្ថិភាពទេ។

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- បន្ថែម dependency

ឥឡូវអ្នកបានបង្កើត project រួចហើយ តោះបន្ថែម dependency បន្ទាប់៖

#### TypeScript

ប្រើ Node.js 26.14.0 LTS។ ដំឡើង SDK ដែលបំបែកជាផ្នែក មិនមែនកញ្ចប់ monolithic ចាស់ទេ៖

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

នៅលើ macOS ឬ Linux សូមបើកដំណើរការបរិស្ថានដោយប្រើ `source venv/bin/activate`
ជំនួសវិញ។

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- បង្កើតឯកសារ project

#### TypeScript

កញ្ចប់ [ដំណោះស្រាយ](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) រួមមាន lockfile ដែលអាចបង្កើតឡើងវិញបាន និងស្គ្រីប build។ ប្រើស្គ្រីប `tsconfig.json`របស់វា បង្កើត `src/index.ts`ហើយ build ដោយប្រើ `npm run build`.

#### Python

បង្កើតឯកសារមួយដែលមានឈ្មោះថា *server.py* ក្នុងកម្មវិធីកែសម្រួលកូដរបស់អ្នក។

#### .NET

ដំឡើងកញ្ចប់ NuGet ដែលត្រូវការ (មេរៀននេះប្រើ .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

សម្រាប់ project Java Spring Boot រចនាសម្ព័ន្ធ project ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ។

#### Rust

សម្រាប់ Rust ឯកសារ *src/main.rs* ត្រូវបានបង្កើតតាមលំនាំដើម នៅពេលអ្នកដំណើរការ `cargo init`។ បើកឯកសារ ហើយលុបកូដលំនាំដើមចេញ។

### -4- បង្កើតកូដ server

#### TypeScript

នាំចូល server ទំនើប និងចំណុចចូលសម្រាប់បម្រើសេវា។ ដាក់ការចុះបញ្ជីក្នុង factory; ចំណុចចូលសម្រាប់បម្រើសេវាបន្ថែមការរកឃើញ ទិន្នន័យមេតាក្នុងរាល់សំណើ និងវាលលទ្ធផលតាម wire។

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

សម្រាប់ Java បង្កើតសមាសភាគស្នូលរបស់ server។ ជាដំបូង កែប្រែ class កម្មវិធីមេ៖

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

បង្កើតសេវាគណនា *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>សមាសភាគវិនិច្ឆ័យ Java ជាជម្រើស</summary>

ការបន្ថែមទាំងនេះមិនធ្វើឱ្យ server មានសុវត្ថិភាព
សម្រាប់ការប្រើប្រាស់ក្នុង production ទេ; ការដាក់ឱ្យប្រើពីចម្ងាយត្រូវការវិធានការបន្ថែម។

បង្កើតការកំណត់រចនាសម្ព័ន្ធពេលចាប់ផ្តើម *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

បង្កើត health controller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

បង្កើត exception handler *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

បង្កើតបដាផ្ទាល់ខ្លួន *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

បន្ថែមកូដខាងក្រោមទៅផ្នែកខាងលើនៃ *src/main.rs* ។ វានាំចូលបណ្ណាល័យ និងម៉ូឌុលចាំបាច់សម្រាប់ម៉ាស៊ីនមេ MCP របស់អ្នក។

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

ម៉ាស៊ីនមេគណនានេះនឹងមានលក្ខណៈសាមញ្ញ ដោយអាចបូកលេខពីរចូលគ្នាបាន។ តោះបង្កើត struct មួយដើម្បីតំណាងឱ្យសំណើគណនា។

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

បន្ទាប់មក បង្កើត struct មួយដើម្បីតំណាងឱ្យម៉ាស៊ីនមេគណនា។ struct នេះនឹងផ្ទុកឧបករណ៍បញ្ជូនបន្ត ដែលប្រើសម្រាប់ចុះបញ្ជីឧបករណ៍។

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ឥឡូវនេះ យើងអាចអនុវត្ត `Calculator` struct ដើម្បីបង្កើតអាំងស្តង់ថ្មីរបស់ម៉ាស៊ីនមេ ហើយអនុវត្តកម្មវិធីដោះស្រាយម៉ាស៊ីនមេ ដើម្បីផ្តល់ព័ត៌មានអំពីម៉ាស៊ីនមេ។

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

ជាចុងក្រោយ យើងត្រូវអនុវត្តមុខងារ main ដើម្បីចាប់ផ្តើមម៉ាស៊ីនមេ។ មុខងារនេះនឹងបង្កើតអាំងស្តង់មួយនៃ `Calculator` struct ហើយបម្រើវាតាមរយៈការបញ្ចូលស្តង់ដារ/និងលទ្ធផល។

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

ឥឡូវនេះ ម៉ាស៊ីនមេត្រូវបានរៀបចំរួចរាល់ ដើម្បីផ្តល់ព័ត៌មានមូលដ្ឋានអំពីខ្លួនវា។ បន្ទាប់ យើងនឹងបន្ថែមឧបករណ៍មួយសម្រាប់ធ្វើប្រមាណវិធីបូក។

### -5- បន្ថែមឧបករណ៍ និងធនធាន

បន្ថែមឧបករណ៍ និងធនធានដោយបន្ថែមកូដខាងក្រោម៖

#### TypeScript

នៅក្នុងរោងចក្រ ចុះបញ្ជីឧបករណ៍មួយដែលមានស្គីម៉ាពេញលេញ និងគំរូធនធាន៖

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

លទ្ធផលរបស់ឧបករណ៍មាន `content`; លទ្ធផលរបស់ធនធានមាន `contents`។ SDK បន្ថែម `resultType: "complete"` នៅព្រំដែនខ្សែបញ្ជូន។

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

នៅក្នុងកូដខាងលើ យើងបាន៖

- កំណត់ឧបករណ៍មួយ `add` ដែលទទួលប៉ារ៉ាម៉ែត្រ `a` និង `b`ដែលទាំងពីរជាចំនួនគត់។
- បង្កើតធនធានមួយដែលមានឈ្មោះ `greeting` ដែលទទួលប៉ារ៉ាម៉ែត្រ `name`.

#### .NET

បន្ថែមវាទៅក្នុងឯកសារ Program.cs របស់អ្នក៖

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ឧបករណ៍ទាំងនេះត្រូវបានបង្កើតរួចហើយនៅជំហានមុន។

#### Rust

បន្ថែមឧបករណ៍ថ្មីមួយនៅក្នុងប្លុក `impl Calculator` ៖

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- កូដចុងក្រោយ

តោះបន្ថែមកូដចុងក្រោយដែលយើងត្រូវការ ដើម្បីឱ្យម៉ាស៊ីនមេអាចចាប់ផ្តើមបាន៖

#### TypeScript

បម្រើរោងចក្រ ជំនួសឱ្យការតភ្ជាប់ប្រព័ន្ធចាស់ដោយដៃ។ បំពេញ `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

បង្កើតឯកសារ Program.cs ដែលមានខ្លឹមសារដូចខាងក្រោម៖

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ថ្នាក់កម្មវិធីពេញលេញរបស់អ្នកគួរមានរូបរាងដូចខាងក្រោម៖

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

កូដចុងក្រោយសម្រាប់ម៉ាស៊ីនមេ Rust គួរមានរូបរាងដូចខាងក្រោម៖

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- សាកល្បងម៉ាស៊ីនមេ

ចាប់ផ្តើមម៉ាស៊ីនមេដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

#### TypeScript

បង្កើតកម្មវិធីមុនពេលតភ្ជាប់ម៉ាស៊ីនភ្ញៀវ៖

```sh
npm run build
```

`npm start` រង់ចាំ JSON-RPC តាម stdin។ ជាធម្មតា ម៉ាស៊ីនភ្ញៀវ ឬ Inspector បើកដំណើរការនេះដោយខ្លួនឯង។

#### Python

```sh
mcp run server.py
```

ម៉ាស៊ីនមេរង់ចាំម៉ាស៊ីនភ្ញៀវតាម stdio។ បញ្ឈប់វាដោយប្រើ Ctrl+C មុនពេលចាប់ផ្តើម
Inspector ដែលបើកដំណើរការម៉ាស៊ីនមេដាច់ដោយឡែករបស់វា។

#### .NET

ពីថតគម្រោង៖

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

រត់ពាក្យបញ្ជាខាងក្រោម ដើម្បីធ្វើទ្រង់ទ្រាយ និងដំណើរការម៉ាស៊ីនមេ៖

```sh
cargo fmt
cargo run
```

### -8- ដំណើរការដោយប្រើ Inspector

Inspector គឺជាឧបករណ៍ដ៏ល្អមួយ ដែលអាចចាប់ផ្តើមម៉ាស៊ីនមេរបស់អ្នក និងអនុញ្ញាតឱ្យអ្នកធ្វើអន្តរកម្មជាមួយវា ដើម្បីសាកល្បងថាវាដំណើរការឬអត់។ តោះចាប់ផ្តើមវា៖

> [!NOTE]
> វាអាចមើលទៅខុសគ្នានៅក្នុងវាល "command" ព្រោះវាផ្ទុកពាក្យបញ្ជាសម្រាប់ដំណើរការម៉ាស៊ីនមេដោយប្រើ runtime ជាក់លាក់របស់អ្នក/

#### TypeScript

ដំណើរការ Inspector 2.18.0 ដោយបើកការស្វែងរកទំនើប៖

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ជ្រើសរើសជំនាន់ពិធីការ **ទំនើប** នៅក្នុង UI របស់ Inspector ផងដែរ។ ម៉ាស៊ីនភ្ញៀវត្រូវកំណត់ជាក់លាក់ `2026-07-28`; តម្លៃលំនាំដើមរបស់ម៉ាស៊ីនភ្ញៀវ SDK គឺចាស់។

#### Python

ពីថតដែលមាន `server.py`សូមចាប់ផ្តើម Inspector ដែលបានកំណត់ជាក់លាក់៖

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

ប្រសិនបើអ្នកកំពុងប្រើឧបករណ៍ ឬ IDE ដែលអនុញ្ញាតឱ្យអ្នកកំណត់រចនាសម្ព័ន្ធពាក្យបញ្ជា និងអាគុយម៉ង់សម្រាប់ដំណើរការស្គ្រីប 
ត្រូវប្រាកដថាកំណត់ `python` នៅក្នុងវាល `Command` ហើយកំណត់ `server.py` ជា `Arguments`។ វាធានាថាស្គ្រីបដំណើរការបានត្រឹមត្រូវ។

#### .NET

ពីថតគម្រោង៖

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

ត្រូវប្រាកដថាម៉ាស៊ីនមេគណនារបស់អ្នកកំពុងដំណើរការ បន្ទាប់មកចាប់ផ្តើម Inspector៖

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

នៅក្នុងចំណុចប្រទាក់គេហទំព័ររបស់ Inspector៖

1. ជ្រើសរើស "Streamable HTTP" ជាប្រភេទការដឹកជញ្ជូន
2. កំណត់ URL ទៅជា៖ `http://127.0.0.1:8080/mcp`
3. ចុច "Connect"

រូបថតអេក្រង់ Inspector 0.10.2 ចាស់ខាងក្រោមបង្ហាញលទ្ធផលឧបករណ៍មួយ។ វា
បង្ហាញការដឹកជញ្ជូន HTTP+SSE ដែលលែងប្រើហើយ មិនមែនការដំឡើង Java បច្ចុប្បន្នទេ។

![Inspector 0.10.2 បង្ហាញលទ្ធផលចែកតាម HTTP+SSE ចាស់។](../../../../translated_images/km/tool.163d33e3ee307e20.webp)

បន្ទាប់មក ធ្វើអន្តរកម្មជាមួយម៉ាស៊ីនមេ។

រូបថតអេក្រង់ពីរខាងក្រោមបង្ហាញ Inspector 0.8.0 ជាមួយម៉ាស៊ីនមេ stdio ផ្សេងមួយ។
វាបង្ហាញតែស្ថានភាពការតភ្ជាប់ប៉ុណ្ណោះ មិនមែនការកំណត់រចនាសម្ព័ន្ធ Java ឬប្លង់ Inspector
បច្ចុប្បន្នទេ។

![Inspector 0.8.0 បង្ហាញម៉ាស៊ីនមេ stdio ដែលបានផ្តាច់ការតភ្ជាប់ និងប៊ូតុង Connect។](../../../../translated_images/km/connect.141db0b2bd05f096.webp)

1. តភ្ជាប់ទៅម៉ាស៊ីនមេ។ រូបថតអេក្រង់ចាស់ខាងក្រោមបង្ហាញសញ្ញាពណ៌បៃតង
   **បានតភ្ជាប់** ។

   ![Inspector 0.8.0 បង្ហាញម៉ាស៊ីនមេ stdio ដែលបានតភ្ជាប់ និងសញ្ញា Connected ពណ៌បៃតង។](../../../../translated_images/km/connected.73d1e042c24075d3.webp)

1. ជ្រើសរើស **ឧបករណ៍**, ដើម្បីរាយបញ្ជីឧបករណ៍ សូមជ្រើសរើស `add`ហើយបំពេញតម្លៃប៉ារ៉ាម៉ែត្រ។

   រូបថតអេក្រង់ stdio ចាស់ខាងក្រោមបង្ហាញលទ្ធផល `add` ៖

   ![Inspector 0.8.0 បង្ហាញធាតុបញ្ចូលសម្រាប់បូក 7 និង 9 ហើយលទ្ធផលគឺ 16។](../../../../translated_images/km/ran-tool.a5a6ee878c1369ec.webp)

អបអរសាទរ អ្នកបានបង្កើត និងដំណើរការម៉ាស៊ីនមេដំបូងរបស់អ្នកដោយជោគជ័យហើយ!

#### Rust

ដើម្បីដំណើរការម៉ាស៊ីនមេ Rust ជាមួយ MCP Inspector CLI សូមប្រើពាក្យបញ្ជាខាងក្រោម៖

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK ផ្លូវការ

MCP ផ្តល់ SDK ផ្លូវការសម្រាប់ភាសាជាច្រើន៖

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - ថែទាំដោយសហការជាមួយ Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - ថែទាំដោយសហការជាមួយ Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - ការអនុវត្ត TypeScript ផ្លូវការ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - ការអនុវត្ត Python ផ្លូវការ
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - ការអនុវត្ត Kotlin ផ្លូវការ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - ថែទាំដោយសហការជាមួយ Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - ការអនុវត្ត Rust ផ្លូវការ

## ចំណុចសំខាន់ៗ

- ការរៀបចំបរិស្ថានអភិវឌ្ឍ MCP គឺសាមញ្ញ ដោយមាន SDK ជាក់លាក់តាមភាសា
- ការបង្កើតម៉ាស៊ីនមេ MCP រួមមានការបង្កើត និងចុះបញ្ជីឧបករណ៍ដែលមានស្គីម៉ាច្បាស់លាស់
- ការសាកល្បង និងបំបាត់កំហុសគឺចាំបាច់សម្រាប់ការអនុវត្ត MCP ដែលអាចទុកចិត្តបាន

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើមានអ្វីកើតឡើងនៅពេលម៉ាស៊ីនភ្ញៀវហៅឧបករណ៍របស់ម៉ាស៊ីនមេ? ម៉ាស៊ីនមេដំណើរការកម្មវិធីដោះស្រាយឧបករណ៍
ហើយបញ្ជូនលទ្ធផលត្រឡប់ទៅម៉ាស៊ីនភ្ញៀវ។ កម្មវិធីដោះស្រាយដែលមានសុវត្ថិភាពត្រូវតែផ្ទៀងផ្ទាត់
ធាតុបញ្ចូលរបស់វា។

## គំរូ

- [ម៉ាស៊ីនគិតលេខ Java](../samples/java/calculator/README.md)
- [ម៉ាស៊ីនគិតលេខ .NET](../../../../03-GettingStarted/samples/csharp)
- [ម៉ាស៊ីនគិតលេខ JavaScript](../samples/javascript/README.md)
- [ម៉ាស៊ីនគិតលេខ TypeScript](../samples/typescript/README.md)
- [ម៉ាស៊ីនគិតលេខ Python](../../../../03-GettingStarted/samples/python)
- [ម៉ាស៊ីនគិតលេខ Rust](../../../../03-GettingStarted/samples/rust)

## កិច្ចការ

បង្កើតម៉ាស៊ីនមេ MCP សាមញ្ញមួយដែលមានឧបករណ៍តាមជម្រើសរបស់អ្នក៖

1. អនុវត្តឧបករណ៍នេះជាភាសាដែលអ្នកពេញចិត្ត (.NET, Java, Python, TypeScript ឬ Rust).
2. កំណត់ប៉ារ៉ាម៉ែត្របញ្ចូល និងតម្លៃត្រឡប់។
3. ដំណើរការឧបករណ៍ Inspector ដើម្បីធានាថាម៉ាស៊ីនមេដំណើរការតាមការរំពឹងទុក។
4. សាកល្បងការអនុវត្តជាមួយធាតុបញ្ចូលផ្សេងៗ។

## ដំណោះស្រាយ

[ដំណោះស្រាយ](./solution/README.md)

## ធនធានបន្ថែម

- [បង្កើតភ្នាក់ងារដោយប្រើ Model Context Protocol នៅលើ Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## បន្ទាប់

បន្ទាប់៖ [ការចាប់ផ្តើមប្រើ MCP Clients](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->