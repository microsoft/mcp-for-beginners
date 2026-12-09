# Run the illustrative scenarios

This local application exercises customer-support reference retrieval,
healthcare training-case retrieval, and financial arithmetic through the
official MCP Python SDK. All fixtures are invented. It doesn't call a model,
send a ticket, access an electronic health record (EHR), make a financial
decision, or use an external service.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is the local exercise for [Lessons from early adoption](../../README.md).
Allow 10–15 minutes to run and inspect it, excluding Python installation and
dependency downloads.

The parent lesson explains stdio, JSON-RPC, schemas, and other MCP terms.
In Python, a decorator registers a function with the server, and a Pydantic
model describes and validates structured data.

## Learning objectives

- Run the client and identify the results of its three synthetic tools.
- Explain why the retrieved prompt doesn't itself enforce human review.

## Requirements

- Python 3.10 or later; the example baseline is CPython `3.13.17`.
- `mcp==2.3.0`, pinned in `requirements.txt`.
- `pytest==9.2.0` for tests, pinned in `requirements-test.txt`.

SDK and protocol versions are separate.

## Install and run

Open a terminal in the repository root, then move to the sample directory:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

In PowerShell on Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

On macOS or Linux, change to `07-LessonsfromEarlyAdoption/samples/python`,
use `python3` to create the environment, run `export PYTHONUNBUFFERED=1`, and
replace `.\.venv\Scripts\python.exe` with `./.venv/bin/python`.
No credentials are required. The client launches and closes a stdio
subprocess; it doesn't leave a listening network service.

On a successful run, the client emits JSON containing these values, among
other fields:

| Field | Expected value |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

The test command should finish with a nonzero number of tests passed and no
failures. The client calls the three tools, reads the resource, and retrieves
the review prompt in one run; it doesn't invoke a model.

Run `server.py` directly only when attaching a stdio MCP client. It waits for
JSON-RPC on stdin; it isn't an interactive terminal application. Never print
diagnostics to stdout because that stream carries protocol messages.

## Troubleshooting

- **Python isn't found:** Install Python and reopen the terminal; use
  `python --version` (or `python3 --version` on macOS/Linux) to check it.
- **A dependency can't be installed:** Check network access and package
  availability, then rerun the install command in the sample directory. The
  requirements files pin direct dependencies but not every transitive package.
- **A module isn't found:** Run both the install and client commands with the
  virtual environment's Python, not the system interpreter.
- **The server appears to wait:** Stop a directly launched `server.py` with
  Ctrl+C and run `client.py` instead. The server expects protocol messages on
  stdin, not typed commands.
- **`server/discover` times out:** Confirm `PYTHONUNBUFFERED=1` is set in the
  terminal and retry the client. Whether this helps is unknown: the SDK doesn't
  pass that variable to the server subprocess, and timeouts have occurred even
  with it set. If the problem persists, record the full error, Python version,
  and installed package versions. Unpinned transitive dependencies may differ
  between installations.
- **A test fails or output differs:** Check the Python and installed SDK
  versions and read the reported error.

## Read the implementation

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registers tools, a resource, and a prompt with
`MCPServer` decorators. Pydantic models produce structured tool output schemas.
Python `Literal` types restrict the support and healthcare inputs to specific
values; decimal-string schemas bound financial inputs. The server returns
explicit tool errors for invalid inputs. Tool annotations describe behavior
but don't grant or enforce permissions.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) uses the environment's own `sys.executable` for the
subprocess. Pinned client mode alone supplies synthetic discovery in this SDK,
so it explicitly sends `server/discover`, validates the returned versions,
and adopts the real result. No cached discovery is accepted as evidence.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) covers both support topics,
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
servers, and non-Windows execution weren't tested. The SDK's legacy
compatibility isn't disabled or covered by these tests.

## Summary and next steps

Return to the [three scenarios](../../README.md#three-illustrative-scenarios)
and compare their descriptions with the output. The sample retrieves synthetic
data and a review prompt; it doesn't enforce approval or call a model. Then
try the knowledge check in the parent lesson.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->