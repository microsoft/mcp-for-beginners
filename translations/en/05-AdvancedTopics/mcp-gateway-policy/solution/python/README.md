# Gateway policy in Python

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a policy gateway, an MCP server, and a provider stub on loopback, then
watch a host client mirror headers, step up scopes, carry a trace, and retry a
lost write safely. Read the [lesson overview](../../README.md) first.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
The only pin is MCP SDK 2.3.0. The lab also imports `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, and `opentelemetry-api`, which
that SDK release installs.

## Run

```powershell
python -W error client.py
```

The client starts the provider, the MCP server, and the gateway on free
loopback ports, runs one walkthrough, and prints five JSON lines. Compare them
with the [expected output](../../README.md#run-the-lab).

To keep the stack running so you can send your own requests, run
`python gateway.py --port 8765`. It prints the gateway URL and the lab issuer,
and runs until you press Ctrl+C. In another terminal in this directory, mint a
lab token for that gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Send it as `Authorization: Bearer <token>` with the routing headers the
lesson describes. The gateway rejects any request that has an `Origin` header,
so use a non-browser client such as `curl`.

## Files

| File | What it contains |
| --- | --- |
| `gateway.py` | The policy gateway, the `running_stack()` helper, and the dropped-response fault. |
| `server.py` | `MCPServer` with `get_forecast` and `book_slot`, the idempotent `BookingStore`, and `ProviderStub`. |
| `client.py` | `HostClient`: header mirroring, bounded step-up, trace context, and safe retries. |
| `tokens.py` | The lab issuer: HS256 tokens, scope hierarchy, consent, and code exchange with `iss`. |
| `tracing.py` | W3C `traceparent` parsing, baggage filtering, and an in-memory span log. |
| `test_gateway.py` | 44 tests grouped by criterion. |

## Verify

```powershell
python -W error -m unittest -v test_gateway
```

Expect 44 passing tests. They're offline and bind only to `127.0.0.1` on
ephemeral ports. `python -m pytest -q` runs the same tests.

| Test class | Criterion |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, and the protocol version match the body; `tools/list` without `Mcp-Name` passes. |
| `McpParamTests` | A valid `Region` annotation, invalid annotations, and header/body mismatches. |
| `AuthorizationTests` | Issuer, audience, expiry, and signature failures (401) are separate from scope failures (403); headers never authorize. |
| `StepUpTests` | Challenge, consent, union of scopes, one retry, refusal, bounded retries, and RFC 9207 `iss`. |
| `TraceTests` | Same trace ID and parent links through the provider, kept `tracestate`, dropped sensitive baggage. |
| `DroppedResponseTests` | A new request ID with the same operation key makes one booking. |
| `DemoTests` | `client.py` prints the output documented in the lesson. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->