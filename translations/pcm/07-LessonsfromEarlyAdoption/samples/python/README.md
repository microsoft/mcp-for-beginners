# Run di example scenarios

Dis local app dey test how e dey retrieve customer-support references,
retrieve healthcare training cases, and do financial arithmetic through the
official MCP Python SDK. All fixtures na made-up examples. E no call any model,
send ticket, access electronic health record (EHR), make any financial
decision, or use any external service.

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis na di local exercise for [Lessons from early adoption](../../README.md).
Giv am 10–15 minutes to run and inspect, no count Python installation and
dependency downloads.

Di parent lesson explain stdio, JSON-RPC, schemas, and other MCP terms.
For Python, decorator dey register function with server, and Pydantic
model dey describe and validate structured data.

## Learning objectives

- Run di client and identify wetin di three synthetic tools return.
- Explain why di retrieved prompt no dey enforce human review by itself.

## Requirements

- Python 3.10 or later; di example baseline na CPython `3.13.17`.
- `mcp==2.3.0`, wey dem pin for `requirements.txt`.
- `pytest==9.2.0` for tests, wey dem pin for `requirements-test.txt`.

SDK and protocol versions no be di same thing.

## Install and run

Open terminal for di repository root, then move go di sample directory:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

For PowerShell for Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

For macOS or Linux, change go `07-LessonsfromEarlyAdoption/samples/python`,
use `python3` to create di environment, run `export PYTHONUNBUFFERED=1`, and
replace `.\.venv\Scripts\python.exe` with `./.venv/bin/python`.
No credentials dey required. Di client dey launch and close one stdio
subprocess; e no leave any network service dey listen.

If di run succeed, di client go show JSON wey get dese values, among
other fields:

| Field | Expected value |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Di test command suppose finish with some tests passed and no
failures. Di client dey call di three tools, read di resource, and retrieve
di review prompt for one run; e no run any model.

Run `server.py` directly only when you dey connect stdio MCP client. E dey wait for
JSON-RPC for stdin; e no be interactive terminal app. No ever print
diagnostics to stdout because na dat stream carry protocol messages.

## Troubleshooting

- **Python no dey found:** Install Python and open di terminal again; use
  `python --version` (or `python3 --version` for macOS/Linux) to check am.
- **Dem no fit install one dependency:** Check network access and package
  availability, then run di install command again for di sample directory. Di
  requirements files dey pin direct dependencies, but no be every transitive package.
- **Dem no fit find one module:** Run both di install and client commands with di
  Python wey dey inside virtual environment, no be di system interpreter.
- **E look like di server dey wait:** Stop one wey you launch directly, `server.py` with
  Ctrl+C and run `client.py` instead. Di server dey expect protocol messages for
  stdin, no be commands wey you type.
- **`server/discover` times out:** Make sure `PYTHONUNBUFFERED=1` dey set for di
  terminal, then try di client again. No sure if dis go help: di SDK no dey
  pass dat variable to di server subprocess, and timeout don happen even
  when e dey set. If di problem continue, record di full error, Python version,
  and versions of packages wey dem install. Transitive dependencies wey no dey pinned fit differ
  from one installation to another.
- **One test fail or output different:** Check di Python and installed SDK
  versions and read di error wey dem report.

## Read di implementation

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dey register tools, one resource, and one prompt with
`MCPServer` decorators. Pydantic models dey produce structured tool output schemas.
Python `Literal` types dey limit support and healthcare inputs to particular
values; decimal-string schemas dey set limits for financial inputs. Di server dey return
clear tool errors for invalid inputs. Tool annotations dey describe behavior
but dem no grant or enforce permissions.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) dey use di environment own `sys.executable` for di
subprocess. For dis SDK, na pinned client mode alone dey provide synthetic discovery,
so e dey send `server/discover`by itself, validate di returned versions,
and use di real result. E no accept cached discovery as evidence.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) dey cover both support topics,
di healthcare case, all advertised primitives, exact loss and rounding
boundaries, invalid arguments, missing-resource `-32602`, di documented
client, raw modern result metadata, and unsupported-version `-32022`.

## Provenance and limitations

Registration dey follow official source for
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Tool and resource example](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Prompt example](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Client implementation](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Discovery and adoption implementation](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Di domain fixtures and arithmetic na original teaching examples, e no be copied
customer implementations or clinical/financial models. Dem test only local stdio. Dem no test
HTTP, authentication, deployment, model routing, compliance, external
servers, or running am outside Windows. Dem no turn off SDK legacy
compatibility or cover am with dese tests.

## Summary and next steps

Go back to di [three scenarios](../../README.md#three-illustrative-scenarios)
and compare wetin dem describe with di output. Di sample dey retrieve synthetic
data and review prompt; e no dey enforce approval or call any model. After dat
try di knowledge check for di parent lesson.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->