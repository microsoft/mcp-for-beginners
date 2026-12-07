# Verify scoped OAuth access tokens

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local MCP server that accepts scoped tokens from a trusted issuer.

## What you'll learn

Verify a token's signature and claims and require a specific scope.

## Prerequisites

Use CPython **3.13.17**, **mcp==2.3.0**, and **PyJWT==2.15.1**.
You need a trusted issuer that can issue an access token for this local resource.
For JWT, RS256 and JWKS terminology, see the
[JWT lab](../../code/jwt-lab/python/README.md).

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

On macOS or Linux, use `source .venv/bin/activate` and
`[ -e .env ] || cp .env.example .env`. The copy step preserves an existing
`.env` file.
Set `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, and `MCP_RESOURCE` for your trusted
authorization server and local endpoint. The resource must be
`http://127.0.0.1:8000/mcp` for this launch command.
Obtain an access token with that resource/audience and the exact scope
`Admin.Write`; set `MCP_ACCESS_TOKEN`. The verifier requires `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, and a space-delimited `scope` string.
Keep issuer configuration consistent with the token's exact issuer URL.
Use HTTPS for the issuer and JWKS outside local development.

```powershell
python server.py
```

In another terminal with the same environment, run `python client.py`.
The result contains the current time with a `+00:00` UTC offset.
Never commit `.env`. `util.py` verifies tokens; it no longer generates
tokens or writes credentials to `.env`.

## What you learn and verify

The server validates RS256 signatures through the configured JWKS URL,
issuer, audience, expiry, identity claims, and exact scope membership.
SDK `AuthSettings(validate_token_resource=True)` adds resource binding.
The SDK provides RFC 9728 protected-resource metadata and 401 challenges;
RFC 8707 binds issued tokens to this resource.
The server doesn't forward access tokens to another service.

The [basic stage](../../code/basic/python/README.md) shares this verifier but
requires `mcp:read`; this stage demonstrates a different authorization policy.
The [JWT lab](../../code/jwt-lab/python/README.md) explains signatures, not
OAuth issuance. Neither stage replaces a real authorization server.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. They exercise a real HTTP listener and test-only JWKS
issuer, malformed bearer headers, invalid signatures, issuer/audience/expiry
failures, exact-scope checks, metadata, UTC timestamps, and Host/Origin checks.
These offline tests don't establish external issuer integration or interactive
login/PKCE; those require a separate configured authorization server.

Source pattern: [official SDK authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Check your understanding

Does this server issue tokens? No. It validates access tokens from a configured
authorization server.

## Troubleshooting

If the client can't connect, check that the server is running on port 8000.
For a 401 or 403, confirm the token's issuer, audience, expiry, and
`Admin.Write` scope match the settings. Don't share the token or logs containing
it.

## Summary

The server validates issuer-provided tokens and enforces the required scope.

## What's next

Continue to [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->