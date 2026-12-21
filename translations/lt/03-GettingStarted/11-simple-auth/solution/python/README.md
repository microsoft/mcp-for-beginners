# Aprėptimi apribotų OAuth prieigos žetonų tikrinimas

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį MCP serverį, kuris priima aprėptimi apribotus žetonus iš patikimo išdavėjo.

## Ko išmoksite

Tikrinti žetono parašą ir teiginius bei reikalauti konkrečios aprėpties.

## Būtinosios sąlygos

Naudokite CPython **3.13.17**, **mcp==2.3.0**, ir **PyJWT==2.15.1**.
Jums reikia patikimo išdavėjo, galinčio išduoti prieigos žetoną šiam vietiniam ištekliui.
JWT, RS256 ir JWKS terminų paaiškinimus rasite
[JWT laboratorijoje](../../code/jwt-lab/python/README.md).

## Nustatykite ir paleiskite

Iš šio katalogo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS arba Linux sistemoje naudokite `source .venv/bin/activate` ir
`[ -e .env ] || cp .env.example .env`. Kopijuojant išsaugomas jau esamas
`.env` failas.
Nustatykite `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, o `MCP_RESOURCE` savo patikimam
autorizavimo serveriui ir vietiniam galiniam taškui. Šiai paleidimo komandai išteklius turi būti
`http://127.0.0.1:8000/mcp` nustatytas.
Gaukite prieigos žetoną su šio ištekliaus/auditorija ir tikslia aprėptimi
`Admin.Write`; nustatykite `MCP_ACCESS_TOKEN`. Tikrintuvas reikalauja `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, o reikšmės turi būti atskirtos tarpais `scope` eilutės.
Išdavėjo konfigūracija turi atitikti tikslų žetone nurodytą išdavėjo URL.
Ne vietinio kūrimo aplinkoje išdavėjui ir JWKS naudokite HTTPS.

```powershell
python server.py
```

Kitame terminale, naudodami tą pačią aplinką, paleiskite `python client.py`.
Rezultate pateikiamas dabartinis laikas su `+00:00` UTC poslinkiu.
Niekada neįkelkite į saugyklą `.env`. `util.py` tikrina žetonus; jis nebegeneruoja
žetonų ir nerašo prisijungimo duomenų į `.env`.

## Ko išmoksite ir ką patikrinsite

Serveris tikrina RS256 parašus naudodamas sukonfigūruotą JWKS URL,
išdavėją, auditoriją, galiojimo pabaigą, tapatybės teiginius ir tikslų aprėpties atitikimą.
SDK `AuthSettings(validate_token_resource=True)` prideda ištekliaus susiejimą.
SDK pateikia RFC 9728 apsaugoto ištekliaus metaduomenis ir 401 iššūkius;
RFC 8707 susieja išduotus žetonus su šiuo ištekliumi.
Serveris neperduoda prieigos žetonų kitai paslaugai.

„ [pagrindinis etapas](../../code/basic/python/README.md) naudoja tą patį tikrintuvą, tačiau
reikalauja `mcp:read`; šiame etape parodoma kita autorizavimo politika.
„ [JWT laboratorijoje](../../code/jwt-lab/python/README.md) aiškinami parašai, o ne
OAuth išdavimas. Nė vienas etapas nepakeičia tikro autorizavimo serverio.

Paleiskite [bendruosius Python testus](../../../tests/python/README.md) iš
saugyklos šakninio katalogo. Jie tikrina tikrą HTTP klausyklę ir tik testams skirtą JWKS
išdavėją, netaisyklingas „Bearer“ antraštes, neteisingus parašus, išdavėjo/auditorijos/galiojimo pabaigos
klaidas, tikslios aprėpties patikras, metaduomenis, UTC laiko žymas ir Host/Origin patikras.
Šie autonominiai testai nepatvirtina integracijos su išoriniu išdavėju ar interaktyvaus
prisijungimo/PKCE; tam reikia atskirai sukonfigūruoto autorizavimo serverio.

Šaltinio pavyzdys: [oficialus SDK autorizavimas](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Pasitikrinkite, ar supratote

Ar šis serveris išduoda žetonus? Ne. Jis tikrina prieigos žetonus iš sukonfigūruoto
autorizavimo serverio.

## Trikčių šalinimas

Jei klientui nepavyksta prisijungti, patikrinkite, ar serveris veikia 8000 prievade.
Jei gaunate 401 arba 403 klaidą, patikrinkite žetono išdavėją, auditoriją, galiojimo pabaigą ir tai, ar
`Admin.Write` aprėptis atitinka nustatymus. Nesidalykite žetonu ar žurnalais, kuriuose jis yra
.

## Santrauka

Serveris tikrina išdavėjo pateiktus žetonus ir užtikrina reikiamą aprėptį.

## Kas toliau

Tęskite mokymąsi apie [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->