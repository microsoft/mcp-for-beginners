# Learn signed JWT claims

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sign and verify a local teaching token without starting an MCP server.

## What you'll learn

Identify common JWT claims and explain what a signature verifies.

## Prerequisites

Use CPython **3.13.17** and **PyJWT[crypto]==2.15.1**.
The surrounding MCP samples use **mcp==2.3.0**; this prerequisite lab doesn't
serve an MCP endpoint.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

On macOS or Linux, activate with `source .venv/bin/activate`.
The program generates an ephemeral RSA key, signs a five-minute RS256 JWT,
and verifies the signature, issuer, audience, and expiry before printing claims.
The key and token aren't written to disk.

The output is a Python dictionary containing `iss` (issuer), `aud` (intended
audience), `sub` (subject), `client_id`, `scope`, `iat` (issued-at time), and
`exp` (expiry). The times change on each run.

## What you learn

JSON Web Tokens (JWTs) carry claims: statements such as who issued a token and
who it's intended for. RS256 is a signature algorithm that uses a private key
to sign and a public key to verify. JWKS is a published set of public keys that
a verifier can use to check signatures.

JWT signing demonstrates integrity, not an OAuth login or authorization
server. The sample's generated key is only for learning; don't use this lab
to mint tokens for the protected server.
The [basic MCP server](../../basic/python/README.md) instead trusts an
external issuer's JWKS and requires a resource-bound access token.

Run the [shared Python tests](../../../../tests/python/README.md) from the
repository root for the lab and real HTTP verifier failure cases.
Interactive login and PKCE aren't implemented in this lab.

Reference: [PyJWT usage](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Troubleshooting

If Python can't import `jwt` or `cryptography`, activate the virtual environment
and rerun `python -m pip install -r requirements.txt` from this directory.

## Check your understanding

Does signing a JWT implement OAuth login? No. Signing demonstrates integrity;
login and authorization need additional mechanisms.

## Summary

A JWT signature protects claims from undetected modification; it doesn't
implement login.

## What's next

Continue with the [basic MCP server](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->