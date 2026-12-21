# Revizija provjere valjanosti kurikuluma MCP-a

> **Povijesna osnovica, 2. prosinca 2026.:** Ovo djelomično izvješće čuva
> izvorne snimke revizije i ishode uzoraka; nije izvješće o trenutačnom statusu migracije
> ni potvrda sigurnosti. Pogledajte
> [izvješće o otklanjanju nedostataka](./REMEDIATION_REPORT.md) za naknadne promjene, trenutačnu pokrivenost
> provjerama i preostale prepreke. To popratno izvješće dostavlja se
> zasebno u [PR-u #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> njegova relativna poveznica zahtijeva integraciju tog PR-a.
>
> **Ispravak, 3. prosinca 2026.:** Pregledom stvarnog stanja svakog zapisa koji je provela
> koordinirajuća revizija utvrđeno je da oba izvoza s 185 zapisa sadrže
> **184 otvorena upozorenja** (21 kritično, 45 visoko, 96 srednje, 22 nisko) i jedno srednje
> upozorenje koje je već bilo ispravljeno 23. listopada, prije ove revizije. Neovisni
> paginirani upit potvrdio je ta stanja. Oznaka s 184 upozorenja bila je
> točna; 185 vraćenih zapisa ne znači 185 otvorenih upozorenja. Nijedno zatvaranje uživo
> ne pripisuje se predloženim zakrpama. Izvorni brojevi u nastavku ostaju
> povijesni podaci, a ne ispravljeni ukupni iznosi trenutačnog stanja; pogledajte
> [izvješće o otklanjanju nedostataka](./REMEDIATION_REPORT.md) za konačno usklađivanje.
> Odbačena Dependabot
> upozorenja, otvorena upozorenja skeniranja koda i sigurnosna upozorenja repozitorija vratili su
> nulu; ti brojevi ne potvrđuju pokrivenost skenerom. Skeniranje tajni
> vratilo je HTTP 404, a sigurnosne postavke HTTP 403/404, stoga ta
> ostaju **NEPROVJERENA**. Zakrpe u otvorenim PR-ovima ne zatvaraju upozorenja uživo.

## Sažetak za rukovodstvo

**Status: djelomično; nije potvrda sigurnosti.** Ova je revizija započela od
`main` u `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. prosinca
2026. Generirani prijevodi i prevedene slike bili su isključeni.
Opisi ispravaka odnose se na pripremljene zahtjeve za povlačenje, a ne na promjene koje su već
spojene u `main`.

Trenutačna specifikacija i dalje je **2026-07-28**. Nekoliko testiranih primjera
koristi tu reviziju; osam testiranih poslužitelja JavaScript/TypeScript i dalje dogovara verziju
2025-11-25. To su primjeri naslijeđene kompatibilnosti, a ne implementacije
trenutačnog protokola.

Obje paginirane snimke GitHuba sadrže **185 otvorenih Dependabot upozorenja**.
Nijedno upozorenje nije odbačeno, nijedan zahtjev za povlačenje nije spojen i nijedna tajna nije
rotirana. Skeniranje tajni nije bilo dostupno; prazan odgovor upozorenja skeniranja
koda ne potvrđuje da CodeQL pokriva repozitorij.

| Ozbiljnost | Aktivno prije | Aktivno poslije | Novo izvan izvornog raspona lokalno | Već čisto u revidiranoj glavnoj grani | I dalje zahvaćeno ili nije lokalno nadograđeno |
|---|---:|---:|---:|---:|---:|
| Kritično | 21 | 21 | 4 | 2 | 15 |
| Visoko | 45 | 45 | 36 | 0 | 9 |
| Srednje | 97 | 97 | 89 | 1 | 7 |
| Nisko | 22 | 22 | 20 | 0 | 2 |
| Ukupno | 185 | 185 | 149 | 3 | 33 |

To su **brojevi pojedinačnih upozorenja**, a ne jedinstvene ranjivosti. Lokalne
usporedbe raspona nisu GitHubova rješenja, novo sveobuhvatno skeniranje savjetodavnih upozorenja
ni dokaz iskoristivosti. Brojevi na GitHubu ostaju nepromijenjeni dok
održavatelji ne spoje primjenjive promjene i GitHub ponovno ne izračuna upozorenja.

Ograničeno popratno izvješće sadrži registar upozorenja s 185 redaka, izvorne
i konačne usporedbe verzija, identifikatore savjetodavnih upozorenja, skupine ispravaka, pojedinačne
prepreke i potpun inventar. Neobrađeni autentificirani izvozi upozorenja i
redigirani kandidati skeniranja tajni namjerno nisu **predani u ovaj
javni repozitorij**, u skladu s datotekom [SECURITY.md](./SECURITY.md).
Popratno izvješće i dokazi naredbi čuvaju se uz sesiju revizije.

## Osnovica

Službeni izvori provjereni su **2026-12-02 UTC**. Verzija paketa nije
verzija protokola, a najava izdanja ne dokazuje da se uzorak može izgraditi.

| Komponenta | Najnovija stabilna verzija uočena | Izvor i napomene |
|---|---|---|
| Specifikacija MCP-a | 2026-07-28 | [Specifikacija](https://modelcontextprotocol.io/specification), [izdanje](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [zapis promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Potpuna paginirana povijest izdanja nije sadržavala novije izdanje ni RC; 2026-07-28-RC prethodi konačnom izdanju. |
| Python `mcp` | 2.3.0 | [Službeno izdanje](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 ili noviji. |
| Podijeljeni SDK za TypeScript | 2.4.0 | [Službeno izdanje](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core i server-legacy zasebni su paketi. Izdanje Node adaptera je 2.1.2. |
| Monolitni TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Službeno izdanje](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Nemojte instalirati nepostojeći monolitni SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Službeno izdanje](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Izvršavanje tijekom rada ovdje i dalje nije provjereno. |
| Java SDK | 2.2.0 | [Službeno izdanje](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Službeno izdanje](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI i temeljni Java SDK imaju različite brojeve verzija. |
| Rust `rmcp` | 3.12.1 | [Službeno izdanje](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nije pronađen | U revidiranim modulima na engleskom jeziku nisu pronađene praćene Go datoteke manifesta ovisnosti. |
| MCP Inspector | izdanje 2.17.0 | [Službeno izdanje](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Konfigurirano zrcalo npm-a prijavilo je 2.16.0; podudarnost objava i izvršavanje Inspectora 2.17.0 su **NEPROVJERENI**. |
| Autorizacija | 2026-07-28 | [Službeni zahtjevi za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Sigurnosne najbolje prakse | 2026-07-28 | [Službene sigurnosne smjernice](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registar upozorenja

Ograničeni registar sadrži po jedan redak za svako aktivno upozorenje, uključujući izvor,
broj, GHSA/CVE, ozbiljnost i navedenu ocjenu CVSS, paket, ekosustav, manifest,
modul, zahvaćeni raspon, zakrpanu verziju, odnos i opseg ovisnosti,
Dependabot PR, starost u danima prema UTC-u, osnovne verzije, konačne verzije i status.
Polja koja nedostaju označena su kao **NEPROVJERENA**, i nisu zaključivana.

Izvoz uključuje sve stranice otvorenih i odbačenih Dependabot upozorenja, otvorenih
upozorenja skeniranja koda i sigurnosnih upozorenja repozitorija. Obje snimke vratile su:

| Izvor | Uočeni rezultat |
|---|---|
| Otvorena Dependabot upozorenja | 185: 179 npm, 2 pip, 4 Rust |
| Odbačena Dependabot upozorenja | 0 |
| Otvorena upozorenja skeniranja koda | 0; omogućavanje skenera i jezična pokrivenost nisu provjereni |
| Otvorena upozorenja skeniranja tajni | **NEPROVJERENO: HTTP 404**, onemogućeno ili nedostupno |
| Sigurnosna upozorenja repozitorija | 0 |
| Otvoreni Dependabot PR-ovi | 0; nema Dependabot PR-ova za pregled ili spajanje |

Tri aktivna upozorenja zastarjela su u odnosu na revidirane `main` datoteke zaključavanja. U
ograničenom dodatku zabilježeni su točni dokazi i preporučuje se ponovno izračunavanje prije
razmatranja `inaccurate` odbacivanja. Ne pripisuju se ovim ispravcima.
Ostale neriješene skupine imaju imenovanu ulogu odgovorne osobe, izričitu prepreku i
privremenu mjeru ublažavanja; repozitorij nije dodijelio odgovornost nijednoj konkretnoj osobi.

### Pripremljeni zahtjevi za povlačenje

| Opseg | Zahtjev za povlačenje | Broj izvornih instanci upozorenja koje su novootklonjene | Ograničenja |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Svih 12 testova autentikacije prolazi; to ne znači da je npm-audit čist. |
| Modul 03 npm i kalkulatori | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dvije zamjenske naredbe za testiranje ne prolaze; čista instalacija basic-host blokirana je; migracija naslijeđenog SDK-a nije dovršena. |
| Zaključavanja laboratorija modula 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Uklonjena su i dva već zakrpana zapisa u napuštenim datotekama zaključavanja; vanjske Git/radnje na radnoj površini nisu izvršene. |

Upotrijebljeno je izvorno razrješavanje upravitelja paketa. Postojeće vrijednosti cjelovitosti SHA512
zadržane su za nepromijenjene npm artefakte. Zaključavanja Pythona čuvaju izvorne
URL-ove javnih artefakata i sažetke; njihovi grafovi ovisnosti podudaraju se s izvornim `uv`
ponovnim generiranjem. Namjerno nisu uvedeni URL-ovi registra specifični za zrcalo.
Modul 04 nema neto promjenu ovisnosti: pokušano ažuriranje nije riješilo
preostala upozorenja.

## Inventar

Statički inventar sadrži **77 kandidatskih korijena uzoraka/laboratorija** i **46
datoteka manifesta ovisnosti** u modulima od 00 do 12. Neki su korijeni nadređene
lekcije ili laboratoriji s ugrađenim kodom; to ne znači da postoji 77 zasebno izvršivih
aplikacija ni da su iscrpno popisani svi blokovi koda.

<!-- audit:inventory-summary -->

| Otkrivena vrsta | Kandidatski korijeni |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/ugrađeni isječci | 16 |
| Bilježnica | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Ograničeni inventar navodi tražena polja za svaki korijen: modul, putanju,
jezik, deklarirano okruženje izvođenja, deklaraciju MCP SDK-a i razriješenu verziju kada
je je dostupna, spomenute i uočene verzije protokola, signale prijenosa, status pregleda
autentikacije, otkrivanje testova, pregled koraka pokretanja u datoteci README/i broj upozorenja po ozbiljnosti
po korijenu. Podudaranja ključnih riječi izričito nisu dokaz ispravne autorizacije
ni ponašanja prijenosa.

### Zaključane verzije i odluke o kompatibilnosti

- Trenutačni modularni TypeScript paketi u uzorku za autentikaciju razrješavaju se na SDK 2.4.0;
  rasponi u njegovu manifestu kompatibilni su s tom stabilnom granom.
- Testirani primjeri monolitnog SDK-a 1.x ostaju naslijeđeni. Zadržite njihove oznake dok se
  uvozi, API-ji, manifesti, klijenti i provjere protokola ne migriraju zajedno; sama uspješna
  izgradnja TypeScripta nije dovoljna.
- Python iz studije slučaja `<2` ograničenje verzije štiti kompatibilnost s Chainlitom/i Semantic Kernelom
  Svježe razrješavanje s ograničenjima prošlo je `pip-audit`. Uklanjanje
  ograničenja bez testiranja integracije je **NEPROVJERENO**.
- Rustove `rmcp` deklaracije 2.1.0 zaostaju za stabilnom verzijom 3.12.1. Java primjeri koji koriste Spring
  AI 2.0.2 zaostaju za verzijom 2.1.0. Kompatibilnost i otklanjanje nedostataka uz ta ograničenja
  zahtijevaju nedostajuće alate; nije primijenjena nijedna netestirana nadogradnja na glavnu verziju.
- Deklaracije za C# u verziji 2.4.0 odgovaraju uočenoj osnovnoj verziji SDK-a, no vraćanje paketa,
  izgradnje, testovi i izvršavanje protokola i dalje su **NEPROVJERENI**.
- Ovisnosti Inspectora uključuju starije i predizdane komponente SDK-a.
  Odstupanje zrcala onemogućuje tvrdnju da je instalirana najnovija verzija Inspectora.

Ograničeni dodatak sadrži indeks zaključanih verzija prema izvornim retcima i obrazloženja.
Spominjanja u tekstu ne smatraju se automatski nametnutim ograničenjima ovisnosti.

## Sukladnost sa specifikacijom

Statusi u nastavku odnose se na **navedene dokaze**, a ne na svako pojavljivanje u
repozitoriju. Ispravna dokumentacija nije isto što i sukladnost tijekom izvođenja.

<!-- audit:conformance -->

| Zahtjev | Procjena | Datoteka/dokazi u retcima | Napomena |
|---|---|---|---|
| Bezstanjezna jezgra i metapodaci zahtjeva | Točno u vodiču; naslijeđeni kod i dalje postoji | `01-CoreConcepts/mcp-2026-07-28.md:73` | Prošlo je sedam suvremenih provjera otkrivanja za Python; osam testiranih odredišta JS/TS i dalje koristi naslijeđeno rukovanje vezom. |
| Otkrivanje i pogreške verzije | Točno u vodiču i testiranom suvremenom podskupu | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sedam odredišta odbilo je nepodržanu verziju s pogreškom -32022. |
| Zaglavlja usmjeravanja i uklonjeni GET/nastavljivost | Točno u vodiču; ostali primjeri HTTP-a NEPROVJERENI | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Testovi HTTP-a za autentikaciju prolaze; nema tvrdnje o sukladnosti HTTP-a na razini cijelog repozitorija. |
| Zahtjevi i odgovori MRTR-a za unos | Pogrešan primjer ispravljen | `01-CoreConcepts/mcp-2026-07-28.md:106` | Primjer sada koristi metodu/params i objektnu shemu; InputRequiredResult provjereno u odnosu na tipove MCP 2.3.0. |
| Obavezni resultType | Dodano objašnjenje koje je nedostajalo; testirani podskup je ispravan | `01-CoreConcepts/mcp-2026-07-28.md:135` | Svi uočeni uspješni suvremeni odgovori provjere rada sadrže complete. |
| Uklonjeni ping i/setLevel | Dodano objašnjenje koje je nedostajalo | `01-CoreConcepts/mcp-2026-07-28.md:151` | Razina zapisivanja po zahtjevu dokumentirana je; izostanak ovih metoda nije iscrpno testiran. |
| Zadaci i proširenja | Točno u vodiču; ispravljene su oznake vodiča za proučavanje | `01-CoreConcepts/mcp-2026-07-28.md:170` | Eksperimentalne integracije Tasks nisu u cijelosti izvršene. |
| Polja predmemorije i deterministički popisi | Ispravljeno nepotpuno objašnjenje; uočeno u testiranom podskupu | `01-CoreConcepts/mcp-2026-07-28.md:144` | Pregledani su suvremeni odgovori provjere rada koji se mogu predmemorirati; ponovljeni popisi alata zadržali su redoslijed unutar svakog procesa. |
| Pogreška nedostajućeg resursa -32602 | Točno u vodiču; pokrivenost pogrešaka tijekom izvođenja NIJE PROVJERENA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Ne tvrdi se da je provjerena grana nedostajućeg resursa na svakom poslužitelju. |
| 3.14 Uzorkovanje | Obavijest o zastarijevanju i zamjena ispravno su navedene | `03-GettingStarted/14-sampling/README.md:4` | Pozivi za zamjenu temeljeni na pružatelju usluge NEPROVJERENI su bez vjerodajnica. |
| 5.4 Korijeni | Obavijest o zastarijevanju i zamjena ispravno su navedene | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Izričito je navedeno da korijeni nisu mehanizam za kontrolu pristupa. |
| 5.6 Uzorkovanje | Obavijest o zastarijevanju i zamjena ispravno su navedene | `05-AdvancedTopics/mcp-sampling/README.md:4` | Podešavanje/primjeri pružatelja usluge nisu iscrpno izvršeni. |
| Izričite ručke za pozive | Ispravno u vodiču; dodano pojašnjenje o autorizaciji | `01-CoreConcepts/mcp-2026-07-28.md:93` | Dokumentirani su povezivanje s pozivateljem, autorizacija po operaciji, istek i opoziv. |
| domaćin/klijent/poslužitelj/terminologija modela | Ispravno u uzorkovanim temeljnim definicijama; globalni pregled NIJE PROVJEREN | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Domaćin stvara komponente klijenta; namjera modela sama po sebi ne predstavlja implementaciju MCP prijenosa. |

<!-- /audit:conformance -->

Sedam Python ciljeva prihvatilo je otkrivanje 2026-07-28 i odbilo nepodržanu
verziju s `-32022`; osam JavaScript/ciljeva TypeScripta dogovorilo je naslijeđenu
ekvivalentnu vrijednost. Ponovljeni `tools/list` zahtjevi imali su stabilan redoslijed unutar
svakog testiranog procesa. To ne dokazuje redoslijed među instancama ni sve scenarije
paketa testova sukladnosti.

## Uzorci rezultata

**PROŠAO** u nastavku znači da je navedena provjera prošla, a ne da je prošao svaki zatraženi
cjeloviti scenarij od početka do kraja. **ISPRAVLJENO** označava reproducirani i ispravljeni
nedostatak. **NEUSPJEH** znači da izvršena provjera nije prošla. **BLOKIRANO** znači da je potrebna
pokrivenost nepotpuna. Slijedi potpuna matrica po korijenima.

<!-- audit:sample-results -->

| Korijen | Izvršene provjere | Status | Napomena |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm paket PROŠAO | BLOKIRANO | Provjere izgradnje/i instalacije su prošle; cjelovita pokrivenost uzorka/integracijom ostaje nepotpuna |
| `03-GettingStarted/01-first-server/solution/dotnet` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/01-first-server/solution/java` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/01-first-server/solution/python` | stdio PROŠAO (2026-07-28) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/01-first-server/solution/rust` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/01-first-server/solution/typescript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/02-client` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/02-client/solution/dotnet` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/02-client/solution/java` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/02-client/solution/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/02-client/solution/rust` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/02-client/solution/server` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/02-client/solution/typescript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/03-llm-client/solution/java` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/03-llm-client/solution/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/03-llm-client/solution/rust` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PROŠAO (2026-07-28) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/06-http-streaming/solution/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/10-advanced/code/python` | stdio PROŠAO (2026-07-28) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `03-GettingStarted/10-advanced/code/typescript` | npm paket NIJE PROŠAO | NEUSPJEH | Izgradnja je prošla; navedeni test samo je neuspješna zamjenska implementacija |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm paket PROŠAO | BLOKIRANO | Provjere izgradnje/i instalacije su prošle; cjelovita pokrivenost uzorka/integracijom ostaje nepotpuna |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm paket PROŠAO | BLOKIRANO | Provjere izgradnje/i instalacije su prošle; cjelovita pokrivenost uzorka/integracijom ostaje nepotpuna |
| `03-GettingStarted/11-simple-auth/solution/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm paket PROŠAO | BLOKIRANO | Provjere izgradnje/i instalacije su prošle; cjelovita pokrivenost uzorka/integracijom ostaje nepotpuna |
| `03-GettingStarted/14-sampling/code/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/14-sampling/solution/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm paket NIJE PROŠAO | NEUSPJEH | Izgradnja je prošla; navedeni test samo je neuspješna zamjenska implementacija |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm paket NIJE PROŠAO | BLOKIRANO | Čista instalacija blokirana je jer potreban artefakt nije dostupan na zrcalnom poslužitelju |
| `03-GettingStarted/samples/csharp/src` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/samples/java/calculator` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/samples/javascript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | ISPRAVLJENO | Reproducirani neuspjeh stdout protokola ispravljen; regresijski test aritmetike i dijeljenja s nulom prolazi |
| `03-GettingStarted/samples/python` | stdio PROŠAO (2026-07-28); 2 pytest testa i izravne provjere funkcije/protokola PROŠLE | PROŠAO | Provjere stdio kalkulatora prošle; ne predstavlja opću potvrdu sukladnosti |
| `03-GettingStarted/samples/rust` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `03-GettingStarted/samples/typescript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | ISPRAVLJENO | Reproducirani neuspjeh stdout protokola ispravljen; regresijski test aritmetike i dijeljenja s nulom prolazi |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `04-PracticalImplementation/samples/java/containerapp` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `04-PracticalImplementation/samples/javascript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `04-PracticalImplementation/samples/python` | stdio PROŠAO (2026-07-28) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `04-PracticalImplementation/samples/typescript` | npm paket PROŠAO; stdio PROŠAO (2025-11-25) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `05-AdvancedTopics` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `05-AdvancedTopics/mcp-oauth2-demo` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `05-AdvancedTopics/web-search-mcp` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest slučajeva PROŠLO | PROŠAO | Testirana dokumentirana lokalna provjera pouzdanosti; ne tvrdi se integracija s hostanom uslugom |
| `09-CaseStudy/docs-mcp/solution/python` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PROŠAO (2026-07-28) | BLOKIRANO | Provjera stdio smoke prošla; nije potpuna provjera/oblaka/HTTP validacija |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm paket PROŠAO | BLOKIRANO | Provjere izgradnje/i instalacije su prošle; cjelovita pokrivenost uzorka/integracijom ostaje nepotpuna |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOKIRANO (2026-07-28) | BLOKIRANO | Otkrivanje/lažno vrijeme prošlo; vanjski alati Git i VS Code namjerno nisu pozvani |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm paket PROŠAO | BLOKIRANO | Provjere izgradnje/i instalacije su prošle; cjelovita pokrivenost uzorka/integracijom ostaje nepotpuna |
| `11-MCPServerHandsOnLabs/00-Introduction` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `11-MCPServerHandsOnLabs/01-Architecture` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `11-MCPServerHandsOnLabs/02-Security` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `11-MCPServerHandsOnLabs/03-Setup` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `11-MCPServerHandsOnLabs/04-Database` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Izvođenje NIJE PROVJERENO; samo statički popis | BLOKIRANO | Potrebno čisto postavljanje samo iz README-a, izvođenje,/pozivi alata ili integracije nisu u potpunosti ispitani |
| `11-MCPServerHandsOnLabs/06-Tools` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |
| `11-MCPServerHandsOnLabs/08-Testing` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |
| `11-MCPServerHandsOnLabs/10-Deployment` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NEPROVJERENO izvršavanje; samo statički inventar | BLOKIRANO | Potrebno čisto postavljanje samo prema README-u, pozivi alata tijekom izvršavanja/ili integracije nisu u potpunosti isprobani |

<!-- /audit:sample-results -->

### Naredbe i zabilježeni izlaz

| Provjera | Naredbe | Uočeni dokazi |
|---|---|---|
| Provjere npm projekata | U svakom od 17 projekata: `npm ci --ignore-scripts --no-audit --no-fund`, deklarirana međuverzija, deklarirani testovi gdje postoje | Prošlo je 14 skupova naredbi, a 3 nisu prošla. Većina projekata nema testove. Skripte životnog ciklusa namjerno su onemogućene, pa ovo nije doslovno izvođenje svakog postupka postavljanja iz README-a. |
| Regresija kalkulatora | JavaScript `npm test`; TypeScript `npm test` međuverzije, zatim pokreće zajednički test | Oboje je prošlo. Prije ispravka, početni tekst stdouta uzrokovao je neuspjeh raščlambe JSON-a. Provjerena su sva četiri aritmetička alata i dijeljenje s nulom. |
| Autentikacija TypeScriptom | `npm run build` i `npm test` | Međuverzija i 12 testova prošli su. Prijava preko vanjskog davatelja autorizacije nije isprobana. |
| Pythonov kalkulator | `python -m pytest -q`; postojeći `test_calculator.py` | dva pytest testa i izravne provjere funkcija/protokola prošli su. |
| Bočni proces za pouzdanost | `python -m unittest discover` u direktoriju s primjerom | Šest je testova prošlo, uključujući slučajeve neuspjeha/ponovnog pokretanja/i istodobnosti. |
| Brza provjera Stdio protokola | Lokalni za sesiju `smoke-stdio.py` pokreće svaki poslužitelj i šalje JSON-RPC | 14 PROŠLO, 1 BLOKIRANO. Isprobani su otkrivanje ili naslijeđena inicijalizacija, ponovljeni popisi alata, pregledani sigurni pozivi alata, izloženi resursi/predlošci i upiti. Obavezni moderni `resultType` i predmemorijski elementi pregledani su. |
| Pythonova sintaksa | Raščlani sve praćene Pythonove datoteke na engleskom pomoću `ast.parse` | Raščlanjeno je 39 datoteka. To ne potvrđuje ispravnost tijekom izvršavanja. |
| Vraćanje zaključanih laboratorijskih okruženja | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Obje su konačne kanonske datoteke zaključavanja vraćene; po 38 paketa. Brze provjere koristile su upravo ta laboratorijska okruženja. |

Napredni projekti TypeScript i MCP Apps my-app mogu se međuizgraditi, ali njihove deklarirane
testne skripte neuspješne su zamjenske skripte. Basic-host ne može dovršiti čistu
instalaciju jer konfigurirano zrcalo vraća 404 za obavezan artefakt.
Nemojte tiho uklanjati te neuspjehe niti tvrditi da su uzorci u potpunosti testirani.

U izoliranim alatima za reviziju korišteni su Node 24.23.0 i Python 3.13.14. Domaćin
imao je .NET runtime, ali ne i .NET SDK, niti Java/Maven ili Rust/Cargo toolchain.
Te međuizgradnje, testovi, izvorni skeneri i provjere protokola uživo **NEPROVJERENI**.
Na zajedničkom računalu nisu napravljene nikakve globalne promjene runtimea.

Kod povezan s oblakom, povlačenje modela/dostupnost implementacije, Azure
konfiguracija, aktivni tijekovi OAuth davatelja, izolacija RLS-a baze podataka, interakcija s VS Codeom
i ponašanje HTTP-a izvan testova autentikacije ostaju **NEPROVJERENI**.
Nisu dostavljene vjerodajnice. Ne smije se pretpostaviti da su pseudonimi implementacije
kanonski ID-jevi modela. Nije isječak iz svakog README-a preveden u izvršivi oblik ni uspoređen s
njegovom implementacijom, a nedostajući testovi brze provjere nisu dodani u sve laboratorijske projekte.

## Sigurnosni nalazi

### Pregled sadržaja

Već postojeći [sigurnosni vodič izvornog koda](./02-Security/mcp-security-best-practices.md)
obuhvaća provjeru publike tokena, zabranu prosljeđivanja, rukovatelje vezane uz pozivatelja,
najmanje ovlasti, granice ulaza, promjene definicija alata i pristanak na proxy.
Uzorak za [autentikaciju](./02-Security/samples/cimd-dcr-auth/README.md) razlikuje
provjeru valjanosti poslužitelja resursa od odgovornosti/poslužitelja autorizacije klijenta,
daje prednost CIMD-u, dokumentira kontrole PKCE-a i SSRF-a te sadrži isprobane JWT i
testove opsega. Ova opažanja ne predstavljaju cjelovit pregled svakog sigurnosnog isječka.

<!-- audit:security-coverage -->

| Tema | Procjena | Datoteka/dokazi redaka |
|---|---|---|
| OAuth 2.1 / PKCE | Obuhvaćeno postavljanjem autentikacije; aktivni tijek davatelja NEPROVJEREN | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metapodaci zaštićenog resursa i indikatori resursa | Obuhvaćeno smjernicama za autentikaciju; interoperabilnost među davateljima NEPROVJERENA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Provjera publike / bez prosljeđivanja | Prisutno; JWT/testovi opsega prolaze u uzorku za autentikaciju | `02-Security/mcp-security-best-practices.md:42` |
| Provjera izdavatelja prema RFC-u 9207 | Ispravljeno je uvjetno pravilo za nedostajućeg izdavatelja; tijek u pregledniku klijenta NEPROVJEREN | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Prednost ima CIMD / DCR je zastario | Prisutno; testirana je klasifikacija mehanizma | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Zbunjenost zastupnika | Prisutno; potpuna implementacija proxyja NEPROVJERENA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentirano kao odgovornost poslužitelja autorizacije; opseg implementacije NEPROVJEREN | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Otmica sesije i rukovatelja | Prisutno za rukovatelje; sve zadržane naslijeđene sesije NEPROVJERENE | `02-Security/mcp-security-best-practices.md:56` |
| Ubrizgavanje upita, trovanje i naknadno zlonamjerne promjene | Granice/prisutne su kontrole promjena metapodataka; učinkovitost NEPROVJERENA | `02-Security/mcp-security-best-practices.md:76` |
| Najmanje ovlasti i provjera valjanosti ulaza | Prisutno; ne dokazuje da ih provodi svaki ugrađeni primjer | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / Ponovno povezivanje DNS-a | NEPROVJERENO u svim primjerima HTTP-a | `03-GettingStarted/11-simple-auth/README.md:235` |
| Rukovanje tajnama i tokenima/zapisivanje PII-ja | Djelomična pokrivenost skenerom; povijest i svi putovi zapisivanja NEPROVJERENI | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID i RLS baze podataka | Pregledan je odabrani tekst; izolacija klijenata i aktivni tijek identiteta NEPROVJERENI | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Ispravljeni edukativni tekst objašnjava uvjetno odbijanje nedostajućeg`iss` izdavatelja,
stanje MRTR-a zaštićeno integritetom i autorizaciju pri svakoj operaciji rukovatelja.
Baza podataka, napredni OAuth, Entra ID i drugi opsežni ugrađeni primjeri
i dalje zahtijevaju provjeru tijekom izvršavanja i semantički pregled redak po redak. Ne tvrdi se
da su sva autorizacija, ljuska, SQL, putanje datoteka, Origin, zapisivanje tokena ili rukovanje PII-jem
sigurni.

### Pokrivenost pregleda koda

Pomoćni alat za sigurnosni pregled dostupan u ovom okruženju prihvaćao je samo promijenjene
datoteke i odbio pregled osnovne inačice kad je početni diff bio prazan. Stoga
njegov odgovor za prazan diff **nije** procjena ranjivosti osnovne inačice.
Ovdje se ne tvrdi da je neovisno potvrđena nova ranjivost izvornog koda osnovne inačice.

| # | Ozbiljnost | Datoteka | Redci | Ranjivost | Pouzdanost |
|---|----------|------|-------|---------------|------------|

Prazna tablica bilježi **nepotpun pregled osnovne inačice,**, a ne odsutnost rizika u repozitoriju.
Poznata upozorenja o ovisnostima u cijelosti su navedena u ograničenom registru upozorenja.
Nalazi izvornog koda koji bi mogli biti osjetljivi moraju se prijaviti putem MSRC-a, a ne kao javni problemi.

### Skeneri ovisnosti i tajni

| Skener | Rezultat | Ograničenja pokrivenosti |
|---|---|---|
| `npm audit --package-lock-only --json` | Pokušano za svih 17 npm manifesta; uglavnom blokirano odgovorom HTTP 429 na konfiguriranoj usluzi revizije | Kasnija uspješna revizija auth-projekta i dalje prijavljuje neriješeno poznato upozorenje. Izravan pristup registru nije uspio zbog TLS-a. Neuspjeh ne znači da nema ranjivosti; pokrivenost novim upozorenjima ostaje neprovjerena. |
| `pip-audit` | Nema poznatih ranjivosti u svih pet Pythonovih manifesta/pregledanih ciljeva razrješavanja | Okruženje kalkulatora, napredni requirements, ograničeni requirements studije slučaja i oba točno zamrznuta laboratorijska okruženja. Pip, koji je u alatima isprva bio zastario, nadograđen je u izoliranom okruženju te je provedena ponovna revizija. Riječ je o novim razrješenjima ili provjerama točnih okruženja, kako je navedeno, a ne o skeniranju svih povijesnih datoteka zaključavanja. |
| Izvorno skeniranje NuGeta | **NEPROVJERENO** | `dotnet list package --vulnerable --include-transitive` zahtijeva SDK koji nedostaje. |
| OWASP dependency-check | **NEPROVJERENO** | Java/Alati za Maven nisu dostupni. |
| `cargo audit` | **NEPROVJERENO** | Rust/Alati za Cargo nisu dostupni. Četiri Rustova upozorenja i dalje su dokumentirana. |
| `govulncheck` | Nije primjenjivo | Nisu otkriveni Go manifesti. |
| Gitleaks 8.30.1 | Tri redigirana kandidata iz radnog stabla | Interna trijaža utvrdila je jednu zamjenu u ljusci koja nije tajna te dva istekla JWT-a iz dokumentacije. Valjanost potpisa i trenutačno prihvaćanje tih tokena ostaju neprovjereni; nijedan nije potvrđen kao aktivna vjerodajnica. Generirani prijevodi, ovisnosti i međuizgradnje isključeni su. Povijest Gita nije skenirana. |

Dovršenim dodatnim skeniranjima nije potvrđeno nijedno novo upozorenje aplikacije
izvan aktivnog registra. Nepotpuna izvorna skeniranja znače da ovo nije
dokaz da je GitHub pronašao sve probleme. Ako je kandidat stvarna vjerodajnica, smatrajte
je kompromitiranom: vlasnik je mora odmah promijeniti i odlučiti o prepisivanju
povijesti. Nemojte kopirati vrijednosti tokena u probleme, PR-ove ni ovo izvješće.

### Sigurnosne postavke repozitorija

Postavke su samo pregledane; nijedna nije promijenjena.

| Postavka | Zapažanje | Preporučena radnja |
|---|---|---|
| Upozorenja Dependabota | Radi pristup za čitanje 185 aktivnih upozorenja; krajnja točka postavki HTTP 404 | Administrator treba potvrditi postavke i dopustiti ponovni izračun nakon spajanja promjena. |
| Sigurnosna ažuriranja | **NEPROVJERENO: HTTP 404** | Potrebna je administratorska provjera; izostanak otvorenih PR-ova Dependabota ne dokazuje da su ažuriranja onemogućena. |
| Ažuriranja verzija | Nije praćena nijedna `.github/dependabot.yml` ni `.yaml` pronađena | Nakon pregleda održavatelja dodajte pokrivenost za svaki direktorij manifesta i ekosustav. |
| Zadano postavljanje CodeQL-a/jezici | **NEPROVJERENO: HTTP 403**, potrebna je administratorska autorizacija; nije pronađen praćeni tijek rada CodeQL-a | Potvrdite stvarnu konfiguraciju i pokrivenost prisutnih jezika. |
| Skeniranje tajni/zaštita pri slanju | **NEPROVJERENO**: krajnja točka upozorenja vraća 404, sigurnosne postavke repozitorija nisu u odgovoru | Administrator mora utvrditi jesu li značajke onemogućene ili je pristup nedostatan. |
| Privatno prijavljivanje ranjivosti | API je izričito vratio `enabled: false` | Potvrdite pravila s održavateljima; MSRC je dokumentirani kanal za prijavu. Nemojte bez odobrenja omogućiti konkurentski kanal za prijavu. |

## Problemi s dokumentacijom

Provjera poveznica raščlanila je **158 engleskih Markdown datoteka**, i pronašla **599 lokalnih
pojavnosti poveznica** te **601 jedinstveno vanjsko odredište** prije novog izvješća.
Pronađeno je 583 postojeće lokalne putanje i 16 pojavnosti nepostojećih putanja. Vanjski
rezultati: 530 dostupnih, 34 HTTP 404/i 410 kandidata potvrđenih GET-om,
27 neprovjerenih HTTP odgovora, 9 mrežnih pogrešaka i 1 preskočen primjer/lokalnog URL-a.
Odgovor 404 koji zahtijeva autentikaciju ili ovisi o kontekstu ne mora značiti da je resurs uklonjen.

<!-- audit:links -->

| Izvor | Odredište | Nalaz |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Nepostojeća putanja (4 pojavnosti) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Nepostojeća putanja (2 pojavnosti) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Nepostojeća putanja (2 pojavnosti) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Nepostojeća putanja (4 pojavnosti) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Nepostojeća putanja (2 pojavnosti) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Nepostojeća putanja (2 pojavnosti) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET vraća 404; zamjena NEPROVJERENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET vraća 404; zamjena NEPROVJERENA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET vraća 404; zamjena NEPROVJERENA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET vraća 404; zamjena NEPROVJERENA |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET vraća 404; zamjena NEPROVJERENA |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET vraća 404; zamjena NEPROVJERENA |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET vraća 404; zamjena NEPROVJERENA |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; zamjena NIJE PROVJERENA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; zamjena NIJE PROVJERENA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; zamjena NIJE PROVJERENA |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; zamjena NIJE PROVJERENA |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; zamjena NIJE PROVJERENA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; zamjena NIJE PROVJERENA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; zamjena NIJE PROVJERENA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; zamjena NIJE PROVJERENA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; zamjena NIJE PROVJERENA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; zamjena NIJE PROVJERENA |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; zamjena NIJE PROVJERENA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; zamjena NIJE PROVJERENA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; zamjena NIJE PROVJERENA |

<!-- /audit:links -->

Poveznice u sirovom HTML-u, sidra naslova, dinamički generirani URL-ovi i URL-ovi unutar
primjera omeđenih trostrukim obrnutim apostrofima nisu iscrpno provjereni. Ograničeni dokazi zadržavaju
sva mapiranja URL-ova/izvora. Nijedan zamjenski URL nije nagađan samo radi utišavanja
provjere.

Korijenski README i vodič za učenje sada upućuju na ovu reviziju i razlikuju naslijeđene
primjere od trenutačne dostupnosti SDK-ova. Dnevnik promjena bilježi te ispravke.
Datoteke README dvaju kalkulatora dokumentiraju njihov stvarni naslijeđeni protokol, testiranje i zahtjeve za
stderr. Ostali isječci i cjelovita tablica kurikuluma nisu
iscrpno usklađeni sa svakom promijenjenom ovisnošću.

PR #1279 podiže minimalne zahtjeve za TypeScript u README datotekama prvog poslužitelja, klijenta i LLM klijenta
na Node.js 20, u skladu sa zaključanim Hono adapterom, umjesto da obećava
kompatibilnost s Node.js 18. Svi zaključani rasponi verzija Node.js u tim projektima
prihvaćaju 20.0.0; ovo je provjera metapodataka, a ne izvođenje na Node.js 20.

## Prioritetne mjere za otklanjanje problema

| Prioritet | Radnja | Odgovorni modul/uloga | Opseg posla |
|---|---|---|---|
| Kritično | Pregledati i spojiti tri PR-a ograničenog opsega, a zatim ponovno provjeriti upozorenja; ne pretpostavljati da će se automatski zatvoriti | Održavatelji modula 02, 03 i 10 | M |
| Kritično | Riješiti preostale skupine savjetodavnih upozorenja i provjeriti svaki pogođeni put; zapreke su navedene u ograničenom registru | Održavatelji modula 03, 04 i 10 te Rust primjera | L |
| Visoko | Privatno provjeriti moguće tajne i upozorenja nedostupna u skeniranju tajni; rotirati ih samo ako se utvrdi da su vjerodajnice stvarne | Vlasnik sigurnosti repozitorija, vlasnici vjerodajnica | M |
| Visoko | Dovršiti temeljni pregled sigurnosti izvornog koda, skeniranja izvornih ekosustava, HTTP provjere, provjere oblaka/i baza podataka te čiste instalacije koje provjeravaju samo README datoteke | Svi vlasnici primjera | L |
| Visoko | Migrirati naslijeđene primjere SDK-ova uz regresijske testove na razini protokola; zadržati izričite oznake naslijeđenih primjera dok se ne provjere | Moduli 03, 04, 09 i 10 | L |
| Srednje | Zamijeniti neuspješne testove-privremena rješenja i dodati nedostajuće testove osnovne funkcionalnosti; prikupiti dokaze o izvođenju za svaki primjer | Modul 03 i preostale praktične vježbe | L |
| Srednje | Uskladiti tri zastarjela upozorenja s grafovima ovisnosti zadane grane prije bilo kakvog opravdanog odbacivanja | Administrator sigurnosti repozitorija | S |
| Srednje | Potvrditi sigurnosne postavke i dodati pokrivenost ažuriranja verzija uz pregled održavatelja | Administratori repozitorija | M |
| Nisko | Popraviti potvrđene lokalne poveznice i provjeriti zamjene za vanjske poveznice koje vraćaju 404 | Moduli od 02 do 12 i navigacija korijenskog repozitorija | M |
| Nisko | Ponovno generirati prijevode nakon spajanja odobrenih izmjena izvornog teksta na engleskom | Vlasnici automatizacije prijevoda | S |

## Odluke koje trebaju donijeti ljudi

- Dodijeliti odgovorne vlasnike neriješenim skupinama upozorenja i nedovršenom izvođenju
  primjera; uloge vlasnika u ovom izvješću nisu dodijeljene imenovanim osobama.
- Odlučiti hoće li se zadržati naslijeđene lekcije ili financirati potpuno provjerene migracije SDK-ova.
- Vratiti pristup nedostupnim zakrpama opremljenim artefaktima ili odabrati podržane
  zamjene nakon pregleda kompatibilnosti. Ne zaobilaziti provjere certifikata.
- Odlučivati o odbacivanju upozorenja tek nakon pregleda ograničenih dokaza o primjenjivosti
  — ovdje nije provedeno nijedno odbacivanje.
- Ako je neka moguća tajna stvarna, rotirati je i odlučiti treba li prepisati
  povijest. Nije pokušana rotacija vjerodajnica ni destruktivna izmjena povijesti.
- Zatražiti od administratora da provjeri nedostupne postavke skenera i odluči je li
  onemogućeno privatno izvješćivanje namjerno u skladu s pravilima MSRC-a.
- Osigurati odobrena testna okruženja za oblak/i baze podataka te vjerodajnice putem
  sigurnih kanala za preostale provjere uživo.

## Dokazi i zaključak

Revizijska sesija čuva vremenski označene izvoze upozorenja prije/i nakon, pogreške API-ja,
službene metapodatke izdanja, JSON inventara i zaključanih verzija, zapise naredbi npm,
`pip-audit` izlaze, točne rezultate provjera zahtjeva i stdio, rezultate provjera poveznica te
redigirano izvješće Gitleaks. Ograničeni popratni dokument upućuje na te artefakte
bez predaje vjerodajnica ili sirovih autentificiranih sigurnosnih zapisa.

**Usklađenost s najnovijom MCP specifikacijom: djelomična. Ispravnost svih primjera:
nije utvrđena. Sigurnost: nije utvrđena.** Polazno stanje je aktualno, a
uočeni nedostaci u poučavanju i kalkulatorima ispravljeni su, no osam uočenih
poslužitelja i dalje koristi naslijeđeni protokol, a znatan dio pokrivenosti izvršavanja i/sigurnosti
nije provjeren. Posljednja provjera uživo i dalje pokazuje **185 otvorenih upozorenja Dependabota:
21 kritično, 45 visokih, 97 srednjih i 22 niska**. Tri PR-a sada lokalno premještaju 149 izvornih
instanci upozorenja izvan prijavljenih raspona; tri druga upozorenja uživo već su bila riješena u revidiranoj grani main, a 33 i dalje su pogođena ili nisu otklonjena
lokalno. Broj upozorenja skeniranja tajni nije poznat, a ne iznosi nula.
Broj upozorenja skeniranja tajni nije poznat, a ne iznosi nula.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->