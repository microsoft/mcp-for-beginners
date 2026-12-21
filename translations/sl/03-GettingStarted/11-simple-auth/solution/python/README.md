# Preverjanje žetonov OAuth z omejenim obsegom

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite lokalni strežnik MCP, ki sprejema žetone z omejenim obsegom zaupanja vrednega izdajatelja.

## Kaj se boste naučili

Preveriti podpis in zahtevke žetona ter zahtevati določen obseg.

## Predpogoji

Uporabite CPython **3.13.17**, **mcp==2.3.0**, in **PyJWT==2.15.1**.
Potrebujete zaupanja vrednega izdajatelja, ki lahko izda žeton za dostop do tega lokalnega vira.
Za izraze JWT, RS256 in JWKS glejte
[delavnico o JWT](../../code/jwt-lab/python/README.md).

## Nastavitev in zagon

V tem imeniku zaženite:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

V sistemih macOS ali Linux uporabite `source .venv/bin/activate` in
`[ -e .env ] || cp .env.example .env`. Korak kopiranja ohrani obstoječo
`.env` datoteko.
Nastavite `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, in `MCP_RESOURCE` za svoj zaupanja vreden
avtorizacijski strežnik in lokalno končno točko. Vir mora biti
`http://127.0.0.1:8000/mcp` za ta ukaz za zagon.
Pridobite žeton za dostop s tem virom/občinstvo in točen obseg
`Admin.Write`; nastavite `MCP_ACCESS_TOKEN`. Preverjevalnik zahteva `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, in z razmiki ločen `scope` niz.
Konfiguracijo izdajatelja uskladite s točnim URL-jem izdajatelja v žetonu.
Zunaj lokalnega razvoja za izdajatelja in JWKS uporabite HTTPS.

```powershell
python server.py
```

V drugem terminalu z istim okoljem zaženite `python client.py`.
Rezultat vsebuje trenutni čas z `+00:00` odmikom UTC.
Nikoli ne dodajte v repozitorij `.env`. `util.py` preverja žetone; ne ustvarja več
žetonov ali zapisuje poverilnic v `.env`.

## Kaj se boste naučili in preverili

Strežnik preverja podpise RS256 prek nastavljenega URL-ja JWKS,
izdajatelja, občinstvo, potek veljavnosti, identifikacijske zahtevke in natančno ujemanje obsega.
SDK `AuthSettings(validate_token_resource=True)` doda vezavo na vir.
SDK zagotavlja metapodatke zaščitenega vira po RFC 9728 in izzive 401;
RFC 8707 veže izdane žetone na ta vir.
Strežnik žetonov za dostop ne posreduje drugi storitvi.

Ta [osnovna stopnja](../../code/basic/python/README.md) uporablja isti preverjevalnik, vendar
zahteva `mcp:read`; ta stopnja prikazuje drugačno avtorizacijsko politiko.
Ta [delavnica o JWT](../../code/jwt-lab/python/README.md) pojasnjuje podpise, ne pa
izdajanja žetonov OAuth. Nobena stopnja ne nadomesti pravega avtorizacijskega strežnika.

Zaženite [skupne teste Python](../../../tests/python/README.md) iz
korena repozitorija. Preizkusijo pravi poslušalnik HTTP in JWKS
izdajatelja, namenjenega samo testiranju, nepravilno oblikovane glave Bearer, neveljavne podpise, izdajatelja/občinstvo/potek veljavnosti
napake, preverjanje točnega obsega, metapodatke, časovne žige UTC ter preverjanje glave Host/in glave Origin.
Ti testi brez povezave ne preverjajo integracije z zunanjim izdajateljem ali interaktivne
prijave/in PKCE; za to je potreben ločeno konfiguriran avtorizacijski strežnik.

Vzorec izvorne kode: [uradna avtorizacija SDK-ja](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Preverite svoje razumevanje

Ali ta strežnik izdaja žetone? Ne. Preverja žetone za dostop, ki jih izda konfiguriran
avtorizacijski strežnik.

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali strežnik deluje na vratih 8000.
Pri napaki 401 ali 403 preverite izdajatelja žetona, občinstvo, potek veljavnosti in
`Admin.Write` ali se obseg ujema z nastavitvami. Ne delite žetona ali dnevnikov, ki vsebujejo
ga.

## Povzetek

Strežnik preverja žetone, ki jih je izdal izdajatelj, in uveljavlja zahtevani obseg.

## Kaj sledi

Nadaljujte na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->