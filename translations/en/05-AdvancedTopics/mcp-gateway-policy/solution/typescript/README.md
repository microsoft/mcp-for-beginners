# Gateway policy in TypeScript

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This port of the [Python fixture](../python/README.md) uses the modular
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` and
`@modelcontextprotocol/server`). It has tests only, with no walkthrough
script. Read the [lesson overview](../../README.md) first.

## Prerequisites and setup

Use Node.js 26.14.0. In this directory:

```powershell
npm ci
```

`npm ci` installs the exact versions in `package-lock.json`. The SDK packages
are pinned to 2.4.0. The lab also uses `jose` to sign and verify lab tokens
and `zod` for tool input schemas.

## Verify

```powershell
npm test
npm run build
```

Expect 27 passing tests: the summary shows `tests 27`, `pass 27`, and
`fail 0`. `npm run build`
type-checks the sources and tests in strict mode and writes `dist/`.

The tests are offline. Only the gateway listens on a loopback port, which the
operating system picks. The gateway calls the MCP server and the provider stub
in process, so this port has no separate server or provider listener.

| Test group | Criterion |
| --- | --- |
| "routing headers must match the body" | `Mcp-Method`, `Mcp-Name`, and the protocol version match the body; `tools/list` without `Mcp-Name` passes. |
| "Mcp-Param-Region mirrors the annotated region argument" | The SDK client mirrors `Region`; invalid annotations and header/body mismatches are rejected. |
| "authorization comes from the token, never from headers" | Issuer, audience, and expiry failures (401) are separate from scope failures (403); identity comes only from the token. |
| "step-up authorization" | Challenge, consent, union of scopes, one retry, refusal, bounded retries, and RFC 9207 `iss`. |
| "W3C trace context crosses the MCP hop" | Same trace ID, new span IDs, kept `tracestate`, and dropped sensitive baggage. |
| "a dropped response is retried without a second side effect" | A new request ID with the same operation key makes one booking. |

The lesson's [Verify the behavior](../../README.md#verify-the-behavior) table
maps each test name to its criterion.

## Files

| File | What it contains |
| --- | --- |
| `src/gateway.ts` | The policy gateway, `startStack()`, and the dropped-response fault. |
| `src/mcpParams.ts` | `x-mcp-header` scanning, `Mcp-Param-*` encoding, and header/body validation. |
| `src/server.ts` | `McpServer` with `get_forecast` and `book_slot`, the idempotent `BookingStore`, and `ProviderStub`. |
| `src/client.ts` | `HostClient`: header mirroring, bounded step-up, trace context, and safe retries. |
| `src/tokens.ts` | The lab issuer: HS256 tokens, scope hierarchy, consent, and code exchange with `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsing, baggage filtering, and an in-memory span log. |
| `test/gateway.test.ts` | 27 `node:test` tests run through `tsx`. |

## Differences from the Python fixture

- TypeScript SDK 2.4.0 logs a warning for an invalid `x-mcp-header`
  annotation and still registers the tool. Python raises `InvalidSignature`.
  So `src/mcpParams.ts` scans annotations itself, and the gateway uses that
  scan.
- The SDK keeps its routing-header checks internal, so `src/gateway.ts` checks
  `Mcp-Method`, `Mcp-Name`, and the protocol version itself.
- Only the Python tests cover the `resources/read` URI check, the `Origin`
  and GET rejections, and the fresh-key double-booking demonstration. The
  TypeScript gateway also rejects `Origin` headers and non-POST requests, but
  no TypeScript test exercises those paths.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->