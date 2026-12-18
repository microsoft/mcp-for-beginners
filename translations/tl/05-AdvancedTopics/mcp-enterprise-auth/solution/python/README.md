# Enterprise authentication sa Python

> Itinatampok sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Patakbuhin ang user delegation, ang client credentials extension, at ang Enterprise-Managed
Authorization laban sa isang lokal na IdP, isang lokal na MCP authorization server, at dalawang
lokal na MCP server. Basahin muna ang [pangkalahatang-ideya ng aralin](../../README.md) .

> [!CAUTION]
> Mga pantulong na fixture ito para sa pagtuturo, hindi production code. Lumalagda ang mga ito sa mga token gamit ang
> mga pansamantalang ES256 key na ginagawa sa memorya, gumagamit ng nakapirming orasan, at dinaraan ang mga
> kahilingang "HTTP" sa pamamagitan ng mga function call. Hindi naglalathala ang mga ito ng JWKS, nagpapaikot ng
> mga key, ligtas na nag-iimbak ng mga lihim, o nagbubukas ng socket. Sa mga totoong deployment, gamitin ang iyong identity provider at
> ang suporta ng MCP SDK para sa OAuth.

## Mga paunang kailangan at pag-setup

Gamitin ang Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Sa Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
MCP SDK 2.3.0 lang ang naka-pin. Ini-install din nito ang PyJWT at `cryptography`, na
ginagamit ng mga fixture para lumagda sa mga token. Para patakbuhin ang mga test gamit ang pytest, i-install din ang
`"pytest>=9.2.0,<10"`. Gumagana rin ang `unittest` runner ng standard library.

## Patakbuhin

```powershell
python -W error demo.py
```

Nagpapatakbo ang demo ng walong senaryo at nagpi-print ng isang JSON report. Walang
token ang laman ng report. Ihambing ito sa
[inaasahang output](../../README.md#expected-output).

Para buuing muli ang mga HTTP transcript sa `../../transcripts`, patakbuhin:

```powershell
python -W error demo.py --write-transcripts
```

Inihahambing ng isang test ang mga naka-commit na transcript sa bagong output, kaya buuin muli ang mga ito
sa tuwing babaguhin mo ang isang fixture.

## Beripikahin

```powershell
python -W error -m pytest -q
```

O, kung walang pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Asahan ang 33 test na papasa. Hindi kailangan ng mga ito ng network: may isang test na nagdi-disable ng mga socket at
nagpapatakbo ng bawat senaryo. Nagtatapos ang bawat test sa isang audit na sumusuri sa bawat inilabas o
tinanggap na token ayon sa mga limitasyong itinakda sa configuration, kaya papalya ang test na nagpatakbo sa daloy
kung pinalalawak nito ang access. Tingnan ang
[Beripikahin ang gawi](../../README.md#verify-the-behavior) para sa mga test na itinugma
sa bawat pamantayan.

## Nilalaman ng direktoryong ito

| File | Gamit nito |
| --- | --- |
| `idp.py` | Enterprise IdP. Nagsa-sign in ng mga user, saka ipinagpapalit ang isang ID token para sa isang ID-JAG (RFC 8693) sa ilalim ng patakaran ng grupo. |
| `authorization_server.py` | MCP authorization server na may pathful na issuer. Sinusuportahan ang `authorization_code` na may PKCE, `refresh_token`, `client_credentials`, at ang JWT bearer grant para sa mga ID-JAG. Tinatanggihan nito ang mga refresh token maliban kung na-configure. |
| `resource_server.py` | HTTP layer ng MCP server. Sinusuri ang `typ`, `iss`, `aud`, scope, at ang `Mcp-Method` at `Mcp-Name` mga header, at naghahatid ng metadata para sa mga protektadong resource. |
| `discovery.py` | Binubuo ang mga metadata URL ayon sa pagkakasunud-sunod ng SEP-2351 at sinusuri ang metadata `issuer`. |
| `client.py` | Ang tatlong client: user delegation, service, at EMA agent. Kasama rin ang pagsusuri sa RFC 9207, negosasyon sa extension, fallback, at mga credential na nakatali sa issuer. |
| `world.py` | Pinag-uugnay ang mga kalahok sa iisang mundong nasa memorya, dinaraan ang mga request ayon sa host at path, at tinatanggihan ang anumang host na hindi nito pag-aari. |
| `tokens.py` | Mga pantulong para sa paglagda at pag-verify ng JWT na para lamang sa pagtuturo. |
| `wire.py` | Maliliit na uri ng request at response na kahugis ng HTTP. |
| `asgi.py` | Isang ASGI adapter para matawagan ng mga OAuth provider ng MCP SDK ang mga fixture habang nasa iisang proseso. |
| `demo.py` | Nagpapatakbo ng mga senaryo, nagpi-print ng report, at nagre-render ng mga transcript. |
| `test_enterprise_auth.py` | Ang mga test. |

## Sumubok ng ibang setting ng fixture

`world.build_world()` tumatanggap ng mga keyword argument na paisa-isang nagbabago ng isang bagay.
Halimbawa, i-off ang ID-JAG profile sa metadata ng authorization server
at magbigay ng fallback client sa EMA agent. Mula sa direktoryong ito:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Inaasahang output:

```text
200 ['fallback:authorization_code']
```

Kung wala ang `fallback=`, magtataas ng `ExtensionUnavailable` ang agent bago ito magpadala ng
anumang kahilingan para sa token. Basahin ang `build_world` sa `world.py` para sa iba pang setting, gaya ng
tulad ng `metadata_location`, `issue_refresh_tokens`, `include_iss`, at
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->