# Learn about signed JWT claims

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sign and verify one local teaching token without starting MCP server.

## Wetin you go learn

Identify common JWT claims and explain wetin signature dey verify.

## Wetin you need before you start

Use CPython **3.13.17** and **PyJWT[crypto]==2.15.1**.
The MCP samples wey dey around am use **mcp==2.3.0**; dis lab wey need am no
serve any MCP endpoint.

## Set am up and run am

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

For macOS or Linux, activate am with `source .venv/bin/activate`.
The program dey generate temporary RSA key, sign RS256 JWT wey go last five minutes,
and verify the signature, issuer, audience, and expiry before e print the claims.
Dem no dey write the key and token for disk.

The output na Python dictionary wey get `iss` (issuer), `aud` (wey dem intend am for
audience), `sub` (subject), `client_id`, `scope`, `iat` (time wey dem issue am), and
`exp` (expiry). The times dey change every time you run am.

## Wetin you go learn

JSON Web Tokens (JWTs) dey carry claims: statements like who issue token and
who dem intend am for. RS256 na signature algorithm wey dey use private key
to sign and public key to verify. JWKS na published set of public keys wey
verifier fit use to check signatures.

JWT signing dey show integrity, e no be OAuth login or authorization
server. The key wey the sample generate na for learning only; no use dis lab
to mint tokens for the protected server.
The [basic MCP server](../../basic/python/README.md) instead dey trust
external issuer JWKS and dey require access token wey dem bind to resource.

Run the [shared Python tests](../../../../tests/python/README.md) from the
repository root for the lab and real HTTP verifier failure cases.
Dis lab no implement interactive login and PKCE.

Reference: [PyJWT usage](https://pyjwt.readthedocs.io/en/stable/usage.html).

## How to solve problems

If Python no fit import `jwt` or `cryptography`, activate the virtual environment
and run am again `python -m pip install -r requirements.txt` from dis directory.

## Check wetin you understand

Signing JWT mean say you don implement OAuth login? No. Signing dey show integrity;
login and authorization need extra mechanisms.

## Summary

JWT signature dey protect claims make nobody fit change dem without detection; e no
implement login.

## Wetin to do next

Continue with the [basic MCP server](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->