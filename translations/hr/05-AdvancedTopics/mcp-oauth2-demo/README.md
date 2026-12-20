# Pozdrav MCP-u zaštićen OAuthom

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
i MCP Java SDK 2.2.0. Verziju Spring Boota pronađite u datoteci [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Faza 3 · Srednja razina · Procijenjeno trajanje 60–120 minuta**, ne uključujući postavljanje,
preuzimanja i dodjelu resursa u oblaku. Najprije dovršite [Modul 02 o sigurnosti](../../02-Security/README.md)
i [jednostavnu autentifikaciju](../../03-GettingStarted/11-simple-auth/README.md).

OAuth omogućuje klijentu da zaštićenom resursu pribavi pristupni token. Ovdje je
resurs MCP krajnja točka, a publika tokena označava tu
krajnju točku. Ovaj primjer koristi dodjelu vjerodajnica klijenta za program koji djeluje
u vlastito ime; ne prikazuje prijavu korisnika.
Pristupni token je JSON Web Token (JWT): potpisani skup zahtjeva, uključujući
izdavatelja, namijenjenu publiku i dopuštenja. Opseg imenuje dopuštenje
koje klijent traži.

Izdavatelj **je poslužitelj za autorizaciju koji izdaje token. Nositeljski** token
**klijent šalje kako bi pristupio predviđenom resursu,** stoga ga čuvajte kao tajnu. Metapodaci o zaštićenom resursu klijentu govore koji
je resurs zaštićen i gdje pronaći njegov poslužitelj za autorizaciju.
Ovo je lokalni ogledni primjer za učenje komunikacije između strojeva, a ne produkcijski pružatelj identiteta.

> [!WARNING]
> Klijenti i tokeni pohranjuju se u memoriji, a ključevi za potpisivanje mijenjaju se
> pri pokretanju. Nikad nemojte implementirati zajedničku tajnu klijenta ili tajnu pohranjenu u izvornom kodu.
> Što ćete naučiti

## Izdati pristupni token pomoću dodjele vjerodajnica OAuth klijenta.

- Otkriti metapodatke o zaštićenom resursu pomoću RFC-a 9728.
- Zatražiti token za MCP resurs pomoću parametra iz RFC-a 8707.
- Provjeriti izdavatelja, publiku i `resource` opseg JWT-a u MCP zahtjevima.
- Pozvati stvarni MCP alat pomoću službenog SDK-a i autentifikacije nositeljskim tokenom. `mcp.access` Alat MCP dostupan je na
- . Nema sesije ni početnog

rukovanja. SDK za svaki zahtjev dodaje metapodatke i HTTP zaglavlja. `hello` Postavljanje `/mcp`Otvorite PowerShell u
. Postavite

## na jedinstvenu lokalnu vrijednost, ne pohranjujući je u izvorni kod

ili povijest ljuske. Unesite vrijednost u odzivnik: `05-AdvancedTopics\mcp-oauth2-demo`prikazuje postavke;
`OAUTH_CLIENT_SECRET` Spring Boot ne učitava automatski
datoteke.

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` Testovi daju privremenu lokalnu tajnu, pokreću nasumični lokalni priključak, pribavljaju
token i koriste službeni SDK za otkrivanje i pozivanje alata za pozdrav. `.env` Ne koriste se vjerodajnice za Azure ni vanjski pružatelj autorizacije.

```powershell
mvn clean verify
```

Izgradnja bi trebala završiti s
. Ako Maven ili Java nisu pronađeni,
instalirajte gore navedene verzije i ponovno otvorite terminal; ako izgradnja ne uspije,
pročitajte prvu Mavenovu pogrešku umjesto da nastavite s naredbom za poslužitelj. `BUILD SUCCESS`Pokretanje lokalno
Iz ovog direktorija, uz postavljen
:

## Usluga se veže na

. MCP transport dopušta samo zaglavlja Host i Origin za povratnu petlju. `OAUTH_CLIENT_SECRET` Ako nedostaje nositeljski token, vraća se 401 s izazovom koji povezuje na metapodatke o zaštićenom resursu:

```powershell
mvn spring-boot:run
```

U drugom PowerShell terminalu postavite istu lokalnu `127.0.0.1:8081`vrijednost, a zatim zatražite token bez zapisivanja u datoteku:
Poslužitelj za autorizaciju odbija nedostajuće ili različite indikatore resursa.
`WWW-Authenticate` Poslužitelj resursa prihvaća samo JWT-ove potpisane ključem ovog oglednog primjera, s

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

konfiguriranim izdavateljem, MCP resursom kao publikom i obaveznim opsegom. `OAUTH_CLIENT_SECRET`,
pokazuje kako se token dodaje svakom zahtjevu službenog

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

SDK-a:
Pozovite
, a zatim

`OAuthMcpProtocolTest.java` . Pozdrav je
; rezultat alata ima

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Resursi i upiti su prazni. `client.discover()`, `client.tools().list()`S istim
`client.tool("hello").arguments(Map.of()).call()`pohranjenim u memoriji, provjerite pozdrav pomoću Inspectora:
`Hello from MCP OAuth2 Demo!`Ovaj neobavezni korak zahtijeva Node.js `resultType: "complete"`.
i mrežni pristup za dohvaćanje

navedenog paketa Inspectora. `$token`Izričito navedite razdoblje protokola i ne pohranjujte token u datoteke ni izvorni kod
upravljanja verzijama. **26.14.0** sprječava neočekivanu interaktivnu prijavu; ova
naredba izravno prosljeđuje nositeljski token umjesto da koristi OAuth prijavu u pregledniku.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Očekujte
u dovršenom rezultatu alata. Ako dobijete `--stored-auth-only` 401, provjerite radi li poslužitelj, koriste li oba terminala istu tajnu
i je li token zatražen za
. Zaustavite poslužitelj `Hello from MCP OAuth2 Demo!` pomoću Ctrl+C kada završite.
Provjerite svoje razumijevanje
Zašto ovdje nije dovoljan pristupni token za neki drugi API? Poslužitelj `http://127.0.0.1:8081/mcp`provjerava publiku tokena prema vlastitom MCP resursu. Lokalni ogledni primjer
provjerava tu granicu; ne uspostavlja produkcijsku uslugu identiteta.

## Kontejner

Kontejner koristi Java 25. Objavljeni priključak glavnog računala ostaje dostupan samo preko povratne petlje.
Izvršavanje u kontejneru odvojeno je od Mavenovih testova. Pokrenite ga u terminalu
u kojem je još uvijek postavljen

## , a zaustavite ga pomoću Ctrl+C.

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Nakon lokalne vježbe ili neobavezne vježbe s kontejnerom izbrišite varijable i
postavku okruženja u svakom PowerShell terminalu:
Produkcija i interaktivna prijava `OAUTH_CLIENT_SECRET` Za interaktivne klijente koristite vanjski autorizacijski poslužitelj OAuth 2.1, uz

autorizacijski kod s PKCE-om, provjere izdavatelja, trajne ključeve, kratkotrajne tokene
vezane uz resurs i upravljane vjerodajnice. Dodjela vjerodajnica klijenta u ovom oglednom primjeru

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## ne implementira prijavu putem preglednika, PKCE, CIMD ni DCR.

Dinamička registracija klijenta
DCR
registrira klijenta na autorizacijskom
poslužitelju. Ovaj ogledni primjer ne prosljeđuje tokene pružatelja modela MCP poslužitelju.
PKCE povezuje autorizacijski kod s klijentom koji ga je zatražio; njegova metoda S256 (izračunava izazov pomoću hash-funkcije SHA-256. CIMD) Dokumenti s metapodacima ID-a klijenta
opisuju klijenta putem objavljenih metapodataka.
Lekcija o
Entri
(detaljnije objašnjava interaktivni) tijek.
Ako promijenite lokalnu adresu, konfigurirajte [i](../mcp-security-entra/README.md) u skladu sa zahtjevom za token i metapodacima te
provjerite popise dopuštenih HTTP vrijednosti. Nemojte izlagati ovaj autorizacijski poslužitelj unutar procesa

kao produkcijsku uslugu. Tokovi za Entra ID uživo, vanjske pružatelje, implementaciju na Azureu `DEMO_OAUTH_ISSUER` i kontejnere zasebno se provjeravaju i ovise o vjerodajnicama.
`DEMO_OAUTH_RESOURCE` Pogledajte
trenutačne zahtjeve za autorizaciju
Što slijedi
Prethodno

jednostavna autentifikacija [Sljedeće](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Autorizacija Microsoft Entra ID-a i MCP-a

**Dizajn implementacije na Azureu:** [neobavezna je napredna tema za ponavljanje.](../../03-GettingStarted/11-simple-auth/README.md) ·
**...:** [...](../mcp-security-entra/README.md).
... [...](./apimoauth.md) ...

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->