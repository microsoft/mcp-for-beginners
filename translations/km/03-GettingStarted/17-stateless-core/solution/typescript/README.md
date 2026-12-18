# ស្នូលគ្មានស្ថានភាពក្នុង TypeScript

មេរៀននេះផ្អែកលើ [ការបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ស្វែងយល់អំពីការចរចាបែបទំនើប ទិន្នន័យមេតាសម្រាប់ការហៅនីមួយៗ ចំណុចទាញច្បាស់លាស់ និងការបញ្ជូនតាមលំដាប់វិលជុំ
ការបញ្ជូន។ សូមអាន [មេរៀន និងការព្រមានអំពីអត្តសញ្ញាណដែលប្រើតែក្នុងមូលដ្ឋាន](../../README.md)
មុនពេលដំណើរការរបៀប HTTP។

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ Node.js 26.14.0 និង Python 3.13.17 សម្រាប់កម្មវិធីរត់ការធ្វើតេស្តនៃបណ្ណាល័យស្តង់ដារ។
ក្នុងថតនេះ៖

```powershell
npm ci
npm run build
```

កញ្ចប់ម៉ូឌុល client/server/និង core ត្រូវបានកំណត់កំណែជា 2.4.0, Node adapter ជា
2.1.2, Zod ជា 4.6.7 និង TypeScript ជា 6.0.3។ កំណែគាំទ្រអប្បបរមារបស់ modular SDK
គឺ 2.0.0; គំរូនេះប្រើគោលដៅថ្មីជាងនេះរបស់ឃ្លាំងកូដ។

ការ `cross-spawn` កំណត់ commit ចេញផ្សាយ upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`ដោយអនុវត្តតាមស្តង់ដាររបស់ឃ្លាំងកូដ
សម្រាប់ dependency ដែលបានកែសម្រួល និងប្រើបង្កើតដំណើរការនៅលើ Windows។ npm ផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវនៃប័ណ្ណសារក្នុង
lockfile; មិនចាំបាច់រំលងការផ្ទៀងផ្ទាត់ TLS ទេ។

## ដំណើរការ

```powershell
npm run client
```

client សាកល្បង server STDIO ពិតប្រាកដ ដោយប្រើការចរចាដោយស្វ័យប្រវត្តិដែលគាំទ្រតែបែបទំនើប។
រំពឹងឃើញការរកឃើញ ឈ្មោះឧបករណ៍ទាំងពីរ និងលទ្ធផលដែលមាន `guide`.

សម្រាប់ HTTP សូមទុក server នេះឱ្យដំណើរការ៖

```powershell
npm start -- --http
```

នៅក្នុង terminal មួយទៀត៖

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

រំពឹងថានឹងមាន `guide` នៅក្នុងលទ្ធផល។ ការធ្វើតេស្តផ្ទៀងផ្ទាត់ថា replica ដែលបានត្រឡប់មកវិញខុសពី
replica ពេលបង្កើត។ បញ្ឈប់ server ដោយចុច Ctrl+C។

## ផ្ទៀងផ្ទាត់

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

រំពឹងថាការធ្វើតេស្តចំនួនប្រាំនឹងជោគជ័យពី `test_protocol.py`បន្ទាប់មកការធ្វើតេស្តមួយនឹងជោគជ័យពី
ដែលចែករំលែក `test_transcript.py`និងឧបករណ៍ពីរដែលបានរាយបញ្ជី។ ការធ្វើតេស្តបើក និងបិទ
server ផ្ទាល់ខ្លួន។ ប្រភពដើម API និងដែនកំណត់នៃភស្តុតាងមាននៅក្នុង [មេរៀន](../../README.md#inspector-and-source-provenance).

## មូលហេតុដែល server គ្របដណ្ដប់ transport STDIO

សេចក្តីបញ្ជាក់ចែងថា server មួយ **ត្រូវតែ** ឆ្លើយតបនឹងសំណើដែលមានកំណែ protocol ដែលវា
មិនគាំទ្រ ដោយ `UnsupportedProtocolVersionError` (`-32022`)ហើយថា
វាទទួលយក ឬបដិសេធសំណើនីមួយៗដោយឡែកពីគ្នា
([ការចរចាកំណែ protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
របស់ SDK 2.4.0 `serveStdio` ពិនិត្យកំណែតែនៅពេលបើកការតភ្ជាប់ប៉ុណ្ណោះ។
បន្ទាប់ពីសំណើទំនើបដំបូង វាបញ្ជូនសំណើបន្ទាប់ៗបន្តទៅ ដោយមិនពិនិត្យ។

`server.ts` ដូច្នេះវាបញ្ជូន `VersionCheckedStdio` transport តូចមួយទៅ
`serveStdio`។ វាត្រឡប់ `-32022` សម្រាប់សំណើណាមួយដែលអះអាងកំណែដែលមិនគាំទ្រ
ហើយបញ្ជូនអ្វីៗផ្សេងទៀតបន្ត។ ជំហានក្នុង transcript ដែលចែករំលែក
`unsupported-version` នឹងបរាជ័យបើគ្មានវា។ HTTP handler ពិនិត្យសំណើនីមួយៗរួចហើយ ដូច្នេះវាមិនត្រូវការស្រទាប់គ្របដណ្ដប់ទេ។
កាតផ្លាស់ប្ដូរទៅ TypeScript
[កាតផ្លាស់ប្ដូរទៅ TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
មានព័ត៌មានលម្អិត។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->