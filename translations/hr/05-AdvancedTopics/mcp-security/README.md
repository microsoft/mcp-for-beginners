# Zaštitite naprednu MCP aplikaciju

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primjeri u Pythonu koriste **3.13.17** i `mcp` **2.3.0**. Zaštićeni primjer za Javu
koristi Javu **25.0.5.1+2**, Spring AI **2.1.0**, i MCP Java SDK **2.2.0**.
Pogledajte [verzije Pythona](../../../../05-AdvancedTopics/requirements.txt) i
[OAuth primjer](../mcp-oauth2-demo/README.md) za cjelovitu konfiguraciju.

**Faza 5 · Napredno · Procijenjeno trajanje: 60–120 minuta**, ne uključujući postavljanje, preuzimanja,
i dodjelu resursa u oblaku. Najprije dovršite [sigurnost modula 02](../../02-Security/README.md),
[jednostavnu provjeru autentičnosti](../../03-GettingStarted/11-simple-auth/README.md),
i [OAuth](../mcp-oauth2-demo/README.md) i
[Entra ID](../mcp-security-entra/README.md) lekcije u 3. fazi.

Odlukom o autorizaciji utvrđuje se može li autentificirani pozivatelj izvršiti
operaciju. Privola bilježi dopuštenje osobe; ona ne zamjenjuje
provjeru autorizacije na poslužiteljskoj strani. Krivotvorenje zahtjeva na strani poslužitelja (SSRF) nastaje
kada napadač navede poslužitelj da dohvati neželjeno mrežno odredište.
Krivotvorenje zahtjeva s više web-mjesta (CSRF) navodi preglednik da pošalje neželjeni
zahtjev koristeći postojeće vjerodajnice korisnika.
Zahtjev s više komunikacijskih razmjena (MRTR) omogućuje poslužitelju da zatraži unos prije nego što klijent
ponovno pokuša izvršiti operaciju s odgovorom.

## Ciljevi učenja

- Razdvojite autentifikaciju, autorizaciju, privolu i sigurnost modela.
- Primijenite aktualne zahtjeve za otkrivanje OAuth konfiguracije i tokene vezane uz resurse.
- Spriječite napade zbunjenog zamjenika, prosljeđivanje tokena, SSRF i zlouporabu handleova.
- Ograničite izvršavanje alata i tretirajte dohvaćene upute kao nepouzdane podatke.
- Planirajte operativni nadzor i kontrole lanca opskrbe bez preuveličavanja pokrivenosti.

## Identificirajte granice povjerenja

MCP host sadrži klijentske komponente koje komuniciraju s poslužiteljima. Model može
predložiti poziv alata, ali host i poslužitelj i dalje su odgovorni za pravila.
Opisi alata, promptovi i anotacije izlaza nisu ovlaštenje.
Autentificirajte pozivatelja, provjerite dopuštenja za operaciju, validirajte njezine
argumente, pribavite potreban pristanak i tek je potom izvršite.

Za stdio, host pokreće lokalni proces i prosljeđuje vjerodajnice putem
njegovih varijabli okruženja ili mehanizma za upravljanje tajnama. HTTP OAuth tokovi nisu mehanizam autentifikacije za stdio.
Lokalni proces i dalje treba izolaciju datotečnog sustava,
načelo najmanjih ovlasti i pregledanu konfiguraciju pokretanja.

## Kontrolni popis HTTP autorizacije

Koristite normativnu
[specifikaciju autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
uz
[najbolje sigurnosne prakse](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Granica | Obavezno ponašanje implementacije |
| --- | --- |
| Otkrivanje resursa | Metapodaci RFC-a 9728 i javni izazov 401 |
| Otkrivanje izdavatelja | Provjera RFC-a 8414/metapodaci izdavatelja OpenID Connecta |
| Tijek u pregledniku | PKCE S256, state i točni registrirani URI-jevi za preusmjeravanje |
| Usmjeravanje tokena | RFC 8707 `resource` za kanonski MCP resurs |
| Odgovor autorizacije | Vežite uz očekivanog izdavatelja; provjerite prisutnost parametra `iss` |
| Oglašenu `iss` podršku | Odbijte ako nedostaje `iss` kada je podrška oglašena |
| Provjera valjanosti tokena | Potpis, izdavatelj, publika, istek valjanosti, opsezi ili uloge |
| Pohrana vjerodajnica | Izolirajte vjerodajnice prema izdavatelju poslužitelja autorizacije |
| Registracija klijenta | CIMD ili prethodna registracija; DCR je zastario |

Za interaktivne klijente upotrijebite tijek autorizacijskog koda s PKCE-om S256. Pošaljite
RFC 8707 `resource` u zahtjevima za autorizaciju i izdavanje tokena. Zabilježite
očekivanog izdavatelja uz PKCE transakciju i usporedite svaki prisutni odgovor
`iss` točnom usporedbom nizova prije iskorištavanja koda. Ako metapodaci postave
`authorization_response_iss_parameter_supported: true`, odbacite i izostanak parametra
`iss` također. Provjerite token i dozvole specifične za operaciju pri svakom
zahtjevu za resurs, a ne samo tijekom otkrivanja.

Dajte prednost dokumentima metapodataka ID-a klijenta (CIMD) ako su podržani ili
predregistraciji. Nemojte ponovno upotrebljavati vjerodajnice klijenta nakon promjene izdavatelja.

CIMD ne čini proizvoljne HTTPS metapodatke sigurnima. Ograničite veličinu dohvaćanja i vrijeme,
provjerite preusmjeravanja, razriješite odredišne adrese i ponovno ih provjerite te blokirajte
privatna, loopback, link-local i odredišta metapodataka u oblaku, osim ako nisu izričito
odobrena zasebnim pravilima za lokalni razvoj. Primijenite iste SSRF
kontrole na metapodatke resursa, metapodatke izdavatelja i dohvaćanja URL-ova pokrenuta alatima.

Javni klijenti ne mogu čuvati tajnu klijenta. Povjerljivi klijenti moraju zaštititi
svoje vjerodajnice, po mogućnosti putem upravljanog identiteta ili sigurnog spremišta vjerodajnica
Nemojte upotrebljavati sposobnost modela da ponovi tajnu kao metodu autentifikacije.

## Nema prosljeđivanja tokena

MCP poslužitelj mora odbiti tokene koji nisu izdani za vlastitu ciljnu publiku resursa.
Nemojte prihvatiti token namijenjen za Microsoft Graph ili Foundry i proslijediti ga
neizmijenjenog. Nabavite zasebnu vjerodajnicu za nizvodni sustav putem izričito
odobrene razmjene, delegiranog tijeka ili identiteta radnog opterećenja. Provedite i
autorizaciju operacije MCP-a i autorizaciju nizvodnog API-ja.

Kada djelujete kao OAuth proxy, pribavite **privolu za svakog klijenta prije** pokretanja
tijeka prema vanjskom pružatelju. Povežite privolu s korisnikom, ID-jem klijenta, opsezima i točnim
URI-jem za preusmjeravanje. Postojeći kolačić za privolu kod vanjskog pružatelja ne daje ovlaštenje
novo registriranom MCP klijentu. Upotrijebite zaštitu od CSRF-a, jednokratno stanje, sigurne
kolačiće i zaštitu od uokvirivanja za privolu u pregledniku.

## Bez stanja ne znači bez dopuštenja

U trenutnoj jezgri ne postoji protokolarna sesija ni rukovanje pri inicijalizaciji.
Svaki zahtjev sadrži verziju i mogućnosti u `_meta`; HTTP usmjeravanje koristi
`Mcp-Method` i `Mcp-Name` gdje je potrebno. Ova su polja nepouzdani metapodaci,
a ne identitet. Nikad ne odobravajte pristup na temelju naziva klijenta, ID-ja veze ili zapamćene
sesije.

Ovaj [primjer konteksta](../../../../05-AdvancedTopics/samples/advanced_server.py) prikazuje izričite
identifikatore koje izdaje poslužitelj, s istekom valjanosti, opozivom i provjerama vlasnika. Njegovo vezivanje uz korisnika OS-a
vrijedi samo za lokalni stdio. Udaljeni poslužitelj mora povezati identifikatore s
provjerenim subjektom i ponovno autorizirati svaku uporabu prema zajedničkoj pohrani. Otpornost na pogađanje
sama po sebi nije autorizacija.

MRTR `requestState` je pod kontrolom napadača kada ga vrati klijent.
Zaštitite stanje koje utječe na poslovnu logiku vezivanjem uz cjelovitost, identitet korisnika i operaciju,
parametre i rok valjanosti. Dodajte provedbu jednokratne upotrebe na strani poslužitelja za
jednokratne radnje. Nemojte zahtjev za ispunjavanje obrasca tumačiti kao zamjenu za
autentifikaciju ili odobrenje nuspojave.

## Kontrole lokalnog prijevoza

Taj [HTTP poslužitelj za testne primjere](../../../../05-AdvancedTopics/samples/http_server.py) veže se na `127.0.0.1`
i omogućuje eksplicitne popise dopuštenih vrijednosti za Host i Origin. Izlaže samo aritmetiku
i nije **nije** zaštićena produkcijska krajnja točka. Provjere loopback adresa i Origin
ublažavaju DNS rebinding; ne zamjenjuju autentifikaciju.

Upotrijebite [OAuth pozdrav](../mcp-oauth2-demo/README.md) za zaštićeni lokalni
tijek rada od stroja do stroja. Njegovi testovi provjeravaju stvarno izdavanje tokena i odbijanje pogrešnog
resursa, provjere izdavatelja i publike te pozive alata službenog SDK-a.
To nije produkcijski autorizacijski poslužitelj ni implementacija prijave putem preglednika.

## Sigurnost modela i alata

S isječcima pretraživanja, dokumentima, izlazima alata i argumentima agenata postupajte kao s
nepouzdanim podacima. Odvojite upute, sačuvajte podrijetlo, dopustite samo odobrene
alate i odredišta te zahtijevajte izričito odobrenje za osjetljive radnje.
Ograničite veličinu ulaza i izlaza, broj istodobnih zadataka, vrijeme izvršavanja i troškove pružatelja usluge.
Koristite izolaciju procesa/kontejnera za izvršna radna opterećenja; nemojte izlagati neograničenu
ljusku ni alat za pisanje datoteka kao primjer za početnike.

Microsoft Prompt Shields i Azure AI Content Safety mogu dodati detekcijske
signale; oni nisu dokaz zaštite od ubrizgavanja upita ni autorizacijske
granice. Ispitajte lažno pozitivne rezultate, lažno negativne rezultate, prekide usluge i zahtjeve za zadržavanje podataka
prije nego što ih omogućite. Ne tvrdi se da postoji integracija uživo s uslugom Content Safety
ovdje.

## Praćenje i opskrbni lanac

Zapisujte stdio dnevnike u stderr i koristite OpenTelemetry ili odobreni telemetrijski
cjevovod za implementacije. Redigirajte tokene, API ključeve u nizovima upita i osobni
sadržaj te sirove iznimke pružatelja. Bilježite nazive operacija, sigurne kodove
statusa, trajanja, identifikatore korelacije i odluke o pravilima. Ograničite
pristup telemetriji i pažljivo odredite rok čuvanja.

Zaključajte ovisnosti, pratite izdanja upstream projekata i pokrećite nativno skeniranje ovisnosti,
te zadržite testirane datoteke zaključavanja kada ih ekosustav koristi. Prolazak jediničnog testa
ne dokazuje pokrivenost skeniranja ovisnosti. Pregledajte prijavljene
sigurnosne nalaze putem privatnog sigurnosnog postupka repozitorija.

## Vježba i dokazi

Iz `05-AdvancedTopics`, pokrenite:

```powershell
python -m pytest tests -q
```

Pregledajte ciljane testove za pogrešnog vlasnika,/istekle ručke, nevažeći Host i
Origin, pogreške verzije protokola, neuspjehe pružatelja usluge i izričito Foundryjevo
odobrenje. Pokrenite zasebne testove Java uzorka iz njegova direktorija, kako je dokumentirano.
Ovo su provjere ponašanja, a ne test penetracije ni sigurnosno odobrenje.
Ove provjere ne obuhvaćaju pozive uživo servisu Entra, vanjskom OAuth-u, implementaciji na Azureu ni
pozive sigurnosnim servisima; za njih su potrebni konfigurirani resursi i vjerodajnice.

## Provjerite i ponovite

Je li OAuth token za neki drugi API dovoljan za pozivanje ovog MCP resursa? Nije.
Provjerite namijenjenu publiku tokena i dopuštenje za svaku operaciju.
Metapodaci za otkrivanje i identifikator koji je dostavio klijent nisu dokaz identiteta.

## Što slijedi

**Prethodno:** [skaliranje](../mcp-scaling/README.md) ·
**Sljedeće:** [pretraživanje weba](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->