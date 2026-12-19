# មន្ទីរពិសោធន៍ផ្ទៀងផ្ទាត់អត្តសញ្ញាណសហគ្រាស៖ ដំណោះស្រាយ TypeScript

> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ការបម្លែងនេះដំណើរការកិច្ចសន្យាស្នូលរបស់មន្ទីរពិសោធន៍ក្នុងដំណើរការតែមួយ ដោយប្រើអ្នកចេញថូខឹនក្នុងស្រុកដូចគ្នា
ទស្សនិកជន និងលេខសម្គាល់កម្មវិធីអតិថិជនដូចគ្នានឹង [ដំណោះស្រាយ Python](../python/README.md). វា
មិនត្រូវការ MCP SDK ទេ ព្រោះវាគ្របដណ្តប់លើការចេញថូខឹន និងការត្រួតពិនិត្យ ជាជាងការដឹកជញ្ជូន MCP។ ដំណើរការនីមួយៗបង្កើតសោចុះហត្ថលេខារបស់ខ្លួន ដូច្នេះឃ្លាំងកូដមិនផ្ទុក
សោណាមួយទេ។
សោ។

## តម្រូវការជាមុន

- Node.js 26.14.0
- មិនត្រូវការធនធាន គណនី ឬការចូលប្រើបណ្តាញលើ cloud ទេ

## ដំណើរការវា

ពីថតនេះ ដំណើរការ៖

```powershell
npm ci
npm run build
npm test
```

រំពឹងថា `tests 13`, `pass 13`និង `fail 0`.
ដើម្បីបង្ហាញសេចក្តីសង្ខេបដោយគ្មានថូខឹនសម្រាប់សេណារីយ៉ូនីមួយៗ សូមដំណើរការ `npm start`.

## អ្វីដែលតេស្តបញ្ជាក់

តេស្តនីមួយៗបញ្ចប់ដោយការធ្វើសវនកម្ម ក្នុង `src/audit.ts`ដែលផ្ទៀងផ្ទាត់ថាថូខឹននីមួយៗ
ដែលបានចេញ ឬទទួលយក ហើយបង្កកំហុស ប្រសិនបើលំហូរណាមួយពង្រីកសិទ្ធិចូលប្រើ។ លំហូរដែលត្រូវបញ្ឈប់
ក៏មិនមានការឆ្លើយតបថូខឹន ឬលទ្ធផលឧបករណ៍ដែរ។

| លក្ខខណ្ឌ | តេស្ត |
| --- | --- |
| ទស្សនិកជនបីផ្សេងគ្នាក្នុងការផ្លាស់ប្តូរ ID-JAG ហើយម៉ាស៊ីនមេ MCP បដិសេធ ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| ថូខឹន client credentials គ្មានប្រធានបទអ្នកប្រើប្រាស់ ហើយមិនអាចហៅឧបករណ៍ដែលផ្ទេរសិទ្ធិដោយអ្នកប្រើប្រាស់បានទេ | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| ថូខឹនដែលមានទស្សនិកជនខុសត្រូវបានបដិសេធ ដោយមានការត្រួតពិនិត្យប្រៀបធៀបដែលមានទស្សនិកជនត្រឹមត្រូវ | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| ត្រឡប់ទៅការផ្ទេរសិទ្ធិដោយអ្នកប្រើប្រាស់ នៅពេលមិនបានផ្សាយ EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| បរាជ័យស្អាតនៅពេលតម្រូវឱ្យមាន EMA ឬគ្មានជម្រើសត្រឡប់ទៅវិញ | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| ភាពមិនត្រូវគ្នានៃ RFC 9207 `iss` ធ្វើឱ្យ client ឈប់មុនពេលស្នើសុំថូខឹនណាមួយ | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| ថូខឹន refresh ដែលត្រូវបានបដិសេធនាំទៅរកការអនុញ្ញាតឡើងវិញដោយប្រើ scope ដដែល | `handles a declined refresh token by re-authorizing with the same scopes` |
| គ្មាន `offline_access` សំណើ នៅពេល AS មិនបានរាយវា | `doesn't ask for offline_access when the AS doesn't list it` |
| ការធ្វើ refresh មិនដែលបន្ថែម scope ទេ | `never lets a refresh add scopes` |
| URL ទិន្នន័យមេតាដែលមាន path តាមលំដាប់ SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| ព័ត៌មានសម្ងាត់ត្រូវបានកំណត់សោតាមអ្នកចេញថូខឹន | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| ការផ្ទេរសិទ្ធិដោយអ្នកប្រើប្រាស់ជាមួយ PKCE, `resource`, និងការបង្កើនកម្រិតសិទ្ធិ | `user delegation steps up to notes:write and acts for Alice` |

ប្រសិនបើអ្នកដក `iss` ការប្រៀបធៀបចេញពី `checkAuthorizationResponse` ក្នុង
`src/client.ts`, តេស្ត RFC 9207 ទាំងពីរនឹងបរាជ័យ។

## អ្វីដែលការបម្លែងនេះមិនបានធ្វើឡើងវិញ

មន្ទីរពិសោធន៍ Python ក៏គ្របដណ្តប់លើចំណុចទាំងនេះដែរ ប៉ុន្តែការបម្លែងនេះមិនបានធ្វើទេ៖

- អ្នកផ្តល់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណរបស់ MCP Python SDK ដែលប្រើជាមួយ fixture
- ការចុះឈ្មោះ CIMD និង DCR បន្ទាប់ពីម៉ាស៊ីនមេផ្លាស់ទី និង DCR `application_type`
- តារាងនៃការរំលោភលើ claim របស់ ID-JAG និងគោលការណ៍ក្រុម IdP
- តេស្តដែលផ្ញើ `Mcp-Method` ឬ `Mcp-Name` បឋមកថាដែលមិនត្រូវគ្នា។
  ម៉ាស៊ីនមេធនធានត្រួតពិនិត្យវា ប៉ុន្តែគ្មានតេស្តណាមួយក្នុងការបម្លែងនេះផ្ញើភាពមិនត្រូវគ្នាទេ។
- ការត្រួតពិនិត្យភាពស៊ីសង្វាក់គ្នានៃប្រតិចារឹក និង README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->