# Protektahan ang isang MCP endpoint

Ang araling ito ay nakatuon sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ikonekta ang isang lokal na MCP client sa isang server na protektado ng token na ibinigay ng issuer.

## Mga matututunan mo

I-configure ang pag-verify ng token at tukuyin ang pagkakaiba ng authentication at pag-isyu ng token.

## Mga paunang kailangan

Gumamit ng CPython **3.13.17**, **mcp==2.3.0**, at **PyJWT==2.15.1**.
Kailangan mo ng pinagkakatiwalaang issuer na makapaglalabas ng access token para sa lokal na resource na ito.
Para sa mga terminong JWT, RS256 at JWKS, tingnan ang [laboratoryo ng JWT](../../jwt-lab/python/README.md).

## I-set up at patakbuhin

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Sa macOS o Linux, gamitin ang `source .venv/bin/activate` at
`[ -e .env ] || cp .env.example .env`. Pinananatili ng hakbang sa pagkopya ang umiiral nang
`.env` file.
Itakda ang `OAUTH_ISSUER` at `OAUTH_JWKS_URL` sa iyong pinagkakatiwalaang issuer at pampublikong
URL ng key set, at itakda ang
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Kumuha ng RS256 access token mula sa issuer na iyon na may audience/katumbas ng resource
sa `MCP_RESOURCE` at eksaktong scope na `mcp:read`. Ilagay ito sa `MCP_ACCESS_TOKEN`.
Gumamit ng HTTPS para sa issuer at JWKS sa labas ng lokal na development.

```powershell
python server.py
```

Patakbuhin ang `python client.py` sa pangalawang terminal gamit ang parehong environment.
Nadidiskubre ng client ang modernong server at tinatawag ang `get_time`, na nagbabalik ng
timestamp na UTC na may timezone. Huwag kailanman i-commit ang `.env` o gumamit ng provider API key bilang
MCP access token.

## Ano ang matututunan mo

Ang `TokenVerifier` at `AuthSettings` ng opisyal na SDK ay nagpapatupad ng authentication,
mga eksaktong scope, at resource binding. Ginagamit sa yugtong ito ang pinagsasaluhang
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), na sumusuri sa mga lagda ng RS256
laban sa JWKS, issuer, audience, mga kinakailangang identity claim, at
expiry. Nangangailangan ang solution stage ng `Admin.Write` sa halip na `mcp:read`.
Wala nang nakapirming token o custom middleware para sa pag-parse ng header.

Inilalathala ng SDK ang `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Ang mga hindi authenticated na tawag ay tumatanggap ng 401 kasama ang `WWW-Authenticate` at isang pointer sa metadata
pointer. Ang mga valid na token na walang kinakailangang scope ay tumatanggap ng 403.
Ang paghiling ng token para sa eksaktong resource ay sumusunod sa RFC 8707.
Gumagamit ang sample na ito ng umiiral nang token; hindi nito ipinapakita ang interactive na
pag-login, pahintulot, o PKCE.

Patakbuhin ang [mga shared na Python test](../../../../tests/python/README.md) mula sa
ugat ng repository. Gumagamit ang mga ito ng lokal na JWKS issuer na para lang sa test, na may totoong RSA
lagda, hindi verifier na lumalampas sa pag-verify. Nangangailangan ang integrasyon sa external issuer ng
mga kredensyal at isang pinagkakatiwalaang issuer.

Pattern ng source: [awtorisasyon ng opisyal na SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Suriin ang iyong pagkaunawa

Naglalabas ba ng access token ang sample na ito? Hindi. Bine-validate nito ang mga token mula sa isang pinagkakatiwalaang
issuer.

## Pag-troubleshoot

Kung hindi makakonekta ang client, tiyaking tumatakbo ang server sa port 8000.
Para sa 401 o 403, tiyaking tumutugma sa mga setting ang issuer, audience, expiry, at `mcp:read`
scope ng token. Huwag ibahagi ang token o mga log na naglalaman nito.

## Buod

Bine-validate ng server ang token na ibinigay ng issuer bago nito ihatid ang request.

## Ano ang susunod

Magpatuloy sa [solusyon sa authentication](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->