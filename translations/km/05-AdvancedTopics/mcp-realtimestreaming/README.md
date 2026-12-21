# ដំណើរការទិន្នន័យពេលវេលាជាក់ស្តែងតាមរយៈ MCP

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ឧទាហរណ៍ដែលអាចដំណើរការបានប្រើ Python **3.13.17** និង `mcp` **2.3.0** ពី
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ដំណាក់កាលទី 5 · កម្រិតខ្ពស់ · ប៉ាន់ស្មាន 60–120 នាទី**, មិនរាប់បញ្ចូលការរៀបចំ ការទាញយក
និងការផ្ដល់ធនធានលើ cloud ទេ។ សូមបញ្ចប់ [ម៉ូឌុល 09](../../09-CaseStudy/README.md)
ហើយរៀបចំ [បរិស្ថានសាកល្បងក្នុងតំបន់](../README.md#run-and-validate).
Broker គឺជាសេវាកម្មដែលទទួល និងចែកចាយព្រឹត្តិការណ៍រវាងកម្មវិធី។
ការជាវ Pulsar កំណត់ពីរបៀបដែលអ្នកប្រើប្រាស់ចែករំលែក និងទទួលស្គាល់សារជា។
ព្រឹត្តិការណ៍ដែលផ្ញើដោយម៉ាស៊ីនមេ (SSE) គឺជាវិធីមួយដែលម៉ាស៊ីនមេផ្ញើព្រឹត្តិការណ៍តាម HTTP។

## គោលបំណងសិក្សា

- បែងចែករវាងការផ្សាយទិន្នន័យរបស់ broker និងការផ្សាយការឆ្លើយតបរបស់ MCP។
- ដំណើរការបណ្តុំព្រឹត្តិការណ៍ដែលមានដែនកំណត់ ជាមួយនឹងវឌ្ឍនភាពកំណត់តាមសំណើ។
- អនុវត្តគោលការណ៍គ្រប់គ្រងសម្ពាធត្រឡប់ ការបោះបង់ លំដាប់ និងការចាក់ផ្សាយឡើងវិញ។
- ជ្រើសរើសរវាងចំណុចទាញ task ការជាវ និងវឌ្ឍនភាពសំណើ ហើយ
  ស្ដារឡើងវិញពីកំហុសរបស់ជម្រើសនីមួយៗ។
- រចនាការរួមបញ្ចូល Kafka//Pulsar នៅពីក្រោយ endpoint MCP ដែលអាចធ្វើអន្តរប្រតិបត្តិការ។

## ដំណើរការឧទាហរណ៍

ចាប់ផ្ដើមជាមួយ `stream_observations` ក្នុង
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). វាដំណើរការការសង្កេតសំយោគចំនួន 1-10
រាយការណ៍វឌ្ឍនភាពក្រោយការសង្កេតនីមួយៗ ហើយត្រឡប់លទ្ធផល
មានរចនាសម្ព័ន្ធចុងក្រោយ។ តម្លៃសំយោគទាំងនេះជាទិន្នន័យសាកល្បងដែលបានកំណត់ច្បាស់ មិនមែនជា
ជម្រើសបម្រុងសម្រាប់ប្រើក្នុងផលិតកម្ម នៅពេល broker មានបញ្ហាទេ។

ពី `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

ការសាកល្បងហៅតាម SDK ផ្លូវការ ផ្ទៀងផ្ទាត់លំដាប់ការសង្កេត និង
ការអាប់ដេតវឌ្ឍនភាពចំនួនបី ហើយពិនិត្យលទ្ធផល `resultType: "complete"`.
ក្នុងលទ្ធផលរបស់ client សូមរកមើលលទ្ធផលដែលមានការសង្កេតបី ជាមួយនឹង
តម្លៃលំដាប់ `0`, `1`, និង `2`. ប្រសិនបើការនាំចូល Python បរាជ័យ សូមបើកដំណើរការ
បរិស្ថានពី [ការរៀបចំម៉ូឌុល](../README.md#run-and-validate).
អាដាប់ទ័រ [ជួរ](../../../../05-AdvancedTopics/samples/queue_transport.py) បង្ហាញពីជួរ
ដែលមានសារមួយ និងការសម្អាតការដឹកជញ្ជូនដែលកំណត់លទ្ធផលជាក់លាក់។

## ស្ទ្រីមបីប្រភេទខុសគ្នា

| ស្ទ្រីម | គោលបំណង | រយៈពេលដំណើរការ |
| --- | --- | --- |
| ប្រធានបទ Broker | ព្រឹត្តិការណ៍ជាប់លាប់ និងចំណុចត្រួតពិនិត្យ | ឯករាជ្យពី MCP |
| ការឆ្លើយតបរបស់ឧបករណ៍/វឌ្ឍនភាព | រាយការណ៍ការងារសម្រាប់ប្រតិបត្តិការមួយ | សំណើនោះ |
| `subscriptions/listen` | ការជូនដំណឹងអំពីការផ្លាស់ប្ដូរដែលបានជ្រើសរើស | ស្ទ្រីម POST មួយ |

កុំផ្ញើទិន្នន័យតេឡេមេទ្រីតាមអំពើចិត្តជាការជូនដំណឹងអំពីការផ្លាស់ប្ដូរធនធាន MCP ឬទុក
សំណើឧបករណ៍ឱ្យបើកជារៀងរហូតក្នុងនាមជាការជាវ broker ទូទៅ។ សូមបង្ហាញសំណួរ
ដែលមានដែនកំណត់ រូបថតស្ថានភាព ឬចំណុចទាញ cursor ដែលម៉ាស៊ីនមេបង្កើត សមស្របនឹង
កម្មវិធី។ ចំណុចទាញត្រូវផុតកំណត់ អាចដកហូតបាន និងត្រូវផ្ទៀងផ្ទាត់សិទ្ធិរាល់ពេលប្រើ។

MCP មិនមានការចាប់ផ្ដើម ឬសម័យពិធីការទូទាំងការតភ្ជាប់ទេ។ ស្ទ្រីមការឆ្លើយតបដែល
ខូច នឹងបាត់បង់សំណើដែលកំពុងដំណើរការ។ Streamable HTTP បច្ចុប្បន្នមិន
បន្តឡើងវិញតាមរយៈលេខសម្គាល់ព្រឹត្តិការណ៍ SSE ឬ `Last-Event-ID`ទេ។ Cursor របស់កម្មវិធីអាច
គាំទ្រការចាក់ផ្សាយឡើងវិញដោយចេតនា ប៉ុន្តែមិនមែនជាការបន្តដំណើរការដឹកជញ្ជូនឡើងវិញទេ។

## សួរម្ដងទៀតនៅពេលក្រោយ ប្រាប់ខ្ញុំនៅពេលវាផ្លាស់ប្ដូរ ឬប្រាប់ខ្ញុំថាវាកំពុងដំណើរការយ៉ាងដូចម្ដេច

នៅពេល client មិនអាចរង់ចាំការឆ្លើយតបដោយសាមញ្ញបានទេ វាកំពុងសួរសំណួរមួយក្នុងចំណោម
សំណួរបី។ MCP 2026-07-28 ឆ្លើយតបសំណួរនីមួយៗដោយប្រើយន្តការខុសគ្នា ហើយ
យន្តការនីមួយៗមានរបៀបបរាជ័យខុសគ្នា។ ជ្រើសរើសតាមសំណួរដែលអ្នកកំពុងសួរ មិនមែនតាមពាក្យ
«ការផ្សាយ» ទេ៖

| លំនាំ | យន្តការ MCP | ស្ទ្រីមដែលប្រើ | អ្នកចាប់ផ្ដើម | អ្វីកើតឡើងនៅពេលមានបញ្ហា | អ្វីដែល client ធ្វើបន្ទាប់ | មន្ទីរពិសោធន៍ |
| --- | --- | --- | --- | --- | --- | --- |
| **សួរម្ដងទៀតនៅពេលក្រោយ** | ផ្នែកបន្ថែម Tasks, `io.modelcontextprotocol/tasks`. វាជាផ្នែកបន្ថែម Beta ដែលអ្នកជ្រើសរើសបើកប្រើ មិនមែនជាពិធីការស្នូលទេ។ ការហៅមួយត្រឡប់ចំណុចទាញ task មក ហើយបន្ទាប់មកអ្នកប្រើ `tasks/get`, `tasks/update`, និង `tasks/cancel`. | មិនមានស្ទ្រីមណាមួយត្រូវបានបើកចំហទុកទេ។ ការស្ទង់មតិនីមួយៗគឺជាសំណើខ្លីមួយដែលមានការឆ្លើយតបផ្ទាល់ខ្លួន។ | Client ប្រកាសផ្នែកបន្ថែមនេះ។ ម៉ាស៊ីនមេសម្រេចថាតើត្រូវត្រឡប់ចំណុចទាញឬអត់ សម្រាប់សំណើនីមួយៗ។ | របស់អ្នកហៅផ្សេងទៀត `tasks/get` ទទួលបាន `-32602`. A `tasks/cancel` ត្រូវបានទទួលស្គាល់ ខណៈ task នៅតែ `working`. | រក្សាទុក ID របស់ task ក្នុងឃ្លាំងផ្ទុកទិន្នន័យជាប់លាប់ ហើយស្ទង់មតិតាម `pollIntervalMs` រហូតដល់ task ឈានដល់ស្ថានភាពចុងក្រោយ។ | [មន្ទីរពិសោធន៍ Tasks](../mcp-tasks/README.md#run-the-lab) |
| **ប្រាប់ខ្ញុំនៅពេលកាតាឡុកផ្លាស់ប្ដូរ** | ស្នូល `subscriptions/listen`, ជាមួយតម្រងដូចជា `toolsListChanged` ឬ `resourceSubscriptions`, ការទទួលស្គាល់ និងការជូនដំណឹងដែលមានស្លាក subscription ID។ | ស្ទ្រីមការឆ្លើយតបយូរអង្វែងរបស់សំណើស្ដាប់ផ្ទាល់។ | Client ជាអ្នកចាប់ផ្ដើម ដោយបញ្ជាក់ប្រភេទការជូនដំណឹងដែលខ្លួនចង់បាន។ | ស្ទ្រីមបញ្ចប់ដោយគ្មានលទ្ធផល `subscriptions/listen` . ការផ្លាស់ប្ដូរដែលកើតឡើងពេលវាផ្អាក មិនត្រូវបានចាក់ផ្សាយឡើងវិញទេ។ | ស្ដាប់ម្ដងទៀតដោយប្រើ request ID ថ្មី រង់ចាំការទទួលស្គាល់ថ្មី រួចអានទិន្នន័យដែលអ្នកពឹងផ្អែកលើឡើងវិញ។ | [មន្ទីរពិសោធន៍ Subscriptions](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ប្រាប់ខ្ញុំថាសំណើនេះកំពុងដំណើរការយ៉ាងដូចម្ដេច** | ស្នូល `notifications/progress`, ផ្គូផ្គងនឹង `progressToken` ដែលសំណើបានផ្ញើក្នុង `_meta`. | ស្ទ្រីមការឆ្លើយតបរបស់សំណើតែមួយនោះ។ | Client ជាអ្នកចាប់ផ្ដើម ដោយផ្ញើ `progressToken`. ម៉ាស៊ីនមេសម្រេចថាតើត្រូវរាយការណ៍ឬអត់។ | ការឆ្លើយតបបាត់បង់ក្រោយវឌ្ឍនភាពឈានដល់ 2 ក្នុងចំណោម 2។ គ្មានអ្វីបន្តស្ទ្រីម ឬផ្ញើការឆ្លើយតបឡើងវិញទេ។ | អានម្ដងទៀតដើម្បីដឹងលទ្ធផល ឬផ្ញើសំណើថ្មីដែលមាន request ID ថ្មី។ សូមផ្ញើសោប្រតិបត្តិការជាមួយការសរសេរទិន្នន័យ។ | [មន្ទីរពិសោធន៍ Subscriptions, ស្ទ្រីមការហៅ](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

អ្នកអាចប្រើវារួមគ្នាបាន។ មន្ទីរពិសោធន៍ subscriptions ទុកស្ទ្រីមស្ដាប់មួយឱ្យបើក
ខណៈវាហៅឧបករណ៍ដែលរាយការណ៍វឌ្ឍនភាព ហើយ client បែងចែកទាំងពីរ
ដោយប្រើ `subscriptionId` និង `progressToken`.

### ចាប់យក និងពិនិត្យដាន

ដានកំហុសនីមួយៗខាងក្រោមបានមកពីការដំណើរការពិតនៃកូដម៉ាស៊ីនមេផ្ទាល់របស់មន្ទីរពិសោធន៍
មិនមែនជាឧទាហរណ៍ដែលសរសេរដោយដៃទេ។ [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ដំណើរការ
សេណារីយ៉ូនីមួយៗក្នុងដំណើរការ Python ដាច់ដោយឡែក កត់ត្រារាល់សារ និងបញ្ចូល
កំហុសមួយ។ ពី `05-AdvancedTopics/mcp-realtimestreaming/traces`, ដំណើរការ៖

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ដំណើរការមន្ទីរពិសោធន៍ទាំងពីរឡើងវិញ ហើយប្រៀបធៀបការចាប់យកថ្មីជាមួយទិន្នន័យ
សាកល្បងដែលបានរក្សាទុក។ វាបង្ហាញ `Checked 3 fixtures: a fresh capture of each lab matches.`
ដំណើរការស្គ្រីបដោយគ្មាន `--check` ដើម្បីសរសេរជាន់លើទិន្នន័យសាកល្បង បន្ទាប់ពីមន្ទីរពិសោធន៍ផ្លាស់ប្ដូរ។
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) អានតែទិន្នន័យសាកល្បងដែលបានរក្សាទុកប៉ុណ្ណោះ ដូច្នេះវា
មិនត្រូវការបណ្ដាញទេ។ វាបញ្ចប់ដោយ `Ran 19 tests` និង `OK`, ហើយការសាកល្បងនីមួយៗមានឈ្មោះ
តាមសេចក្ដីអះអាងដែលវាពិនិត្យ ដូចជា
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

សម្រង់នីមួយៗត្រូវបានសង្ខេបមកជាមួយមួយបន្ទាត់ក្នុងមួយសារ៖

- `->` គឺពី client ទៅម៉ាស៊ីនមេ, `<-` គឺពីម៉ាស៊ីនមេទៅ client ហើយ `XX` គឺជាសារ
  របស់ម៉ាស៊ីនមេដែល relay សាកល្បងបានទម្លាក់។
- `#` បន្ទាត់បង្ហាញអ្វីដែលកម្មវិធី client បានឃើញ ឬជំហានដែលមន្ទីរពិសោធន៍បានអនុវត្ត។
- សម្រង់មិនបង្ហាញ `jsonrpc`, កំណែពិធីការតាមសំណើ `_meta` (, ព័ត៌មាន client និងសមត្ថភាព
  ទេ), ព័ត៌មានជំនួយឃ្លាំងសម្ងាត់ TTL ត្រាពេលវេលា task
  `isError: false`, មាតិកា `type`, និងធនធាន `uri` និង `mimeType` នៅក្នុង
  លទ្ធផលនៃការអាន។ វាក៏មិនបង្ហាញការផ្លាស់ប្ដូរ `server/discover` និង `tools/list`
  ដែរ។ វារក្សាទុក `progressToken` និង subscription ID។ ទិន្នន័យសាកល្បងមាន
  សារទាំងអស់ ហើយ `test_readme_excerpts_come_from_the_fixtures`
  ពិនិត្យបន្ទាត់សម្រង់នីមួយៗផ្ទៀងនឹងវា។

### ដានកំហុស៖ សួរម្ដងទៀតនៅពេលក្រោយ

ប្រភព៖ [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
បានចាប់យកពី [មន្ទីរពិសោធន៍ Python Tasks](../mcp-tasks/solution/python/README.md)
តាម Streamable HTTP ក្នុងអង្គចងចាំ។ រាល់ `->` និង `<-` គូនីមួយៗគឺជា POST មួយ និងការឆ្លើយតប HTTP របស់វា។ Alice និង Bob ជា client ដាច់ដោយឡែកពីគ្នា ដែលមាន bearer token ផ្ទាល់ខ្លួន
ដូច្នេះម្នាក់ៗចាប់ផ្ដើមពី request ID 1 ដោយ
ជំនួស task ID ចៃដន្យ ហើយទិន្នន័យសាកល្បងមិនដែលកត់ត្រា `server/discover`. `<taskId>`
header ឡើយ។ `Authorization`
អ្វីដែលវាបង្ហាញ

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ចំណុចទាញ task មិនមែនជាព័ត៌មានសម្ងាត់សម្រាប់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណទេ ហើយការទទួលស្គាល់ការបោះបង់:** មិនមានន័យថាការងារបានបញ្ចប់ទេ។ Bob ត្រូវបានបដិសេធ ហើយ task របស់ Alice
នៅតែជា
រហូតដល់ការស្ទង់មតិនៅពេលក្រោយបង្ហាញ `working` ក្នុង `cancelled`.

ការឆ្លើយតប `tasks/get` , `resultType: "complete"` ពិពណ៌នាអំពីការឆ្លើយតបផ្ទាល់
និង `status` ពិពណ៌នាអំពី task។ វិធានទាំងនេះមកពី
[លក្ខណៈបច្ចេកទេស Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [ការបោះបង់ Task](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «នៅពេលជោគជ័យ ម៉ាស៊ីនមេ **ត្រូវតែ** ទទួលស្គាល់សំណើដោយផ្ញើ
  លទ្ធផលទទេ»។ ស្ថានភាពដែលអាចសង្កេតឃើញរបស់ task "**អាច** នៅតែជា `working` (ឬស្ថានភាព
  ផ្សេងទៀតដែលមិនទាន់ជាស្ថានភាពចុងក្រោយ) បន្ទាប់ពីការទទួលស្គាល់»។ «ការបោះបង់គឺជា
  **កិច្ចសហការ**: សំណើនេះបង្ហាញពីបំណង ហើយម៉ាស៊ីនមេសម្រេចថាតើ
  និងពេលណាត្រូវអនុវត្តតាម»។
- [ការពិចារណាផ្នែកសុវត្ថិភាព](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «ម៉ាស៊ីនមេ **ត្រូវតែ** អនុវត្តការត្រួតពិនិត្យការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងសិទ្ធិលើសំណើ
  ពាក់ព័ន្ធនឹង task នីមួយៗ ដើម្បីធានាថា client មានសិទ្ធិចូលប្រើ
  task នោះ»។
- [ការស្ទង់មតិ Task](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «Client **គួរតែ** រក្សាទុក ID របស់ task ក្នុងឃ្លាំងផ្ទុកទិន្នន័យជាប់លាប់ ដើម្បីឱ្យការស្ទង់មតិអាច
  បន្តបានបន្ទាប់ពីគាំង ឬចាប់ផ្ដើមឡើងវិញ»។

សម្រាប់ «Invalid or nonexistent `taskId`», កំហុសពិធីការនៅក្នុងលក្ខណៈបច្ចេកទេស
[ចែងថា «ម៉ាស៊ីនមេ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ត្រូវតែ **ត្រឡប់កំហុសនេះសម្រាប់** », មានន័យថា `tasks/get`. លក្ខណៈបច្ចេកទេស `-32602`មិនកំណត់កំហុសសម្រាប់ task របស់អ្នកហៅផ្សេងទៀតទេ។ ការត្រឡប់
កំហុសដូចគ្នានេះគឺជា
`-32602` ការអនុវត្ត
[របស់មន្ទីរពិសោធន៍](../mcp-tasks/README.md#practice-in-this-lab), ដូច្នេះអ្នកហៅមិនអាច
ដឹងថា task របស់អ្នកដទៃមានឬអត់ទេ។ លក្ខណៈបច្ចេកទេសក៏អនុញ្ញាតឱ្យ client ឈប់
ស្ទង់មតិ បន្ទាប់ពីវាហៅ `tasks/cancel`ដែរ។ ប្រសិនបើលទ្ធផលសំខាន់សម្រាប់អ្នក សូមបន្ត
ស្ទង់មតិ៖ ការងារអាចនៅតែបញ្ចប់ជា `completed`.

### ដានកំហុស៖ ប្រាប់ខ្ញុំនៅពេលកាតាឡុកផ្លាស់ប្ដូរ

ប្រភព៖
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
បានចាប់យកពី [មន្ទីរពិសោធន៍ subscriptions](../../03-GettingStarted/19-subscriptions/README.md)
តាមស្ទ្រីមក្នុងអង្គចងចាំរបស់ SDK ផ្លូវការ ដែលផ្ទុកសារដូចគ្នានឹង
stdio។ `A`, `writer`, និង `B` គឺជាការតភ្ជាប់ client បីទៅកាន់ម៉ាស៊ីនមេមួយ និង
ក្តារមួយ។ Request ID ជារបស់ SDK ផ្ទាល់ ហើយគ្មានអ្វីត្រូវបានលាក់បាំងទេ។

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**អ្វីដែលវាបង្ហាញ:** ស្ទ្រីមស្ដាប់ថ្មីទទួលបាន ID ថ្មី និងការទទួលស្គាល់ថ្មី
ប៉ុន្តែមិនទទួលបានការផ្លាស់ប្ដូរដែលខកខានទេ។ Client ដឹងពី
`Missed during disconnect` វាបានតែតាមរយៈការអានក្តារឡើងវិញ ដែលបានផ្លាស់ពី
revision 0 ទៅ revision 1។

វិធានទាំងនេះមកពីទំព័រ
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
៖

- [ការទទួលស្គាល់](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  «ម៉ាស៊ីនមេ **ត្រូវតែ** ផ្ញើ `notifications/subscriptions/acknowledged` ជាសារ
  ដំបូងដែលមាន subscription ID នៅក្នុង `_meta` ក្រោម
  `io.modelcontextprotocol/subscriptionId`".
- [ការបិទដោយរលូន](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ការដឹកជញ្ជូនដែលបិទដោយគ្មានលទ្ធផលបញ្ចប់ «បង្ហាញពីការផ្ដាច់ដែល
  មិនបានរំពឹងទុក ដែល client **អាច** ចាត់ទុកជាកត្តាជំរុញឱ្យ
  ភ្ជាប់ឡើងវិញ»។ នៅលើ stdio «client **ត្រូវតែ** ផ្ញើម្ដងទៀត `subscriptions/listen` ដើម្បី
  បង្កើតការជាវរបស់វាឡើងវិញ — ម៉ាស៊ីនមេមិនរក្សាទុកស្ថានភាពការជាវ
  ឆ្លងកាត់ការតភ្ជាប់ឡើងវិញទេ»។

គ្មានអ្វីនៅលើស្ទ្រីមថ្មីផ្ញើការផ្លាស់ប្ដូរដែលខកខានឡើងវិញទេ ដូច្នេះការអានឡើងវិញបន្ទាប់ពី
ការទទួលស្គាល់ថ្មី គឺជាវិធីដែល client តាមឱ្យទាន់។ មន្ទីរពិសោធន៍ជាវការអាប់ដេតរបស់ធនធានមួយ។
តម្រង `toolsListChanged`, `promptsListChanged`, និង
`resourcesListChanged` ប្រើស្ទ្រីមស្ដាប់ ការទទួលស្គាល់ និងការស្ដារឡើងវិញដូចគ្នា ប៉ុន្តែដាននេះមិនបានសាកល្បងវាទេ។
ដានកំហុស៖ ប្រាប់ខ្ញុំថាសំណើនេះកំពុងដំណើរការយ៉ាងដូចម្ដេច

### ប្រភព៖

progress-request-status.json [បានចាប់យកពីឧបករណ៍](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
និង `import_tasks` របស់មន្ទីរពិសោធន៍ subscriptions តាម `add_task` ស្ទ្រីមក្នុងអង្គចងចាំដូចគ្នា។ ការតភ្ជាប់
មានស្ទ្រីមស្ដាប់ `C` បើករួចហើយ។ Relay ទម្លាក់ការឆ្លើយតបពីរ៖
`listen-1` លទ្ធផលបន្ទាប់ពី `import_tasks` ការជូនដំណឹងអំពីវឌ្ឍនភាពទាំងពីរ និងការឆ្លើយតបចំពោះ
ដែលមានសោ។ ការអស់ពេលមួយវិនាទីរបស់ SDK `add_task`បន្ទាប់មករាយការណ៍
អ្វីដែលវាបង្ហាញ `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**វឌ្ឍនភាពឈានដល់ 2 ក្នុងចំណោម 2 ប៉ុន្តែការឆ្លើយតបមិនបានមកដល់ទេ ដូច្នេះ:** ការឆ្លើយតបចុងក្រោយមិនបានមកដល់ទេ។
ការជូនដំណឹងអំពីវឌ្ឍនភាពបានប្រាប់អតិថិជនថាការងារកំពុងដំណើរការ ប៉ុន្តែមិនបានប្រាប់ថាវាបញ្ចប់ដោយរបៀបណាទេ។ អតិថិជន
ដឹងលទ្ធផលនៃការនាំចូលដោយការអាន ហើយសាកល្បងសរសេរម្តងទៀតជាសំណើថ្មី
(លេខសម្គាល់ 4 មិនមែន 3) ដោយប្រើសោប្រតិបត្តិការដដែល ដែលម៉ាស៊ីនមេមិនអនុវត្ត
ពីរដង។

ច្បាប់ទាំងនេះមានប្រភពពីការបញ្ជាក់បច្ចេកទេស៖

- [កំណត់ហេតុនៃការផ្លាស់ប្តូរ ការផ្លាស់ប្តូរធំទី 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «ការជូនដំណឹងដែលមានវិសាលភាពត្រឹមសំណើ ដូចជា `notifications/progress` និង
  `notifications/message` បន្តហូរតាមស្ទ្រីមឆ្លើយតបរបស់
  សំណើដែលវាពាក់ព័ន្ធ មិនមែនតាម `subscriptions/listen` ស្ទ្រីមទេ»។
- [កំណត់ហេតុនៃការផ្លាស់ប្តូរ ការផ្លាស់ប្តូរធំទី 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «ស្ទ្រីមឆ្លើយតបដែលដាច់ នឹងធ្វើឱ្យបាត់បង់សំណើដែលកំពុងដំណើរការ។ អតិថិជន **ត្រូវតែ**
  ផ្ញើសំណើនោះឡើងវិញជាសំណើថ្មីដែលមានលេខសម្គាល់សំណើថ្មី»។
- [វឌ្ឍនភាព](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «ការជូនដំណឹងអំពីវឌ្ឍនភាព **ត្រូវតែ** បញ្ឈប់បន្ទាប់ពីបញ្ចប់»។
- [ការលុបចោល](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  នៅលើ stdio «អតិថិជន **ត្រូវតែ** ផ្ញើ `notifications/cancelled`
  ការជូនដំណឹងដែលយោងទៅលេខសម្គាល់សំណើ»។ នៅលើ Streamable HTTP «ការបិទ
  ស្ទ្រីមឆ្លើយតប SSE គឺជាសញ្ញាលុបចោល»។

នៅលើស្ទ្រីមក្នុងអង្គចងចាំទាំងនេះ ដូចនៅលើ stdio ដែរ បច្ចុប្បន្នភាព listen និងវឌ្ឍនភាព
ប្រើឆានែលតែមួយ `subscriptionId` ហើយ `progressToken` រក្សាវាឱ្យដាច់ពីគ្នា។ នៅលើ
Streamable HTTP វឌ្ឍនភាពនឹងហូរតាមស្ទ្រីម `tools/call` SSE ផ្ទាល់របស់ POST។
ការឆ្លើយតប `-32001` គឺជាកូដអស់ពេលរបស់ Python SDK មិនមែនជាកំហុសក្នុងការបញ្ជាក់បច្ចេកទេសទេ៖
កំណត់ហេតុនៃការផ្លាស់ប្តូរទុក `-32000` ឱ្យ `-32019` កំណត់ដោយការអនុវត្ត។ អាគុយម៉ង់
`operation_key` គឺជាការអនុវត្តផ្នែកវិស្វកម្មរបស់មន្ទីរពិសោធន៍ មិនមែនជាលក្ខណៈពិសេសរបស់ពិធីការទេ
សូមមើល [ឧបករណ៍ជំនួយសម្រាប់ភាពជឿជាក់](../../08-BestPractices/reliability-sidecars/README.md).

## ភ្ជាប់ Kafka ឬ Pulsar នៅពីក្រោយឧបករណ៍

រក្សាម៉ាស៊ីនមេ MCP ស្តង់ដារជាចំណុចប្រទាក់សាធារណៈ ហើយប្រើ
អ្នកប្រើប្រាស់ consumer ខាងក្នុង។ សម្រាប់ Kafka កំណត់ topic/ការអនុញ្ញាត partition
កម្មសិទ្ធិរបស់ consumer group ការបញ្ជាក់ការប្តេជ្ញា offset និងការដោះស្រាយសារស្ទួន។ សម្រាប់ Pulsar
កំណត់ប្រភេទ subscription ការទទួលស្គាល់ ការបដិសេធការទទួលស្គាល់ និងគោលការណ៍
បញ្ជូនឡើងវិញ។ កុំប្រើ topic ឬ subscription ដែលផ្តល់ដោយម៉ូដែល ដើម្បីគេចចេញពី
បញ្ជីអនុញ្ញាត។

កំណត់ទំហំជួរខាងក្នុង ហើយប្រើការគ្រប់គ្រងលំហូរត្រឡប់ ជំនួសឱ្យការប្រើអង្គចងចាំគ្មានដែនកំណត់។
បញ្ជូនកាលកំណត់ និងការលុបចោលបន្ត ហើយបិទ consumer ក្នុងដំណើរការ
សម្អាតវដ្តជីវិត។ បែងចែកការទទួលស្គាល់ថាបានទទួលចេញពីការដំណើរការដោយជោគជ័យ។
កត់ត្រាចំណុចត្រួតពិនិត្យដែលមានសុវត្ថិភាព តែបន្ទាប់ពីលក្ខខណ្ឌមិនប្រែប្រួលរបស់កម្មវិធីត្រូវបានបំពេញ។
ទាំង MCP និង broker មិនធ្វើឱ្យផលប៉ះពាល់ចំហៀងកើតឡើងតែម្តងគត់ដោយស្វ័យប្រវត្តិទេ។

សម្រាប់ IoT ប្រើពេលវេលានៃព្រឹត្តិការណ៍ ហើយអនុញ្ញាតឱ្យមានទិន្នន័យអានដែលមកយឺត។ សម្រាប់ការសម្រេចចិត្តផ្នែកហិរញ្ញវត្ថុ ឬប្រតិបត្តិការ
កុំចាត់ទុកភាពយឺតយ៉ាវទាបថាស្មើនឹងភាពត្រឹមត្រូវ។ កំណត់គោលការណ៍សម្រាប់ទិន្នន័យចាស់ និង
លំដាប់មិនត្រឹមត្រូវ។ សម្រាប់ការវិភាគ បែងចែកការផ្ទុកទិន្នន័យឡើងវិញ/និងបំពេញទិន្នន័យខ្វះឡើងវិញ ចេញពីបន្ទុកការ
ស្នើសុំអន្តរកម្ម ហើយការពារកូតាដែលប្រើរួមគ្នា។

## សាកល្បង និងបង្ហាញភស្តុតាងអំពីដែនកំណត់

ជំនួសកម្មវិធីបង្កើតការសង្កេតសិប្បនិម្មិតដោយ broker ដែលអ្នកគ្រប់គ្រង ដោយរក្សា
ចំណុចប្រទាក់ឧបករណ៍ដែលមានដែនកំណត់។ សាកល្បងព្រឹត្តិការណ៍ស្ទួន និងមានលំដាប់ខុស ការបរាជ័យរបស់ consumer
cursor ដែលផុតកំណត់ ការលុបចោល និងជួរខាងក្នុងដែលពេញ។ វាស់
អាយុព្រឹត្តិការណ៍ពីចុងដល់ចុង ព្រមទាំងភាពយឺតយ៉ាវនៃសំណើ។

ឧទាហរណ៍ក្នុងមូលដ្ឋានសាកល្បងព្រំដែន MCP ប៉ុន្តែវាមិនបញ្ជាក់ពីការតភ្ជាប់
Kafka/Pulsar ដែលដំណើរការផ្ទាល់ ការចាក់ឡើងវិញដែលមានភាពធន់ ការដាក់ឱ្យប្រើលើ cloud ល្បឿនដំណើរការ ឬ
វេទិកាដំណើរការព្រឹត្តិការណ៍ពេញលេញទេ។ សាកល្បងចំណុចទាំងនោះដោយប្រើ broker ដែលបានរៀបចំរួច។

ដាននៃការបរាជ័យប្រើការដឹកជញ្ជូនក្នុងអង្គចងចាំ និងនាឡិកាក្លែងក្លាយ។ វាមិនបង្ហាញពីការដាច់បណ្តាញពិត
ការដាច់ស្ទ្រីមឆ្លើយតប Streamable HTTP នៅពាក់កណ្តាល
វឌ្ឍនភាព ឬមន្ទីរពិសោធន៍# Tasks ទេ។

## ពិនិត្យ និងសង្ខេប

តើស្ទ្រីមវឌ្ឍនភាពពីការហៅឧបករណ៍មួយ គឺជា subscription របស់ broker ដែលមានភាពធន់ឬ?
ទេ។ វាពាក់ព័ន្ធនឹងសំណើនោះ។ ការចាក់ឡើងវិញដែលមានភាពធន់ និងចំណុចត្រួតពិនិត្យ គឺជាបញ្ហាដាច់ដោយឡែករបស់
កម្មវិធី និង broker។ ឧទាហរណ៍ក្នុងមូលដ្ឋានដំណើរការបាច់សិប្បនិម្មិតដែលមានដែនកំណត់
មិនមែនព្រឹត្តិការណ៍ផ្ទាល់ទេ។

ម៉ាស៊ីនមេបានទទួលស្គាល់ `tasks/cancel`របស់អ្នក។ តើការងារបានឈប់ហើយឬនៅ? មិន
ចាំបាច់ទេ។ ការលុបចោលធ្វើឡើងដោយសហការគ្នា ដូច្នេះបន្តសួរតាមដាន ប្រសិនបើលទ្ធផល
មានសារៈសំខាន់។ ហើយប្រសិនបើស្ទ្រីម listen របស់អ្នកដាច់ សូម listen ម្តងទៀត ហើយអានឡើងវិញ៖ ស្ទ្រីមថ្មី
នឹងមិនចាក់ឡើងវិញនូវអ្វីដែលអ្នកបានខកខានទេ។

## បន្ទាប់

**មុន:** [ការស្វែងរកតាមគេហទំព័រ](../web-search-mcp/README.md) ·
**បន្ទាប់:** [ការស្វែងរកតាមគេហទំព័រពេលវេលាពិត](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->