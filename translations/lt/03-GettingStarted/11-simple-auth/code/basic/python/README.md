# Apsaugokite MCP endpointą

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Prijunkite vietinį MCP klientą prie serverio, apsaugoto išdavėjo pateiktu prieigos raktu.

## Ką išmoksite

Sukonfigūruokite prieigos raktų tikrinimą ir atskirkite autentifikavimą nuo prieigos raktų išdavimo.

## Būtinosios sąlygos

Naudokite CPython **3.13.17**, **mcp==2.3.0**, ir **PyJWT==2.15.1**.
Jums reikia patikimo išdavėjo, galinčio išduoti prieigos raktą šiam vietiniam ištekliui.
Apie JWT, RS256 ir JWKS terminiją žr. [JWT laboratoriją](../../jwt-lab/python/README.md).

## Paruošimas ir paleidimas

Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS arba Linux naudokite `source .venv/bin/activate` ir
`[ -e .env ] || cp .env.example .env`. Kopijavimo veiksmas išsaugo esamą
`.env` failą.
Nustatykite `OAUTH_ISSUER` ir `OAUTH_JWKS_URL` kaip patikimą išdavėją ir jo viešojo
raktų rinkinio URL, taip pat nustatykite
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Iš šio išdavėjo gaukite RS256 prieigos raktą, kurio audience/resource lygus
į `MCP_RESOURCE` ir tikslia apimtimi `mcp:read`. Įdėkite jį į `MCP_ACCESS_TOKEN`.
Naudokite HTTPS išdavėjui ir JWKS, jei tai nėra vietinė kūrimo aplinka.

```powershell
python server.py
```

Paleiskite `python client.py` antrame terminale naudodami tą pačią aplinką.
Klientas aptinka šiuolaikinį serverį ir iškviečia `get_time`, kuris grąžina
UTC laiko žymą. Niekada neįkelkite į saugyklą `.env` arba nenaudokite teikėjo API rakto kaip
MCP prieigos rakto.

## Ko išmoksite

Oficialiojo SDK `TokenVerifier` ir `AuthSettings` užtikrina autentifikavimą,
tikslias apimtis ir ištekliaus susiejimą. Šiame etape naudojamas bendras
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), kuris tikrina RS256
parašus pagal JWKS, išdavėją, auditoriją, privalomus tapatybės teiginius ir
galiojimo pabaigą. Sprendimo etape reikalaujama `Admin.Write` vietoj `mcp:read`.
Nebėra nekintamo prieigos rakto ar pasirinktinės antraštės analizavimo tarpinės programinės įrangos.

SDK pateikia `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Neautentifikuotos užklausos gauna atsakymą 401 su `WWW-Authenticate` ir metaduomenų
nuoroda. Galiojantys prieigos raktai, neturintys reikiamos apimties, gauna atsakymą 403.
Prieigos rakto prašymas konkrečiam ištekliui atitinka RFC 8707.
Šiame pavyzdyje naudojamas jau turimas prieigos raktas; jame nerodomas interaktyvus
prisijungimas, sutikimas ar PKCE.

Paleiskite [bendruosius Python testus](../../../../tests/python/README.md) iš
saugyklos šakninio katalogo. Jie naudoja vietinį, tik testams skirtą JWKS išdavėją su tikrais RSA
parašais, o ne tikrinimo apėjimo priemonę. Integracijai su išoriniu išdavėju reikia
kredencialų ir patikimo išdavėjo.

Šaltinio pavyzdys: [oficialiojo SDK autorizacija](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Pasitikrinkite, ar supratote

Ar šiame pavyzdyje išduodami prieigos raktai? Ne. Jame tikrinami patikimo
išdavėjo prieigos raktai.

## Trikčių šalinimas

Jei klientas negali prisijungti, patikrinkite, ar serveris veikia 8000 prievade.
Jei gaunate atsakymą 401 arba 403, patikrinkite, ar prieigos rakto išdavėjas, auditorija, galiojimo laikas ir `mcp:read`
apimtis atitinka nustatymus. Nesidalykite prieigos raktu ar žurnalais, kuriuose jis yra.

## Santrauka

Serveris patikrina išdavėjo pateiktą prieigos raktą prieš apdorodamas užklausą.

## Kas toliau

Tęskite su [autentifikavimo sprendimu](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->