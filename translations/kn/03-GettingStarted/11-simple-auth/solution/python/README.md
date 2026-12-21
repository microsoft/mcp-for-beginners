# ಶ್ರೇಣಿಗೊಳಿಸಿದ OAuth access tokens ಪರಿಶೀಲಿಸಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ವಿಶ್ವಾಸಾರ್ಹ issuer‌ನಿಂದ ಶ್ರೇಣಿಗೊಳಿಸಿದ ಟೋಕನ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸುವ ಸ್ಥಳೀಯ MCP server ಅನ್ನು ಚಲಾಯಿಸಿ.

## ನೀವು ಕಲಿಯುವುದು

ಟೋಕನ್‌ನ ಸಹಿ ಮತ್ತು claims ಪರಿಶೀಲಿಸಿ, ನಿರ್ದಿಷ್ಟ scope ಅನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

CPython ಬಳಸಿ **3.13.17**, **mcp==2.3.0**, ಮತ್ತು **PyJWT==2.15.1**.
ಈ ಸ್ಥಳೀಯ resource ಗಾಗಿ access token ನೀಡಬಲ್ಲ ವಿಶ್ವಾಸಾರ್ಹ issuer ನಿಮಗೆ ಅಗತ್ಯವಿದೆ.
JWT, RS256 ಮತ್ತು JWKS ಪರಿಭಾಷೆಗಾಗಿ, ನೋಡಿ
[JWT ಪ್ರಯೋಗಾಲಯ](../../code/jwt-lab/python/README.md).

## ಹೊಂದಿಸಿ ಮತ್ತು ಚಲಾಯಿಸಿ

ಈ ಡೈರೆಕ್ಟರಿಯಿಂದ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS ಅಥವಾ Linux ನಲ್ಲಿ, ಬಳಸಿ `source .venv/bin/activate` ಮತ್ತು
`[ -e .env ] || cp .env.example .env`. ನಕಲು ಮಾಡುವ ಹಂತವು ಈಗಾಗಲೇ ಇರುವ
`.env` ಫೈಲ್ ಅನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ.
ಹೊಂದಿಸಿ `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, ಮತ್ತು `MCP_RESOURCE` ನಿಮ್ಮ ವಿಶ್ವಾಸಾರ್ಹ
authorization server ಮತ್ತು ಸ್ಥಳೀಯ endpoint ಗಾಗಿ. resource ಈ ಕೆಳಗಿನಂತಿರಬೇಕು
`http://127.0.0.1:8000/mcp` ಈ launch ಆಜ್ಞೆಗಾಗಿ.
ಆ resource ಹೊಂದಿರುವ access token ಪಡೆಯಿರಿ/audience ಮತ್ತು ನಿಖರವಾದ scope
`Admin.Write`; ಹೊಂದಿಸಿ `MCP_ACCESS_TOKEN`. verifier ಗೆ ಅಗತ್ಯವಿರುವುದು `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, ಮತ್ತು ಖಾಲಿ ಜಾಗಗಳಿಂದ ಬೇರ್ಪಡಿಸಿದ `scope` string.
issuer ಸಂರಚನೆಯನ್ನು ಟೋಕನ್‌ನ ನಿಖರ issuer URL ಗೆ ಹೊಂದಿಕೆಯಾಗುವಂತೆ ಇರಿಸಿ.
ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಯ ಹೊರಗೆ issuer ಮತ್ತು JWKS ಗಾಗಿ HTTPS ಬಳಸಿ.

```powershell
python server.py
```

ಅದೇ ಪರಿಸರವನ್ನು ಬಳಸುವ ಮತ್ತೊಂದು terminal ನಲ್ಲಿ, ಚಲಾಯಿಸಿ `python client.py`.
ಫಲಿತಾಂಶದಲ್ಲಿ ಪ್ರಸ್ತುತ ಸಮಯವು `+00:00` UTC offset ಜೊತೆಗೆ ಇರುತ್ತದೆ.
ಎಂದಿಗೂ commit ಮಾಡಬೇಡಿ `.env`. `util.py` ಟೋಕನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; ಇದು ಇನ್ನು ಮುಂದೆ
ಟೋಕನ್‌ಗಳನ್ನು ಸೃಷ್ಟಿಸುವುದಿಲ್ಲ ಅಥವಾ credentials ಅನ್ನು `.env`.

## ನೀವು ಕಲಿಯುವುದು ಮತ್ತು ಪರಿಶೀಲಿಸುವುದು

ಸಂರಚಿಸಿದ JWKS URL ಮೂಲಕ server RS256 ಸಹಿಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ,
issuer, audience, expiry, ಗುರುತಿನ claims ಮತ್ತು ನಿಖರ scope ಸದಸ್ಯತ್ವವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
SDK `AuthSettings(validate_token_resource=True)` resource binding ಅನ್ನು ಸೇರಿಸುತ್ತದೆ.
SDK RFC 9728 protected-resource metadata ಮತ್ತು 401 challenges ಒದಗಿಸುತ್ತದೆ;
RFC 8707 ನೀಡಲಾದ ಟೋಕನ್‌ಗಳನ್ನು ಈ resource ಗೆ ಬಂಧಿಸುತ್ತದೆ.
server access tokens ಅನ್ನು ಮತ್ತೊಂದು service ಗೆ ಕಳುಹಿಸುವುದಿಲ್ಲ.

ಈ [ಮೂಲ ಹಂತವು](../../code/basic/python/README.md) ಅದೇ verifier ಅನ್ನು ಬಳಸುತ್ತದೆ, ಆದರೆ
ಅಗತ್ಯವಿರಿಸುತ್ತದೆ `mcp:read`; ಈ ಹಂತವು ವಿಭಿನ್ನ authorization ನೀತಿಯನ್ನು ತೋರಿಸುತ್ತದೆ.
ಈ [JWT ಪ್ರಯೋಗಾಲಯವು](../../code/jwt-lab/python/README.md) ಸಹಿಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ, ಆದರೆ
OAuth ನೀಡುವಿಕೆಯನ್ನು ವಿವರಿಸುವುದಿಲ್ಲ. ಈ ಎರಡೂ ಹಂತಗಳು ನೈಜ authorization server ಗೆ ಪರ್ಯಾಯವಲ್ಲ.

ಚಲಾಯಿಸಿ [ಹಂಚಿಕೊಂಡ Python ಪರೀಕ್ಷೆಗಳನ್ನು](../../../tests/python/README.md) ಇಲ್ಲಿಂದ
repository root. ಇವು ನೈಜ HTTP listener ಮತ್ತು ಪರೀಕ್ಷೆಗಾಗಿ ಮಾತ್ರದ JWKS issuer ಅನ್ನು ಬಳಸಿ, ದೋಷಪೂರಿತ bearer headers, ಅಮಾನ್ಯ ಸಹಿಗಳು, issuer
ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಗಳು, ಅಮಾನ್ಯ bearer headers, ಅಮಾನ್ಯ ಸಹಿಗಳು, issuer/audience/expiry
ವೈಫಲ್ಯಗಳು, ನಿಖರ scope ಪರಿಶೀಲನೆಗಳು, metadata, UTC timestamps ಮತ್ತು Host/Origin ಪರಿಶೀಲನೆಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ.
ಈ ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳು ಬಾಹ್ಯ issuer ಏಕೀಕರಣ ಅಥವಾ ಸಂವಾದಾತ್ಮಕ
ಲಾಗಿನ್/PKCE ಅನ್ನು ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ; ಅವುಗಳಿಗೆ ಪ್ರತ್ಯೇಕವಾಗಿ ಸಂರಚಿಸಿದ authorization server ಅಗತ್ಯವಿದೆ.

ಮೂಲ ಮಾದರಿ: [ಅಧಿಕೃತ SDK authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಈ server ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆಯೇ? ಇಲ್ಲ. ಇದು ಸಂರಚಿಸಿದ
authorization server‌ನಿಂದ ಬಂದ access tokens ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

## ದೋಷನಿವಾರಣೆ

client ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ, server port 8000 ನಲ್ಲಿ ಚಲಿಸುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.
401 ಅಥವಾ 403 ಬಂದರೆ, ಟೋಕನ್‌ನ issuer, audience, expiry ಮತ್ತು
`Admin.Write` scope ಸಂರಚನೆಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ಟೋಕನ್ ಅಥವಾ ಅದನ್ನು ಒಳಗೊಂಡಿರುವ logs ಅನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಡಿ
ಅದನ್ನು.

## ಸಾರಾಂಶ

server issuer ಒದಗಿಸಿದ ಟೋಕನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು ಅಗತ್ಯವಿರುವ scope ಅನ್ನು ಜಾರಿಗೊಳಿಸುತ್ತದೆ.

## ಮುಂದೇನು

ಮುಂದುವರಿಯಿರಿ [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->