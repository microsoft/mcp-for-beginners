# Pag-aralan ang mga nilagdaang claim ng JWT

Ang araling ito ay para sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lumagda at mag-verify ng lokal na token para sa pagtuturo nang hindi nagpapatakbo ng MCP server.

## Mga matututuhan mo

Tukuyin ang mga karaniwang claim ng JWT at ipaliwanag kung ano ang bineberipika ng isang lagda.

## Mga kinakailangan

Gumamit ng CPython **3.13.17** at **PyJWT[crypto]==2.15.1**.
Gumagamit ang mga kaugnay na MCP sample ng **mcp==2.3.0**; hindi naman kailangan ng prerequisite lab na ito na
magpatakbo ng MCP endpoint.

## Mag-set up at magpatakbo

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`.
Gumagawa ang programa ng pansamantalang RSA key, lumalagda ito sa isang RS256 JWT na may bisa nang limang minuto,
at bineberipika nito ang lagda, issuer, audience, at expiration bago i-print ang mga claim.
Hindi isinusulat sa disk ang key at token.

Ang output ay isang Python dictionary na naglalaman ng `iss` (issuer), `aud` (nilalayong
audience), `sub` (subject), `client_id`, `scope`, `iat` (oras ng pag-isyu), at
`exp` (pag-expire). Nagbabago ang mga oras sa bawat pagtakbo.

## Ang matututuhan mo

Ang mga JSON Web Token (JWT) ay naglalaman ng mga claim: mga pahayag gaya ng kung sino ang nag-isyu ng token at
kung para kanino ito nilayon. Ang RS256 ay isang algorithm ng lagda na gumagamit ng pribadong key
para lumagda at pampublikong key para mag-verify. Ang JWKS ay isang inilathalang hanay ng mga pampublikong key na
magagamit ng verifier para suriin ang mga lagda.

Ipinakikita ng paglagda sa JWT ang integridad, hindi ang pag-login sa OAuth o isang authorization
server. Para lamang sa pag-aaral ang key na ginagawa ng sample; huwag gamitin ang lab na ito
para gumawa ng mga token para sa protektadong server.
Ang [pangunahing MCP server](../../basic/python/README.md) ay sa halip nagtitiwala sa isang
panlabas na issuer ng JWKS at nangangailangan ng access token na nakatali sa resource.

Patakbuhin ang [mga Python test na pinagsasaluhan](../../../../tests/python/README.md) mula sa
ugat ng repository para sa lab at sa mga kaso ng pagkabigo ng totoong HTTP verifier.
Hindi ipinapatupad sa lab na ito ang interactive na pag-login at PKCE.

Sanggunian: [Paggamit ng PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Pag-troubleshoot

Kung hindi ma-import ng Python ang `jwt` o `cryptography`, i-activate ang virtual environment
at patakbuhin muli ang `python -m pip install -r requirements.txt` mula sa direktoryong ito.

## Suriin ang iyong pagkaunawa

Naipapatupad ba ng paglagda sa JWT ang pag-login sa OAuth? Hindi. Ipinakikita ng paglagda ang integridad;
nangangailangan ang pag-login at authorization ng mga karagdagang mekanismo.

## Buod

Pinoprotektahan ng lagda ng JWT ang mga claim laban sa pagbabagong hindi natutukoy; hindi nito
ipinapatupad ang pag-login.

## Ano ang susunod

Magpatuloy sa [pangunahing MCP server](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->