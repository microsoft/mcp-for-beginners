# Dnevnik promjena: nastavni program MCP-a za početnike

Ovaj dokument bilježi sve značajne promjene u nastavnom programu protokola Model Context Protocol (MCP) za početnike. Promjene su dokumentirane obrnutim kronološkim redoslijedom (najnovije promjene prvo).

## 10. prosinca 2026.

### Osvježavanje alata, primjera modela i ovisnosti

- Dodana je neobavezna vježba [lokalnog pretraživanja koda](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  koja koristi privremeni repozitorij te Pythonov stdio klijent i poslužitelj. Ona
  objašnjava dopuštenja procesa, lokalne predmemorije i izloženost podataka modelu.
- Ažurirane su aktualne upute za Inspector i naredbe koje se mogu pokrenuti, s ispravljenom verzijom
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Na ranije izdanje 2.17.0 utječe
  [savjetodavna obavijest upstream projekta](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Povijesni zapisi provjera zadržavaju verzije koje su testirali.
- Primjeri zastarjelih modela zamijenjeni su u konfiguraciji Foundry Toolboxa
  i u [lekciji o izravnom generiranju](./05-AdvancedTopics/mcp-sampling/README.md)
  s `gpt-5.6-sol`. Primjer generiranja koristi Responses API reasoning
  effort umjesto temperature i objašnjava ograničenja broja izlaznih tokena.
- Ažurirane su ovisnosti za OpenAI, httpx2 i Azure Identity u zahvaćenim primjerima.
  Modul 10 sada provjerava dosljednost datoteke zaključavanja i potvrđuje instalacije sa zamrznutim `uv` i
  provjerenim po kontrolnoj sumi `pip` ovisnostima u CI-ju.
- Verzija Module 11 `httpx2` zaključana je na `2.17.1`, kompatibilnu s dokumentiranim
  izvedbenim okruženjem Python 3.13, a dodan je `aiohttp`, potreban za asinkroni Azure Identity.
- Popravljene su [C# veze lekcije o klijentu](./03-GettingStarted/02-client/README.md)
  na službene primjere promptova i resursa.

## 5. prosinca 2026.

### Rješavanje nalaza o spremnosti za javnu upotrebu

- Ažurirana je nepromjenjiva `cross-spawn` zamjena na uzvodno izdanje 7.1.1
  potvrda u commitu, a osvježene su i zahvaćene npm datoteke zaključavanja radi
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Time se zamjenjuje ranije ublažavanje problema u verziji 7.1.0 zbog novootkrivene savjetodavne obavijesti;
  datirani zapis migracije ostaje nepromijenjen.
- Uklonjena su neodobrena dodatna svojstva prije prosljeđivanja zahtjeva pružatelju,
  a na obje lokalne krajnje točke tokena odbacuju se zahtjevi s više metoda autentikacije klijenta.
  Regresijski testovi za Python i TypeScript obuhvaćaju te popravke.
- Osvježen je Microsoftov predložak za prijavu sigurnosnih problema; zanemaruju se lokalne
  varijante okruženja, ugniježđeni izlazni artefakti izgradnje i predmemorije pytesta, uz zadržavanje
  predložaka okruženja.
- Iz kontrole izvornog koda uklonjene su tri generirane datoteke MCP Apps. Upute za primjer
  sada prije pokretanja izgrađuju njegovu zbirku UI-ja; čista izgradnja i
  test resursa koji koristi SDK ponovno generiraju potreban izlaz.
- Ispravljeni su aktualni sažeci sukladnosti, osvježeni su dokazi iz CI-ja za primjer u README-u
  najnovijim izvođenjem glavne grane 37/37, a zamijenjena su i dva neispravna odredišta znački Watch
  i Star. Raniji datirani rezultati revizije ostaju nepromijenjeni.

### Dovršetak zahtjeva sukladnosti za klijent/i poslužitelj

- Dodan je upravljački program za Pythonov SDK, ograničen na loopback, za svih 32 obavezna uzvodna scenarija klijenta,
  bez polazne vrijednosti neuspjeha, uz zadržavanje zapisa komunikacije za svaki scenarij.
- Dodan je negativni klijent koji mora pasti na točnoj provjeri nedostajućih metapodataka.
  Testovi pokretača odbacuju nedostajuće dokaze, neočekivane prolaze i nepovezane neuspjehe.
- Popravljen je kanonski Pythonov pristupnik koji je međuspremio odgovore na pretplatu; dodani su
  metapodaci identiteta replike. Sada prolaze četiri provjere, čime se polazna vrijednost smanjuje s
  34 na 30; preostale su razlike izričito navedene, ne tvrdi se da je sukladnost potpuna.
- Naknadni popravak loopback-Origin smanjuje tu polaznu vrijednost na 29 provjera,
  od kojih je svaka označena kao `not implemented in lesson scope`. Zasebni referentni
  skup testnih podataka prolazi 37/od 37 obaveznih scenarija poslužitelja bez polazne vrijednosti; taj
  rezultat ne potvrđuje sukladnost primjera lekcije s košaricom.
- Ažurirani su [dokumentacija zahtjeva](./.github/conformance/README.md), testiranje
  lekcije, matrica mogućnosti i izvješće o implementaciji. Time se zamjenjuje
  ranija tvrdnja o zahtjevima samo za poslužitelj; povijesni rezultati ostaju u povijesti Gita.

### Zadržavanje datiranih dokaza udaljene interoperabilnosti

- Dodana su [opažanja mrežnog prometa na Microsoft Learnu](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  odbijena srpanjska proba otkrivanja te zasebna, izričita naslijeđena veza
  koja je dogovorila 2025-06-18 i izlistala alate. Nema poziva alata ni vjerodajnica.
- Dodani su neobvezni promatrač i pet izvanmrežnih testova koji odbacuju tiho snižavanje verzije,
  razdvajaju neuspjehe autorizacije i sprječavaju da se naslijeđeni katalog
  prikazuje kao dokaz iz srpnja. CI primjera ponovno ih pokreće i kad se snimka promijeni.
- Ažurirani su matrica mogućnosti i izvješće o implementaciji, uz zadržavanje
  napomena o ograničenjima krajnje točke Foundryja i opažanja od 3. prosinca.

## 4. prosinca 2026.

### Zatvaranje proizvodnih nedostataka u sažetku odluke

- Dodani su praktični laboratoriji, svaki s lokalnim testnim podacima i negativnim testovima:
  - [Trajni zadaci](./05-AdvancedTopics/mcp-tasks/README.md): neobavezno,
    pohranjeni identifikatori, `tasks/update` unos, namjera otkazivanja i
    odbijanje drugog pozivatelja.
  - [Pravila pristupnika](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    usmjeravanje i `Mcp-Param-*` provjera zaglavlja prema tijelu, podizanje razine opsega,
    i kontekst praćenja W3C-a.
  - [Izborni modul za autentikaciju u poduzeću](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegiranje korisnika, vjerodajnice klijenta i razmjena EMA ID-JAG, s
    trima različitim publikama.
  - [Otkrivanje nije povjerenje](./06-CommunityContributions/discover-vs-trust/README.md):
    lokalna `server.json` provjera valjanosti, Beta proširenja označena su prema fazi, a
    izborni modul Skills uspoređuje pouzdanu vještinu s izmijenjenom.
  - [Migracija partnera iz studenog](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    stari i novi zapisi, neuspjeh pri tihom snižavanju verzije i migracijska kartica
    za svaki jezik. Rješenja za Python, TypeScript, C#, Rust i Java koriste iste zamrznute partnerske implementacije sa svojim SDK-om, a svako dokazuje da pogreška dopuštenja
    nikad ne odabire stariju reviziju.
    Dvije stvarne replike
  - [i](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    dizajn alata [Proširene su postojeće lekcije:](./08-BestPractices/tool-design/README.md).
- U 3.18 dodan je tijek pristanka za URL način rada.
  - U 3.19 dodana je deduplikacija na razini aplikacije i snimač mrežne komunikacije.
  - U 5.4 sada su u prvom planu izričiti argumenti, URI-jevi resursa i autorizacija.
  - Lekcija 5.6 preimenovana je u „Izravan poziv modelu”.
  - U rečenicama o životnom ciklusu u 3.2 i 3.13 više se ne tvrdi da je prvi zahtjev uvijek
  - isti.
    Lekcija o jezgri bez stanja prenesena je na Javu i Rust, a lekcija o višestrukim kružnim putovanjima
- na Javu. Svih pet jezika sada u CI-ju primjera ponovno reproducira jedan zajednički zapis komunikacije
  mrežnog protokola.
  Otkriveno je da TypeScript SDK 2.4.0
- prestaje provjeravati verziju protokola `serveStdio` nakon prvog modernog zahtjeva. TypeScriptov primjer jezgre bez stanja
  dodaje označenu provjeru za svaki zahtjev koja vraća
  , a `-32022`TypeScriptova migracijska kartica
  [objašnjava zašto.](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Ažurirani su primjeri za C
- i testovi s verzije# 2.4.0 na 2.4.1. `ModelContextProtocol` Dodan je tijek rada za uzvodnu provjeru sukladnosti, fiksiran na
- . Pokreće poslužitelj iz lekcije 3.17
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`prema zabilježenoj polaznoj vrijednosti poznatih neuspjeha, zahtijeva da testni
  poslužitelj prođe svaki obavezni scenarij te da namjerno pokvareni
  poslužitelj ne prođe provjere verzije.
  Ažuriran je
- : opseg 00–12, datirana matrica SDK-ova te `AGENTS.md`razlika između rezultata Inspectora, obnavljanja paketa i provjera sukladnosti.
  Dodani su TypeScriptovi prijenosi
- laboratorija za predmemoriranje
  [laboratorija za pravila pristupnika](./04-PracticalImplementation/caching/typescript/README.md),
  i temeljnog ugovora [izbornog modula za autentikaciju u poduzeću](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  Svaki se pokreće u CI-ju primjera.
  [Dodani su snimljeni zapisi](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  prijenosu podataka u stvarnom vremenu
- i [popratnim primjerima za pouzdanost](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  „pitaj ponovno kasnije”, „obavijesti me kad se katalog promijeni” i „reci mi kako napreduje ovaj [zahtjev”, usporedno, uz po jedan zapis neuspjeha.](./08-BestPractices/reliability-sidecars/README.md):
  Dodana je
  matrica mogućnosti
- koja za svaku ćeliju jezika navodi dokaze ili razlog za oznaku NEPROVJERENO. [Dodavanje laboratorija za pretplate i predmemoriranje](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Dodana je

### lekcija 3.19

- u [Pythonu:](./03-GettingStarted/19-subscriptions/README.md) tok s filtrom resursa,
  filtar s potvrdom i ID pretplate, izbacivanje predmemorije pri `subscriptions/listen` urednom zatvaranju poslužitelja te ponovno slušanje uz ponovno dohvaćanje jer se propušteni
  događaji ne reproduciraju ponovno. Osam testova SDK-a pokreće se u CI-ju, uključujući nagli EOF `ResourceUpdated`,
  prijenosa, novu vezu, usklađivanje zastarjele predmemorije i ažuriranja nakon oporavka.
  Dodana je
  vježba za predmemoriranje
- u [modul 4:](./04-PracticalImplementation/caching/README.md) i
  savjeti, `ttlMs` načini `cacheScope` predmemorije, izbacivanje zastarjelog kursora i particionirane dijeljene pohrane. Privatne particije `use`/`refresh`/`bypass` predmemorije uključuju provjerenu vjerodajnicu i efektivni kontekst autorizacije,
  a ne samo ID korisnika. Regresijski testovi obuhvaćaju smanjene opsege, promjenu tokena,
  promjene pravila i promjene klijenta za istu temu.
  Ispravljena je poruka u zapisniku Inspectora
  primjer koji prvo otkriva mogućnosti, a ne
- obavezno rukovanje (; lekcija o klijentu sada sadrži
  napomene o otkrivanju, lekcija o sigurnosti sadrži)zahtjeve i stavke za ojačavanje OAutha, a `ping` upute od 2026-07-28 sadrže ispravne formulacije o oporavku pretplata i fazama proširenja.
  Najbolje prakse sada navode `_meta` vrstu rezultata iz proširenja Tasks.
  Prosljeđivanje segmentiranih zahtjeva kroz novi pristupnik
  Popravljen je TypeScriptov pristupnik iz lekcije 3.17 koji je vraćao HTTP 500 za valjane segmentirane `task` zahtjeve: uklonjeno je zaglavlje transfer-encoding dolaznog zahtjeva prije prosljeđivanja

### njegova tijela iz međuspremnika. Testovi među replikama sada šalju segmentirane zahtjeve izravno

- kroz pristupnik svakog jezika, bez testnog snimača.
  Popravljanje ovisnosti koja pokreće procese u novim primjerima
  Ovisnost koju nasljeđuju oba nova TypeScriptova primjera
  fiksirana je na

### provjerenu uzvodnu potvrdu iz izdanja 7.1.0, kao i u postojećim primjerima.

- Time se ispravljaju `cross-spawn` ubrizgavanje naredbi u paketnu datoteku sustava Windows
  i
  ubrizgavanje argumenata sustava Windows [bez promjene fiksiranih verzija MCP SDK-a.](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Dodavanje primjera višekružnih upita [Dodana je](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  lekcija 3.18

### u

- Pythonu, TypeScriptu i C [: odabir stila koji ne sadrži osjetljive podatke, uz izričite odluke korisnika,](./03-GettingStarted/18-multi-round-trip/README.md) zaštićeno stanje, nove ID-jeve pri ponovnom pokušaju i točno zrcaljenje stanja.
  Dodane su provjere mogućnosti, prihvaćanja#odbijanja
  otkazivanja, neispravnog unosa, neovlaštenih izmjena, isteka,
- pozivatelja,/povezivanja argumenata i ponovne reprodukcije prema stvarnim SDK poslužiteljima i/klijentima. Pregled je samo za čitanje; zaštita stanja ne nameće jednokratnu upotrebu.
  Nova lekcija o upitima i eksplicitnom kontekstu povezana je iz/napomene o zamjeni za Sampling
  Primjeri s izravnim pružateljem ostaju preporučena zamjena za generiranje.
- Dodavanje modernih primjera bez stanja
  [Dodana je](./03-GettingStarted/14-sampling/README.md).
  lekcija 3.17

### u Pythonu,

- TypeScriptu i C [: stvarno otkrivanje, neovisni metapodaci zahtjeva, izričite](./03-GettingStarted/17-stateless-core/README.md) ručke košarice vezane uz pozivatelja, dokumenti s popisa dopuštenih i dva slušatelja SDK-a
  iza pristupnika koji kružno raspoređuje zahtjeve.#Dodani su testovi mrežne komunikacije i SDK klijenta za nastavak rada među replikama, vlasništvo,
  dosljednost zaglavlja, pogreške verzije i naznake privatne predmemorije. Primjer koristi
  obrazovne identitete ograničene na loopback i dijeljenu pohranu unutar procesa, a ne produkcijsku
- autentikaciju ili distribuiranu trajnu pohranu.
  Popravljanje ranjivih ovisnosti dotenv
  Rješenja klijenta modela u Pythonu i autentikacije s ograničenim opsegom ažurirana su s verzije
  na

### , prvo ispravljeno izdanje za

- CVE-2026-28684
  `python-dotenv==1.2.1` Savjetodavna obavijest odnosi se na praćenje simboličkih poveznica tijekom `1.2.2`ponovnog zapisivanja; ovi
  [primjeri učitavaju datoteke okruženja, a ne pozivaju zahvaćene API-je za zapisivanje.](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Dvije druge dotenv obavijesti odnosile su se na manifeste lekcije 3.14, uklonjene u `.env` sloju uklanjanja. GitHub sada prikazuje upozorenja 1602
  i 1603 kao riješena nakon što su uklanjanja dospjela u zadanu granu; nisu ručno odbačena.
- Uklanjanje nevaljanih samostalnih MCP primjera
  Uklonjen je napušteni popis klijenta za Rust: njegovi naslijeđeni životni ciklus i nepostojeća/putanja susjednog primjera zamijenjeni su pokrenjivim
  modernim klijentom za Rust

### Uklonjeni su samostalni kod za Sampling, zadatak za proizvod i

- udvostručena usporedba s izravnim pružateljem iz lekcije 3.14. Sampling ostaje zastario čak i
  unutar MRTR-a;
  [ovdje je navedena zamjena](./03-GettingStarted/02-client/solution/rust/README.md).
- s poveznicama na klijente izravnih pružatelja, izravno generiranje i aktualne upite.
  Dnevnik promjena nastavnoga programa MCP-a za početnike
  Ovaj dokument služi kao evidencija svih značajnih promjena u nastavnom programu protokola Model Context Protocol [MCP](./03-GettingStarted/14-sampling/README.md)
  za početnike. Promjene su dokumentirane obrnutim kronološkim redoslijedom, od najnovijih prema starijima.
- Ažurirana je navigacija i članstvo u skupu primjera. Integritet nastavka,
  istek, vezivanje uz pozivatelja/i provjere ponavljanja i dalje su u
  testnom skupu namijenjenom samo elicitationu; nije potreban zastarjeli korisni teret Sampling.
- Zadržana je [lekcija o novostima](./01-CoreConcepts/mcp-2026-07-28.md),
  izričitom kontekstu i izravnom generiranju iz modula 05 te povijesni
  zapisi u nastavku. Verzije SDK-ova nisu se promijenile i nije dodan nijedan novi primjer u kurikulum.
- Datoteke prijevoda nisu mijenjane. Točna uklanjanja, zamjenske poveznice,
  ograničenja provjere valjanosti i izvori za ponovno generiranje navedeni su u
  [evidenciji migracije](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Revizija migracije primjera MCP-a od 2026-07-28

Revizijom svakog primjera prema [specifikaciji MCP-a od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
utvrđeno je da repozitorij već koristi ciljane SDK-ove pa je migracija mala. Cjelovit
popis i ishodi nalaze se u dokumentu
[radni/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Poslužitelj laboratorija baze podataka (`11-MCPServerHandsOnLabs/solution`)** više ne poziva
  zastarjelu pomoćnu funkciju zapisivanja protokola u SDK-u. Alat za izvješća bilježi sanitizirani
  broj redaka u stderr putem Pythonova `logging` modula jer je mogućnost zapisivanja u zapisnik
  zastarjela u izdanju 2026-07-28. Testovi protokola i engleski tekst laboratorijske vježbe
  ažurirani su u skladu s tim, a skup sada prolazi uz upozorenja o zastarjelosti
  postavljena kao pogreške.
- **TypeScript stdio poslužitelj (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  opis paketa sada navodi specifikaciju 2026-07-28 umjesto 2025-11-25.
  Kod je već koristio suvremenu `serveStdio` ulaznu točku.
- Verzije SDK-ova nisu se promijenile; postojeće su fiksirane verzije već usklađene s trenutačnim ciljevima.

## 3. prosinca 2026.

Zapisi za ovaj datum navedeni su od najnovijeg prema najstarijem.

### Obuhvat Microsoft Foundry Toolboxa (faze 1–3)

Spojeno 3. prosinca 2026. u obliku triju uzastopnih PR-ova:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (faza 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (faza 2) i
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (faza 3),
pri čemu se svaki nadovezuje na prethodni.

- **Objašnjene su razlike između Foundry Toolkita, Toolboxa i MCP mosta** u lekciji 3.7 i
  lekciji 5.13. Dodani su unakrsno povezani pojmovi u pojmovnik za Foundry Toolkit, Foundry
  Toolbox i MCP most, čime je broj pojmova u
  [pojmovniku](./00-Introduction/glossary.md) povećan na 45 (#1335).
- **Dodana je neobavezna lekcija 3.16,
  [Što je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  označena kao *Neobavezno – potreban je oblak*. U njoj se MCP Inspectorom i Pythonovim klijentom navode alati Toolboxa,
  objašnjava se da `require_approval=always`
  ne blokira poziv na krajnjoj točki te su uključeni koraci čišćenja. Testovi izvanmrežnog rada nalaze se u
  ; testovi uživo `03-GettingStarted/tests/python/test_toolbox.py`s pravim Toolboxom
  nisu provedeni (#1336).
- **Dodana je neobavezna lekcija 5.18,
  [Agent s hostom Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  označena kao *Neobavezno – potreban je oblak*, samo s primjerima za Python i .NET. Pozivatelj
  traži od korisnika odobrenje prije pozivanja bilo kojeg alata koji ga zahtijeva i odbija poziv ako nitko
  ne može odgovoriti. Lekcija obuhvaća i fiksiranje verzija, pretraživanje alata i
  prijavu u ime korisnika, označava značajke Preview te uključuje
  korake čišćenja. Testovi odobravanja izvanmrežnog rada izvode se u CI-ju (s pytestom za Python i
  .NET alatom za brzu provjeru); testovi uživo s pravim Toolboxom nisu provedeni
  (#1337).
- **Obje su lekcije navedene kao *Neobavezno – potreban je oblak*** u korijenskom README-u,
  vodiču za učenje te popisima lekcija za module 03 i 05. U svakom se navodu
  kaže da su za lekciju potrebni (plaćeni resursi za Azure). Registar provjere primjera
  (`.github/samples.json`) sada obuhvaća Pythonov primjer iz lekcije 3.16 i
  projekte .NET iz lekcije 5.18, a Dependabot provjerava NuGet pakete u
  `05-AdvancedTopics`.
- **Provjera valjanosti glavne grane:** Pri `main` urezu `8c13e61`, izvođenje
  [provjere valjanosti primjera](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  prošlo je svih 31 zadataka (jedan zadatak odabira i 30 zadataka projekata primjera). To
  uključuje Pythonove testove modula 03 koji obuhvaćaju lekciju 3.16 te Pythonove i .NET zadatke za lekciju 5.18. Izvođenje
  analize CodeQL-a
  [prošlo je svih šest jezičnih analiza. Izvođenja provjere valjanosti primjera za dva ranija](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  ureza spajanja otkazana su jer tijek rada otkazuje izvođenje koje je u tijeku
  kada stigne noviji prijenos. Testovi primjera izvode se izvanmrežno; nijedan nije koristio aktivni
  Toolbox, resurse Azure ni implementirani model.
  Kompatibilnost Toolboxa s MCP-om
- nije testirana u ovom `2026-07-28` tečaju. Problem praćenja,
  ,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)zatvoren je uz napomenu da se provjera valjanosti nastavlja s timom Toolboxa. Ovdje nije zabilježen rezultat testa kompatibilnosti.
  Engleske promjene izvornika treba automatski ponovno prevesti, uključujući novu
  lekciju i README-ove primjera. Generirani prijevodi i prevedene slike
- nisu mijenjani.
  Početnički obrazovni put i trenutačno stanje
  Spojeno u PR-ovima

### do

, po jedan [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
PR za svako područje. Promjene su se uglavnom odnosile na dokumentaciju, ali četiri PR-a također su [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)mijenjala kod, bilježnice ili testove
navedene u nastavku
Preusmjeren je korijenski README (na brzi početak, ciljeve učenja, obrazovni put u pet faza,).

- **procjene razine i vremena te nužno predznanje.** Sadržaj o statusu održavatelja premješten je iz teksta za polaznike u ovaj
  dnevnik promjena i
  izvješće o otklanjanju nedostataka
  Dodano je pojmovno [s 42 temeljna pojma u](./REMEDIATION_REPORT.md).
- **i ažuriran je** vodič za učenje
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) s obrazovnim putovima, uključujući
  ubrzanu putanju [00, 01, 03.01, 03.02, 03.13, a zatim 02](./study_guide.md) s procjenama vremena.
  Svih 13 modula revidirano je (za početnike, uz jasnije ciljeve,) preduvjete i sljedeće korake. U PR-u svakog modula navedeni su promijenjeni engleski
- **izvori. (00-12)** Promjene koda i testova uz lekcije
  Pozivi alata koje predlaže model sada zahtijevaju odobrenje u rješenjima klijenta LLM-a
  za svih pet jezika, a u lekciji MCP Apps označene su njegove kontrole
- **Rješenje TypeScript simple-auth obrađuje datoteke tokena u namjenskom:**
  - modulu i sadrži testove tokena
    Dodani su test za Pythonov kalkulator
    (#1332).
  - i
    test dokumenta za laboratorij baze podataka (#1332).
  - Revidirane su dvije bilježnice modula 05
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) te ažurirani registar
    provjere valjanosti primjera
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - i njegovi testovi (#1323) Provjera valjanosti glavne grane
    Pri (`.github/samples.json`) urezu (#1332).
- **, izvođenje:** provjere valjanosti primjera `main` prošlo je svih 29 zadataka `5fea3b7`jedan zadatak odabira i 28 zadataka projekata primjera
  [, a izvođenje](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  analize CodeQL-a (prošlo je svih šest jezičnih analiza. Ovi brojevi obuhvaćaju samo te tijekove rada.)Oni ne dokazuju da se izvodi svaki isječak lekcije niti obuhvaćaju aktivne
  [pružatelje usluga, grafičke alate ili pomoćnu tehnologiju, privatnost datoteka tokena u sustavu Windows](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  ni zatvaranje bilo kojeg sigurnosnog upozorenja.
  Engleske promjene izvornika treba automatski ponovno prevesti. Od 2. prosinca nisu
  objavljene promjene prijevoda pa prevedene kopije možda ne odražavaju ova
  ažuriranja. Generirani prijevodi i prevedene slike nisu mijenjani.
- Migracija na MCP 2026-07-28, pokrivenost CI-ja i ažuriranja ovisnosti
  Spojeno 3. prosinca 2026. u PR-ovima
  do

### Prve lekcije i primjeri u modulima 00–12 migrirani su

na MCP
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) : zahtjevi bez stanja,
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **, metapodaci zahtjeva,** , te revidirane smjernice za autorizaciju i sigurnost. PR-ovi
  `2026-07-28`modula: `server/discover`, i
  `resultType`Zastarjeli ili nepodržani primjeri zamijenjeni su
  izmišljenim API-jima, naslijeđenim [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)pomoćnim kanalima te nepodržanim statističkim tvrdnjama i tvrdnjama o usklađenosti
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **izvedivim suvremenim primjerima.** (Spojena su ažuriranja ovisnosti za pojedine module
  za module 02, 03, 04 i) , te
  . Potpuna migracija modula 04 u
- **1301 nadilazi minimalno ažuriranje** 1282.
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)Dodane su provjera valjanosti primjera i pokrivenost ažuriranjima
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))u
  PR-u #: registar primjera, izvorna provjera valjanosti filtrirana prema putanji, otkrivanje manifesta i #pokrivenost Dependabota. Dodano je i
- **izvješće o otklanjanju nedostataka** Nedostajuće naredbe, nenulti izlazni kodovi i prazno otkrivanje testova uzrokuju pogrešku umjesto
  [preskakanja. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)Spojena su ažuriranja povijesnih dokumenata
  u
  PR-u [Spojena su redovita ažuriranja ovisnosti](./REMEDIATION_REPORT.md).
  2.1.0 u
  CIMD
- **uzorku DCR auth** , nadređeni projekt Spring Boot starter 4.2.0
  [te pydantic, httpx i python-dotenv #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **1314 do:** `@modelcontextprotocol/node` Spojeni zakrpe ne potvrđuju da su sigurnosna upozorenja GitHuba zatvorena.
  Održavatelji trebaju potvrditi stanje upozorenja, skeniranje tajni i djelotvorne/postavke CodeQL-a uz ovlašten pristup kartici Security. Pojedinosti se ne navode u ovoj (#1304)javnoj datoteci. (#1313),
  Povijesno polazište i navigacija za otklanjanje nedostataka (#Izvješće o #1317).
- reviziji
  označeno je kao povijesno polazište od 2. prosinca
  bez prepravljanja izvornih brojeva ni ishoda za uzorke.
  Povezano je

### izvješće o otklanjanju nedostataka

- za naknadne [promjene, trenutačnu pokrivenost provjerama i preostale prepreke. Ovaj](./AUDIT_REPORT.md) popratni dokument spojen je u
  PR-u
- Pojašnjene su odgovornosti hosta, klijenta, poslužitelja i modela u korijenskom [README-u i vodiču za učenje. Same verzije SDK-ova ne dokazuju sukladnost.](./REMEDIATION_REPORT.md) Zabilježen je rani prosinački snimak paginiranih upozorenja Dependabota od 3. prosinca
  koji je vratio zapise, od kojih je jedan već bio popravljen
  kao povijesni, a ne kao prikaz trenutačnog
  [stanja upozorenja. Otvorene zakrpe ne znače da su problemi zatvoreni; nedostupan pregled tajni #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- i sigurnosne postavke ostaju neprovjereni.
  2. prosinca 2026.
- Revizija provjere valjanosti i pojašnjenja protokola (185
  Dodano je datirano) izvješće o reviziji
  s polazištem u službenim izvorima,
  popisom primjera, zabilježenim rezultatima naredbi, nedostacima u pokrivenosti i

## prioritetnim daljnjim radom. Riječ je o djelomičnoj reviziji, a ne o sigurnosnom odobrenju

### niti tvrdnji da svaki primjer radi.

- Ispravljeni su primjer [MRTR, obvezna polja rezultata i predmemorije,](./AUDIT_REPORT.md) uklanjanja transporta, zahtjevi za otkrivanje te provjere izdavatelja u odgovorima autorizacije
  . Pojašnjeni su zaštita integriteta i vezivanje uz pozivatelja za vraćeno stanje.
  Razlikovani su namjerno zadržani primjeri naslijeđenih SDK-ova od dostupnosti suvremenih SDK-ova
  te su ispravljene oznake Tasks i SSE u vodiču za učenje.
- Razlikovani su namjerno zadržani primjeri naslijeđenih SDK-ova od dostupnosti suvremenih SDK-ova `2026-07-28` te su ispravljene oznake Tasks i SSE u vodiču za učenje.
  i provjere izdavatelja u odgovorima autorizacije
  Pojašnjeni su zaštita integriteta i vezivanje uz pozivatelja za vraćeno stanje.
- Razlikovani su namjerno zadržani primjeri naslijeđenih SDK-ova od dostupnosti suvremenih SDK-ova
  te su ispravljene oznake Tasks i SSE u vodiču za učenje.
- Pripremljeni su zasebni popravci ovisnosti i kalkulatora, ograničeni na pojedine module; njihov
  status provjere i spajanja zabilježen je u izvješću o reviziji, a za
  kasniju migraciju i u [izvješću o otklanjanju problema](./REMEDIATION_REPORT.md).
- Spojeno je i 2. prosinca: Pythonov klijent sada prati paginaciju
  kataloga alata ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  ispravljene su neispravne poveznice na resurse napredne sigurnosti
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Pythonovi
  primjeri usklađeni su s podržanim verzijama MCP SDK-a
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), a
  redovita ažuriranja ovisnosti obuhvatila su (#1257 do #1269 te #1273 do
  #1276).
- Engleske izvorne promjene potrebno je automatski ponovno prevesti. Generirani prijevodi
  i prevedene slike nisu uređivani.

## 9. rujna 2026.

### Usklađivanje s konačnom specifikacijom MCP-a 2026-07-28

Ažuriran je engleski nastavni sadržaj s uputa za kandidatsko izdanje i `2025-11-25`
osnovne verzije na konačnu MCP `2026-07-28` specifikaciju.

- **Ažurirano**: upućivanja na trenutačnu verziju, poveznice na specifikaciju, bezstanje
  upute za zahtjeve, `server/discover`zaglavlja za Streamable HTTP i životni ciklus proširenja Tasks
  u 38 engleskih dokumentacijskih datoteka.
- **Ispravljeno**: Elicitation sada koristi `elicitation/create`Sampling koristi
  `sampling/createMessage`, a `InputRequiredResult.resultType` koristi
  `"input_required"`.
- **Zamijenjeno**: netočnoj lekciji o stanju razgovora Root Context lekcijom o Roots koja točno prikazuje protokol i obuhvaća informativne naznake datotečnog sustava,
  trenutačni višestruki tijek razmjene, sigurnosne granice i mogućnosti migracije.
  trenutačni višestruki tijek razmjene, sigurnosne granice i mogućnosti migracije.
- **Pojasnjeno**: Roots, Sampling, Logging i Dynamic Client Registration su
  zastarjeli u `2026-07-28`, a navedene su i preporučene zamjene te najraniji datum
  uklanjanja.
- **Označeno**: Uzorci koji i dalje ovise o MCP-u `2025-11-25`, HTTP+SSE-u,
  rukovanjima inicijalizacijom ili protokolnim sesijama zadržani su kao naslijeđeni
  primjeri kompatibilnosti, a ne kao trenutačne implementacije.
- **Sigurnosne upute**: Ažurirani su samostalni sigurnosni vodiči kako bi koristili
  autorizaciju po zahtjevu i izričite ručice stanja aplikacije umjesto
  uklonjenih ID-ova protokolnih sesija. Dokumenti metapodataka ID-a klijenta sada su
  preferirani način registracije, a DCR je dokumentiran samo radi kompatibilnosti.
- **Popratni materijali**: Ažurirani su vodič za učenje, kontrolni popis za suradnike,
  studija slučaja Publora i studija slučaja APIM-a. U vodiču za APIM sada se preporučuje
  njegova trenutačna krajnja točka Streamable HTTP `/mcp` umjesto zastarjele `/sse`.
- **Kanonske poveznice**: Zamijenjeni su umirovljeni i nacrtni URL-ovi specifikacija u engleskom
  izvornom Markdownu poveznicama s verzijama, uz očuvanje izričitih `2026-07-28` poveznica na naslijeđene verzije ondje gdje je uzorak i dalje vezan uz starije alate.
  poveznica na naslijeđene verzije ondje gdje je uzorak i dalje vezan uz starije alate.
- **Stabilni nazivi datoteka**: Preimenovani su vodič za konačnu specifikaciju i dva sigurnosna
  vodiča kako bi se uklonili sufiksi izdanja i godine, a zatim su ažurirane sve engleske
  hiperveze na njihove stabilne putanje.
- **Novi primjer autorizacije**: Dodan je testirani
  [MCP poslužitelj resursa za TypeScript `2026-07-28` poslužitelj resursa](./02-Security/samples/cimd-dcr-auth/README.md)
  koji uspoređuje preferirane dokumente metapodataka ID-a klijenta sa zastarjelom rezervnom mogućnošću dinamičke
  registracije klijenta. Primjer obuhvaća otkrivanje RFC-a 9728,
  provjeru JWKS-a, opsege po alatu, dvanaest testova i vodič za postavljanje Auth0-a.
- **Opseg prijevoda**: Uređene su samo engleske izvorne datoteke; generirani
  prijevodi i prevedene slike ostaju nepromijenjeni jer se automatski prevode.

## 29. srpnja 2026.

### Novi popratni materijal za Modul 08: pomoćni moduli za pouzdanost i sigurno ponavljanje pokušaja

Dodan je popratni materijal neovisan o dobavljaču za MCP alate koji stvaraju stvarne
učinke, usklađen s konačnom `2026-07-28` specifikacijom.

- **Novo**: Popratna lekcija o [pomoćnom modulu za pouzdanost][reliability-sidecar]
  koristi jednu priču o zahtjevu za podršku, dva dijagrama Mermaid i tijek
  odlučivanja o ponovnom pokušaju za objašnjenje stabilnih ključeva operacija, atomskog prihvaćanja duplikata,
  usklađivanja, dokaza i granice proširenja Tasks.
- **Novo**: Vježba za ubrizgavanje pogrešaka u Pythonu i SQLiteu koja koristi samo standardnu biblioteku
  koristi odvojena spremišta operacija i zahtjeva kako bi prikazala izgubljen odgovor
  nakon potvrde vanjskog učinka. Šest determinističkih testova obuhvaća naivno
  dupliciranje, oporavak nakon kontroliranog ponovnog pokretanja, sukobe sadržaja, predmemorirane rezultate,
  aktivna polaganja prava i istodobno prihvaćanje duplikata.
- **Ažurirano**: Modul 08 sada povezuje popratnu lekciju, navodi
  konačni `2026-07-28` bezstanjni model zahtjeva, razlikuje opažljivost OpenTelemetryja
  od zastarjele značajke zapisivanja MCP-a i ograničava svoj
  generički primjer ponovnog pokušaja na operacije samo za čitanje.
- **Neobavezno**: Lekcija povezuje svoje prenosive koncepte s jednom označenom implementacijom zajednice
  bez uvrštavanja hostane usluge ili mrežnog poziva u
  vježbu.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. srpnja 2026.

### Nova lekcija: kandidatsko izdanje specifikacije MCP-a 2026-07-28

Dodana je obrada nadolazećeg kandidatskog izdanja `2026-07-28` specifikacije MCP-a (najavljenog 21. svibnja 2026.; konačno izdanje planirano je za 28. srpnja 2026.), sažeto prema [službenoj objavi na blogu](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Temelj kurikuluma ostaje **specifikacija MCP-a 2025-11-25** dok se ne objavi nova verzija, pa je ovo predstavljeno kao smjernica za budućnost, a ne kao preinaka postojećih lekcija.

- **Novo**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — cjelovita lekcija koja obrađuje bezstanjnu jezgru protokola (uklanjanje `initialize` rukovanja i `Mcp-Session-Id`), nova `Mcp-Method`/`Mcp-Name` zaglavlja za usmjeravanje, `ttlMs`/`cacheScope` metapodatke predmemoriranja, W3C Trace Context u `_meta`, formalni okvir proširenja (MCP Apps i novo proširenje Tasks), šest SEP-ova za jačanje autorizacije, zastarjelost Rootsa/Samplinga/i Loggninga te prelazak na potpuni JSON Schema 2020-12 za sheme alata.
- **Ažurirano** uz istaknute napomene za budućnost koje povezuju s novom lekcijom:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): napomena o verziji protokola, odjeljci Sampling/Roots/Logging/i Tasks te odjeljak „Što slijedi”
  - [02-Security/README.md](./02-Security/README.md): napomena o jačanju autorizacije
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): napomena o bezstanjnom prijenosu
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): napomena o zastarjelosti Samplinga
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): napomena o zastarjelosti Loggninga i proširenju Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): napomena o bezstanjnom/usmjeravanju sesija
  - [README.md](./README.md): napomena „Pogled unaprijed” u odjeljku o specifikaciji i novi `1.1` unos u tablici modula kurikuluma
  - [study_guide.md](./study_guide.md): točka za budućnost u pregledu osnovnih koncepata i datirana dopunska napomena
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): napomena u `mcp-session-id` karti prijenosa prije bezstanjnog modela zahtjeva
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): napomena o kontekstima Root u pregledu modula/zastarjelosti Samplinga i proširenju Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): napomena o jačanju autorizacije

## 24. lipnja 2026.

### Nova lekcija: Korištenje MCP-a u aplikaciji Copilot

- [odjeljak Alati](./12-tooling/README.md) Dodan je odjeljak s alatima.
- [MCP u aplikaciji Copilot](./12-tooling/01-copilot-app/README.md)

## 16. lipnja 2026.

### Usklađivanje sa specifikacijom MCP-a i provjera uzoraka

Kurikulum je provjeren prema trenutačnoj **specifikaciji MCP-a 2025-11-25** i najnovijim službenim SDK-ovima, zatim su ispravljene preostale zastarjele reference na specifikaciju i potvrđeno je da se ključni uzorci i dalje izgrađuju i pokreću.

#### Ispravci verzija specifikacije (2025-06-18 / 2025-03-26 → 2025-11-25)

Ažuriran je engleski sadržaj ondje gdje se i dalje navodila starija revizija specifikacije kao *trenutačni/najnoviji* standard, a poveznice su preusmjerene na kanonske `modelcontextprotocol.io` putanje specifikacija:
- **05-AdvancedTopics/mcp-security/README.md**: Ažurirani su natpis „Trenutačni standard”, uvod, naslov temeljnih sigurnosnih načela, naslov obveznih zahtjeva, odjeljak Microsoft Entra ID, poveznice u odjeljku Reference i resursi te završna sigurnosna napomena (8 referenci) na 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Ažurirani su poveznica na specifikaciju u odjeljku Dodatni resursi i natpis „Trenutačni standard” na 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Zastarjela poveznica `2025-03-26` security-and-trust zamijenjena je trenutačnom stranicom s najboljim sigurnosnim praksama za 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Službena poveznica na dokumentaciju za Sampling ažurirana je na 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Ažurirane su referenca u prezentu na „trenutačnu specifikaciju MCP-a” i poveznica na specifikaciju u odjeljku Dodatni resursi na 2025-11-25 (povijesne napomene o zastarijevanju SSE-a ostavljene su nepromijenjene radi točnosti)

#### Provjera uzoraka prema trenutačnim SDK-ovima

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` riješeno `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` prošlo bez pogrešaka tipova — postojeći `McpServer`/`StdioServerTransport` API-ji ostaju valjani
- **Python (03-GettingStarted/01-first-server/solution/python)**: Provjereno u izoliranom `.venv` s `mcp[cli]` (1.27.2); `py_compile` prošao i `FastMCP.list_tools()` ispravno vratio `add` i `subtract` alate
- Potvrđeno je da se svi uzorci `@modelcontextprotocol/sdk` raspona verzija (`>=1.26.0` / `^1.26.0` / `^1.27.0`) uspješno razrješavaju na trenutačni `1.29.0` bez nekompatibilnih promjena API-ja

#### Usklađivanje fiksiranih verzija ovisnosti (zatvaranje razlika u verzijama)

Ažurirane su zastarjele fiksirane verzije SDK-ova kako bi svaki uzorak pratio trenutačno izdanje MCP-a, u skladu s konvencijom za cijelo spremište:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Ažurena je fiksirana verzija `@modelcontextprotocol/sdk` s `^1.8.0` → `>=1.26.0` te je ažuriran zastarjeli `"updated for MCP 2025-06-18"` opis paketa na `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** i **lab4/code/github_mcp_server/pyproject.toml**: Ažurena je točna fiksirana verzija `mcp==1.23.0` → `mcp>=1.26.0`; obje su datoteke ponovno generirane `uv.lock` datoteke (`uv lock`) kako bi se zaključane verzije razriješile na trenutačni `mcp 1.27.2` i ostale usklađene s manifestima

#### Analiza nedostataka kurikuluma — pokrivenost značajki najnovije specifikacije

Provjereno je da kurikulum već obuhvaća sve primitive uvedene/ili proširene u MCP-u 2025-11-25, pa nema preostalih nedostataka u sadržaju:
- **Sampling**: Lekcija 03-GettingStarted/14-sampling te 05-AdvancedTopics/mcp-sampling
- **Elicitation (uklj. način URL)**: Obrađeno u 01-CoreConcepts i 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Obrađeno u 00-Introduction, 01-CoreConcepts i 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperimentalne dugotrajne operacije)**: Obrađeno u 01-CoreConcepts i 05-AdvancedTopics/mcp-protocol-features
- **Anotacije alata** (`readOnlyHint` / `destructiveHint`): obrađeno u 01-CoreConcepts i 05-AdvancedTopics/mcp-protocol-features

### Jačanje sigurnosti i otklanjanje ranjivosti ovisnosti

Proveden je cjelovit sigurnosni pregled svih manifesta ovisnosti i izvornog koda uzoraka, a zatim su otklonjene sve prijavljene npm preporuke i jedan problem na razini koda. Nakon otklanjanja problema, `npm audit` izvješća **0 ranjivosti** u svakom revidiranom direktoriju.

#### Ranjivosti npm ovisnosti (prijelazne) — Ispravljeno

Revidirano je svih 15 predanih `package-lock.json` datoteka. Ranjivosti su bile ograničene na prijelazne ovisnosti koje povlače razvojni alat MCP Inspector, klijent OpenAI i MCP SDK; sada su sve otklonjene bez kvarenja uzoraka:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** i **lab3/code/weather_mcp/inspector**: Ažuriran `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), čime su uklonjeni uključeni `ajv`, `brace-expansion`, `diff`, `path-to-regexp` i `ws` npm `overrides` zakrpanu verziju `shell-quote@1.8.4` kako bi se uklonila preostala kritična ranjivost koju je sadržavao `concurrently`; ponovno generirane obje datoteke zaključavanja (sada 0 ranjivosti)
- **03-GettingStarted/samples/typescript**: `npm audit fix` ažurirana je prijelazna ovisnost `qs` (umjerene ozbiljnosti) na zakrpanu verziju
- **03-GettingStarted/samples/javascript**: `npm audit fix` ažurirana je prijelazna ovisnost `hono` (umjerene ozbiljnosti) na zakrpanu verziju
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` ažurirana je prijelazna ovisnost `form-data` (visoke ozbiljnosti) na zakrpanu verziju
- **03-GettingStarted/11-simple-auth/solution/typescript**: Generirana je nedostajuća datoteka `package-lock.json` kako bi se projekt mogao reproducirati i revidirati (0 ranjivosti)

#### Sigurnosni popravak na razini koda (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Uklonjen je `shell=True` iz alata `open_in_vscode` Prethodni način rada `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` omogućavao je tumačenje metaznakova ljuske u putanji mape kao naredbi koje izvršava `cmd.exe` (vektor napada ubrizgavanjem naredbi). Sada se razriješeni `Code.exe` pokreće izravno, uz mapu kao argument — bez ljuske — što je funkcionalno jednako i sigurno

#### Revizija Pythonovih ovisnosti

- Revidirani su svi skupovi zahtjeva za Python pomoću `pip-audit`. `05-AdvancedTopics` i `03-GettingStarted/samples/python` prijavljeno je **nema poznatih ranjivosti** (njihovi se `mcp` / `httpx` / `pydantic` / `python-dotenv` rasponi razrješavaju na trenutačne zakrpane verzije)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` označena je prijelazna ovisnost **`werkzeug` 3.1.1** s tri upozorenja o DoS-u uzrokovanom nazivima uređaja u sustavu Windows — `safe_join` ozbiljnosti `CVE-2025-66221`, `CVE-2026-21860`, a `CVE-2026-27199` (sve su ispravljene u verziji 3.1.6). Dodano je izričito sigurnosno ograničenje verzije `werkzeug>=3.1.6` kako bi se razriješila zakrpana verzija; provjereno je da se ograničenje ispravno razrješava sa stogom `chainlit` / `mcp` / `semantic-kernel` tehnologija

### Promjena naziva proizvoda

Sav je sadržaj kurikuluma ažuriran kako bi odražavao Microsoftovo preimenovanje proizvoda:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Ažurirana je poveznica na Discord zajednicu
- **AGENTS.md**: Ažurirana je referenca na Discord poslužitelj
- **README.md**: Ažurirane su reference na tehnološki ekosustav
- **study_guide.md**: Ažurirane su reference na studije slučaja
- **05-AdvancedTopics/README.md**: Ažurirani su naslov i opis modula 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Ažurirani su naslov odjeljka i opis
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Ažurirani su puni naziv i sadržaj modula
- **05-AdvancedTopics/mcp-security-entra/README.md**: Ažurirana je poveznica na povezani sadržaj
- **07-LessonsfromEarlyAdoption/README.md**: Ažurirane su reference na studije slučaja
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Ažurirani su naslov odjeljka 9, značke i mogućnosti
- **08-BestPractices/README.md**: Ažurirana je poveznica na Discord zajednicu
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Ažurirana je referenca na Discord kanal
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Ažurirana je referenca na implementaciju modela
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Ažurirana je tablica AI usluga
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Ažurirane su reference na resurse

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: Ažurirane su reference u glavnom kurikulumu
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Ažurirani su naslov modula, pregled i svi naslovi odjeljaka
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Ažurirani su naslov, ciljevi učenja, upute za postavljanje i resursi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Ažurirani su naslov, ciljevi učenja, tablica MCP hostova i poveznice na povezani sadržaj
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Ažurirani su naslov, značke, preduvjeti i resursi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Ažurirane su reference na Agent Builder i poveznica za povratne informacije
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Ažurirani su preduvjeti i reference na proširenja

---

## 11. travnja 2026.

### Nova lekcija, ispravci dokumentacije i ažuriranja ovisnosti

#### Dodan novi sadržaj kurikulumu

**Modul 05 - Napredne teme**
- **Lekcija 5.17: Adverzarno višestrukoagentsko zaključivanje uz MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Novi sveobuhvatni vodič koji obrađuje obrazac adverzarnog debatiranja za višeagentske sustave
  - Dijagram arhitekture Mermaid: dva agenta → zajednički MCP poslužitelj → transkript rasprave → sudac → presuda
  - Zajednički MCP poslužitelj alata (`web_search` + `run_python`) implementiran u Pythonu i TypeScriptu
  - Suprotstavljeni sistemski upiti (ZA / PROTIV / Sudac) s izričitim zahtjevima za upotrebu alata
  - Orkestrator rasprave u Pythonu, TypeScriptu i C# za upravljanje rundama i usmjeravanje argumenata
  - MCP `ClientSession` povezivanje orkestratora sa stvarnim pozivima alata
  - Tablica slučajeva upotrebe (otkrivanje halucinacija, modeliranje prijetnji, pregled dizajna API-ja, provjera činjenica, odabir tehnologije)
  - Sigurnosna razmatranja: izolirano izvršavanje, provjera poziva alata, ograničavanje učestalosti, zapisivanje revizijskih događaja
  - Strukturirana vježba s tri praktična scenarija (pregled koda, arhitektonska odluka, moderiranje sadržaja)

#### Ispravci dokumentacije

**Modul 03 - Početak rada**
- **05-stdio-server/README.md**: Ispravljen je nepotpun primjer TypeScript stdio poslužitelja — dodana je nedostajuća instancijacija transporta (`new StdioServerTransport()`) i `server.connect(transport)` poziv kako bi odgovarao primjerima u Pythonu i .NET-u u istom odjeljku
- **14-sampling/README.md**: Ispravljena je tipfelerska pogreška — ispravljeno je `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Ažuriranja kurikuluma

**Glavni README.md**
- Dodana je stavka 5.17 (Adverzarno višestrukoagentsko zaključivanje uz MCP) u tablicu kurikuluma s izravnom poveznicom na novu lekciju

**05-AdvancedTopics/README.md**
- U tablicu lekcija dodan je redak za lekciju 5.17

**study_guide.md**
- U mentalnu mapu i opis naprednih tema dodana je tema adverzarnog višestrukoagentskog zaključivanja

#### Ispravci koda i sigurnosti

**Modul 05 - Adverzarni agenti (`mcp-adversarial-agents`)**
- **Sigurnosni popravak — ubrizgavanje naredbi**: Zamijenjena je `execSync` interpolacija ljuske s `execFile` + `promisify` u alatu TypeScript `run_python` čime je uklonjena mogućnost ubrizgavanja naredbi (Kod kojim upravlja LLM sada se prosljeđuje kao doslovni element argv bez upotrebe ljuske)
- **Povezivanje petlje alata MCP**: Ažuriran je Pythonov orkestrator rasprave tako da upotrebljava `AsyncAnthropic` klijent (umjesto blokirajućeg sinkronog načina rada `Anthropic`), prosljeđuje aktivni `ClientSession` izravno svakom potezu agenta, dohvaća definicije alata putem `session.list_tools()` u svakom potezu te prosljeđuje `tool_use` blokove putem `session.call_tool()` u petlji sve dok model ne vrati konačan tekstualni odgovor

#### Ažuriranja ovisnosti

- Ažurirano `hono` na verziju 4.12.12 u više paketa (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Ažurirano `@hono/node-server` s verzije 1.19.11 na 1.19.13 u paketima TypeScript
- Ažurirano `cryptography` s verzije 46.0.5 na 46.0.7 u paketima Python (laboratorijske vježbe 3 i 4 u 10-StreamliningAIWorkflows)
- Ažurirano `lodash` s verzije 4.17.23 na 4.18.1 u inspectoru za 10-StreamliningAIWorkflows

#### Prijevodi

- Sinkronizirani su prijevodi za više od 48 jezika s najnovijim izmjenama izvornog sadržaja (ažuriranje i18n)

---

## 5. veljače 2026.

### Provjera valjanosti cijelog repozitorija i poboljšanja navigacije

#### Dodan novi sadržaj kurikulumu

**Modul 03 - Početak rada**
- **12-mcp-hosts/README.md**: Novi sveobuhvatni vodič za postavljanje MCP hostova
  - Primjeri konfiguracije za Claude Desktop, VS Code, Cursor, Cline i Windsurf
  - Predlošci JSON konfiguracije za sve glavne hostove
  - Usporedna tablica vrsta transporta (stdio, SSE/HTTP, WebSocket)
  - Rješavanje uobičajenih problema s povezivanjem
  - Najbolje sigurnosne prakse za konfiguraciju hostova

- **13-mcp-inspector/README.md**: Novi vodič za otklanjanje pogrešaka u MCP Inspectoru
  - Načini instalacije (npx, globalni npm, iz izvornog koda)
  - Povezivanje s poslužiteljima putem stdio i HTTP-a/SSE
  - Tijekovi rada za testiranje alata, resursa i upita
  - Integracija MCP Inspectora s VS Codeom
  - Uobičajeni scenariji otklanjanja pogrešaka i njihova rješenja

**Modul 04 - Praktična implementacija**
- **pagination/README.md**: Novi vodič za implementaciju paginacije
  - Obrasci paginacije na temelju pokazivača u Pythonu, TypeScriptu i Javi
  - Obrada paginacije na strani klijenta
  - Strategije oblikovanja pokazivača (neprozirni u odnosu na strukturirani)
  - Preporuke za optimizaciju performansi

**Modul 05 - Napredne teme**
- **mcp-protocol-features/README.md**: Novi detaljni pregled značajki protokola
  - Implementacija obavijesti o napretku
  - Obrasci otkazivanja zahtjeva
  - Predlošci resursa s URI obrascima
  - Upravljanje životnim ciklusom poslužitelja
  - Upravljanje razinama zapisivanja
  - Obrasci obrade pogrešaka s kodovima JSON-RPC

#### Ispravci navigacije (Ažurirano više od 24 datoteke)

**Glavne datoteke README modula**
 Sada sadrže poveznice na prvu lekciju I sljedeći modul

**Pomoćne datoteke 02-Security**
- Svih 5 dodatnih sigurnosnih dokumenata sada sadrži navigaciju „Što slijedi”:

**Datoteke 09-CaseStudy**
- Sve datoteke studija slučaja sada imaju sekvencijalnu navigaciju:

**Laboratorijske vježbe 10-StreamliningAI**
Dodan je odjeljak „Što slijedi” pregledu modula 10 i modulu 11

#### Ispravci koda i sadržaja

**Ažuriranja SDK-a i ovisnosti**
Ispravljena je prazna verzija openai; postavljena je na `^4.95.0`
SDK je ažuriran s verzije `^1.8.0` na `>=1.26.0`
Ažurirane su oznake verzija mcp-a na `>=1.26.0`

**Ispravci koda**
Ispravljena je nevaljana oznaka modela `gpt-4o-mini` na `gpt-4.1-mini`

**Ispravci sadržaja**
Popravljena je neispravna poveznica `READMEmd` → `README.md`, ispravljen je naslov kurikuluma `Module 1-3` → `Module 0-3`, ispravljena je putanja osjetljiva na velika i mala slova
Uklonjen je oštećeni duplicirani sadržaj studije slučaja 5

**Poboljšanja uputa za početnike**
Dodani su odgovarajući uvod, ciljevi učenja i preduvjeti za početnike

#### Ažuriranja kurikuluma

**Glavni README.md**
- Dodane su stavke 3.12 (MCP hostovi), 3.13 (MCP Inspector), 4.1 (Paginacija), 5.16 (Značajke protokola) u tablicu kurikuluma

**Datoteke README modula**
Na popis lekcija dodane su lekcije 12 i 13
Dodana je sekcija praktičnih vodiča s poveznicom na paginaciju
Dodane su lekcije 5.15 (Prilagođeni transport) i 5.16 (Značajke protokola)

**study_guide.md**
- Ažurirana je mentalna mapa sa svim novim temama: postavljanje MCP hostova, MCP Inspector, strategije paginacije, detaljan pregled značajki protokola

## 28. siječnja 2026.

### Pregled usklađenosti sa specifikacijom MCP 2025-11-25

#### Poboljšanje osnovnih koncepata (01-CoreConcepts/)
- **Nova klijentska primitiva — Roots**: Dodana je sveobuhvatna dokumentacija o klijentskoj primitivi Roots, koja poslužiteljima omogućuje razumijevanje granica datotečnog sustava i dopuštenja pristupa
- **Napomene o alatima**: Dodana je dokumentacija o napomenama o ponašanju alata (`readOnlyHint`, `destructiveHint`) radi boljih odluka o izvršavanju alata
- **Pozivanje alata u uzorkovanju**: Ažurirana je dokumentacija o uzorkovanju te su dodani `tools` i `toolChoice` parametri za pozivanje alata upravljano modelom tijekom zahtjeva za uzorkovanje
- **Dohvaćanje podataka u URL načinu rada**: Dodana je dokumentacija o dohvaćanju podataka na temelju URL-a za vanjske web-interakcije koje pokreće poslužitelj
- **Zadaci (Eksperimentalno)**: Dodana je nova sekcija s dokumentacijom o eksperimentalnoj značajci Tasks za omotače trajnog izvršavanja i odgođeno dohvaćanje rezultata
- **Podrška za ikone**: Navedeno je da alati, resursi, predlošci resursa i upiti sada mogu uključivati ikone kao dodatne metapodatke

#### Ažuriranja dokumentacije
- **README.md**: Dodana je referenca na verziju specifikacije MCP 2025-11-25 i objašnjenje verzioniranja prema datumu
- **study_guide.md**: Ažurirana je mapa kurikuluma tako da uključuje Tasks i Tool Annotations u odjeljku Osnovni koncepti; ažurirana je vremenska oznaka dokumenta

#### Provjera usklađenosti sa specifikacijom
- **Verzija protokola**: Potvrđeno je da se sve reference u dokumentaciji odnose na aktualnu specifikaciju MCP 2025-11-25
- **Usklađenost arhitekture**: Potvrđena je dvoslojna arhitektura (Sloj podataka + transportni sloj) točnost dokumentacije
- **Dokumentacija o primitivima**: Provjereni su primitivni elementi poslužitelja (Resursi, upiti, alati) i primitivni elementi klijenta (Uzorkovanje, elicitation, zapisivanje, korijeni)
- **Transportni mehanizmi**: Provjerena je točnost dokumentacije o transportima STDIO i Streamable HTTP
- **Smjernice za sigurnost**: Potvrđena je usklađenost s aktualnom dokumentacijom MCP Security Best Practices

#### Ključne značajke MCP 2025-11-25 obuhvaćene dokumentacijom
- **Otkrivanje putem OpenID Connecta**: Otkrivanje poslužitelja za provjeru autentičnosti putem OIDC-a
- **Dokumenti metapodataka OAuth klijenta**: Preporučeni mehanizam za registraciju klijenta
- **JSON Schema 2020-12**: Zadani dijalekt za definicije sheme MCP-a
- **Sustav razina SDK-ova**: Formalizirani zahtjevi za podršku značajkama SDK-a i njihovo održavanje
- **Struktura upravljanja**: Formalizirane radne skupine i interesne skupine u upravljanju MCP-om

### Veliko ažuriranje sigurnosne dokumentacije (02-Security/)

#### Radionica MCP Security Summit (Sherpa) Integracija
- **Novi praktični resurs za obuku**: Dodana je sveobuhvatna integracija s radionicom [radionica MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) u cijeloj sigurnosnoj dokumentaciji
- **Obuhvat ekspedicijske rute**: Dokumentiran je cjelokupan napredak od kampa do kampa, od baznog kampa do vrha
- **Usklađenost s OWASP-om**: Sve sigurnosne smjernice sada su mapirane na rizike iz vodiča OWASP MCP Azure Security Guide

#### Integracija s OWASP MCP Top 10
- **Novi odjeljak**: Glavnom sigurnosnom README-ju dodana je tablica sigurnosnih rizika OWASP MCP Top 10 s ublažavanjem rizika u Azureu
- **Dokumentacija utemeljena na rizicima**: Datoteka mcp-security-controls-2025.md ažurirana je referencama na rizike OWASP MCP-a za svako sigurnosno područje
- **Referentna arhitektura**: Dodana je poveznica na referentnu arhitekturu i obrasce implementacije iz vodiča OWASP MCP Azure Security Guide

#### Ažurirane sigurnosne datoteke
- **README.md**: Dodani su pregled radionice Sherpa, tablica ekspedicijske rute, sažetak rizika OWASP MCP Top 10 i odjeljak za praktičnu obuku
- **mcp-security-controls-2025.md**: Ažurirano zaglavlje na veljaču 2026., dodane reference na rizike OWASP-a (MCP01-MCP08), ispravljena nedosljednost verzije specifikacije
- **mcp-security-best-practices-2025.md**: Dodani su odjeljak s resursima Sherpa i OWASP te ažurirana vremenska oznaka
- **mcp-best-practices.md**: Dodan je odjeljak za praktičnu obuku s poveznicama na Sherpa i OWASP
- **azure-content-safety-implementation.md**: Dodana je referenca na OWASP MCP06, usklađenost s kampom 3 Sherpa i odjeljak s dodatnim resursima

#### Dodane poveznice na nove resurse
- [Radionica MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Pojedinačne stranice rizika OWASP MCP-a (MCP01-MCP10)

### Usklađivanje cijelog kurikuluma sa specifikacijom MCP 2025-11-25

#### Modul 03 – Početak rada
- **Dokumentacija SDK-ova**: Službenom popisu SDK-ova dodan je Go SDK; sve reference na SDK-ove ažurirane su radi usklađivanja sa specifikacijom MCP 2025-11-25
- **Pojašnjenje transporta**: Opisi transporta STDIO i HTTP Streaming ažurirani su izričitim referencama na specifikaciju

#### Modul 04 – Praktična implementacija
- **Ažuriranja SDK-ova**: Dodan je Go SDK; popis SDK-ova ažuriran je referencom na verziju specifikacije
- **Specifikacija autorizacije**: Poveznica na specifikaciju MCP Authorization ažurirana je na aktualnu verziju 2025-11-25

#### Modul 05 – Napredne teme
- **Nove značajke**: Dodana je napomena o novim značajkama specifikacije MCP 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Sigurnosni resursi**: Dodane su poveznice na OWASP MCP Top 10 i radionicu Sherpa u dodatne reference

#### Modul 06 – Doprinosi zajednice
- **Popis SDK-ova**: Dodani su Swift i Rust SDK-ovi; poveznica na specifikaciju ažurirana je na verziju 2025-11-25
- **Referenca na specifikaciju**: Poveznica na specifikaciju MCP-a ažurirana je tako da vodi izravno na URL specifikacije

#### Modul 07 – Pouke iz ranog prihvaćanja
- **Ažuriranja resursa**: Dodana je poveznica na specifikaciju MCP 2025-11-25 i OWASP MCP Top 10 u dodatne resurse

#### Modul 08 – Najbolje prakse
- **Verzija specifikacije**: Referenca na specifikaciju MCP-a ažurirana je na verziju 2025-11-25
- **Sigurnosni resursi**: Dodani su OWASP MCP Top 10 i radionica Sherpa u dodatne reference

#### Modul 10 – Pojednostavljenje AI radnih procesa
- **Ažuriranje značke**: Značka verzije MCP-a promijenjena je iz verzije SDK-a (1.9.3) u verziju specifikacije (2025-11-25)
- **Poveznice na resurse**: Poveznica na specifikaciju MCP-a ažurirana je; dodan je OWASP MCP Top 10

#### Modul 11 – Praktični laboratoriji za poslužitelj MCP
- **Referenca na specifikaciju**: Poveznica na specifikaciju MCP-a ažurirana je na verziju 2025-11-25
- **Sigurnosni resursi**: OWASP MCP Top 10 dodan je službenim resursima

## 18. prosinca 2025.

### Ažuriranje sigurnosne dokumentacije – specifikacija MCP 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) – Ažuriranje verzije specifikacije
- **Ažuriranje verzije protokola**: Ažurirano tako da upućuje na najnoviju specifikaciju MCP 2025-11-25 (objavljenu 25. studenoga 2025.)
  - Sve reference na verzije specifikacije ažurirane su s 2025-06-18 na 2025-11-25
  - Reference na datume u dokumentu ažurirane su s 18. kolovoza 2025. na 18. prosinca 2025.
  - Provjereno je da svi URL-ovi specifikacije vode na aktualnu dokumentaciju
- **Provjera sadržaja**: Sveobuhvatna provjera najboljih sigurnosnih praksi prema najnovijim standardima
  - **Microsoftova sigurnosna rješenja**: Provjerena je aktualnost terminologije i poveznica za Prompt Shields (ranije „Jailbreak risk detection”), Azure Content Safety, Microsoft Entra ID i Azure Key Vault
  - **Sigurnost OAuth 2.1**: Potvrđena je usklađenost s najnovijim najboljim sigurnosnim praksama OAutha
  - **Standardi OWASP**: Provjereno je da su reference na OWASP Top 10 for LLMs aktualne
  - **Usluge Azurea**: Provjerene su sve poveznice na Microsoftovu dokumentaciju za Azure i sve najbolje prakse
- **Usklađenost sa standardima**: Potvrđena je aktualnost svih navedenih sigurnosnih standarda
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - OAuth 2.1 Security Best Practices
  - Sigurnosni okviri i okviri usklađenosti za Azure
- **Resursi za implementaciju**: Provjerene su sve poveznice i resursi vodiča za implementaciju
  - Obrasci provjere autentičnosti za Azure API Management
  - Vodiči za integraciju s Microsoft Entra ID-om
  - Upravljanje tajnama uz Azure Key Vault
  - Cjevovodi DevSecOps i rješenja za nadzor

### Osiguranje kvalitete dokumentacije
- **Usklađenost sa specifikacijom**: Osigurano je da svi obavezni sigurnosni zahtjevi MCP-a (MORA/NE SMIJE) budu usklađeni s najnovijom specifikacijom
- **Aktualnost resursa**: Provjerene su sve vanjske poveznice na Microsoftovu dokumentaciju, sigurnosne standarde i vodiče za implementaciju
- **Obuhvat najboljih praksi**: Potvrđena je sveobuhvatna pokrivenost provjere autentičnosti, autorizacije, prijetnji specifičnih za AI, sigurnosti lanca opskrbe i poslovnih obrazaca

## 6. listopada 2025.

### Proširenje odjeljka Početak rada – napredno korištenje poslužitelja i jednostavna provjera autentičnosti

#### Napredno korištenje poslužitelja (03-GettingStarted/10-advanced)
- **Dodano novo poglavlje**: Predstavljen je sveobuhvatan vodič za napredno korištenje poslužitelja MCP, koji obuhvaća uobičajene i niskorazinske arhitekture poslužitelja.
  - **Uobičajeni i niskorazinski poslužitelj**: Detaljna usporedba i primjeri koda u Pythonu i TypeScriptu za oba pristupa.
  - **Dizajn temeljen na rukovateljima**: Objašnjenje upravljanja alatima/resursima/i upitima temeljenog na rukovateljima za skalabilne i fleksibilne implementacije poslužitelja.
  - **Praktični obrasci**: Scenariji iz stvarnog svijeta u kojima su niskorazinski obrasci poslužitelja korisni za napredne značajke i arhitekturu.

#### Jednostavna provjera autentičnosti (03-GettingStarted/11-simple-auth)
- **Dodano novo poglavlje**: Vodič korak po korak za implementaciju jednostavne provjere autentičnosti na poslužiteljima MCP.
  - **Koncepti provjere autentičnosti**: Jasno objašnjenje razlike između provjere autentičnosti i autorizacije te rukovanja vjerodajnicama.
  - **Implementacija osnovne provjere autentičnosti**: Obrasci provjere autentičnosti temeljeni na međuopremi u Pythonu (Starlette) i TypeScriptu (Express), s primjerima koda.
  - **Napredovanje prema naprednoj sigurnosti**: Smjernice za početak s jednostavnom provjerom autentičnosti i napredovanje prema OAuthu 2.1 i RBAC-u, uz reference na napredne sigurnosne module.

Ovi dodaci pružaju praktične smjernice za izradu robusnijih, sigurnijih i fleksibilnijih implementacija poslužitelja MCP te povezuju temeljne koncepte s naprednim produkcijskim obrascima.

## 29. rujna 2025.

### Laboratoriji za integraciju baze podataka s poslužiteljem MCP – sveobuhvatan praktični obrazovni put

#### 11-MCPServerHandsOnLabs – novi cjeloviti kurikulum za integraciju baze podataka
- **Cjelovit obrazovni put s 13 laboratorijskih vježbi**: Dodali smo sveobuhvatan praktični kurikulum za izradu produkcijski spremnih poslužitelja MCP s integracijom baze podataka PostgreSQL
  - **Implementacija iz stvarnog svijeta**: Primjer upotrebe za analitiku maloprodaje Zava koji prikazuje obrasce poslovne razine
  - **Strukturirani napredak u učenju**:
    - **Laboratorijske vježbe 00–03: Osnove** – Uvod, osnovna arhitektura, sigurnost i višestanarska podrška, postavljanje okruženja
    - **Laboratorijske vježbe 04–06: Izrada poslužitelja MCP** – Dizajn baze podataka i sheme, implementacija poslužitelja MCP, razvoj alata  
    - **Laboratorijske vježbe 07–09: Napredne značajke** – Integracija semantičkog pretraživanja, testiranje i otklanjanje pogrešaka, integracija s VS Codeom
    - **Laboratorijske vježbe 10–12: Produkcija i najbolje prakse** – Strategije implementacije, nadzor i observabilnost, najbolje prakse i optimizacija
  - **Poslovne tehnologije**: Okvir FastMCP, PostgreSQL s pgvectorom, ugrađivanja Azure OpenAI, Azure Container Apps, Application Insights
  - **Napredne značajke**: Sigurnost na razini retka (RLS), semantičko pretraživanje, pristup podacima za više stanara, vektorska ugrađivanja, nadzor u stvarnom vremenu

#### Standardizacija terminologije – pretvorba modula u laboratorijske vježbe
- **Sveobuhvatno ažuriranje dokumentacije**: Sustavno su ažurirane sve datoteke README u mapi 11-MCPServerHandsOnLabs kako bi se umjesto izraza „Modul” upotrebljavao izraz „Laboratorijska vježba”
  - **Zaglavlja odjeljaka**: U svih 13 laboratorijskih vježbi „What This Module Covers” promijenjeno je u „What This Lab Covers”
  - **Opisi sadržaja**: U cijeloj dokumentaciji „This module provides...” promijenjeno je u „This lab provides...”
  - **Ciljevi učenja**: „By the end of this module...” promijenjeno je u „By the end of this lab...” 
  - **Navigacijske poveznice**: Sve reference „Module XX:” u unakrsnim referencama i navigaciji promijenjene su u „Lab XX:”
  - **Praćenje dovršetka**: „After completing this module...” promijenjeno je u „After completing this lab...”
  - **Tehničke reference su sačuvane**: Sačuvane su reference na Python module u konfiguracijskim datotekama (npr. `"module": "mcp_server.main"`)

#### Poboljšanje vodiča za učenje (study_guide.md)
- **Vizualna mapa kurikuluma**: Dodana je nova sekcija „11. Database Integration Labs” s vizualizacijom sveobuhvatne strukture laboratorijskih vježbi
- **Struktura repozitorija**: Broj glavnih odjeljaka povećan je s deset na jedanaest, uz detaljan opis odjeljka 11-MCPServerHandsOnLabs
- **Smjernice za obrazovni put**: Poboljšane su navigacijske upute tako da obuhvaćaju odjeljke 00–11
- **Obuhvat tehnologija**: Dodani su detalji o integraciji FastMCP-a, PostgreSQL-a i usluga Azurea
- **Ishodi učenja**: Naglašen je razvoj poslužitelja spremnih za produkciju, obrasci integracije baza podataka i poslovna sigurnost

#### Poboljšana struktura glavnog README-ja
- **Terminologija temeljena na laboratorijskim vježbama**: Glavni README.md u mapi 11-MCPServerHandsOnLabs ažuriran je tako da dosljedno upotrebljava strukturu „Laboratorijska vježba”
- **Organizacija obrazovnog puta**: Jasan napredak od temeljnih koncepata, preko napredne implementacije, do implementacije u produkciji
- **Usmjerenost na stvarni svijet**: Naglasak na praktičnom učenju uz obrasce i tehnologije poslovne razine

### Poboljšanja kvalitete i dosljednosti dokumentacije
- **Naglasak na praktičnom učenju**: U cijeloj je dokumentaciji dodatno istaknut praktični pristup temeljen na laboratorijskim vježbama
- **Usmjerenost na poslovne obrasce**: Istaknute su implementacije spremne za produkciju i sigurnosna pitanja na poslovnoj razini
- **Integracija tehnologija**: Sveobuhvatan prikaz suvremenih usluga Azurea i obrazaca integracije AI-ja
- **Napredovanje u učenju**: Jasan, strukturiran put od osnovnih koncepata do implementacije u produkciji

## 26. rujna 2025.

### Poboljšanje studija slučaja – integracija s GitHub MCP Registryjem

#### Studije slučaja (09-CaseStudy/) – Usmjerenost na razvoj ekosustava
- **README.md**: Znatno proširenje uz sveobuhvatnu studiju slučaja o GitHub MCP Registryju
  - **Studija slučaja GitHub MCP Registryja**: Nova sveobuhvatna studija slučaja o pokretanju GitHub MCP Registryja u rujnu 2025.
    - **Analiza problema**: Detaljno razmatranje izazova povezanih s fragmentiranim otkrivanjem i implementacijom poslužitelja MCP
    - **Arhitektura rješenja**: GitHubov pristup centraliziranog registra s instalacijom u VS Codeu jednim klikom
    - **Poslovni učinak**: Mjerljiva poboljšanja uključivanja razvojnih inženjera i produktivnosti
    - **Strateška vrijednost**: Usmjerenost na modularnu implementaciju agenata i interoperabilnost među alatima
    - **Razvoj ekosustava**: Pozicioniranje kao temeljne platforme za agentnu integraciju
  - **Poboljšana struktura studija slučaja**: Svih sedam studija slučaja ažurirano je dosljednim oblikovanjem i sveobuhvatnim opisima
    - Azure AI Travel Agents: naglasak na orkestraciji više agenata
    - Azure DevOps Integration: naglasak na automatizaciji radnih procesa
    - Real-Time Documentation Retrieval: implementacija klijenta konzole u Pythonu
    - Interactive Study Plan Generator: razgovorna web-aplikacija Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Sveobuhvatan zaključak**: Preoblikovani odjeljak zaključka koji ističe sedam studija slučaja koje obuhvaćaju više dimenzija implementacije MCP-a
    - Kategorizacija: poslovna integracija, orkestracija više agenata, produktivnost razvojnih inženjera
    - Razvoj ekosustava, obrazovne primjene
    - Poboljšani uvidi u arhitektonske obrasce, strategije implementacije i najbolje prakse
    - Naglasak na MCP-u kao zrelom protokolu spremnom za produkcijsku upotrebu

#### Ažuriranja vodiča za učenje (study_guide.md)
- **Vizualna mapa kurikuluma**: Ažurirana mentalna mapa koja uključuje GitHub MCP Registry u odjeljak Studije slučaja
- **Opis studija slučaja**: Opći opisi prošireni su u detaljan prikaz sedam sveobuhvatnih studija slučaja
- **Struktura repozitorija**: Ažuriran je odjeljak 10 kako bi odražavao sveobuhvatnu pokrivenost studija slučaja s konkretnim pojedinostima implementacije
- **Integracija dnevnika promjena**: Dodana je stavka od 26. rujna 2025. koja dokumentira dodavanje GitHub MCP Registryja i poboljšanja studija slučaja
- **Ažuriranja datuma**: Ažurirana je vremenska oznaka podnožja kako bi odražavala najnoviju reviziju (26. rujna 2025.)

### Poboljšanja kvalitete dokumentacije
- **Poboljšana dosljednost**: Standardizirano je oblikovanje i ustroj studija slučaja u svih sedam primjera
- **Sveobuhvatna pokrivenost**: Studije slučaja sada obuhvaćaju scenarije za poduzeća, produktivnost razvojnih inženjera i razvoj ekosustava
- **Strateško pozicioniranje**: Pojačan je naglasak na MCP-u kao temeljnoj platformi za implementaciju agentnih sustava
- **Integracija resursa**: Dodatni resursi ažurirani su tako da uključuju poveznicu na GitHub MCP Registry

## 15. rujna 2025.

### Proširenje naprednih tema – prilagođeni prijenosi i inženjerstvo konteksta

#### Prilagođeni prijenosi MCP-a (05-AdvancedTopics/mcp-transport/) – novi napredni vodič za implementaciju
- **README.md**: Cjelovit vodič za implementaciju prilagođenih mehanizama prijenosa za MCP
  - **Prijenos putem Azure Event Grid**: Sveobuhvatna implementacija prijenosa bez poslužitelja, utemeljena na događajima
    - C#, primjeri u TypeScriptu i Pythonu s integracijom Azure Functions
    - Obrasci arhitekture temeljeni na događajima za skalabilna MCP rješenja
    - Primatelji webhookova i obrada poruka temeljena na slanju
  - **Prijenos putem Azure Event Hubs**: Implementacija prijenosa za strujanje velikom propusnošću
    - Mogućnosti strujanja u stvarnom vremenu za scenarije s malom latencijom
    - Strategije particioniranja i upravljanje kontrolnim točkama
    - Grupiranje poruka i optimizacija performansi
  - **Obrasci poslovne integracije**: Arhitektonski primjeri spremni za produkcijsku upotrebu
    - Distribuirana MCP obrada u više instanci Azure Functions
    - Hibridne arhitekture prijenosa koje kombiniraju više vrsta prijenosa
    - Trajnost poruka, pouzdanost i strategije obrade pogrešaka
  - **Sigurnost i nadzor**: Integracija s Azure Key Vaultom i obrasci opažljivosti
    - Provjera autentičnosti upravljanim identitetom i pristup s najmanjim ovlastima
    - Telemetrija i nadzor performansi putem Application Insightsa
    - Prekidači strujnih krugova i obrasci otpornosti na pogreške
  - **Okviri za testiranje**: Sveobuhvatne strategije testiranja prilagođenih prijenosa
    - Testiranje jedinica pomoću testnih zamjena i okvira za simulaciju
    - Integracijsko testiranje pomoću Azure Test Containers
    - Razmatranja testiranja performansi i opterećenja

#### Inženjerstvo konteksta (05-AdvancedTopics/mcp-contextengineering/) – disciplina u nastajanju u području umjetne inteligencije
- **README.md**: Sveobuhvatan prikaz inženjerstva konteksta kao područja u nastajanju
  - **Temeljna načela**: Potpuna razmjena konteksta, svjesnost pri odlučivanju o radnjama i upravljanje prozorom konteksta
  - **Usklađenost s protokolom MCP**: Kako dizajn MCP-a odgovara na izazove inženjerstva konteksta
    - Ograničenja prozora konteksta i strategije postupnog učitavanja
    - Određivanje relevantnosti i dinamičko dohvaćanje konteksta
    - Obrada višemodalnog konteksta i sigurnosna razmatranja
  - **Pristupi implementaciji**: Jednonitne arhitekture u odnosu na arhitekture s više agenata
    - Tehnike razdvajanja konteksta u dijelove i određivanja prioriteta
    - Postupno učitavanje konteksta i strategije sažimanja
    - Pristupi slojevitom kontekstu i optimizacija dohvaćanja
  - **Okvir za mjerenje**: Pokazatelji u nastajanju za procjenu učinkovitosti konteksta
    - Razmatranja učinkovitosti unosa, performansi, kvalitete i korisničkog iskustva
    - Eksperimentalni pristupi optimizaciji konteksta
    - Metodologije analize neuspjeha i poboljšanja

#### Ažuriranja navigacije kurikulumom (README.md)
- **Poboljšani ustroj modula**: Ažurirana je tablica kurikuluma kako bi uključivala nove napredne teme
  - Dodano inženjerstvo konteksta (5.14) i prilagođeni prijenosi (5.15) unosi
  - Dosljedno oblikovanje i navigacijske poveznice u svim modulima
  - Ažurirani opisi odražavaju trenutačni opseg sadržaja

### Poboljšanja strukture direktorija
- **Standardizacija naziva**: Naziv "mcp transport" promijenjen je u "mcp-transport" radi dosljednosti s drugim mapama naprednih tema
- **Organizacija sadržaja**: Sve mape u 05-AdvancedTopics sada slijede dosljedan obrazac imenovanja (mcp-[topic])

### Poboljšanja kvalitete dokumentacije
- **Usklađenost sa specifikacijom MCP-a**: Sav novi sadržaj upućuje na trenutačnu specifikaciju MCP-a 2025-06-18
- **Primjeri na više jezika**: Sveobuhvatni primjeri koda u jeziku C#, TypeScriptu i Pythonu
- **Usmjerenost na poduzeća**: Obrasci spremni za produkcijsku upotrebu i integracija s oblakom Azure kroz cijeli sadržaj
- **Vizualna dokumentacija**: Dijagrami Mermaid za vizualizaciju arhitekture i tijeka

## 18. kolovoza 2025.

### Sveobuhvatno ažuriranje dokumentacije – standardi MCP-a 2025-06-18

#### Najbolje sigurnosne prakse za MCP (02-Security/) – potpuna modernizacija
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Potpuno prerađeno i usklađeno sa specifikacijom MCP-a 2025-06-18
  - **Obvezni zahtjevi**: Dodani su izričiti zahtjevi MUST/i MUST NOT iz službene specifikacije, uz jasne vizualne oznake
  - **12 temeljnih sigurnosnih praksi**: Popis od 15 stavki preustrojen je u sveobuhvatne sigurnosne domene
    - Sigurnost tokena i provjera autentičnosti uz integraciju vanjskog pružatelja identiteta
    - Upravljanje sesijama i sigurnost prijenosa s kriptografskim zahtjevima
    - Zaštita od prijetnji specifičnih za umjetnu inteligenciju uz integraciju Microsoft Prompt Shieldsa
    - Kontrola pristupa i dozvole uz načelo najmanjih ovlasti
    - Sigurnost sadržaja i nadzor uz integraciju Azure Content Safetya
    - Sigurnost lanca nabave uz sveobuhvatnu provjeru komponenti
    - Sigurnost OAutha i sprječavanje napada zbunjenog zamjenika uz implementaciju PKCE-a
    - Odgovor na incidente i oporavak uz automatizirane mogućnosti
    - Usklađenost i upravljanje uz regulatorno usklađivanje
    - Napredne sigurnosne kontrole uz arhitekturu nultog povjerenja
    - Integracija s Microsoftovim sigurnosnim ekosustavom uz sveobuhvatna rješenja
    - Kontinuirano unaprjeđivanje sigurnosti uz prilagodljive prakse
  - **Microsoftova sigurnosna rješenja**: Proširene smjernice za integraciju Prompt Shieldsa, Azure Content Safetya, Entra ID-a i GitHub Advanced Securityja
  - **Resursi za implementaciju**: Sveobuhvatne poveznice na resurse razvrstane u kategorije: službena dokumentacija MCP-a, Microsoftova sigurnosna rješenja, sigurnosni standardi i vodiči za implementaciju

#### Napredne sigurnosne kontrole (02-Security/) – implementacija za poduzeća
- **MCP-SECURITY-CONTROLS-2025.md**: Potpuna prerada s okvirom sigurnosti poslovne razine
  - **9 sveobuhvatnih sigurnosnih domena**: Osnovne kontrole proširene su u detaljan okvir za poduzeća
    - Napredna provjera autentičnosti i autorizacija uz integraciju s Microsoft Entra ID-om
    - Sigurnost tokena i kontrole protiv prosljeđivanja uz sveobuhvatnu provjeru valjanosti
    - Sigurnosne kontrole sesija sa zaštitom od otmice
    - Sigurnosne kontrole specifične za umjetnu inteligenciju sa zaštitom od ubrizgavanja upita i trovanja alatima
    - Sprječavanje napada zbunjenog zamjenika uz sigurnost OAuth proxyja
    - Sigurnost izvršavanja alata uz izolirano okruženje i izolaciju
    - Sigurnosne kontrole lanca nabave s provjerom ovisnosti
    - Kontrole nadzora i otkrivanja uz integraciju sa SIEM-om
    - Odgovor na incidente i oporavak uz automatizirane mogućnosti
  - **Primjeri implementacije**: Dodani su detaljni blokovi konfiguracije YAML i primjeri koda
  - **Integracija Microsoftovih rješenja**: Sveobuhvatna pokrivenost sigurnosnih usluga Azurea, GitHub Advanced Securityja i upravljanja identitetima u poduzećima

#### Sigurnost naprednih tema (05-AdvancedTopics/mcp-security/) – implementacija spremna za produkcijsku upotrebu
- **README.md**: Potpuno prerađeno za implementaciju sigurnosti u poduzećima
  - **Usklađenost s trenutačnom specifikacijom**: Ažurirano prema specifikaciji MCP-a 2025-06-18 s obveznim sigurnosnim zahtjevima
  - **Poboljšana provjera autentičnosti**: Integracija s Microsoft Entra ID-om uz sveobuhvatne primjere za .NET i Java Spring Security
  - **Integracija sigurnosti umjetne inteligencije**: Implementacija Microsoft Prompt Shieldsa i Azure Content Safetya s detaljnim primjerima u Pythonu
  - **Napredno ublažavanje prijetnji**: Sveobuhvatni primjeri implementacije za
    - Sprječavanje napada zbunjenog zamjenika uz PKCE i provjeru korisničke privole
    - Sprječavanje prosljeđivanja tokena uz provjeru publike i sigurno upravljanje tokenima
    - Sprječavanje otmice sesije uz kriptografsko povezivanje i analizu ponašanja
  - **Integracija sigurnosti za poduzeća**: Nadzor putem Azure Application Insightsa, cjevovodi za otkrivanje prijetnji i sigurnost lanca nabave
  - **Kontrolni popis za implementaciju**: Jasno su razlučene obvezne i preporučene sigurnosne kontrole te prednosti Microsoftova sigurnosnog ekosustava

### Kvaliteta dokumentacije i usklađenost sa standardima
- **Reference na specifikaciju**: Sve reference ažurirane su tako da upućuju na trenutačnu specifikaciju MCP-a 2025-06-18
- **Microsoftov sigurnosni ekosustav**: Proširene smjernice za integraciju kroz svu sigurnosnu dokumentaciju
- **Praktična implementacija**: Dodani su detaljni primjeri koda u .NET-u, Javi i Pythonu s obrascima za poduzeća
- **Organizacija resursa**: Sveobuhvatna kategorizacija službene dokumentacije, sigurnosnih standarda i vodiča za implementaciju
- **Vizualni pokazatelji**: Jasno označavanje obveznih zahtjeva i preporučenih praksi


#### Temeljni koncepti (01-CoreConcepts/) – potpuna modernizacija
- **Ažuriranje verzije protokola**: Ažurirano tako da se navodi trenutačna specifikacija MCP-a 2025-06-18 s verzioniranjem prema datumu (format GGGG-MM-DD)
- **Dorada arhitekture**: Poboljšani opisi hostova, klijenata i poslužitelja odražavaju trenutačne obrasce arhitekture MCP-a
  - Hostovi su sada jasno definirani kao AI aplikacije koje koordiniraju više veza MCP klijenata
  - Klijenti su opisani kao priključci protokola koji održavaju odnos jedan-na-jedan s poslužiteljima
  - Opisi poslužitelja prošireni su scenarijima lokalne i udaljene implementacije
- **Preustroj primitiva**: Potpuna prerada primitiva poslužitelja i klijenta
  - Primitivi poslužitelja: resursi (izvori podataka), upiti (predlošci), alati (izvršive funkcije) s detaljnim objašnjenjima i primjerima
  - Primitivi klijenta: uzorkovanje (dovršavanja LLM-a), prikupljanje informacija (unos korisnika), zapisivanje (otklanjanje pogrešaka/nadzor)
  - Ažurirano uz trenutačne obrasce otkrivanja (`*/list`), dohvaćanja (`*/get`)i izvršavanja (`*/call`) metoda
- **Arhitektura protokola**: Uveden je dvoslojni arhitekturni model
  - Podatkovni sloj: temelj JSON-RPC 2.0 s upravljanjem životnim ciklusom i primitivima
  - Transportni sloj: STDIO (lokalni) i Streamable HTTP sa SSE-om (udaljeni) mehanizmi prijenosa
- **Sigurnosni okvir**: Sveobuhvatna sigurnosna načela, uključujući izričitu privolu korisnika, zaštitu privatnosti podataka, sigurnost izvršavanja alata i sigurnost transportnog sloja
- **Obrasci komunikacije**: Ažurirane su poruke protokola kako bi prikazivale tijekove inicijalizacije, otkrivanja, izvršavanja i obavijesti
- **Primjeri koda**: Osvježeni primjeri na više jezika (.NET, Java, Python, JavaScript) kako bi odražavali trenutačne obrasce MCP SDK-a

#### Sigurnost (02-Security/) – sveobuhvatna sigurnosna obnova  
- **Usklađenost sa standardima**: Potpuna usklađenost sa sigurnosnim zahtjevima specifikacije MCP-a 2025-06-18
- **Razvoj provjere autentičnosti**: Dokumentiran je prijelaz s prilagođenih OAuth poslužitelja na delegiranje vanjskim pružateljima identiteta (Microsoft Entra ID)
- **Analiza prijetnji specifičnih za umjetnu inteligenciju**: Proširena pokrivenost suvremenih vektora napada na AI
  - Detaljni scenariji napada ubrizgavanjem upita sa stvarnim primjerima
  - Mehanizmi trovanja alatima i obrasci napada „rug pull”
  - Trovanje prozora konteksta i napadi zbunjivanjem modela
- **Microsoftova sigurnosna rješenja za AI**: Sveobuhvatna pokrivenost Microsoftova sigurnosnog ekosustava
  - AI Prompt Shields s naprednim tehnikama otkrivanja, isticanja i razdjelnika
  - Obrasci integracije s Azure Content Safetyjem
  - GitHub Advanced Security za zaštitu lanca nabave
- **Napredno ublažavanje prijetnji**: Detaljne sigurnosne kontrole za
  - otmicu sesije, uz scenarije napada specifične za MCP i zahtjeve za kriptografske ID-jeve sesija
  - probleme zbunjenog zamjenika u MCP proxy scenarijima, uz izričite zahtjeve za privolu
  - ranjivosti prosljeđivanja tokena uz obvezne kontrole provjere valjanosti
- **Sigurnost lanca nabave**: Proširena pokrivenost lanca nabave za AI, uključujući temeljne modele, usluge ugradnji, pružatelje konteksta i API-je trećih strana
- **Temeljna sigurnost**: Poboljšana integracija s obrascima sigurnosti za poduzeća, uključujući arhitekturu nultog povjerenja i Microsoftov sigurnosni ekosustav
- **Organizacija resursa**: Sveobuhvatne poveznice na resurse razvrstane prema vrsti (Službena dokumentacija, standardi, istraživanja, Microsoftova rješenja, vodiči za implementaciju)

### Poboljšanja kvalitete dokumentacije
- **Strukturirani ciljevi učenja**: Poboljšani ciljevi učenja s konkretnim ishodima koje je moguće ostvariti 
- **Unakrsne reference**: Dodane su poveznice između povezanih tema iz područja sigurnosti i temeljnih koncepata
- **Aktualne informacije**: Sve reference na datume i poveznice na specifikaciju ažurirane su prema trenutačnim standardima
- **Smjernice za implementaciju**: U oba odjeljka dodane su konkretne smjernice za implementaciju koje je moguće primijeniti

## 16. srpnja 2025.

### Poboljšanja README-ja i navigacije
- Potpuno je redizajnirana navigacija kurikulumom u README.md
- Zamijenjene su `<details>` oznake pristupačnijim formatom temeljenim na tablicama
- Stvorene su alternativne mogućnosti rasporeda u novoj mapi "alternative_layouts"
- Dodani su primjeri navigacije u obliku kartica, kartica s oznakama i harmonike
- Ažuriran je odjeljak o strukturi repozitorija tako da obuhvaća sve najnovije datoteke
- Poboljšan je odjeljak "Kako se služiti ovim kurikulumom" jasnim preporukama
- Ažurirane su poveznice na specifikaciju MCP-a tako da vode na ispravne URL-ove
- Dodano je poglavlje o inženjerstvu konteksta (5.14) u strukturu kurikuluma

### Ažuriranja vodiča za učenje
- Vodič za učenje temeljito je prerađen kako bi bio usklađen s trenutačnom strukturom repozitorija
- Dodani su novi odjeljci o MCP klijentima i alatima te popularnim MCP poslužiteljima
- Vizualna mapa kurikuluma ažurirana je tako da točno prikazuje sve teme
- Poboljšani su opisi naprednih tema kako bi obuhvatili sva specijalizirana područja
- Odjeljak Studije slučaja ažuriran je tako da odražava stvarne primjere
- Dodan je ovaj sveobuhvatni dnevnik promjena

### Doprinosi zajednice (06-CommunityContributions/)
- Dodane su detaljne informacije o MCP poslužiteljima za generiranje slika
- Dodan je sveobuhvatan odjeljak o korištenju Claudea u VSCodeu
- Dodane su upute za postavljanje i korištenje terminalskog klijenta Cline
- Odjeljak o MCP klijentima ažuriran je tako da obuhvaća sve popularne klijente
- Primjeri doprinosa poboljšani su točnijim uzorcima koda

### Napredne teme (05-AdvancedTopics/)
- Sve mape specijaliziranih tema organizirane su dosljednim nazivima
- Dodani su materijali i primjeri za inženjerstvo konteksta
- Dodana je dokumentacija o integraciji agenata Foundry
- Poboljšana je dokumentacija o sigurnosnoj integraciji s Entra ID-om

## 11. lipnja 2025.

### Početno stvaranje
- Objavljena prva verzija kurikuluma MCP za početnike
- Stvorena osnovna struktura za svih 10 glavnih odjeljaka
- Implementirana vizualna karta kurikuluma za navigaciju
- Dodani početni ogledni projekti u više programskih jezika

### Početak rada (03-GettingStarted/)
- Stvoreni prvi primjeri implementacije poslužitelja
- Dodane smjernice za razvoj klijenata
- Uključene upute za integraciju LLM klijenta
- Dodana dokumentacija za integraciju s VS Codeom
- Implementirana podrška za događaje koje šalje poslužitelj (SSE) u primjerima poslužitelja

### Osnovni koncepti (01-CoreConcepts/)
- Dodano detaljno objašnjenje arhitekture klijent-poslužitelj
- Stvorena dokumentacija o ključnim komponentama protokola
- Dokumentirani obrasci razmjene poruka u MCP-u

## 23. svibnja 2025.

### Struktura repozitorija
- Repozitorij je inicijaliziran osnovnom strukturom mapa
- Stvorene datoteke README za svaki veći odjeljak
- Postavljena infrastruktura za prevođenje
- Dodane slikovne datoteke i dijagrami

### Dokumentacija
- Stvorena početna datoteka README.md s pregledom kurikuluma
- Dodani CODE_OF_CONDUCT.md i SECURITY.md
- Postavljena datoteka SUPPORT.md sa smjernicama za dobivanje pomoći
- Stvorena preliminarna struktura vodiča za učenje

## 15. travnja 2025.

### Planiranje i okvir
- Početno planiranje kurikuluma MCP za početnike
- Definirani ciljevi učenja i ciljana publika
- Skicirana struktura kurikuluma od 10 odjeljaka
- Razvijen konceptualni okvir za primjere i studije slučaja
- Stvoreni početni prototipovi primjera za ključne koncepte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->