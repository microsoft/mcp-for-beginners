# Provjerite opseg pristupnih tokena OAuth

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni MCP poslužitelj koji prihvaća tokene ograničenog opsega od pouzdanog izdavatelja.

## Što ćete naučiti

Provjeriti potpis i zahtjeve tokena te zahtijevati određeni opseg.

## Preduvjeti

Koristite CPython **3.13.17**, **mcp==2.3.0**, i **PyJWT==2.15.1**.
Potreban vam je pouzdani izdavatelj koji može izdati pristupni token za ovaj lokalni resurs.
Za terminologiju JWT-a, RS256 i JWKS-a pogledajte
[laboratorij za JWT](../../code/jwt-lab/python/README.md).

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Na macOS-u ili Linuxu upotrijebite `source .venv/bin/activate` i
`[ -e .env ] || cp .env.example .env`. Korakom kopiranja čuva se postojeća
`.env` datoteka.
Postavite `OAUTH_ISSUER`, `OAUTH_JWKS_URL`i `MCP_RESOURCE` za svoj pouzdani
autorizacijski poslužitelj i lokalnu krajnju točku. Resurs mora biti
`http://127.0.0.1:8000/mcp` za ovu naredbu za pokretanje.
Pribavite pristupni token s tom publikom resursa/i točnim opsegom
`Admin.Write`; postavite `MCP_ACCESS_TOKEN`. Verifikator zahtijeva `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, kao i niz `scope` razdvojen razmacima.
Konfiguraciju izdavatelja uskladite s točnim URL-om izdavatelja u tokenu.
Izvan lokalnog razvoja koristite HTTPS za izdavatelja i JWKS.

```powershell
python server.py
```

U drugom terminalu s istim okruženjem pokrenite `python client.py`.
Rezultat sadrži trenutačno vrijeme s `+00:00` pomakom UTC-a.
Nikad nemojte predati u repozitorij `.env`. `util.py` provjerava tokene; više ne generira
tokene niti zapisuje vjerodajnice u `.env`.

## Što ćete naučiti i provjeriti

Poslužitelj provjerava potpise RS256 putem konfiguriranog URL-a JWKS-a,
izdavatelja, publiku, istek, zahtjeve identiteta i točnu pripadnost opsegu.
SDK `AuthSettings(validate_token_resource=True)` dodaje vezivanje uz resurs.
SDK pruža metapodatke zaštićenog resursa prema RFC-u 9728 i izazove 401;
RFC 8707 veže izdane tokene uz ovaj resurs.
Poslužitelj ne prosljeđuje pristupne tokene drugoj usluzi.

Faza [osnovna faza](../../code/basic/python/README.md) koristi isti verifikator, ali
zahtijeva `mcp:read`; ova faza prikazuje drukčiju autorizacijsku politiku.
U [laboratoriju za JWT](../../code/jwt-lab/python/README.md) objašnjavaju se potpisi, a ne
izdavanje tokena OAuth. Nijedna faza ne zamjenjuje pravi autorizacijski poslužitelj.

Pokrenite [zajedničke Pythonove testove](../../../tests/python/README.md) iz
korijena repozitorija. Testiraju stvarni HTTP slušač i JWKS izdavatelja namijenjenog samo testiranju, neispravna zaglavlja nositelja, nevažeće potpise, izdavatelja
publiku/istek/pogreške
provjere točnog opsega, metapodatke, vremenske oznake UTC-a te provjere zaglavlja Host/i Origin.
Ovi izvanmrežni testovi ne potvrđuju integraciju s vanjskim izdavateljem ni interaktivnu
prijavu/PKCE; za to je potreban zaseban konfigurirani autorizacijski poslužitelj.

Obrazac koda: [autorizacija službenog SDK-a](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Provjerite svoje razumijevanje

Izdaje li ovaj poslužitelj tokene? Ne. On provjerava pristupne tokene dobivene od konfiguriranog
autorizacijskog poslužitelja.

## Rješavanje problema

Ako se klijent ne može povezati, provjerite radi li poslužitelj na priključku 8000.
U slučaju odgovora 401 ili 403 provjerite podudaraju li se izdavatelj, publika i istek tokena te
`Admin.Write` opseg s postavkama. Nemojte dijeliti token ni zapisnike koji ga sadrže
.

## Sažetak

Poslužitelj provjerava tokene koje je izdao izdavatelj i provodi obavezni opseg.

## Što slijedi

Nastavite na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->