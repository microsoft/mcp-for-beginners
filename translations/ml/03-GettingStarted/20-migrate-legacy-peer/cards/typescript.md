# TypeScript മൈഗ്രേഷൻ കാർഡ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഒരു TypeScript MCP സെർവറും ക്ലയന്റും v1-ൽ നിന്ന് മാറ്റാൻ ഈ കാർഡ് ഉപയോഗിക്കുക
`@modelcontextprotocol/sdk` പാക്കേജിൽ (2025-11-25-ലും അതിന് മുമ്പും) v2.4.0-ലേക്ക്
മോഡുലാർ പാക്കേജുകൾ (2026-07-28). ഇവിടെയുള്ള എല്ലാ API പേരുകളും പരിശോധിച്ചത്
[v2.4.0 ടാഗിനെതിരെ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK സോഴ്‌സിൽ നിന്നാണ്.

> [!IMPORTANT]
> സ്റ്റെപ്പ് 5 Node.js 26.14.0-ലും Python 3.13.14-ലും പ്രവർത്തിപ്പിച്ചു (2026-12-04).
> മറ്റ് കോഡ് ഭാഗങ്ങൾ പ്രത്യേകം പ്രവർത്തിപ്പിച്ചിട്ടില്ല. അവയിലെ API പേരുകളും ഉദ്ധരിച്ച പെരുമാറ്റവും
> ഓരോ വിഭാഗത്തിലും ലിങ്ക് ചെയ്തിരിക്കുന്ന ടാഗ് ചെയ്ത സോഴ്‌സിൽ നിന്നും ഡോക്യുമെന്റേഷനിൽ നിന്നുമാണ്.

ഔദ്യോഗിക ഗൈഡുകൾ രണ്ടെണ്ണമാണ്:

- [v1.x-ൽ നിന്ന് v2-ലേക്കുള്ള അപ്‌ഗ്രേഡ്](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  പാക്കേജുകളിലെ മാറ്റം.
- [2026-07-28 റിവിഷനെ പിന്തുണയ്ക്കൽ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  പ്രോട്ടോക്കോളിലെ മാറ്റം. താഴെയുള്ള വരി നമ്പറുകൾ വേറിട്ട് സൂചിപ്പിച്ചിട്ടില്ലെങ്കിൽ ഈ ഫയലിനെയാണ് സൂചിപ്പിക്കുന്നത്.

## സ്റ്റെപ്പ് 1: v1 മോണോലിത്ത് ഉപേക്ഷിക്കുക

v1-ൽ എല്ലാം ഉൾപ്പെട്ടിരുന്നു `@modelcontextprotocol/sdk`. v2 അതിനെ വിഭജിക്കുന്നു:

| പാക്കേജ് | പതിപ്പ് | അതിൽ നിന്ന് എന്താണ് ഇംപോർട്ട് ചെയ്യുന്നത് |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio ലഭിക്കുന്നത് `./stdio` സബ്‌പാത്തിലാണ്: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio ലഭിക്കുന്നത് `./stdio` സബ്‌പാത്തിലാണ്: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` സ്ഥിരാങ്കങ്ങൾ. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node അഡാപ്റ്ററിന് അതിന്റേതായ പതിപ്പ് ശ്രേണിയുണ്ട്. |

പാക്കേജ് റൂട്ടിൽ codemod പ്രവർത്തിപ്പിക്കുക; `./src`ൽ അല്ല, കാരണം ഇത് കൂടാതെ മാറ്റിയെഴുതുകയും ചെയ്യുന്നു
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod മിക്ക പേരുമാറ്റങ്ങളും കൈകാര്യം ചെയ്യും. നിങ്ങൾ ശ്രദ്ധിക്കുന്നവ ഇവയാണ്:

- **Stdio ഇംപോർട്ടുകൾ ഒരു സബ്‌പാത്തിലേക്ക് മാറുന്നു**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ഇതാകുന്നു
  `@modelcontextprotocol/client/stdio`.
- **വേരിയാഡിക് `server.tool()` നീക്കം ചെയ്തിരിക്കുന്നു**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). ഉപയോഗിക്കുക `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ഇപ്പോൾ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). പ്രാദേശിക പരാജയങ്ങൾ `SdkError`ആണ്, HTTP പരാജയങ്ങൾ
  `SdkHttpError` ടൈപ്പ് ചെയ്ത `.status`.

## സ്റ്റെപ്പ് 2: അപ്‌ഗ്രേഡ് മാത്രം ചെയ്താൽ ഇപ്പോഴും 2025-11-25 തന്നെയാണ് സംസാരിക്കുക

പാക്കേജുകൾ മാറ്റിയാലും വയറിലെ പ്രോട്ടോക്കോൾ മാറില്ല. അപ്‌ഗ്രേഡ് ഗൈഡിലെ സ്റ്റെപ്പ് 7 ഇത് പറയുന്നു
(`SKILL.md` L38-44): ഇപ്പോഴും വിളിക്കുന്ന സെർവർ
`server.connect(new StdioServerTransport())` 2025 കാലഘട്ടത്തിലെ ക്ലയന്റുകൾക്കു മാത്രമേ സേവനം നൽകൂ, കൂടാതെ
"2026-07-28-ൽ ഉറപ്പിച്ച ക്ലയന്റിന് അതുമായി ബന്ധിപ്പിക്കാനാവില്ല". ക്ലയന്റ് വശത്ത്,
"ഡിഫോൾട്ടായി `Client.connect()` അതേ 2025-ലെ `initialize` ഹാൻഡ്‌ഷേക്ക് നടത്തുന്നു
v1.x-നെപ്പോലെ, ബൈറ്റ്-പ്രതി-ബൈറ്റ്" (L43-44).

അതിനാൽ കൈകൊണ്ട് നിർമ്മിച്ച ഡിഫോൾട്ട് ക്ലയന്റ് ഇപ്പോഴും പഴയ ക്ലയന്റാണ്:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## സ്റ്റെപ്പ് 3: ക്ലയന്റിൽ ഇത് പ്രവർത്തനക്ഷമമാക്കുക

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
കൂടാതെ `getNegotiatedProtocolVersion()` ഇവിടെയാണ് `client.ts` L1397, L1386.

| `mode` | 2025-മാത്രം പിന്തുണയ്ക്കുന്ന പിയറിനെ നേരിടുമ്പോൾ എന്ത് സംഭവിക്കുന്നു |
| --- | --- |
| ഇല്ലാത്തതോ `'legacy'` (ഡിഫോൾട്ടോ) | പ്രോബ് നടത്തില്ല. `initialize`, v1-ലേതുപോലെ. |
| `'auto'` | പ്രോബ് നടത്തുന്നു `server/discover`, തുടർന്ന് ഇതിലേക്ക് മടങ്ങുന്നു `initialize`. `getProtocolEra()` തിരികെ നൽകുന്നു `'legacy'`. |
| `{ pin: '2026-07-28' }` | ഫോൾബാക്ക് ഇല്ല. `connect()` ഇതോടെ നിരസിക്കുന്നു `SdkError(EraNegotiationFailed)` (L57-58; pin mode-ൽ "ഫോൾബാക്ക് ഇല്ല" എന്ന് `versionNegotiation.ts` L528-530-ൽ പറയുന്നു). |

ഈ ലാബിലെ "നിശ്ശബ്ദ ഡൗൺഗ്രേഡ് പരാജയപ്പെടുന്നു" എന്ന നിയമമാണ് pin വരി; അത് SDK-യിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്നു.

### എന്താണ് `'auto'` കാലഘട്ടത്തിന്റെ തെളിവായി കണക്കാക്കുന്നത്

ഗൈഡിന്റെ പ്രോബ് നയം (L68-89) സ്പെക്കിലെ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
കൂടാതെ
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
പിന്നോട്ടുള്ള പൊരുത്തനിയമങ്ങളുമായി ഒത്തുപോകുന്നു; കൂടാതെ auth സംബന്ധിച്ച് Python SDK 2.3.0-നേക്കാൾ കർശനവുമാണ്:

- **Auth ഒരിക്കലും കാലഘട്ടം തിരഞ്ഞെടുക്കില്ല.** "ഒരു HTTP `401` അല്ലെങ്കിൽ `403` പ്രോബ് നിരസിക്കുന്നത്
  ഒരിക്കലും കാലഘട്ടത്തിന്റെ തെളിവല്ല". `connect()` ഇതോടെ നിരസിക്കുന്നു `SdkHttpError` കോഡ്
  `ClientHttpAuthentication` അല്ലെങ്കിൽ `ClientHttpForbidden`; ഫോൾബാക്ക് നടത്തുന്നില്ല
  (L75-82). സോഴ്‌സിൽ, പ്രോബ് ഇതിനെ ഇങ്ങനെ വർഗ്ഗീകരിക്കുന്നു `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx-ഉം കാലഘട്ടത്തിന്റെ തെളിവല്ല.** ഇതോടെ നിരസിക്കുന്നു
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ടൈംഔട്ടുകൾ ട്രാൻസ്‌പോർട്ടിനെ ആശ്രയിച്ചിരിക്കുന്നു.** stdio-യിൽ, ഇത്ര സമയത്തിനുള്ളിൽ മറുപടി ലഭിക്കാത്തത് `timeoutMs`
  പഴയ പതിപ്പാണെന്ന് അർത്ഥമാക്കുന്നു; അതിനാൽ ക്ലയന്റ് ഫോൾബാക്ക് ചെയ്യുന്നു. HTTP-യിൽ, ഇതോടെ നിരസിക്കുന്നു
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ഇത്
  `versionNegotiation.ts` L53-ലാണ്.
- **stdio പ്രോബ് ഒരു സഹോദര പ്രോസസ്സിൽ പ്രവർത്തിക്കുന്നു.** ൽ `StdioClientTransport`,
  SDK ഒരു ഹ്രസ്വകാല രണ്ടാം പ്രോസസ്സിൽ നിന്ന് പ്രോബ് നടത്തുന്നു. നിങ്ങളുടെ സെഷന്റെ സ്വന്തം പ്രോസസ്സ്
  ഒരിക്കലും കാണുന്നില്ല `server/discover` (L91-98). rmcp സെർവറുകൾ പുറത്തുകടക്കുന്നതിനാലാണ് ഗൈഡ് ഈ കാരണം പറയുന്നത്
  ഇതിന് മുമ്പ് വരുന്ന ഏതൊരു അഭ്യർത്ഥനയും `initialize`ആയതിനാൽ TypeScript വയർ
  ഫോൾബാക്കിന്റെ റെക്കോർഡിംഗിൽ ഈ ലാബിന്റെ Python ട്രേസ് കാണിക്കുന്ന രീതിയിൽ പ്രോബ് കാണിക്കില്ല
  സഹോദര പ്രോസസ്സ് റെക്കോർഡ് ചെയ്യുക, അല്ലെങ്കിൽ പരിശോധിക്കുക `getProtocolEra()`.

ഡിഫോൾട്ടായി ഉപയോഗിക്കരുതെന്നും ഗൈഡ് പറയുന്നു `'auto'`: ഓരോ invocation-ലും spawn ചെയ്യുന്ന CLI
കൂടാതെ ഡീബഗ്ഗിംഗ് ടൂളുകളും; കാരണം പ്രോബ് റെക്കോർഡ് ചെയ്ത ട്രാൻസ്‌ക്രിപ്റ്റുകൾ മാറ്റുന്നു (L118-123).

## സ്റ്റെപ്പ് 4: സെർവറിൽ രണ്ട് കാലഘട്ടങ്ങളെയും സേവിക്കുക

ൽ നിർമ്മിച്ച സെർവറിന് `McpServer` മാറ്റമില്ല. അതിന്റെ എൻട്രി പോയിന്റിനാണ് മാറ്റം.

**Stdio.** ഇത് മാറ്റി `await server.connect(new StdioServerTransport())` ഇതുപയോഗിക്കുക
`serveStdio(() => buildServer())` ൽ നിന്ന് `@modelcontextprotocol/server/stdio`
(L197-213). നിരസിക്കാൻ `{ legacy: 'reject' }` കൈമാറുക; 2025 കാലഘട്ടത്തിലെ തുടക്കങ്ങൾ തടയാൻ. ഈ
ഓപ്ഷൻ ഇങ്ങനെ പ്രഖ്യാപിച്ചിരിക്കുന്നു `legacy?: 'serve' | 'reject'` ൽ
`packages/server/src/server/serveStdio.ts` L98-ൽ, കൂടാതെ `serveStdio` L375-ലാണ്.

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
(L138-155; `createMcpHandler.ts` L682). ഇതിന്റെ ഡിഫോൾട്ട് `legacy: 'stateless'`
സെഷനുകളില്ലാതെ 2025 കാലഘട്ടത്തിലെ അഭ്യർത്ഥനകൾക്ക് സേവനം നൽകുന്നു, കൂടാതെ `'reject'` അവ നിരസിക്കുന്നു
(`createMcpHandler.ts` L168). Node-ൽ, ഇത് ഒരിക്കൽ ഇതുപയോഗിച്ച് റാപ്പ് ചെയ്യുക `toNodeHandler(handler)`
ൽ നിന്ന് `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). സെഷനുള്ള v1 HTTP സെർവർ ഉണ്ടെങ്കിൽ, 2025 ട്രാഫിക് ഇതിലേക്ക് റൂട്ട് ചെയ്യുക
`isLegacyRequest(request)` ഇതിന് മുന്നിൽ `{ legacy: 'reject' }` ഹാൻഡ്‌ലർ
(L157-174).

SDK-യുടെ സ്വന്തം
[ഇരുകാലഘട്ട ഉദാഹരണം](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
രണ്ടും കാണിക്കുന്നു: `serveStdio(buildServer)` (`server.ts` L47) കൂടാതെ
`createMcpHandler(buildServer)` (`server.ts` L50), ഇതുമായി ബന്ധിപ്പിക്കുന്ന ക്ലയന്റിനൊപ്പം
ഒരിക്കൽ `mode: 'legacy'` ഒരിക്കൽ `mode: 'auto'` (`client.ts` L24-43).

## സ്റ്റെപ്പ് 5: പങ്കിട്ട ട്രാൻസ്‌ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക

ഈ [സ്റ്റേറ്റ്ലെസ് കോർ പാഠത്തിന്റെ TypeScript പരിഹാരം](../../17-stateless-core/solution/typescript/README.md)
ഇതിനകം ഉപയോഗിക്കുന്നു `serveStdio(..., { legacy: 'reject' })` കൂടാതെ
`createMcpHandler(..., { legacy: 'reject' })` പാക്കേജുകൾ 2.4.0-ൽ ഉറപ്പിച്ചിരിക്കുന്നു
കൂടാതെ Node അഡാപ്റ്റർ 2.1.2-ലാണ്. Node.js 26.14.0-യും Python 3.13.17-ഉം ഉപയോഗിക്കുക. ഇതിൽ നിന്ന്
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

പ്രതീക്ഷിക്കുക `Ran 1 test` കൂടാതെ `OK`. `npm test` ഈ ട്രാൻസ്‌ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുന്നു
പാഠത്തിന്റെ സ്വന്തം `test_protocol.py`ന് ശേഷം, സാമ്പിൾ CI പ്രവർത്തനങ്ങൾ `npm test`. ടെസ്റ്റ്
പങ്കിട്ടത് വീണ്ടും പ്ലേ ചെയ്യുന്നു
[വയർ ട്രാൻസ്‌ക്രിപ്റ്റ്](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), അതേ ട്രാൻസ്‌ക്രിപ്റ്റ്
മറ്റെല്ലാ ഭാഷകളും വീണ്ടും പ്ലേ ചെയ്യുന്നത്.

### അറിയപ്പെട്ട പ്രശ്നം: SDK 2.4.0 stdio-യിൽ, തുറക്കുന്ന സമയത്ത് മാത്രമാണ് പതിപ്പ് പരിശോധിക്കുന്നത്

അഭ്യർത്ഥിച്ച പതിപ്പ് ഒരു സെർവർ നടപ്പിലാക്കിയിട്ടില്ലെങ്കിൽ, അത്
**നിർബന്ധമായും** ഇതോടെ പ്രതികരിക്കണമെന്നും, "സെർവർ `UnsupportedProtocolVersionError`ഓരോ അഭ്യർത്ഥനയും സ്വതന്ത്രമായി സ്വീകരിക്കുകയോ നിരസിക്കുകയോ ചെയ്യുന്നു" എന്നും സ്പെക്ക് പറയുന്നു
"
([പ്രോട്ടോക്കോൾ പതിപ്പ് ചർച്ച](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0-ൽ, `serveStdio` ആരംഭ സന്ദേശങ്ങളെ മാത്രമാണ് വർഗ്ഗീകരിക്കുന്നത്. ആദ്യത്തെ
ആധുനിക അഭ്യർത്ഥന ഇതല്ലെങ്കിൽ `server/discover`, കണക്ഷൻ ഉറപ്പിക്കപ്പെടുന്നു
തുടർന്നുള്ള അഭ്യർത്ഥനകൾ പതിപ്പ് പരിശോധനയില്ലാതെ നേരിട്ട് സെർവറിലെത്തുന്നു. ട്രാൻസ്‌ക്രിപ്റ്റിലെ
ഘട്ടം `unsupported-version` ന് ശേഷം ഇത് കണ്ടെത്തി `tools/list` ൽ
`2026-07-28`, `tools/list` എന്ന് അവകാശപ്പെട്ട `1900-01-01` ഫലം തിരികെ നൽകി; പകരം
ന്റെ `-32022`. ഓരോ അഭ്യർത്ഥനയും പരിശോധിക്കുന്നതിനാൽ HTTP ഹാൻഡ്‌ലറെ ഇത് ബാധിക്കില്ല.

പാഠത്തിലെ സെർവർ ചെറിയൊരു `VersionCheckedStdio`
ട്രാൻസ്‌പോർട്ട് ഉപയോഗിച്ച് ഇതിന് പരിഹാരം കാണുന്നു; അത് ഇതിലൂടെ കൈമാറുന്നു `serveStdio`ന്റെ `transport` ഓപ്ഷനിലേക്ക്. ട്രാൻസ്‌പോർട്ട്
പിന്തുണയ്ക്കാത്ത പതിപ്പ് അവകാശപ്പെടുന്ന ഏത് അഭ്യർത്ഥനയ്ക്കും ഇതോടെ മറുപടി നൽകുന്നു `-32022` കൂടാതെ
`supported` യും `requested` മൂല്യങ്ങളും കൈകാര്യം ചെയ്യുന്നു; മറ്റെല്ലാം തുടർന്നു കൈമാറുന്നു. നീക്കം ചെയ്യുക
ഒരു SDK പതിപ്പ് എല്ലാ stdio അഭ്യർത്ഥനകളും പരിശോധിക്കാൻ തുടങ്ങുമ്പോൾ ഇത്. **സ്ഥിരീകരിക്കാത്തത്:** ഒരു
പിന്നീടുള്ള SDK പതിപ്പ് ഇത് പരിഹരിക്കുന്നുണ്ടോ എന്നത്. ഈ
കോഴ്‌സിൽ നിന്ന് upstream പ്രശ്നം ഒന്നും ഫയൽ ചെയ്തിട്ടില്ല.

## സ്റ്റെപ്പ് 6: പഴയ-പിയർ അഭ്യാസം പ്രവർത്തിപ്പിക്കുക

ഈ [TypeScript പഴയ-പിയർ പരിഹാരം](../solution/typescript/README.md) പ്രവർത്തിപ്പിക്കുന്നു
`@modelcontextprotocol/client` അതേ ഫ്രീസ് ചെയ്ത Python പിയറുകൾക്കെതിരെ 2.4.0
Python പരിഹാരത്തെപ്പോലെ, വയറിലെ എല്ലാ സന്ദേശങ്ങളും രേഖപ്പെടുത്തുന്നു. Node.js ഉപയോഗിക്കുക
26.14.0-യും Python 3.10-ഉം അതിനുശേഷമുള്ള പതിപ്പും. ഇതിൽ നിന്ന്
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

പ്രതീക്ഷിക്കുക `tests 30` കൂടാതെ `pass 30`. സ്റ്റെപ്പ് 3-ലെ മോഡ് പട്ടിക ടെസ്റ്റുകൾ സ്ഥിരീകരിക്കുന്നു:
`'auto'` 2026-07-28 പിയറിനെ നേരിടുമ്പോൾ ആധുനിക നിലയിൽ തുടരുന്നു; എല്ലാ പഴയ പ്രോബ് മറുപടികൾക്കും `initialize`
ലേക്ക് മടങ്ങുന്നു; കൂടാതെ `{ pin: '2026-07-28' }` ഇതോടെ നിരസിക്കുന്നു
`EraNegotiationFailed` ന് മുമ്പ് `initialize`. സ്റ്റെപ്പ് 3-ലെ ബുള്ളറ്റുകളിൽ വ്യക്തമാക്കാത്ത ഈ വിശദാംശങ്ങളും അവർ നിരീക്ഷിച്ചു:
സ്റ്റെപ്പ് 3-ൽ വിശദീകരിക്കാത്തവ:

- **സഹോദര പ്രോബ് നിങ്ങളുടെ സ്വന്തം ട്രേസിൽ നിന്ന് കാലഘട്ടത്തെ മറയ്ക്കുന്നു.** ഉപയോഗിക്കുമ്പോൾ
  `StdioClientTransport`, സെഷന്റെ ട്രേസിൽ `server/discover`ഇല്ല; അതിനാൽ അതിന്
  തെളിയിക്കാനാവില്ല `2026-07-28` ന്റെ ശൂന്യ സബ്‌ക്ലാസ്
  `StdioClientTransport` സെഷന്റെ സ്വന്തം പ്രോസസ്സിൽ പ്രോബ് നടത്തുന്നു; അവിടെ നിങ്ങൾക്ക്
  അത് രേഖപ്പെടുത്താം.
- **403, `InsufficientScopeError`.** ആയി പുറത്തുവരാം
  `SdkHttpError(ClientHttpForbidden)`ഒറ്റപ്പെട്ട 403 നൽകുന്നത്
  `error="insufficient_scope"` , എന്നാൽ
  `InsufficientScopeError`ഉള്ള 403-ഉം OAuth provider ഇല്ലാത്തതും നൽകുന്നത് `SdkError`; അത് ഒരു പിശകല്ല
  `initialize`.
- **stdio-യിൽ, probe-യിലെ അനുമതി പിശക് ഏത് കാലഘട്ടമാണെന്ന് നിർണയിക്കുന്നു.** എങ്കിൽ
  probe-ന് ലഭിക്കുന്നത് `-32010`, `'auto'` അതിനെ പഴയ രീതിയിലേതായി കണ്ട് അയയ്ക്കുന്നു `initialize`.
  പിൻ മോഡ് ഉപയോഗിക്കുക, അല്ലെങ്കിൽ പരിഹാരത്തിന്റെ
  `refusePermissionFallback()` ചെയ്യുന്നതുപോലെ fallback സ്വയം നിരസിക്കുക. ആ നിയന്ത്രണം ഈ ലാബിന്റെ പരിശീലനമാണ്,
  സ്പെസിഫിക്കേഷനിലെ നിയമമല്ല.
- **ഔട്ട്പുട്ട് പരിശോധനയ്ക്ക് `listTools()` ആദ്യം വേണം.** `callTool()` നിരസിക്കുന്നു
  ടൂളിന്റെ `outputSchema`-നെ ലംഘിക്കുന്ന ഘടനാപരമായ ഉള്ളടക്കം, രണ്ട് കാലഘട്ടങ്ങളിലും; എന്നാൽ
  മുമ്പ് `listTools()` സ്കീമ കാഷെ ചെയ്തിട്ടുണ്ടെങ്കിൽ മാത്രം.

തിരികെ പോകുക [പാഠത്തിന്റെ അവലോകനത്തിലേക്ക്](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->