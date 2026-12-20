# Zaštitite MCP krajnju točku

Ova se lekcija odnosi na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Povežite lokalni MCP klijent s poslužiteljem zaštićenim tokenom koji izdaje pouzdani izdavatelj.

## Što ćete naučiti

Konfigurirati provjeru tokena i razlikovati autentifikaciju od izdavanja tokena.

## Preduvjeti

Koristite CPython **3.13.17**, **mcp==2.3.0**, i **PyJWT==2.15.1**.
Potreban vam je pouzdani izdavatelj koji može izdati pristupni token za ovaj lokalni resurs.
Za pojmove JWT, RS256 i JWKS pogledajte [vježbu o JWT-u](../../jwt-lab/python/README.md).

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Na macOS-u ili Linuxu upotrijebite `source .venv/bin/activate` i
`[ -e .env ] || cp .env.example .env`. Korak kopiranja čuva postojeću
`.env` datoteku.
Postavite `OAUTH_ISSUER` i `OAUTH_JWKS_URL` na svojeg pouzdanog izdavatelja i njegov javni
URL skupa ključeva, a zatim postavite
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Nabavite RS256 pristupni token od tog izdavatelja s publikom/resurs jednak
vrijednosti `MCP_RESOURCE` i točnim opsegom `mcp:read`. Smjestite ga u `MCP_ACCESS_TOKEN`.
Za izdavatelja i JWKS izvan lokalnog razvoja koristite HTTPS.

```powershell
python server.py
```

Pokrenite `python client.py` u drugom terminalu, koristeći isto okruženje.
Klijent otkriva moderni poslužitelj i poziva `get_time`, koji vraća
vremensku oznaku s vremenskom zonom UTC. Nikad nemojte pohraniti u sustav za upravljanje verzijama `.env` niti koristiti API ključ pružatelja kao
MCP pristupni token.

## Što ćete naučiti

službenog SDK-a `TokenVerifier` i `AuthSettings` provode autentifikaciju,
točne opsege i povezivanje s resursom. Ova faza koristi zajednički
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), koji provjerava potpise RS256
pomoću JWKS-a, izdavatelja, publike, obaveznih identitetskih zahtjeva i
isteka. Rješenje zahtijeva `Admin.Write` umjesto `mcp:read`.
Nema fiksnog tokena ni prilagođenog međuprograma za raščlanjivanje zaglavlja.

SDK objavljuje `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Neautentificirani pozivi primaju odgovor 401 s `WWW-Authenticate` i pokazivačem na metapodatke
. Valjani tokeni bez obaveznog opsega dobivaju odgovor 403.
Zahtjev za tokenom namijenjenim točno određenom resursu slijedi RFC 8707.
Ovaj primjer koristi postojeći token; ne prikazuje interaktivnu
prijavu, privolu ni PKCE.

Pokrenite [zajedničke Python testove](../../../../tests/python/README.md) iz
korijenskog direktorija repozitorija. Koriste lokalnog izdavatelja JWKS-a samo za testiranje, s pravim RSA
potpisima, a ne zaobilaznim programom za provjeru. Integracija s vanjskim izdavateljem zahtijeva
vjerodajnice i pouzdanog izdavatelja.

Obrazac izvornog koda: [autorizacija službenog SDK-a](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Provjerite svoje razumijevanje

Izdaje li ovaj primjer pristupne tokene? Ne. Provjerava tokene pouzdanog
izdavatelja.

## Otklanjanje poteškoća

Ako se klijent ne može povezati, provjerite radi li poslužitelj na priključku 8000.
U slučaju odgovora 401 ili 403 provjerite odgovaraju li izdavatelj, publika, istek i `mcp:read`
opseg postavkama. Nemojte dijeliti token ni zapisnike koji ga sadržavaju.

## Sažetak

Poslužitelj provjerava token koji je izdao izdavatelj prije nego što obradi zahtjev.

## Što slijedi

Nastavite s [rješenjem za autentifikaciju](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->