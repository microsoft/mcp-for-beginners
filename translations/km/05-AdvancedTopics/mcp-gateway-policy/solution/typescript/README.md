# គោលការណ៍ Gateway ក្នុង TypeScript

> មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ការផ្ទេរនេះពី [fixture របស់ Python](../python/README.md) ប្រើ
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` និង
`@modelcontextprotocol/server`). វាមានតែតេស្តប៉ុណ្ណោះ ដោយគ្មានការណែនាំជាជំហានៗ
ស្គ្រីប។ សូមអាន [ទិដ្ឋភាពទូទៅនៃមេរៀន](../../README.md) ជាមុនសិន។

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ Node.js 26.14.0។ នៅក្នុងថតនេះ៖

```powershell
npm ci
```

`npm ci` ដំឡើងកំណែជាក់លាក់នៅក្នុង `package-lock.json`។ កញ្ចប់ SDK
ត្រូវបានកំណត់ឱ្យប្រើកំណែ 2.4.0។ មន្ទីរពិសោធន៍ក៏ប្រើ `jose` ដើម្បីចុះហត្ថលេខា និងផ្ទៀងផ្ទាត់ថូខិនមន្ទីរពិសោធន៍
និង `zod` សម្រាប់គ្រោងការណ៍បញ្ចូលឧបករណ៍។

## ផ្ទៀងផ្ទាត់

```powershell
npm test
npm run build
```

រំពឹងថានឹងមានតេស្តជោគជ័យចំនួន 27៖ សេចក្តីសង្ខេបបង្ហាញ `tests 27`, `pass 27`ហើយ
`fail 0`. `npm run build`
ពិនិត្យប្រភេទកូដប្រភព និងតេស្តក្នុង strict mode ហើយសរសេរ `dist/`.

តេស្តទាំងនេះដំណើរការដោយគ្មានអ៊ីនធឺណិត។ មានតែ gateway ប៉ុណ្ណោះដែលស្តាប់នៅលើច្រក loopback ដែល
ប្រព័ន្ធប្រតិបត្តិការជ្រើសរើស។ Gateway ហៅ MCP server និង provider stub
នៅក្នុងដំណើរការតែមួយ ដូច្នេះច្រកនេះមិនមាន server ឬ provider listener ដាច់ដោយឡែកទេ។

| ក្រុមតេស្ត | លក្ខខណ្ឌ |
| --- | --- |
| «routing headers ត្រូវតែត្រូវគ្នានឹង body» | `Mcp-Method`, `Mcp-Name`ហើយ protocol version ត្រូវតែត្រូវគ្នានឹង body; `tools/list` ដោយគ្មាន `Mcp-Name` តេស្តជោគជ័យ។ |
| «Mcp-Param-Region ឆ្លុះបញ្ចាំងតម្លៃ argument តំបន់ដែលបានកំណត់ចំណារពន្យល់» | SDK client ឆ្លុះបញ្ចាំង `Region`; ចំណារពន្យល់មិនត្រឹមត្រូវ និង header/ដែលមិនត្រូវគ្នានឹង body ត្រូវបានបដិសេធ។ |
| «ការអនុញ្ញាតមកពីថូខិន មិនមែនពី headers ទេ» | កំហុស Issuer, audience និង expiry (401) ខុសពីកំហុស scope (403); អត្តសញ្ញាណមកពីថូខិនតែប៉ុណ្ណោះ។ |
| «ការអនុញ្ញាត step-up» | Challenge, consent, ការបញ្ចូល scopes, ការសាកល្បងម្តងទៀត, ការបដិសេធ, ការសាកល្បងម្តងទៀតក្នុងចំនួនកំណត់ និង RFC 9207 `iss`. |
| «បរិបទ trace របស់ W3C ឆ្លងកាត់ MCP hop» | Trace ID ដដែល, span IDs ថ្មី, រក្សាទុក `tracestate`ហើយលុប baggage ដែលមានព័ត៌មានរសើប។ |
| «ចម្លើយដែលបាត់បង់ត្រូវបានសាកល្បងម្តងទៀត ដោយគ្មានផលប៉ះពាល់លើកទីពីរ» | Request ID ថ្មីដែលប្រើ operation key ដដែល បង្កើតការកក់តែមួយ។ |

មេរៀននេះមាន [ផ្ទៀងផ្ទាត់ឥរិយាបថ](../../README.md#verify-the-behavior) តារាង
ផ្គូផ្គងឈ្មោះតេស្តនីមួយៗទៅនឹងលក្ខខណ្ឌរបស់វា។

## ឯកសារ

| ឯកសារ | ខ្លឹមសារ |
| --- | --- |
| `src/gateway.ts` | គោលការណ៍ gateway, `startStack()`និងកំហុសចម្លើយដែលបាត់បង់។ |
| `src/mcpParams.ts` | `x-mcp-header` ការស្កេន, `Mcp-Param-*` ការអ៊ិនកូដ និងការផ្ទៀងផ្ទាត់ header/body។ |
| `src/server.ts` | `McpServer` ជាមួយ `get_forecast` និង `book_slot`, ការធានាថាធ្វើប្រតិបត្តិការដដែលដោយមិនបង្កផលប៉ះពាល់បន្ថែម `BookingStore`, និង `ProviderStub`. |
| `src/client.ts` | `HostClient`: ការឆ្លុះបញ្ចាំង header, step-up ដែលមានកំណត់, បរិបទ trace និងការសាកល្បងម្តងទៀតដោយសុវត្ថិភាព។ |
| `src/tokens.ts` | អ្នកចេញ token របស់មន្ទីរពិសោធន៍៖ ថូខិន HS256, ឋានានុក្រម scope, consent និងការប្តូរ code ជាមួយ `iss`. |
| `src/tracing.ts` | W3C `traceparent` ការញែកទិន្នន័យ, ការត្រង baggage និងកំណត់ហេតុ span ក្នុងអង្គចងចាំ។ |
| `test/gateway.test.ts` | 27 `node:test` តេស្តដំណើរការតាមរយៈ `tsx`. |

## ភាពខុសគ្នាពី fixture របស់ Python

- TypeScript SDK 2.4.0 កត់ត្រាការព្រមានសម្រាប់ `x-mcp-header`
  ចំណារពន្យល់មិនត្រឹមត្រូវ ហើយនៅតែចុះឈ្មោះឧបករណ៍។ Python បញ្ចេញកំហុស `InvalidSignature`.
  ដូច្នេះ `src/mcpParams.ts` ស្កេនចំណារពន្យល់ដោយខ្លួនឯង ហើយ gateway ប្រើការស្កេននោះ
  ។
- SDK រក្សាការត្រួតពិនិត្យ routing-header របស់វានៅខាងក្នុង ដូច្នេះ `src/gateway.ts` ពិនិត្យ
  `Mcp-Method`, `Mcp-Name`និង protocol version ដោយខ្លួនឯង។
- មានតែតេស្ត Python ប៉ុណ្ណោះដែលគ្របដណ្ដប់លើការត្រួតពិនិត្យ `resources/read` URI, ការបដិសេធ `Origin`
  និង GET ព្រមទាំងការបង្ហាញការកក់ពីរដងដោយប្រើ key ថ្មី។
  Gateway របស់ TypeScript ក៏បដិសេធ `Origin` headers និងសំណើដែលមិនមែនជា POST ដែរ ប៉ុន្តែ
  គ្មានតេស្ត TypeScript ណាមួយសាកល្បងផ្លូវទាំងនោះទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->