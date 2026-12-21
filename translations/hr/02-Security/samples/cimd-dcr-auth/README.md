# Primjer CIMD autorizacije

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Neobavezna napredna laboratorijska vježba. Procijenjeno vrijeme:** 60–120 minuta, ne uključujući postavljanje,
preuzimanja, konfiguraciju pružatelja i dodjelu resursa u oblaku. Najprije dovršite
[lekciju o sigurnosti](../../README.md), [jednostavnu autentifikaciju](../../../03-GettingStarted/11-simple-auth/README.md),
i [lekciju o OAuthu](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Ova laboratorijska vježba zahtijeva kompatibilnog vanjskog pružatelja autorizacije i javnu
HTTPS krajnju točku; lokalni testovi to ne zahtijevaju.
Ti [napredni pojmovi](../../README.md#terms-for-the-advanced-references)
definiraju JWT, PKCE i povezane koncepte autorizacije.

Ovaj TypeScript primjer uspoređuje dva načina na koja OAuth klijent može dobiti identitet
prije pristupa zaštićenom MCP poslužitelju:

- **Dokumenti metapodataka ID klijenta (CIMD)** koriste stabilan HTTPS URL kao
  `client_id`. Ovo je preferirani mehanizam za klijente i poslužitelje autorizacije
  koji nemaju prethodni odnos.
- **Dinamička registracija klijenta (DCR)** traži od poslužitelja autorizacije da generira
  neprovidni ID klijenta u runtime-u. MCP `2026-07-28` zadržava DCR samo radi
  kompatibilnosti sa starijim verzijama.

Primjer koristi stabilni MCP TypeScript SDK v2 i bezstanjani
MCP `2026-07-28` model zahtjeva. Osmišljen je za vanjski autorizacijski poslužitelj OAuth 2.1/OpenID
Connect kao što je Auth0. MCP poslužitelj je poslužitelj resursa
poslužitelj: provjerava pristupne tokene, ali ne autentificira korisnike niti izdaje
tokene.

**Cilj:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript poslužitelj/klijent/jezgra **2.4.0**, Node adapter **2.1.2**, i Express
adapter **2.0.2**. Poslužitelj odbija zastarjeli promet; testni klijenti fiksiraju
reviziju umjesto da omoguće automatski povratak na zastarjeli način rada. Slijedite
[zahtjeve za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [najbolje sigurnosne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Ciljevi učenja

Završetkom ovog primjera moći ćete:

- Objasniti zašto je CIMD preferiran nad DCR za nove MCP klijente.
- Objaviti valjani CIMD dokument za javnog nativnog klijenta.
- Konfigurirati MCP resursni poslužitelj za OAuth otkrivanje i JWT validaciju.
- Vježbati CIMD i DCR sa istim MCP poslužiteljem i poslužiteljem autorizacije.
- Nametnuti OAuth dosege unutar MCP alata.
- Identificirati odgovornosti koje pripadaju klijentu, resursnom poslužitelju i
  poslužitelju autorizacije.

## Arhitektura

```mermaid
flowchart LR
    Client[MCP Inspektor ili klijent]
    CIMD[HTTPS dokument metapodataka klijenta]
    AS[OAuth poslužitelj za autorizaciju]
    MCP[MCP poslužitelj resursa]

    Client -->|CIMD: URL client_id| AS
    AS -->|dohvaćanje i provjera valjanosti| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|pristupni token| Client
    Client -->|Bearer token i MCP zahtjev| MCP
    MCP -->|otkrij ključeve i provjeri valjanost tokena| AS
```

Autorizacijski poslužitelj odabire i provjerava mehanizam registracije.
MCP poslužitelj vidi samo rezultirajuću provjerenu `client_id` tvrdnju. HTTPS URL
s putanjom ima oblik CIMD identifikatora; to ne dokazuje da je pružatelj
provjerio dokument metapodataka. Neprozirni ID nije dovoljan dokaz za DCR jer i
unaprijed registrirani klijent može upotrebljavati neprozirni ID; neobavezna
`DCR_CLIENT_ID_PREFIX` postavka pruža savjet za demonstraciju specifičan za pružatelja.

## Prioritet registracije

MCP klijenti koji podržavaju svaki mehanizam trebaju koristiti ovaj redoslijed:

1. Koristiti unaprijed registrirane podatke o klijentu kad su dostupni.
2. Koristiti CIMD kad poslužitelj autorizacije oglašava
   `client_id_metadata_document_supported: true`.
3. Koristiti DCR samo kao rezervni plan kad poslužitelj oglašava
   `registration_endpoint`.
4. Pitati korisnika za unaprijed registrirane podatke kad nijedno od navedenog nije
   dostupno.

## Raspored projekta

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Preduvjeti

- Node.js **26.14.0 LTS** ili noviju verziju. Skripte koriste `--env-file` i `--import`.
- Poslužitelj za autorizaciju OAuth 2.1/OpenID Connect koji podržava:
  - Tijek autorizacijskog koda sa S256 PKCE.
  - Metapodaci OAuth Protected Resource i indikatori resursa.
  - JWT pristupni tokeni i krajnja točka JWKS.
  - CIMD, te DCR ako želite usporediti sa zastarjelom rezervnom opcijom.
- MCP Inspector **2.18.0** ili neki drugi izričito moderni MCP `2026-07-28` klijent.
- Javni HTTPS URL za CIMD dokument. Razvojni tunel je prikladan
  za laboratorij; u produkciji upotrijebite stabilnu domenu.

## Instalacija i testiranje

Iz korijenskog direktorija repozitorija uđite u direktorij s primjerima:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

U PowerShellu upotrijebite `cd 02-Security\samples\cimd-dcr-auth` umjesto toga. Zatim pokrenite:

```bash
npm ci
npm run build
npm test
```

Testovi koriste privremene lokalne ključeve za potpisivanje, izdavatelja za testiranje na loopbacku i
istu HTTP aplikaciju i JWT verifikator, a oboje koristi `npm start`. Ne treba im
račun na autorizacijskom poslužitelju. Uspješno pokretanje završava bez neuspjelih testova.
Testovi obuhvaćaju:

- Oblik CIMD dokumenta i ograničenja URL-ova.
- Ispravno razvrstavanje URL-ova i neprozirnih ID-jeva klijenata.
- Obrada DCR zahtjeva i odgovora.
- Odbijanje nesigurnih DCR krajnjih točaka izvan povratne petlje.
- Provjera potpisa JWT-a, izdavatelja, publike, isteka, ID-ja klijenta i opsega.
- Otkrivanje i oba alata putem stvarnog HTTP-a, bez zaglavlja rukovanja ili sesije.
- `resultType`, privatne napomene za predmemoriranje, obavezna HTTP zaglavlja i `-32022` pogreške.
- Provjere zaglavlja Host/Origin, parsiranje Bearer tokena, odbijanje tokena i HTTP `403` povećanje opsega.
- Razmjena autorizacijskog koda S256 s RFC-om 8707 `resource` i vjerodajnice vezane uz izdavatelja
  putem službenog SDK klijenta. Testna postavka simulira pristanak korisnika;
  ovo nije test interaktivne prijave putem preglednika ni prijave kod stvarnog pružatelja.
- Provjere RFC-a 9207 prije razmjene koda, uključujući prisutni parametar `iss` bez
  najave i parametar koji nedostaje `iss` kada je podrška oglašena.
- Nova registracija nakon odabira drugog poslužitelja za autorizaciju.

Testni fixture ne dohvaća javni CIMD URL niti implementira produkcijski
autorizacijski poslužitelj. Javno HTTPS hostanje dokumenata i privola vašeg pružatelja,
provjera CIMD-a, pravila za tokene za osvježavanje i konfiguracija nadzorne ploče i dalje zahtijevaju
ručnu provjeru.

### Integracija inspektora

Postavite `INSPECTOR_CLI` na apsolutnu putanju do instalirane ili iz izvornog koda izgrađene ulazne točke CLI-ja Inspector
2.18.0, a zatim pokrenite:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Ovo pokreće izolirane loopback usluge, pokreće stvarni Inspector s
`--transport http --protocol-era modern --connect-timeout 15000`, ispisuje popis
alata, poziva oba alata s provjerenim testnim JWT-om i sve zaustavlja.
Ne koristi vaše spremljeno OAuth stanje.

## Konfigurirajte poslužitelj autorizacije

Točni nazivi kontrola variraju ovisno o pružatelju. Konfigurirajte ove mogućnosti:

1. Izradite API ili poslužitelj resursa čiji se identifikator točno podudara s vašim MCP
   URL-om, uključujući `/mcp`, primjerice `http://127.0.0.1:3001/mcp`.
2. Upotrijebite pristupne tokene RS256 i uključite `client_id` ili `azp` tvrdnju.
3. Dodajte `tool:greet` dopuštenje ili opseg.
4. Omogućite tijek autorizacijskog koda uz S256 PKCE za javne nativne klijente.
5. Omogućite Client ID Metadata Documents.
6. Samo za usporedbu omogućite Dynamic Client Registration.
7. Pobrinite se da metapodaci poslužitelja autorizacije navode:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` kada je DCR omogućen
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` kada odgovori
     uključuju RFC 9207 `iss`

### Primjer Auth0

Za Auth0, omogućite registraciju CIMD dokumenta, OIDC dinamičku
registraciju aplikacije i kompatibilnost s resursnim parametrima. Kreirajte API
čiji je identifikator točni MCP URL i dodajte dopuštenje `tool:greet`.
Dopustite test korisniku i klijentima trećih strana da zahtijevaju to dopuštenje.

Kontrolne ploče i dostupnost funkcija kod pružatelja se s vremenom mijenjaju. Provjerite
dokumentaciju pružatelja prije korištenja ovih postavki izvan ovog lab-a.

## Konfigurirajte primjer

Kreirajte `.env` iz primjera:

```powershell
Copy-Item .env.example .env
```

Na bash-kompatibilnim ljuskama:

```bash
cp .env.example .env
```

Postavite ove vrijednosti:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Važni detalji:

- `AUTHORIZATION_SERVER_ISSUER` mora točno odgovarati `issuer` u otkrivenim
  metapodacima poslužitelja autorizacije, uključujući bilo koju završnu kosu crtu.
- `MCP_SERVER_URL` mora odgovarati publici pristupnog tokena.
- `CLIENT_METADATA_URL` mora koristiti HTTPS, sadržavati neprvotni put i biti
  javni URL koji servisira rutu metapodataka. Upiti i fragmenti se odbacuju
  kako bi ruta i `client_id` ostali identični.
- `OAUTH_REDIRECT_URIS` je lista dopuštenih URI odvojena zarezima. Zadano je callback za
  loopback MCP Inspectora.
- `DCR_CLIENT_ID_PREFIX` je opcionalan i specifičan za pružatelja. Ostavi prazno ako
  tvoj pružatelj nema pouzdan DCR prefiks.

## Objavi CIMD dokument

Pokreni tunel koji prosljeđuje svoj javni HTTPS origin na `127.0.0.1:3001`.
Postavi `CLIENT_METADATA_URL` na taj origin plus `/client-metadata.json`, zatim pokreni:

```bash
npm run build
npm start
```

Provjeri oba dokumenta za otkrivanje:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Zdravstvena krajnja točka vraća `{"status":"ok"}`; krajnje točke metapodataka vraćaju
JSON. Provjerite `client_id` u metapodacima klijenta i identifikator resursa
u metapodacima zaštićenog resursa u odnosu na konfigurirane URL-ove.

`client_id` vraćen javnim HTTPS URL-om metapodataka mora biti byte-po-byte
identičan tom URL-u. Poslužitelj autorizacije mora validirati dokument i njegov
redirect URI prije nego što izda token.

> [!NOTE]
> Primjer drži dokument klijenta i MCP resursni poslužitelj u jednom procesu
> kako bi lab bio mali. U produkciji, MCP klijent samostalno drži i hosta
> svoj CIMD dokument neovisno o resursnom poslužitelju.

## Usporedba CIMD i DCR

Pokreni MCP Inspectora:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Koristite Streamable HTTP i povežite se s `http://127.0.0.1:3001/mcp`.
Koristite Inspector 2.18.0 u **modernom** načinu rada protokola; nemojte odabrati automatsko
vraćanje na naslijeđenu verziju. Ako registar nije objavio 2.18.0, upotrijebite
[službeni izvor izdanja](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
umjesto da posegnete za starijom verzijom Inspectora.

### CIMD (Preporučeno)

1. Unesite javni `CLIENT_METADATA_URL` kao OAuth Client ID.
2. Zatražite `tool:greet` i sve opsege identiteta koje zahtijeva vaš pružatelj usluge.
3. Dovršite prijavu i davanje privole.
4. Pozovite `registration-info`. Vraća `mechanism: "cimd"`.
5. Pozovite `greet` s `{"name":"Ada"}`. Uz `tool:greet`, njegov tekstualni rezultat je
   `Hello, Ada.` Bez tog opsega poslužitelj umjesto toga vraća izazov za zahtjev.

### DCR (Rezervni plan kompatibilnosti)

1. Očisti spremljeno OAuth stanje Inspectora.
2. Ostavi OAuth Client ID praznim da Inspector može koristiti oglašeni
   `registration_endpoint`.
3. Dovrši prijavu i pristanak.
4. Pozovi `registration-info`.
5. Ako `DCR_CLIENT_ID_PREFIX` odgovara generiranim ID-jima pružatelja, alat
   prijavljuje `mechanism: "dcr"`; inače točno prijavljuje
   `opaque-client-id`.

Također možeš demonstrirati zahtjev za registraciju izravno:

```bash
npm run build
npm run register:dcr
```

Pomoćni alat ispisuje vraćeni ID klijenta, ali nikada ne ispisuje tajnu klijenta.
Postupaj sa svim vraćenim tajnama kao osjetljivim i pohrani ih u pravi skladište tajni.

## Rješavanje problema

- **Nedostaje varijabla okruženja:** Provjerite `.env` u odnosu na `.env.example` i
  ponovno pokrenite poslužitelj. Nemojte dijeliti tokene ni tajne kada tražite pomoć.
- **Nepodudaranje izdavatelja ili publike:** Točno usporedite konfiguriranog izdavatelja,
  uključujući završnu kosu crtu, s metapodacima davatelja usluge. Publika tokena
  mora se podudarati `MCP_SERVER_URL`, uključujući `/mcp`.
- **Nedovoljan opseg:** Zatražite `tool:greet` od davatelja usluge i pribavite
  novi token prije pozivanja `greet`.
- **CIMD se ne dohvaća:** Provjerite je li javni HTTPS URL metapodataka
  dostupan davatelju usluge i točno se podudara s vrijednošću koju je on vratio `client_id`.
  Podrška davatelja usluge i postavke pristanka razlikuju se.
- **Inspektorski paket nije dostupan:** Upotrijebite službeno izdanje izvornog koda navedeno
  iznad; za lokalni paket testova Inspector nije potreban.

Zaustavite poslužitelj pomoću Ctrl+C i zaustavite razvojni tunel kada završite.

## Alati

| Alat | Potreban doseg | Svrha |
| --- | --- | --- |
| `registration-info` | Provjereni klijent | Prijavi tip ID klijenta |
| `greet` | `tool:greet` | Demonstriraj autorizaciju po alatu |

## Sigurnosne napomene

- Validirajte potpise JWT-a putem JWKS krajnje točke autorizacijskog poslužitelja.
- Zahtijevajte točno podudaranje izdavatelja i publike.
- Zahtijevajte tvrdnje o isteku i ID-u klijenta.
- Nikad ne prihvaćajte token izdan za drugi resurs.
- Nikad ne prosljeđujte MCP token nizvodnom API-ju.
- Vjerodajnice za DCR zadržite vezanima uz izdavatelja koji ih je stvorio.
- Organizirajte tokene i registracije prema izdavatelju; ponovno izvršite registraciju pri promjeni
  autorizacijskih poslužitelja. Prije razmjene koda usporedite prisutno polje
  `iss` točno s izdavateljem zabilježenim prije preusmjeravanja, čak i ako nije bilo
  oglašeno. Odbijte zahtjev ako nedostaje polje `iss` kada metapodaci oglašavaju podršku.
- Provjerite URI-jeve za preusmjeravanje CIMD-a točnim podudaranjem.
- Primijenite kontrole za SSRF kada autorizacijski poslužitelj dohvaća CIMD URL-ove.
- Provodite pravila za razriješene adrese i preusmjeravanja za OAuth/dohvaćanja CIMD-a, uz ograničene
  veličine odgovora/vremenske rokove i ograničen izlazni mrežni promet. Ovaj lokalni laboratorij provjerava
  konfigurirane sheme krajnjih točaka i identitet izdavatelja, a ne općenitu SSRF politiku
  za proizvoljne javne metapodatke.
- Koristite HTTPS za krajnje točke autorizacije i metapodataka izvan okruženja za razvoj s
  loopbackom.
- Nemojte zaključivati da se koristi DCR na temelju neprozirnog ID-a klijenta, osim ako pružatelj ne dokumentira
  pouzdanu konvenciju za identifikatore.

## Trenutačno ponašanje žice

Svaki zahtjev sadrži rezerviranu verziju protokola, podatke o klijentu i mogućnosti
u `_meta`. HTTP dodatno zahtijeva `MCP-Protocol-Version`, `Mcp-Method`,
i `Mcp-Name` za `tools/call`. SDK osigurava i provjerava ta polja.
Upotrijebite `server/discover`, a ne `initialize`; GET i DELETE vraćaju `405`.
Poslužitelj provjerava `Host` i, ako postoji, `Origin`, provjerava svaki JWT i
izaziva `greet` s `403 insufficient_scope` prije pozivanja po potrebi.
`registration-info` i dalje funkcionira s provjerenim tokenom kojem nedostaje `tool:greet`.

SDK emitira `resultType: "complete"` i zadano predmemorira rezultate otkrivanja/popisa
rezultate postavlja na `ttlMs: 0`, `cacheScope: "private"`. Ovaj primjer izlaže samo alate
: nisu implementirani resursi, promptovi, pretplate ni interakcije s MRTR-om.
Za smjernice za MRTR o eksplicitnim upravljačima stanja, izolaciji datotečnog sustava i zapisivanju po zahtjevu
pogledajte [kontrolni popis modula](../../README.md#secure-the-current-request-model).

### Naslijeđene bilješke

[Roots, Sampling, Logging i DCR su zastarjeli, nisu uklonjeni](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Neobavezni pomoćni alat za DCR uspoređuje mehanizme registracije; ne omogućuje
posluživanje naslijeđenog MCP protokola. Za nove klijente prednost dajte CIMD-u ili prethodnoj registraciji.

## Reference

- [MCP specifikacija autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP registracija klijenata](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP najbolje sigurnosne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 vodič za autorizaciju](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dinamička registracija klijenta (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth dokument o metapodacima ID klijenta draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Zahvala

Metoda učenja usporedno inspirirana je s
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Ovaj
primjer je originalna, neutralna provedba pružatelja izgrađena s službenim
MCP TypeScript SDK v2 za ovaj kurikulum.

## Što ste naučili

Lokalni poslužitelj provjerava tokene pri svakom zahtjevu i zahtijeva `tool:greet`
za `greet`. CIMD i DCR služe za identifikaciju ili registraciju klijenta; nijedno
ne zamjenjuje provjeru tokena ni autorizaciju na strani poslužitelja resursa.

## Nastavite svoje putovanje

**Prethodno:** [Sigurnosna lekcija](../../README.md) i
[Lekcija o OAuthu](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Sljedeće:** [Sigurnost servisa Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->