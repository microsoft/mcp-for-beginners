# Enterprise auth in Python

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run user delegation, the client credentials extension, and Enterprise-Managed
Authorization against a local IdP, a local MCP authorization server, and two
local MCP servers. Read the [lesson overview](../../README.md) first.

> [!CAUTION]
> These are teaching fixtures, not production code. They sign tokens with
> throwaway ES256 keys generated in memory, use a fixed clock, and route
> "HTTP" requests through function calls. They don't publish a JWKS, rotate
> keys, store secrets safely, or open a socket. Use your identity provider and
> the MCP SDK's OAuth support in real deployments.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
The only pin is MCP SDK 2.3.0. It also installs PyJWT and `cryptography`, which
the fixtures use to sign tokens. To run the tests with pytest, also install
`"pytest>=9.2.0,<10"`. The standard library's `unittest` runner works too.

## Run

```powershell
python -W error demo.py
```

The demo runs eight scenarios and prints one JSON report. The report never
contains a token. Compare it with the
[expected output](../../README.md#expected-output).

To regenerate the HTTP transcripts in `../../transcripts`, run:

```powershell
python -W error demo.py --write-transcripts
```

A test compares the committed transcripts with fresh output, so regenerate them
whenever you change a fixture.

## Verify

```powershell
python -W error -m pytest -q
```

Or, without pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Expect 33 passing tests. They need no network: one test disables sockets and
runs every scenario. Every test ends with an audit that checks each issued or
accepted token against limits taken from configuration, so a flow that widens
access fails the test that ran it. See
[Verify the behavior](../../README.md#verify-the-behavior) for the tests mapped
to each criterion.

## What's in this directory

| File | What it does |
| --- | --- |
| `idp.py` | Enterprise IdP. Signs users in, then exchanges an ID token for an ID-JAG (RFC 8693) under group policy. |
| `authorization_server.py` | MCP authorization server with a pathful issuer. Supports `authorization_code` with PKCE, `refresh_token`, `client_credentials`, and the JWT bearer grant for ID-JAGs. Declines refresh tokens unless configured. |
| `resource_server.py` | MCP server HTTP layer. Checks `typ`, `iss`, `aud`, scope, and the `Mcp-Method` and `Mcp-Name` headers, and serves protected resource metadata. |
| `discovery.py` | Builds metadata URLs in the SEP-2351 order and checks the metadata `issuer`. |
| `client.py` | The three clients: user delegation, service, and EMA agent. Also the RFC 9207 check, extension negotiation, fallback, and credentials keyed by issuer. |
| `world.py` | Wires the parties into one in-memory world, routes requests by host and path, and refuses any host it doesn't own. |
| `tokens.py` | Teaching-only JWT signing and verification helpers. |
| `wire.py` | Small HTTP-shaped request and response types. |
| `asgi.py` | An ASGI adapter so the MCP SDK's OAuth providers can call the fixtures in-process. |
| `demo.py` | Runs the scenarios, prints the report, and renders the transcripts. |
| `test_enterprise_auth.py` | The tests. |

## Try a different fixture setting

`world.build_world()` takes keyword arguments that change one thing at a time.
For example, turn off the ID-JAG profile in the authorization server metadata
and give the EMA agent a fallback client. From this directory:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Expected output:

```text
200 ['fallback:authorization_code']
```

Without `fallback=`, the agent raises `ExtensionUnavailable` before it sends
any token request. Read `build_world` in `world.py` for the other settings, such
as `metadata_location`, `issue_refresh_tokens`, `include_iss`, and
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->