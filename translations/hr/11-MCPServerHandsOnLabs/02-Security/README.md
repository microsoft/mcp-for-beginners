# Sigurnost i višetenantsko okruženje

Ova lekcija usmjerena je na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
Pročitajte aktualne [zahtjeve za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [najbolje sigurnosne prakse](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
uz [aplikaciju koju možete pokrenuti](../solution/README.md).
Odvojite 45–90 minuta, ne računajući postavljanje i preuzimanja. Najprije pročitajte
[laboratorij o arhitekturi](../01-Architecture/README.md) ; provjera aktivne izolacije
zahtijeva i namjensku bazu podataka iz [laboratorija 04](../04-Database/README.md).

## Ciljevi učenja

- Implementirati i provjeriti RLS za izolaciju podataka u višetenantskom okruženju.
- Osmisliti autentifikaciju i autorizaciju uz Microsoft Entra ID.
- Konfigurirati zapisivanje revizijskih događaja uz odgovarajuću zaštitu podataka.
- Primijeniti obranu u dubinu kroz aplikaciju i bazu podataka.
- Provjeriti kontrole sustavnim testovima.
- Nadzirati sigurnosne događaje i definirati postupak odgovora.

## Uspostavite granicu povjerenja

Isporučena aplikacija radi samo putem **stdio**. Njezin pouzdani lokalni operator daje
`DATABASE_URL` i `ALLOWED_STORES`. Argumenti alata, odgovori na upite za prikupljanje podataka,
metapodaci klijenta i dohvaćeni tekst proizvoda nisu pouzdani. Ništa od toga ne može dodati trgovinu na popis dopuštenih za glavni identitet. Za svaku lokalnu sigurnosnu granicu koristite zaseban proces i ograničene vjerodajnice za bazu podataka.
vjerodajnice za bazu podataka
Za svaku lokalnu sigurnosnu granicu koristite zaseban proces i ograničene vjerodajnice za bazu podataka.

`Principal.authorize` izvodi se prije pristupa pružatelju baze podataka/pružatelja
MRTR samo dohvaća nedostajući odabir trgovine; nikad ne odobrava pristup.
Pozivatelj može poslati proizvoljan odgovor na upit za prikupljanje podataka, stoga se autorizacija ponovno provodi
nakon odabira. Nijedan prethodni poziv alata, odgovor otkrivanja, veza
ni neprozirno stanje nastavka nisu dokaz identiteta.

## Slojevite kontrole baze podataka

Pregledajte [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) i
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Koristite izvršnu prijavu koja nije vlasnička ni nadkorisnička, a koja nasljeđuje `mcp_reader`,
   nema `BYPASSRLS`i nema povlastice za pisanje ni stvaranje sheme.
1. Omogućite i prisilno uključite RLS na svakoj tablici u vlasništvu tenanta, uključujući ugrađivanja
   i stavke računa. Složeni strani ključevi uključuju ključ tenanta.
1. Koristite pravila SELECT uz zadanu vrijednost koja pri nedostatku/postavke prazne trgovine ne dopušta pristup.
1. Otvorite transakciju samo za čitanje prije postavljanja konteksta pomoću
   `set_config('app.store_id', $1, true)`.
1. Povežite svaku vrijednost upita. Izložite imenovane operacije, a ne SQL pozivatelja ni proizvoljne identifikatore
   tablica/stupaca.
1. Ograničite datumski raspon, broj rezultata, veličinu skupa veza i vrijeme izvođenja.

Prilagođena postavka PostgreSQL-a **nije mehanizam autentifikacije**. Svaki nositelj
prijave za bazu podataka možda je može postaviti. Aplikacija mora čuvati svoju
vjerodajnicu za bazu podataka u tajnosti, odbijati neovlaštene trgovine i ne izlagati proizvoljnu
SQL rutu. Za snažniju zaštitu od kompromitirane aplikacije koristite
zasebne vjerodajnice za tenante/baze podataka ili mapiranje identiteta koje provodi baza podataka.

`FORCE ROW LEVEL SECURITY` ne ograničava nadkorisnike ni `BYPASSRLS` uloge.
Dodjelu resursa i unos podataka obavljaju operatori s odvojenim ovlastima. Te
vjerodajnice nikad ne stavljajte u konfiguraciju MCP hosta. Primjer čita samo sintetička imena kupaca; dodavanje osobnih podataka zahtijeva pregled klasifikacije podataka i njihova zadržavanja.
vjerodajnice nikad ne stavljajte u konfiguraciju MCP hosta. Primjer čita samo sintetička imena kupaca; dodavanje osobnih podataka zahtijeva pregled klasifikacije podataka i njihova zadržavanja.

## Osmislite granicu autorizacije za udaljeni HTTP

Lokalni glavni identitet nije dovoljan za Azure Container Apps ni zajednički HTTP
poslužitelj. OAuth delegira pristup pomoću tokena; **izdavatelj** stvara token, a
njegova **publika** određuje predviđenog primatelja. Proof Key for Code
Exchange (PKCE) povezuje autorizacijski kod s klijentom koji ga je zatražio.
Krivotvorenje zahtjeva s drugih web-mjesta (CSRF) navodi preglednik da pošalje neželjeni zahtjev;
krivotvorenje zahtjeva na strani poslužitelja (SSRF) navodi poslužitelj da dohvati neželjeno
odredište. DNS rebinding mijenja rezultate razrješavanja imena kako bi preusmjerio
zahtjev na nenamjernu adresu. Sigurnost transportnog sloja (TLS) štiti
mrežni promet. Provedite ove kontrole prije izlaganja krajnje točke:

| Područje | Obvezni dizajn |
| --- | --- |
| Otkrivanje zaštićenog resursa | Objavite metapodatke prema RFC-u 9728 i koristan `WWW-Authenticate` izazov; klijenti otkrivaju metapodatke pouzdanog autorizacijskog poslužitelja putem RFC-a 8414 ili otkrivanja OpenID Connect. |
| Tijek autorizacijskog koda | Koristite OAuth 2.1, PKCE sa S256, točno podudaranje URI-ja za preusmjeravanje, zaštitu od CSRF-a i kratkotrajno stanje za jednokratnu upotrebu. |
| Pokazatelji resursa | Uključite RFC 8707 `resource` u zahtjeve za autorizaciju i token, uz navođenje kanonskog URI-ja MCP poslužitelja. |
| Provjera tokena | Pri svakom zahtjevu provjerite potpis,/algoritam, pouzdanog izdavatelja, publiku MCP poslužitelja, istek/vrijeme početka valjanosti i opsege specifične za operaciju; preslikajte provjereni identitet na trgovine na strani poslužitelja. |
| Provjera odgovora izdavatelja | Zabilježite očekivanog provjerenog izdavatelja uz zahtjev PKCE-a. Usporedite svaku prisutnu vrijednost `iss` uz potpuno podudaranje, uključujući odgovore o pogrešci, prije slanja koda krajnjoj točki tokena. Odbijte nedostajući `iss` ako ga metapodaci oglašavaju `authorization_response_iss_parameter_supported=true`; ako nije oglašen i izostaje, specifikacija dopušta nastavak. Nemojte normalizirati niz izdavatelja. |
| Registracija klijenta | Dajte prednost dokumentima metapodataka ID-a klijenta (CIMD) ili prethodnoj registraciji, ovisno o podržanim mogućnostima. Dinamička registracija klijenata zastarjela je i nije zadana vrijednost novog primjera. Dohvaćene metapodatke smatrajte nepouzdanima te se zaštitite od SSRF-a i DNS rebindinga. |
| Vjerodajnice za nizvodne sustave | Nikad ne prosljeđujte klijentov MCP pristupni token PostgreSQL-u ni Foundryju. Dohvatite zaseban, odgovarajuće ograničen nizvodni token/ili vjerodajnicu. |
| Mrežna granica | Koristite TLS, provjeravajte Host i Origin prema izričitim popisima dopuštenih vrijednosti, odbijajte nevaljana izvorišta, zaštitite razrješavanje DNS-a i lokalne slušače ograničite na loopback. Nedostajući Origin nije autentifikacija. |
| Privola i opseg | Tražite najmanje potrebne ovlasti i povećajte razinu pristupa samo za trenutačnu operaciju. Proxy mora dobiti privolu korisnika za svakog klijenta prije autorizacije treće strane. |

Koristite aktualnu bezstanjsku podršku SDK-a za Streamable HTTP i klijente koji podržavaju aktualni protokol.
Sirovi HTTP zahtjevi moraju sadržavati odgovarajuća zaglavlja usmjeravanja (`Mcp-Method`,
i `Mcp-Name` za imenovane operacije), metapodatke o verziji i Authorization za
svaki zahtjev. Nemojte ponovno uvoditi rukovanje vezom, ID sesije, zastarjelu SSE krajnju točku
ni trajnu `logging/setLevel` postavku.

Ova lekcija opisuje udaljenu granicu; aplikacija ne sadrži provjerivač tokena
ni krajnju točku u oblaku. U stvarnoj implementaciji testirajte interoperabilnost autorizacijskog poslužitelja, pristupnika i Entra
te uključite negativne testove.

## Revidirajte i provjerite

Čuvajte revizijske događaje operatora koji bilježe odbijanja autorizacije, ishod alata, trajanje
i nekonfidentiﬁkacijski identifikator za korelaciju. Ograničite pristup i razdoblje čuvanja.
Nemojte zapisivati tokene nositelja, nizove za povezivanje, potpune argumente, ugrađivanja proizvoda
ni podatke kupaca. Poruka zapisnika dokaz je za istragu,
a ne dokaz da je PostgreSQL odbio pristup.

Pokrenite [izvanmrežne testove](../solution/README.md#run-without-external-services)
za odbijene trgovine i otkazivanje MRTR-a. Pokrenite
[test baze podataka uživo](../solution/README.md#verify-real-postgresql-isolation)
za stvarni RLS, ponovnu upotrebu skupa veza, vraćanje transakcije i povlastice samo za čitanje. Lažni objekti testiraju samo ugovor aplikacije; testovi raščlambe SQL-a provjeravaju samo sintaksu.
Testovi raščlambe SQL-a provjeravaju samo sintaksu.

## Vježba

Izradite tablicu prijetnji koja obuhvaća nepouzdanog pozivatelja alata, kompromitirani host, zlonamjeran
opis proizvoda, procurjelu vjerodajnicu baze podataka i pogrešnu ulogu operatora.
Za svaku navedite prevenciju, otkrivanje, preostali rizik i odgovornu osobu.

Za udaljenu autorizaciju dodajte planove negativnih testova za pogrešnu publiku, istekli
token, pogrešnog izdavatelja, prisutnu, ali nepodudarajuću vrijednost `iss`, nedostajući oglašeni `iss`,
nepouzdan Origin, opozvan pristup trgovini i ponovnu upotrebu identifikatora između tenanata. Zabilježite
očekivani neuspjeh HTTP/protokola i potvrdite da nije upućen nizvodni poziv.

Provjerite tablicu prijetnji: procurjela izvršna vjerodajnica baze podataka predstavlja preostali
rizik jer sama postavka baze podataka ne autentificira trgovinu. Odbijeni
poziv alata ne bi smio dosegnuti repozitorij ni pružatelja.

U slučaju incidenta ograničite pristup, sačuvajte pročišćene dokaze, opozovite zahvaćene
vjerodajnice/i identifikatore putem odobrenog postupka, provjerite granice tenanata
i slijedite [sigurnosna pravila](../../SECURITY.md)repozitorija. Nemojte javno objavljivati
pojedinosti o neotkrivenoj ranjivosti.

## Što ste naučili

Autentifikacija utvrđuje tko poziva; autorizacija ograničava operacije;
RLS pruža dodatnu kontrolu baze podataka.
[Prethodno: arhitektura](../01-Architecture/README.md) |
[Sljedeće: postavljanje okruženja](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->