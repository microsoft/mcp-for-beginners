# TypeScript ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ

> ಈ ಪಾಠವು [MCP ವಿವರಣೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಕಾರ್ಡ್ ಬಳಸಿ TypeScript MCP ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅನ್ನು v1
`@modelcontextprotocol/sdk` ಪ್ಯಾಕೇಜ್‌ನಿಂದ (2025-11-25 ಮತ್ತು ಅದಕ್ಕೂ ಹಿಂದಿನ ಆವೃತ್ತಿಗಳಿಂದ) v2.4.0
ಮಾಡ್ಯುಲರ್ ಪ್ಯಾಕೇಜ್‌ಗಳಿಗೆ (2026-07-28). ಇಲ್ಲಿನ ಪ್ರತಿಯೊಂದು API ಹೆಸರನ್ನೂ SDK ಮೂಲದ
[v2.4.0 ಟ್ಯಾಗ್‌ಗೆ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ.

> [!IMPORTANT]
> ಹಂತ 5 ಅನ್ನು Node.js 26.14.0 ಮತ್ತು Python 3.13.14 ಬಳಸಿ ನಡೆಸಲಾಗಿದೆ (2026-12-04).
> ಇತರ ಕೋಡ್ ತುಣುಕುಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಿಲ್ಲ. ಅವುಗಳ API ಹೆಸರುಗಳು ಮತ್ತು ಉಲ್ಲೇಖಿತ ವರ್ತನೆ
> ಪ್ರತಿ ವಿಭಾಗದಲ್ಲಿ ಲಿಂಕ್ ಮಾಡಿರುವ ಟ್ಯಾಗ್ ಮಾಡಲಾದ ಮೂಲ ಮತ್ತು ದಸ್ತಾವೇಜುಗಳಿಂದ ಬಂದಿವೆ.

ಎರಡು ಅಧಿಕೃತ ಮಾರ್ಗದರ್ಶಿಗಳು ಇವು:

- [v1.x ನಿಂದ v2 ಗೆ ನವೀಕರಿಸುವುದು](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ಪ್ಯಾಕೇಜ್ ಬದಲಾವಣೆ.
- [2026-07-28 ಪರಿಷ್ಕರಣೆಗೆ ಬೆಂಬಲ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ಪ್ರೋಟೋಕಾಲ್ ಬದಲಾವಣೆ. ಬೇರೆ ರೀತಿಯಲ್ಲಿ ಸೂಚಿಸದ ಹೊರತು, ಕೆಳಗಿನ ಸಾಲಿನ ಸಂಖ್ಯೆಗಳು ಈ ಫೈಲ್‌ಗೆ ಸಂಬಂಧಿಸಿವೆ.

## ಹಂತ 1: v1 ಏಕಶಿಲಾ ಪ್ಯಾಕೇಜ್‌ನಿಂದ ಹೊರಬನ್ನಿ

v1 ಎಲ್ಲವನ್ನೂ `@modelcontextprotocol/sdk`ನಲ್ಲಿ ಒದಗಿಸಿತ್ತು. v2 ಅದನ್ನು ವಿಭಜಿಸುತ್ತದೆ:

| ಪ್ಯಾಕೇಜ್ | ಆವೃತ್ತಿ | ಅದರಿಂದ ಏನನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳುತ್ತೀರಿ |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio ಅನ್ನು `./stdio` ಉಪಮಾರ್ಗದಲ್ಲಿ ಪಡೆಯಬಹುದು: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio ಅನ್ನು `./stdio` ಉಪಮಾರ್ಗದಲ್ಲಿ ಪಡೆಯಬಹುದು: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` ಸ್ಥಿರಾಂಕಗಳು. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node ಅಡಾಪ್ಟರ್‌ನ ಆವೃತ್ತಿ ಕ್ರಮ ಪ್ರತ್ಯೇಕವಾಗಿದೆ. |

ಪ್ಯಾಕೇಜ್‌ನ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ codemod ಚಲಾಯಿಸಿ; `./src`ನಲ್ಲಿ ಅಲ್ಲ, ಏಕೆಂದರೆ ಅದು
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

ಅದನ್ನೂ ಮರುಬರೆಯುತ್ತದೆ. codemod ಹೆಚ್ಚಿನ ಮರುಹೆಸರಿಸುವಿಕೆಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. ನೀವು ಗಮನಿಸುವ ಬದಲಾವಣೆಗಳು:

- **Stdio ಆಮದುಗಳು ಉಪಮಾರ್ಗಕ್ಕೆ ಸ್ಥಳಾಂತರಗೊಳ್ಳುತ್ತವೆ**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ಇದಾಗುತ್ತದೆ
  `@modelcontextprotocol/client/stdio`.
- **variadic `server.tool()` ತೆಗೆದುಹಾಕಲಾಗಿದೆ**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). ಬಳಸಿ `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ಈಗ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). ಸ್ಥಳೀಯ ವೈಫಲ್ಯಗಳು `SdkError`ಆಗಿರುತ್ತವೆ, ಮತ್ತು HTTP ವೈಫಲ್ಯಗಳು
  `SdkHttpError` ಟೈಪ್ ಮಾಡಿದ `.status`.

## ಹಂತ 2: ನವೀಕರಣ ಮಾತ್ರ ಮಾಡಿದರೂ 2025-11-25 ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ

ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸುವುದರಿಂದ ವೈರ್ ಪ್ರೋಟೋಕಾಲ್ ಬದಲಾಗುವುದಿಲ್ಲ. ನವೀಕರಣ ಮಾರ್ಗದರ್ಶಿಯ ಹಂತ 7 ಇದನ್ನು ಹೇಳುತ್ತದೆ
(`SKILL.md` L38-44): ಇನ್ನೂ ಕರೆ ಮಾಡುವ ಸರ್ವರ್
`server.connect(new StdioServerTransport())` 2025ರ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಮಾತ್ರ ಸೇವೆ ಒದಗಿಸುತ್ತದೆ, ಮತ್ತು
“2026-07-28ಕ್ಕೆ ಹೊಂದಿಸಲಾದ ಕ್ಲೈಂಟ್ ಅದಕ್ಕೆ ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ.” ಕ್ಲೈಂಟ್ ಭಾಗದಲ್ಲಿ,
“ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ `Client.connect()` v1.x‌ನಂತೆಯೇ 2025ರ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅನ್ನು
ಅಕ್ಷರಶಃ ಅದೇ ರೀತಿಯಲ್ಲಿ ನಡೆಸುತ್ತದೆ” (L43-44).

ಆದ್ದರಿಂದ ಕೈಯಿಂದ ನಿರ್ಮಿಸಿದ ಪೂರ್ವನಿಯೋಜಿತ ಕ್ಲೈಂಟ್ ಇನ್ನೂ ಹಳೆಯ ಕ್ಲೈಂಟ್ ಆಗಿರುತ್ತದೆ:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ಹಂತ 3: ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ಆಯ್ಕೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ

ಸೇರಿಸಿ `versionNegotiation` ಕ್ಲೈಂಟ್ ಆಯ್ಕೆಗಳಿಗೆ (L47-58;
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

`VersionNegotiationMode` ಇದೆ `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ಮತ್ತು `getNegotiatedProtocolVersion()` ಇಲ್ಲಿವೆ `client.ts` L1397 ಮತ್ತು L1386.

| `mode` | 2025 ಮಾತ್ರ ಬೆಂಬಲಿಸುವ ಪಿಯರ್‌ಗೆ ಎದುರಾದಾಗ ಏನಾಗುತ್ತದೆ |
| --- | --- |
| ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ `'legacy'` (ಪೂರ್ವನಿಯೋಜಿತವಾಗಿದ್ದರೆ) | ಪರಿಶೀಲನೆ ಇಲ್ಲ. `initialize`, v1‌ನಲ್ಲಿರುವಂತೆ. |
| `'auto'` | ಪರಿಶೀಲಿಸುತ್ತದೆ `server/discover`, ನಂತರ ಇದಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ `initialize`. `getProtocolEra()` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `'legacy'`. |
| `{ pin: '2026-07-28' }` | ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ. `connect()` ಇದರೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ `SdkError(EraNegotiationFailed)` (L57-58; “ಪಿನ್ ಮೋಡ್‌ನಲ್ಲಿ ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ” ಎಂಬುದು `versionNegotiation.ts` L528-530ರಲ್ಲಿ). |

ಪಿನ್ ಸಾಲು ಈ ಪ್ರಯೋಗದ “ಗಮನಕ್ಕೆ ಬಾರದ ಡೌನ್‌ಗ್ರೇಡ್ ವಿಫಲವಾಗುತ್ತದೆ” ಎಂಬ ನಿಯಮವಾಗಿದ್ದು, SDKಯಲ್ಲೇ ಅಳವಡಿಸಲಾಗಿದೆ.

### ಯಾವುದನ್ನು `'auto'` ಯುಗದ ಸಾಕ್ಷ್ಯವೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ

ಮಾರ್ಗದರ್ಶಿಯ ಪರಿಶೀಲನಾ ನೀತಿ (L68-89) ವಿವರಣೆಯಲ್ಲಿನ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ಮತ್ತು
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
ಹಿಂದಿನ ಆವೃತ್ತಿಗಳ ಹೊಂದಾಣಿಕೆಯ ನಿಯಮಗಳಿಗೆ ಹೊಂದುತ್ತದೆ; ದೃಢೀಕರಣದ ವಿಷಯದಲ್ಲಿ ಇದು Python SDK 2.3.0ಗಿಂತ ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ:

- **ದೃಢೀಕರಣವು ಎಂದಿಗೂ ಯುಗವನ್ನು ಆಯ್ಕೆ ಮಾಡುವುದಿಲ್ಲ.** “HTTP `401` ಅಥವಾ `403` ಪರಿಶೀಲನೆಯನ್ನು ತಿರಸ್ಕರಿಸುವುದು
  ಎಂದಿಗೂ ಯುಗದ ಸಾಕ್ಷ್ಯವಲ್ಲ.” `connect()` ಇದರಿಂದ ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಅದರ `SdkHttpError` ಕೋಡ್
  `ClientHttpAuthentication` ಅಥವಾ `ClientHttpForbidden`ಆಗಿರುತ್ತದೆ, ಮತ್ತು ಹಿಂತಿರುಗುವುದಿಲ್ಲ
  (L75-82). ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ, ಪರಿಶೀಲನೆಯು ಅದನ್ನು ಹೀಗೆ ವರ್ಗೀಕರಿಸುತ್ತದೆ: `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx ಕೂಡ ಯುಗದ ಸಾಕ್ಷ್ಯವಲ್ಲ.** ಇದರೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ಕಾಲಾವಧಿ ಮೀರಿದಾಗುವಿಕೆ ಸಾರಿಗೆಯ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ.** stdioಯಲ್ಲಿ, `timeoutMs`
  ಒಳಗೆ ಉತ್ತರ ಬರದಿದ್ದರೆ ಹಳೆಯ ಆವೃತ್ತಿ ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಕ್ಲೈಂಟ್ ಹಿಂತಿರುಗುತ್ತದೆ. HTTPಯಲ್ಲಿ, ಇದರೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ಇದೆ
  `versionNegotiation.ts` L53ರಲ್ಲಿ.
- **stdio ಪರಿಶೀಲನೆಯು ಸಹೋದರ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ನಡೆಯುತ್ತದೆ.** ನಲ್ಲಿ `StdioClientTransport`,
  SDK ಅಲ್ಪಾವಧಿಯ ಎರಡನೇ ಪ್ರಕ್ರಿಯೆಯಿಂದ ಪರಿಶೀಲಿಸುತ್ತದೆ. ನಿಮ್ಮ ಸೆಷನ್‌ನ ಸ್ವಂತ ಪ್ರಕ್ರಿಯೆಯು
  ಎಂದಿಗೂ ಕಾಣುವುದಿಲ್ಲ `server/discover` (L91-98). ಮಾರ್ಗದರ್ಶಿಯ ಕಾರಣ: ಮೊದಲು ಬರುವ ಯಾವುದೇ ವಿನಂತಿಗೆ rmcp ಸರ್ವರ್‌ಗಳು ನಿರ್ಗಮಿಸುತ್ತವೆ
  ಗಿಂತ ಮೊದಲು `initialize`. ಆದ್ದರಿಂದ TypeScript‌ನ ವೈರ್
  ದಾಖಲೆಯಲ್ಲಿ ಹಿಂತಿರುಗುವಿಕೆಯು ಈ ಪ್ರಯೋಗದ Python ಟ್ರೇಸ್‌ನಂತೆ ಪರಿಶೀಲನೆಯನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.
  ಸಹೋದರ ಪ್ರಕ್ರಿಯೆಯನ್ನು ದಾಖಲಿಸಿ, ಅಥವಾ ಪರಿಶೀಲಿಸಿ `getProtocolEra()`.

ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ `'auto'`ಬಳಸದಿರುವವರು ಯಾರೆಂದು ಮಾರ್ಗದರ್ಶಿ ಹೇಳುತ್ತದೆ: ಪ್ರತಿ ಆಹ್ವಾನಕ್ಕೂ ಪ್ರಕ್ರಿಯೆ ಆರಂಭಿಸುವ CLI
ಮತ್ತು ಡೀಬಗ್ ಮಾಡುವ ಉಪಕರಣಗಳು; ಏಕೆಂದರೆ ಪರಿಶೀಲನೆಯು ದಾಖಲಾದ ಸಂಭಾಷಣೆಗಳನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ (L118-123).

## ಹಂತ 4: ಸರ್ವರ್‌ನಲ್ಲಿ ಎರಡೂ ಯುಗಗಳಿಗೆ ಸೇವೆ ಒದಗಿಸಿ

ನಲ್ಲಿ ನಿರ್ಮಿಸಲಾದ ಸರ್ವರ್ `McpServer` ಬದಲಾಗುವುದಿಲ್ಲ. ಅದರ ಪ್ರವೇಶ ಬಿಂದು ಬದಲಾಗುತ್ತದೆ.

**Stdio.** ಇದನ್ನು ಬದಲಾಯಿಸಿ `await server.connect(new StdioServerTransport())` ಇದರೊಂದಿಗೆ
`serveStdio(() => buildServer())` ಇಂದ `@modelcontextprotocol/server/stdio`
(L197-213). ನಿರಾಕರಿಸಲು `{ legacy: 'reject' }` ಬಳಸಿ; ಇದರಿಂದ 2025ರ ಸಂಪರ್ಕ ಆರಂಭಗಳನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. ಈ
ಆಯ್ಕೆಯನ್ನು `legacy?: 'serve' | 'reject'` ಎಂದು ಘೋಷಿಸಲಾಗಿದೆ
`packages/server/src/server/serveStdio.ts` L98ರಲ್ಲಿ, ಮತ್ತು `serveStdio` L375ರಲ್ಲಿ ಇದೆ.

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

**HTTP.** ಬಳಸಿ `createMcpHandler(factory)` ಇಂದ `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). ಇದರ ಪೂರ್ವನಿಯೋಜಿತ ವರ್ತನೆ `legacy: 'stateless'`
ಸೆಷನ್‌ಗಳಿಲ್ಲದೆ 2025ರ ವಿನಂತಿಗಳಿಗೆ ಸೇವೆ ಒದಗಿಸುತ್ತದೆ, ಮತ್ತು `'reject'` ಅವುಗಳನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ
(`createMcpHandler.ts` L168). Nodeನಲ್ಲಿ, ಇದನ್ನು ಒಮ್ಮೆ ಸುತ್ತುವರಿಯಿರಿ `toNodeHandler(handler)`
ಇಂದ `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). ಸೆಷನ್ ಹೊಂದಿರುವ v1 HTTP ಸರ್ವರ್ ಇದ್ದರೆ, 2025ರ ಟ್ರಾಫಿಕ್ ಅನ್ನು ಅದಕ್ಕೆ ಕಳುಹಿಸಲು ಇದನ್ನು
`isLegacyRequest(request)` ಒಂದು `{ legacy: 'reject' }` ಹ್ಯಾಂಡ್ಲರ್‌ನ ಮುಂದೆ
(L157-174).

SDKಯದೇ ಆದ
[ಎರಡೂ ಯುಗಗಳ ಉದಾಹರಣೆ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ಎರಡನ್ನೂ ತೋರಿಸುತ್ತದೆ: `serveStdio(buildServer)` (`server.ts` L47) ಮತ್ತು
`createMcpHandler(buildServer)` (`server.ts` L50), ಸಂಪರ್ಕಿಸುವ ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ
ಒಮ್ಮೆ `mode: 'legacy'` ಮತ್ತು ಮತ್ತೊಮ್ಮೆ `mode: 'auto'` (`client.ts` L24-43).

## ಹಂತ 5: ಹಂಚಿಕೆಯ ಸಂಭಾಷಣಾ ದಾಖಲೆಯನ್ನು ಚಲಾಯಿಸಿ

ಈ [ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಪಾಠದ TypeScript ಪರಿಹಾರವು](../../17-stateless-core/solution/typescript/README.md)
ಈಗಾಗಲೇ ಬಳಸುತ್ತದೆ `serveStdio(..., { legacy: 'reject' })` ಮತ್ತು
`createMcpHandler(..., { legacy: 'reject' })` ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು 2.4.0ಕ್ಕೆ ನಿಗದಿಪಡಿಸಿದೆ
ಮತ್ತು Node ಅಡಾಪ್ಟರ್ ಅನ್ನು 2.1.2ಕ್ಕೆ ನಿಗದಿಪಡಿಸಿದೆ. Node.js 26.14.0 ಮತ್ತು Python 3.13.17 ಬಳಸಿ. ಇದರಿಂದ
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ನಿರೀಕ್ಷಿಸಿ `Ran 1 test` ಮತ್ತು `OK`. `npm test` ಪಾಠದ ಸ್ವಂತ
ನಂತರ ಈ ಸಂಭಾಷಣಾ ದಾಖಲೆಯನ್ನು ಚಲಾಯಿಸುತ್ತದೆ `test_protocol.py`, ಮತ್ತು ಮಾದರಿ CI ಚಲಾವಣೆಗಳು `npm test`. ಪರೀಕ್ಷೆಯು
ಹಂಚಿಕೊಂಡಿರುವ
[ವೈರ್ ಸಂಭಾಷಣಾ ದಾಖಲೆಯನ್ನು](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)ಮರುಚಲಾಯಿಸುತ್ತದೆ;
ಇತರ ಎಲ್ಲ ಭಾಷೆಗಳೂ ಮರುಚಲಾಯಿಸುವ ಅದೇ ದಾಖಲೆಯನ್ನು.

### ತಿಳಿದಿರುವ ಸಮಸ್ಯೆ: SDK 2.4.0 stdio ತೆರೆಯುವಾಗ ಮಾತ್ರ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ

ಸರ್ವರ್ ವಿನಂತಿಸಿದ ಆವೃತ್ತಿಯನ್ನು ಅಳವಡಿಸದಿದ್ದರೆ, ಅದು
**ಕಡ್ಡಾಯವಾಗಿ** ಇದರೊಂದಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸಬೇಕು ಎಂದು ವಿವರಣೆ ಹೇಳುತ್ತದೆ `UnsupportedProtocolVersionError`, ಮತ್ತು “ಸರ್ವರ್
ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ವೀಕರಿಸುತ್ತದೆ ಅಥವಾ ತಿರಸ್ಕರಿಸುತ್ತದೆ” ಎಂದು ಹೇಳುತ್ತದೆ
([ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯ ಮಾತುಕತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0ನಲ್ಲಿ, `serveStdio` ಆರಂಭಿಕ ಸಂದೇಶಗಳನ್ನು ಮಾತ್ರ ವರ್ಗೀಕರಿಸುತ್ತದೆ. ನಂತರದ
ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯು `server/discover`ಆಗಿರದಿದ್ದರೆ, ಸಂಪರ್ಕವನ್ನು ಅದೇ ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡಲಾಗುತ್ತದೆ
ಮತ್ತು ನಂತರದ ವಿನಂತಿಗಳು ಆವೃತ್ತಿ ಪರಿಶೀಲನೆಯಿಲ್ಲದೆ ನೇರವಾಗಿ ಸರ್ವರ್‌ಗೆ ಹೋಗುತ್ತವೆ. ಸಂಭಾಷಣಾ
ದಾಖಲೆಯ `unsupported-version` ಹಂತವು ಇದನ್ನು ಪತ್ತೆಹಚ್ಚಿತು: ನಂತರ `tools/list` ನಲ್ಲಿ
`2026-07-28`, ಒಂದು `tools/list` ಎಂದು ಹೇಳಿಕೊಂಡಾಗಲೂ `1900-01-01` ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸಿತು;
ಬದಲಿಗೆ `-32022`. ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯನ್ನೂ ಪರಿಶೀಲಿಸುವುದರಿಂದ HTTP ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಈ ಸಮಸ್ಯೆ ಇಲ್ಲ.

ಪಾಠದ ಸರ್ವರ್ ಇದನ್ನು ಸಣ್ಣ `VersionCheckedStdio`
ಸಾರಿಗೆ ಮೂಲಕ ಪರಿಹರಿಸುತ್ತದೆ; ಅದನ್ನು `serveStdio`ನ ಆಯ್ಕೆಯ ಮೂಲಕ `transport` ಒದಗಿಸಲಾಗುತ್ತದೆ. ಆ ಸಾರಿಗೆ
ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯನ್ನು ಹೇಳಿಕೊಳ್ಳುವ ಯಾವುದೇ ವಿನಂತಿಗೆ ಇದರೊಂದಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ `-32022` ಮತ್ತು
`supported` ಮತ್ತು `requested` ಮೌಲ್ಯಗಳನ್ನು, ಉಳಿದ ಎಲ್ಲವನ್ನೂ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ. ಇದನ್ನು ತೆಗೆದುಹಾಕಿ
SDKಯ ಮುಂದಿನ ಬಿಡುಗಡೆಯು ಪ್ರತಿಯೊಂದು stdio ವಿನಂತಿಯನ್ನೂ ಪರಿಶೀಲಿಸಿದಾಗ. **ಪರಿಶೀಲಿಸದ:** ಒಂದು
ನಂತರದ SDK ಬಿಡುಗಡೆಯು ಇದನ್ನು ಸರಿಪಡಿಸುತ್ತದೆಯೇ ಎಂಬುದು. ಈ
ಪಠ್ಯಕ್ರಮದಿಂದ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಸಮಸ್ಯೆಯನ್ನು ದಾಖಲಿಸಿಲ್ಲ.

## ಹಂತ 6: ಹಳೆಯ-ಪಿಯರ್ ಅಭ್ಯಾಸವನ್ನು ಚಲಾಯಿಸಿ

ಈ [ಹಳೆಯ ಪಿಯರ್‌ಗಾಗಿ TypeScript ಪರಿಹಾರವು](../solution/typescript/README.md) ಚಲಾಯಿಸುತ್ತದೆ
`@modelcontextprotocol/client` ಹೆಪ್ಪುಗಟ್ಟಿಸಿದ ಅದೇ Python ಪಿಯರ್‌ಗಳ ವಿರುದ್ಧ 2.4.0 ಅನ್ನು
Python ಪರಿಹಾರದಂತೆ, ಮತ್ತು ವೈರ್‌ನಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ. Node.js
26.14.0 ಮತ್ತು Python 3.10 ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೊಸ ಆವೃತ್ತಿ ಬಳಸಿ. ಇದರಿಂದ
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

ನಿರೀಕ್ಷಿಸಿ `tests 30` ಮತ್ತು `pass 30`.” ಪರೀಕ್ಷೆಗಳು ಹಂತ 3ರ ಮೋಡ್ ಪಟ್ಟಿಯನ್ನು ದೃಢಪಡಿಸುತ್ತವೆ:
`'auto'` 2026-07-28ರ ಪಿಯರ್ ವಿರುದ್ಧ ಆಧುನಿಕವಾಗಿಯೇ ಇರುತ್ತದೆ; ಪ್ರತಿ ಹಳೆಯ-ಆವೃತ್ತಿಯ ಪರಿಶೀಲನಾ ಉತ್ತರಕ್ಕೂ `initialize`
ಗೆ ಹಿಂತಿರುಗುತ್ತದೆ, ಮತ್ತು `{ pin: '2026-07-28' }` ಇದರೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ
`EraNegotiationFailed` ಗಿಂತ ಮೊದಲು `initialize`. ಅವು ಈ ವಿವರಗಳನ್ನೂ ಗಮನಿಸಿವೆ;
ಹಂತ 3ರ ಬುಲೆಟ್‌ಗಳಲ್ಲಿ ಇವುಗಳನ್ನು ವಿವರಿಸಿಲ್ಲ:

- **ಸಹೋದರ ಪ್ರಕ್ರಿಯೆಯ ಪರಿಶೀಲನೆಯು ನಿಮ್ಮ ಸ್ವಂತ ಟ್ರೇಸ್‌ನಿಂದ ಯುಗದ ಮಾಹಿತಿಯನ್ನು ಮರೆಮಾಡುತ್ತದೆ.** ಬಳಸಿದಾಗ
  `StdioClientTransport`, ಸೆಷನ್‌ನ ಟ್ರೇಸ್‌ನಲ್ಲಿ `server/discover`ಇಲ್ಲ; ಆದ್ದರಿಂದ ಅದು
  ಸಾಬೀತುಪಡಿಸಲಾರದು `2026-07-28` ನ ಉಪವರ್ಗವೂ ಖಾಲಿಯಾಗಿದ್ದರೆ
  `StdioClientTransport` ಸೆಷನ್‌ನ ಸ್ವಂತ ಪ್ರಕ್ರಿಯೆಯಲ್ಲೇ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಅಲ್ಲಿ ನೀವು ಅದನ್ನು
  ದಾಖಲಿಸಬಹುದು.
- **403, `InsufficientScopeError`.** ಎಂದು ಹೊರಬರಬಹುದು
  `SdkHttpError(ClientHttpForbidden)`, ಆದರೆ
  `error="insufficient_scope"` ಇದ್ದೂ OAuth ಪೂರೈಕೆದಾರ ಇಲ್ಲದ 403,
  `InsufficientScopeError`ಎಂದು ಹೊರಬರುತ್ತದೆ; ಅದು `SdkError`ಅಲ್ಲ. ಇವೆರಡೂ ಕಳುಹಿಸುವುದಿಲ್ಲ
  `initialize`.
- **stdio ನಲ್ಲಿ, probe ಮೇಲಿನ ಅನುಮತಿ ದೋಷವು ಒಂದು ಯುಗವನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ.** ಒಂದು ವೇಳೆ
  probe ಗೆ `-32010`, `'auto'` ಅದನ್ನು legacy ಎಂದು ಪರಿಗಣಿಸಿ ಕಳುಹಿಸುತ್ತದೆ `initialize`.
  ಪಿನ್ ಮೋಡ್ ಬಳಸಿ, ಅಥವಾ ಪರಿಹಾರವು ಮಾಡುವಂತೆ ನೀವೇ fallback ಅನ್ನು ನಿರಾಕರಿಸಿ
  `refusePermissionFallback()` ಮಾಡುತ್ತದೆ. ಆ ರಕ್ಷಣೆ ಈ ಪ್ರಯೋಗಾಲಯದ ಅಭ್ಯಾಸ, ಆದರೆ
  ಅದು spec ನಿಯಮವಲ್ಲ.
- **ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲನೆಗೆ `listTools()` ಮೊದಲಿಗೆ.** `callTool()` ನಿರಾಕರಿಸುತ್ತದೆ
  ಟೂಲ್‌ನ `outputSchema`ಅನ್ನು ಉಲ್ಲಂಘಿಸುವ ರಚನಾತ್ಮಕ ವಿಷಯವನ್ನು, ಎರಡೂ ಯುಗಗಳಲ್ಲಿಯೂ, ಆದರೆ
  ಹಿಂದಿನ ಒಂದು `listTools()` ಸ್ಕೀಮಾವನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿದ್ದಾಗ ಮಾತ್ರ.

ಮರಳಿ [ಪಾಠದ ಅವಲೋಕನಕ್ಕೆ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->