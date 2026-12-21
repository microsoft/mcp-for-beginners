# Sužinokite apie pasirašytus JWT teiginius

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pasirašykite ir patikrinkite vietinį mokomąjį žetoną nepradėdami MCP serverio.

## Ko išmoksite

Atpažinti įprastus JWT teiginius ir paaiškinti, ką patvirtina parašas.

## Būtinosios sąlygos

Naudokite CPython **3.13.17** ir **PyJWT[crypto]==2.15.1**.
Kituose MCP pavyzdžiuose naudojama **mcp==2.3.0**; tačiau šiame parengiamajame praktiniame darbe
MCP galinis taškas neteikiamas.

## Paruošimas ir paleidimas

Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

„macOS“ arba „Linux“ sistemoje aktyvinkite naudodami `source .venv/bin/activate`.
Programa sugeneruoja trumpalaikį RSA raktą, pasirašo penkias minutes galiojantį RS256 JWT
ir prieš išspausdindama teiginius patikrina parašą, išdavėją, auditoriją ir galiojimo laiką.
Raktas ir žetonas neįrašomi į diską.

Išvestis yra Python žodynas, kuriame yra `iss` (išdavėjas), `aud` (numatyta
auditorija), `sub` (subjektas), `client_id`, `scope`, `iat` (išdavimo laikas)ir
`exp` (galiojimo pabaiga)Laikai pasikeičia kiekvieną kartą paleidus programą.

## Ko išmoksite

JSON žiniatinklio žetonai (JWT) perduoda teiginius: tokius kaip kas išdavė žetoną ir
kam jis skirtas. RS256 yra parašo algoritmas, kuris naudoja privatųjį raktą
pasirašyti, o viešąjį raktą – patikrinti. JWKS yra viešai paskelbtas viešųjų raktų rinkinys, kurį
tikrintojas gali naudoti parašams patikrinti.

JWT pasirašymas parodo vientisumą, bet neįgyvendina OAuth prisijungimo ar autorizavimo
serverio. Pavyzdyje sugeneruotas raktas skirtas tik mokymuisi; nenaudokite šio praktinio darbo
žetonams apsaugotam serveriui kurti.
Tuo tarpu [pagrindinis MCP serveris](../../basic/python/README.md) pasitiki
išorinio išdavėjo JWKS ir reikalauja su ištekliumi susieto prieigos žetono.

Paleiskite [bendruosius Python testus](../../../../tests/python/README.md) iš
saugyklos šakninio katalogo – jie apima šį praktinį darbą ir tikro HTTP tikrintuvo klaidų atvejus.
Šiame praktiniame darbe interaktyvus prisijungimas ir PKCE neįgyvendinti.

Nuoroda: [PyJWT naudojimas](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Trikčių šalinimas

Jei Python nepavyksta importuoti `jwt` arba `cryptography`, aktyvinkite virtualiąją aplinką
ir iš naujo paleiskite `python -m pip install -r requirements.txt` šiame kataloge.

## Pasitikrinkite, ką išmokote

Ar JWT pasirašymas įgyvendina OAuth prisijungimą? Ne. Pasirašymas parodo vientisumą;
prisijungimui ir autorizavimui reikia papildomų mechanizmų.

## Santrauka

JWT parašas apsaugo teiginius nuo nepastebėto pakeitimo; jis neįgyvendina
prisijungimo.

## Kas toliau

Tęskite nagrinėdami [pagrindinį MCP serverį](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->