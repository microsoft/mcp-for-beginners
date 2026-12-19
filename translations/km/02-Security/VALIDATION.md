# ភស្តុតាងនៃការផ្លាស់ប្តូរ Module 02

បានសង្កេតឃើញនៅ **ថ្ងៃទី 3 ខែធ្នូ ឆ្នាំ 2026 (UTC)**. របាយការណ៍នេះគ្របដណ្តប់លើមេរៀន
Module 02 ជាភាសាអង់គ្លេស និង `samples/cimd-dcr-auth`មិនមែនកម្មវិធីសិក្សាទាំងមូលទេ។
ការផ្លាស់ប្តូរនេះបន្តពីការធ្វើបច្ចុប្បន្នភាព dependency ដាច់ដោយឡែកនៅក្នុង
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
វាមិនបញ្ចូល កែប្រែ ឬជំនួស pull request នោះទេ។

## គោលដៅ និងប្រភពដើម

- ពិធីការ៖ [MCP `2026-07-28`][spec]កំណែថេរផ្លូវការចុងក្រោយបំផុត
  ដែលបានសង្កេតឃើញនៅកាលបរិច្ឆេទផ្ទៀងផ្ទាត់។
- Runtime៖ Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript ផ្លូវការ៖ server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector៖ **2.17.0**, បានសាងសង់ពីកូដប្រភពកំណែចេញផ្សាយផ្លូវការនៅ commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI ដែលបានសាងសង់ `--version` បញ្ជូនត្រឡប់ `2.17.0`.

គំរូនេះអនុវត្តតាមការប្រកាសប្រភេទ SDK ដែលបានផ្ទៀងផ្ទាត់ និងប្រភពខាងលើ៖

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([factory សម្រាប់ការបម្រើទំនើប][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([ការចុះបញ្ជី primitive និងបញ្ហាប្រឈមនៃ scope][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([ការសម្របសម្រួល OAuth និងការភ្ជាប់ issuer][oauth]).

ទាំងនេះជាឯកសារយោងប្រភព មិនមែនជាការអះអាងថាគំរូក្នុងវគ្គសិក្សាត្រូវបានចម្លង
ពីគំរូ upstream ទេ។ តេស្តក្នុងវគ្គសិក្សាជាកូដ integration ដើម។

## លទ្ធផលពាក្យបញ្ជាដើម

ដំណើរការពី `02-Security/samples/cimd-dcr-auth` ដោយប្រើ runtime ខាងលើ៖

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| ការត្រួតពិនិត្យ | លទ្ធផលដែលបានសង្កេតឃើញ |
| --- | --- |
| ការដំឡើងពី lockfile ស្អាត | ជោគជ័យ |
| ការសាងសង់ TypeScript strict | ជោគជ័យ |
| តេស្តដើម | បានឆ្លង 21 រួមទាំងតេស្តដើមទាំង 12 |
| ការរួមបញ្ចូល CLI Inspector ពិតប្រាកដ | បានឆ្លង 1៖ រាយបញ្ជីឧបករណ៍ ហៅឧបករណ៍ទាំងពីរ |
| npm audit ដើមមុននេះ | Exit 0; មិនមានបញ្ហាត្រូវបានរកឃើញ |
| ការធ្វើបច្ចុប្បន្នភាពលទ្ធផល audit ចុងក្រោយ | មិនបានផ្ទៀងផ្ទាត់៖ HTTP 429; ការតភ្ជាប់ TLS ទៅ registry ដោយផ្ទាល់បរាជ័យ |

`test:inspector` តម្រូវឱ្យ `INSPECTOR_CLI` ដើម្បីបញ្ជាក់ទីតាំងចូល CLI កំណែ 2.17.0 ដែលបានដំឡើង ឬ
សាងសង់ពីកូដប្រភព។ វាដំណើរការឯកសារនោះដោយប្រើ executable Node ដូចគ្នា
នឹងអ្នកដំណើរការតេស្ត។ វាមិនដំឡើង Inspector ជាសកល ឬ
ប្រើព័ត៌មានសម្គាល់ OAuth ដែលបានរក្សាទុករបស់អ្នកណាម្នាក់ទេ។

artifact npm របស់ Inspector មិនត្រូវបានផ្ទៀងផ្ទាត់ទេ៖ registry ដែលបានកំណត់
មិនបានផ្តល់ artifact កំណែ 2.17.0 ក្នុងអំឡុងពេលរៀបចំ audit ទេ។ ការដំណើរការ
បានជោគជ័យនៅទីនេះជាភស្តុតាងសម្រាប់ **ការសាងសង់ពីកូដប្រភព**, មិនមែនជាភស្តុតាង
ថា `npx` ដោះស្រាយកំណែចេញផ្សាយនោះបាននៅគ្រប់ registry ទាំងអស់ទេ។

ការធ្វើបច្ចុប្បន្នភាពការណែនាំសុវត្ថិភាពចុងក្រោយទៅកាន់ registry ដែលបានកំណត់បានត្រឡប់ HTTP
`429 Too Many Requests`។ សំណើដាច់ដោយឡែកមួយទៅកាន់ `registry.npmjs.org` បានបរាជ័យ
ក្នុងការចរចា TLS handshake; មិនបានបិទការផ្ទៀងផ្ទាត់ TLS ទេ។ audit ដែលបានជោគជ័យមុននេះ
មួយបានរកឃើញបញ្ហាចំនួនសូន្យ ប៉ុន្តែការធ្វើបច្ចុប្បន្នភាពដែលបរាជ័យទាំងពីរមិនមែនជា audit ស្អាតទេ។

## អ្វីដែលតេស្តបានអនុវត្ត

resource server ប្រើ application factory និង JWT verifier ដូចគ្នាក្នុង
តេស្ត និងការចាប់ផ្ដើមធម្មតា។ មិនមានការរំលងការផ្ទៀងផ្ទាត់នៅក្នុង production ទេ។
issuer ដាច់ដោយឡែកមានតែនៅក្រោម `test/` ហើយបង្កើត signing key ថ្មី
សម្រាប់ fixture នីមួយៗ។

- HTTP ពិតប្រាកដ `server/discover`, `tools/list`និងទាំង `tools/call`
  ប្រតិបត្តិការ; metadata សំណើទំនើប និង headers ដែលបានឆ្លុះបញ្ចាំង។
- `resultType: "complete"`ការរកឃើញឯកជន/ព័ត៌មានជំនួយឃ្លាំងសម្ងាត់នៃបញ្ជី ការបដិសេធ
  កំណែ `-32022`ការចាប់ផ្ដើមបែបចាស់ និង `405` សម្រាប់
  ប្រតិបត្តិការ GET តាមរចនាប័ទ្ម session/DELETE។
- ការផ្ទៀងផ្ទាត់ JWT ករណីគ្មាន និងខូចទ្រង់ទ្រាយ authorization ការផុតកំណត់ issuer
  audience អត្តសញ្ញាណ client វិសាលភាព scope Host និងឥរិយាបថ Origin។
- `403 insufficient_scope` ជាមួយបញ្ហាប្រឈម scope ដែលអាចស្វែងរកឃើញ មុនពេល
  `greet` ដំណើរការ; `registration-info` នៅតែអាចប្រើបានសម្រាប់អ្នកហៅដែលបានផ្ទៀងផ្ទាត់។
- ការប្ដូរ authorization-code តាម S256 របស់ SDK ផ្លូវការ ដោយប្រើ resource indicators។
  issuer សម្រាប់តេស្តភ្ជាប់ code ទៅនឹង challenge, client, redirect URI
  និង resource បន្ទាប់មកចេញ JWT ពិតប្រាកដដែល resource server ទទួលស្គាល់។
- ការត្រួតពិនិត្យ issuer តាម RFC 9207 មុនពេលប្ដូរ ការប្រៀបធៀប issuer ឱ្យត្រូវគ្នាពិតប្រាកដ និង
  ការចុះឈ្មោះដោយប្រើ issuer ជាគន្លឹះ នៅពេលជ្រើសរើស authorization server ផ្សេង។
- សំណើ DCR/ភាពឆបគ្នានៃចម្លើយ និងទម្រង់សម្គាល់ CIMD/របស់ឯកសារ និង
  ការរក្សាកំហុសសេវាកម្មជាកំហុស ជាជាងចាត់ទុកថាជោគជ័យនៃការផ្ទៀងផ្ទាត់
  ឬប្រើជម្រើសជំនួសនៃ user token មិនត្រឹមត្រូវ។

គំរូនេះមិនប្រកាសថាមាន resources, prompts, subscriptions, application state handles ឬ
អន្តរកម្ម MRTR ទេ។ តម្រូវការសុវត្ថិភាពរបស់វា
ត្រូវបានពន្យល់ក្នុងមេរៀន មិនមែនបង្ហាញថាជាការគ្របដណ្តប់ដោយតេស្តដែលបានអនុវត្តទេ។

## ដែនកំណត់នៃឯកសារ និងការគ្របដណ្តប់

មេរៀនសុវត្ថិភាពជាភាសាអង់គ្លេសទាំងប្រាំមួយ និង README របស់គំរូ បញ្ជាក់ពីកំណែគោលដៅ
និងប្រភពសុវត្ថិភាព authorization បច្ចុប្បន្ន/។ ការជួសជុលតំណយោងដែលបានផ្ដល់
ត្រូវបានដាក់បញ្ចូល។ ការបកប្រែ និងរូបភាពដែលបានបកប្រែ មិនត្រូវបានផ្លាស់ប្ដូរទេ;
ដំណើរការបកប្រែត្រូវបង្កើតវាឡើងវិញពីប្រភពភាសាអង់គ្លេសទាំងនេះ។

ប្រភពសម្រាប់ការបកប្រែ ដែលធៀបនឹង `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

ការត្រួតពិនិត្យ lint របស់ Markdown តាមវិសាលភាពស្តង់ដារ នៅតែ **បរាជ័យ** ដោយសារទម្រង់ដែលមានស្រាប់៖
មានការរកឃើញ 659 ធៀបនឹង 666 ក្នុង security baseline ដែលមិនបានផ្លាស់ប្ដូរ លើឯកសារដើមទាំងប្រាំពីរ។
ការប្រៀបធៀបដាច់ដោយឡែកដែលមិនរាប់បញ្ចូលប្រវែងបន្ទាត់
រកឃើញ 272 ធៀបនឹង 278។ ការផ្លាស់ប្ដូរនេះមិនអះអាងថា lint បានស្អាត
ទេ ហើយក៏មិនបិទបាំងច្បាប់ lint ទូទាំង repository ដែរ។

ការត្រួតពិនិត្យតំណ Markdown តាមវិសាលភាពបានដោះស្រាយតំណឯកសារក្នុងស្រុកទាំង 37 និងពិនិត្យ
anchor នៃ request-model ថ្មី។ ក្នុងចំណោម URL ខាងក្រៅខុសគ្នា 77 មាន 75 ដែលឆ្លើយតប
ដោយជោគជ័យ។ ទំព័រ ISO 27001 បានត្រឡប់ HTTP 403 ហើយអត្ថបទ Microsoft
Tech Community ស្តីពី API Management ដែលបានភ្ជាប់បានត្រឡប់ HTTP 400; ទាំងពីរមិនត្រូវបាន
**ផ្ទៀងផ្ទាត់**, មិនបានបញ្ជាក់ថាខូច ឬរាប់បញ្ចូលដោយស្ងៀមស្ងាត់ថាជោគជ័យទេ។
តំណ HTML ដើម URL នៅក្នុង code block និង anchor ដែលមិនពាក់ព័ន្ធ មិនត្រូវបាន
រាប់បញ្ចូលក្នុងការត្រួតពិនិត្យនេះទេ។

តេស្ត OAuth ក្លែងធ្វើការយល់ព្រម និងការបញ្ជូនបន្តដោយប្រើ issuer loopback។
វាមិនមែនជាតេស្ត browser ជាមួយអ្នកផ្តល់អត្តសញ្ញាណពិតប្រាកដទេ។ ការបង្ហោះ CIMD តាម/HTTPS សាធារណៈ និងការទាញយក ការយល់ព្រមពិតប្រាកដពីអ្នកប្រើ ការកំណត់ dashboard របស់អ្នកផ្តល់សេវា
គោលការណ៍ refresh-token ការដាក់ឱ្យដំណើរការលើ cloud និងការគ្រប់គ្រង SSRF
ក្នុង production តាមរយៈ/egress
នៅតែ **មិនបានផ្ទៀងផ្ទាត់**. ប្រើអ្នកផ្តល់ authorization ដែលមានការថែទាំជាបន្តបន្ទាប់
និងអនុវត្តតាម [ការណែនាំ authorization][auth] និង [ការណែនាំសុវត្ថិភាព][security]
បច្ចុប្បន្ន មុនពេលដាក់ឱ្យដំណើរការ។

លទ្ធផល audit dependency គឺជាលទ្ធផលរបស់ package manager នៅពេលកំណត់មួយ មិនមែនជា
ការធានាសុវត្ថិភាព ការដោះស្រាយ GitHub alerts ឬការធ្វើ audit លើឥរិយាបថរបស់
ឧបករណ៍ទាំងអស់ទេ។ ទិន្នន័យដើមនៃ alert និងទិន្នន័យ audit ឯកជនមិនត្រូវបានដាក់បញ្ចូល
ក្នុងរបាយការណ៍សាធារណៈនេះទេ។

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->