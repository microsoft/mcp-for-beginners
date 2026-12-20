<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Izvješće o otklanjanju nedostataka u kurikulumu MCP-a

## Zaključak i opseg

**Status osvježen 3. prosinca 2026. u odnosu na `main` u
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Migracijski PR-ovi opisani u nastavku
(#1277 do #1302) i PR-ovi za put korisnika početnika (#1318 do #1332) jesu
spojeni u `main`; u trenutku provjere statusa nije bilo otvorenih drugih PR-ova. Primjeri prve strane ciljaju MCP
primjeri MCP-a ciljaju `2026-07-28`, uz izvorne dokaze o izvođenju izvan mreže za
niže navedene opsege. Ovo **nije sigurnosno odobrenje ni potvrda za svaki
SDK, implementaciju, vanjsku integraciju ili isječak dokumentacije**.

Izvorna revizija započela je pri `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Kombinirana revizija validacije izvora jest
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dokazi po modulima u nastavku
zabilježeni su u odnosu na te revizije prije spajanja i **povijesni su**; trenutačni
dokazi na hostingu nalaze se u [CI-ju, pokrivenosti ažuriranja i
reprodukciji](#ci-update-coverage-and-reproduction). Ovo izvješće zamjenjuje
tvrdnje o statusu migracije u datiranoj [povijesnoj reviziji](AUDIT_REPORT.md); ono
ne prepravlja izvorne rezultate te revizije.

Moduli **00 do 12** su obuhvaćeni. Generirani `translations/` i
`translated_images/` nisu uređivani niti su ubrojeni kao programi prve strane.
Neobrađeni autentificirani sigurnosni izvozi, potpuni registar upozorenja, sigurnosni dokazi izvora
i detaljni zapisnici naredbi ostaju u ograničenim artefaktima sesije, a ne u ovom
javnom repozitoriju.

## Službena referentna osnova

Službena izdanja/izvori specifikacija provjereni su 2. i 3. prosinca 2026. Potpuna povijest izdanja specifikacije
nije sadržavala noviju stabilnu reviziju ni noviji RC. Stariji
nije konačna revizija. `2026-07-28-RC` nije konačna revizija.

| Komponenta                            | Uočena ciljna verzija                                          | Službeni dokazi                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, konačno                                      | [Specifikacija][spec], [izdanje][spec-release], [zapis promjena][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Izdanje][python-release]                                                                  |
| TypeScript SDK                       | Modularni klijent/poslužitelj/jezgra `2.4.0`; Node adapter `2.1.2` | [Izdanje][typescript-release]                                                              |
| Zastarjeli monolitni TypeScript paket | `@modelcontextprotocol/sdk` izdanje `1.32.2`             | [Izdanje][legacy-typescript-release]; nije monolitni SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Izdanje][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Izdanje][rust-release]                                                                    |
| Go                                   | Nije primjenjivo                                           | Nema praćenog izvornog koda za Go ni `go.mod` u opsegu                                                  |
| MCP Inspector                        | Službeno izvorno izdanje `2.17.0`                         | [Izdanje][inspector-release]; izvođenje izvornog koda, a ne uspješna instalacija npm artefakta |
| Sigurnost / autorizacija             | Revizija `2026-07-28`                                    | [Sigurnosne smjernice][security-spec], [autorizacija][authorization-spec]                    |

Testirani alati bili su Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
okruženje za izvođenje `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`i Rust `1.100.1`.
To su **testirane verzije**, a ne dokaz da funkcionira svaka deklarirana minimalna verzija okruženja za izvođenje
Alati i okruženja bili su izolirani; nisu mijenjani globalna okruženja za izvođenje, vjerodajnice,
sigurnosne postavke ni provjera certifikata.

## Povijesni snimak sigurnosnih upozorenja i lokalna primjenjivost

> **Povijesni snimak, a ne trenutačno stanje upozorenja.** Sve u ovom odjeljku
> prikupljeno je 3. prosinca 2026., otprilike od 02:00 do 02:32 UTC, prije spajanja
> migracijskih PR-ova. Za potrebe ovog izvješća nije ponovno provjereno trenutačno stanje upozorenja
> i ovdje se ne iznosi tvrdnja o njemu. Spojene promjene ne dokazuju da je neko
> upozorenje GitHuba zatvoreno. Ovlašteni održavatelj treba pregledati karticu Security
> i ponovno pokrenuti paginirane upite (vidi [preostale radnje
> operatera](#documentation-and-remaining-operator-work)).

Konačno paginirano prikupljanje API podataka na dan **3. prosinca 2026., približno u 02:00
UTC**, u početku je vratilo istih **185 ID-jeva zapisa** kao izvorno
prikupljanje. Prikupljene su sve stranice. Važno je da je krajnja točka, upitana uz
`state=open` obuhvatila **jedan zapis koji je već bio označen kao ispravljen 23. listopada**. Neovisni
ponovljeni upit potvrdio je ovo odstupanje. Brojanjem stvarnih stanja zapisa utvrđeno je
da je bilo **184 otvorenih upozorenja**, a ne 185. Povijesni izvoz zadržan je
bez tihog uklanjanja ispravljenog zapisa. Konačni upit u **02:32 UTC**
vratio je **182 otvorena zapisa uz taj već ispravljeni zapis**. Izravna pojedinačna
očitavanja API-ja potvrdila su da su druga dva zastarjela kritična zapisa iz referentne osnove postala ispravljena
u 02:28 UTC. Nijedno zatvaranje ne pripisuje se migracijskim PR-ovima, koji još nisu bili
spojeni u tom trenutku.

| Ozbiljnost  | Ranije otvorenih | Konačno otvorenih | Lokalno izvan izvornog raspona | Tijekom revizije zastarjelo u referentnoj osnovi i ispravljeno | Još uvijek unutar izvornog raspona, lokalno |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritično  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Visoko      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Srednje    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Nisko       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Ukupno** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

To su **brojevi instanci upozorenja**, a ne jedinstvena upozorenja ni dokazani putovi iskorištavanja
Usklađivanjem je za svako upozorenje uspoređen navedeni raspon s izvornim
i integracijskim datotekama zaključavanja u predanoj verziji:

- **75** instance imaju zadržane pakete izvan izvornih raspona.
- **98** instance imaju pakete kojih nema u ponovno generiranim stablima ovisnosti.
- **9** instance se odnose na uklonjene zastarjele manifestne datoteke objedinjenih ovisnosti.
- **2 početno otvorena zapisa** već su bila razriješena u referentnoj osnovi te ih je GitHub
  tijekom snimanja stanja označio kao ispravljena.
- **1 dodatni ispravljeni zapis** također je već bio razriješen u referentnoj osnovi.

Odsutnost nije rezultat testa: dokazi za zamjenske programe navedeni su
zasebno. Lokalna usporedba raspona nije novo skeniranje svih upozorenja, njihovo
odbacivanje ni zatvaranje na GitHubu. Brojevi prikazani u obavijestima o slanju podudarali su se s odgovarajućim
stvarnim otvorenim stanjima, a ne s nefiltriranim brojem vraćenih redaka.

| Izvor ili postavka                  | Uočeni rezultat ((snimak))                   | Preostala radnja                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Otvorena upozorenja Dependabota / odbačeno        | `182` / `0`; vraćen je još jedan ispravljeni zapis | Ponovno pokrenuti paginirani upit i sada pregledati stanja nakon spajanja PR-ova                  |
| Otvorena upozorenja skeniranja koda          | `0`                                          | Iz praznog popisa ne zaključivati da je konfiguracija skenera potpuna                            |
| Savjetodavna upozorenja repozitorija              | `0`                                          | Nije dokaz da nema neotkrivenih nedostataka                                               |
| Upozorenja skeniranja tajni             | **NIJE PROVJERENO**, HTTP `404`                   | Administrator mora razlikovati nedostupan pristup od onemogućenog skeniranja                  |
| Otvoreni PR-ovi koje je izradio Dependabot       | `0`                                          | PR-ovi za otklanjanje nedostataka pripremljeni su ručno, a ne kao PR-ovi bota                                   |
| Konfiguracija zadanih postavki CodeQLa | **NIJE PROVJERENO**, HTTP `403`                   | Administrator mora pregledati efektivne postavke                                             |
| Sigurnosna ažuriranja / postavke upozorenja | **NIJE PROVJERENO**, HTTP `404`                   | Postavke nisu mijenjane                                                                  |
| Privatno prijavljivanje                  | API je vratio `enabled: false`                | Slijedite [SECURITY.md](SECURITY.md) i MSRC; nemojte bez odobrenja omogućiti alternativu |

Privatni **registar upozorenja s 185 redaka** zadržava svih 182 zapisa koja su bila otvorena u trenutku
snimanja te tri zapisa koji su bili zastarjeli u referentnoj osnovi i ispravljeni. Sadrži izvorni/ID,
GHSA,/CVE, CVSS, paket/ekosustav, manifest i retke referentne osnove, uzorak, zahvaćeni
raspon, prvu zakrpanu verziju, odnos ovisnosti, status PR-a bota, starost u UTC-u,
referentnu osnovu,/trenutačne verzije, stanje na GitHubu, grupu ispravka i dispoziciju. Podaci koji nedostaju iz API-ja izričito su označeni kao
NIJE PROVJERENO **NIJE PROVJERENO**. Tri zapisa koja su bila zastarjela u referentnoj osnovi ne pripisuju se
ovim promjenama niti su odbačena. Ovom se radu ne pripisuje nijedno trenutačno zatvaranje.
ovom se radu ne pripisuje.

### Grupe otklanjanja nedostataka u ovisnostima

Svih osam PR-ova u nastavku spojeno je u `main` 3. prosinca 2026.

| Opseg                     | Novootklonjene izvorne instance | Sigurnosni PR     | Trenutačna migracija |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, uključujući Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Potpuna migracija modula 04 (#1301) zamjenjuje minimalno ažuriranje zastarjele ovisnosti
ažuriranje (#1282); spojena su oba PR-a. Brojevi instanci predstavljaju usklađivanje s izvornim rasponima
zabilježeno u gornjem snimku i nisu trenutačan broj upozorenja.

## Pratitelj migracije i izvornog izvršavanja

Svi PR-ovi u ovoj tablici spojeni su u `main` (3. prosinca 2026.). Lokalni
dokazi zabilježeni su za izvorni kod svakog PR-a prije spajanja, a ne za `main`; kasniji
izvedba na hostingu dana `main` opisana je u odjeljku [CI-ju, pokrivenosti ažuriranja i
reprodukciji](#ci-update-coverage-and-reproduction). **USPJEH** znači da je navedena
lokalna provjera prošla na zabilježenom izvornom kodu. Lažni objekti pružatelja provjeravaju integraciju SDK-a
bez dokazivanja pristupa stvarnom pružatelju. Zajednički skupovi testova i preklapajuće
izvorne/provjere Inspectora ne smiju se zbrajati kao neovisni brojevi aplikacija.
brojevi.

| Modul | Radnja i dokaz                                                                                                                                                                                                                   | Spojeni PR       | Izričito ograničenje                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Ispravljen host/klijent/uloge modela, otkrivanje, MRTR, federacija i tvrdnje o kontroli podataka; prolaze četiri lokalne provjere referenci i ograničeni Markdown lint                                                                                           | [#1293][pr1293] | Tri dijagrama pregledana su u izvornom obliku, nisu renderirana                                                                                  |
| 01     | Zamijenjeni su izmišljeni/zastarjeli API-ji za četiri jezika; C#/kompilacija Jave, Python/učitavanje JS-a/prolaz provjere sintakse; 36 ograničenih razmjena preko stvarne žice; završne provjere JSON sheme                                                                                | [#1302][pr1302] | Umetnuti primjeri testirani su zasebno; potpuna sukladnost s izvornim standardom nije potvrđena                                                    |
| 02     | Aktualna sigurnost OAutha/i zaštićeni uzorak službenog SDK-a; čista npm instalacija/izrada, 21 test, zaseban zaštićeni popis Inspectora/dva poziva                                                                                      | [#1284][pr1284] | Preglednik/pružatelj/CIMD/integracija s oblakom i završno osvježavanje savjetodavnih upozorenja ostaju neprovjereni                                          |
| 03     | Obnovljeno je svih 14 npm korijena; 13 izgradnji i sintaksa JS-a, šest usmjerenih skupova testova i 14 središnjih provjera protokola; sedam izgradnji za .NET/zajednički test dima; šest Java korijena/19 testova; šest izvornih grupa za Rust; 46 Python provjera                              | [#1289][pr1289] | Došlo je do jednog isteka vremena pri pokretanju podređenog procesa u Pythonu; ponovljeno je potpuno izvođenje bez promjena i prošlo je; aktivni modeli/identitet/uređivač/implementacija neprovjerena |
| 04     | JS/četiri stvarna protokolarna testa za TS; Python/pet testova paginacije i oba dokumentirana klijenta; samostalni .NET i HTTP test dima kojim upravlja Aspire; tri Java testa i čista provjera; osam operacija Inspectora                                | [#1301][pr1301] | Podaci o dovršetku izričito su simulirani; implementacija u oblaku i završno osvježavanje npm-audit nisu provjereni                              |
| 05     | Zastarjeli pomoćni kanali zamijenjeni su izričitim aktualnim tijekovima, pozivima kojima upravlja pružatelj i izvršnim primjerima; 31 Python provjera, četiri Java testa, izvanmrežne provjere bilježnice i pet operacija Inspectora                                      | [#1285][pr1285] | Aktivni Azure/Foundry/pretraživanje/posrednici/kvaliteta i NVD skeniranje nisu provjereni                                                             |
| 06     | Izmišljeni API-ji standardne biblioteke za/doprinos zamijenjeni su ograničenim stvarnim CSV poslužiteljem; šest testova, dokumentirani klijent i popis Inspectora/prolaz poziva filtriranja                                                                                   | [#1296][pr1296] | Nema pristupa URL-u ni/datoteci; objavljivanje i druge platforme nisu provjereni                                                                 |
| 07     | Zamijenjeni nepodržani API-ji/statistike/tvrdnji o usklađenosti s tri sintetička scenarija utemeljena na izvornom kodu; devet testova, popis klijenata i Inspektora/prolaz poziva uz gubitak decimalne preciznosti                                                                  | [#1298][pr1298] | Nema kliničke valjanosti ni veze sa živim EHR-om/financijski/zahtjev pružatelja usluga; podrška vanjskog poslužitelja za revizije nije provjerena                          |
| 08     | Nepotpuni pseudokod zamijenjen je aktualnim dohvatom dokumenata i tijekovima rada klijenta; sedam novih testova, šest zadržanih testova SQLite sidecara i popis Inspektora/prolaz poziva za dohvat                                                               | [#1297][pr1297] | Sidecar je običan pomoćni program za Python, a ne MCP krajnja točka                                                                     |
| 09     | Uklonjena je Chainlit/Semantic Kernel `mcp<2` blokator; zadani lokalni stdio/HTTP i CLI za izradu ograničenih planova učenja; prošlo je 11 provjera unittest, kompilacija i dokumentirane naredbe                                                           | [#1286][pr1286] | Javna krajnja točka Learn odbila je moderno otkrivanje; neobavezna izričita naslijeđena interoperabilnost odvojena je                        |
| 10     | Objedinjeni su aktualni laboratoriji SDK-a i uklonjena zastarjela uključena stabla Inspektora; 17 testova u okruženjima pip sa zaključanim hashovima i uv okruženjima sa zamrznutim ovisnostima; stvarni slušatelji, Chromium, privremeni Git i zabilježeno pokretanje uređivača; dokaz za CLI i stvarno grafičko sučelje Inspektora | [#1290][pr1290] | Izvođenje uživo, autentificirani Toolkit/UI Copilota, vanjsko kloniranje i stvarno grafičko sučelje uređivača nisu provjereni                             |
| 11     | Dodana je jedna kanonska baza podataka/RAG aplikacija za 13 lekcija; prolazi 39 testova, preskočen je jedan test sa živom bazom podataka; regresijski test stvarnog otkrivanja i provjere alata Inspektora                                                                                 | [#1283][pr1283] | Živi PostgreSQL/RLS, identitet, ugrađivanja, implementacija i opterećenje nisu provjereni                                                     |
| 12     | Ispravljeno je postavljanje alata i kompatibilnost/sigurnosne granice; lokalna i vanjska odredišta prolaze; prolaze postojeći kalkulator i sirove moderne provjere                                                                                   | [#1288][pr1288] | UI aktualne aplikacije/OAuth/koraci za oblak nisu izvedeni                                                                                 |

Ograničeni aktualni inventar dopunjuje izvornih 77 kandidatskih korijenskih direktorija
novim zajedničkim testnim skupovima i zamjenskim primjerima. Bilježi
deklarirane ovisnosti odvojeno od testiranih okruženja izvođenja i opaženog ponašanja
protokola. Dokumentacijske lekcije, zbirni korijenski direktoriji, bilježnice, pomoćni programi, klijenti i
uklonjeni paketi za pokretanje ne navode se kao zasebno pokrenuti poslužitelji.
Zadržane su aktualne deklaracije SDK-a i zaključne datoteke radi ponovljivosti u odnosu na
zabilježene izvorne dokaze, a ne kao trajna jamstva kompatibilnosti. Staro
zadano ograničenje Modula 09 `mcp<2` uklonjeno je. Nijedna zadržana deklaracija
ne sprječava ispravak izvornih raspona upozorenja; taj zaključak ne zamjenjuje
blokirana nova skeniranja savjetodavnih upozorenja. Privatni inventar odluka o prikvačivanju
razlikuje stvarne deklaracije SDK-a od rezultata širokih pretraga naziva projekata ili
svojstava.

## Promjene protokola i sigurnosnih smjernica

| Zahtjev             | Implementirano ili provjereno                                                                                                             | Ograničenje                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Bezstanjiva jezgra          | Stvarno otkrivanje; zahtjev `_meta`, identitet poslužitelja, potpuni rezultati; bez naslijeđenog rukovanja/zaglavlje sesije u testiranim modernim putovima        | Nije iscrpan skup testova sukladnosti uzvodnog SDK-a                                                            |
| Prijenos               | Izvorni klijenti za stdio i Streamable HTTP/poslužitelji; moderno usmjeravanje HTTP-a/provjere rezultata                                                  | Produkcijski proxy, preglednik, implementacija i pravila izvora zahtijevaju provjeru specifičnu za okruženje              |
| MRTR                    | Stvarno razrješavanje ulaza pod kontrolom klijenta/integracija s pružateljem, tipizirani odgovori i zaštićeno stanje u primjenjivim primjerima                 | Integritet nije jednokratan utrošak niti idempotentnost učinka; točna ovlaštena ponovna reprodukcija može ponoviti učinak |
| Dokazi o otkrivanju      | Python klijenti izričito šalju zahtjev za otkrivanje, provjeravaju `DiscoverResult`, a zatim ga usvajaju                                                   | Samo prisilni način rada `discover()` može vratiti sintetičke predmemorirane podatke i nije dokaz razmjene preko protokola                       |
| Ponašanje/predmemorije rezultata   | Sirove provjere obuhvaćaju `resultType`, polja predmemorije, identitet poslužitelja, determinističko navođenje i nevaljane/nedostajuće ulaze u imenovanim testnim skupovima       | Normalizacija Inspektora nije dokaz za svako sirovo polje                                                 |
| Straničenje              | Nepromjenjivi katalog od 12 resursa, stranice od četiri stavke, provjera pokazivača, čitljivi unosi i zastarjeli/pogreške nevaljanog pokazivača                  | Nema tvrdnje o semantici produkcijskih snimki s više zapisivača                                                      |
| Zastarjele značajke     | Uzorkovanje/Korijeni/Razlikovanje zapisivanja, aktualne zamjene, pretplate uz uključivanje/označavanje napretka i proširenja Tasks                | Nema tvrdnje da je svako neobavezno proširenje implementirano ili provjereno                                            |
| OAuth i autorizacija | Odgovornosti poslužitelja resursa nasuprot klijenta/pružatelja, publika/izdavatelj/provjere opsega, bez prosljeđivanja tokena, CIMD/PKCE/smjernice SSRF-a | Interaktivna integracija s izdavateljem i produkcijske kontrole za više korisnika nisu provjerene                              |
| Povjerenje i popratni učinci  | Autorizacija vezana uz pozivatelja, ograničeni ulazi, načelo najmanjih ovlasti, nepouzdan sadržaj alata i smjernice za usklađivanje                      | Nema opće tvrdnje da ručice, bilješke ili filtri sadržaja provode autorizaciju                         |

Pretraga zastarjelih obrazaca u praćenom izvornom kodu dala je **19** podudaranja, klasificirana
umjesto slijepog uklanjanja: četiri valjana poziva C stdio-builder, šest tvrdnji da# zaglavlja sesije ne postoje, jedna ugrađena tvrdnja o metodi uzorkovanja MRTR-a, jedna inicijalizacija
generatora ključeva RSA i sedam uporaba
uporaba/testova klase SDK-a `ClientSession`
Oni ne dokazuju naslijeđeno ponašanje protokola. Povijesne usporedbe,
izričiti vanjski načini kompatibilnosti, aliasi CLI-ja i objašnjenja zastarjelih značajki
namjerno su tako označeni.

Usmjereni neovisni statički pregled promijenjenih produkcijskih granica povjerenja
prijavio je **da u pregledanom opsegu nema novih ranjivosti izvornog koda s visokom razinom pouzdanosti
Pregled nije bio procjena cijele osnovne linije, izvođenja, ovisnosti, implementacije ni formalne**. sigurnosti. Ograničeni dokazi zadržavaju ograničenja rubnih slučajeva SDK-a; nijedan
osjetljiv nalaz nije objavljen kao javno sigurnosno upozorenje.
Dokazi skenera i nedostaci

## Provjera

| Aktualni dokazi                           | Ograničenje                                                                                                              | Izvorni rasponi upozorenja GitHuba                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Svih 185 izvornih ID-ova usklađeno je sa snimkom od 3. prosinca: 182 otvorena i tri zastarjela na početnoj osnovi te ispravljena; 182 su sada lokalno razriješena    | Povijesno stanje, a ne trenutačno stanje upozorenja; ne obuhvaća nova savjetodavna upozorenja niti se ovom radu pripisuje njihovo zatvaranje uživo       | npm auditi         |
| Prošlo je nekoliko ograničenih audita; više završnih osvježavanja vratilo je HTTP                      | ; sačuvane su izravne pogreške TLS krajnje točke `429`NIJE PROVJERENO            | **za neuspjele zahtjeve; raniji sigurnosni grafovi nisu rezultati audita moderne migracije** NuGet             |
| Dvanaest skeniranja projekata nije prijavilo poznate ranjivosti u provjerama vlasnika prevedenog koda                           | Nije dokaz potpune sigurnosti aplikacije                                           | Cargo                                                                        |
| Šest izvornih audita prošlo je nakon sanacije; zadržana su informativna upozorenja o održavanju                           | Podudaranja sa savjetodavnim upozorenjima i broj instanci upozorenja na GitHubu različite su mjere                                       | Java dependency-check                                     |
| Baza podataka NVD-a           | Pristup API-ju nije potpun/NIJE PROVJERENO                                                                                            | **nije čisto skeniranje**, Python                                                                             |
| Zadržani su raniji dokazi izvornog audita; nova prikvačena okruženja vraćaju ovisnosti i prolaze                          | Dosljednost ovisnosti nije skeniranje ranjivosti; raniji rezultati ne potvrđuju sigurnost svakog završnog okruženja `pip check`                                  | Neobavezna izrada izvornog koda Inspektora |
| Izričita nadjačavanja Modula 10: auditi korijena, weba i pokretača vratili su nulu; zasebno osvježavanje CLI podprojekta nije uspjelo | TLS `429`/Izvorno izdanje, objava npm-a, CLI, grafičko sučelje i audit cijelog stabla odvojene su tvrdnje | CodeQL                           |
| Provjere PR-a za Modul 03 prošle su pet jezičnih analiza;                          | pokretanje na [`main` prošlo je svih šest `5fea3b7`][main-codeql] dodaje Actions (Opažena pokretanja nisu dokaz konfiguracije cijelog repozitorija; postavke zadanog načina postavljanja)   | NIJE PROVJERENO **Tajne**       |
| Završno skeniranje redigiranog radnog stabla pronašlo je jedan nepromijenjen JWT laboratorija kojem je istekao rok; nema potvrđenih aktivnih vjerodajnica; API nije dostupan                         | Nije provjera valjanosti aktivnih vjerodajnica ni cjelovito skeniranje povijesti; nisu obavljena rotacija ni prepisivanje povijesti         | Provjere CLI-ja Inspektora koristile su službeni izvorni commit                      |

. Izvođenje verzije
`2069a1a4d8c777360621f4c90c04017012bd5fae`utvrđeno je iz tog izvora. Podudarnost objave npm-a ostala je nedostupna. `2.17.0` Modul 10 dokumentira uska, ponovljiva nadjačavanja neobaveznih alata i zaseban
dokaz za grafičko sučelje; ti rezultati ne potvrđuju netaknuto CLI stablo upotrijebljeno drugdje.
CI, pokrivenost ažuriranjima i ponavljanje
PR

## dodao je izvornu provjeru s filtriranjem putanja, otkrivanje manifesta,

[ovisnosti zajedničkih testnih skupova i pokrivenost Dependabota. Spojen je u #1281][pr1281] Aktualni dokazi s hostiranog izvođenja na
Na
`main`.

### commitu `main`

, koji obuhvaća sve `main` PR-ove migracije i početničkog vodiča: `5fea3b7f8d0919dd089a52c916daa0c89d44602c`Pokretanje provjere
Uzorak

- push događaj; [tijek rada][main-ci] (definicija [uspjela je: prošlo je 29 od 29 poslova
  prošlo](.github/workflows/samples-ci.yml)) **Oni obuhvaćaju posao odabira i
  28 jedinica izvornog izvođenja**. 6 Cargo, 8 Maven, 3 npm, 2 NuGet i 9 pip **. Nijedan nije preskočen.**
  (Pokretanje)CodeQL-a
- prošlo je svih [šest][main-codeql] poslova analize: Rust, **Actions, Python, JavaScript** TypeScript, Java
  Kotlin i C/. GitHub je prijavio/da je njegov događaj bio#; efektivna konfiguracija zadanog načina postavljanja ostaje
  NIJE PROVJERENO `dynamic`vidi
  **tablicu postavki** (Lokalno ponovno pokretanje na istom commitu prošlo je [regresije infrastrukture](#historical-security-alert-snapshot-and-local-applicability)).
- ranija snimka u nastavku zabilježila je 49 **50** . Cjelovito izvješće odabira ponovno je
  (otkrilo)unosa direktorija ekosustava
  koji obuhvaćaju **71** praćene datoteke manifesta i zaključavanja,/izvršne jedinice i **99** članove obuhvaćene
  zajedničkim testnim skupom. **28** Kasniji PR-ovi početničkog vodiča uglavnom su dokumentacijski, no četiri su **43** 1329 i
  također promijenila bilježnice, kod ili testove, a

PR
(#1323, #1325, #1332 promijenio je registar uzoraka. Te su promjene nastale nakon dokaznih podataka praćenja modula prije spajanja; uspješno hostirano pokretanje na #1332) obuhvaća ih.
To pokretanje ne dokazuje pristup pružatelju uživo, ponašanje grafičkih alata ni #pomoćnih tehnologija, privatnost datoteke tokena u sustavu Windows ni svaki ugrađeni
primjer iz dokumentacije. `main` Moduli 00, 01 i 12 nemaju hostiranu jedinicu izvođenja; njihovi dokazi potječu iz
ranijih lokalnih provjera i provjera ugrađenog koda zabilježenih iznad, a ne iz hostirane matrice.
Povijesni dokazi prije spajanja
Na ranijoj integriranoj snimci izvornog koda
izvorni kandidati audita zadržavaju izričite klasifikacije.
otkriveni unosi direktorija ekosustava obuhvaćaju

### praćene datoteke manifesta

i zaključavanja. (`a76d99d1…`):

- **77** izvorne jedinice izvođenja obuhvaćaju same sebe i
- **71** članove zajedničkog testnog skupa;/nijedan od tih 71 unosa nije prešutno izostavljen. **99** prošle su regresije infrastrukture, uključujući stvarnu pokrivenost YAML-a Dependabota,
  samostalnog klijenta,
- **28** straničenja, **43** usmjeravanja pomoćnog programa i praćenih putanja rješenja.
  Ponovno generirani statički inventar pronašao je
- **49** deklaracije ovisnosti i
  raščlanjene/Python datoteke. Sintaktičko raščlanjivanje nije izvođenje programa./Brojevi koriste različite, izričite nazivnike. Zajednički testni skup ne ponavlja se
  za svaki produkcijski projekt. Tijek rada ne izvršava sve ugrađene primjere Markdowna;
- zasebni dokazi iz četiri jezika Modula 01 ne smiju se **72** prikazivati kao pokrivenost hostirane matrice.
  Točni nizovi argumenata instalacije, **96** izrade

i testiranja za svaku jedinicu održavaju se u
registru uzoraka
i objašnjavaju u
dokumentaciji pokretača

. Nedostajuće naredbe, izlazni kodovi različiti od nule/i prazno otkrivanje testova uzrokuju neuspjeh, a ne preskakanje./Gornja naredba stvara lokalno izvješće o odabiru; nemojte predavati generirane zapisnike
[ni autentificirane izvoze. Prevođenje sintakse Pythona nije izrada paketa,](../../.github/samples.json) a uspješan birač ne znači da je uspješna matrica aplikacije.
[Pokretanje](.github/scripts/README.md)prve integracije
nije uspjelo zbog netočne putanje rješenja za Modul 04

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

ni nedostajućih manifesta Modula 08
i 10. Potonje su isporučile
njihove migracije. Drugo pokretanje potvrdilo je nedostatak putanje rješenja. Ispravljen je

u PR-u [1281, regresijskim testom koji pada prije ispravka. Drugo pokretanje][initial-ci] prošlo je ostalih 28 poslova, uključujući zamjene za Modul 08
i 10./Pokretanje
ispravljene kombinirane verzije izvornog koda
potvrdilo je reviziju prije spajanja #USPJEH, prošlo je 29 od 29 poslova
Obuhvaćali su otkrivanje/i posao infrastrukture te svih
28 izvornih jedinica izvođenja [Nijedan posao nije bio][final-ci] na čekanju, otkazan, neuspješan ni preskočen u trenutku očitanja konačnog rezultata. Dokumentirana
`a76d99d1…`: **preskakanja testnih slučajeva, poput slučaja sa živom bazom podataka, i dalje vrijede; uspješni poslovi ne**. dokazuju pokrivenost integracije uživo ni svaki ugrađeni primjer iz dokumentacije.
Povijest integracije **PR-ovi modula pripremljeni su kao izvorni nizovi i neovisni PR-ovi, a zatim spojeni**. u
3. prosinca 2026. Prethodni redoslijed pregleda zadržan je za
referencu:
Izvorni niz

### zatim

Izvorni niz
, zatim `main` Testni skup .NET-a Modula 04 koristi pomoćni program iz Modula 03.
Izvorni niz

- zatim **1287**: [#1278][pr1278] Preostali PR-ovi modula bili su neovisni. Povijesna ažuriranja dokumentacije u korijenskom direktoriju [#1284][pr1284].
- nalaze se u **1299**: [#1279][pr1279], [#1289][pr1289]; ovo izvješće i infrastruktura CI-ja nalaze se u [#1301][pr1301];
  Osnova niza
- red **1300**: [#1277][pr1277] zaštite glave reda provjerene su prije registracije, a točni [#1290][pr1290].
- uvjeti nakon toga provjereni su. Registracija niza nije
  sama po sebi spojila [#1280][pr1280]PR-ove, omogućila automatsko spajanje, odbacila upozorenja, ponovno temeljila grane drugih vlasnika ni promijenila
  [#1281][pr1281].

./././.
. **nije** sama po sebi spojila
PR-ove, omogućila automatsko spajanje, odbacila upozorenja, ponovno temeljila grane drugih vlasnika ni promijenila
postavkama. Naknadna spajanja zabilježena su u povijesti PR-ova.

## Dokumentacija i preostali posao operatera

Izvorna provjera potvrdila je da su nedostajuće lokalne reference i zastarjela odredišta
popravljeni ili uklonjeni putem PR-ova odgovarajućih modula. Zamjenske poveznice
provjerene su, a ne nagađane. Odredišta s ograničenim pristupom/i dalje su uvjetna
i izričito označena kao neprovjerena. Dokazi iz ograničene provjere lintom ne znače da je cijelo spremište čisto
: navedeni su zadržani nalazi oblikovanja, osobito dugi redci u modulima 01/02/04 i
neki napredni sadržaji, u pojedinačnim PR-ovima. Potpuna provjera poveznica u Markdownu prije spajanja razriješila je
818 lokalnih referenci **u** dokumentima **174
Od**. 449 vanjskih ciljeva **odgovorilo je uspješno; osam ih ostaje**, **441** neprovjereno zbog odbijenih
uvjetnih odgovora, vremenskih ograničenja mreže ili dviju/stranica GitHubove društvene navigacije koje anonimnim korisnicima vraćaju HTTP 404. Sidra, sirovi HTML,
URL-ovi tijekom izvođenja i ponašanje sučelja za prijavljene korisnike nisu certificirani. Zasebna lokalna provjera
engleskih dokumenata pri ovom osvježavanju
izvan (i `translations/` pronašla je
`translated_images/`) 1.520 lokalnih referenci na datoteke **u** 175 dokumenata **i nijedan stvarno nedostajući cilj; jedina označena stavka lažno je pozitivno podudaranje s blokom koda**
u
. Upotrijebljena je drukčija `03-GettingStarted/10-advanced/README.md`metoda brojanja od one korištene za gore navedene povijesne brojke, pa te dvije skupine nisu
usporedive, a vanjske poveznice nisu ponovno provjerene te i dalje imaju status
NEPROVJERENO **za spojeno stanje.**
Svaki izmijenjeni izvorni Markdown na engleskom nakon pregleda treba ponovno prevesti. Svaki

PR modula i početničkog puta navodi točne putanje izvora; ograničeni
završni
sadrži objedinjeni popis za migracijske PR-ove. Ovo `retranslation-paths.json` osvježavanje mijenja i
Nemojte ručno uređivati generirane prijevode. Na `README.md`, `changelog.md` urezu `REMEDIATION_REPORT.md`.
, nijedan urez nije dotaknuo `main` od 2. prosinca 2026., pa prevedene kopije zaostaju za `5fea3b7`spojenim promjenama na engleskom. Samo se
prati u sklopu `translations/` ; tijek rada za prevođenje koji upućuje na
nije prisutan u ovoj kopiji. Održavatelji moraju potvrditi održavani `samples-ci.yml` postupak Co-op Translatora, a ne pretpostaviti da je ponovno generiranje provedeno.
`.github/workflows/`Preostale radnje zahtijevaju ovlaštenog održavatelja ili odobreno okruženje: `AGENTS.md` Sada kada su PR-ovi spojeni, ponovno pokrenite sve paginirane izvoze upozorenja i nova izvorna skeniranja sigurnosnih savjetodavnih izvora
te ih usporedite s gornjom povijesnom snimkom.
Nemojte smatrati da su spojeni zakrpe zatvorile upozorenja. Uskladite tri

zastarjela zapisa iz osnovnog skupa prije bilo kakvog zatvaranja.

1. Potvrdite skeniranje tajni, zaštitu pri slanju, postavke sigurnosnih ažuriranja i
   stvarni opseg pokrivenosti CodeQL-om. Za osjetljivo prijavljivanje slijedite MSRC.
   Dovršite provjere uživo za izdavatelja
   PKCE
2. CIMD, bazu podataka
   RLS, model, oblak
3. proxy, korisničko sučelje i/implementaciju koristeći odobrene resurse i vjerodajnice. Nemojte smatrati lažne implementacije/ili povratne petlje lokalnog računala zamjenom za te integracije./Ispitajte ograničenja uzvodnih SDK-ova i blokirane dokaze skenera te provjerite/cjelovit paket testova sukladnosti prije iznošenja tvrdnje o potpunoj sukladnosti.
   Ponovno generirajte prijevode održavanim postupkom i potvrdite da je postupak
   pokrenut jer spojene promjene na engleskom još nisu obuhvaćene prijevodima.
4. Zaključno
   promjene migracije i početničkog puta spojene su u
5. . U
   , provjera hostiranog uzorka prošla je u

**29 od 29 poslova:** i CodeQL-u
`main`svih šest analiza `5fea3b7`prošlo je uspješno, primjeri za podučavanje koje održava projekt imaju aktualne (zamjene koje rade izvan mreže, a preostale su praznine zabilježene. Trenutačno) stanje kartice Security nije ponovno provjereno za ovo izvješće: 182 otvorena upozorenja
(iz povijesne snimke prethode spajanjima i ne predstavljaju trenutačan broj.) Potpuna certifikacija implementacije, skenera i protokola
nije utvrđena.
nije utvrđena
nije utvrđena
nije utvrđena **nije utvrđena**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->