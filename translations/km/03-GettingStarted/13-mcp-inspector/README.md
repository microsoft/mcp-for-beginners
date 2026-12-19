# ការបំបាត់កំហុសដោយប្រើ MCP Inspector

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្ដើម។ **ការប៉ាន់ប្រមាណពេលវេលា:** ៣០–៤៥ នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំ។
**តម្រូវការជាមុន:** [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../01-first-server/README.md) និង
[Streamable HTTP](../06-http-streaming/README.md).

**ដំណើរមេរៀន:** [មុន៖ Streamable HTTP](../06-http-streaming/README.md) |
[បន្ទាប់៖ សុវត្ថិភាព MCP](../../02-Security/README.md).

> [!NOTE]
> ឧទាហរណ៍បណ្តាញនៅក្នុងមគ្គុទ្ទេសក៍នេះប្រើ **Streamable HTTP** ដឹកជញ្ជូន
> (`--transport http`) និង `/mcp` ចំណុចបញ្ចប់។ HTTP+SSE ចាស់
> ដឹកជញ្ជូន (`/sse` ចំណុចបញ្ចប់) ត្រូវបានលែងប្រើក្នុងលក្ខណៈបច្ចេកទេស MCP `2025-03-26`; ប្រើ
> `--transport sse` សម្រាប់តែសាកល្បងម៉ាស៊ីនមេចាស់ៗដែលមិនទាន់បានផ្លាស់ប្ដូរប៉ុណ្ណោះ។

ឧបករណ៍ **MCP Inspector** គឺជាឧបករណ៍បំបាត់កំហុសដ៏សំខាន់ ដែលអនុញ្ញាតឱ្យអ្នកសាកល្បង និងដោះស្រាយបញ្ហាម៉ាស៊ីនមេ MCP របស់អ្នកដោយផ្ទាល់ ដោយមិនចាំបាច់មានកម្មវិធីម៉ាស៊ីន AI ពេញលេញទេ។ សូមគិតថាវាជា «Postman សម្រាប់ MCP» — វាផ្ដល់ចំណុចប្រទាក់ដែលមើលឃើញ ដើម្បីផ្ញើសំណើ មើលការឆ្លើយតប និងយល់ពីរបៀបដែលម៉ាស៊ីនមេរបស់អ្នកដំណើរការ។

## អ្វីដែលអ្នកនឹងរៀន

ភ្ជាប់ Inspector ទៅម៉ាស៊ីនមេ ពិនិត្យឧបករណ៍ និងការឆ្លើយតបរបស់វា ហើយប្រើព័ត៌មាន
លម្អិតនៃកំហុស ដើម្បីដោះស្រាយបញ្ហាសំណើ។

## ហេតុអ្វីត្រូវប្រើ MCP Inspector?

នៅពេលបង្កើតម៉ាស៊ីនមេ MCP អ្នកតែងតែជួបបញ្ហាដូចខាងក្រោម៖

- **"តើម៉ាស៊ីនមេរបស់ខ្ញុំកំពុងដំណើរការឬទេ?"** - Inspector បង្ហាញស្ថានភាពការតភ្ជាប់
- **"តើឧបករណ៍របស់ខ្ញុំត្រូវបានចុះបញ្ជីត្រឹមត្រូវឬទេ?"** - Inspector រាយបញ្ជីឧបករណ៍ទាំងអស់ដែលមាន
- **"តើទម្រង់ការឆ្លើយតបជាអ្វី?"** - Inspector បង្ហាញការឆ្លើយតប JSON ពេញលេញ
- **"ហេតុអ្វីឧបករណ៍នេះមិនដំណើរការ?"** - Inspector បង្ហាញសារកំហុសលម្អិត

## តម្រូវការជាមុន

- Node.js 26.14.0 LTS (ប្រើសម្រាប់ការត្រួតពិនិត្យតាមបន្ទាត់ពាក្យបញ្ជា)
- npm (ភ្ជាប់មកជាមួយ Node.js)
- ម៉ាស៊ីនមេ MCP សម្រាប់សាកល្បង (មើល [ម៉ូឌុល 3.1 - ម៉ាស៊ីនមេដំបូង](../01-first-server/README.md))

## ការដំឡើង

Inspector 2.17.0 រងផលប៉ះពាល់ដោយ [សេចក្ដីណែនាំសុវត្ថិភាពពីគម្រោងដើម](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
សូមប្រើកំណែ 2.18.0 ដែលបានជួសជុលជំនួសវិញ។

ពាក្យបញ្ជាទាំងនេះតម្រូវឱ្យមាន Inspector 2.18.0 នៅក្នុង npm registry របស់អ្នក។
ប្រសិនបើ registry រកមិនឃើញកំណែនោះ សូមប្រើ
[សេចក្ដីណែនាំអំពីការបង្កើតពីកូដប្រភព](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
សម្រាប់ជម្រើសប្រើតែ CLI ជំនួសវិញ ដោយមិនប្ដូរទៅប្រើកំណែចាស់ជាងនេះ។

### ជម្រើសទី ១៖ ដំណើរការដោយប្រើ npx (ណែនាំសម្រាប់ការសាកល្បងរហ័ស)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### ជម្រើសទី ២៖ ដំឡើងជាសកល

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### ជម្រើសទី ៣៖ បន្ថែមទៅក្នុងគម្រោងរបស់អ្នក

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

បន្ថែមទៅ `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## ការតភ្ជាប់ទៅម៉ាស៊ីនមេរបស់អ្នក

ជ្រើសរើសជំនាន់ពិធីការ **ទំនើប** នៅក្នុង UI។ ពាក្យបញ្ជា CLI ត្រូវតែបញ្ចូល
`--protocol-era modern`; គោលដៅ ad-hoc អាចប្រើកំណែចាស់តាមលំនាំដើម។
ជម្រើសបង្កើតពីកូដប្រភពខាងលើគ្របដណ្ដប់តែ CLI ប៉ុណ្ណោះ មិនមែន Web UI ទេ។

សម្រាប់ឧទាហរណ៍មូលដ្ឋានពេញលេញ សូមធ្វើតាម
[មគ្គុទ្ទេសក៍ម៉ាស៊ីនមេ TypeScript ដំបូង](../01-first-server/solution/typescript/README.md):
ដំឡើង ហើយបង្កើតវា បន្ទាប់មកប្រើពាក្យបញ្ជា Inspector CLI របស់វា ដើម្បីរាយបញ្ជី `add`
ឧបករណ៍។ ពាក្យបញ្ជាខាងក្រោមប្រើផ្លូវម៉ាស៊ីនមេជាតម្លៃជំនួស; សូមប្ដូរវាទៅជាផ្លូវ
សម្រាប់ម៉ាស៊ីនមេរបស់អ្នក។

### ម៉ាស៊ីនមេ stdio (ដំណើរការក្នុងមូលដ្ឋាន)

សម្រាប់ម៉ាស៊ីនមេដែលទាក់ទងគ្នាតាមរយៈច្រកបញ្ចូលស្តង់ដារ/និងច្រកបញ្ចេញ៖

Inspector ចាប់ផ្ដើមម៉ាស៊ីនមេជាមួយបរិស្ថានអប្បបរមា ដូច្នេះអថេរ shell
មិនត្រូវបានបញ្ជូនបន្តដោយស្វ័យប្រវត្តិទេ។ ប្រើ `-e` សម្រាប់តែតម្លៃដែលមិនមានភាពរសើបប៉ុណ្ណោះ។
ចំពោះម៉ាស៊ីនមេដែលត្រូវការព័ត៌មានសម្ងាត់ សូមប្រើយន្តការព័ត៌មានសម្ងាត់ដែលមានសុវត្ថិភាព
សមស្របនឹងបរិស្ថានរបស់អ្នក ជាជាងដាក់ព័ត៌មានសម្ងាត់ក្នុងអាគុយម៉ង់។

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

អាគុយម៉ង់ពាក្យបញ្ជាអាចបង្ហាញក្នុងបញ្ជីដំណើរការ និងប្រវត្តិ shell។ កុំ
ដាក់ព័ត៌មានសម្ងាត់ពិតនៅលើបន្ទាត់ពាក្យបញ្ជា។

### ម៉ាស៊ីនមេ Streamable HTTP (បណ្តាញ)

សម្រាប់ម៉ាស៊ីនមេដែលដំណើរការជាសេវា HTTP៖

1. ចាប់ផ្ដើមម៉ាស៊ីនមេរបស់អ្នកជាមុន៖
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. បើកដំណើរការ Inspector ហើយភ្ជាប់៖
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## ទិដ្ឋភាពទូទៅនៃចំណុចប្រទាក់ Inspector

ដ្យាក្រាមគំនិតខាងក្រោមបង្ហាញពីសម័យប្រើប្រាស់ Inspector; វាមិនមែនជា
រូបថតអេក្រង់ពិតប្រាកដនៃ UI បច្ចុប្បន្នទេ៖

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ការសាកល្បងឧបករណ៍

### ការរាយបញ្ជីឧបករណ៍ដែលមាន

ស្គីម៉ាបញ្ចូលពណ៌នាអំពីប៉ារ៉ាម៉ែត្រដែលឧបករណ៍ទទួលយក។

1. ចុចផ្ទាំង **ឧបករណ៍** ។
2. Inspector ហៅ `tools/list`
3. អ្នកនឹងឃើញឧបករណ៍ដែលបានចុះបញ្ជីទាំងអស់ រួមមាន៖
   - ឈ្មោះឧបករណ៍
   - ការពិពណ៌នា
   - ស្គីម៉ាបញ្ចូល (ប៉ារ៉ាម៉ែត្រ)

### ការហៅប្រើឧបករណ៍

1. ជ្រើសរើសឧបករណ៍ពីបញ្ជី
2. បំពេញប៉ារ៉ាម៉ែត្រចាំបាច់ក្នុងទម្រង់
3. ចុច **ដំណើរការឧបករណ៍**
4. មើលការឆ្លើយតបក្នុងផ្ទាំងលទ្ធផល

**ឧទាហរណ៍៖ សាកល្បងឧបករណ៍គណនា**

នេះជាលទ្ធផលសម្រាប់បង្ហាញជាឧទាហរណ៍; អត្ថបទពិតប្រាកដអាស្រ័យលើម៉ាស៊ីនមេ។

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### ការបំបាត់កំហុសឧបករណ៍

នៅពេលឧបករណ៍បរាជ័យ Inspector បង្ហាញ៖

ខាងក្រោមនេះជាកំហុសពិធីការសម្រាប់បង្ហាញជាឧទាហរណ៍។ ការបរាជ័យឧបករណ៍ខ្លះវិញ
ត្រឡប់លទ្ធផលឧបករណ៍ដែលមាន `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

កូដកំហុសទូទៅ៖
| កូដ | អត្ថន័យ |
|------|---------|
| -32700 | កំហុសបកស្រាយ (JSON មិនត្រឹមត្រូវ) |
| -32600 | សំណើមិនត្រឹមត្រូវ |
| -32601 | រកមិនឃើញវិធីសាស្ត្រ |
| -32602 | ប៉ារ៉ាម៉ែត្រមិនត្រឹមត្រូវ |
| -32603 | កំហុសខាងក្នុង |

---

## ការសាកល្បងធនធាន

### ការរាយបញ្ជីធនធាន

URI កំណត់អត្តសញ្ញាណធនធាន; ប្រភេទ MIME របស់វាពិពណ៌នាអំពីប្រភេទមាតិកាដែលវា
ត្រឡប់មកវិញ ដូចជា `application/json`.

1. ចុចផ្ទាំង **ធនធាន** ។
2. Inspector ហៅ `resources/list`
3. អ្នកនឹងឃើញ៖
   - URI ធនធាន
   - ឈ្មោះ និងការពិពណ៌នា
   - ប្រភេទ MIME

### ការអានធនធាន

1. ជ្រើសរើសធនធាន
2. ចុច **អានធនធាន**
3. មើលមាតិកាដែលបានត្រឡប់មកវិញ

**លទ្ធផលសម្រាប់បង្ហាញជាឧទាហរណ៍:** ធនធាន និងមាតិកានៅលើម៉ាស៊ីនមេរបស់អ្នកនឹងខុសគ្នា។

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## ការសាកល្បងប្រអប់បញ្ចូល

### ការរាយបញ្ជីប្រអប់បញ្ចូល

1. ចុចផ្ទាំង **ប្រអប់បញ្ចូល** ។
2. Inspector ហៅ `prompts/list`
3. មើលគំរូប្រអប់បញ្ចូលដែលមាន

### ការទទួលបានប្រអប់បញ្ចូល

1. ជ្រើសរើសប្រអប់បញ្ចូល
2. បំពេញអាគុយម៉ង់ចាំបាច់ណាមួយ
3. ចុច **ទទួលប្រអប់បញ្ចូល**
4. មើលសារប្រអប់បញ្ចូលដែលបានបង្ហាញ

---

## ការវិភាគកំណត់ហេតុសារ

កំណត់ហេតុសារបង្ហាញសារពិធីការ MCP។ `2026-07-28` មិនមាន
`initialize` ការចាប់ដៃទេ ហើយមិនចាំបាច់មានសំណើណាមួយមកមុនទេ។ ម៉ាស៊ីនមេនីមួយៗត្រូវតែ
អនុវត្ត `server/discover`; កម្មវិធីអតិថិជនអាចហៅវាបាន ឬអាចផ្ញើសំណើធម្មតា
ជាមុន ពីព្រោះសំណើនីមួយៗមានកំណែ និងសមត្ថភាពផ្ទាល់ខ្លួន
នៅក្នុង `_meta`.

ប្រតិចារឹកខាងក្រោមទាំងពីរនេះគឺជា **ឧទាហរណ៍នៃលំដាប់ត្រឹមត្រូវពីរបែប**, មិនមែនជាច្បាប់
ដែល Inspector ឬកម្មវិធីអតិថិជនផ្សេងទៀតត្រូវអនុវត្តទេ។ វាត្រូវបានសង្ខេប៖ វាលុបចោល
ទិន្នន័យមេតាសំណើចាំបាច់ និងមាតិកាមួយចំនួន ដើម្បីងាយស្រួលអាន។ សូមប្រើ
[ឧទាហរណ៍ HTTP ដោយដៃពេញលេញ](../08-testing/README.md#manual-testing) សម្រាប់សំណើដើម។

**ឧទាហរណ៍ A៖ កម្មវិធីអតិថិជននេះស្វែងរកជាមុន.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**ឧទាហរណ៍ B៖ កម្មវិធីអតិថិជននេះរំលងការស្វែងរក.** `tools/list` គឺជាសំណើទំនើបដំបូង
ហើយវាទទួលបានជោគជ័យ៖

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

ជំហាន `first-request-without-discovery` ក្នុង
[ប្រតិចារឹក wire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ពិនិត្យ
ឧទាហរណ៍ B ជាមួយម៉ាស៊ីនមេពិត។ ដំណើរការវាជាមួយ
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### អ្វីដែលត្រូវពិនិត្យមើល

- **សំណើ/គូការឆ្លើយតប**: នីមួយៗ `→` គួរតែមានគូដែលត្រូវគ្នា `←`
- **សារកំហុស**: រកមើល `"error"` នៅក្នុងការឆ្លើយតប
- **ពេលវេលា**: ចន្លោះពេលយូរអាចបង្ហាញពីបញ្ហាដំណើរការ
- **កំណែពិធីការ**: សំណើនីមួយៗ `_meta` ប្រកាសកំណែពី `supportedVersions`របស់ម៉ាស៊ីនមេ; កំណែដែលមិនគាំទ្រនឹងត្រឡប់កំហុស `-32022`

---

## ការរួមបញ្ចូលជាមួយ VS Code

អ្នកអាចដំណើរការ Inspector ដោយផ្ទាល់ពី VS Code៖

### ការប្រើ launch.json

បើកគម្រោង [គំរូម៉ាស៊ីនមេ TypeScript ដំបូងដែលបានបង្កើតរួច](../01-first-server/solution/typescript/README.md)
ជាកន្លែងធ្វើការរបស់ VS Code។ ការកំណត់រចនាសម្ព័ន្ធខាងក្រោមប្រើ
`build/index.js`របស់វា; សូមបង្កើតគំរូជាមុន។

ដំបូង បង្កើត `MCP_INSPECTOR_API_TOKEN` ចៃដន្យថ្មីមួយនៅក្នុងបរិស្ថាន
ដែលប្រើដើម្បីចាប់ផ្ដើម VS Code។ ឧទាហរណ៍ ក្នុង shell ដែលមាន Node.js៖

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

ចាប់ផ្ដើម VS Code ពីបរិស្ថាននោះ ដើម្បីឱ្យ task និងការកំណត់រចនាសម្ព័ន្ធ launch របស់វា
ទទួលបានតម្លៃដូចគ្នា។ កុំចែករំលែក token។

បន្ថែមទៅ `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### ការប្រើ Tasks

បន្ថែមទៅ `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

task និង browser ប្រើ token ដូចគ្នាដែលផ្ដល់តាមរយៈបរិស្ថាន។ task បិទ
បង្អួច browser ផ្ទាល់របស់ Inspector; វា `endsPattern` រង់ចាំសារបញ្ជាក់ថាសេវា web
រួចរាល់។ រក្សា token និង URL មូលដ្ឋានជាឯកជន។

---

## ស្ថានការណ៍បំបាត់កំហុសទូទៅ

### ស្ថានការណ៍ទី ១៖ ម៉ាស៊ីនមេមិនអាចភ្ជាប់បាន

**រោគសញ្ញា:** Inspector បង្ហាញ «ផ្ដាច់ការតភ្ជាប់» ឬជាប់គាំងនៅ «កំពុងភ្ជាប់...»

**បញ្ជីត្រួតពិនិត្យ:**
1. ✅ តើពាក្យបញ្ជាម៉ាស៊ីនមេត្រឹមត្រូវឬទេ?
2. ✅ តើបានដំឡើងភាពអាស្រ័យទាំងអស់ហើយឬនៅ?
3. ✅ តើផ្លូវម៉ាស៊ីនមេជាផ្លូវដាច់ខាត ឬប្រៀបធៀបទៅនឹងថតបច្ចុប្បន្ន?
4. ✅ តើបានកំណត់អថេរបរិស្ថានដែលត្រូវការហើយឬនៅ?

**ជំហានបំបាត់កំហុស:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### ស្ថានការណ៍ទី ២៖ ឧបករណ៍មិនបង្ហាញ

**រោគសញ្ញា:** ផ្ទាំងឧបករណ៍បង្ហាញបញ្ជីទទេ

**មូលហេតុដែលអាចកើតមាន:**
1. ឧបករណ៍មិនត្រូវបានចុះបញ្ជីក្នុងពេលចាប់ផ្ដើមម៉ាស៊ីនមេ
2. ម៉ាស៊ីនមេបានគាំងបន្ទាប់ពីចាប់ផ្ដើម
3. `tools/list` កម្មវិធីដោះស្រាយត្រឡប់អារេទទេ

**ជំហានបំបាត់កំហុស:**
1. ពិនិត្យកំណត់ហេតុសាររកមើល `tools/list` ការឆ្លើយតប
2. បន្ថែមការកត់ត្រាទៅកូដចុះបញ្ជីឧបករណ៍របស់អ្នក
3. ផ្ទៀងផ្ទាត់ថា `@mcp.tool()` មាន decorator (Python)

### ស្ថានការណ៍ទី ៣៖ ឧបករណ៍ត្រឡប់កំហុស

**រោគសញ្ញា:** ការហៅឧបករណ៍ត្រឡប់ការឆ្លើយតបដែលមានកំហុស

**វិធីសាស្ត្របំបាត់កំហុស:**
1. អានសារកំហុសដោយប្រុងប្រយ័ត្ន
2. ពិនិត្យថាប្រភេទប៉ារ៉ាម៉ែត្រត្រូវនឹងស្គីម៉ាឬទេ
3. បន្ថែម try/catch ជាមួយសារកំហុសលម្អិត
4. ពិនិត្យកំណត់ហេតុម៉ាស៊ីនមេរកមើល stack trace

**ឧទាហរណ៍ការដោះស្រាយកំហុសដែលបានកែលម្អ:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### ស្ថានការណ៍ទី ៤៖ មាតិកាធនធានទទេ

**រោគសញ្ញា:** ធនធានត្រឡប់មកវិញ ប៉ុន្តែមាតិកាទទេ ឬជា null

**បញ្ជីត្រួតពិនិត្យ:**
1. ✅ ផ្លូវឯកសារ ឬ URI ត្រឹមត្រូវ
2. ✅ ម៉ាស៊ីនមេមានសិទ្ធិអានធនធាន
3. ✅ មាតិកាធនធានត្រូវបានត្រឡប់មកវិញត្រឹមត្រូវ

---

## មុខងារកម្រិតខ្ពស់របស់ Inspector

### បឋមកថាផ្ទាល់ខ្លួន (HTTP និង SSE)

ពាក្យបញ្ជាទាំងនេះប្រើ token ជាតម្លៃជំនួស។ ជៀសវាងការបញ្ជូនព័ត៌មានសម្ងាត់ពិតតាម
បន្ទាត់ពាក្យបញ្ជា ដែលដំណើរការផ្សេងទៀត ឬប្រវត្តិ shell អាចបង្ហាញវាបាន។

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Stack Trace សម្រាប់កំហុស Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ឬ `DEBUG`) ធ្វើឱ្យ Inspector បង្ហាញ stack trace ពេញលេញនៅពេលវាបរាជ័យ។ ដើម្បីមើលថាម៉ាស៊ីនមេរបស់អ្នកកំពុងធ្វើអ្វី សូមពិនិត្យលទ្ធផល stderr របស់វា ដែល Inspector បង្ហាញក្នុង Web UI ព្រមទាំងសារនៅក្នុងផ្ទាំងប្រវត្តិ។

### ការកត់ត្រាសម័យប្រើប្រាស់

Inspector អាចនាំចេញកំណត់ហេតុសារសម្រាប់វិភាគពេលក្រោយ៖
1. ចុច **នាំចេញកំណត់ហេតុ** ក្នុងផ្ទាំងសារ
2. រក្សាទុកឯកសារ JSON
3. មុនពេលចែករំលែក សូមដកព័ត៌មានសម្ងាត់ token ទិន្នន័យផ្ទាល់ខ្លួន និងព័ត៌មាន
   រសើបផ្សេងទៀតចេញពីកំណត់ហេតុ។

---

## ការអនុវត្តល្អបំផុត

1. **សាកល្បងឱ្យបានឆាប់ និងញឹកញាប់** - ប្រើ Inspector ក្នុងអំឡុងពេលអភិវឌ្ឍ មិនមែនប្រើតែពេលមានបញ្ហាទេ
2. **ចាប់ផ្ដើមពីភាពសាមញ្ញ** - សាកល្បងការតភ្ជាប់មូលដ្ឋាន មុនពេលហៅឧបករណ៍ស្មុគស្មាញ
3. **ពិនិត្យស្គីម៉ា** - កំហុសជាច្រើនកើតពីប្រភេទប៉ារ៉ាម៉ែត្រមិនត្រូវគ្នា
4. **អានសារកំហុស** - កំហុស MCP ជាទូទៅពណ៌នាបានច្បាស់លាស់
5. **ទុក Inspector ឱ្យបើកជានិច្ច** - វាជួយរកឃើញបញ្ហានៅពេលអ្នកកំពុងអភិវឌ្ឍ

---

## សេចក្ដីសង្ខេប

Inspector ជួយអ្នកស្វែងរក និងហៅមុខងារម៉ាស៊ីនមេ ព្រមទាំងស៊ើបអង្កេត
ការឆ្លើយតប។ ប្រើរបៀបពិធីការទំនើបសម្រាប់ឧទាហរណ៍ក្នុងមេរៀននេះ។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

1. តើ Inspector បង្ហាញអ្វីនៅពេលអ្នករាយបញ្ជីឧបករណ៍?
2. តើការហៅឧបករណ៍ក្នុងមូលដ្ឋានដែលជោគជ័យបញ្ជាក់ថាការដាក់ប្រើពីចម្ងាយមានសុវត្ថិភាពឬទេ?

បញ្ជីឧបករណ៍ពណ៌នាអំពីឧបករណ៍ដែលមាននៅលើម៉ាស៊ីនមេ។ ការហៅដែលជោគជ័យជួយ
ពិនិត្យឥរិយាបថ ប៉ុន្តែមិនអាចបញ្ជាក់សុវត្ថិភាពនៃការដាក់ប្រើពីចម្ងាយបានទេ។

## បន្ទាប់ទៅ

បន្តទៅ [សុវត្ថិភាព MCP](../../02-Security/README.md). បន្ទាប់មកអនុវត្តតាម
[ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណសាមញ្ញ](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)និង
[សុវត្ថិភាព Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
បន្ទាប់ពីនោះ សូមត្រឡប់ទៅ [ការសាកល្បង](../08-testing/README.md) និង
[ការដាក់ប្រើ](../09-deployment/README.md).

---

## ធនធានបន្ថែម

- [ឃ្លាំង GitHub របស់ MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [លក្ខណៈបច្ចេកទេស MCP - សារពិធីការ](https://modelcontextprotocol.io/specification/2026-07-28/)
- [លក្ខណៈបច្ចេកទេស JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->