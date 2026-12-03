# Verify Module 03 Python samples

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and **mcp==2.3.0**.

## Run the suite

From the repository root in an activated virtual environment:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

The exact two pytest paths above are also the CI contract. No cloud
credentials, global installs, TLS exceptions, or running services are needed.
Fixtures start real loopback listeners and stop them after each test.
The JWT fixture generates ephemeral RSA keys and serves JWKS locally.
Only cloud provider calls are mocked; MCP and signature verification aren't.

## Coverage by sample root

All paths below are relative to `03-GettingStarted`.

| Sample root | Coverage |
|---|---|
| `01-first-server/solution/python` | Real stdio discovery, both tools, resource template, client |
| `02-client/solution/python` | Real stdio discovery, tool, template, working-directory-independent client |
| `03-llm-client/solution/python` | Real stdio plus a provider-selected MCP call and tool result returned to the model |
| `05-stdio-server/solution/python` | Low-level handler schemas, all four tools, invalid arguments |
| `06-http-streaming/solution/python` | Real stateless HTTP, increasing progress, routing headers, Host/Origin validation |
| `10-advanced/code/python` | Low-level schema/handler registry, validation, standalone client |
| `11-simple-auth/code/basic/python` | Real HTTP/JWKS verification and `mcp:read` policy |
| `11-simple-auth/code/jwt-lab/python` | Retained JWT prerequisite: real RS256 signing and claim verification; no MCP endpoint |
| `11-simple-auth/solution/python` | Real HTTP/JWKS verification and `Admin.Write` policy |
| `14-sampling/code/python` | Blog creation/listing with MRTR and state protection |
| `14-sampling/solution/python` | Product creation/listing with MRTR and provider callback |
| `samples/python` | All calculator tools, zero divisor, standalone protocol smoke |

The basic auth stage imports the solution's `util.py`. The product client
imports the blog client's `provider.py`. Validate both dependent roots when
either helper changes; the combined suite does so.
The suite also compiles every edited shared-lesson Python fence and executes
the complete testing example and the toolkit calculator solution offline.

## Protocol and security checks

Clients pin `mode="2026-07-28"`, send an actual `server/discover` with
`client.session.send_discover("2026-07-28")`, validate `DiscoverResult`, and
adopt it. In this SDK, `session.discover()` alone returns the synthetic
cached result installed by pinned mode. Automatic legacy fallback and a
synthetic result aren't evidence of modern support.
Wire tests check `resultType`, discovery cache hints,
deterministic tool lists, invalid arguments, and unsupported-version `-32022`.
Every exposed tool and resource/template is exercised. Current server roots
don't expose prompts; their prompt lists are empty.

HTTP checks require POSTs with matching version/method/name metadata and no
legacy initialization, session headers, or standalone GET stream.
Auth checks cover 401 metadata challenges, 403 exact-scope failures, malformed
bearer headers, invalid signatures, issuer/audience/expiry rejection, aware
UTC timestamps, and Host/Origin boundaries.
MRTR checks cover successful callbacks, the intermediate `InputRequiredResult`,
tampering, cross-request replay, expiration, and authenticated caller binding.

## Limits

Live cloud completions and external identity-provider integration are
**UNVERIFIED** without credentials. Offline access-token tests don't prove
interactive login, consent, PKCE, deployment, or multi-worker operation.
SDK state is protected but isn't a single-use capability: identical request
replays can repeat a side effect. These in-memory catalogs aren't persistent
or production idempotency stores. SDK process-local state keys don't survive
restarts; configure shared keys securely before scaling.

Grounding: [official SDK testing](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
and [authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).
