# Enterprise auth for Python

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run user delegation, client credentials extension, and Enterprise-Managed
Authorization wit local IdP, local MCP authorization server, and two
local MCP servers. Read di [lesson overview](../../README.md) first.

> [!CAUTION]
> Na teaching fixtures, no be production code. Dem dey sign tokens wit
> throwaway ES256 keys wey dem generate for memory, dem use fixed clock, and route
> "HTTP" requests through function calls. Dem no dey publish JWKS, rotate
> keys, store secrets safely, or open socket. For real deployments, use your identity provider and
> MCP SDK OAuth support.

## Wetin you need before you start and setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am wit `source .venv/bin/activate` instead.
Na only MCP SDK 2.3.0 get pin. E still install PyJWT and `cryptography`, wey
di fixtures dey use to sign tokens. To run di tests wit pytest, install
`"pytest>=9.2.0,<10"`too. Di standard library `unittest` runner dey work too.

## Run am

```powershell
python -W error demo.py
```

Di demo dey run eight scenarios and print one JSON report. Di report no ever
get token inside. Compare am wit di
[expected output](../../README.md#expected-output).

To generate di HTTP transcripts again for `../../transcripts`, run:

```powershell
python -W error demo.py --write-transcripts
```

One test dey compare di transcripts wey dem commit wit fresh output, so generate dem again
anytime wey you change fixture.

## Check say e work

```powershell
python -W error -m pytest -q
```

Or, if you no wan use pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Expect 33 tests to pass. Dem no need network: one test dey disable sockets and
run every scenario. Every test dey end wit audit wey check each token wey dem issue or
accept against limits wey dem take from configuration, so any flow wey widen
access go fail di test wey run am. See
[Check how di behavior be](../../README.md#verify-the-behavior) for di tests wey dem map
to each criterion.

## Wetin dey inside dis directory

| File | Wetin e dey do |
| --- | --- |
| `idp.py` | Enterprise IdP. E dey sign users in, then exchange ID token for ID-JAG (RFC 8693) under group policy. |
| `authorization_server.py` | MCP authorization server wey get pathful issuer. E support `authorization_code` wit PKCE, `refresh_token`, `client_credentials`, and JWT bearer grant for ID-JAGs. E no dey accept refresh tokens unless dem configure am. |
| `resource_server.py` | MCP server HTTP layer. E dey check `typ`, `iss`, `aud`, scope, and di `Mcp-Method` and `Mcp-Name` headers, and serve protected resource metadata. |
| `discovery.py` | E dey build metadata URLs in SEP-2351 order and check di metadata `issuer`. |
| `client.py` | Di three clients: user delegation, service, and EMA agent. E get RFC 9207 check, extension negotiation, fallback, and credentials wey issuer dey use as key. |
| `world.py` | E dey connect di parties inside one in-memory world, route requests by host and path, and reject any host wey no belong to am. |
| `tokens.py` | JWT signing and verification helpers wey na only for teaching. |
| `wire.py` | Small request and response types wey look like HTTP. |
| `asgi.py` | ASGI adapter wey make MCP SDK OAuth providers fit call di fixtures in-process. |
| `demo.py` | E dey run di scenarios, print di report, and render di transcripts. |
| `test_enterprise_auth.py` | Di tests. |

## Try different fixture setting

`world.build_world()` dey take keyword arguments wey dey change one thing at a time.
For example, turn off di ID-JAG profile for authorization server metadata
and give EMA agent fallback client. From dis directory:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Expected output:

```text
200 ['fallback:authorization_code']
```

Without `fallback=`, di agent dey raise `ExtensionUnavailable` before e send
any token request. Read `build_world` inside `world.py` for di other settings, like
such as `metadata_location`, `issue_refresh_tokens`, `include_iss`, and
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->