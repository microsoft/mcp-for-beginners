# Praktična implementacija

[![Izradite, testirajte i implementirajte MCP aplikacije](../../../translated_images/hr/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Upotrijebite verzionirani izvorni kod u nastavku ako video prikazuje stariju sintaksu SDK-a.

U ovom se poglavlju koncepti MCP-a pretvaraju u funkcionalne alate, resurse, upite i
klijente. Započnite lokalnim primjerom, provjerite njegovo ponašanje u protokolu, a zatim
razmotrite dodatne kontrole potrebne za udaljenu implementaciju.

Ova je lekcija namijenjena za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno vrijeme za vježbanje:** 60–120 minuta,
ne računajući postavljanje, preuzimanja i dodjelu resursa u oblaku.

## Prije početka

Najprije dovršite lekcije o [testiranju](../03-GettingStarted/08-testing/README.md) i
[implementaciji](../03-GettingStarted/09-deployment/README.md) .
Trebali biste moći pokrenuti lokalni poslužitelj, upotrijebiti klijent za pozivanje alata i
objasniti zašto je za udaljeni pristup potrebna provjera autentičnosti i autorizacija. Odaberite
jezik koji možete čitati; ne morate instalirati svako okruženje.

SDK **SDK** (komplet za razvoj softvera) skup je biblioteka za izradu
softvera. **stdio** (standardni ulaz/standardni izlaz) omogućuje klijentu razmjenu poruka
s procesom koji pokreće. Predmemorija **predmemorija** pohranjuje rezultat radi moguće ponovne upotrebe;
metapodaci predmemorije klijentu govore može li ponovno upotrijebiti rezultat i koliko dugo. Pristupnik
**pristupnik** nalazi se između klijenta i poslužitelja te može provjeravati ili usmjeravati mrežne
zahtjeve.

## Ciljevi učenja

Po završetku ove lekcije moći ćete:

- Implementirati značajke MCP-a pomoću službenog SDK-a.
- Otklanjati poteškoće i testirati stvarne interakcije klijenta i poslužitelja.
- Izraditi višekratno upotrebljive alate, resurse i upite.
- Osmisliti tijek rada koji objedinjuje nekoliko alata.
- Objasniti straničenje, obradu pogrešaka i ograničenja udaljene implementacije.

## Vježba: odaberite jedan primjer

1. Odaberite jedan redak i slijedite upute za postavljanje i testiranje. Python je
   dobar početni izbor ako želite vidjeti poslužitelj i klijent zajedno.
2. Pronađite jedan registrirani alat i pratite njegove ulazne podatke kroz poziv klijenta
   i rezultat. Zatim pronađite resurs ili upit, ako ih taj primjer sadrži.
3. U testovima primjera provjerite nevaljan unos. Utvrdite je li riječ o
   pogrešci provjere valjanosti, pogrešci alata ili problemu s vezom.
4. Vratite se ovamo i riješite vježbu te provjeru znanja u nastavku.

Datoteke README u primjerima koriste naredbe PowerShella; pokrenite ih iz navedenih
direktorija. Postavljanje i ovisnosti razlikuju se ovisno o jeziku.

| Primjer | Ciljni SDK | Ciljno okruženje izvršavanja | Fokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP poslužitelj i lokalna orkestracija Aspire |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integracija sa Springom i granice pružatelja |
| [JavaScript](samples/javascript/README.md) | Modularni poslužitelj/klijent `2.4.0` | Node.js `26.14.0` | Alat za dovršavanje, predložak resursa, događaji |
| [TypeScript](samples/typescript/README.md) | Modularni poslužitelj/klijent `2.4.0` | Node.js `26.14.0` | Tipizirani ekvivalent i zajednički testovi protokola |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Alati, resursi, upiti, potpuni klijent |
| [Straničenje](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Ograničene stranice kataloga i provjereni pokazivači |
| [Predmemoriranje](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` i `cacheScope` savjeti, načini predmemoriranja, zajednička spremišta |

Ovo su ciljevi provjere valjanosti, a ne jamstvo da svaki vanjski host ili
usluga podržava ovu reviziju. Verzije izdanja SDK-a i revizije protokola
različiti su brojevi verzija. Slijedite vlastite upute za postavljanje i dokaze za svaki primjer.

Alati za dovršavanje u Nodeu i Pythonu koriste `demo-model` i simulirane odgovore.
Ne pozivaju pružatelja niti dokazuju stvarnu kvalitetu modela, latenciju ili potrošnju
tokena. Testovi po potrebi umeću zamjenske granice pružatelja; pozivi u stvarni oblak
provjeravaju se zasebno.

Službeni izvori:

- [Pregled SDK-a](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Trenutačna specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementirajte primitive poslužitelja

**Resursi** izlažu kontekst putem URI-jeva. Navedite resurse ili predloške resursa,
a zatim pročitajte određeni URI. Primjer za Python izlaže `models://` i
`greeting://{name}` predložak. Pristup resursima i dalje zahtijeva autorizaciju kada
podaci nisu javni.

**Upiti** pružaju poruke za ponovnu upotrebu koje aplikacija može prikazati
modelu. Pythonov `review_code` upit umeće dostavljeni kod u zahtjev za pregled;
sam po sebi ne pokreće kod niti obavlja pregled.

**Alati** izlažu pozivljive operacije sa shemama ulaznih podataka. Model može predložiti
poziv, ali host upravlja izvršavanjem, odobrenjem korisnika i pristupom. Provjerite
argumente, autorizirajte zatraženu operaciju i pri
pogrešci vratite vidljivu poruku. Sama provjera valjanosti sheme ne autorizira radnju.

Pročitajte povezani izvorni kod umjesto kopiranja starijih `.tool(...)`, inicijalizacijskih
ili fragmenata povratnih poziva od poslužitelja klijentu. Primjeri za Node koriste modularnu
registraciju SDK-a i modernu `serveStdio` ulaznu točku. Pythonov klijent fiksira
reviziju i izričito šalje zahtjev za otkrivanje, čime izbjegava predmemoriju fiksiranog
otkrivanja koju SDK sintetizira.

## Testirajte ponašanje protokola

Moderni protokol ne koristi `initialize`,
`notifications/initialized`niti `Mcp-Session-Id`. Svaki zahtjev sadrži svoju
verziju i metapodatke klijenta. Poslužitelji implementiraju `server/discover`, vraćaju
metapodatke poslužitelja i odbacuju nepodržane revizije.

Testovi pokreću stvarne klijente i poslužitelje. Neki razmjenjuju poruke među
procesima putem stdio; drugi šalju HTTP zahtjeve na loopback adresu, koja
ostaje na vašem računalu. Neki testovi pregledavaju i izvorne poruke,
uključujući vrstu rezultata i metapodatke predmemorije, umjesto da se oslanjaju samo na
formatirani prikaz Inspectora.

Zajednički paket testova za Node instalira obje jezične varijante, izgrađuje TypeScript
i pokreće se jednom iz JavaScripta. Paket testova za Python pokreće i programe za straničenje
i predmemoriranje. Za točne naredbe slijedite datoteke README.

Uklonite zapisnike sa standardnog izlaza za stdio poslužitelje. Prije ponovnog pokušaja dijagnosticirajte pogrešku;
ponovni pokušaj pisanja bez ključa operacije na razini aplikacije i usklađivanja može
ponoviti njegov sporedni učinak. Ključ operacije identifikator je kojim aplikacija
prepoznaje ponovne pokušaje istog upisa; poslužitelj ga mora provjeravati i bilježiti
da bi ta zaštita djelovala. Usklađivanje znači provjeru je li upis već izvršen
prije odluke o sljedećem koraku. Za veće
popise pogledajte vježbu o [straničenju](pagination/README.md).

## Postavljanje Inspector CLI-ja

Inspector je neobavezan alat za slanje zahtjeva MCP poslužitelju; testovi
primjera ne zahtijevaju ga. Slijedite upute za [izgradnju iz izvornog koda](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kako biste izgradili Inspector `2.18.0`, a zatim postavite putanju CLI-ja u PowerShellu:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Vratite se u direktorij odabranog primjera i pokrenite dokumentirane naredbe CLI-ja.
Uvijek navedite `--protocol-era modern`: ad hoc naredbe inače prema zadanim postavkama koriste
naslijeđeni način. `--connect-timeout 15000` prima milisekunde. Upotrijebite jednu variadičku
`--tool-arg` opciju za nekoliko `key=value` argumenata.

Time se izgrađuje CLI, a ne interaktivna web-aplikacija. Upotrebljavajte samo
neosjetljive podatke iz primjera i provjerite ovisnosti prije korištenja privatnih podataka.

## Osigurajte udaljenu implementaciju

Lokalni primjeri sa stdio oslanjaju se na pokretanje pouzdanog procesa. Premještanje jednog
primjera iza mrežnog preslušivača ne dodaje automatski provjeru autentičnosti ni autorizaciju.
Za Streamable HTTP svaki zahtjev mora sadržavati odgovarajući `Mcp-Method` i, gdje je
potrebno, zaglavlja `Mcp-Name` . Pristupnik mora očuvati tijelo i potrebne
metapodatke, provjeriti ili proslijediti odgovarajući izazov provjere autentičnosti te
ne smije ponovno uvesti uklonjeni ID sesije ili naslijeđeni tijek `/sse` rada.

Azure API Management jedan je primjer pristupnika. Može primjenjivati pravila i
ograničavati brzinu zahtjeva, no poslužitelj i dalje mora provjeriti je li token izdan
za njega i smije li pozivatelj izvršiti zatraženu operaciju. Nemojte izravno prosljeđivati token
namijenjen drugom resursu nizvodnoj usluzi.
Uklonite vjerodajnice i osjetljiva tijela zahtjeva iz zapisnika.

Nakon uspješnog lokalnog primjera izvedite ovu vježbu implementacije:

1. Odaberite HTTP primjer i zabilježite njegov stvarni priključak, krajnju točku i okruženje izvršavanja.
2. Pakirajte trenutačni izvorni kod, a ne naslijeđeni vanjski predložak za koji se pretpostavlja da je
   kompatibilan s protokolom. Tajne čuvajte u platforminu spremištu tajni.
3. Konfigurirajte HTTPS i autorizaciju prije omogućavanja javnog pristupa. Provjerite je li
   token namijenjen ovom poslužitelju i daje li samo dopuštenja koja
   su pozivatelju potrebna.
4. Konfigurirajte obradu zaglavlja zahtjeva pristupnika/i ograničite veličine zahtjeva,
   vrijeme izvršavanja i brzinu zahtjeva.
5. Pomoću stvarnog SDK klijenta provjerite otkrivanje i dopuštenu operaciju putem
   pristupnika. Provjerite i nepostojeće tokene, pogrešne publike, nedostatna
   dopuštenja te neusklađena zaglavlja/naziva metoda; sve to mora dovesti do pogreške.
6. Provjerite čišćenje, rotaciju vjerodajnica i mogućnost praćenja bez zapisivanja
   tokena ili sirovog privatnog sadržaja.

Lokalni primjeri ne konfiguriraju udaljenu implementaciju, pružatelja identiteta
ni pravila pristupnika. Sve provjerite zasebno prije izlaganja usluge.
Dodjela resursa može uzrokovati troškove; upotrijebite testnu pretplatu i očistite
resurse.

Prije implementacije proučite [specifikaciju autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [lekcije o sigurnosti](../02-Security/README.md) .

## Vježba

Osmislite tijek rada za problem iz svojeg područja:

1. Odredite tri ili četiri korisne operacije i potrebna dopuštenja.
2. Nacrtajte interakciju hosta, pružatelja modela, MCP klijenta i poslužitelja.
3. Implementirajte jednu operaciju prema stvarnom obrascu SDK-a iz izvršivog primjera.
4. Dodajte upit koji opisuje kako je upotrijebiti bez dodjeljivanja dodatnih ovlasti.
5. Testirajte uspješno izvršavanje, nevaljan unos, odbijanje i ponovljeni zahtjev.
6. Odlučite za koje je stanje potreban izričit identifikator, rok isteka ili ključ operacije.

## Provjerite svoje razumijevanje

1. Koja je razlika između alata, resursa i upita?
2. Zašto sama provjera valjanosti sheme ne autorizira poziv alata?
3. Što klijent mora učiniti s pokazivačem za straničenje?

**Provjera:** Alat izvršava operaciju, resurs pruža kontekst, a
upit pruža poruke za ponovnu upotrebu. Autorizacijom se zasebno odlučuje smije li
pozivatelj izvršiti operaciju. Prosljeđujte pokazivač neizmijenjen sve dok
poslužitelj ne vrati pokazivač koji slijedi.

## Sažetak i sljedeći koraci

Pratili ste lokalnu MCP operaciju i razmotrili promjene na mrežnoj
granici. Nastavite s temama [straničenja](pagination/README.md) i
[predmemoriranja](caching/README.md) kroz ciljane neobavezne vježbe, a zatim primijenite ono što
ste naučili u
[najboljim praksama](../08-BestPractices/README.md) i
[studijama slučaja](../09-CaseStudy/README.md). Za dodatnu neobaveznu granu pogledajte
[napredne teme](../05-AdvancedTopics/README.md).

**Prethodna lekcija:** [Implementacija MCP poslužitelja](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->