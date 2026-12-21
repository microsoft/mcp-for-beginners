# Gateway policy for Python

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run one policy gateway, one MCP server, and one provider stub for loopback, then
watch as one host client mirror headers, step up scopes, carry one trace, and retry one
write wey fail to reach safely. First read di [lesson overview](../../README.md) before

## Wetin you need and setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am wit `source .venv/bin/activate` instead.
Na only MCP SDK 2.3.0 dem pin. Di lab still dey import `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, and `opentelemetry-api`, wey
dat SDK release go install.

## Run

```powershell
python -W error client.py
```

Di client go start di provider, di MCP server, and di gateway for free
loopback ports, run one walkthrough, and print five JSON lines. Compare dem
wit di [expected output](../../README.md#run-the-lab).

If you wan make di stack dey run so you fit send your own requests, run
`python gateway.py --port 8765`. E go print di gateway URL and di lab issuer,
and e go keep running until you press Ctrl+C. For another terminal for dis directory, mint one
lab token for dat gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Send am as `Authorization: Bearer <token>` together wit di routing headers wey
di lesson dey describe. Di gateway dey reject any request wey get one `Origin` header,
so use one client wey no be browser, like `curl`.

## Files

| File | Wetin e get |
| --- | --- |
| `gateway.py` | Di policy gateway, di `running_stack()` helper, and di fault wey drop response. |
| `server.py` | `MCPServer` wit `get_forecast` and `book_slot`, di idempotent `BookingStore`, and `ProviderStub`. |
| `client.py` | `HostClient`: header mirroring, bounded step-up, trace context, and safe retries. |
| `tokens.py` | Di lab issuer: HS256 tokens, scope hierarchy, consent, and code exchange wit `iss`. |
| `tracing.py` | W3C `traceparent` parsing, baggage filtering, and one in-memory span log. |
| `test_gateway.py` | 44 tests wey dem group by criterion. |

## Check say e work

```powershell
python -W error -m unittest -v test_gateway
```

Expect 44 tests to pass. Dem dey offline and bind only to `127.0.0.1` for
ephemeral ports. `python -m pytest -q` dey run di same tests.

| Test class | Criterion |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, and di protocol version match di body; `tools/list` without `Mcp-Name` go pass. |
| `McpParamTests` | One valid `Region` annotation, invalid annotations, and header/body mismatches. |
| `AuthorizationTests` | Issuer, audience, expiry, and signature failures (401) no be di same as scope failures (403); headers no dey authorize. |
| `StepUpTests` | Challenge, consent, union of scopes, one retry, refusal, bounded retries, and RFC 9207 `iss`. |
| `TraceTests` | Same trace ID and parent links go through di provider, dem keep `tracestate`, and drop sensitive baggage. |
| `DroppedResponseTests` | One new request ID wit di same operation key dey make one booking. |
| `DemoTests` | `client.py` dey print di output wey di lesson document. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->