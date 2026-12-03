# Run the illustrative scenarios

This local application exercises customer-support reference retrieval,
healthcare training-case retrieval, and financial arithmetic through the
official MCP Python SDK. All fixtures are invented. It doesn't call a model,
send a ticket, access an EHR, make a financial decision, or use an external
service.

## Requirements

- Python 3.10 or later; validated with CPython `3.13.17`.
- `mcp==2.3.0`, pinned in `requirements.txt`.
- `pytest==9.2.0` for tests, pinned in `requirements-test.txt`.

The protocol target is `2026-07-28`. SDK and protocol versions are separate.
Read the [module evidence record](../../VALIDATION.md) for the tested scope.

## Install and run

From this directory in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

On other operating systems, use your virtual environment's Python executable.
No environment variables or credentials are required. The client launches and
closes a stdio subprocess; it doesn't leave a listening network service.

The client emits JSON containing these observed values, among other fields:

| Field | Expected value |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Run `server.py` directly only when attaching a stdio MCP client. It waits for
JSON-RPC on stdin; it isn't an interactive terminal application. Never print
diagnostics to stdout because that stream carries protocol messages.

## Read the implementation

[server.py](server.py) registers tools, a resource, and a prompt with
`MCPServer` decorators. Pydantic models produce structured tool output schemas.
Literal choices bound the support and healthcare fixtures; decimal-string
schemas bound financial inputs. The server returns explicit tool errors for
invalid inputs. Tool annotations describe behavior but don't grant or enforce
permissions.

[client.py](client.py) uses the environment's own `sys.executable` for the
subprocess. Pinned client mode alone supplies synthetic discovery in this SDK,
so it explicitly sends `server/discover`, validates the returned versions,
and adopts the real result. No cached discovery is accepted as evidence.

[tests/test_scenarios.py](tests/test_scenarios.py) covers both support topics,
the healthcare case, all advertised primitives, exact loss and rounding
boundaries, invalid arguments, missing-resource `-32602`, the documented
client, raw modern result metadata, and unsupported-version `-32022`.

## Provenance and limitations

Registration follows official source at
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Tool and resource example](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Prompt example](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Client implementation](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Discovery and adoption implementation](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

The domain fixtures and arithmetic are original teaching examples, not copied
customer implementations or clinical/financial models. Only local stdio was
tested. HTTP, authentication, deployment, model routing, compliance, external
servers, and non-Windows execution remain **UNVERIFIED**. The SDK's legacy
compatibility isn't disabled or covered by these tests.
