# I-verify ang mga OAuth access token na may partikular na saklaw

Tinututukan ng araling ito ang [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na MCP server na tumatanggap ng mga token na may partikular na saklaw mula sa pinagkakatiwalaang issuer.

## Ano ang matututuhan mo

I-verify ang lagda at mga claim ng token, at hingin ang isang partikular na scope.

## Mga kinakailangan

Gumamit ng CPython **3.13.17**, **mcp==2.3.0**, at **PyJWT==2.15.1**.
Kailangan mo ng pinagkakatiwalaang issuer na makapag-iisyu ng access token para sa lokal na resource na ito.
Para sa mga terminong JWT, RS256, at JWKS, tingnan ang
[Laboratoryo ng JWT](../../code/jwt-lab/python/README.md).

## Pag-set up at pagpapatakbo

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Sa macOS o Linux, gamitin ang `source .venv/bin/activate` at
`[ -e .env ] || cp .env.example .env`. Pinananatili ng hakbang sa pagkopya ang umiiral na
`.env` file.
Itakda ang `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, at `MCP_RESOURCE` para sa iyong pinagkakatiwalaang
authorization server at lokal na endpoint. Dapat ang resource ay
`http://127.0.0.1:8000/mcp` para sa command na ito sa paglulunsad.
Kumuha ng access token na may ganoong resource/audience at eksaktong scope
`Admin.Write`; itakda ang `MCP_ACCESS_TOKEN`. Hinihingi ng verifier ang `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, at isang `scope` string na pinaghihiwalay ng mga espasyo.
Panatilihing pare-pareho ang configuration ng issuer at ang eksaktong URL ng issuer sa token.
Gumamit ng HTTPS para sa issuer at JWKS sa labas ng lokal na development.

```powershell
python server.py
```

Sa isa pang terminal na may parehong environment, patakbuhin ang `python client.py`.
Kasama sa resulta ang kasalukuyang oras na may `+00:00` UTC offset.
Huwag kailanman i-commit ang `.env`. `util.py` nagve-verify ng mga token; hindi na ito gumagawa ng
mga token o nagsusulat ng mga kredensyal sa `.env`.

## Ang matututuhan at mave-verify mo

Bine-validate ng server ang mga lagda ng RS256 sa pamamagitan ng naka-configure na JWKS URL,
issuer, audience, expiration, mga identity claim, at eksaktong pagtutugma ng scope.
SDK `AuthSettings(validate_token_resource=True)` ang nagdaragdag ng resource binding.
Nagbibigay ang SDK ng metadata ng protected resource na sumusunod sa RFC 9728 at mga 401 challenge;
itinatali ng RFC 8707 ang mga iniisyung token sa resource na ito.
Hindi ipinapasa ng server ang mga access token sa ibang serbisyo.

Ang [pangunahing yugto](../../code/basic/python/README.md) ay gumagamit ng parehong verifier na ito ngunit
nangangailangan ng `mcp:read`; nagpapakita ang yugtong ito ng ibang patakaran sa awtorisasyon.
Ipinapaliwanag ng [laboratoryo ng JWT](../../code/jwt-lab/python/README.md) ang mga lagda, hindi ang
pag-iisyu ng OAuth. Hindi kapalit ng tunay na authorization server ang alinmang yugto.

Patakbuhin ang [mga pinagsasaluhang Python test](../../../tests/python/README.md) mula sa
ugat ng repositoryo. Sinusubukan ng mga ito ang isang tunay na HTTP listener at pang-test lamang na JWKS
issuer, mga maling bearer header, mga di-wastong lagda, issuer/audience/expiration
na nagdudulot ng mga pagkabigo, mga pagsusuri ng eksaktong scope, metadata, UTC timestamp, at mga pagsusuri sa Host/at Origin.
Hindi pinatutunayan ng mga offline test na ito ang integrasyon sa panlabas na issuer o ang interactive na
pag-login/sa pamamagitan ng PKCE; kailangan ng mga iyon ng hiwalay na naka-configure na authorization server.

Pinagmulan ng pattern: [opisyal na awtorisasyon ng SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Suriin kung naunawaan mo

Nag-iisyu ba ng mga token ang server na ito? Hindi. Bine-validate nito ang mga access token mula sa naka-configure na
authorization server.

## Pag-troubleshoot

Kung hindi makakonekta ang client, tiyaking tumatakbo ang server sa port 8000.
Para sa 401 o 403, tiyaking tumutugma ang issuer, audience, expiration, at
`Admin.Write` scope ng token sa mga setting. Huwag ibahagi ang token o ang mga log na naglalaman
nito.

## Buod

Bine-validate ng server ang mga token na ibinigay ng issuer at ipinapatupad nito ang kinakailangang scope.

## Ano ang susunod

Magpatuloy sa [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->