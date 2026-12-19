# TypeScript ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ

> ਇਹ ਪਾਠ ਇਸ ਸੰਸਕਰਣ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਨੂੰ v1 ਤੋਂ ਤਬਦੀਲ ਕਰਨ ਲਈ ਇਹ ਕਾਰਡ ਵਰਤੋ
`@modelcontextprotocol/sdk` ਪੈਕੇਜ (2025-11-25 ਅਤੇ ਇਸ ਤੋਂ ਪਹਿਲਾਂ) v2.4.0 ਦੇ
ਮੋਡੀਊਲਰ ਪੈਕੇਜਾਂ (2026-07-28)ਤੱਕ। ਇੱਥੇ ਹਰ API ਨਾਮ ਦੀ ਜਾਂਚ
[v2.4.0 ਟੈਗ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ਵਿੱਚ SDK ਸਰੋਤ ਦੇ ਮੁਤਾਬਕ ਕੀਤੀ ਗਈ ਸੀ।

> [!IMPORTANT]
> ਕਦਮ 5 Node.js 26.14.0 ਅਤੇ Python 3.13.14 ਨਾਲ ਚਲਾਇਆ ਗਿਆ ਸੀ (2026-12-04)।
> ਹੋਰ ਕੋਡ ਟੁਕੜੇ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਨਹੀਂ ਚਲਾਏ ਗਏ ਸਨ। ਉਨ੍ਹਾਂ ਦੇ API ਨਾਮ ਅਤੇ ਹਵਾਲੇ ਵਿੱਚ ਦਿੱਤਾ ਵਰਤਾਅ
> ਹਰ ਭਾਗ ਵਿੱਚ ਲਿੰਕ ਕੀਤੇ ਟੈਗ ਕੀਤੇ ਸਰੋਤ ਅਤੇ ਦਸਤਾਵੇਜ਼ਾਂ ਤੋਂ ਲਏ ਗਏ ਹਨ।

ਦੋ ਅਧਿਕਾਰਤ ਗਾਈਡਾਂ ਇਹ ਹਨ:

- [v1.x ਤੋਂ v2 ਵਿੱਚ ਅੱਪਗ੍ਰੇਡ ਕਰਨਾ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ਪੈਕੇਜਾਂ ਦੀ ਤਬਦੀਲੀ।
- [2026-07-28 ਸੰਸ਼ੋਧਨ ਲਈ ਸਮਰਥਨ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਤਬਦੀਲੀ। ਜਦੋਂ ਤੱਕ ਹੋਰ ਨਾ ਦੱਸਿਆ ਹੋਵੇ, ਹੇਠਾਂ ਦਿੱਤੇ ਲਾਈਨ ਨੰਬਰ ਇਸ ਫ਼ਾਈਲ ਦੇ ਹਨ।

## ਕਦਮ 1: v1 ਦੇ ਇਕੱਲੇ ਪੈਕੇਜ ਤੋਂ ਬਾਹਰ ਆਓ

v1 ਵਿੱਚ ਸਭ ਕੁਝ ਸ਼ਾਮਲ ਸੀ `@modelcontextprotocol/sdk`। v2 ਇਸ ਨੂੰ ਵੰਡਦਾ ਹੈ:

| ਪੈਕੇਜ | ਸੰਸਕਰਣ | ਇਸ ਤੋਂ ਕੀ ਇੰਪੋਰਟ ਕਰਦੇ ਹੋ |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`। Stdio ਇਸ `./stdio` ਸਬਪਾਥ ਵਿੱਚ ਹੈ: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`। Stdio ਇਸ `./stdio` ਸਬਪਾਥ ਵਿੱਚ ਹੈ: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` ਕਾਂਸਟੈਂਟ। |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`। Node ਅਡੈਪਟਰ ਦਾ ਆਪਣਾ ਵੱਖਰਾ ਸੰਸਕਰਣ ਕ੍ਰਮ ਹੈ। |

ਕੋਡਮੋਡ ਪੈਕੇਜ ਦੇ ਰੂਟ 'ਤੇ ਚਲਾਓ, ਨਾ ਕਿ `./src`'ਤੇ, ਕਿਉਂਕਿ ਇਹ
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

ਨੂੰ ਵੀ ਮੁੜ ਲਿਖਦਾ ਹੈ। ਕੋਡਮੋਡ ਜ਼ਿਆਦਾਤਰ ਨਾਮ-ਤਬਦੀਲੀਆਂ ਸੰਭਾਲ ਲੈਂਦਾ ਹੈ। ਧਿਆਨ ਦੇਣ ਯੋਗ ਤਬਦੀਲੀਆਂ:

- **Stdio ਇੰਪੋਰਟ ਹੁਣ ਸਬਪਾਥ ਤੋਂ ਆਉਂਦੇ ਹਨ**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ਵਿੱਚ ਬਦਲਦਾ ਹੈ
  `@modelcontextprotocol/client/stdio`.
- **ਬਦਲਣਯੋਗ-ਆਰਗੂਮੈਂਟ ਵਾਲਾ `server.tool()` ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)। ਵਰਤੋ `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ਹੁਣ ਹੈ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)। ਸਥਾਨਕ ਅਸਫ਼ਲਤਾਵਾਂ `SdkError`ਹਨ, ਅਤੇ HTTP ਅਸਫ਼ਲਤਾਵਾਂ
  `SdkHttpError` ਟਾਈਪ ਕੀਤਾ ਹੋਇਆ `.status`.

## ਕਦਮ 2: ਸਿਰਫ਼ ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਨਾਲ ਹਾਲੇ ਵੀ 2025-11-25 ਪ੍ਰੋਟੋਕੋਲ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ

ਪੈਕੇਜਾਂ ਨੂੰ ਤਬਦੀਲ ਕਰਨ ਨਾਲ ਵਾਇਰ ਪ੍ਰੋਟੋਕੋਲ ਨਹੀਂ ਬਦਲਦਾ। ਅੱਪਗ੍ਰੇਡ ਗਾਈਡ ਦੇ ਕਦਮ 7 ਵਿੱਚ ਇਹੀ ਕਿਹਾ ਗਿਆ ਹੈ
(`SKILL.md` L38-44): ਉਹ ਸਰਵਰ ਜੋ ਹਾਲੇ ਵੀ ਕਾਲ ਕਰਦਾ ਹੈ
`server.connect(new StdioServerTransport())` ਸਿਰਫ਼ 2025 ਯੁੱਗ ਦੇ ਕਲਾਇੰਟਾਂ ਨੂੰ ਸੇਵਾ ਦਿੰਦਾ ਹੈ, ਅਤੇ
"2026-07-28 ਨਾਲ ਜੁੜਿਆ ਕਲਾਇੰਟ ਇਸ ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਕਰ ਸਕਦਾ"। ਕਲਾਇੰਟ ਵਾਲੇ ਪਾਸੇ,
"ਮੂਲ ਰੂਪ ਵਿੱਚ `Client.connect()` ਉਹੀ 2025 ਵਾਲਾ `initialize` ਹੈਂਡਸ਼ੇਕ ਕਰਦਾ ਹੈ
ਜੋ v1.x ਕਰਦਾ ਹੈ, ਬਾਈਟ-ਦਰ-ਬਾਈਟ" (L43-44).

ਇਸ ਲਈ ਹੱਥੀਂ ਬਣਾਇਆ ਮੂਲ ਕਲਾਇੰਟ ਹਾਲੇ ਵੀ ਪੁਰਾਣਾ ਕਲਾਇੰਟ ਹੈ:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ਕਦਮ 3: ਕਲਾਇੰਟ 'ਤੇ ਚਾਲੂ ਕਰੋ

ਸ਼ਾਮਲ ਕਰੋ `versionNegotiation` ਕਲਾਇੰਟ ਵਿਕਲਪਾਂ ਵਿੱਚ (L47-58;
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

`VersionNegotiationMode` ਹੈ `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ਅਤੇ `getNegotiatedProtocolVersion()` ਇੱਥੇ ਹਨ `client.ts` L1397 ਅਤੇ L1386।

| `mode` | 2025-ਮਾਤਰ ਪੀਅਰ ਨਾਲ ਕੀ ਹੁੰਦਾ ਹੈ |
| --- | --- |
| ਗੈਰਮੌਜੂਦ ਜਾਂ `'legacy'` (ਮੂਲ) | ਕੋਈ ਜਾਂਚ ਨਹੀਂ। `initialize`ਜਿਵੇਂ v1 ਵਿੱਚ। |
| `'auto'` | ਜਾਂਚ ਕਰਦਾ ਹੈ `server/discover`ਫਿਰ ਵਾਪਸ ਜਾਂਦਾ ਹੈ `initialize`. `getProtocolEra()` ਵਾਪਸ ਕਰਦਾ ਹੈ `'legacy'`. |
| `{ pin: '2026-07-28' }` | ਕੋਈ ਫਾਲਬੈਕ ਨਹੀਂ। `connect()` ਇਸ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ `SdkError(EraNegotiationFailed)` (L57-58; "ਪਿਨ ਮੋਡ ਵਿੱਚ ਕੋਈ ਫਾਲਬੈਕ ਨਹੀਂ" ਇੱਥੇ `versionNegotiation.ts` L528-530). |

ਪਿਨ ਵਾਲੀ ਕਤਾਰ ਇਸ ਲੈਬ ਦਾ "ਚੁੱਪਚਾਪ ਡਾਊਨਗ੍ਰੇਡ ਹੋਣਾ ਅਸਫ਼ਲ ਹੈ" ਨਿਯਮ ਹੈ, ਜੋ SDK ਵਿੱਚ ਬਣਿਆ ਹੋਇਆ ਹੈ।

### ਕਿਸ ਨੂੰ `'auto'` ਯੁੱਗ ਦਾ ਸਬੂਤ ਮੰਨਦਾ ਹੈ

ਗਾਈਡ ਦੀ ਜਾਂਚ ਨੀਤੀ (L68-89) ਨਿਰਧਾਰਨ ਦੇ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ਅਤੇ
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
ਪਿਛੜੀ ਅਨੁਕੂਲਤਾ ਦੇ ਨਿਯਮਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ, ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਮਾਮਲੇ ਵਿੱਚ Python SDK 2.3.0 ਨਾਲੋਂ ਸਖ਼ਤ ਹੈ:

- **ਪ੍ਰਮਾਣੀਕਰਨ ਕਦੇ ਵੀ ਯੁੱਗ ਨਹੀਂ ਚੁਣਦਾ.** "ਇੱਕ HTTP `401` ਜਾਂ `403` ਜਾਂਚ ਨੂੰ ਰੱਦ ਕਰਨਾ
  ਕਦੇ ਵੀ ਯੁੱਗ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹੁੰਦਾ"। `connect()` ਇਸ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ `SdkHttpError` ਜਿਸਦਾ ਕੋਡ
  `ClientHttpAuthentication` ਜਾਂ `ClientHttpForbidden`ਹੈ, ਅਤੇ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦਾ
  (L75-82). ਸਰੋਤ ਵਿੱਚ ਜਾਂਚ ਇਸ ਨੂੰ `'auth-required'`
  (`versionNegotiation.ts` L410).
- **ਵਜੋਂ ਵਰਗੀਕ੍ਰਿਤ ਕਰਦੀ ਹੈ। 5xx ਵੀ ਯੁੱਗ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹੈ.** ਇਸ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ਸਮਾਂ-ਮਿਆਦ ਖ਼ਤਮ ਹੋਣਾ ਟ੍ਰਾਂਸਪੋਰਟ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ.** stdio 'ਤੇ, ਜੇ `timeoutMs`
  ਦੇ ਅੰਦਰ ਜਵਾਬ ਨਾ ਆਵੇ ਤਾਂ ਪੁਰਾਣਾ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਕਲਾਇੰਟ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ। HTTP 'ਤੇ, ਇਹ ਇਸ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ਇੱਥੇ ਹੈ
  `versionNegotiation.ts` L53।
- **stdio ਜਾਂਚ ਇੱਕ ਨਾਲ ਲੱਗਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਚੱਲਦੀ ਹੈ.** 'ਤੇ `StdioClientTransport`,
  SDK ਇੱਕ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਚੱਲਣ ਵਾਲੀ ਦੂਜੀ ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਤੁਹਾਡੇ ਸੈਸ਼ਨ ਦੀ ਆਪਣੀ ਪ੍ਰਕਿਰਿਆ
  ਨਹੀਂ ਵੇਖਦੀ `server/discover` (L91-98)। ਗਾਈਡ ਦਾ ਕਾਰਨ: rmcp ਸਰਵਰ ਬੰਦ ਹੋ ਜਾਂਦੇ ਹਨ
  ਤੋਂ ਪਹਿਲਾਂ ਆਉਣ ਵਾਲੀ ਕਿਸੇ ਵੀ ਬੇਨਤੀ 'ਤੇ `initialize`। ਇਸ ਲਈ TypeScript ਵਾਇਰ
  ਫਾਲਬੈਕ ਦੀ ਰਿਕਾਰਡਿੰਗ ਵਿੱਚ ਜਾਂਚ ਉਸ ਤਰ੍ਹਾਂ ਨਹੀਂ ਦਿਖੇਗੀ ਜਿਵੇਂ ਇਸ ਲੈਬ ਦੇ Python ਟ੍ਰੇਸ ਵਿੱਚ
  ਦਿਖਦੀ ਹੈ। ਨਾਲ ਲੱਗਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਰਿਕਾਰਡ ਕਰੋ, ਜਾਂ ਵੇਖੋ `getProtocolEra()`.

ਗਾਈਡ ਇਹ ਵੀ ਦੱਸਦੀ ਹੈ ਕਿ ਕਿਸ ਨੂੰ ਮੂਲ ਰੂਪ ਵਿੱਚ `'auto'`'ਤੇ ਨਿਰਭਰ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ: ਹਰ ਵਾਰ ਨਵੀਂ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਨ ਵਾਲੇ CLI
ਅਤੇ ਡੀਬੱਗਿੰਗ ਟੂਲ, ਕਿਉਂਕਿ ਜਾਂਚ ਰਿਕਾਰਡ ਕੀਤੀਆਂ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਬਦਲ ਦਿੰਦੀ ਹੈ (L118-123).

## ਕਦਮ 4: ਸਰਵਰ 'ਤੇ ਦੋਵੇਂ ਯੁੱਗਾਂ ਦੀ ਸੇਵਾ ਦਿਓ

'ਤੇ ਬਣੇ `McpServer` ਸਰਵਰ ਵਿੱਚ ਕੋਈ ਤਬਦੀਲੀ ਨਹੀਂ ਹੁੰਦੀ। ਇਸਦਾ ਐਂਟਰੀ ਪੁਆਇੰਟ ਬਦਲਦਾ ਹੈ।

**Stdio.** ਨੂੰ ਬਦਲੋ `await server.connect(new StdioServerTransport())` ਨਾਲ
`serveStdio(() => buildServer())` ਤੋਂ `@modelcontextprotocol/server/stdio`
(L197-213)। ਪਾਸ ਕਰੋ `{ legacy: 'reject' }` ਤਾਂ ਜੋ 2025 ਯੁੱਗ ਦੇ ਕਨੈਕਸ਼ਨ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਰੋਕੇ ਜਾ ਸਕਣ।
ਵਿਕਲਪ ਇਸ ਤਰ੍ਹਾਂ ਘੋਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ `legacy?: 'serve' | 'reject'` 'ਤੇ
`packages/server/src/server/serveStdio.ts` L98, ਅਤੇ `serveStdio` L375 'ਤੇ ਹੈ।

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

**HTTP.** ਵਰਤੋ `createMcpHandler(factory)` ਤੋਂ `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682)। ਇਸਦੀ ਮੂਲ ਸੈਟਿੰਗ `legacy: 'stateless'`
2025 ਯੁੱਗ ਦੀਆਂ ਬੇਨਤੀਆਂ ਨੂੰ ਸੈਸ਼ਨਾਂ ਤੋਂ ਬਿਨਾਂ ਸੇਵਾ ਦਿੰਦੀ ਹੈ, ਅਤੇ `'reject'` ਉਨ੍ਹਾਂ ਨੂੰ ਰੱਦ ਕਰਦੀ ਹੈ
(`createMcpHandler.ts` L168)। Node 'ਤੇ, ਇਸਨੂੰ ਇੱਕ ਵਾਰ ਇਸ ਨਾਲ ਰੈਪ ਕਰੋ `toNodeHandler(handler)`
ਤੋਂ `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129)। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਸੈਸ਼ਨ ਵਾਲਾ v1 HTTP ਸਰਵਰ ਹੈ, ਤਾਂ 2025 ਟ੍ਰੈਫ਼ਿਕ ਨੂੰ ਇਸ ਨਾਲ ਉਸ ਵੱਲ ਭੇਜੋ
`isLegacyRequest(request)` ਇੱਕ `{ legacy: 'reject' }` ਹੈਂਡਲਰ
(L157-174).

SDK ਦੀ ਆਪਣੀ
[ਦੋਹਾਂ-ਯੁੱਗਾਂ ਦੀ ਉਦਾਹਰਨ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ਦੋਵੇਂ ਦਿਖਾਉਂਦੀ ਹੈ: `serveStdio(buildServer)` (`server.ts` L47) ਅਤੇ
`createMcpHandler(buildServer)` (`server.ts` L50), ਇੱਕ ਅਜਿਹੇ ਕਲਾਇੰਟ ਨਾਲ ਜੋ ਕਨੈਕਟ ਕਰਦਾ ਹੈ
ਇੱਕ ਵਾਰ `mode: 'legacy'` ਅਤੇ ਇੱਕ ਵਾਰ `mode: 'auto'` (`client.ts` L24-43).

## ਕਦਮ 5: ਸਾਂਝੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਚਲਾਓ

ਇਹ [ਸਟੇਟਲੈੱਸ ਕੋਰ ਪਾਠ ਦਾ TypeScript ਹੱਲ](../../17-stateless-core/solution/typescript/README.md)
ਪਹਿਲਾਂ ਹੀ ਵਰਤਦਾ ਹੈ `serveStdio(..., { legacy: 'reject' })` ਅਤੇ
`createMcpHandler(..., { legacy: 'reject' })` 2.4.0 'ਤੇ ਪਿੰਨ ਕੀਤੇ ਪੈਕੇਜਾਂ ਨਾਲ
ਅਤੇ Node ਅਡੈਪਟਰ 2.1.2 'ਤੇ ਹੈ। Node.js 26.14.0 ਅਤੇ Python 3.13.17 ਵਰਤੋ। ਇੱਥੋਂ
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ਉਮੀਦ ਕਰੋ `Ran 1 test` ਅਤੇ `OK`. `npm test` ਇਸ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਨੂੰ ਪਾਠ ਦੇ ਆਪਣੇ
ਤੋਂ ਬਾਅਦ ਚਲਾਉਂਦਾ ਹੈ `test_protocol.py`, ਅਤੇ ਨਮੂਨਾ CI ਰਨ `npm test`। ਟੈਸਟ
ਸਾਂਝੀ
[ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)ਨੂੰ ਮੁੜ ਚਲਾਉਂਦਾ ਹੈ, ਉਹੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ
ਜਿਸਨੂੰ ਹਰ ਹੋਰ ਭਾਸ਼ਾ ਮੁੜ ਚਲਾਉਂਦੀ ਹੈ।

### ਜਾਣਿਆ-ਪਛਾਣਿਆ ਮਸਲਾ: SDK 2.4.0 stdio ਜਾਂਚ ਵਿੱਚ ਸੰਸਕਰਣ ਸਿਰਫ਼ ਖੋਲ੍ਹਣ ਵੇਲੇ ਵੇਖਿਆ ਜਾਂਦਾ ਹੈ

ਨਿਰਧਾਰਨ ਕਹਿੰਦਾ ਹੈ ਕਿ ਜੇ ਕੋਈ ਸਰਵਰ ਬੇਨਤੀ ਕੀਤਾ ਗਿਆ ਸੰਸਕਰਣ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ, ਤਾਂ ਉਸਨੂੰ
**ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਇਸ ਨਾਲ ਜਵਾਬ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ `UnsupportedProtocolVersionError`, ਅਤੇ ਇਹ ਕਿ "ਸਰਵਰ
ਹਰ ਬੇਨਤੀ ਨੂੰ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਸਵੀਕਾਰ ਜਾਂ ਰੱਦ ਕਰਦਾ ਹੈ"
([ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਦੀ ਗੱਲਬਾਤ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0 ਵਿੱਚ, `serveStdio` ਸਿਰਫ਼ ਸ਼ੁਰੂਆਤੀ ਸੁਨੇਹਿਆਂ ਦੀ ਵਰਗੀਕਰਨ ਕਰਦਾ ਹੈ। ਪਹਿਲੀ ਆਧੁਨਿਕ ਬੇਨਤੀ ਤੋਂ ਬਾਅਦ, ਜੋ
ਨਹੀਂ ਹੈ `server/discover`, ਕਨੈਕਸ਼ਨ ਪਿੰਨ ਹੋ ਜਾਂਦਾ ਹੈ
ਅਤੇ ਬਾਅਦ ਦੀਆਂ ਬੇਨਤੀਆਂ ਸੰਸਕਰਣ ਦੀ ਜਾਂਚ ਤੋਂ ਬਿਨਾਂ ਸਿੱਧੀਆਂ ਸਰਵਰ ਨੂੰ ਭੇਜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।
ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੇ `unsupported-version` ਕਦਮ ਨੇ ਇਹ ਗੱਲ ਫੜੀ: `tools/list` 'ਤੇ
`2026-07-28`ਇੱਕ `tools/list` ਦਾਅਵਾ ਕਰਨ ਵਾਲੇ ਨੇ `1900-01-01` ਨਤੀਜਾ ਵਾਪਸ ਕੀਤਾ, ਨਾ ਕਿ
। `-32022`HTTP ਹੈਂਡਲਰ 'ਤੇ ਇਸਦਾ ਅਸਰ ਨਹੀਂ ਪੈਂਦਾ, ਕਿਉਂਕਿ ਇਹ ਹਰ ਬੇਨਤੀ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

ਪਾਠ ਦਾ ਸਰਵਰ ਇਸ ਛੋਟੇ `VersionCheckedStdio`
ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇਸਦਾ ਹੱਲ ਕਰਦਾ ਹੈ, ਜਿਸਨੂੰ `serveStdio`ਦੇ `transport` ਵਿਕਲਪ ਰਾਹੀਂ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਇਹ ਟ੍ਰਾਂਸਪੋਰਟ
ਅਸਮਰਥਿਤ ਸੰਸਕਰਣ ਦਾ ਦਾਅਵਾ ਕਰਨ ਵਾਲੀ ਹਰ ਬੇਨਤੀ ਨੂੰ ਇਸ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `-32022` ਅਤੇ
`supported` ਅਤੇ `requested` ਮੁੱਲਾਂ ਨਾਲ, ਅਤੇ ਬਾਕੀ ਸਭ ਕੁਝ ਅੱਗੇ ਭੇਜਦਾ ਹੈ।
ਇਸਨੂੰ ਉਦੋਂ ਹਟਾਓ ਜਦੋਂ SDK ਦੀ ਕੋਈ ਰਿਲੀਜ਼ ਹਰ stdio ਬੇਨਤੀ ਦੀ ਜਾਂਚ ਕਰੇ। **ਅਪ੍ਰਮਾਣਿਤ:** ਕੀ
ਬਾਅਦ ਦੀ SDK ਰਿਲੀਜ਼ ਇਸਨੂੰ ਠੀਕ ਕਰਦੀ ਹੈ। ਇਸ
ਕੋਰਸ ਵੱਲੋਂ ਕੋਈ ਅੱਪਸਟ੍ਰੀਮ ਮਸਲਾ ਦਰਜ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

## ਕਦਮ 6: ਪੁਰਾਣੇ-ਪੀਅਰ ਵਾਲੀ ਕਸਰਤ ਚਲਾਓ

ਇਹ [TypeScript ਪੁਰਾਣੇ-ਪੀਅਰ ਦਾ ਹੱਲ](../solution/typescript/README.md) ਚਲਾਉਂਦਾ ਹੈ
`@modelcontextprotocol/client` ਉਸੇ ਜੰਮੇ ਹੋਏ Python ਪੀਅਰਾਂ ਦੇ ਮੁਕਾਬਲੇ 2.4.0, ਜਿਨ੍ਹਾਂ ਨੂੰ
Python ਹੱਲ ਵਰਤਦਾ ਹੈ, ਅਤੇ ਵਾਇਰ 'ਤੇ ਹਰ ਸੁਨੇਹਾ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ। Node.js
26.14.0 ਅਤੇ Python 3.10 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ ਵਰਤੋ। ਇੱਥੋਂ
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

ਉਮੀਦ ਕਰੋ `tests 30` ਅਤੇ `pass 30`। ਟੈਸਟ ਕਦਮ 3 ਦੀ ਮੋਡ ਸਾਰਣੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ:
`'auto'` 2026-07-28 ਪੀਅਰ ਦੇ ਮੁਕਾਬਲੇ ਆਧੁਨਿਕ ਰਹਿੰਦਾ ਹੈ, ਹਰ ਪੁਰਾਣੀ ਜਾਂਚ ਦੇ ਜਵਾਬ ਲਈ `initialize`
'ਤੇ ਵਾਪਸ ਜਾਂਦਾ ਹੈ, ਅਤੇ `{ pin: '2026-07-28' }` ਇਸ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ
`EraNegotiationFailed` ਤੋਂ ਪਹਿਲਾਂ `initialize`। ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਵੇਰਵੇ ਵੀ ਦੇਖੇ,
ਜਿਨ੍ਹਾਂ ਦਾ ਕਦਮ 3 ਦੇ ਬੁਲੇਟਾਂ ਵਿੱਚ ਜ਼ਿਕਰ ਨਹੀਂ ਹੈ:

- **ਨਾਲ ਲੱਗਦੀ ਪ੍ਰਕਿਰਿਆ ਦੀ ਜਾਂਚ ਤੁਹਾਡੇ ਆਪਣੇ ਟ੍ਰੇਸ ਤੋਂ ਯੁੱਗ ਲੁਕਾ ਦਿੰਦੀ ਹੈ.** ਦੇ ਨਾਲ
  `StdioClientTransport`, ਸੈਸ਼ਨ ਦੇ ਟ੍ਰੇਸ ਵਿੱਚ `server/discover`ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਇਹ
  ਸਾਬਤ ਨਹੀਂ ਕਰ ਸਕਦਾ `2026-07-28` ਦਾ ਖਾਲੀ ਸਬਕਲਾਸ
  `StdioClientTransport` ਸੈਸ਼ਨ ਦੀ ਆਪਣੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਜਿੱਥੇ ਤੁਸੀਂ ਇਸਨੂੰ
  ਰਿਕਾਰਡ ਕਰ ਸਕਦੇ ਹੋ।
- **403, `InsufficientScopeError`.** ਵਜੋਂ ਸਾਹਮਣੇ ਆ ਸਕਦਾ ਹੈ
  `SdkHttpError(ClientHttpForbidden)`ਇੱਕ ਸਾਦਾ 403 ਦਿੰਦਾ ਹੈ
  `error="insufficient_scope"` , ਪਰ
  `InsufficientScopeError`ਅਤੇ ਕੋਈ OAuth ਪ੍ਰਦਾਤਾ ਨਾ ਹੋਣ 'ਤੇ 403 ਦਿੰਦਾ ਹੈ, ਜੋ ਕਿ `SdkError`ਨਹੀਂ ਹੈ। ਦੋਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਨਹੀਂ ਭੇਜਦਾ
  `initialize`.
- **stdio ਵਿੱਚ, probe ਉੱਤੇ ਅਨੁਮਤੀ ਦੀ ਗਲਤੀ ਆਉਣਾ ਇੱਕ ਯੁੱਗ ਚੁਣਦਾ ਹੈ.** ਜੇ
  probe ਨੂੰ `-32010`, `'auto'` ਇਸਨੂੰ ਪੁਰਾਣੇ ਢੰਗ ਵਜੋਂ ਮੰਨਦਾ ਹੈ ਅਤੇ ਭੇਜਦਾ ਹੈ `initialize`.
  ਪਿਨ ਮੋਡ ਵਰਤੋ, ਜਾਂ ਖੁਦ ਫਾਲਬੈਕ ਤੋਂ ਇਨਕਾਰ ਕਰੋ, ਜਿਵੇਂ ਹੱਲ ਦਾ
  `refusePermissionFallback()` ਕਰਦਾ ਹੈ। ਇਹ ਗਾਰਡ ਇਸ ਲੈਬ ਦਾ ਅਭਿਆਸ ਹੈ, ਨਾ ਕਿ
  ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਦਾ ਨਿਯਮ।
- **ਆਉਟਪੁੱਟ ਦੀ ਜਾਂਚ ਨੂੰ ਲੋੜ ਹੈ `listTools()` ਪਹਿਲਾਂ.** `callTool()` ਰੱਦ ਕਰਦੀ ਹੈ
  ਉਸ ਸੰਰਚਿਤ ਸਮੱਗਰੀ ਨੂੰ ਜੋ ਟੂਲ ਦੇ `outputSchema`, ਦੋਵਾਂ ਯੁੱਗਾਂ ਵਿੱਚ, ਪਰ
  ਕੇਵਲ ਉਦੋਂ ਜਦੋਂ ਪਹਿਲਾਂ ਕਿਸੇ `listTools()` ਨੇ ਸਕੀਮਾ ਕੈਸ਼ ਕੀਤਾ ਸੀ।

ਵਾਪਸ ਜਾਓ [ਪਾਠ ਦੇ ਸੰਖੇਪ ਉੱਤੇ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->