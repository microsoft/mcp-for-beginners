# Verify OAuth access token wey get specific scope

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local MCP server wey dey accept scoped tokens from trusted issuer.

## Wetin you go learn

Verify token signature and claims, and require one specific scope.

## Wetin you need first

Use CPython **3.13.17**, **mcp==2.3.0**, and **PyJWT==2.15.1**.
You need trusted issuer wey fit issue access token for dis local resource.
For JWT, RS256 and JWKS terminology, check
[JWT lab](../../code/jwt-lab/python/README.md).

## Set am up and run am

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

For macOS or Linux, use `source .venv/bin/activate` and
`[ -e .env ] || cp .env.example .env`. Di copy step dey preserve any
`.env` file.
Set `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, and `MCP_RESOURCE` for your trusted
authorization server and local endpoint. Di resource must be
`http://127.0.0.1:8000/mcp` for dis launch command.
Get access token wey get dat resource/audience and exact scope
`Admin.Write`; set `MCP_ACCESS_TOKEN`. Di verifier dey require `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, and one space-delimited `scope` string.
Make issuer configuration match the token exact issuer URL.
Use HTTPS for issuer and JWKS outside local development.

```powershell
python server.py
```

For another terminal wey get the same environment, run `python client.py`.
Di result get the current time wit one `+00:00` UTC offset.
No commit `.env`. `util.py` dey verify tokens; e no dey generate
tokens or write credentials to `.env`.

## Wetin you go learn and verify

Di server dey validate RS256 signatures through the configured JWKS URL,
issuer, audience, expiry, identity claims, and exact scope membership.
SDK `AuthSettings(validate_token_resource=True)` dey add resource binding.
Di SDK dey provide RFC 9728 protected-resource metadata and 401 challenges;
RFC 8707 dey bind issued tokens to dis resource.
Di server no dey forward access tokens to another service.

Di [basic stage](../../code/basic/python/README.md) dey share dis verifier but
dey require `mcp:read`; dis stage dey show different authorization policy.
Di [JWT lab](../../code/jwt-lab/python/README.md) dey explain signatures, no be
OAuth issuance. No stage dey replace real authorization server.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. Dem dey test real HTTP listener and test-only JWKS
issuer, malformed bearer headers, invalid signatures, issuer/audience/expiry
failures, exact-scope checks, metadata, UTC timestamps, and Host/Origin checks.
Dis offline tests no dey confirm integration wit external issuer or interactive
login/PKCE; dem need separate configured authorization server.

Source pattern: [official SDK authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Check wetin you don understand

Dis server dey issue tokens? No. E dey validate access tokens from configured
authorization server.

## Troubleshooting

If client no fit connect, check say server dey run for port 8000.
For 401 or 403, confirm the token issuer, audience, expiry, and
`Admin.Write` scope match the settings. No share the token or logs wey get
am.

## Summary

Di server dey validate tokens wey issuer provide and enforce the required scope.

## Wetin come next

Continue go [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->