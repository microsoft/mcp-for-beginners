# ប្រៀបធៀបជំនាញ កាតម៉ាស៊ីនមេ និងព្រឹត្តិការណ៍

> មេរៀននេះផ្អែកលើ [ការបញ្ជាក់លក្ខណៈ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ជំនាញ កាតម៉ាស៊ីនមេ និងព្រឹត្តិការណ៍ គឺជាផ្នែកបន្ថែមផ្លូវការរបស់ MCP។ ទាំងបីនេះស្ថិត
ក្នុង **បេតា**: "“ការប្រើប្រាស់ជាក់ស្តែងត្រូវបានស្វាគមន៍។ ការផ្លាស់ប្ដូរដែលប៉ះពាល់ដល់ភាពឆបគ្នានឹងត្រូវបានចងក្រងជាឯកសារ។” ផ្នែកបន្ថែមនីមួយៗ
ងាយធ្វើឱ្យយល់ច្រឡំថាជាអ្វីផ្សេង ហើយគ្មានផ្នែកណាមួយក្នុងចំណោមនោះផ្ដល់សិទ្ធិអនុញ្ញាត
ឱ្យធ្វើអ្វីមួយនោះទេ។ ទំព័រនេះប្រាប់អ្នកថា ផ្នែកនីមួយៗកំណត់ស្តង់ដារអ្វី របៀបដំណើរការរបស់វា
មានលក្ខណៈដូចម្តេច និងអ្វីខ្លះដែលវាមិនបានបញ្ជាក់។

សូមគិតអំពីសណ្ឋាគារមួយ។ ជំនាញគឺជានីតិវិធីដែលបានបោះពុម្ព ហើយបុគ្គលិកទទួលភ្ញៀវប្រគល់ឱ្យ
អ្នក ដោយមានត្រាបញ្ជាក់ថាបានមកពីតុទទួលភ្ញៀវនោះ។ កាតម៉ាស៊ីនមេគឺជាផ្លាកនៅខាង
មុខ។ ព្រឹត្តិការណ៍គឺដូចជាតុទទួលភ្ញៀវទូរសព្ទទៅបន្ទប់របស់អ្នក នៅពេលមានកញ្ចប់បញ្ញើមកដល់។ អ្នកនឹង
អាននីតិវិធីមុននឹងអនុវត្តតាម ពិនិត្យផ្លាកឱ្យផ្ទៀងផ្ទាត់នឹងអ្នកដែលនៅតុ
ទទួលភ្ញៀវ ហើយនៅតែសម្រេចដោយខ្លួនឯងថាតើត្រូវចុះទៅយកកញ្ចប់នោះឬអត់។

ផ្នែកបន្ថែមត្រូវបានបិទតាមលំនាំដើម។ ម៉ាស៊ីនមេប្រកាសផ្នែកបន្ថែមមួយនៅក្នុង
`server/discover`ហើយកម្មវិធីភ្ញៀវប្រើវាតែក្រោយពីបានជ្រើសចូលប្រើ និងឃើញសេចក្ដី
ប្រកាសនោះ។ Python SDK ដែលមន្ទីរពិសោធន៍នេះកំណត់ឱ្យប្រើ `mcp==2.3.0`មិនមានការគាំទ្រដែលភ្ជាប់មកជាមួយ
សម្រាប់ផ្នែកណាមួយក្នុងចំណោមទាំងបីនេះទេ៖ ការស្វែងរកក្នុងកូដប្រភពរបស់វាមិនឃើញ `skills/list`,
`skills/get`, `events/list`, `events/poll`ឬ `server-card`នោះទេ។ ដូច្នេះ
ផ្នែកតែមួយគត់នៅលើទំព័រនេះដែលអាចដំណើរការបាន គឺជម្រើសបន្ថែមកាតម៉ាស៊ីនមេ ដែលមន្ទីរពិសោធន៍នេះ
អនុវត្តដោយដៃ។

## សង្ខេបមួយភ្លែត

| | ជំនាញ | កាតម៉ាស៊ីនមេ | ព្រឹត្តិការណ៍ |
| --- | --- | --- | --- |
| **ផ្នែកបន្ថែម** | `io.modelcontextprotocol/skills` | កាតម៉ាស៊ីនមេ MCP, ប្រភេទមេឌៀ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **ដំណាក់កាល** | បេតា មិនទាន់បញ្ជាក់គោលដៅទេ | បេតា មិនទាន់បញ្ជាក់គោលដៅទេ | បេតា មិនទាន់បញ្ជាក់គោលដៅទេ |
| **ស្លាកបេតានៅលើទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម ចាប់តាំងពី** | 2026-10-29 (លក្ខណៈបច្ចេកទេសក៏បានផ្លាស់ទៅដំណាក់កាលនោះនៅ `specification/beta/` ថ្ងៃនោះដែរ) | 2026-10-29 | 2026-11-20 (លក្ខណៈបច្ចេកទេសត្រូវបានបន្ថែមក្នុងដំណាក់កាលបេតានៅ 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), ចុងក្រោយ។ បើកនៅ 2026-04-23 និងបញ្ចូលចូលនៅ 2026-09-13។ | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), ចុងក្រោយ។ បើកនៅ 2026-01-21 និងបញ្ចូលចូលនៅ 2026-10-06។ | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), ចុងក្រោយ។ បើកនៅ 2026-10-05 និងបញ្ចូលចូលនៅ 2026-11-19។ |
| **អ្វីដែលវាកំណត់ជាស្តង់ដារ** | ការផ្ដល់សេវា Agent Skills តាមរយៈ MCP៖ `skills/list`, `skills/get`, ជាជម្រើស `resources/directory/read`, និងធាតុជំនាញដែលមាន frontmatter ព្រមទាំង manifest នៃ digest ឯកសារ។ ឯកសារត្រូវបានអានដោយប្រើ `resources/read`. | ឯកសារ JSON ដែលពណ៌នាអត្តសញ្ញាណ និងព័ត៌មានលម្អិតនៃការតភ្ជាប់របស់ម៉ាស៊ីនមេមួយ មុនពេលអ្នកភ្ជាប់ទៅវា។ អាចរកឃើញតាមរយៈ AI Catalog នៅ `/.well-known/ai-catalog.json` | ការជាវព្រឹត្តិការណ៍ពីប្រព័ន្ធដើម ដោយប្រើអាគុយម៉ង់៖ `events/list`, បន្ទាប់មកទាញយកតាមចន្លោះ (`events/poll`), ផ្ញើរុញ (`events/stream`), ឬ webhook (`events/subscribe`) ជាមួយ cursor ដែលអាចបន្តដំណើរការឡើងវិញបាន |
| **អ្នកផ្ដល់សេវា** | ម៉ាស៊ីនមេ MCP ដែលបានតភ្ជាប់ តាមរយៈការតភ្ជាប់ MCP របស់អ្នក | ប្រតិបត្តិករម៉ាស៊ីនមេ តាមរយៈប្រភពដើម HTTP។ កាតាឡុកអាចចង្អុលទៅកាតនៅដែនផ្សេងៗ។ | ម៉ាស៊ីនមេ MCP ដែលបានតភ្ជាប់ និងភ្ជាប់ទៅប្រព័ន្ធដើម ដូចជាអ៊ីមែល ឬឧប្បត្តិហេតុ |
| **ពេលអ្នកអានវា** | បន្ទាប់ពី `server/discover` ប្រកាសផ្នែកបន្ថែមនេះ នៅពេល host បង្កើតបញ្ជីជំនាញរបស់វា ឬនៅពេលម៉ូដែល ឬអ្នកប្រើជ្រើសជំនាញមួយ | មុនពេលអ្នកភ្ជាប់ទៅម៉ាស៊ីនមេ HTTP ពីចម្ងាយ ឧទាហរណ៍ ដើម្បីកំណត់រចនាសម្ព័ន្ធការតភ្ជាប់ | បន្ទាប់ពី `server/discover` ប្រកាសផ្នែកបន្ថែមនេះ នៅពេលអ្នកជាវ និងរាល់ពេលមានព្រឹត្តិការណ៍មកដល់ |
| **អ្វីដែលវាមិនបានបញ្ជាក់** | ថាជំនាញនោះមានសុវត្ថិភាព ឬសរសេរដោយអ្នកដែលអ្នកគិតថាជាអ្នកសរសេរនោះទេ។ Digest បញ្ជាក់ថាឯកសារត្រូវគ្នានឹងធាតុប៉ុណ្ណោះ មិនមែនថាឯកសារ ឬធាតុនោះគួរឱ្យទុកចិត្តទេ។ ឈ្មោះជំនាញមិនបញ្ជាក់អ្នកនិពន្ធ ឬការគាំទ្រណាមួយឡើយ។ | អ្វីដែលមានសិទ្ធិអំណាចនោះទេ។ កម្មវិធីភ្ញៀវមិនត្រូវចាត់ទុកមាតិកាកាតថាមានសិទ្ធិអំណាច សម្រាប់ការសម្រេចចិត្តអំពីសុវត្ថិភាព ឬការគ្រប់គ្រងសិទ្ធិចូលប្រើឡើយ។ ការគាំទ្រផ្នែកបន្ថែមអាចខុសគ្នាតាមអ្នកប្រើ។ កាតមិនរាយបញ្ជីឧបករណ៍ណាមួយទេ។ | ថា payload ពិត ឬមានសុវត្ថិភាពទេ។ Payload មិនគួរឱ្យទុកចិត្ត ដូចលទ្ធផលឧបករណ៍ដែរ។ ការទទួលព្រឹត្តិការណ៍មិនដែលផ្ដល់សិទ្ធិឱ្យ agent ធ្វើសកម្មភាពឡើយ។ |
| **មិនដូចគ្នានឹង** | ជំនាញរបស់ក្រុមហ៊ុនផ្គត់ផ្គង់ ដូចជា [ជំនាញក្នុង Microsoft Foundry agents (កំពុងសាកល្បង)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)ដែលអ្នកបង្កើត និងកំណត់កំណែនៅក្នុងផលិតផលនោះ។ ជំនាញក្នុងប្រព័ន្ធឯកសារមូលដ្ឋាន ដែល host មិនត្រូវអនុញ្ញាតឱ្យជំនាញដែលបម្រើដោយ MCP ក្លែងធ្វើជាបានទេ។ ឧបករណ៍មួយ ដែលដំណើរការនៅលើម៉ាស៊ីនមេ ជំនួសឱ្យការណែនាំម៉ូដែល។ | បញ្ជីឈ្មោះ `server.json`ដែលអ្នកបោះពុម្ពផ្សាយដាក់ស្នើទៅ MCP Registry ក្រោម namespace ដែលបានផ្ទៀងផ្ទាត់។ `server/discover`ដែលមានសភាពបច្ចុប្បន្ន និងកំណត់តាមការតភ្ជាប់នីមួយៗ។ កាតាឡុកតាមអ្នកប្រើនៃឧបករណ៍ដែលអ្នកអាចហៅបាន។ | `notifications/tools/list_changed` និងផ្នែកផ្សេងទៀតនៃ `list_changed` ក្រុម ដែលគ្រាន់តែប្រាប់ថាបញ្ជីមួយបានផ្លាស់ប្ដូរ ហើយមិនមានអាគុយម៉ង់ payload ឬ cursor ទេ។ `notifications/resources/updated`. Tasks ដែលតាមដានប្រតិបត្តិការដែលកម្មវិធីភ្ញៀវចាប់ផ្ដើមដោយខ្លួនឯង។ |
| **ការគាំទ្រនៅក្នុង `mcp==2.3.0`** | គ្មាន | គ្មានទេ។ មន្ទីរពិសោធន៍នេះទាញយក និងផ្ទៀងផ្ទាត់កាតដោយប្រើកូដផ្ទាល់របស់វា។ | គ្មាន |
| **ក្នុងមន្ទីរពិសោធន៍នេះ** | ប្រៀបធៀបនៅទីនេះ មិនបានដំណើរការទេ | ជម្រើសបន្ថែម [បេតា](README.md#elective-check-a-server-card-against-serverdiscover) | ប្រៀបធៀបនៅទីនេះ មិនបានដំណើរការទេ |

សម្រាប់បញ្ជីក្នុង registry កាតម៉ាស៊ីនមេ `server/discover`, និង `tools/list`
សូមមើលទំព័រ
[វិធីបួនយ៉ាងដើម្បីស្វែងយល់អំពីម៉ាស៊ីនមេ](README.md#four-ways-to-learn-about-a-server).

## ការរកឃើញជំនាញដែលភ្ជាប់នឹងប្រភពដើម

អត្តសញ្ញាណរបស់ជំនាញគឺជាគូរវាងស្លាកដែល host កំណត់ឱ្យម៉ាស៊ីនមេដែលបានផ្ដល់
វា និង URI របស់ជំនាញ។ ម៉ាស៊ីនមេពីរអាចផ្ដល់
`skill://refunds/SKILL.md`ហើយវាជាជំនាញពីរដែលមិនពាក់ព័ន្ធគ្នា។

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. ម៉ាស៊ីនមេប្រកាស `resources` និង `io.modelcontextprotocol/skills` ក្នុង
   `server/discover`. កម្មវិធីភ្ញៀវហៅ `skills/list` និង `skills/get` តែក្រោយពី
   បានឃើញសេចក្ដីប្រកាសនោះ។
2. `skills/list` ផ្ដល់ frontmatter របស់ជំនាញនីមួយៗ និង manifest ពេញលេញនៃ
   ឯកសាររបស់វា ព្រមទាំង digest SHA-256 និងទំហំ។ នៅពេល host មានតែ URI
   `skills/get` នោះ វាផ្ដល់ធាតុនោះតែមួយ។ URI ដែលមិនស្គាល់នឹងត្រឡប់ `-32602`.
3. នៅពេល host អានឯកសារដែលមានក្នុងបញ្ជី វាត្រូវផ្ទៀងផ្ទាត់ទំហំ និង digest ហើយ
   មិនត្រូវប្រើមាតិកាដែលមិនត្រូវគ្នាឡើយ។ វាក៏ត្រូវប្រៀបធៀប
   `SKILL.md` frontmatter ជាមួយធាតុនោះដែរ។
4. Host ត្រូវដាក់ស្លាកមាតិកាជំនាញជាមួយម៉ាស៊ីនមេប្រភពដើមរបស់វា នៅពេលមាតិកានោះ
   ចូលទៅក្នុងបរិបទរបស់ម៉ូដែល ហើយត្រូវកំណត់អត្តសញ្ញាណម៉ាស៊ីនមេដោយប្រើស្លាកដែល host កំណត់
   មិនមែនដោយប្រើ `serverInfo.name`.
5. ប្រសិនបើ host រក្សាទុកការអនុម័ត វាត្រូវភ្ជាប់ការអនុម័តនោះទៅនឹងគ្រប់ `uri` និង
   `digest` ទាំងអស់ក្នុងធាតុ។ សំណុំផ្សេងពីនេះមានន័យថាការអនុម័តត្រូវបានដកហូត ហើយ
   host ត្រូវសួរម្ដងទៀត មុននឹងផ្ទុក ឬប្រតិបត្តិ។

ការរកឃើញមិនមែនជាការអនុញ្ញាតទេ។ Host ត្រូវចាត់ទុកមាតិកាជំនាញជាទិន្នន័យបញ្ចូលដែលមិនគួរឱ្យទុកចិត្ត
ហើយមិនត្រូវចាត់ទុកវាថាមានអាទិភាពខ្ពស់ជាងបរិបទផ្សេងទៀតឡើយ។ ការប្រតិបត្តិកូដនៅខាង host
និងវាល `allowed-tools` ត្រូវការការអនុម័តជាក់លាក់សម្រាប់ជំនាញនីមួយៗ។
លក្ខណៈបច្ចេកទេសអនុញ្ញាតឱ្យ host ដាក់ការអនុម័តជាលក្ខខណ្ឌសម្រាប់ការផ្ទុកផ្ទាល់។ ការអនុវត្តរបស់
មន្ទីរពិសោធន៍នេះគឺធ្វើដូច្នេះ ហើយសួរម្ដងទៀតរាល់ពេល manifest ផ្លាស់ប្ដូរ។

ជម្រើសបន្ថែម [ជំនាញ](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
សាកល្បងជំហានដែលមានលេខនីមួយៗដោយប្រៀបធៀបនឹង snapshot ដែលបានកត់ត្រាទុកនៅ
`SkillsElectiveTests` ក្នុង
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
មិនមានម៉ាស៊ីនមេ `skills/list` ដែលកំពុងដំណើរការផ្ទាល់នៅក្នុងមន្ទីរពិសោធន៍នេះទេ។

## ការទាញយកកាតម៉ាស៊ីនមេសាធារណៈ

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. កម្មវិធីភ្ញៀវដែលធ្វើការរកឃើញតាមកម្រិតដែន គួរតែសាកល្បង
   `/.well-known/ai-catalog.json`.
2. ធាតុកាតម៉ាស៊ីនមេមាន `identifier`មួយ `type` នៃ
   `application/mcp-server-card+json`ហើយមានតែមួយគត់ក្នុងចំណោម `url` ឬ `data`.
3. កម្មវិធីភ្ញៀវគួរផ្ញើ `Accept: application/mcp-server-card+json` នៅពេលវា
   ទទួលបានកាត។ ម៉ាស៊ីនមេអាចដាក់កាតរបស់វានៅ
   `<streamable-http-url>/server-card`.
4. កាតដែលបង្ហោះត្រូវប្រើ HTTPS នៅក្នុងបរិស្ថានផលិតកម្ម។ HTTP ប្រើសម្រាប់ការអភិវឌ្ឍក្នុងមូលដ្ឋាន
   តែប៉ុណ្ណោះ នេះជាមូលហេតុដែលជម្រើសបន្ថែមនៅតែប្រើ `127.0.0.1`.
5. កម្មវិធីភ្ញៀវគួរផ្ទៀងផ្ទាត់ការអះអាងក្នុងកាតជាមួយការតភ្ជាប់ដែលកំពុងដំណើរការ ហើយ
   គួរជ្រើសតម្លៃពេលដំណើរការ នៅពេលតម្លៃទាំងនោះមិនស្របគ្នា។ កម្មវិធីភ្ញៀវមិនត្រូវចាត់ទុកមាតិកាកាត
   ថាមានសិទ្ធិអំណាចសម្រាប់ការសម្រេចចិត្តអំពីសុវត្ថិភាព ឬការគ្រប់គ្រងសិទ្ធិចូលប្រើឡើយ។

ការរកឃើញមិនមែនជាការអនុញ្ញាតទេ។ កាតគឺជាការពិពណ៌នាសាធារណៈជាមុន។ វា
មិនរាយបញ្ជីឧបករណ៍ទេ មិនកំណត់តាមអ្នកប្រើទេ ហើយការគាំទ្រផ្នែកបន្ថែមត្រូវបាន
ចរចានៅក្នុង `server/discover`.

## ការបញ្ជូនព្រឹត្តិការណ៍ពីប្រព័ន្ធដើម

លំដាប់នេះបង្ហាញការបញ្ជូនតាមការទាញយកតាមចន្លោះ។ ការបញ្ជូនបែប push និង webhook ផ្ដល់ទម្រង់
ព្រឹត្តិការណ៍ដូចគ្នា។

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. កម្មវិធីភ្ញៀវមិនត្រូវផ្ញើសំណើ `events/*` ទៅម៉ាស៊ីនមេដែលមិនទាន់បាន
   ប្រកាសផ្នែកបន្ថែមនេះទេ។
2. `events/list` ពណ៌នាអំពីប្រភេទព្រឹត្តិការណ៍នីមួយៗ។ កម្មវិធីភ្ញៀវជាវដោយប្រើឈ្មោះ
   និងអាគុយម៉ង់ ហើយ `null` cursor មានន័យថា “ចាប់ផ្ដើមពីឥឡូវនេះ”។
3. ព្រឹត្តិការណ៍នីមួយៗមានទម្រង់ `{eventId, name, timestamp, data, cursor}`។ កម្មវិធីភ្ញៀវ
   រក្សាទុក cursor ហើយបន្តពីទីតាំងនោះ។
4. `truncated: true` មានន័យថាព្រឹត្តិការណ៍ខ្លះអាចត្រូវបានរំលង។ កម្មវិធីភ្ញៀវគួរចាត់ទុក
   វាជាចន្លោះ ហើយរក្សាទុក cursor ថ្មី។
5. ត្រូវចាត់ទុក payload ដោយប្រុងប្រយ័ត្នដូចគ្នានឹងលទ្ធផលឧបករណ៍ ហើយ
   កម្មវិធីភ្ញៀវគួរសម្អាត ឬដាក់វាក្នុង sandbox មុនពេលវាទៅដល់ម៉ូដែល។

ការរកឃើញមិនមែនជាការអនុញ្ញាតទេ។ ការទទួលព្រឹត្តិការណ៍មិនផ្ដល់សិទ្ធិឱ្យ agent
ធ្វើសកម្មភាពឡើយ។ ការហៅឧបករណ៍បន្តរបស់វាត្រូវឆ្លងកាត់ការអនុញ្ញាត MCP ធម្មតា ហើយនៅក្នុង
host ដូចមន្ទីរពិសោធន៍នេះ ត្រូវឆ្លងកាត់ច្រកអនុម័តឧបករណ៍ដូចគ្នាផងដែរ។

> [!NOTE]
> លំហូរទាំងបីនេះស្ថិតក្នុងដំណាក់កាលបេតា និងជាជម្រើសបន្ថែម។ អ្នកមិនចាំបាច់ប្រើវាដើម្បីបញ្ចប់
> មន្ទីរពិសោធន៍ទេ។ សូមពិនិត្យ [ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview)
> ដើម្បីដឹងពីដំណាក់កាលបច្ចុប្បន្ន មុននឹងយកផ្នែកណាមួយមកប្រើ។

## ប្រភពឯកសារយោង

ដំណាក់កាល និងកាលបរិច្ឆេទនៃដំណាក់កាល៖

- [ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview),
  ជាប្រភពនៃស្លាកដំណាក់កាលនីមួយៗ និងការពិពណ៌នាអំពីបេតា។ ប្រវត្តិនៅក្នុង
  `modelcontextprotocol/modelcontextprotocol` បញ្ជាក់កាលបរិច្ឆេទនៃស្លាក៖
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29 ជំនាញ និងកាតម៉ាស៊ីនមេ
  កាត) និង `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20 ព្រឹត្តិការណ៍).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “ផ្លាស់ប្ដូរលក្ខណៈបច្ចេកទេស Skills ទៅជាលក្ខណៈបច្ចេកទេស/បេតា/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “បន្ថែមលក្ខណៈបច្ចេកទេសផ្នែកបន្ថែម Events ក្នុងដំណាក់កាលបេតា”, 2026-11-19។
- កាលបរិច្ឆេទសំណើ pull request របស់ SEP មកពី GitHub៖
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  និង [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

លំហូរ និងវិធាន៖

- ជំនាញ៖
  [ទិដ្ឋភាពទូទៅ](https://modelcontextprotocol.io/extensions/skills/overview) និង
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (ការចរចាសមត្ថភាព L35-67, URI ជំនាញ L196-205, ភាពត្រឹមត្រូវ L476-512,
  ការពិចារណាអំពីសុវត្ថិភាព L921-958).
- កាតម៉ាស៊ីនមេ៖
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) និង
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, ធាតុកាតាឡុក L33-43, លំហូរកម្មវិធីភ្ញៀវ L102-126,
  ភាពស៊ីសង្វាក់គ្នា L146-179, ទីតាំងបង្ហោះ L181-200, សុវត្ថិភាពនៃការដឹកជញ្ជូន
  L287-290).
- ព្រឹត្តិការណ៍៖
  [ទិដ្ឋភាពទូទៅ](https://modelcontextprotocol.io/extensions/events/overview) និង
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (សេចក្ដីណែនាំ L11-17, ជម្រើសបម្រុង L78, cursor សម្រាប់ការទាញយកតាមចន្លោះ L281, ចន្លោះ L689,
  payload ដែលមិនគួរឱ្យទុកចិត្ត L823-831, ការអនុញ្ញាត L837-843).
- ជំនាញរបស់ក្រុមហ៊ុនផ្គត់ផ្គង់៖
  [ប្រើជំនាញជាមួយ Microsoft Foundry agents (កំពុងសាកល្បង)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  តើមុខងារនោះអាចប្រើជំនាញដែលបម្រើដោយ MCP បានឬអត់ គឺមិនទាន់បានផ្ទៀងផ្ទាត់។
- ការគាំទ្រ SDK៖ ការស្វែងរកក្នុង `mcp==2.3.0` កញ្ចប់ដែលបានដំឡើង សម្រាប់ឈ្មោះ method
  និងអត្តសញ្ញាណផ្នែកបន្ថែមខាងលើ មិនបានរកឃើញលទ្ធផលត្រូវគ្នាទេ។

ត្រឡប់ទៅ [មន្ទីរពិសោធន៍](README.md) ឬទៅកាន់ [ការរួមចំណែកពីសហគមន៍](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->