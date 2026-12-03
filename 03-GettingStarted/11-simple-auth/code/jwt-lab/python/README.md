# Learn signed JWT claims

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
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

## What you learn

JWT signing demonstrates integrity, not an OAuth login or authorization
server. The sample's generated key is only for learning; don't use this lab
to mint tokens for the protected server.
The [basic MCP server](../../basic/python/README.md) instead trusts an
external issuer's JWKS and requires a resource-bound access token.

Run the [shared Python tests](../../../../tests/python/README.md) from the
repository root for the lab and real HTTP verifier failure cases.
Interactive login and PKCE aren't implemented in this lab.

Reference: [PyJWT usage](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Check your understanding

Does signing a JWT implement OAuth login? No. Signing demonstrates integrity;
login and authorization need additional mechanisms.

## What's next

Continue with the [basic MCP server](../../basic/python/README.md).
