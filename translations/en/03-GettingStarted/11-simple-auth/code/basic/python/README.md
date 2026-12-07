# Protect an MCP endpoint

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Connect a local MCP client to a server protected by an issuer-provided token.

## What you'll learn

Configure token verification and distinguish authentication from token issuance.

## Prerequisites

Use CPython **3.13.17**, **mcp==2.3.0**, and **PyJWT==2.15.1**.
You need a trusted issuer that can issue an access token for this local resource.
For JWT, RS256 and JWKS terminology, see the [JWT lab](../../jwt-lab/python/README.md).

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
Set `OAUTH_ISSUER` and `OAUTH_JWKS_URL` to your trusted issuer and its public
key set URL, and set
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obtain an RS256 access token from that issuer with audience/resource equal
to `MCP_RESOURCE` and the exact scope `mcp:read`. Put it in `MCP_ACCESS_TOKEN`.
Use HTTPS for the issuer and JWKS outside local development.

```powershell
python server.py
```

Run `python client.py` in a second terminal using the same environment.
The client discovers the modern server and calls `get_time`, which returns
an aware UTC timestamp. Never commit `.env` or use a provider API key as an
MCP access token.

## What you learn

The official SDK's `TokenVerifier` and `AuthSettings` enforce authentication,
exact scopes, and resource binding. This stage uses the shared
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), which checks RS256
signatures against JWKS, issuer, audience, required identity claims, and
expiry. The solution stage requires `Admin.Write` instead of `mcp:read`.
No fixed token or custom header-parsing middleware remains.

The SDK publishes `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Unauthenticated calls receive 401 with `WWW-Authenticate` and a metadata
pointer. Valid tokens without the required scope receive 403.
Requesting a token for the exact resource follows RFC 8707.
This sample consumes an existing token; it doesn't demonstrate interactive
login, consent, or PKCE.

Run the [shared Python tests](../../../../tests/python/README.md) from the
repository root. They use a local test-only JWKS issuer with real RSA
signatures, not a bypass verifier. External issuer integration requires
credentials and a trusted issuer.

Source pattern: [official SDK authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Check your understanding

Does this sample issue access tokens? No. It validates tokens from a trusted
issuer.

## Troubleshooting

If the client can't connect, check that the server is running on port 8000.
For a 401 or 403, confirm the token's issuer, audience, expiry, and `mcp:read`
scope match the settings. Don't share the token or logs containing it.

## Summary

The server validates an issuer-provided token before serving the request.

## What's next

Continue with the [authentication solution](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->