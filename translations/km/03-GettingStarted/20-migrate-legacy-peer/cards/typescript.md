# កាតណែនាំការផ្លាស់ប្តូរ TypeScript

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ប្រើកាតនេះដើម្បីផ្លាស់ប្តូរ MCP server និង client របស់ TypeScript ពី
`@modelcontextprotocol/sdk` កញ្ចប់ (និងមុនកាលបរិច្ឆេទ 2025-11-25) ទៅកាន់ v2.4.0
កញ្ចប់ម៉ូឌុល (2026-07-28). ឈ្មោះ API ទាំងអស់នៅទីនេះត្រូវបានផ្ទៀងផ្ទាត់ជាមួយ
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
នៃប្រភពកូដ SDK។

> [!IMPORTANT]
> ជំហានទី 5 ត្រូវបានដំណើរការដោយប្រើ Node.js 26.14.0 និង Python 3.13.14 (2026-12-04).
> កូដឧទាហរណ៍ផ្សេងទៀតមិនត្រូវបានដំណើរការដាច់ដោយឡែកទេ។ ឈ្មោះ API និងឥរិយាបថដែលបានដកស្រង់
> យោងតាមប្រភពកូដដែលបានដាក់ tag និងឯកសារដែលភ្ជាប់នៅក្នុងផ្នែកនីមួយៗ។

មានមគ្គុទ្ទេសក៍ផ្លូវការពីរ៖

- [ការអាប់ក្រេដពី v1.x ទៅ v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ការផ្លាស់ប្តូរកញ្ចប់។
- [ការគាំទ្រកំណែ 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ការផ្លាស់ប្តូរពិធីការ។ លេខបន្ទាត់ខាងក្រោមសំដៅលើឯកសារនេះ លើកលែងតែមានការបញ្ជាក់ផ្សេង។

## ជំហានទី 1៖ ចាកចេញពី monolith របស់ v1

v1 បានផ្គត់ផ្គង់អ្វីៗទាំងអស់នៅក្នុង `@modelcontextprotocol/sdk`។ v2 បំបែកវា៖

| កញ្ចប់ | កំណែ | អ្វីដែលអ្នក import ពីវា |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`។ Stdio ស្ថិតនៅក្នុង `./stdio` subpath៖ `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`។ Stdio ស្ថិតនៅក្នុង `./stdio` subpath៖ `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | ថេរ Zod `*Schema` ។ |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`។ Node adapter មានលំដាប់កំណែផ្ទាល់ខ្លួន។ |

ដំណើរការ codemod នៅឫសកញ្ចប់ មិនមែននៅ `./src`ទេ ព្រោះវាក៏សរសេរឡើងវិញនូវ
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod ដោះស្រាយការប្តូរឈ្មោះភាគច្រើន។ អ្វីដែលអ្នកនឹងសម្គាល់ឃើញ៖

- **ការនាំចូល Stdio ផ្លាស់ទៅ subpath**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ក្លាយជា
  `@modelcontextprotocol/client/stdio`.
- **អាគុយម៉ង់ច្រើនតាមចំនួនអថេរ `server.tool()` ត្រូវបានដកចេញ**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). ប្រើ `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ឥឡូវនេះគឺ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). កំហុសក្នុងស្រុកគឺ `SdkError`ហើយកំហុស HTTP គឺ
  `SdkHttpError` ជាមួយប្រភេទ `.status`.

## ជំហានទី 2៖ ការអាប់ក្រេដតែមួយមុខនៅតែប្រើកំណែ 2025-11-25

ការផ្លាស់ប្តូរកញ្ចប់មិនផ្លាស់ប្តូរទម្រង់ទិន្នន័យទេ។ មគ្គុទ្ទេសក៍អាប់ក្រេដបញ្ជាក់ដូច្នេះនៅជំហានទី 7
(`SKILL.md` L38-44)៖ server ដែលនៅតែហៅ
`server.connect(new StdioServerTransport())` បម្រើតែ client សម័យ 2025 ប៉ុណ្ណោះ ហើយ
«client ដែលបានកំណត់ជាប់នឹង 2026-07-28 មិនអាចភ្ជាប់ទៅវាបានទេ»។ នៅផ្នែក client វិញ
«តាមលំនាំដើម `Client.connect()` អនុវត្តការចាប់ដៃដូចគ្នានឹង `initialize` ឆ្នាំ 2025
ដូច v1.x គ្រប់បៃត៍» (L43-44).

ដូច្នេះ client លំនាំដើមដែលសរសេរដោយដៃនៅតែជា client ចាស់៖

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ជំហានទី 3៖ បើកប្រើនៅលើ client

បន្ថែម `versionNegotiation` ទៅកាន់ជម្រើស client (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` គឺ `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
និង `getNegotiatedProtocolVersion()` ស្ថិតនៅ `client.ts` L1397 និង L1386។

| `mode` | អ្វីដែលកើតឡើងពេលភ្ជាប់ទៅ peer ដែលគាំទ្រតែឆ្នាំ 2025 |
| --- | --- |
| អវត្តមាន ឬ `'legacy'` (លំនាំដើម) | មិនសាកស្ទង់ទេ។ `initialize`, ដូចនៅក្នុង v1។ |
| `'auto'` | សាកស្ទង់ `server/discover`, បន្ទាប់មកប្តូរទៅ `initialize`. `getProtocolEra()` ត្រឡប់ `'legacy'`. |
| `{ pin: '2026-07-28' }` | មិនប្តូរទៅវិញទេ។ `connect()` បដិសេធដោយ `SdkError(EraNegotiationFailed)` (L57-58; «មិនប្តូរទៅវិញទេក្នុងរបៀប pin» នៅ `versionNegotiation.ts` L528-530). |

ជួរដេក pin គឺជាច្បាប់ «ការបន្ថយកំណែដោយស្ងាត់ៗត្រូវបរាជ័យ» របស់មន្ទីរពិសោធន៍នេះ ដែលបានបង្កប់ក្នុង SDK។

### អ្វីដែល `'auto'` ចាត់ទុកថាជាភស្តុតាងនៃសម័យ

គោលការណ៍សាកស្ទង់ក្នុងមគ្គុទ្ទេសក៍ (L68-89) ត្រូវគ្នានឹងលក្ខណៈបច្ចេកទេសនៃ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
និង
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
សម្រាប់ភាពឆបគ្នាទៅក្រោយ ហើយគោលការណ៍នេះតឹងរ៉ឹងជាង Python SDK 2.3.0 ទាក់ទងនឹងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ៖

- **ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណមិនដែលជ្រើសរើសសម័យទេ.** «HTTP `401` ឬ `403` ការបដិសេធការសាកស្ទង់ មិនមែនជា
  ភស្តុតាងនៃសម័យទេ»។ `connect()` បដិសេធដោយកំហុស `SdkHttpError` ដែលមានកូដជា
  `ClientHttpAuthentication` ឬ `ClientHttpForbidden`ហើយមិនប្តូរទៅវិញទេ
  (L75-82). នៅក្នុងប្រភពកូដ ការសាកស្ទង់ចាត់ថ្នាក់វាថាជា `'auth-required'`
  (`versionNegotiation.ts` L410).
- **កំហុស 5xx ក៏មិនមែនជាភស្តុតាងនៃសម័យដែរ.** វាបដិសេធដោយ
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **អស់ពេលរង់ចាំអាស្រ័យលើមធ្យោបាយដឹកជញ្ជូន.** គ្មានចម្លើយក្នុងរយៈពេល `timeoutMs`
  មានន័យថាជាកំណែចាស់ ដូច្នេះ client ប្តូរទៅកំណែចាស់។ នៅលើ HTTP វាបដិសេធដោយ
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ស្ថិតនៅ
  `versionNegotiation.ts` L53។
- **ការសាកស្ទង់ stdio ដំណើរការនៅក្នុងដំណើរការរងដែលជាបងប្អូន.** នៅលើ `StdioClientTransport`,
  SDK សាកស្ទង់ពីដំណើរការទីពីរដែលមានអាយុកាលខ្លី។ ដំណើរការផ្ទាល់របស់ session អ្នក
  មិនដែលឃើញ `server/discover` (L91-98)ទេ។ មូលហេតុដែលមគ្គុទ្ទេសក៍បានលើកឡើង៖ server rmcp ចាកចេញ
  នៅពេលមានសំណើណាមួយមកដល់មុន `initialize`។ ដូច្នេះ កំណត់ត្រា
  wire របស់ TypeScript សម្រាប់ការប្តូរទៅកំណែចាស់ នឹងមិនបង្ហាញការសាកស្ទង់ដូច trace របស់ Python ក្នុងមន្ទីរពិសោធន៍នេះទេ
  ។ កត់ត្រាដំណើរការរងដែលជាបងប្អូន ឬពិនិត្យ `getProtocolEra()`.

មគ្គុទ្ទេសក៍ក៏ប្រាប់ថាអ្នកណាខ្លះមិនគួរកំណត់លំនាំដើមជា `'auto'`៖ CLI ដែលបង្កើតដំណើរការថ្មីរាល់ការហៅ
និងឧបករណ៍បំបាត់កំហុស ព្រោះការសាកស្ទង់ផ្លាស់ប្តូរកំណត់ត្រាប្រតិចារឹក (L118-123).

## ជំហានទី 4៖ បម្រើទាំងពីរសម័យនៅលើ server

server ដែលបង្កើតលើ `McpServer` មិនផ្លាស់ប្តូរទេ។ ចំណុចចូលដំណើរការរបស់វាទើបផ្លាស់ប្តូរ។

**Stdio.** ជំនួស `await server.connect(new StdioServerTransport())` ដោយ
`serveStdio(() => buildServer())` ពី `@modelcontextprotocol/server/stdio`
(L197-213). បញ្ជូន `{ legacy: 'reject' }` ដើម្បីបដិសេធការបើកការតភ្ជាប់សម័យ 2025។
ជម្រើសនេះត្រូវបានប្រកាសជា `legacy?: 'serve' | 'reject'` នៅ
`packages/server/src/server/serveStdio.ts` L98 ហើយ `serveStdio` ស្ថិតនៅ L375។

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** ប្រើ `createMcpHandler(factory)` ពី `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). តាមលំនាំដើម វា `legacy: 'stateless'`
បម្រើសំណើសម័យ 2025 ដោយគ្មាន session ហើយ `'reject'` បដិសេធសំណើទាំងនោះ
(`createMcpHandler.ts` L168). នៅលើ Node ស្រោបវាម្តងជាមួយ `toNodeHandler(handler)`
ពី `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). ប្រសិនបើអ្នកមាន HTTP server v1 ដែលប្រើ session សូមបញ្ជូនចរាចរណ៍ឆ្នាំ 2025 ទៅវា ដោយដាក់
`isLegacyRequest(request)` នៅពីមុខ `{ legacy: 'reject' }` handler
(L157-174).

របស់ SDK ផ្ទាល់
[ឧទាហរណ៍ dual-era](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
បង្ហាញទាំងពីរ៖ `serveStdio(buildServer)` (`server.ts` L47) និង
`createMcpHandler(buildServer)` (`server.ts` L50), ដោយមាន client ដែលភ្ជាប់
ម្តងជាមួយ `mode: 'legacy'` និងម្តងជាមួយ `mode: 'auto'` (`client.ts` L24-43).

## ជំហានទី 5៖ ដំណើរការប្រតិចារឹករួម

ដំណោះស្រាយ TypeScript របស់មេរៀន [ស្នូលគ្មានស្ថានភាព](../../17-stateless-core/solution/typescript/README.md)
ប្រើរួចហើយនូវ `serveStdio(..., { legacy: 'reject' })` និង
`createMcpHandler(..., { legacy: 'reject' })` ដោយកំណត់កញ្ចប់ឱ្យប្រើកំណែ 2.4.0
និង Node adapter កំណែ 2.1.2។ ប្រើ Node.js 26.14.0 និង Python 3.13.17។ ចាប់ពី
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

រំពឹងថា `Ran 1 test` និង `OK`. `npm test` ដំណើរការប្រតិចារឹកនេះ បន្ទាប់ពី
ផ្ទាល់របស់មេរៀន `test_protocol.py`ហើយការដំណើរការ CI គំរូក៏ `npm test`ដែរ។ តេស្ត
ចាក់ឡើងវិញនូវ
[ប្រតិចារឹក wire រួម](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), ជាប្រតិចារឹកដូចគ្នា
ដែលភាសាផ្សេងៗទាំងអស់ចាក់ឡើងវិញ។

### បញ្ហាដែលដឹងរួច៖ stdio របស់ SDK 2.4.0 ពិនិត្យកំណែតែនៅពេលបើកការតភ្ជាប់ប៉ុណ្ណោះ

លក្ខណៈបច្ចេកទេសចែងថា ប្រសិនបើ server មិនអនុវត្តកំណែដែលបានស្នើទេ វា
**ត្រូវតែ** ឆ្លើយតបដោយ `UnsupportedProtocolVersionError`ហើយថា «server
ទទួលយក ឬបដិសេធសំណើនីមួយៗដោយឯករាជ្យពីគ្នា»
([ការចរចាកំណែពិធីការ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

នៅក្នុង SDK 2.4.0, `serveStdio` ចាត់ថ្នាក់តែសារបើកដំបូងប៉ុណ្ណោះ។ បន្ទាប់ពី
សំណើទំនើបដំបូងដែលមិនមែនជា `server/discover`ការតភ្ជាប់ត្រូវបានចាក់សោទៅកំណែនោះ
ហើយសំណើបន្ទាប់ៗត្រូវបញ្ជូនត្រង់ទៅ server ដោយគ្មានការពិនិត្យកំណែ។
ជំហាន `unsupported-version` របស់ប្រតិចារឹកបានរកឃើញបញ្ហានេះ៖ បន្ទាប់ពី `tools/list` នៅ
`2026-07-28`, `tools/list` ដែលអះអាងថាជា `1900-01-01` បានត្រឡប់លទ្ធផលមួយ ជំនួសឱ្យ
។ HTTP handler មិនរងផលប៉ះពាល់ទេ ព្រោះវាពិនិត្យគ្រប់សំណើ។ `-32022`នៅលើ HTTP វាពិនិត្យគ្រប់សំណើ។

server របស់មេរៀនដោះស្រាយបញ្ហានេះដោយប្រើ `VersionCheckedStdio`
transport តូចមួយ ដែលបានបញ្ជូនតាមរយៈ `serveStdio`របស់ `transport` ជម្រើស។ transport នេះ
ឆ្លើយតបចំពោះសំណើណាមួយដែលអះអាងកំណែមិនគាំទ្រ ដោយប្រើ `-32022` និងតម្លៃ
`supported` និង `requested` ហើយបញ្ជូនអ្វីៗផ្សេងទៀតបន្ត។ ដក
វាចេញ នៅពេលមានការចេញផ្សាយ SDK ដែលពិនិត្យរាល់សំណើ stdio។ **មិនទាន់បានផ្ទៀងផ្ទាត់:** ថាតើការចេញផ្សាយ SDK ក្រោយៗ
បានកែបញ្ហានេះឬអត់។ មិនទាន់មានការដាក់សំណើបញ្ហាទៅ upstream ពី
វគ្គសិក្សានេះទេ។

## ជំហានទី 6៖ ដំណើរការលំហាត់ peer ចាស់

ដំណោះស្រាយ [TypeScript សម្រាប់ peer ចាស់](../solution/typescript/README.md) ដំណើរការ
`@modelcontextprotocol/client` កំណែ 2.4.0 ធៀបនឹង Python peer ដែលបានបង្កកដូចគ្នានឹង
ដំណោះស្រាយ Python ហើយកត់ត្រារាល់សារនៅលើ wire។ ប្រើ Node.js
26.14.0 និង Python 3.10 ឬថ្មីជាងនេះ។ ចាប់ពី
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

រំពឹងថា `tests 30` និង `pass 30`. តេស្តបញ្ជាក់តារាងរបៀបនៅជំហានទី 3៖
`'auto'` នៅតែប្រើរបៀបទំនើបពេលភ្ជាប់ទៅ peer 2026-07-28 ហើយប្តូរទៅ `initialize`
សម្រាប់ចម្លើយសាកស្ទង់កំណែចាស់គ្រប់ប្រភេទ ហើយ `{ pin: '2026-07-28' }` បដិសេធដោយ
`EraNegotiationFailed` មុនពេល `initialize`. ពួកគេក៏បានសង្កេតឃើញព័ត៌មានលម្អិតទាំងនេះផងដែរ
ដែលចំណុចក្នុងជំហានទី 3 មិនបានបញ្ជាក់ច្បាស់៖

- **ការសាកស្ទង់ពីដំណើរការរងលាក់សម័យពី trace ផ្ទាល់របស់អ្នក.** ដោយប្រើ
  `StdioClientTransport`, trace របស់ session មិនមាន `server/discover`ទេ ដូច្នេះវា
  មិនអាចបញ្ជាក់ `2026-07-28` បានទេ។ subclass ទទេនៃ
  `StdioClientTransport` សាកស្ទង់នៅក្នុងដំណើរការផ្ទាល់របស់ session ដែលអ្នកអាច
  កត់ត្រាវាបាន។
- **403 អាចលេចចេញជា `InsufficientScopeError`.** 403 ទទេមួយផ្តល់
  `SdkHttpError(ClientHttpForbidden)`ចំណែក 403 ដែលមាន
  `error="insufficient_scope"` ហើយគ្មាន OAuth provider នឹងផ្តល់
  `InsufficientScopeError`ដែលមិនមែនជា `SdkError`ទេ។ ករណីទាំងពីរមិនបញ្ជូន
  `initialize`.
- **នៅលើ stdio កំហុសសិទ្ធិអនុញ្ញាតលើការស្ទង់ពិនិត្យនឹងកំណត់សម័យមួយ.** ប្រសិនបើ
  ការស្ទង់ពិនិត្យទទួលបាន `-32010`, `'auto'` ចាត់ទុកវាថាជាកំណែចាស់ ហើយផ្ញើ `initialize`.
  ប្រើរបៀប pin ឬបដិសេធការបម្រុងទុកទៅវិធីចាស់ដោយខ្លួនឯង ដូចដែលដំណោះស្រាយ
  `refusePermissionFallback()` ធ្វើ។ ការការពារនេះជាការអនុវត្តរបស់មន្ទីរពិសោធន៍នេះ មិនមែនជា
  ច្បាប់ក្នុងសេចក្តីបញ្ជាក់ទេ។
- **ការផ្ទៀងផ្ទាត់លទ្ធផលត្រូវការ `listTools()` ជាមុន.** `callTool()` បដិសេធ
  មាតិកាដែលមានរចនាសម្ព័ន្ធដែលបំពានលើច្បាប់របស់ឧបករណ៍ `outputSchema`នៅក្នុងសម័យទាំងពីរ ប៉ុន្តែ
  តែក្នុងករណីដែលការហៅមុនមួយ `listTools()` បានរក្សាទុក schema ក្នុងឃ្លាំងសម្ងាត់។

ត្រឡប់ទៅ [ទិដ្ឋភាពទូទៅនៃមេរៀន](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->