# រក្សាទុកកាតាឡុកក្នុងឃ្លាំងសម្ងាត់ដោយប្រើ TypeScript

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ការបម្លែងនេះនៃ [មេរៀនអំពីការរក្សាទុកក្នុងឃ្លាំងសម្ងាត់](../README.md) ផ្ដល់កាតាឡុកដូចគ្នាដោយប្រើ
SDK របស់ TypeScript។ តេស្តរបស់វារាប់ចំនួនសំណើដែលទៅដល់ម៉ាស៊ីនមេក្នុង
សេណារីយ៉ូនីមួយៗពី
[តារាងចំនួនការទាញយក](../README.md#count-the-requests-that-reach-the-server),
ដូច្នេះ សូមបញ្ចប់មេរៀន Python ជាមុនសិន។

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ Node.js 26.14.0។ ក្នុងថតនេះ៖

```powershell
npm ci
npm run build
```

កញ្ចប់ client, server និង core ដែលបែងចែកជាម៉ូឌុលត្រូវបានកំណត់ជំនាន់នៅ 2.4.0 ហើយ Zod ត្រូវបានកំណត់ជា
4.6.7, `@types/node` ទៅ 26.0.0 និង TypeScript ទៅ 6.0.3។

ឯកសារ `cross-spawn` កំណត់ជំនាន់ឱ្យប្រើ commit ចេញផ្សាយ upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`ដោយអនុវត្តតាមអនុសញ្ញារបស់ឃ្លាំងកូដ
សម្រាប់ dependency បង្កើតដំណើរការ Windows ដែលបានកែប្រែ។ npm ផ្ទៀងផ្ទាត់
ភាពត្រឹមត្រូវនៃប័ណ្ណសាររបស់ lockfile; មិនចាំបាច់បិទ TLS ទេ។

## ដំណើរការ

```powershell
npm run client
```

client ចាប់ផ្ដើម server តាមរយៈ stdio ហើយបង្ហាញអ្វីដែលការអាននីមួយៗបានត្រឡប់មកវិញ។
ដូចមេរៀន Python ដែរ លេខឆ្លើយតបដែលកើតឡើងម្ដងទៀតមានន័យថា client បានបម្រើ
ការអាននោះពីឃ្លាំងសម្ងាត់របស់វា៖

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

លទ្ធផលពិតមានការចូលបន្ទាត់ច្រើនជាងនេះ។ ការអានរបាយការណ៍នីមួយៗត្រូវការសំណើពីរ៖
មួយ `input_required` ជុំ ហើយបន្ទាប់មកមានការសាកល្បងម្ដងទៀតដែលភ្ជាប់ចម្លើយមកជាមួយ។
ទាំងពីរមិនត្រូវបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ទេ ដូច្នេះលេខរំលង។

`npm start` បម្រើកាតាឡុកដូចគ្នាតាម stdio សម្រាប់ client MCP ណាមួយ។

## ស្វែងយល់អំពីឯកសារ

| ឯកសារ | មុខងារ |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | ម៉ាស៊ីនមេកាតាឡុក, `RequestLog` ដែលកត់ត្រារាល់សំណើដែលទៅដល់វា និង endpoint Streamable HTTP ក្នុងដំណើរការដូចគ្នា ដែលស្ថិតនៅពីក្រោយ bearer token សម្រាប់ fixture។ |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` សម្រាប់បរិបទការអនុញ្ញាត `createCatalogClient()`និង `readWithInput()` សម្រាប់ជុំនៃ MRTR។ |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) និង [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | ការបង្ហាញ stdio ខាងលើ។ |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | តេស្តមួយសម្រាប់សេណារីយ៉ូនីមួយៗនៃចំនួនការទាញយក។ |

ម៉ាស៊ីនមេប្រើ `Server` កម្រិតទាប ពីព្រោះកាតាឡុកគ្រប់គ្រង
ទំព័ររបស់វាដោយខ្លួនឯង។ វាកំណត់ការណែនាំអំពីបញ្ជីទូទាំងម៉ាស៊ីនមេដោយប្រើ `cacheHints` ហើយត្រឡប់
`ttlMs` និង `cacheScope` នៅពេលអាននីមួយៗ ដូចម៉ាស៊ីនមេ Python ដែរ។

`createCatalogClient()` កំណត់ជំនាន់ `2026-07-28`ហើយបញ្ជូន `cachePartition` និង
ដែលអាចជាជម្រើស ជាមួយ `responseCacheStore`ដែលចែករំលែក ហើយបិទការបំពេញដោយស្វ័យប្រវត្តិ MRTR។
ផ្នែកបន្ទាប់ពន្យល់ពីមូលហេតុ។

## របៀបដែល client TypeScript រក្សាទុកក្នុងឃ្លាំងសម្ងាត់

តាមលំនាំដើម client TypeScript រក្សាទុកក្នុងឃ្លាំងសម្ងាត់ ដោយមានឃ្លាំងផ្ទុកក្នុងអង្គចងចាំឯកជនមួយសម្រាប់
client នីមួយៗ។ វាខុសពី client Python តាមរបៀបដែលតេស្តបង្ហាញឱ្យឃើញ៖

| ឥរិយាបថ | Python `mcp` 2.3.0 | client TypeScript 2.4.0 |
| --- | --- | --- |
| បញ្ជីដោយគ្មាន cursor | រក្សាទុកតែទំព័រដំបូងប៉ុណ្ណោះ។ | ឆ្លងកាត់ទំព័រទាំងអស់ ហើយរក្សាទុកទិន្នន័យសរុបមួយ ក្រោម hints របស់ទំព័រដំបូង។ ការរាយបញ្ជីពេលឃ្លាំងសម្ងាត់ទទេ ផ្ញើសំណើពីរនៅទីនេះ។ |
| បញ្ជីដែលមាន cursor រួមទាំង `""` | តែងតែទៅដល់ម៉ាស៊ីនមេ។ កំហុស `-32602` នឹងលុបទំព័រដំបូងដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់។ | តែងតែទៅដល់ម៉ាស៊ីនមេ។ កំហុស `-32602` មិនលុបអ្វីទាំងអស់ទេ ដូច្នេះមន្ទីរពិសោធន៍ឆ្លងកាត់ `cacheMode: 'refresh'` ដើម្បីចាប់ផ្ដើមម្ដងទៀត។ |
| ការបែងចែកឯកជន | `CacheConfig(partition=...)` | ជម្រើស `cachePartition` ។ |
| នាឡិកា | `CacheConfig(clock=...)` | `Date.now`ដែលត្រូវបានអាននៅពេលបង្កើត client។ តេស្តប្រើ mock `Date` ជាមុន។ |
| ការផ្លាស់ប្ដូរបញ្ជី ឬការធ្វើបច្ចុប្បន្នភាពធនធានលើ `subscriptions/listen` ស្ទ្រីម | SDK លុបធាតុនោះដោយស្វ័យប្រវត្តិ។ | SDK លុបធាតុនោះដោយស្វ័យប្រវត្តិ។ |
| លទ្ធផលដែលបានមកតាមរយៈ `input_required`ឬការសាកល្បងម្ដងទៀតដែលបានបញ្ចូលជាមុន | មិនដែលត្រូវបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ទេ។ | `readResource()` រក្សាទុកលទ្ធផលចុងក្រោយនៃការផ្លាស់ប្ដូរដែលបានបំពេញដោយស្វ័យប្រវត្តិ ដោយប្រើ URI តែមួយគត់ជាសោ ហើយបម្រើធាតុនោះទៅការសាកល្បងម្ដងទៀតដែលបានបញ្ចូលជាមុននៅពេលក្រោយ។ |

លក្ខណៈបច្ចេកទេសចែងថា លទ្ធផលពីការសាកល្បងម្ដងទៀតដែលភ្ជាប់ `inputResponses` ឬ
`requestState` **មិនត្រូវ** បានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ទេ។ វាក៏ចែងថា client **មិនត្រូវ** បម្រើ
ការឆ្លើយតបដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ សម្រាប់សំណើដែល method ឬប៉ារ៉ាម៉ែត្រខុសពី
សំណើដែលបានបង្កើតវាឡើយ។ ជួរចុងក្រោយបំពានច្បាប់ទាំងពីរ។ តេស្ត canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` បញ្ជាក់រឿងនេះ៖ ការសាកល្បងម្ដងទៀតដែលបានបញ្ចូលជាមុន `json` ទទួលបាន `csv` របាយការណ៍ដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់។

ដូច្នេះ client មន្ទីរពិសោធន៍កំណត់ `inputRequired: { autoFulfill: false }`។ បន្ទាប់មក
`readResource()` បដិសេធលទ្ធផល `input_required` ដែលមាន
`UNSUPPORTED_RESULT_TYPE`ហើយ `readWithInput()` ដំណើរការរាល់ជុំតាមរយៈ
`client.request()`ដែលមិនអាន ឬសរសេរឃ្លាំងសម្ងាត់ការឆ្លើយតបទេ។ ប្រសិនបើ
តេស្ត canary ចាប់ផ្ដើមបរាជ័យបន្ទាប់ពីធ្វើបច្ចុប្បន្នភាព SDK សូមពិនិត្យកំណត់ត្រាចេញផ្សាយ មុននឹង
ដកការការពារនេះចេញ។

លក្ខណៈបច្ចេកទេសពិពណ៌នាថា ទំព័រនីមួយៗជាការឆ្លើយតបដែលអាចរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ដោយឯករាជ្យ។
ការប្រមូលផ្ដុំគឺជាជម្រើសរចនារបស់ SDK; វានៅតែមានសុវត្ថិភាពនៅទីនេះ ពីព្រោះ
ម៉ាស៊ីនមេអនុវត្ត `cacheScope` ដូចគ្នាលើគ្រប់ទំព័រ តាមដែលលក្ខណៈបច្ចេកទេស
តម្រូវ។

## ផ្ទៀងផ្ទាត់

```powershell
npm test
```

រំពឹងថានឹងមាន `pass 8` និង `fail 0`។ តេស្តដំណើរការ server ក្នុងដំណើរការតែមួយ តាមរយៈ
Streamable HTTP ជាមួយ `fetch`ផ្ទាល់ខ្លួន ដូច្នេះគ្មានអ្វីស្តាប់នៅលើ port ទេ។
token សម្រាប់ fixture `Bearer local-alice` និង `Bearer local-bob` ជំនួសឱ្យ
ព័ត៌មានសម្ងាត់ដែលបានផ្ទៀងផ្ទាត់; វាមិនមែនជាការផ្ទៀងផ្ទាត់អត្តសញ្ញាណពិតប្រាកដទេ។

ជាលំហាត់អនុវត្ត សូមធ្វើឱ្យ `cachePartition()` ត្រឡប់តម្លៃថេរមួយ ហើយដំណើរការ
តេស្តម្ដងទៀត។ តេស្តប្ដូរអ្នកហៅនឹងបរាជ័យ ពីព្រោះ Bob ទទួលបានប្រវត្តិរូបដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់របស់ Alice៖
ប្រវត្តិរូបដែលបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់៖

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

ស្ដារតម្លៃ hash មុនពេលបន្ត។

## ប្រភពដើមនៃប្រភពកូដ

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` និង
  `ClientResponseCache` នៅក្នុង `dist` កញ្ចប់ដែលបានបោះពុម្ពផ្សាយ។
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` និង `acceptedContent()`.
- [លក្ខណៈបច្ចេកទេសនៃការរក្សាទុកក្នុងឃ្លាំងសម្ងាត់](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  និង [លក្ខណៈបច្ចេកទេសនៃការដាក់លេខទំព័រ](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->