# TypeScript മൈഗ്രേഷൻ കാർഡ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

v1
`@modelcontextprotocol/sdk` പാക്കേജിൽ നിന്ന് (2025-11-25-ലും അതിന് മുമ്പും) v2.4.0-ലെ
മോഡുലാർ പാക്കേജുകളിലേക്കുള്ള (2026-07-28). ഇവിടെയുള്ള ഓരോ API പേരും
[v2.4.0 ടാഗിലെ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK സോഴ്‌സുമായി പരിശോധിച്ച് ഉറപ്പാക്കിയതാണ്.

> [!IMPORTANT]
> ഘട്ടം 5 Node.js 26.14.0-യും Python 3.13.14-ഉം ഉപയോഗിച്ച് പ്രവർത്തിപ്പിച്ചു (2026-12-04).
> മറ്റ് കോഡ് ഭാഗങ്ങൾ പ്രത്യേകം പ്രവർത്തിപ്പിച്ചിട്ടില്ല. അവയിലെ API പേരുകളും ഉദ്ധരിച്ച പെരുമാറ്റങ്ങളും
> ഓരോ വിഭാഗത്തിലും ലിങ്ക് ചെയ്തിരിക്കുന്ന ടാഗ് ചെയ്ത സോഴ്‌സിൽ നിന്നും ഡോക്യുമെന്റേഷനിൽ നിന്നുമാണ് എടുത്തിരിക്കുന്നത്.

രണ്ട് ഔദ്യോഗിക മാർഗനിർദേശങ്ങൾ ഇവയാണ്:

- [v1.x-ൽ നിന്ന് v2-ലേക്ക് അപ്‌ഗ്രേഡ് ചെയ്യൽ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  പാക്കേജ് മാറ്റം.
- [2026-07-28 പതിപ്പിനെ പിന്തുണയ്ക്കൽ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  പ്രോട്ടോക്കോൾ മാറ്റം. മറ്റൊന്നും സൂചിപ്പിച്ചിട്ടില്ലെങ്കിൽ, താഴെയുള്ള വരി നമ്പറുകൾ ഈ ഫയലിനെയാണ് സൂചിപ്പിക്കുന്നത്.

## ഘട്ടം 1: v1-ന്റെ ഏകശിലാ പാക്കേജ് ഉപേക്ഷിക്കുക

v1-ൽ എല്ലാം `@modelcontextprotocol/sdk`ൽ ഉൾപ്പെടുത്തിയിരുന്നു. v2 അതിനെ വിഭജിക്കുന്നു:

| പാക്കേജ് | പതിപ്പ് | അതിൽ നിന്ന് എന്താണ് ഇറക്കുമതി ചെയ്യുന്നത് |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio `./stdio` സബ്‌പാത്തിലാണ്: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio `./stdio` സബ്‌പാത്തിലാണ്: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` സ്ഥിരാങ്കങ്ങൾ. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node അഡാപ്റ്ററിന് അതിന്റേതായ പതിപ്പ് ക്രമമുണ്ട്. |

codemod പാക്കേജിന്റെ റൂട്ടിൽ പ്രവർത്തിപ്പിക്കുക, `./src`ൽ അല്ല; കാരണം അത്
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

മിക്ക പേരുമാറ്റങ്ങളും codemod കൈകാര്യം ചെയ്യും. നിങ്ങൾ ശ്രദ്ധിക്കുന്നവ ഇവയാണ്:

- **Stdio ഇറക്കുമതികൾ സബ്‌പാത്തിലേക്ക് മാറുന്നു**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ആയി മാറുന്നു
  `@modelcontextprotocol/client/stdio`.
- **വേരിയാഡിക് `server.tool()` നീക്കം ചെയ്തിരിക്കുന്നു**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). പകരം `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ഇപ്പോൾ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). പ്രാദേശിക പരാജയങ്ങൾ `SdkError`ആണ്; HTTP പരാജയങ്ങൾ
  `SdkHttpError` ടൈപ്പ് ചെയ്ത `.status`.

## ഘട്ടം 2: അപ്‌ഗ്രേഡ് മാത്രം ചെയ്താലും 2025-11-25 പ്രോട്ടോക്കോൾ തന്നെയാണ് ഉപയോഗിക്കുന്നത്

പാക്കേജുകൾ മാറ്റുന്നത് നെറ്റ്‌വർക്ക് പ്രോട്ടോക്കോൾ മാറ്റുന്നില്ല. അപ്‌ഗ്രേഡ് മാർഗനിർദേശത്തിലെ ഘട്ടം 7-ൽ അത് പറയുന്നു
(`SKILL.md` L38-44): ഇപ്പോഴും
`server.connect(new StdioServerTransport())` വിളിക്കുന്ന സെർവർ 2025 കാലത്തെ ക്ലയന്റുകൾക്ക് മാത്രമേ സേവനം നൽകൂ; കൂടാതെ
“2026-07-28-ൽ ഉറപ്പിച്ച ക്ലയന്റിന് അതുമായി ബന്ധിപ്പിക്കാനാവില്ല”. ക്ലയന്റ് ഭാഗത്ത്,
“സ്വതവേ `Client.connect()` അതേ 2025-ലെ `initialize` ഹാൻഡ്‌ഷേക്ക്
v1.x പോലെ, ബൈറ്റ്-ടു-ബൈറ്റ്, നടത്തുന്നു” (L43-44).

അതുകൊണ്ട് സ്വയം നിർമ്മിച്ച സ്വതേയുള്ള ക്ലയന്റ് ഇപ്പോഴും പഴയ ക്ലയന്റാണ്:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ഘട്ടം 3: ക്ലയന്റിൽ ഓപ്റ്റ് ഇൻ ചെയ്യുക

ചേർക്കുക `versionNegotiation` ക്ലയന്റ് ഓപ്ഷനുകളിലേക്ക് (L47-58;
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

`VersionNegotiationMode` ആണ് `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ഉം `getNegotiatedProtocolVersion()` ഇവിടെയാണ് `client.ts` L1397, L1386.

| `mode` | 2025 മാത്രം പിന്തുണയ്ക്കുന്ന പിയറുമായി ബന്ധപ്പെടുമ്പോൾ എന്ത് സംഭവിക്കുന്നു |
| --- | --- |
| ഇല്ലാതിരിക്കുകയോ `'legacy'` (സ്ഥിരസ്ഥിതിയായിരിക്കുകയോ ചെയ്താൽ) | പരിശോധനയില്ല. `initialize`, v1-ലേതുപോലെ. |
| `'auto'` | പരിശോധിക്കുന്നു `server/discover`, തുടർന്ന് ഇതിലേക്ക് മടങ്ങുന്നു `initialize`. `getProtocolEra()` തിരികെ നൽകുന്നു `'legacy'`. |
| `{ pin: '2026-07-28' }` | പിന്നോട്ടുള്ള വഴിയില്ല. `connect()` ഇതോടെ നിരസിക്കുന്നു `SdkError(EraNegotiationFailed)` (L57-58; “പിൻ മോഡിൽ പിന്നോട്ടുള്ള വഴിയില്ല” എന്ന് `versionNegotiation.ts` L528-530-ൽ പറയുന്നു). |

പിൻ നിര ഈ ലാബിന്റെ “നിശ്ശബ്ദമായി പഴയ പതിപ്പിലേക്ക് താഴുന്നത് പരാജയപ്പെടും” എന്ന നിയമമാണ്; ഇത് SDK-യിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്.

### എന്തിനെ `'auto'` കാലഘട്ടത്തിന്റെ തെളിവായി കണക്കാക്കുന്നു

മാർഗനിർദേശത്തിലെ പരിശോധനാ നയം (L68-89) സ്പെസിഫിക്കേഷനിലെ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
യും
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
പിന്നോട്ടുള്ള പൊരുത്ത നിയമങ്ങളുമായി ഒത്തുപോകുന്നു; ഓതിനെക്കുറിച്ച് Python SDK 2.3.0-നെക്കാൾ കർശനവുമാണ്:

- **ഓത്ത് ഒരിക്കലും കാലഘട്ടം നിർണയിക്കുന്നില്ല.** “ഒരു HTTP `401` യോ `403` പരിശോധന നിരസിക്കുന്നതോ
  ഒരിക്കലും കാലഘട്ടത്തിന്റെ തെളിവല്ല.” `connect()` ഇതോടെ നിരസിക്കുന്നു `SdkHttpError` കോഡ്
  `ClientHttpAuthentication` ആയാലും `ClientHttpForbidden`ആയാലും, പിന്നോട്ടുള്ള വഴിയിലേക്ക് മാറുന്നില്ല
  (L75-82). സോഴ്‌സിൽ, പരിശോധന അതിനെ ഇങ്ങനെ തരംതിരിക്കുന്നു: `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx-ഉം കാലഘട്ടത്തിന്റെ തെളിവല്ല.** ഇതോടെ നിരസിക്കുന്നു
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ടൈംഔട്ടുകൾ ട്രാൻസ്‌പോർട്ടിനെ ആശ്രയിച്ചിരിക്കുന്നു.** നിശ്ചിത സമയത്തിനുള്ളിൽ മറുപടി ലഭിക്കാത്തത് `timeoutMs`
  stdio-യിൽ പഴയ പതിപ്പാണെന്ന് സൂചിപ്പിക്കുന്നു; അതിനാൽ ക്ലയന്റ് പിന്നോട്ടുള്ള പതിപ്പിലേക്ക് മാറുന്നു. HTTP-യിൽ, ഇത് നിരസിക്കുന്നു
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ആണ്
  `versionNegotiation.ts` L53-ൽ.
- **stdio പരിശോധന ഒരു സഹോദര പ്രോസസിൽ പ്രവർത്തിക്കുന്നു.** ൽ `StdioClientTransport`ൽ നിന്ന്
  SDK ഒരു ഹ്രസ്വകാലം മാത്രം നിലനിൽക്കുന്ന രണ്ടാമത്തെ പ്രോസസിൽ നിന്നാണ് പരിശോധന നടത്തുന്നത്. നിങ്ങളുടെ സെഷന്റെ സ്വന്തം പ്രോസസ്
  ഒരിക്കലും കാണുന്നില്ല `server/discover` (L91-98). rmcp സെർവറുകൾ
  ന് മുമ്പ് എത്തുന്ന ഏത് അഭ്യർത്ഥനയിലും പുറത്തുകടക്കുന്നു എന്നതാണ് മാർഗനിർദേശത്തിൽ പറയുന്ന കാരണം `initialize`. അതിനാൽ, പിന്നോട്ടുള്ള പതിപ്പിലേക്ക് മാറുന്നതിന്റെ TypeScript വയർ
  റെക്കോർഡിങ്ങിൽ, ഈ ലാബിന്റെ Python ട്രേസിലേതുപോലെ പരിശോധന കാണിക്കില്ല
  . സഹോദര പ്രോസസ് റെക്കോർഡ് ചെയ്യുക, അല്ലെങ്കിൽ പരിശോധിക്കുക `getProtocolEra()`.

എല്ലാവരും സ്വതേ `'auto'`ആക്കരുതെന്നും മാർഗനിർദേശം പറയുന്നു: ഓരോ ഇൻവോക്കേഷനും പുതിയ പ്രോസസ് സൃഷ്ടിക്കുന്ന CLI
യും ഡീബഗ്ഗിംഗ് ടൂളുകളും; കാരണം പരിശോധന റെക്കോർഡ് ചെയ്ത ട്രാൻസ്ക്രിപ്റ്റുകൾ മാറ്റുന്നു (L118-123).

## ഘട്ടം 4: സെർവറിൽ രണ്ട് കാലഘട്ടങ്ങൾക്കും സേവനം നൽകുക

ൽ നിർമ്മിച്ച `McpServer` മാറുന്നില്ല. അതിന്റെ എൻട്രി പോയിന്റാണ് മാറുന്നത്.

**Stdio.** മാറ്റിസ്ഥാപിക്കുക `await server.connect(new StdioServerTransport())` ഉപയോഗിച്ച്
`serveStdio(() => buildServer())` ൽ നിന്ന് `@modelcontextprotocol/server/stdio`
(L197-213). നിരസിക്കാൻ `{ legacy: 'reject' }` പാസാക്കുക; ഇതുവഴി 2025 കാലത്തെ കണക്ഷൻ ആരംഭങ്ങൾ നിരസിക്കും. ഈ
ഓപ്ഷൻ ഇങ്ങനെ പ്രഖ്യാപിച്ചിരിക്കുന്നു: `legacy?: 'serve' | 'reject'` ൽ
`packages/server/src/server/serveStdio.ts` L98-ൽ; `serveStdio` L375-ലാണ്.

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

**HTTP.** ഉപയോഗിക്കുക `createMcpHandler(factory)` ൽ നിന്ന് `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). അതിന്റെ സ്ഥിരസ്ഥിതി `legacy: 'stateless'`
സെഷനുകളില്ലാതെ 2025 കാലത്തെ അഭ്യർത്ഥനകൾക്ക് സേവനം നൽകുന്നു; അവയെ `'reject'` നിരസിക്കുന്നു
(`createMcpHandler.ts` L168). Node-ൽ, ഇതിനെ ഒരിക്കൽ പൊതിഞ്ഞ് ഉപയോഗിക്കുക `toNodeHandler(handler)`
ൽ നിന്ന് `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). നിങ്ങൾക്ക് സെഷൻ ഉപയോഗിക്കുന്ന v1 HTTP സെർവർ ഉണ്ടെങ്കിൽ, 2025 ട്രാഫിക് അതിലേക്ക് വഴിതിരിച്ചുവിടാൻ ഇതിന് മുന്നിൽ
`isLegacyRequest(request)` ഒരു `{ legacy: 'reject' }` ഹാൻഡ്‌ലർ ഉപയോഗിക്കുക
(L157-174).

SDK-യുടെ സ്വന്തം
[രണ്ട് കാലഘട്ടങ്ങളുള്ള ഉദാഹരണം](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
രണ്ടും കാണിക്കുന്നു: `serveStdio(buildServer)` (`server.ts` L47) ഉം
`createMcpHandler(buildServer)` (`server.ts` L50)യും; ക്ലയന്റ് ബന്ധിപ്പിക്കുന്നത്
ഒരിക്കൽ `mode: 'legacy'` ഉപയോഗിച്ചും ഒരിക്കൽ `mode: 'auto'` (`client.ts` L24-43).

## ഘട്ടം 5: പങ്കിട്ട ട്രാൻസ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക

ഈ [സ്റ്റേറ്റ്ലെസ് കോർ പാഠത്തിന്റെ TypeScript പരിഹാരം](../../17-stateless-core/solution/typescript/README.md)
ഇതിനകം ഉപയോഗിക്കുന്നു `serveStdio(..., { legacy: 'reject' })` യും
`createMcpHandler(..., { legacy: 'reject' })` പാക്കേജുകൾ 2.4.0-ലേക്ക് ഉറപ്പിച്ച നിലയിൽ
യും Node അഡാപ്റ്റർ 2.1.2-ലും. Node.js 26.14.0-യും Python 3.13.17-ഉം ഉപയോഗിക്കുക. ഇതിൽ നിന്ന്
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

പ്രതീക്ഷിക്കേണ്ടത് `Ran 1 test` യും `OK`. `npm test` ഈ ട്രാൻസ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുന്നു; അതിനുശേഷം
പാഠത്തിന്റെ സ്വന്തം `test_protocol.py`യും സാമ്പിൾ CI റണ്ണുകളും `npm test`ഉൾപ്പെടുന്നു. ടെസ്റ്റ്
പങ്കിട്ട
[വയർ ട്രാൻസ്ക്രിപ്റ്റ്](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നു;
മറ്റെല്ലാ ഭാഷകളും വീണ്ടും പ്രവർത്തിപ്പിക്കുന്ന അതേ ട്രാൻസ്ക്രിപ്റ്റ്.

### അറിയപ്പെട്ട പ്രശ്നം: SDK 2.4.0-ലെ stdio പരിശോധന, കണക്ഷൻ തുറക്കുമ്പോൾ മാത്രമാണ് പതിപ്പ് പരിശോധിക്കുന്നത്

അഭ്യർത്ഥിച്ച പതിപ്പ് സെർവർ നടപ്പിലാക്കിയിട്ടില്ലെങ്കിൽ അത്
**നിർബന്ധമായും** ഇത് മറുപടിയായി നൽകണം എന്നാണ് സ്പെസിഫിക്കേഷൻ പറയുന്നത്: `UnsupportedProtocolVersionError`; കൂടാതെ “സെർവർ
ഓരോ അഭ്യർത്ഥനയും സ്വതന്ത്രമായി സ്വീകരിക്കുകയോ നിരസിക്കുകയോ ചെയ്യുന്നു”
([പ്രോട്ടോക്കോൾ പതിപ്പ് ചർച്ചചെയ്യൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0-ൽ, `serveStdio` ആരംഭ സന്ദേശങ്ങളെ മാത്രമാണ് തരംതിരിക്കുന്നത്. ആദ്യത്തെ ആധുനിക അഭ്യർത്ഥന
അല്ലാത്തതിനു ശേഷം, കണക്ഷൻ ഉറപ്പിച്ചിരിക്കും `server/discover`ആയി
പിന്നീടുള്ള അഭ്യർത്ഥനകൾ പതിപ്പ് പരിശോധിക്കാതെ നേരിട്ട് സെർവറിലേക്ക് കടന്നുപോകും. ട്രാൻസ്ക്രിപ്റ്റിലെ
ഘട്ടം `unsupported-version` ന് ശേഷം `tools/list` ൽ സംഭവിച്ചത് കണ്ടെത്തി:
`2026-07-28`ഒരു `tools/list` ആണെന്ന് അവകാശപ്പെട്ട അഭ്യർത്ഥന `1900-01-01` ഫലമാണ് തിരികെ നൽകിയത്; പകരം
അല്ല `-32022`. ഓരോ അഭ്യർത്ഥനയും പരിശോധിക്കുന്നതിനാൽ HTTP ഹാൻഡ്‌ലറെ ഇത് ബാധിക്കുന്നില്ല.

പാഠത്തിലെ സെർവർ ചെറിയൊരു `VersionCheckedStdio`
ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് ഇത് പരിഹരിക്കുന്നു; അത് `serveStdio`ന്റെ `transport` ഓപ്ഷനിലൂടെ കൈമാറുന്നു. ഈ ട്രാൻസ്‌പോർട്ട്
പിന്തുണയ്ക്കാത്ത പതിപ്പ് അവകാശപ്പെടുന്ന ഏത് അഭ്യർത്ഥനയ്ക്കും മറുപടിയായി നൽകുന്നു `-32022` മൂല്യവും
`supported` യും `requested` മൂല്യങ്ങളും; മറ്റെല്ലാം അതിലൂടെ കടത്തിവിടുന്നു. നീക്കം ചെയ്യുക
ഓരോ stdio അഭ്യർത്ഥനയും SDK പതിപ്പ് പരിശോധിക്കുന്ന റിലീസ് വന്നാൽ. **സ്ഥിരീകരിച്ചിട്ടില്ല:** എന്ന കാര്യം
പിന്നീടുള്ള SDK റിലീസ് ഈ പ്രശ്നം പരിഹരിക്കുന്നുണ്ടോ. അപ്‌സ്ട്രീമിൽ ഇതുവരെ ഒരു പ്രശ്നവും ഫയൽ ചെയ്തിട്ടില്ല
ഈ കോഴ്‌സിൽ നിന്ന്.

## ഘട്ടം 6: പഴയ പിയറുമായുള്ള പരിശീലനം നടത്തുക

ഈ [TypeScript പഴയ-പിയർ പരിഹാരം](../solution/typescript/README.md) പ്രവർത്തിപ്പിക്കുന്നു
`@modelcontextprotocol/client` 2.4.0-നെ, Python പരിഹാരം ഉപയോഗിക്കുന്ന അതേ ഉറപ്പിച്ച Python പിയറുകളുമായി;
വയറിലൂടെ പോകുന്ന എല്ലാ സന്ദേശങ്ങളും രേഖപ്പെടുത്തുന്നു. Node.js ഉപയോഗിക്കുക
26.14.0-യും Python 3.10-ഓ അതിന് ശേഷമുള്ള പതിപ്പോ. ഇതിൽ നിന്ന്
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

പ്രതീക്ഷിക്കേണ്ടത് `tests 30` യും `pass 30`യും. പരിശോധനകൾ ഘട്ടം 3-ലെ മോഡ് പട്ടിക സ്ഥിരീകരിക്കുന്നു:
`'auto'` 2026-07-28 പിയറുമായി ബന്ധപ്പെടുമ്പോൾ ആധുനിക നിലയിൽ തുടരുന്നു; പഴയ പതിപ്പിന്റെ എല്ലാ പരിശോധനാ മറുപടികളിലും `initialize`
ലേക്ക് മാറുന്നു; കൂടാതെ `{ pin: '2026-07-28' }` ഇതോടെ നിരസിക്കുന്നു
`EraNegotiationFailed` ന് മുമ്പ് `initialize`. ഘട്ടം 3-ലെ ബുള്ളറ്റുകളിൽ വ്യക്തമാക്കാത്ത ഈ വിശദാംശങ്ങളും കണ്ടെത്തി:
താഴെ പറയുന്നവ:

- **സഹോദര പ്രോസസിലെ പരിശോധന നിങ്ങളുടെ സ്വന്തം ട്രേസിൽ കാലഘട്ടം കാണിക്കില്ല.** ഉപയോഗിക്കുമ്പോൾ
  `StdioClientTransport`, സെഷന്റെ ട്രേസിൽ `server/discover`ഇല്ല; അതിനാൽ അതിന്
  തെളിയിക്കാനാവില്ല `2026-07-28` ന്റെ ശൂന്യ ഉപക്ലാസ്,
  `StdioClientTransport` സെഷന്റെ സ്വന്തം പ്രോസസിൽ പരിശോധന നടത്തുന്നു; അവിടെ നിങ്ങൾക്ക്
  അത് രേഖപ്പെടുത്താം.
- **403, `InsufficientScopeError`.** ആയി പുറത്തുവരാം
  `SdkHttpError(ClientHttpForbidden)`വെറും 403 നൽകുന്നത്
  `error="insufficient_scope"` എന്നാൽ, കൂടാതെ OAuth പ്രൊവൈഡർ ഇല്ലാത്ത 403 നൽകുന്നത്
  `InsufficientScopeError`ആണ്; അത് `SdkError`അല്ല. ഇവയിൽ ഒന്നും അയയ്ക്കുന്നില്ല
  `initialize`.
- **stdio-യിൽ, probe-യിലെ permission error ഒരു era തിരഞ്ഞെടുക്കുന്നു.** പ്രോബ്
  ന് ലഭിച്ചാൽ `-32010`, `'auto'` അത് legacy ആയി കണ്ട് അയയ്ക്കുന്നു `initialize`.
  pin mode ഉപയോഗിക്കുക, അല്ലെങ്കിൽ പരിഹാരത്തിന്റേതുപോലെ നിങ്ങൾ തന്നെ fallback നിരസിക്കുക
  `refusePermissionFallback()` ചെയ്യുന്നു. ആ guard ഈ lab-ിലെ രീതിയാണ്,
  ഒരു spec നിയമമല്ല.
- **ഔട്ട്പുട്ട് പരിശോധനയ്ക്ക് `listTools()` ആദ്യം.** `callTool()` നിരസിക്കുന്നു
  ടൂളിന്റെ `outputSchema`, രണ്ട് era-കളിലും, പക്ഷേ
  മുൻപത്തെ `listTools()` schema cache ചെയ്തിട്ടുണ്ടെങ്കിൽ മാത്രം.

മടങ്ങുക [പാഠത്തിന്റെ അവലോകനത്തിലേക്ക്](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->