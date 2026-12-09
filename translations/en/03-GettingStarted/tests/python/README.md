# Verify Module 03 Python samples

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and MCP Python SDK **2.3.0**.

## What you'll learn

Use this optional, intermediate reference with
[Testing and debugging](../../08-testing/README.md).
It's part of that lesson's 45–90 minute estimate, excluding setup.
You'll run the Python sample checks and distinguish real MCP traffic from
simulated provider responses.

## Prerequisites

Complete the [Python first server](../../01-first-server/solution/python/README.md)
and read [Module 02](../../../02-Security/README.md) before the authorization
examples. For a refresher on clients, tools and transports, see
[Core concepts](../../../01-CoreConcepts/README.md). Start in the repository
root with the first-server lesson's virtual environment active. Run
`python --version` to confirm the interpreter.

## How the checks work

A *fixture* prepares a test and cleans up afterward. These fixtures start
servers on the local machine and generate temporary signing keys. The model
provider is simulated; requests to the MCP servers are real. You don't need
a cloud account or an access token.

## Run the suite

### Step 1: Install the test packages

In your active environment, run:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Step 2: Run both sets of tests

Pass both directories to pytest so you check the samples and the calculator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

A successful run ends with pytest's `passed` count and no failures. If
pytest can't import a package, use `python -m pip --version` to check the
environment before repeating step 1. If a test fails, rerun step 2 with
`-x` to stop at the first failure and see its name.

## Coverage by sample root

All paths below are relative to `03-GettingStarted`. For token terminology
(JWT and the public keys used to verify one), see
[Simple authentication](../../11-simple-auth/README.md).
MRTR means [multi-round-trip request][mrtr]: the
server can ask its client for more input.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Sample root | Coverage |
| --- | --- |
| `01-first-server/solution/python` | Discovery, both tools and a template |
| `02-client/solution/python` | Client launched outside its own directory |
| `03-llm-client/solution/python` | Tool result returned to a simulated model |
| `05-stdio-server/solution/python` | Four tools and invalid arguments |
| `06-http-streaming/solution/python` | Progress, routing and HTTP headers |
| `10-advanced/code/python` | Tool definitions, validation and client |
| `11-simple-auth/code/basic/python` | Token verification and `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Token signing; no MCP server |
| `11-simple-auth/solution/python` | Token verification and `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer header, tool listing and approval metadata against a local stand-in; no Azure |
| `samples/python` | Calculator tools, division by zero and client |

Some examples share helpers: the two authentication samples use the same
token checks.
Run both paths in step 2 so that you exercise the shared code as well as
the calculator. The suite also compiles selected lessons' Python snippets
and runs the testing example and Toolkit calculator offline.

## Protocol and security checks

Discovery asks a server what it supports. Clients pin `mode="2026-07-28"`,
send an actual `server/discover` with
`client.session.send_discover("2026-07-28")`, validate `DiscoverResult`, and
adopt it. In this SDK, `session.discover()` alone returns the synthetic
cached result installed by pinned mode. Automatic legacy fallback and a
synthetic result aren't evidence of modern support.
Other tests inspect the messages directly. They check the result type,
whether results can be reused, whether repeated tool lists stay in the
same order, and whether an unsupported version returns `-32022`.
The tests exercise the tools, resources and resource templates. These
servers don't offer prompts.

HTTP checks require POSTs with matching version/method/name metadata and no
legacy initialization, session headers, or standalone GET stream.
The authorization tests distinguish missing or invalid credentials (401)
from credentials without permission for the operation (403). They also
check signatures, expiry and the token's issuer and intended recipient.
The MRTR tests use [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), a test-only
elicitation server, instead of the removed Sampling examples. They exercise
real stdio and HTTP calls, approval/decline/cancel, tampering, expiry,
changed arguments, cross-tool and cross-caller continuation rejection, and
identical replay. The authenticated-subject test still uses the real JWT
verifier from the authentication solution.

## Limits

The suite doesn't check a real model provider, sign-in or deployment.
The test fixture keeps records in memory; a restart loses that data.
Sealed state doesn't prevent an identical replay from creating another
record. Production mutations need durable, caller-bound idempotency and
per-operation authorization. The fixture isn't a deployment sample.

Further reading: [official SDK testing](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
and [authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Check your understanding

If a model-client test passes, which path did it check? The simulated model
can ask for a tool and receive its result through a real MCP client and
server. It didn't test your live provider account.

## Summary and next step

You can use the local checks to exercise tools, transports and authorization
without sending data to a provider. Return to
[Testing and debugging](../../08-testing/README.md) to design your own check.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->