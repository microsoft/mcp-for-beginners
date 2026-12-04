# Multi-round-trip user input

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ask a user to choose a note style without holding the original tool request
open. The server returns `input_required`; the client obtains a decision and
retries with a fresh request ID. The tool only previews text: it doesn't call a
model, save a file, or perform a real-world action.

## Learning objectives

- Advertise form elicitation in each request's client capabilities.
- Recognize `input_required`, `inputRequests`, and protected `requestState`.
- Echo state unchanged with `inputResponses` and a new JSON-RPC ID.
- Handle accept, decline, cancel, malformed answers, and expired state.
- Bind a continuation to its caller and arguments without claiming replay
  prevention or treating user input as authorization.

## Prerequisites

Complete [the client lesson](../02-client/README.md) and
[stateless requests](../17-stateless-core/README.md). Choose an implementation:

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` and ASP.NET Core integration 2.4.0 | [C# solution](solution/dotnet/README.md) |

No cloud resources or model credentials are required. These are repository
target pins, not the earliest supporting releases; see the
[support-floor table](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java and Rust versions aren't implemented here; their absence isn't evidence
of an SDK feature limitation.

## Run and observe the exchange

Follow your language README. The client starts a real STDIO server by default.
For HTTP, start the server with `--http`, then pass
`--url http://127.0.0.1:8018/mcp` to the client.

| Stage | Actual behavior |
| --- | --- |
| Before input | Client calls `preview_note` with `topic: "MCP"` and form-elicitation capability metadata. |
| Input required | Server completes that request with `resultType: "input_required"`, a `style` input request whose method is `elicitation/create`, and protected continuation state. |
| User decision | Client asks for `brief`, `detailed`, `decline`, or `cancel`. Unrecognized input isn't approval. No server-to-client request is pushed. |
| Retry | Client calls the same tool with the same arguments, a fresh JSON-RPC ID, the exact `requestState`, and `inputResponses.style`. All required metadata is sent again. |
| Completion | Server validates state and the answer, then returns `resultType: "complete"`. Accepting `brief` produces `brief note about MCP`; decline/cancel produces an error result with no note. |

Python and TypeScript show the two calls explicitly. C# uses its SDK's
elicitation handler and automatic retry; the wire tests verify its new ID,
unchanged state, arguments, and input response rather than assuming them.

Requesting form input without that capability returns `-32021`. Python and C#
check it explicitly on every tool call. TypeScript's elicitation helper checks
when returning an input request, including a re-prompt after a missing answer.
It doesn't require elicitation to return an already-complete preview. All three
SDK clients continue to advertise form capability on their retries.

## Protect continuation state

> [!WARNING]
> HTTP mode uses public teaching identities `Bearer local-alice` and
> `Bearer local-bob`. They aren't production authentication: another local
> user can impersonate either. The listeners bind to loopback, restrict Host,
> and reject browser Origin headers. Don't expose or tunnel them.

The server derives identity at this local boundary, never from `clientInfo`
or a tool argument. STDIO uses the process boundary and `local-process`.
Production deployments need independently validated credentials and per-call
authorization.

| Implementation | State protection |
| --- | --- |
| Python | `RequestStateSecurity` with a random process-local key, expiry, SDK request binding, and a caller-binding callback. |
| TypeScript | `createRequestStateCodec` with a random key and expiry; signed method/caller binding plus protected tool/topic values checked on retry. The token is signed, **not encrypted**. |
| C# | ASP.NET Core ephemeral, time-limited data protection; protected caller, method, tool, and topic checked on retry. No keys are written to the user's profile. |

State expires after ten minutes. Tests set `SAMPLE_STATE_TTL_SECONDS=1` to
exercise expiry without a long wait. All implementations lose their keys on
restart. A real multi-instance deployment needs securely shared keys and a
consistent identity boundary.

Keep tokens opaque to clients and don't put secrets in them. Integrity and
expiry don't make a token single-use. The test deliberately replays a valid
continuation and receives the same harmless preview. A mutating tool would
need durable caller-bound idempotency or transactional nonce consumption.
Input validation and user consent don't replace authorization.

## Verify the behavior

Each language runs the same five tests against its real SDK server. They cover
both transports, actual SDK clients, declared capabilities, accept/decline/
cancel, invalid styles, missing answers, tampering, caller/topic changes,
expiry, and safe replay. A forwarding HTTP recorder checks the SDK client's
fresh retry ID and exact state echo. Tests supply deterministic answers only
to the test-launched client; the normal client waits for the user's choice.

Inspector 2.17.0 in modern mode discovers each server and lists `preview_note`.
The recorded Inspector check is **tool discovery**, not interactive MRTR
completion; use the SDK client or tests for the full input exchange.

## What this replaces

Elicitation uses the current
[MRTR pattern](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
It doesn't turn deprecated Sampling or Roots payloads into recommended APIs.
For model generation, use the existing
[direct-provider clients](../03-llm-client/README.md) or
[server-owned generation](../../05-AdvancedTopics/mcp-sampling/README.md).
For context, use [allowlisted document arguments](../17-stateless-core/README.md).
See the [Sampling replacement note](../14-sampling/README.md) and
[deprecated registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  and `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR guide](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  and `packages/server/src/server/requestStateCodec.ts`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.0:docs/concepts/mrtr/mrtr.md`
  and `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/docs/concepts/mrtr/mrtr.md)).

Recorded runs and limitations are in the [migration report](../../working/mcp-2026-07-28-migration.md).
Return to the [module learning path](../README.md#your-learning-path).
