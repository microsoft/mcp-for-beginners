# Check Module 03 Python samples

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and MCP Python SDK **2.3.0**.

## Wetin you go learn

Use dis optional, intermediate reference together wit
[Testing and debugging](../../08-testing/README.md).
E dey inside dat lesson 45–90 minute estimate, no include setup.
You go run Python sample checks and know real MCP traffic from
simulated provider responses.

## Wetin you need first

Complete di [Python first server](../../01-first-server/solution/python/README.md)
and read [Module 02](../../../02-Security/README.md) before di authorization
examples. If you wan refresh your memory about clients, tools and transports, see
[Core concepts](../../../01-CoreConcepts/README.md). Start for di repository
root wit di virtual environment wey di first-server lesson use active. Run
`python --version` to confirm di interpreter.

## How di checks dey work

One *test fixture* dey prepare test and clean up aftawards. Dis fixtures dey start
servers for di local machine and generate temporary signing keys. Di model
provider na simulation; requests to di MCP servers na real. You no need
cloud account or access token.

## Run di suite

### Step 1: Install di test packages

For your active environment, run:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Step 2: Run both sets of tests

Give both directories to pytest so you fit check di samples and di calculator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Successful run go end wit pytest `passed` count and no failures. If
pytest no fit import package, use `python -m pip --version` to check di
environment before you repeat step 1. If test fail, run step 2 again wit
`-x` to stop for di first failure and see di name.

## Coverage by sample root

All paths wey dey below na relative to `03-GettingStarted`. For token terminology
(JWT and di public keys wey dem use verify am), see
[Simple authentication](../../11-simple-auth/README.md).
MRTR mean [multi-round-trip request][mrtr]: di
server fit ask im client for more input.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Sample root | Coverage |
| --- | --- |
| `01-first-server/solution/python` | Discovery, both tools and one template |
| `02-client/solution/python` | Client wey dem launch outside im own directory; optional code lookup over stdio |
| `03-llm-client/solution/python` | Tool result wey dem return to simulated model |
| `05-stdio-server/solution/python` | Four tools and invalid arguments |
| `06-http-streaming/solution/python` | Progress, routing and HTTP headers |
| `10-advanced/code/python` | Tool definitions, validation and client |
| `11-simple-auth/code/basic/python` | Token verification and `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Token signing; no MCP server |
| `11-simple-auth/solution/python` | Token verification and `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer header, tool listing and approval metadata against local stand-in; no Azure |
| `samples/python` | Calculator tools, division by zero and client |

Some examples dey share helpers: both authentication samples dey use di same
token checks.
Run both paths for step 2 so you go test di shared code and
di calculator. Di suite still dey compile Python snippets from selected lessons
and run di testing example and Toolkit calculator offline.

## Protocol and security checks

Discovery dey ask server wetin e support. Clients dey pin `mode="2026-07-28"`,
dey send real `server/discover` wey get
`client.session.send_discover("2026-07-28")`, validate `DiscoverResult`, and
adopt am. For dis SDK, `session.discover()` by itself dey return di synthetic
cached result wey pinned mode install. Automatic legacy fallback and one
synthetic result no be evidence of modern support.
Other tests dey inspect di messages directly. Dem dey check di result type,
whether dem fit reuse results, whether repeated tool lists dey stay in di
same order, and whether unsupported version dey return `-32022`.
Di tests dey exercise tools, resources and resource templates. Dis
servers no get prompts.

HTTP checks need POSTs wit matching version/method/name metadata and no
legacy initialization, session headers, or standalone GET stream.
Di authorization tests dey distinguish credentials wey no dey or no valid (401)
from credentials wey no get permission for di operation (403). Dem still
dey check signatures, expiry and di token issuer and intended recipient.
Di MRTR tests dey use [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), one test-only
elicitation server, instead of di Sampling examples wey dem don remove. Dem dey test
real stdio and HTTP calls, approval/decline/cancel, tampering, expiry,
changed arguments, rejection of continuation across tools and callers, and
identical replay. Di authenticated-subject test still dey use di real JWT
verifier from di authentication solution.

## Limits

Di suite no dey check any real model provider, sign-in or deployment.
Di test fixture dey keep records for memory; restart go lose dat data.
Sealed state no dey stop identical replay from creating another
record. Production mutations need durable, caller-bound idempotency and
authorization for each operation. Di fixture no be deployment sample.

Further reading: [official SDK testing](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
and [authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Check wetin you understand

If model-client test pass, which path e check? Di simulated model
fit ask for tool and receive im result through real MCP client and
server. E no test your live provider account.

## Summary and next step

You fit use local checks to test tools, transports and authorization
without sending data to provider. Go back to
[Testing and debugging](../../08-testing/README.md) to design your own check.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->