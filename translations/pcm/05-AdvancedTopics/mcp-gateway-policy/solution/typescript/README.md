# Gateway policy for TypeScript

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis port of the [Python fixture](../python/README.md) dey use di modular
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` and
`@modelcontextprotocol/server`). E get only tests, no walkthrough
script. Read di [lesson overview](../../README.md) first.

## Prerequisites and setup

Use Node.js 26.14.0. For dis directory:

```powershell
npm ci
```

`npm ci` dey install di exact versions wey dey inside `package-lock.json`. Di SDK packages
dem pin to 2.4.0. Di lab still dey use `jose` to sign and verify lab tokens
and `zod` for tool input schemas.

## Verify

```powershell
npm test
npm run build
```

Expect 27 tests wey pass: di summary dey show `tests 27`, `pass 27`, and
`fail 0`. `npm run build`
dey type-check di sources and tests for strict mode and dey write `dist/`.

Di tests dey offline. Na only di gateway dey listen for loopback port, wey di
operating system dey pick. Di gateway dey call di MCP server and provider stub
inside di process, so dis port no get separate server or provider listener.

| Test group | Criterion |
| --- | --- |
| "routing headers must match the body" | `Mcp-Method`, `Mcp-Name`, and protocol version must match di body; `tools/list` without `Mcp-Name` passes. |
| "Mcp-Param-Region mirrors the annotated region argument" | Di SDK client dey mirror `Region`; invalid annotations and header/body mismatches dey get rejected. |
| "authorization comes from the token, never from headers" | Issuer, audience, and expiry failures (401) dey separate from scope failures (403); na only di token dey provide identity. |
| "step-up authorization" | Challenge, consent, scope union, one retry, refusal, limited retries, and RFC 9207 `iss`. |
| "W3C trace context crosses the MCP hop" | Same trace ID, new span IDs, dem keep `tracestate`, and dem drop sensitive baggage. |
| "a dropped response is retried without a second side effect" | New request ID wey get di same operation key dey make one booking. |

Di lesson [Verify the behavior](../../README.md#verify-the-behavior) table
dey match each test name wit its criterion.

## Files

| File | Wetin e contain |
| --- | --- |
| `src/gateway.ts` | Di policy gateway, `startStack()`, and di dropped-response fault. |
| `src/mcpParams.ts` | `x-mcp-header` scanning, `Mcp-Param-*` encoding, and header/body validation. |
| `src/server.ts` | `McpServer` wit `get_forecast` and `book_slot`, di idempotent `BookingStore`, and `ProviderStub`. |
| `src/client.ts` | `HostClient`: header mirroring, limited step-up, trace context, and safe retries. |
| `src/tokens.ts` | Di lab issuer: HS256 tokens, scope hierarchy, consent, and code exchange wit `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsing, baggage filtering, and in-memory span log. |
| `test/gateway.test.ts` | 27 `node:test` tests dey run through `tsx`. |

## How e differ from di Python fixture

- TypeScript SDK 2.4.0 dey log warning for invalid `x-mcp-header`
  annotation but still dey register di tool. Python dey raise `InvalidSignature`.
  So `src/mcpParams.ts` dey scan annotations by itself, and di gateway dey use dat
  scan.
- Di SDK dey keep its routing-header checks internal, so `src/gateway.ts` dey check
  `Mcp-Method`, `Mcp-Name`, and di protocol version itself.
- Na only di Python tests dey cover di `resources/read` URI check, di `Origin`
  and GET rejections, and di fresh-key double-booking demonstration. Di
  TypeScript gateway too dey reject `Origin` headers and non-POST requests, but
  no TypeScript test dey exercise those paths.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->