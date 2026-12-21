# TypeScript ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿಟ್ಟುಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅನ್ನು v1 ರಿಂದ ಸ್ಥಳಾಂತರಿಸಲು ಈ ಮಾರ್ಗದರ್ಶಿ ಬಳಸಿ
`@modelcontextprotocol/sdk` ಪ್ಯಾಕೇಜ್ (2025-11-25 ಮತ್ತು ಅದಕ್ಕೂ ಹಿಂದಿನವು) v2.4.0 ನ
ಮಾಡ್ಯುಲರ್ ಪ್ಯಾಕೇಜ್‌ಗಳಿಗೆ (2026-07-28). ಇಲ್ಲಿನ ಪ್ರತಿಯೊಂದು API ಹೆಸರನ್ನೂ SDK ಮೂಲದ
[v2.4.0 ಟ್ಯಾಗ್](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ಆಧರಿಸಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ.

> [!IMPORTANT]
> ಹಂತ 5 ಅನ್ನು Node.js 26.14.0 ಮತ್ತು Python 3.13.14 ಬಳಸಿ ನಡೆಸಲಾಯಿತು (2026-12-04).
> ಇತರ ಕೋಡ್ ತುಣುಕುಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ನಡೆಸಿಲ್ಲ. ಅವುಗಳ API ಹೆಸರುಗಳು ಮತ್ತು ಉಲ್ಲೇಖಿಸಿದ ವರ್ತನೆ
> ಪ್ರತಿ ವಿಭಾಗದಲ್ಲಿ ಲಿಂಕ್ ಮಾಡಲಾದ ಟ್ಯಾಗ್ ಮಾಡಿದ ಮೂಲ ಮತ್ತು ದಸ್ತಾವೇಜುಗಳಿಂದ ಪಡೆದವು.

ಎರಡು ಅಧಿಕೃತ ಮಾರ್ಗದರ್ಶಿಗಳು:

- [v1.x ನಿಂದ v2 ಗೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವುದು](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ಪ್ಯಾಕೇಜ್ ಬದಲಾವಣೆ.
- [2026-07-28 ಪರಿಷ್ಕರಣೆಗೆ ಬೆಂಬಲ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ಪ್ರೋಟೋಕಾಲ್ ಬದಲಾವಣೆ. ಬೇರೆ ಸೂಚಿಸದ ಹೊರತು, ಕೆಳಗಿನ ಸಾಲು ಸಂಖ್ಯೆಗಳು ಈ ಫೈಲ್‌ಗೇ ಅನ್ವಯಿಸುತ್ತವೆ.

## ಹಂತ 1: v1 ಏಕಶಿಲಾ ಪ್ಯಾಕೇಜ್‌ನಿಂದ ಹೊರಬನ್ನಿ

v1 ಎಲ್ಲವನ್ನೂ ಒಂದೇ `@modelcontextprotocol/sdk`ಯಲ್ಲಿ ಒದಗಿಸಿತ್ತು. v2 ಅದನ್ನು ವಿಭಜಿಸುತ್ತದೆ:

| ಪ್ಯಾಕೇಜ್ | ಆವೃತ್ತಿ | ಅದರಿಂದ ನೀವು ಆಮದು ಮಾಡಿಕೊಳ್ಳುವುದು |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio ಇದರಲ್ಲಿ ಇದೆ `./stdio` ಉಪಮಾರ್ಗ: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio ಇದರಲ್ಲಿ ಇದೆ `./stdio` ಉಪಮಾರ್ಗ: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` ಸ್ಥಿರಾಂಕಗಳು. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node ಅಡಾಪ್ಟರ್‌ಗೆ ತನ್ನದೇ ಆವೃತ್ತಿ ಕ್ರಮವಿದೆ. |

ಕೋಡ್‌ಮಾಡ್ ಅನ್ನು ಪ್ಯಾಕೇಜ್‌ನ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಚಲಾಯಿಸಿ; `./src`ನಲ್ಲಿ ಅಲ್ಲ, ಏಕೆಂದರೆ ಅದು
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

ಹೆಚ್ಚಿನ ಹೆಸರುಬದಲಾವಣೆಗಳನ್ನು ಕೋಡ್‌ಮಾಡ್ ನಿರ್ವಹಿಸುತ್ತದೆ. ನೀವು ಗಮನಿಸುವ ಬದಲಾವಣೆಗಳು:

- **Stdio ಆಮದುಗಳು ಉಪಮಾರ್ಗಕ್ಕೆ ಬದಲಾಗುತ್ತವೆ**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ಇದಾಗುತ್ತದೆ
  `@modelcontextprotocol/client/stdio`.
- **ವೇರಿಯಡಿಕ್ `server.tool()` ತೆಗೆದುಹಾಕಲಾಗಿದೆ**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). ಬಳಸಿ `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ಈಗ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). ಸ್ಥಳೀಯ ವೈಫಲ್ಯಗಳು `SdkError`ಆಗಿರುತ್ತವೆ, ಮತ್ತು HTTP ವೈಫಲ್ಯಗಳು
  `SdkHttpError` ಟೈಪ್ ಮಾಡಿದ `.status`.

## ಹಂತ 2: ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿದರೂ 2025-11-25 ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ

ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸುವುದರಿಂದ wire ಪ್ರೋಟೋಕಾಲ್ ಬದಲಾಗುವುದಿಲ್ಲ. ಅಪ್‌ಗ್ರೇಡ್ ಮಾರ್ಗದರ್ಶಿಯ 7ನೇ ಹಂತದಲ್ಲೂ ಇದನ್ನೇ ಹೇಳಲಾಗಿದೆ
(`SKILL.md` L38-44): ಇನ್ನೂ ಕರೆಯುವ ಸರ್ವರ್
`server.connect(new StdioServerTransport())` 2025ರ ಕಾಲದ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಮಾತ್ರ ಸೇವೆ ಒದಗಿಸುತ್ತದೆ, ಮತ್ತು
"2026-07-28ಕ್ಕೆ ಹೊಂದಿಸಿದ ಕ್ಲೈಂಟ್ ಅದಕ್ಕೆ ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ". ಕ್ಲೈಂಟ್ ಬದಿಯಲ್ಲಿ,
"ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ `Client.connect()` ಅದೇ 2025ರ `initialize` ಹಸ್ತಲಾಘವವನ್ನು
v1.x ನಂತೆಯೇ, ಬೈಟ್‌ಗೆ ಬೈಟ್ ನಿರ್ವಹಿಸುತ್ತದೆ" (L43-44).

ಹೀಗಾಗಿ ಕೈಯಿಂದ ನಿರ್ಮಿಸಿದ ಪೂರ್ವನಿಯೋಜಿತ ಕ್ಲೈಂಟ್ ಇನ್ನೂ ಹಳೆಯ ಕ್ಲೈಂಟ್ ಆಗಿರುತ್ತದೆ:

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

`VersionNegotiationMode` ಇದು `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ಮತ್ತು `getNegotiatedProtocolVersion()` ಇದ್ದಾರೆ `client.ts` L1397 ಮತ್ತು L1386ರಲ್ಲಿ.

| `mode` | 2025-ಕ್ಕೆ ಮಾತ್ರ ಹೊಂದುವ ಪೀರ್ ಎದುರಾದಾಗ ಏನಾಗುತ್ತದೆ |
| --- | --- |
| ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ `'legacy'` (ಪೂರ್ವನಿಯೋಜಿತ) | ಪರಿಶೀಲನೆ ಇಲ್ಲ. `initialize`, v1 ನಲ್ಲಿದ್ದಂತೆಯೇ. |
| `'auto'` | ಪರಿಶೀಲಿಸುತ್ತದೆ `server/discover`, ನಂತರ ಇದಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ `initialize`. `getProtocolEra()` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `'legacy'`. |
| `{ pin: '2026-07-28' }` | ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ. `connect()` ಇದರಿಂದ ತಿರಸ್ಕರಿಸುತ್ತದೆ `SdkError(EraNegotiationFailed)` (L57-58; pin ಮೋಡ್‌ನಲ್ಲಿ "ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ" ಎಂಬುದು `versionNegotiation.ts` L528-530ರಲ್ಲಿ). |

ಈ ಲ್ಯಾಬ್‌ನ "ಮೌನವಾಗಿ ಹಳೆಯ ಮೋಡ್‌ಗೆ ಇಳಿಯುವುದನ್ನು ವಿಫಲಗೊಳಿಸು" ಎಂಬ ನಿಯಮವು SDKಯಲ್ಲೇ ಅಳವಡಿಸಲಾಗಿದೆ.

### ಯಾವುದನ್ನು `'auto'` ಕಾಲಘಟ್ಟದ ಸಾಕ್ಷ್ಯವೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ

ಮಾರ್ಗದರ್ಶಿಯ ಪರಿಶೀಲನಾ ನೀತಿ (L68-89) ನಿರ್ದಿಷ್ಟತೆಯ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ಮತ್ತು
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
ಹಿಂದಿನ ಆವೃತ್ತಿಗಳೊಂದಿಗಿನ ಹೊಂದಾಣಿಕೆ ನಿಯಮಗಳಿಗೆ ಹೊಂದುತ್ತದೆ; ದೃಢೀಕರಣದ ವಿಷಯದಲ್ಲಿ ಇದು Python SDK 2.3.0ಕ್ಕಿಂತ ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ:

- **ದೃಢೀಕರಣವು ಕಾಲಘಟ್ಟವನ್ನು ಎಂದಿಗೂ ಆಯ್ಕೆಮಾಡುವುದಿಲ್ಲ.** "HTTP `401` ಅಥವಾ `403` ಪರಿಶೀಲನೆಯನ್ನು ತಿರಸ್ಕರಿಸುವುದು
  ಕಾಲಘಟ್ಟದ ಸಾಕ್ಷ್ಯವಲ್ಲ". `connect()` ಇದರಿಂದ ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಅದರ `SdkHttpError` ಕೋಡ್
  `ClientHttpAuthentication` ಅಥವಾ `ClientHttpForbidden`ಆಗಿರುತ್ತದೆ, ಮತ್ತು ಹಿಂತಿರುಗುವುದಿಲ್ಲ
  (L75-82). ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ, ಪರಿಶೀಲನೆಯು ಇದನ್ನು ಹೀಗೆ ವರ್ಗೀಕರಿಸುತ್ತದೆ `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx ಪ್ರತಿಕ್ರಿಯೆಯೂ ಕಾಲಘಟ್ಟದ ಸಾಕ್ಷ್ಯವಲ್ಲ.** ಇದರಿಂದ ತಿರಸ್ಕರಿಸುತ್ತದೆ
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ಕಾಲಮೀರಿಕೆಗಳು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಅನ್ನು ಅವಲಂಬಿಸಿವೆ.** stdioದಲ್ಲಿ ಉತ್ತರವು `timeoutMs`
  ಒಳಗೆ ಬಾರದಿದ್ದರೆ, ಅದನ್ನು ಹಳೆಯ ಮೋಡ್ ಎಂದು ಪರಿಗಣಿಸಿ ಕ್ಲೈಂಟ್ ಹಿಂತಿರುಗುತ್ತದೆ. HTTPನಲ್ಲಿ, ಇದರಿಂದ ತಿರಸ್ಕರಿಸುತ್ತದೆ
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ಇದೆ
  `versionNegotiation.ts` L53ರಲ್ಲಿ.
- **stdio ಪರಿಶೀಲನೆಯು ಸಹೋದರ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ನಡೆಯುತ್ತದೆ.** ನಲ್ಲಿ `StdioClientTransport`, SDK
  ಅಲ್ಪಾವಧಿಯ ಎರಡನೇ ಪ್ರಕ್ರಿಯೆಯಿಂದ ಪರಿಶೀಲಿಸುತ್ತದೆ. ನಿಮ್ಮ ಸೆಷನ್‌ನ ಸ್ವಂತ ಪ್ರಕ್ರಿಯೆಯು
  ಎಂದಿಗೂ ನೋಡುವುದಿಲ್ಲ `server/discover` (L91-98). ಮಾರ್ಗದರ್ಶಿ ನೀಡುವ ಕಾರಣ: ಮೊದಲು ಬರುವ ಯಾವುದೇ ವಿನಂತಿಗೆ rmcp ಸರ್ವರ್‌ಗಳು ನಿರ್ಗಮಿಸುತ್ತವೆ
  ಅದಕ್ಕೂ ಮೊದಲು `initialize`. ಆದ್ದರಿಂದ ಹಿಂತಿರುಗುವಿಕೆಯ TypeScript wire
  ರೆಕಾರ್ಡಿಂಗ್‌ನಲ್ಲಿ ಈ ಲ್ಯಾಬ್‌ನ Python ಟ್ರೇಸ್‌ನಂತೆ ಪರಿಶೀಲನೆ ಕಾಣಿಸುವುದಿಲ್ಲ
  . ಸಹೋದರ ಪ್ರಕ್ರಿಯೆಯನ್ನು ರೆಕಾರ್ಡ್ ಮಾಡಿ, ಅಥವಾ ಪರಿಶೀಲಿಸಿ `getProtocolEra()`.

ಯಾರು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ `'auto'`ಬಳಸಬಾರದು ಎಂಬುದನ್ನೂ ಮಾರ್ಗದರ್ಶಿ ಹೇಳುತ್ತದೆ: ಪ್ರತಿ ಆಹ್ವಾನಕ್ಕೂ ಹೊಸ ಪ್ರಕ್ರಿಯೆ ಆರಂಭಿಸುವ CLI
ಮತ್ತು ಡೀಬಗ್ ಮಾಡುವ ಸಾಧನಗಳು; ಏಕೆಂದರೆ ಪರಿಶೀಲನೆಯು ರೆಕಾರ್ಡ್ ಮಾಡಿದ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ (L118-123).

## ಹಂತ 4: ಸರ್ವರ್‌ನಲ್ಲಿ ಎರಡೂ ಕಾಲಘಟ್ಟಗಳಿಗೆ ಸೇವೆ ಒದಗಿಸಿ

ಆಧರಿಸಿ ನಿರ್ಮಿಸಿದ ಸರ್ವರ್‌ನ `McpServer` ಬದಲಾಗುವುದಿಲ್ಲ. ಅದರ ಪ್ರವೇಶ ಬಿಂದು ಮಾತ್ರ ಬದಲಾಗುತ್ತದೆ.

**Stdio.** ಇದನ್ನು ಬದಲಾಯಿಸಿ `await server.connect(new StdioServerTransport())` ಇದರಿಂದ
`serveStdio(() => buildServer())` ಇಂದ `@modelcontextprotocol/server/stdio`
(L197-213). ನಿರಾಕರಿಸಲು `{ legacy: 'reject' }` ಬಳಸಿ. ಈ
ಆಯ್ಕೆಯನ್ನು ಹೀಗೆ ಘೋಷಿಸಲಾಗಿದೆ `legacy?: 'serve' | 'reject'` ನಲ್ಲಿ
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
ಸೆಷನ್‌ಗಳಿಲ್ಲದೆ 2025ರ ಕಾಲದ ವಿನಂತಿಗಳಿಗೆ ಸೇವೆ ಒದಗಿಸುತ್ತದೆ, ಮತ್ತು `'reject'` ಅವುಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ
(`createMcpHandler.ts` L168). Nodeನಲ್ಲಿ, ಇದನ್ನು ಒಮ್ಮೆ ಸುತ್ತಿ ಬಳಸಿ `toNodeHandler(handler)`
ಇಂದ `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). ಸೆಷನ್ ಹೊಂದಿರುವ v1 HTTP ಸರ್ವರ್ ಇದ್ದರೆ, 2025ರ ಟ್ರಾಫಿಕ್ ಅನ್ನು ಇದಕ್ಕೆ ಮಾರ್ಗೀಕರಿಸಿ; ಇದರ ಮುಂದೆ
`isLegacyRequest(request)` ಒಂದು `{ legacy: 'reject' }` ಹ್ಯಾಂಡ್ಲರ್
(L157-174).

SDKಯ ಸ್ವಂತ
[ಎರಡೂ ಕಾಲಘಟ್ಟಗಳ ಉದಾಹರಣೆ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ಎರಡನ್ನೂ ತೋರಿಸುತ್ತದೆ: `serveStdio(buildServer)` (`server.ts` L47) ಮತ್ತು
`createMcpHandler(buildServer)` (`server.ts` L50), ಸಂಪರ್ಕಿಸುವ ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ
ಒಮ್ಮೆ `mode: 'legacy'` ಮತ್ತು ಒಮ್ಮೆ `mode: 'auto'` (`client.ts` L24-43).

## ಹಂತ 5: ಹಂಚಿಕೆಯ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಿ

ಈ [ಸ್ಥಿತಿಯಿಲ್ಲದ ಕೋರ್ ಪಾಠದ TypeScript ಪರಿಹಾರವು](../../17-stateless-core/solution/typescript/README.md)
ಈಗಾಗಲೇ ಬಳಸುತ್ತದೆ `serveStdio(..., { legacy: 'reject' })` ಮತ್ತು
`createMcpHandler(..., { legacy: 'reject' })` ಪ್ಯಾಕೇಜ್‌ಗಳ ಆವೃತ್ತಿಯನ್ನು 2.4.0ಕ್ಕೆ ನಿಗದಿಪಡಿಸಿದೆ
ಹಾಗೂ Node ಅಡಾಪ್ಟರ್‌ನ ಆವೃತ್ತಿ 2.1.2. Node.js 26.14.0 ಮತ್ತು Python 3.13.17 ಬಳಸಿ. ಇಲ್ಲಿಂದ
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ನಿರೀಕ್ಷಿಸಿ `Ran 1 test` ಮತ್ತು `OK`. `npm test` ಈ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ; ಇದರ ನಂತರ
ಪಾಠದ ಸ್ವಂತ `test_protocol.py`ಮತ್ತು ಮಾದರಿ CI ಚಲಾವಣೆಗಳು `npm test`. ಪರೀಕ್ಷೆಯು
ಹಂಚಿಕೆಯ
[wire ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)ಮರುಚಲಾಯಿಸುತ್ತದೆ;
ಇತರ ಎಲ್ಲ ಭಾಷೆಗಳೂ ಮರುಚಲಾಯಿಸುವ ಅದೇ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್.

### ತಿಳಿದಿರುವ ಸಮಸ್ಯೆ: SDK 2.4.0 stdio ಪರಿಶೀಲನೆಯು ತೆರೆಯುವಾಗ ಮಾತ್ರ ಆವೃತ್ತಿಯನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ

ವಿನಂತಿಸಿದ ಆವೃತ್ತಿಯನ್ನು ಸರ್ವರ್ ಅಳವಡಿಸದಿದ್ದರೆ, ಅದು
**ಕಡ್ಡಾಯವಾಗಿ** ಇದರೊಂದಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸಬೇಕು ಎಂದು ನಿರ್ದಿಷ್ಟತೆ ಹೇಳುತ್ತದೆ `UnsupportedProtocolVersionError`, ಮತ್ತು "ಸರ್ವರ್
ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಸ್ವೀಕರಿಸುತ್ತದೆ ಅಥವಾ ನಿರಾಕರಿಸುತ್ತದೆ"
([ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಮಾತುಕತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0ನಲ್ಲಿ, `serveStdio` ಆರಂಭಿಕ ಸಂದೇಶಗಳನ್ನು ಮಾತ್ರ ವರ್ಗೀಕರಿಸುತ್ತದೆ. ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯ ನಂತರ, ಅದು
ಆಗಿರದಿದ್ದರೆ `server/discover`, ಸಂಪರ್ಕವನ್ನು ಅದೇ ಆವೃತ್ತಿಗೆ ಹೊಂದಿಸಲಾಗುತ್ತದೆ
ಮತ್ತು ನಂತರದ ವಿನಂತಿಗಳು ಆವೃತ್ತಿ ಪರಿಶೀಲನೆಯಿಲ್ಲದೆ ನೇರವಾಗಿ ಸರ್ವರ್‌ಗೆ ಹೋಗುತ್ತವೆ. ಈ
ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನ `unsupported-version` ಹಂತದಲ್ಲಿ ಇದು ಪತ್ತೆಯಾಯಿತು: ನಂತರ `tools/list` ನಲ್ಲಿ
`2026-07-28`, ಹೀಗೆ `tools/list` ಎಂದು ಹೇಳಿಕೊಂಡ `1900-01-01` ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸಿತು; ಬದಲಿಗೆ
ಅನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕಿತ್ತು `-32022`. ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯನ್ನೂ ಪರಿಶೀಲಿಸುವುದರಿಂದ HTTP ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಈ ಸಮಸ್ಯೆ ತಟ್ಟುವುದಿಲ್ಲ.

ಪಾಠದ ಸರ್ವರ್ ಇದನ್ನು ಒಂದು ಸಣ್ಣ `VersionCheckedStdio`
ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಬಳಸಿ ಪರಿಹರಿಸುತ್ತದೆ; ಅದನ್ನು `serveStdio`ನ `transport` ಆಯ್ಕೆಯ ಮೂಲಕ ಒದಗಿಸಲಾಗುತ್ತದೆ. ಈ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್
ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯನ್ನು ಹೇಳಿಕೊಳ್ಳುವ ಯಾವುದೇ ವಿನಂತಿಗೆ `-32022` ಮತ್ತು
`supported` ಮೌಲ್ಯಗಳೊಂದಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ; ಉಳಿದೆಲ್ಲವನ್ನು ಹಾಗೆಯೇ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ. ತೆಗೆದುಹಾಕಿ `requested` ಒಮ್ಮೆ SDK ಬಿಡುಗಡೆಯು ಪ್ರತಿಯೊಂದು stdio ವಿನಂತಿಯನ್ನೂ ಪರಿಶೀಲಿಸಲು ಆರಂಭಿಸಿದಾಗ ಅದನ್ನು ತೆಗೆದುಹಾಕಿ.
ಪ್ರತಿ stdio ವಿನಂತಿಯನ್ನೂ ಪರಿಶೀಲಿಸುವ SDK ಆವೃತ್ತಿ ಬಿಡುಗಡೆಯಾದಾಗ ಅದನ್ನು ತೆಗೆದುಹಾಕಿ. **ಪರಿಶೀಲಿಸದ:** ಒಂದು
ನಂತರದ SDK ಆವೃತ್ತಿಯು ಇದನ್ನು ಸರಿಪಡಿಸುತ್ತದೆಯೇ ಎಂಬುದನ್ನು. ಈ
ಕೋರ್ಸ್‌ನಿಂದ ಅಪ್‌ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಯಾವುದೇ ಸಮಸ್ಯೆ ದಾಖಲಿಸಲಾಗಿಲ್ಲ.

## ಹಂತ 6: ಹಳೆಯ ಪೀರ್ ಅಭ್ಯಾಸವನ್ನು ಚಲಾಯಿಸಿ

ಈ [TypeScript ಹಳೆಯ-ಪೀರ್ ಪರಿಹಾರವು](../solution/typescript/README.md) ಚಲಾಯಿಸುತ್ತದೆ
`@modelcontextprotocol/client` 2.4.0 ಅನ್ನು ಅದೇ ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳ ವಿರುದ್ಧ
Python ಪರಿಹಾರದಂತೆ, ಮತ್ತು wireನಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ. Node.js
26.14.0 ಮತ್ತು Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಬಳಸಿ. ಇಲ್ಲಿಂದ
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

ನಿರೀಕ್ಷಿಸಿ `tests 30` ಮತ್ತು `pass 30`. ಪರೀಕ್ಷೆಗಳು ಹಂತ 3ರ ಮೋಡ್ ಕೋಷ್ಟಕವನ್ನು ದೃಢಪಡಿಸುತ್ತವೆ:
`'auto'` 2026-07-28ರ ಪೀರ್ ಎದುರು ಆಧುನಿಕ ಮೋಡ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ; ಹಳೆಯ ಮೋಡ್‌ನ ಪ್ರತಿಯೊಂದು ಪರಿಶೀಲನಾ ಉತ್ತರಕ್ಕೂ `initialize`
ಗೆ ಹಿಂತಿರುಗುತ್ತದೆ, ಮತ್ತು `{ pin: '2026-07-28' }` ಇದರೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ
`EraNegotiationFailed` ಮಾಡುವ ಮೊದಲು `initialize`. ಹಂತ 3ರ ಬುಲೆಟ್‌ಗಳಲ್ಲಿ ವಿವರಿಸದ ಈ ಅಂಶಗಳನ್ನೂ ಗಮನಿಸಲಾಯಿತು:
ಹಂತ 3ರ ಬುಲೆಟ್‌ಗಳಲ್ಲಿ ವಿವರಿಸದ ಈ ಅಂಶಗಳನ್ನೂ ಗಮನಿಸಲಾಯಿತು:

- **ಸಹೋದರ ಪ್ರಕ್ರಿಯೆಯ ಪರಿಶೀಲನೆಯಿಂದ ನಿಮ್ಮ ಸ್ವಂತ ಟ್ರೇಸ್‌ನಲ್ಲಿ ಕಾಲಘಟ್ಟ ಕಾಣಿಸುವುದಿಲ್ಲ.** ಇದ್ದಾಗ
  `StdioClientTransport`, ಸೆಷನ್‌ನ ಟ್ರೇಸ್‌ನಲ್ಲಿ `server/discover`ಇಲ್ಲ; ಆದ್ದರಿಂದ ಅದು
  ಸಾಬೀತುಪಡಿಸಲಾರದು `2026-07-28` ನ
  `StdioClientTransport` ಸೆಷನ್‌ನ ಸ್ವಂತ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಅಲ್ಲಿ ನೀವು ಅದನ್ನು
  ರೆಕಾರ್ಡ್ ಮಾಡಬಹುದು.
- **403, `InsufficientScopeError`.** ಎಂದು ಹೊರಬರಬಹುದು
  `SdkHttpError(ClientHttpForbidden)`ಇದರೊಂದಿಗೆ ಇರುವ 403
  `error="insufficient_scope"` ಮತ್ತು OAuth provider ಇಲ್ಲದಿದ್ದರೆ
  `InsufficientScopeError`ಅಲ್ಲ; ಅದು `SdkError`ಆಗಿರುವುದಿಲ್ಲ. ಇವೆರಡೂ ಕಳುಹಿಸುವುದಿಲ್ಲ
  `initialize`.
- **stdioನಲ್ಲಿ, probe ಮೇಲಿನ ಅನುಮತಿ ದೋಷವು ಒಂದು ಯುಗವನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ.** ಒಂದು ವೇಳೆ
  probeಗೆ `-32010`, `'auto'` ಅದನ್ನು legacy ಎಂದು ಪರಿಗಣಿಸಿ ಕಳುಹಿಸುತ್ತದೆ `initialize`.
  pin mode ಬಳಸಿ, ಅಥವಾ ಪರಿಹಾರದ
  `refusePermissionFallback()` ಹಾಗೆ ಮಾಡುತ್ತದೆ. ಆ guard ಈ labನ ಅಭ್ಯಾಸ,
  spec ನಿಯಮವಲ್ಲ.
- **ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲನೆಗೆ `listTools()` ಮೊದಲು.** `callTool()` ತಿರಸ್ಕರಿಸುತ್ತದೆ
  ಉಪಕರಣದ `outputSchema`, ಎರಡೂ ಯುಗಗಳಲ್ಲಿಯೂ, ಆದರೆ
  ಹಿಂದಿನ `listTools()` schema ಅನ್ನು ಸಂಗ್ರಹಿಸಿಟ್ಟಿದ್ದಾಗ ಮಾತ್ರ.

ಹಿಂತಿರುಗಿ [ಪಾಠದ ಅವಲೋಕನಕ್ಕೆ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->