# Protect wan MCP endpoint

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Connect wan local MCP client to server wey token wey issuer provide dey protect.

## Wetin you go learn

Set up token verification and know di difference between authentication and token issuance.

## Wetin you need first

Use CPython **3.13.17**, **mcp==2.3.0**, and **PyJWT==2.15.1**.
You need trusted issuer wey fit issue access token for dis local resource.
For JWT, RS256 and JWKS terminology, check di [JWT lab](../../jwt-lab/python/README.md).

## Set up and run

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

For macOS or Linux, use `source .venv/bin/activate` and
`[ -e .env ] || cp .env.example .env`. Di copy step dey preserve file wey don already dey
`.env` file.
Set `OAUTH_ISSUER` and `OAUTH_JWKS_URL` to your trusted issuer and im public
key set URL, and set
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Get RS256 access token from dat issuer wey get audience/resource wey equal
to `MCP_RESOURCE` and exact scope `mcp:read`. Put am inside `MCP_ACCESS_TOKEN`.
Use HTTPS for di issuer and JWKS outside local development.

```powershell
python server.py
```

Run `python client.py` for second terminal, using di same environment.
Di client dey discover di modern server and call `get_time`, wey dey return
UTC timestamp wey dey aware of timezone. No ever commit `.env` or use provider API key as
MCP access token.

## Wetin you learn

Di official SDK im `TokenVerifier` and `AuthSettings` dey enforce authentication,
exact scopes, and resource binding. Dis stage dey use di shared
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), wey dey check RS256
signatures against JWKS, issuer, audience, required identity claims, and
expiry. Di solution stage require `Admin.Write` instead of `mcp:read`.
No fixed token or custom middleware wey dey parse headers remain.

Di SDK dey publish `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Unauthenticated calls go receive 401 with `WWW-Authenticate` and metadata
pointer. Valid tokens wey no get di required scope go receive 403.
To request token for di exact resource, follow RFC 8707.
Dis sample dey use token wey don already dey; e no dey show interactive
login, consent, or PKCE.

Run di [shared Python tests](../../../../tests/python/README.md) from di
repository root. Dem dey use local test-only JWKS issuer wit real RSA
signatures, no be verifier wey dey bypass checks. To integrate external issuer, you need
credentials and trusted issuer.

Source pattern: [official SDK authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Check wetin you understand

Dis sample dey issue access tokens? No. E dey validate tokens from trusted
issuer.

## How to solve common wahala

If di client no fit connect, check say di server dey run for port 8000.
If na 401 or 403, make sure say di token im issuer, audience, expiry, and `mcp:read`
scope match di settings. No share di token or logs wey get am inside.

## Summary

Di server dey validate token wey issuer provide before e serve di request.

## Wetin come next

Continue with di [authentication solution](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->