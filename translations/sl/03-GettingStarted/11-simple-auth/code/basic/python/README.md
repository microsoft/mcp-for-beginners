# Zaščitite končno točko MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Povežite lokalnega odjemalca MCP s strežnikom, zaščitenim z žetonom, ki ga izda izdajatelj.

## Kaj se boste naučili

Nastavite preverjanje žetonov in razlikujte med preverjanjem pristnosti in izdajanjem žetonov.

## Predpogoji

Uporabite CPython **3.13.17**, **mcp==2.3.0**, in **PyJWT==2.15.1**.
Potrebujete zaupanja vrednega izdajatelja, ki lahko izda žeton dostopa za ta lokalni vir.
Za izraze JWT, RS256 in JWKS glejte [laboratorijsko vajo JWT](../../jwt-lab/python/README.md).

## Nastavitev in zagon

V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V macOS ali Linuxu uporabite `source .venv/bin/activate` in
`[ -e .env ] || cp .env.example .env`. Korak kopiranja ohrani obstoječo
`.env` datoteko.
Nastavite `OAUTH_ISSUER` in `OAUTH_JWKS_URL` na zaupanja vrednega izdajatelja in njegov javni
URL nabora ključev ter nastavite
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Pridobite žeton dostopa RS256 od tega izdajatelja z občinstvom/enako
vrednosti `MCP_RESOURCE` in natančnim obsegom `mcp:read`. Vstavite ga v `MCP_ACCESS_TOKEN`.
Zunaj lokalnega razvoja za izdajatelja in JWKS uporabite HTTPS.

```powershell
python server.py
```

Zaženite `python client.py` v drugem terminalu z istim okoljem.
Odjemalec odkrije sodobni strežnik in pokliče `get_time`, ki vrne
časovni žig UTC z informacijami o časovnem pasu. Nikoli ne vključite v sistem za nadzor različic `.env` ali uporabite ključa API ponudnika kot
žetona dostopa MCP.

## Kaj se naučite

Mehanizmi uradnega SDK-ja `TokenVerifier` in `AuthSettings` uveljavljajo preverjanje pristnosti,
natančne obsege in vezavo na vir. Ta stopnja uporablja skupni
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), ki preverja podpise RS256
glede na JWKS, izdajatelja, občinstvo, zahtevane identifikacijske zahtevke in
potek veljavnosti. Rešitev zahteva `Admin.Write` namesto `mcp:read`.
Ne ostaneta noben fiksni žeton ali vmesna programska oprema po meri za razčlenjevanje glav.

SDK objavi `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Nepreverjeni klici prejmejo 401 z `WWW-Authenticate` in kazalcem do metapodatkov
. Veljavni žetoni brez zahtevanega obsega prejmejo 403.
Zahteva za žeton za točno določen vir sledi RFC 8707.
Ta primer uporablja obstoječi žeton; ne prikazuje interaktivne
prijave, soglasja ali PKCE.

Zaženite [skupne teste Python](../../../../tests/python/README.md) iz
korena repozitorija. Uporabljajo lokalnega izdajatelja JWKS, namenjenega samo testiranju, z dejanskimi podpisi RSA,
ne pa obvodnega preverjevalnika. Integracija z zunanjim izdajateljem zahteva
poverilnice in zaupanja vrednega izdajatelja.

Vzorec izvorne kode: [avtorizacija uradnega SDK-ja](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Preverite svoje razumevanje

Ali ta primer izdaja žetone dostopa? Ne. Preverja žetone zaupanja vrednega
izdajatelja.

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali strežnik deluje na vratih 8000.
Pri napaki 401 ali 403 preverite, ali se izdajatelj, občinstvo, veljavnost in `mcp:read`
obseg žetona ujemajo z nastavitvami. Žetona ali dnevnikov, ki ga vsebujejo, ne delite.

## Povzetek

Strežnik preveri žeton, ki ga je izdal izdajatelj, preden obdela zahtevo.

## Kaj sledi

Nadaljujte z [rešitvijo za preverjanje pristnosti](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->