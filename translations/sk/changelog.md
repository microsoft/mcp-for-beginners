# Záznam zmien: učebné osnovy MCP pre začiatočníkov

Tento dokument zaznamenáva všetky významné zmeny učebných osnov Model Context Protocol (MCP) pre začiatočníkov. Zmeny sú uvedené v obrátenom chronologickom poradí (najnovšie zmeny sú prvé).

## 10. decembra 2026

### Aktualizácia nástrojov, príkladov modelov a závislostí

- Pridané voliteľné [cvičenie na vyhľadávanie v lokálnom kóde](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  s využitím dočasného repozitára a klienta a servera Python komunikujúcich cez štandardný vstup a výstup. Cvičenie
  vysvetľuje oprávnenia procesov, lokálne vyrovnávacie pamäte a sprístupnenie údajov modelu.
- Aktualizované aktuálne pokyny a spustiteľné príkazy pre Inspector na opravenú verziu
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Staršej verzie 2.17.0 sa týka
  [bezpečnostné upozornenie upstream projektu](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historické záznamy o overení zachovávajú verzie, ktoré sa pri nich testovali.
- Príklady so zastaranými modelmi v konfigurácii Foundry Toolbox
  a v [lekcii o priamom generovaní](./05-AdvancedTopics/mcp-sampling/README.md)
  nahradené modelom `gpt-5.6-sol`. Ukážka generovania používa úroveň uvažovania v Responses API
  namiesto teploty a vysvetľuje limity výstupných tokenov.
- Aktualizované závislosti OpenAI, httpx2 a Azure Identity v dotknutých ukážkach.
  Modul 10 teraz kontroluje konzistentnosť súboru lockfile a v CI overuje nemenné inštalácie pomocou `uv` a inštalácie pomocou
  s kontrolou hašov `pip` .
- Závislosť modulu 11 `httpx2` pripnutá na `2.17.1`, ktorá je kompatibilná s jeho zdokumentovaným
  runtime prostredím Python 3.13, a pridaná závislosť `aiohttp`, ktorú vyžaduje asynchrónne Azure Identity.
- Opravené odkazy v [C# klientskej lekcii](./03-GettingStarted/02-client/README.md)
  na oficiálne príklady promptov a zdrojov.

## 5. decembra 2026

### Riešenie zistení týkajúcich sa pripravenosti na verejné použitie

- Aktualizované nemenné prepísanie závislosti `cross-spawn` na commit upstream vydania 7.1.1
  a obnovené dotknuté súbory npm lockfile v súvislosti s
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Tým sa nahrádza predchádzajúce zmiernenie pomocou verzie 7.1.0 pre novo zverejnené upozornenie;
  datovaný záznam o migrácii zostáva nezmenený.
- Pred preposlaním požiadaviek poskytovateľovi sa odstraňujú neschválené vlastnosti baggage
  a na oboch lokálnych tokenových koncových bodoch sa odmieta použitie viacerých metód autentifikácie
  klienta. Opravy pokrývajú regresné testy v Pythone a TypeScripte.
- Aktualizovaná šablóna spoločnosti Microsoft na hlásenie bezpečnostných problémov a nastavené ignorovanie lokálnych
  variantov prostredia, vnorených výstupov zostavenia a vyrovnávacích pamätí pytest pri zachovaní
  šablón prostredia.
- Zo správy zdrojového kódu odstránené tri vygenerované súbory MCP Apps. Pokyny k ukážke
  teraz pred spustením zostavia balík jej používateľského rozhrania; čisté zostavenie a
  test zdroja využívajúci SDK znovu vygenerujú požadovaný výstup.
- Opravené aktuálne súhrny zhody, aktualizované dôkazy o CI ukážok v súbore README
  podľa najnovšieho behu hlavnej vetvy s výsledkom 37/37 a nahradené dva nefunkčné ciele odznakov Watch
  a Star. Skoršie datované výsledky auditov zostávajú nezmenené.

### Dokončenie brány zhody klienta/servera

- Pridaný ovládač Python SDK obmedzený na loopback pre všetkých 32 požadovaných upstream scenárov klienta
  bez základného zoznamu zlyhaní a zachované záznamy komunikácie pre jednotlivé scenáre.
- Pridaný negatívny klient, ktorý musí zlyhať pri konkrétnej kontrole chýbajúcich metadát.
  Testy spúšťača odmietajú chýbajúce dôkazy, neočakávané úspechy a nesúvisiace zlyhania.
- Opravené ukladanie odpovedí na odber do vyrovnávacej pamäte v kanonickej bráne Python a pridané
  metadáta identity repliky. Štyri kontroly teraz prechádzajú, čím sa základný počet zlyhaní znížil z
  34 na 30; zostávajúce nedostatky sú výslovne uvedené, nejde o tvrdenie o úplnej zhode.
- Následná oprava hodnoty Origin pre loopback znižuje tento základný počet na 29 kontrol,
  z ktorých každá je označená `not implemented in lesson scope`. Samostatný referenčný
  testovací prípravok prechádza 37/37 požadovanými scenármi servera bez základného zoznamu zlyhaní; jeho
  výsledok nepotvrdzuje zhodu ukážky v lekcii o košíku.
- Aktualizovaná [dokumentácia brány](./.github/conformance/README.md), lekcia
  o testovaní, matica schopností a implementačná správa. Tým sa nahrádza
  skoršie tvrdenie o bráne iba pre server; historické výsledky zostávajú v histórii Git.

### Zachovanie datovaných dôkazov o vzdialenej interoperabilite

- Pridané [pozorovania komunikácie s Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  odmietnutý júlový zisťovací pokus a samostatné, explicitne nadviazané staršie pripojenie,
  ktoré dohodlo verziu 2025-06-18 a vypísalo nástroje. Bez volaní nástrojov a prihlasovacích údajov.
- Pridaný voliteľný pozorovateľ a päť offline testov, ktoré odmietajú tichý prechod na staršiu verziu,
  rozlišujú zlyhania autorizácie a bránia tomu, aby sa starší katalóg
  označoval za júlový dôkaz. CI ukážok ich tiež spúšťa pri zmene záznamu.
- Aktualizovaná matica schopností a implementačná správa pri zachovaní
  upozornení týkajúcich sa hostovaného koncového bodu Foundry a pozorovania z 3. decembra.

## 4. decembra 2026

### Odstránenie nedostatkov pre produkčné nasadenie v podklade na rozhodovanie

- Pridané praktické cvičenia, každé s lokálnymi testovacími prípravkami a negatívnymi testami:
  - [Trvalé úlohy](./05-AdvancedTopics/mcp-tasks/README.md): voliteľné,
    perzistentné identifikátory, vstup `tasks/update` , zámer zrušenia a
    odmietnutie iného volajúceho.
  - [Politika brány](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    kontrola smerovania a hlavičiek `Mcp-Param-*` oproti telu, zvýšenie rozsahu oprávnení
    a kontext trasovania W3C.
  - [Voliteľná lekcia o podnikovej autentifikácii](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegovanie používateľa, prihlasovacie údaje klienta a výmena EMA ID-JAG s
    tromi odlišnými cieľovými príjemcami.
  - [Objavenie neznamená dôveru](./06-CommunityContributions/discover-vs-trust/README.md):
    lokálne overenie pomocou `server.json` , rozšírenia Beta označené podľa fázy a
    voliteľná lekcia Skills, ktorá porovnáva dôveryhodnú zručnosť so zmenenou.
  - [Migrácia novembrového partnera](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    staré a nové záznamy, zlyhanie pri tichom prechode na staršiu verziu a migračná karta
    pre každý jazyk. Riešenia v jazykoch Python, TypeScript, C#, Rust a Java používajú
    rovnakých nemenných partnerov s vlastnými SDK a každé dokazuje, že chyba oprávnenia
    nikdy nespôsobí výber staršej revízie.
  - [Dve skutočné repliky](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    a [návrh nástrojov](./08-BestPractices/tool-design/README.md).
- Rozšírené existujúce lekcie:
  - Lekcia 3.18 získava postup súhlasu v režime URL.
  - Lekcia 3.19 získava deduplikáciu na úrovni aplikácie a záznamník komunikácie.
  - Lekcia 5.4 teraz začína explicitnými argumentmi, URI zdrojov a autorizáciou.
  - Lekcia 5.6 je premenovaná na „Priame volanie modelu“.
  - Vety o životnom cykle v lekciách 3.2 a 3.13 už netvrdia, že existuje univerzálna prvá
    požiadavka.
- Základná lekcia o bezstavovej komunikácii prenesená do jazykov Java a Rust a lekcia
  o viacnásobných výmenách požiadaviek prenesená do jazyka Java. Všetkých päť jazykov teraz v CI ukážok
  prehráva jeden spoločný záznam komunikácie.
- Zistené, že `serveStdio` v TypeScript SDK 2.4.0 prestáva kontrolovať verziu protokolu
  po prvej modernej požiadavke. Bezstavová základná ukážka v TypeScripte
  pridáva označenú kontrolu každej požiadavky, ktorá vracia `-32022`, a
  [migračná karta pre TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  vysvetľuje prečo.
- Aktualizované ukážky a testy v C# z verzie `ModelContextProtocol` 2.4.0 na 2.4.1.
- Pridaný upstream pracovný postup overovania zhody pripnutý na
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Spúšťa server z lekcie 3.17
  oproti zaznamenanému základnému zoznamu známych zlyhaní, vyžaduje, aby testovací
  server prešiel všetkými požadovanými scenármi, a aby zámerne chybný
  server neprešiel kontrolami verzie.
- Aktualizované `AGENTS.md`: rozsah 00–12, datovaná matica SDK a
  rozlíšenie medzi výsledkami Inspector, obnovy balíkov a overovania zhody.
- Pridané porty pre TypeScript pre
  [cvičenie o vyrovnávacej pamäti](./04-PracticalImplementation/caching/typescript/README.md),
  cvičenie o [politike brány](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  a základný kontrakt
  [voliteľnej lekcie o podnikovej autentifikácii](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Každý z nich sa spúšťa v CI ukážok.
- Pridané zachytené záznamy do [streamovania v reálnom čase](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  a do témy [sidecar komponentov pre spoľahlivosť](./08-BestPractices/reliability-sidecars/README.md):
  „opýtaj sa znova neskôr“, „povedz mi, keď sa katalóg zmení“ a „povedz mi, ako táto
  požiadavka prebieha“ vedľa seba, každý s jedným záznamom zlyhania.
- Pridaná [matica schopností](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  ktorá pri každej bunke jazyka uvádza dôkaz alebo dôvod označený UNVERIFIED.

### Pridanie cvičení o odberoch a vyrovnávacej pamäti

- Pridaná [lekcia 3.19](./03-GettingStarted/19-subscriptions/README.md) v
  Pythone: stream `subscriptions/listen` s filtrom zdrojov, potvrdený filter
  a ID odberu, vyprázdnenie vyrovnávacej pamäte pri `ResourceUpdated`,
  riadnom ukončení servera a opätovné počúvanie s novým načítaním, pretože zmeškané
  udalosti sa neprehrávajú. V CI sa spúšťa osem testov SDK vrátane náhleho
  EOF na transportnej vrstve, nového pripojenia, zosúladenia neaktuálnej vyrovnávacej pamäte a aktualizácií po obnovení.
- Pridané [cvičenie o vyrovnávacej pamäti](./04-PracticalImplementation/caching/README.md) do
  modulu 4: pokyny `ttlMs` a `cacheScope` , režimy vyrovnávacej pamäte `use`/`refresh`/`bypass` ,
  odstránenie neaktuálneho kurzora a rozdelené zdieľané úložiská. Súkromné oblasti
  vyrovnávacej pamäte zahŕňajú overené prihlasovacie údaje a platný kontext autorizácie,
  nielen ID používateľa. Regresné testy pokrývajú obmedzenie rozsahov oprávnení, rotáciu tokenov,
  zmeny politík a zmeny tenanta pre ten istý subjekt.
- Opravený záznam správ Inspector (príklad začínajúci zisťovaním, nie
  povinný handshake), poznámky ku `ping` a zisťovaniu v klientskej lekcii, požiadavky na
  v `_meta` bezpečnostnej lekcii a opatrenia na posilnenie OAuth a
  formulácia o obnovení odberu a fázach rozšírení v príručke z 28. júla 2026.
  Osvedčené postupy teraz uvádzajú typ výsledku `task` z rozšírenia Tasks.

### Preposielanie požiadaviek po častiach cez novú bránu

- Opravený problém, pri ktorom brána v TypeScripte z lekcie 3.17 vracala HTTP 500 pre platné
  požiadavky prenášané po častiach. Pred preposlaním tela uloženého do vyrovnávacej pamäte sa teraz odstraňuje
  prichádzajúca hlavička transfer-encoding. Testy medzi replikami teraz posielajú takéto požiadavky priamo
  cez bránu každého jazyka bez testovacieho záznamníka.

### Oprava závislosti nových ukážok na spúšťanie procesov

- Tranzitívna závislosť `cross-spawn` oboch nových ukážok v TypeScripte pripnutá na
  overený commit upstream vydania 7.1.0 v súlade s existujúcimi ukážkami.
  Tým sa opravuje [injekcia príkazov cez dávkové súbory Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  a [injekcia argumentov v systéme Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  bez zmeny pripnutých verzií MCP SDK.

### Pridanie ukážok elicitačnej interakcie s viacerými výmenami

- Pridaná [lekcia 3.18](./03-GettingStarted/18-multi-round-trip/README.md) v jazykoch
  Python, TypeScript a C#: výber štýlu bez citlivých údajov s explicitnými rozhodnutiami
  používateľa, chráneným stavom, novými ID pri opakovaní a presným vrátením stavu.
- Pridané kontroly schopností, prijatia/odmietnutia/zrušenia, nesprávneho vstupu, manipulácie, uplynutia platnosti,
  väzby na volajúceho/argumenty a opakovaného prehratia oproti skutočným serverom a
  klientom SDK. Náhľad je iba na čítanie; ochrana stavu nevynucuje jednorazové použitie.
- Nové lekcie o elicitácii a explicitnom kontexte sú prepojené z
  [poznámky o náhrade Sampling](./03-GettingStarted/14-sampling/README.md).
  Príklady s priamym poskytovateľom zostávajú odporúčanou náhradou na generovanie.

### Pridanie moderných bezstavových ukážok

- Pridaná [lekcia 3.17](./03-GettingStarted/17-stateless-core/README.md) v jazykoch Python,
  TypeScript a C#: skutočné zisťovanie, nezávislé metadáta požiadaviek, explicitné
  identifikátory košíka viazané na volajúceho, dokumenty na zozname povolených a dva prijímače SDK
  za bránou s rozdeľovaním požiadaviek metódou round-robin.
- Pridané testy komunikácie a klientov SDK na pokračovanie medzi replikami, vlastníctvo,
  konzistentnosť hlavičiek, chyby verzie a pokyny pre súkromnú vyrovnávaciu pamäť. Príklad používa
  výučbové identity na loopbacku a zdieľané úložisko v rámci procesu, nie produkčnú
  autentifikáciu ani distribuovanú perzistenciu.

### Oprava zraniteľných závislostí dotenv

- Riešenia modelového klienta a autentifikácie s obmedzeným rozsahom v Pythone aktualizované z
  `python-dotenv==1.2.1` na `1.2.2`, prvé opravené vydanie pre
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Upozornenie sa týka nasledovania symbolických odkazov pri prepisovaní `.env` ; tieto
  ukážky načítavajú súbory prostredia namiesto volania dotknutých zapisovacích API.
- Ďalšie dve upozornenia dotenv sa týkali manifestov lekcie 3.14 odstránených vo vrstve
  odstránenia. GitHub teraz označuje upozornenia 1602/1603 za opravené po tom, ako sa odstránenia
  dostali do predvolenej vetvy; neboli manuálne zamietnuté.

### Odstránenie neplatných samostatných ukážok MCP

- Odstránený osamotený výpis klienta Rust: jeho zastaraný životný cyklus a neexistujúcu
  cestu k súvisiacemu súboru nahrádza spustiteľný
  [moderný klient Rust](./03-GettingStarted/02-client/solution/rust/README.md).
- Odstránený samostatný kód Sampling z lekcie 3.14, produktové zadanie a
  duplicitné porovnanie priamych poskytovateľov. Sampling zostáva zastaraný aj
  v rámci MRTR; [čo ho nahradilo](./03-GettingStarted/14-sampling/README.md)
  odkazuje na klientov priamych poskytovateľov, priame generovanie a aktuálnu elicitáciu.
- Aktualizovaná navigácia a zaradenie ukážok do súborov ukážok&#46; Integrita pokračovania,
  vypršanie platnosti, väzba na volajúceho/a kontroly opakovaného prehratia zostávajú v testovacom príklade určenom iba na vyžiadanie; zastaraný payload Sampling nie je potrebný&#46;
  Zachovaná lekcia o
- tom, čo sa zmenilo [explicitnom kontexte a priamej generácii v module 05 a historické](./01-CoreConcepts/mcp-2026-07-28.md),
  záznamy nižšie&#46; Verzie SDK sa nezmenili a nepribudla žiadna nová ukážka kurikula&#46;
  Súbory prekladov sa neupravovali&#46; Presné odstránenia, náhradné odkazy,
- obmedzenia validácie a zdroje na opätovné generovanie sú zaznamenané v
  migračnom zázname
  [Audit migrácie ukážok MCP 2026&#45;07&#45;28](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit všetkých ukážok podľa

špecifikácie MCP z 2026&#45;07&#45;28 [zistil, že repozitár už používa cieľové súpravy SDK, takže migrácia je malá&#46; Úplný](https://modelcontextprotocol.io/specification/2026-07-28)
zoznam a výsledky sú v súbore
working
[mcp&#45;2026&#45;07&#45;28&#45;migration&#46;md/Databázový laboratórny server](./working/mcp-2026-07-28-migration.md).

- **už nevolá (`11-MCPServerHandsOnLabs/solution`)** zastaraného pomocníka SDK na zaznamenávanie protokolu&#46; Nástroj reportovania zaznamenáva sanitizovaný
  počet riadkov na stderr prostredníctvom modulu Pythonu
  , pretože funkcia Logging `logging` je v špecifikácii 2026&#45;07&#45;28 zastaraná&#46; Testy protokolu a anglický text laboratórnej úlohy
  boli aktualizované podľa toho a súprava teraz prechádza aj pri upozorneniach na zastaranie
  považovaných za chyby&#46;
  Server TypeScript stdio
- **má v popise balíka teraz uvedenú špecifikáciu 2026&#45;07&#45;28 namiesto 2025&#45;11&#45;25&#46; (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  Kód už používal moderný
  vstupný bod&#46; `serveStdio` Verzie SDK sa nezmenili; existujúce pevne nastavené verzie už zodpovedajú aktuálnym cieľom&#46;
- 3&#46; decembra 2026

## Záznamy za tento dátum sú uvedené od najnovšieho&#46;

Pokrytie Microsoft Foundry Toolbox

### fázy 1–3 (Zlúčené 3&#46; decembra 2026 ako tri nadväzujúce PR&#58;)

fáza 1
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fáza 2),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (a) fáza 3
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (, pričom každá nadväzuje na predchádzajúcu&#46;),
Vysvetlenie rozdielov medzi Foundry Toolkit, Toolbox a mostom MCP

- **v lekcii 3&#46;7 a** lekcii 5&#46;13&#46; Pridané vzájomne prepojené položky glosára pre Foundry Toolkit, Foundry
  Toolbox a most MCP, čím sa počet položiek v
  glosári
  [zvýšil na 45 termínov](./00-Introduction/glossary.md) Pridaná voliteľná lekcia 3&#46;16, (#1335).
- **Čo je Foundry Toolbox?
  [označená ako](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  Voliteľná – vyžaduje cloud *&#46; Uvádza nástroje toolboxu pomocou MCP*. Inspector a klienta Python, vysvetľuje, že
  neblokuje volanie na koncovom bode, a obsahuje kroky na vyčistenie&#46; Offline `require_approval=always`
  testy sú v
  ; živé spustenia `03-GettingStarted/tests/python/test_toolbox.py`so skutočným toolboxom sa nevykonali
  Pridaná voliteľná lekcia 5&#46;18, (#1336).
- **Hostovaný agent s Foundry Toolbox
  [označená ako](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  Voliteľná – vyžaduje cloud *iba s ukážkami Python a &#46;NET&#46; Volajúci*, požiada používateľa o súhlas pred použitím každého nástroja, ktorý ho vyžaduje, a odmietne volanie, ak nikto
  nemôže odpovedať&#46; Lekcia sa venuje aj pripínaniu verzií, vyhľadávaniu nástrojov a
  prihlasovaniu v mene používateľa, označuje funkcie Preview a obsahuje
  kroky na vyčistenie&#46; Offline testy schvaľovania sa spúšťajú v CI
  pomocou pytest pre Python a (testovacieho nástroja &#46;NET
  ; živé spustenia so skutočným toolboxom sa nevykonali)Obe lekcie sú v koreňovom súbore README,
  (#1337).
- **označené ako Voliteľné – vyžaduje cloud *, v študijnej príručke a v zoznamoch lekcií modulov 03 a 05&#46; Pri každom zázname*** sa uvádza, že lekcia vyžaduje platené
  zdroje Azure
  &#46; Register validácie ukážok (teraz obsahuje ukážku Python pre lekciu 3&#46;16 a projekty &#46;NET pre lekciu 5&#46;18; Dependabot kontroluje balíky NuGet v rámci)Validácia hlavnej vetvy
  (`.github/samples.json`) Pri
  revízii
  `05-AdvancedTopics`.
- **prešla:** validácia ukážok všetkých 31 úloh `main` &#58; jednej úlohy výberu a 30 úloh projektov ukážok `8c13e61`&#46; Patria sem
  [testy Python modulu 03, ktoré pokrývajú lekciu 3&#46;16, a úlohy Python a &#46;NET pre lekciu 5&#46;18&#46; Spustenie](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  CodeQL (úspešne dokončilo všetkých šesť jazykových analýz&#46; Spustenia validácie ukážok pre dva predchádzajúce)zlúčené revízie boli zrušené, pretože pracovný postup ruší prebiehajúce spustenie
  po príchode nového pushu&#46; Testy ukážok sa spúšťajú offline; nepoužili živý
  toolbox, zdroje Azure ani nasadený model&#46;
  [Kompatibilita Toolboxu s MCP](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  v tomto kurze nebola testovaná&#46; Sledovací problém,
  , bol
  uzavretý s poznámkou, že validácia sa bude riešiť s tímom Toolbox&#46;
  V tomto dokumente nie je zaznamenaný výsledok testu kompatibility&#46;
- Zmeny anglického zdrojového textu vyžadujú automatické opätovné preloženie vrátane nových `2026-07-28` súborov README lekcie a ukážky&#46; Vygenerované preklady a preložené obrázky
  sa neupravovali&#46;
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)Úvodná vzdelávacia cesta a aktuálny stav
  Zlúčené v PR
  až
- , po jednom
  PR pre každú oblasť&#46; Išlo prevažne o dokumentačné zmeny, ale štyri PR upravili aj
  kód, notebooky alebo testy

### uvedené nižšie

Prepracovaný koreňový súbor README [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
so zameraním na rýchly začiatok, vzdelávacie ciele, päťstupňovú [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)vzdelávaciu cestu, odhad úrovne a času a nevyhnutné predchádzajúce znalosti&#46;
Informácie o stave údržby boli presunuté z textu pre študentov do tohto
záznamu zmien a (správy o nápravných opatreniach).

- **Pridaný glosár** 42 základných termínov v
  a aktualizovaná
  študijná príručka
  o vzdelávacie cesty vrátane [zrýchlenej trasy](./REMEDIATION_REPORT.md).
- **00, 01, 03&#46;01, 03&#46;02, 03&#46;13, potom 02** s odhadmi času&#46;
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) Všetkých 13 modulov bolo upravených
  pre začiatočníkov s jasnejšími cieľmi, [požiadavkami a ďalšími krokmi&#46; V PR každého modulu sú uvedené zmenené anglické](./study_guide.md) zdrojové súbory&#46;
  Zmeny kódu a testov spolu s lekciami (Volania nástrojov navrhnuté modelom teraz vyžadujú schválenie v riešeniach klienta LLM) pre všetkých päť jazykov a lekcia MCP Apps označuje svoje ovládacie prvky
- **Riešenie simple&#45;auth v TypeScripte spracúva súbory tokenov v samostatnom (00-12)** module a obsahuje testy tokenov
  Pridaný test kalkulačky v Pythone
  a
- **test dokumentu databázového laboratória:**
  - Upravené dva notebooky modulu 05
    a aktualizovaný register validácie ukážok
    (#1332).
  - a jeho testy
    Validácia hlavnej vetvy (#1332).
  - Pri
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) revízii
    prešla
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - validácia ukážok všetkých 29 úloh (#1323) &#58; jednej úlohy výberu a 28 úloh projektov ukážok
    , a (`.github/samples.json`) spustenie CodeQL (#1332).
- **úspešne dokončilo všetkých šesť jazykových analýz&#46; Tieto počty sa týkajú iba uvedených pracovných postupov&#46;:** Nie sú dôkazom, že sa spustí každý úryvok z lekcie, a nepokrývajú živých `main` poskytovateľov, grafické nástroje ani asistenčné technológie, ochranu súkromia súborov tokenov vo Windowse `5fea3b7`ani uzavretie bezpečnostných upozornení&#46;
  [Zmeny anglického zdrojového textu vyžadujú automatické opätovné preloženie&#46; Od 2&#46; decembra neboli](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  zlúčené žiadne zmeny prekladov, takže preložené kópie môžu zaostávať za týmito (aktualizáciami&#46; Vygenerované preklady a preložené obrázky sa neupravovali&#46;)Migrácia MCP 2026&#45;07&#45;28, pokrytie CI a aktualizácie závislostí
  [Zlúčené 3&#46; decembra 2026 v PR](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  až
  Migrácia lekcií a ukážok prvej strany v moduloch 00–12
  na MCP
  &#58; bezstavové požiadavky,
- metadáta požiadaviek,
  a revidované usmernenia pre autorizáciu a zabezpečenie&#46; PR
  modulov&#58;

### , a

Nahradené zastarané alebo nepodporované príklady
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) vymyslených API, starších
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **vedľajších kanálov a nepodložených štatistických a súladových tvrdení** aktuálnymi spustiteľnými príkladmi&#46;
  `2026-07-28`Zlúčené aktualizácie závislostí pre jednotlivé moduly `server/discover`pre moduly 02, 03, 04 a
  `resultType`, a
  &#46; Úplná migrácia modulu 04 v [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)1301 nahrádza minimálnu aktualizáciu
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **1282&#46;** (Pridané pokrytie validácie ukážok a aktualizácií
  v) PR
  &#58; register ukážok, natívna validácia filtrovaná podľa ciest, vyhľadávanie manifestov a
- **pokrytie Dependabotom&#46; Pribudla aj** správa o nápravných opatreniach
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)Chýbajúce príkazy, nenulové kódy ukončenia a nenájdené testy spôsobia zlyhanie namiesto
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))preskočenia&#46;
  Zlúčené aktualizácie historických dokumentov #v #PR
- **Zlúčené bežné aktualizácie závislostí** 2&#46;1&#46;0 v
  [ukážke autorizácie CIMD #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281), Spring Boot starter parent 4&#46;2&#46;0
  a pydantic, httpx a python&#45;dotenv
  1314 až [Zlúčené opravy nedokazujú, že sú bezpečnostné upozornenia GitHubu uzavreté&#46;](./REMEDIATION_REPORT.md).
  Údržbári by mali s oprávneným prístupom na kartu Security potvrdiť stav upozornení, skenovanie tajných údajov a efektívne
  nastavenia CodeQL&#46; Podrobnosti sa z tohto verejného
- **súboru vynechávajú&#46;** Historický východiskový stav a navigácia k nápravným opatreniam
  [Označená #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **správa z auditu:** `@modelcontextprotocol/node` ako historický východiskový stav z 2&#46; decembra
  bez úpravy pôvodných počtov alebo výsledkov ukážok&#46;/Prepojená (#1304)správa o nápravných opatreniach (#1313),
  týkajúca sa následných (#zmien, aktuálneho pokrytia overovaním a zostávajúcich prekážok&#46; Tento #1317).
- sprievodný dokument bol zlúčený v
  PR
  Objasnené zodpovednosti hostiteľa, klienta, servera a modelu v koreňovom
  súbore README a študijnej príručke&#46; Samotné verzie SDK nedokazujú súlad&#46;

### Zaznamenaný historický snímok stránkovaných upozornení Dependabotu z prvých dní decembra, ktorý

- vrátil záznamy; jeden z nich už bol opravený [ako historický, nie ako aktuálny](./AUDIT_REPORT.md) stav upozornení&#46; Otvorené opravy neznamenajú, že upozornenia boli skutočne uzavreté; neprístupné nastavenia skenovania tajných údajov
  a zabezpečenia zostávajú neoverené&#46;
- 2&#46; decembra 2026 [Audit validácie a objasnenia protokolu](./REMEDIATION_REPORT.md) Pridaná datovaná
  správa z auditu
  s východiskovým stavom podľa oficiálnych zdrojov,
  [inventárom ukážok, zaznamenanými výsledkami príkazov, nedostatkami pokrytia a #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- následnými úlohami zoradenými podľa priority&#46; Ide o čiastočný audit, nie o bezpečnostné osvedčenie
  ani tvrdenie, že funguje každá ukážka&#46;
- Opravený príklad MRTR, povinné polia výsledku a vyrovnávacej pamäte, (185
  odstránenia prenosových mechanizmov, požiadavky na zisťovanie a kontroly vydavateľa v odpovediach autorizácie&#46;) Objasnená ochrana integrity a väzba na volajúceho pre vrátený stav&#46;
  Rozlíšené zámerne ponechané príklady starších SDK od dostupnosti aktuálnych SDK a opravené označenia Tasks a SSE v študijnej príručke&#46;
  Odlíšené zámerne ponechané príklady starších SDK od dostupnosti aktuálnych SDK a opravené označenia Tasks a SSE v študijnej príručke&#46;

## Opravené označenia Tasks a SSE v študijnej príručke&#46;

### Odlíšené zámerne ponechané príklady starších SDK od dostupnosti aktuálnych SDK a opravené označenia Tasks a SSE v študijnej príručke&#46;

- Pridaná datovaná [správa z auditu](./AUDIT_REPORT.md) s východiskovým stavom podľa oficiálnych zdrojov,
  inventárom ukážok, zaznamenanými výsledkami príkazov, nedostatkami pokrytia a
  následnými úlohami zoradenými podľa priority&#46; Ide o čiastočný audit, nie o bezpečnostné osvedčenie
  ani tvrdenie, že funguje každá ukážka&#46;
- Opravený príklad `2026-07-28` MRTR, povinné polia výsledku a vyrovnávacej pamäte,
  odstránenia prenosových mechanizmov, požiadavky na zisťovanie a kontroly vydavateľa v odpovediach autorizácie&#46;
  Objasnená ochrana integrity a väzba na volajúceho pre vrátený stav&#46;
- Odlíšené zámerne ponechané príklady starších SDK od dostupnosti aktuálnych SDK
  a opravené označenia Tasks a SSE v študijnej príručke&#46;
- Pripravili sa samostatné opravy závislostí a kalkulačky v rámci modulov; ich
  stav overenia a zlúčenia sú zaznamenané v audítorskej správe a v prípade
  neskoršej migrácie aj v [správe o nápravných opatreniach](./REMEDIATION_REPORT.md).
- Zlúčili sa aj 2. decembra: klient Python teraz podporuje stránkovanie katalógu
  nástrojov ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  opravili sa nefunkčné odkazy na zdroje Advanced Security
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), príklady Pythonu
  sa zosúladili s podporovanými verziami MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))a
  vykonali sa rutinné aktualizácie závislostí (#1257 až #1269 a #1273 až
  #1276).
- Anglické zdrojové zmeny je potrebné automaticky znova preložiť. Generované preklady
  a preložené obrázky sa neupravovali.

## 9. septembra 2026

### Zosúladenie s finálnou špecifikáciou MCP 2026-07-28

Anglické kurikulum sa aktualizovalo z pokynov pre kandidátske verzie a `2025-11-25`
základných pokynov na finálnu špecifikáciu MCP `2026-07-28` .

- **Aktualizované**: odkazy na aktuálnu verziu a špecifikáciu, pokyny pre bezstavové
  požiadavky, `server/discover`hlavičky Streamable HTTP a životný cyklus rozšírenia Tasks v
  38 anglických dokumentačných súboroch.
- **Opravené**: Elicitation teraz používa `elicitation/create`, Sampling používa
  `sampling/createMessage`a `InputRequiredResult.resultType` používa
  `"input_required"`.
- **Nahradené**: nepresná lekcia o stave konverzácie Root Context lekciou o Roots, ktorá je
  v súlade s protokolom a pokrýva informatívne rady o súborovom systéme,
  aktuálny tok s viacerými výmenami a možnosti zabezpečenia a migrácie.
- **Objasnené**: Roots, Sampling, Logging a Dynamic Client Registration sú
  zastarané v `2026-07-28`, pričom odporúčané náhrady a najskorší dátum
  odstránenia sú zdokumentované.
- **Označené**: ukážky, ktoré stále závisia od MCP `2025-11-25`, HTTP+SSE,
  inicializačných podaní rúk alebo protokolových relácií, sú ponechané ako
  príklady spätnej kompatibility namiesto toho, aby sa prezentovali ako aktuálne implementácie.
- **Bezpečnostné pokyny**: Samostatné bezpečnostné príručky boli aktualizované tak, aby používali
  autorizáciu pre každú požiadavku a explicitné identifikátory stavu aplikácie namiesto
  odstránených ID protokolových relácií. Client ID Metadata Documents sú teraz
  uprednostňovanou cestou registrácie, pričom DCR je zdokumentované iba na účely kompatibility.
- **Podporné materiály**: Aktualizovali sa študijná príručka, kontrolný zoznam prispievateľa,
  prípadová štúdia Publora a prípadová štúdia APIM. Návod k APIM teraz odporúča
  aktuálny koncový bod Streamable HTTP `/mcp` namiesto zastaraného `/sse`.
- **Kanonické odkazy**: V anglických zdrojových súboroch Markdown sa nahradili vyradené a návrhové adresy URL špecifikácií
  odkazmi na verzie, pričom sa zachovali explicitné `2026-07-28` odkazy
  na staršie verzie tam, kde je ukážka naďalej viazaná na staršie nástroje.
- **Stabilné názvy súborov**: Finálna príručka k špecifikácii a dve bezpečnostné
  príručky sa premenovali, aby sa odstránili prípony označujúce kandidátske verzie a roky; potom sa aktualizovali všetky anglické
  hypertextové odkazy na ich stabilné cesty.
- **Nová ukážka autorizácie**: Pridaný otestovaný
  [MCP server prostriedkov v jazyku TypeScript `2026-07-28` server prostriedkov](./02-Security/samples/cimd-dcr-auth/README.md)
  ktorý porovnáva uprednostňované Client ID Metadata Documents so zastaranou záložnou možnosťou Dynamic
  Client Registration. Ukážka zahŕňa zisťovanie RFC 9728, overovanie JWKS,
  rozsahy pre jednotlivé nástroje, dvanásť testov a návod na nastavenie Auth0.
- **Rozsah prekladu**: Upravili sa iba anglické zdrojové súbory; generované
  preklady a preložené obrázky zostali nezmenené, pretože sa prekladajú automaticky.

## 29. júla 2026

### Nový sprievodný materiál k modulu 08: bočné komponenty spoľahlivosti a bezpečné opakovanie

Pridaná sprievodná lekcia nezávislá od dodávateľa pre nástroje MCP, ktoré spôsobujú skutočné
účinky, zosúladená s finálnou `2026-07-28` špecifikáciou.

- **Nové**: Sprievodná lekcia o [bočnom komponente spoľahlivosti][reliability-sidecar]
  využíva jeden príbeh s lístkom podpory, dva diagramy Mermaid a rozhodovací
  tok opakovania na vysvetlenie stabilných prevádzkových kľúčov, atómového prijímania duplicít,
  zosúladenia, dôkazov a hranice rozšírenia Tasks.
- **Nové**: Cvičenie na vkladanie porúch vytvorené pomocou štandardnej knižnice Pythonu a SQLite
  používa samostatné úložiská operácií a lístkov na ukážku straty odpovede
  po potvrdení externého účinku. Šesť deterministických testov pokrýva naivné
  duplikovanie, bezpečné obnovenie po reštarte, konflikty užitočného zaťaženia, výsledky z vyrovnávacej pamäte,
  aktívne nároky a súbežné prijímanie duplicitných požiadaviek.
- **Aktualizované**: Modul 08 teraz odkazuje na sprievodnú lekciu a uvádza
  finálny `2026-07-28` bezstavový model požiadaviek, rozlišuje pozorovateľnosť OpenTelemetry
  od zastaranej funkcie zaznamenávania MCP a obmedzuje svoj
  všeobecný príklad opakovania na operácie iba na čítanie.
- **Voliteľné**: Lekcia mapuje svoje prenosné koncepty na jednu označenú komunitnú
  implementáciu bez toho, aby sa hostovaná služba alebo sieťové volanie stali súčasťou
  cvičenia.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. júla 2026

### Nová lekcia: kandidátska verzia špecifikácie MCP 2026-07-28

Pridané pokrytie nadchádzajúcej kandidátskej verzie `2026-07-28` špecifikácie MCP (ohlásenej 21. mája 2026; finálne vydanie je naplánované na 28. júla 2026), zhrnuté z [oficiálneho blogového príspevku s oznámením](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Základom kurikula zostáva **špecifikácia MCP 2025-11-25** až do vydania novej verzie, preto sa táto informácia uvádza ako výhľadové usmernenie, nie ako prepis existujúcich lekcií.

- **Nové**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — úplná lekcia o bezstavovom jadre protokolu (odstránenie `initialize` podania ruky a `Mcp-Session-Id`), nových `Mcp-Method`/`Mcp-Name` hlavičkách smerovania, `ttlMs`/`cacheScope` metadátach ukladania do vyrovnávacej pamäte, W3C Trace Context v `_meta`, formálnom rámci Extensions (MCP Apps a novom rozšírení Tasks), šiestich SEP na posilnenie autorizácie a zastaraní Roots/Sampling/Logging a prechode na plnú podporu JSON Schema 2020-12 pre schémy nástrojov.
- **Aktualizované** s výhľadovými upozorneniami odkazujúcimi na novú lekciu:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): poznámka o verzii protokolu, sekcie Sampling/Roots/Logging/Tasks a „Čo ďalej“
  - [02-Security/README.md](./02-Security/README.md): upozornenie o posilnení autorizácie
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): upozornenie o bezstavovom transporte
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): upozornenie o zastaraní Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): upozornenie o zastaraní Logging a rozšírení Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): upozornenie o bezstavovom/smerovaní relácií
  - [README.md](./README.md): poznámka „Výhľad do budúcnosti“ v časti o špecifikácii a nový `1.1` záznam v tabuľke modulov kurikula
  - [study_guide.md](./study_guide.md): výhľadová odrážka v prehľade základných konceptov a datovaná doplňujúca poznámka
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): upozornenie o `mcp-session-id` mape transportu pred bezstavovým modelom požiadaviek
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): upozornenie v prehľade modulu o Root Contexts/zastaraní Sampling a rozšírení Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): upozornenie o posilnení autorizácie

## 24. júna 2026

### Nová lekcia: Používanie MCP v aplikácii Copilot

- [časť Nástroje](./12-tooling/README.md) Pridaná časť o nástrojoch.
- [MCP v aplikácii Copilot](./12-tooling/01-copilot-app/README.md)

## 16. júna 2026

### Zosúladenie so špecifikáciou MCP a overenie ukážok

Kurikulum sa overilo oproti aktuálnej **špecifikácii MCP 2025-11-25** a najnovším oficiálnym SDK; následne sa opravili zostávajúce zastarané odkazy na špecifikáciu a potvrdilo sa, že základné ukážky sa naďalej zostavujú a spúšťajú.

#### Opravy verzií špecifikácie (2025-06-18 / 2025-03-26 → 2025-11-25)

Anglický obsah sa aktualizoval tam, kde sa stále uvádzala staršia revízia špecifikácie ako *aktuálny/najnovší* štandard, a odkazy sa presmerovali na kanonické `modelcontextprotocol.io` cesty k špecifikácii:
- **05-AdvancedTopics/mcp-security/README.md**: Aktualizovali sa banner „Aktuálny štandard“, úvod, nadpis základných bezpečnostných princípov, nadpis povinných požiadaviek, časť Microsoft Entra ID, odkazy v časti Odkazy a zdroje a záverečné bezpečnostné upozornenie (8 odkazov) na verziu 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Aktualizovali sa odkaz na špecifikáciu v časti Ďalšie zdroje a banner „Aktuálny štandard“ na verziu 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Nahradil sa zastaraný odkaz `2025-03-26` na security-and-trust aktuálnou stránkou osvedčených bezpečnostných postupov pre verziu 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Aktualizoval sa odkaz na oficiálnu dokumentáciu Sampling na verziu 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Aktualizoval sa odkaz v prítomnom čase na „aktuálnu špecifikáciu MCP“ a odkaz na špecifikáciu v časti Ďalšie zdroje na verziu 2025-11-25 (historické poznámky o zastarávaní SSE sa kvôli presnosti ponechali)

#### Overenie ukážok oproti aktuálnym SDK

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` vyriešili sa `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` prešli bez chýb typov — existujúce `McpServer`/`StdioServerTransport` rozhrania API zostávajú platné
- **Python (03-GettingStarted/01-first-server/solution/python)**: Overené v izolovanom `.venv` s `mcp[cli]` (1.27.2); `py_compile` prešli a `FastMCP.list_tools()` správne vrátili `add` a `subtract` nástroje
- Potvrdilo sa, že všetky verzie `@modelcontextprotocol/sdk` ukážok (`>=1.26.0` / `^1.26.0` / `^1.27.0`) sa bez problémov zladia s aktuálnym `1.29.0` a bez nekompatibilných zmien API

#### Zosúladenie verzií závislostí (uzavretie rozdielov vo verziách)

Zastarané verzie SDK sa aktualizovali tak, aby každá ukážka používala aktuálne vydanie MCP v súlade s konvenciou platnou v celom repozitári:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Aktualizovalo sa `@modelcontextprotocol/sdk` z `^1.8.0` → `>=1.26.0` a zastaraný `"updated for MCP 2025-06-18"` popis balíka sa zmenil na `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** a **lab4/code/github_mcp_server/pyproject.toml**: Aktualizovala sa presná verzia `mcp==1.23.0` → `mcp>=1.26.0`; oba súbory sa vygenerovali znova `uv.lock` súbory (`uv lock`) tak, aby sa verzie v súboroch lock zhodovali s aktuálnym `mcp 1.27.2` a zostali zosúladené s manifestmi

#### Analýza medzier v kurikule — pokrytie funkcií najnovšej špecifikácie

Overilo sa, že kurikulum už pokrýva všetky primitíva zavedené alebo/rozšírené v MCP 2025-11-25, takže nezostávajú žiadne medzery v obsahu:
- **Sampling**: Lekcia 03-GettingStarted/14-sampling a 05-AdvancedTopics/mcp-sampling
- **Elicitation (vrátane režimu URL)**: Zdokumentované v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Zdokumentované v 00-Introduction, 01-CoreConcepts a 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimentálne, dlhotrvajúce operácie)**: Zdokumentované v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features
- **Anotácie nástrojov** (`readOnlyHint` / `destructiveHint`): Zdokumentované v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features

### Posilnenie zabezpečenia a náprava zraniteľností závislostí

Vykonala sa úplná bezpečnostná kontrola všetkých manifestov závislostí a zdrojového kódu ukážok, po ktorej sa odstránili všetky nahlásené upozornenia npm a jedno zistenie na úrovni kódu. Po náprave `npm audit` správy uvádzajú **0 zraniteľností** v každom kontrolovanom adresári.

#### Zraniteľnosti závislostí npm (prechodné) — Opravené

Skontrolovalo sa všetkých 15 potvrdených `package-lock.json` súborov. Zraniteľnosti sa týkali iba prechodných závislostí, ktoré priniesli vývojový nástroj MCP Inspector, klient OpenAI a MCP SDK; všetky sú teraz odstránené bez narušenia fungovania ukážok:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** a **lab3/code/weather_mcp/inspector**: Aktualizované `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), čím sa odstránili pribalené `ajv`, `brace-expansion`, `diff`, `path-to-regexp` a `ws` upozornenia. Pridaná položka npm `overrides` vynucujúca opravenú verziu `shell-quote@1.8.4` na odstránenie zostávajúceho kritického upozornenia z balíka `concurrently`; oba súbory zámkov boli znovu vygenerované (teraz 0 zraniteľností)
- **03-GettingStarted/samples/typescript**: `npm audit fix` aktualizovala tranzitívna závislosť `qs` (strednú závažnosť) na opravenú verziu
- **03-GettingStarted/samples/javascript**: `npm audit fix` aktualizovala tranzitívna závislosť `hono` (strednú závažnosť) na opravenú verziu
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` aktualizovala tranzitívna závislosť `form-data` (vysokú závažnosť) na opravenú verziu
- **03-GettingStarted/11-simple-auth/solution/typescript**: Vygenerovaný chýbajúci súbor `package-lock.json` takže projekt je reprodukovateľný a kontrolovateľný (0 zraniteľností)

#### Oprava zabezpečenia na úrovni kódu (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Odstránené `shell=True` z nástroja `open_in_vscode` . Predchádzajúce `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` umožňovalo interpretovať metaznaky shellu v ceste k priečinku ako súčasť príkazu `cmd.exe` (vektor na vloženie príkazov). Teraz spúšťa vyriešený `Code.exe` priamo s priečinkom ako argumentom — bez shellu — čo je funkčne rovnocenné a bezpečné

#### Audit závislostí Pythonu

- Skontrolované všetky súbory requirements pre Python pomocou `pip-audit`. `05-AdvancedTopics` a `03-GettingStarted/samples/python` neboli zistené **žiadne známe zraniteľnosti** (ich `mcp` / `httpx` / `pydantic` / `python-dotenv` rozsahy vedú k aktuálnym opraveným verziám)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` označila tranzitívnu závislosť **`werkzeug` 3.1.1** s tromi upozorneniami `safe_join` na DoS útoky využívajúce názvy zariadení Windows — `CVE-2025-66221`, `CVE-2026-21860`, pričom `CVE-2026-27199` (všetky boli opravené vo verzii 3.1.6). Pridané explicitné bezpečnostné obmedzenie verzie `werkzeug>=3.1.6` na vyriešenie opraveného vydania; overené, že obmedzenie sa správne vyrieši pomocou zásobníka `chainlit` / `mcp` / `semantic-kernel` zásobníkom

### Zmena značky produktu

Aktualizovaný celý obsah učebných materiálov tak, aby odrážal zmenu značky produktov spoločnosti Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Aktualizovaný odkaz na komunitu Discord
- **AGENTS.md**: Aktualizovaná zmienka o serveri Discord
- **README.md**: Aktualizované odkazy na technologický ekosystém
- **study_guide.md**: Aktualizované zmienky o prípadovej štúdii
- **05-AdvancedTopics/README.md**: Aktualizovaný názov a opis modulu 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Aktualizovaná hlavička sekcie a opis
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Aktualizovaný celý názov modulu a jeho obsah
- **05-AdvancedTopics/mcp-security-entra/README.md**: Aktualizovaný odkaz na súvisiacu sekciu
- **07-LessonsfromEarlyAdoption/README.md**: Aktualizované zmienky o prípadovej štúdii
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Aktualizovaná hlavička sekcie 9, odznaky a možnosti
- **08-BestPractices/README.md**: Aktualizovaný odkaz na komunitu Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Aktualizovaná zmienka o kanáli Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Aktualizovaná zmienka o nasadení modelu
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Aktualizovaná tabuľka služieb AI
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Aktualizované zmienky o zdrojoch

#### AI Toolkit / AITK → Rozšírenie Microsoft Foundry Toolkit pre VS Code
- **README.md**: Aktualizované hlavné zmienky v učebných materiáloch
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Aktualizovaný názov modulu, prehľad a všetky hlavičky modulov
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Aktualizovaný názov, vzdelávacie ciele, pokyny na nastavenie a zdroje
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Aktualizovaný názov, vzdelávacie ciele, tabuľka hostiteľov MCP a odkazy na súvisiace sekcie
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Aktualizovaný názov, odznaky, predpoklady a zdroje
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Aktualizované zmienky o Agent Builder a odkaz na spätnú väzbu
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Aktualizované predpoklady a zmienky o rozšírení

---

## 11. apríla 2026

### Nová lekcia, opravy dokumentácie a aktualizácie závislostí

#### Pridaný nový obsah učebných materiálov

**Modul 05 – Pokročilé témy**
- **Lekcia 5.17: Adverzárne uvažovanie viacerých agentov s MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nová komplexná príručka vysvetľujúca vzor adverzárnej debaty pre systémy s viacerými agentmi
  - Diagram architektúry Mermaid: dvaja agenti → zdieľaný server MCP → prepis debaty → rozhodca → verdikt
  - Zdieľaný server nástrojov MCP (`web_search` + `run_python`) implementovaný v jazykoch Python a TypeScript
  - Protichodné systémové pokyny (ZA / PROTI / Rozhodca) s explicitnými požiadavkami na používanie nástrojov
  - Koordinátor debaty v jazykoch Python, TypeScript a C# na riadenie kôl a smerovanie argumentov
  - Prepojenie MCP `ClientSession` koordinátora so skutočnými volaniami nástrojov
  - Tabuľka prípadov použitia (detekcia halucinácií, modelovanie hrozieb, kontrola návrhu API, overovanie faktov, výber technológií)
  - Bezpečnostné aspekty: izolované vykonávanie, overovanie volaní nástrojov, obmedzovanie frekvencie požiadaviek, protokolovanie auditu
  - Štruktúrované cvičenie s tromi praktickými scenármi (kontrola kódu, rozhodnutie o architektúre, moderovanie obsahu)

#### Opravy dokumentácie

**Modul 03 – Začíname**
- **05-stdio-server/README.md**: Opravený neúplný príklad servera stdio v TypeScript — doplnená chýbajúca inicializácia prenosu (`new StdioServerTransport()`) a `server.connect(transport)` volanie, aby zodpovedali príkladom v jazykoch Python a .NET v tej istej sekcii
- **14-sampling/README.md**: Opravený preklep — opravené `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Aktualizácie učebných materiálov

**Hlavný súbor README.md**
- Pridaná položka 5.17 (Adverzárne uvažovanie viacerých agentov s MCP) do tabuľky učebných materiálov s priamym odkazom na novú lekciu

**05-AdvancedTopics/README.md**
- Pridaný riadok lekcie 5.17 do tabuľky lekcií

**study_guide.md**
- Do myšlienkovej mapy a textového opisu pokročilých tém pridaná téma adverzárneho uvažovania viacerých agentov

#### Opravy kódu a zabezpečenia

**Modul 05 – Adverzárni agenti (`mcp-adversarial-agents`)**
- **Bezpečnostná oprava — vkladanie príkazov**: Nahradená `execSync` interpolácia shellu za `execFile` + `promisify` v nástroji TypeScript `run_python` , čím sa odstránila možnosť vkladania príkazov (Kód riadený modelom LLM sa teraz odovzdáva ako doslovný prvok argv bez použitia shellu)
- **Prepojenie cyklu nástrojov MCP**: Aktualizovaný koordinátor debaty v jazyku Python, aby používal `AsyncAnthropic` klienta (namiesto blokujúceho synchrónneho volania `Anthropic`), odovzdával živý `ClientSession` priamo každému ťahu agenta, získaval definície nástrojov pomocou `session.list_tools()` v každom ťahu a odosielal bloky `tool_use` pomocou `session.call_tool()` v slučke, kým model nevytvorí konečnú textovú odpoveď

#### Aktualizácie závislostí

- Aktualizovaná verzia `hono` na 4.12.12 vo viacerých balíkoch (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Aktualizovaná verzia `@hono/node-server` z 1.19.11 na 1.19.13 v balíkoch TypeScript
- Aktualizovaná verzia `cryptography` z 46.0.5 na 46.0.7 v balíkoch Python (laboratórne cvičenia 3 a 4 v 10-StreamliningAIWorkflows)
- Aktualizovaná verzia `lodash` z 4.17.23 na 4.18.1 v nástroji inspector pre 10-StreamliningAIWorkflows

#### Preklady

- Synchronizované preklady pre viac než 48 jazykov s najnovšími zmenami zdroja (aktualizácia i18n)

---

## 5. februára 2026

### Overenie celého repozitára a vylepšenia navigácie

#### Pridaný nový obsah učebných materiálov

**Modul 03 – Začíname**
- **12-mcp-hosts/README.md**: Nová komplexná príručka na nastavenie hostiteľov MCP
  - Príklady konfigurácie pre Claude Desktop, VS Code, Cursor, Cline a Windsurf
  - Šablóny konfigurácie JSON pre všetky hlavné hostiteľské aplikácie
  - Porovnávacia tabuľka typov prenosu (stdio, SSE/HTTP, WebSocket)
  - Riešenie bežných problémov s pripojením
  - Osvedčené bezpečnostné postupy pri konfigurácii hostiteľov

- **13-mcp-inspector/README.md**: Nová príručka ladenia pre MCP Inspector
  - Spôsoby inštalácie (npx, globálna inštalácia npm, zo zdrojového kódu)
  - Pripojenie k serverom cez stdio a HTTP/SSE
  - Testovanie postupov práce s nástrojmi, zdrojmi a výzvami
  - Integrácia MCP Inspector s VS Code
  - Bežné scenáre ladenia a ich riešenia

**Modul 04 – Praktická implementácia**
- **pagination/README.md**: Nová príručka implementácie stránkovania
  - Vzory stránkovania založeného na kurzore v jazykoch Python, TypeScript a Java
  - Spracovanie stránkovania na strane klienta
  - Stratégie návrhu kurzorov (nepriehľadné verzus štruktúrované)
  - Odporúčania na optimalizáciu výkonu

**Modul 05 – Pokročilé témy**
- **mcp-protocol-features/README.md**: Nový podrobný prehľad funkcií protokolu
  - Implementácia upozornení na priebeh
  - Vzory rušenia požiadaviek
  - Šablóny zdrojov so vzormi URI
  - Správa životného cyklu servera
  - Riadenie úrovne protokolovania
  - Vzory spracovania chýb s kódmi JSON-RPC

#### Opravy navigácie (aktualizovaných viac než 24 súborov)

**Hlavné súbory README modulov**
 Teraz obsahujú odkazy na prvú lekciu AJ nasledujúci modul

**Podporné súbory 02-Security**
- Všetkých 5 doplnkových dokumentov o zabezpečení teraz obsahuje navigáciu „Čo ďalej“:

**Súbory 09-CaseStudy**
- Všetky súbory prípadových štúdií teraz obsahujú postupnú navigáciu:

**Laboratórne cvičenia 10-StreamliningAI**
Do prehľadu modulu 10 a modulu 11 pridaná sekcia „Čo ďalej“

#### Opravy kódu a obsahu

**Aktualizácie SDK a závislostí**
Opravená prázdna verzia openai na `^4.95.0`
Aktualizované SDK z `^1.8.0` na `>=1.26.0`
Aktualizované obmedzenia verzie mcp na `>=1.26.0`

**Opravy kódu**
Opravený neplatný model `gpt-4o-mini` na `gpt-4.1-mini`

**Opravy obsahu**
Opravený nefunkčný odkaz `READMEmd` → `README.md`, opravená hlavička učebných materiálov `Module 1-3` → `Module 0-3`, opravená cesta rozlišujúca veľké a malé písmená
Odstránený poškodený duplicitný obsah prípadovej štúdie 5

**Vylepšenia pokynov pre začiatočníkov**
Doplnený vhodný úvod, vzdelávacie ciele a predpoklady pre začiatočníkov

#### Aktualizácie učebných materiálov

**Hlavný súbor README.md**
- Pridané položky 3.12 (Hostitelia MCP), 3.13 (MCP Inspector), 4.1 (Stránkovanie), 5.16 (Funkcie protokolu) do tabuľky učebných materiálov

**Súbory README modulov**
Do zoznamu lekcií pridané lekcie 12 a 13
Pridaná sekcia Praktické príručky s odkazom na stránkovanie
Pridané lekcie 5.15 (Vlastný prenos) a 5.16 (Funkcie protokolu)

**study_guide.md**
- Aktualizovaná myšlienková mapa so všetkými novými témami: nastavenie hostiteľov MCP, MCP Inspector, stratégie stránkovania, podrobný prehľad funkcií protokolu

## 28. januára 2026

### Kontrola súladu so špecifikáciou MCP 2025-11-25

#### Rozšírenie základných konceptov (01-CoreConcepts/)
- **Nový primitív klienta – Roots**: Doplnená komplexná dokumentácia primitívu klienta Roots, ktorý umožňuje serverom porozumieť hraniciam súborového systému a prístupovým oprávneniam
- **Anotácie nástrojov**: Doplnená dokumentácia behaviorálnych anotácií nástrojov (`readOnlyHint`, `destructiveHint`) na zlepšenie rozhodovania o vykonávaní nástrojov
- **Volanie nástrojov pri vzorkovaní**: Aktualizovaná dokumentácia vzorkovania tak, aby zahŕňala `tools` a `toolChoice` parametre na vyvolávanie nástrojov riadené modelom počas požiadaviek na vzorkovanie
- **Vyžiadanie údajov v režime URL**: Doplnená dokumentácia vyžiadania údajov na základe URL pre externé webové interakcie iniciované serverom
- **Úlohy (Experimentálne)**: Pridaná nová časť dokumentujúca experimentálnu funkciu Úlohy pre obaly vykonávania s trvalým ukladaním a odložené získavanie výsledkov
- **Podpora ikon**: Poznamenané, že nástroje, zdroje, šablóny zdrojov a výzvy teraz môžu obsahovať ikony ako ďalšie metadáta

#### Aktualizácie dokumentácie
- **README.md**: Pridaný odkaz na verziu špecifikácie MCP 2025-11-25 a vysvetlenie číslovania verzií podľa dátumu
- **study_guide.md**: Aktualizovaná mapa učebných osnov tak, aby v časti Základné koncepty zahŕňala Úlohy a anotácie nástrojov; aktualizovaná časová značka dokumentu

#### Overenie súladu so špecifikáciou
- **Verzia protokolu**: Overené, že všetky odkazy v dokumentácii uvádzajú aktuálnu špecifikáciu MCP 2025-11-25
- **Súlad architektúry**: Potvrdená dvojvrstvová architektúra (Dátová vrstva + transportná vrstva) presnosť dokumentácie
- **Dokumentácia primitív**: Overené primitívy servera (Zdroje, výzvy, nástroje) a primitívy klienta (Vzorkovanie, vyžiadanie informácií, zaznamenávanie, korene)
- **Transportné mechanizmy**: Overená presnosť dokumentácie transportov STDIO a Streamable HTTP
- **Bezpečnostné pokyny**: Potvrdený súlad s aktuálnou dokumentáciou osvedčených bezpečnostných postupov MCP

#### Kľúčové funkcie MCP 2025-11-25 zdokumentované
- **Vyhľadávanie OpenID Connect**: Vyhľadávanie autorizačného servera prostredníctvom OIDC
- **Dokumenty metadát ID klienta OAuth**: Odporúčaný mechanizmus registrácie klientov
- **JSON Schema 2020-12**: Predvolený dialekt pre definície schém MCP
- **Systém úrovní SDK**: Formalizované požiadavky na podporu funkcií SDK a ich údržbu
- **Štruktúra riadenia**: Formalizované pracovné a záujmové skupiny v riadení MCP

### Veľká aktualizácia bezpečnostnej dokumentácie (02-Security/)

#### Workshop bezpečnostného summitu MCP (Sprievodca) Integrácia
- **Nový praktický školiaci zdroj**: Pridaná komplexná integrácia s workshopom [Workshop bezpečnostného summitu MCP (Sprievodca)](https://azure-samples.github.io/sherpa/) v celej bezpečnostnej dokumentácii
- **Pokrytie expedičnej trasy**: Zdokumentovaný úplný postup medzi tábormi od základného tábora až po vrchol
- **Súlad s OWASP**: Všetky bezpečnostné pokyny sú teraz prepojené s rizikami uvedenými v príručke OWASP MCP Azure Security Guide

#### Integrácia OWASP MCP Top 10
- **Nová časť**: Do hlavného súboru README v časti Bezpečnosť bola pridaná tabuľka bezpečnostných rizík OWASP MCP Top 10 s opatreniami na zmiernenie rizík v Azure
- **Dokumentácia založená na rizikách**: Aktualizovaný súbor mcp-security-controls-2025.md s odkazmi na riziká OWASP MCP pre každú bezpečnostnú oblasť
- **Referenčná architektúra**: Pridaný odkaz na referenčnú architektúru a vzory implementácie v príručke OWASP MCP Azure Security Guide

#### Aktualizované bezpečnostné súbory
- **README.md**: Pridaný prehľad workshopu Sprievodca, tabuľka expedičnej trasy, súhrn rizík OWASP MCP Top 10 a časť o praktickom školení
- **mcp-security-controls-2025.md**: Aktualizovaná hlavička na február 2026, pridané odkazy na riziká OWASP (MCP01-MCP08), opravený nesúlad verzie špecifikácie
- **mcp-security-best-practices-2025.md**: Pridaná časť so zdrojmi Sprievodcu a OWASP, aktualizovaná časová značka
- **mcp-best-practices.md**: Pridaná časť praktického školenia s odkazmi na Sprievodcu a OWASP
- **azure-content-safety-implementation.md**: Pridaný odkaz na OWASP MCP06, súlad s táborom 3 Sprievodcu a časť s ďalšími zdrojmi

#### Pridané odkazy na nové zdroje
- [Workshop bezpečnostného summitu MCP (Sprievodca)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Jednotlivé stránky rizík OWASP MCP (MCP01-MCP10)

### Súlad celého učebného plánu so špecifikáciou MCP 2025-11-25

#### Modul 03 – Začíname
- **Dokumentácia SDK**: Do oficiálneho zoznamu SDK bolo pridané Go SDK; všetky odkazy na SDK boli aktualizované tak, aby zodpovedali špecifikácii MCP 2025-11-25
- **Objasnenie transportu**: Aktualizované opisy transportov STDIO a HTTP Streaming s výslovnými odkazmi na špecifikáciu

#### Modul 04 – Praktická implementácia
- **Aktualizácie SDK**: Pridané Go SDK; zoznam SDK aktualizovaný s odkazom na verziu špecifikácie
- **Špecifikácia autorizácie**: Odkaz na špecifikáciu autorizácie MCP aktualizovaný na aktuálnu verziu 2025-11-25

#### Modul 05 – Pokročilé témy
- **Nové funkcie**: Pridaná poznámka o nových funkciách špecifikácie MCP 2025-11-25 (Úlohy, anotácie nástrojov, vyžiadanie informácií v režime URL, korene)
- **Bezpečnostné zdroje**: Do ďalších odkazov boli pridané odkazy na OWASP MCP Top 10 a workshop Sprievodca

#### Modul 06 – Príspevky komunity
- **Zoznam SDK**: Pridané Swift SDK a Rust SDK; odkaz na špecifikáciu aktualizovaný na verziu 2025-11-25
- **Odkaz na špecifikáciu**: Odkaz na špecifikáciu MCP aktualizovaný na priamu URL špecifikácie

#### Modul 07 – Poučenia z prvých nasadení
- **Aktualizácie zdrojov**: Do ďalších zdrojov bol pridaný odkaz na špecifikáciu MCP 2025-11-25 a OWASP MCP Top 10

#### Modul 08 – Osvedčené postupy
- **Verzia špecifikácie**: Odkaz na špecifikáciu MCP aktualizovaný na verziu 2025-11-25
- **Bezpečnostné zdroje**: Do ďalších odkazov boli pridané OWASP MCP Top 10 a workshop Sprievodca

#### Modul 10 – Zefektívnenie pracovných postupov AI
- **Aktualizácia odznaku**: Odznak verzie MCP zmenený z verzie SDK (1.9.3) na verziu špecifikácie (2025-11-25)
- **Odkazy na zdroje**: Aktualizovaný odkaz na špecifikáciu MCP; pridaný OWASP MCP Top 10

#### Modul 11 – Praktické laboratórne cvičenia so serverom MCP
- **Odkaz na špecifikáciu**: Odkaz na špecifikáciu MCP aktualizovaný na verziu 2025-11-25
- **Bezpečnostné zdroje**: Do oficiálnych zdrojov bol pridaný OWASP MCP Top 10

## 18. decembra 2025

### Aktualizácia bezpečnostnej dokumentácie – špecifikácia MCP 2025-11-25

#### Osvedčené bezpečnostné postupy MCP (02-Security/mcp-best-practices.md) – Aktualizácia verzie špecifikácie
- **Aktualizácia verzie protokolu**: Aktualizované odkazy na najnovšiu špecifikáciu MCP 2025-11-25 (vydanú 25. novembra 2025)
  - Všetky odkazy na verziu špecifikácie aktualizované z 2025-06-18 na 2025-11-25
  - Dátumy v dokumente aktualizované z 18. augusta 2025 na 18. decembra 2025
  - Overené, že všetky adresy URL špecifikácie odkazujú na aktuálnu dokumentáciu
- **Overenie obsahu**: Komplexné overenie osvedčených bezpečnostných postupov podľa najnovších štandardov
  - **Bezpečnostné riešenia Microsoftu**: Overená aktuálnosť terminológie a odkazov pre Prompt Shields (predtým „Detekcia rizika jailbreaku“), Azure Content Safety, Microsoft Entra ID a Azure Key Vault
  - **Zabezpečenie OAuth 2.1**: Potvrdený súlad s najnovšími osvedčenými bezpečnostnými postupmi OAuth
  - **Štandardy OWASP**: Overená aktuálnosť odkazov na OWASP Top 10 for LLMs
  - **Služby Azure**: Overené všetky odkazy na dokumentáciu Microsoft Azure a osvedčené postupy
- **Súlad so štandardmi**: Potvrdená aktuálnosť všetkých uvedených bezpečnostných štandardov
  - Rámec riadenia rizík umelej inteligencie NIST
  - ISO 27001:2022
  - Osvedčené bezpečnostné postupy OAuth 2.1
  - Bezpečnostné a súladové rámce Azure
- **Zdroje implementácie**: Overené všetky odkazy na príručky a zdroje implementácie
  - Vzory autentifikácie v Azure API Management
  - Príručky integrácie Microsoft Entra ID
  - Správa tajných údajov v Azure Key Vault
  - Kanály DevSecOps a riešenia monitorovania

### Zabezpečenie kvality dokumentácie
- **Súlad so špecifikáciou**: Zabezpečený súlad všetkých povinných bezpečnostných požiadaviek MCP (MUSÍ/NESMIE) s najnovšou špecifikáciou
- **Aktuálnosť zdrojov**: Overené všetky externé odkazy na dokumentáciu Microsoftu, bezpečnostné štandardy a príručky implementácie
- **Pokrytie osvedčených postupov**: Potvrdené komplexné pokrytie autentifikácie, autorizácie, hrozieb špecifických pre AI, zabezpečenia dodávateľského reťazca a podnikových vzorov

## 6. októbra 2025

### Rozšírenie časti Začíname – pokročilé používanie servera a jednoduchá autentifikácia

#### Pokročilé používanie servera (03-GettingStarted/10-advanced)
- **Pridaná nová kapitola**: Predstavená komplexná príručka pokročilého používania servera MCP, ktorá sa venuje štandardným aj nízkoúrovňovým architektúram serverov.
  - **Štandardný a nízkoúrovňový server**: Podrobné porovnanie a príklady kódu v jazykoch Python a TypeScript pre oba prístupy.
  - **Návrh založený na obslužných rutinách**: Vysvetlenie správy nástrojov/zdrojov/a výziev založenej na obslužných rutinách pre škálovateľné a flexibilné implementácie serverov.
  - **Praktické vzory**: Reálne situácie, v ktorých sú nízkoúrovňové vzory serverov vhodné pre pokročilé funkcie a architektúru.

#### Jednoduchá autentifikácia (03-GettingStarted/11-simple-auth)
- **Pridaná nová kapitola**: Podrobná príručka implementácie jednoduchej autentifikácie v serveroch MCP.
  - **Koncepty autentifikácie**: Jasné vysvetlenie rozdielu medzi autentifikáciou a autorizáciou a spracovania poverení.
  - **Implementácia základnej autentifikácie**: Vzory autentifikácie založené na middleware v jazykoch Python (Starlette) a TypeScript (Express), s ukážkami kódu.
  - **Prechod k pokročilému zabezpečeniu**: Pokyny, ako začať s jednoduchou autentifikáciou a prejsť na OAuth 2.1 a RBAC, s odkazmi na pokročilé bezpečnostné moduly.

Tieto doplnenia prinášajú praktické pokyny na vytváranie robustnejších, bezpečnejších a flexibilnejších implementácií serverov MCP a prepájajú základné koncepty s pokročilými vzormi pripravenými na produkčné nasadenie.

## 29. septembra 2025

### Laboratórne cvičenia integrácie databázy so serverom MCP – komplexná praktická vzdelávacia cesta

#### 11-MCPServerHandsOnLabs – nový kompletný učebný plán integrácie databázy
- **Kompletná vzdelávacia cesta pozostávajúca z 13 laboratórnych cvičení**: Pridaný komplexný praktický učebný plán na vytváranie serverov MCP pripravených na produkčné nasadenie s integráciou databázy PostgreSQL
  - **Implementácia z reálneho prostredia**: Prípad použitia analytiky maloobchodu Zava, ktorý demonštruje podnikové vzory
  - **Štruktúrovaný postup učenia**:
    - **Cvičenia 00 – 03: Základy** – Úvod, základná architektúra, zabezpečenie a viacerí nájomníci, nastavenie prostredia
    - **Cvičenia 04 – 06: Tvorba servera MCP** – Návrh a schéma databázy, implementácia servera MCP, vývoj nástrojov  
    - **Cvičenia 07 – 09: Pokročilé funkcie** – Integrácia sémantického vyhľadávania, testovanie a ladenie, integrácia s VS Code
    - **Cvičenia 10 – 12: Produkčné nasadenie a osvedčené postupy** – Stratégie nasadenia, monitorovanie a pozorovateľnosť, osvedčené postupy a optimalizácia
  - **Podnikové technológie**: Framework FastMCP, PostgreSQL s pgvector, vektorizácie Azure OpenAI, Azure Container Apps, Application Insights
  - **Pokročilé funkcie**: Zabezpečenie na úrovni riadkov (RLS), sémantické vyhľadávanie, prístup k údajom viacerých nájomníkov, vektorové vektorizácie, monitorovanie v reálnom čase

#### Zjednotenie terminológie – prevod modulov na laboratórne cvičenia
- **Komplexná aktualizácia dokumentácie**: Všetky súbory README v priečinku 11-MCPServerHandsOnLabs boli systematicky aktualizované tak, aby používali pojem „laboratórne cvičenie“ namiesto „modul“
  - **Nadpisy častí**: Vo všetkých 13 cvičeniach sa zmenilo „Čo pokrýva tento modul“ na „Čo pokrýva toto cvičenie“
  - **Opis obsahu**: V celej dokumentácii sa zmenilo „Tento modul poskytuje...“ na „Toto cvičenie poskytuje...“
  - **Ciele vzdelávania**: Zmenené „Na konci tohto modulu...“ na „Na konci tohto cvičenia...“ 
  - **Navigačné odkazy**: V krížových odkazoch a navigácii boli všetky výskyty „Modul XX:“ zmenené na „Cvičenie XX:“
  - **Sledovanie dokončenia**: Zmenené „Po dokončení tohto modulu...“ na „Po dokončení tohto cvičenia...“
  - **Zachované technické odkazy**: Zachované odkazy na moduly Pythonu v konfiguračných súboroch (napr. `"module": "mcp_server.main"`)

#### Vylepšenie študijnej príručky (study_guide.md)
- **Vizuálna mapa učebných osnov**: Pridaná nová časť „11. Laboratórne cvičenia integrácie databázy“ s komplexnou vizualizáciou štruktúry cvičení
- **Štruktúra repozitára**: Aktualizované z desiatich na jedenásť hlavných častí s podrobným opisom 11-MCPServerHandsOnLabs
- **Pokyny k vzdelávacej ceste**: Vylepšené navigačné pokyny tak, aby pokrývali časti 00 – 11
- **Pokrytie technológií**: Doplnené podrobnosti o integrácii FastMCP, PostgreSQL a služieb Azure
- **Výsledky vzdelávania**: Zdôraznený vývoj serverov pripravených na produkčné nasadenie, vzory integrácie databáz a podnikové zabezpečenie

#### Vylepšenie štruktúry hlavného súboru README
- **Terminológia založená na laboratórnych cvičeniach**: Hlavný súbor README.md v priečinku 11-MCPServerHandsOnLabs bol aktualizovaný tak, aby dôsledne používal štruktúru laboratórnych cvičení
- **Usporiadanie vzdelávacej cesty**: Jasný postup od základných konceptov cez pokročilú implementáciu až po produkčné nasadenie
- **Zameranie na reálne použitie**: Dôraz na praktické, aktívne učenie s podnikovými vzormi a technológiami

### Zlepšenia kvality a konzistentnosti dokumentácie
- **Dôraz na praktické učenie**: V celej dokumentácii sa posilnil praktický prístup založený na laboratórnych cvičeniach
- **Zameranie na podnikové vzory**: Zdôraznené implementácie pripravené na produkčné nasadenie a bezpečnostné aspekty podnikového prostredia
- **Integrácia technológií**: Komplexné pokrytie moderných služieb Azure a vzorov integrácie AI
- **Postup učenia**: Jasná, štruktúrovaná cesta od základných konceptov po produkčné nasadenie

## 26. septembra 2025

### Vylepšenie prípadových štúdií – integrácia s registrom GitHub MCP

#### Prípadové štúdie (09-CaseStudy/) – Zameranie na rozvoj ekosystému
- **README.md**: Výrazne rozšírené o komplexnú prípadovú štúdiu registra GitHub MCP
  - **Prípadová štúdia registra GitHub MCP**: Nová komplexná prípadová štúdia skúmajúca spustenie registra MCP spoločnosťou GitHub v septembri 2025
    - **Analýza problému**: Podrobná analýza problémov s roztriešteným vyhľadávaním a nasadzovaním serverov MCP
    - **Architektúra riešenia**: Prístup spoločnosti GitHub založený na centralizovanom registri s inštaláciou vo VS Code jediným kliknutím
    - **Vplyv na podnikanie**: Merateľné zlepšenia pri zaškoľovaní vývojárov a ich produktivite
    - **Strategická hodnota**: Zameranie na modulárne nasadzovanie agentov a interoperabilitu medzi nástrojmi
    - **Rozvoj ekosystému**: Postavenie základnej platformy pre agentickú integráciu
  - **Vylepšená štruktúra prípadových štúdií**: Všetkých sedem prípadových štúdií bolo aktualizovaných s jednotným formátovaním a komplexnými opismi
    - Azure AI Travel Agents: dôraz na orchestráciu viacerých agentov
    - Integrácia Azure DevOps: zameranie na automatizáciu pracovných postupov
    - Vyhľadávanie dokumentácie v reálnom čase: implementácia konzolového klienta v jazyku Python
    - Generátor interaktívneho študijného plánu: konverzačná webová aplikácia Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Komplexný záver**: Prepracovaná časť záveru, ktorá predstavuje sedem prípadových štúdií pokrývajúcich viaceré dimenzie implementácie MCP
    - Podniková integrácia, orchestrácia viacerých agentov, produktivita vývojárov
    - Kategorizácia vývoja ekosystému a vzdelávacích aplikácií
    - Rozšírené poznatky o architektonických vzoroch, implementačných stratégiách a osvedčených postupoch
    - Dôraz na MCP ako vyspelý protokol pripravený na produkčné nasadenie

#### Aktualizácie študijnej príručky (study_guide.md)
- **Vizuálna mapa učebných osnov**: Aktualizovaná myšlienková mapa zahŕňajúca GitHub MCP Registry v časti Prípadové štúdie
- **Opis prípadových štúdií**: Všeobecné opisy boli rozšírené o podrobné rozčlenenie siedmich komplexných prípadových štúdií
- **Štruktúra repozitára**: Aktualizovaná časť 10 tak, aby odrážala komplexné pokrytie prípadových štúdií a obsahovala konkrétne podrobnosti o implementácii
- **Integrácia zoznamu zmien**: Pridaný záznam z 26. septembra 2025 dokumentujúci pridanie GitHub MCP Registry a vylepšenia prípadových štúdií
- **Aktualizácie dátumu**: Časová pečiatka v päte aktualizovaná tak, aby odrážala najnovšiu revíziu (26. septembra 2025)

### Vylepšenia kvality dokumentácie
- **Zlepšenie konzistentnosti**: Zjednotený formát a štruktúra prípadových štúdií vo všetkých siedmich príkladoch
- **Komplexné pokrytie**: Prípadové štúdie teraz zahŕňajú podnikové scenáre, produktivitu vývojárov a rozvoj ekosystému
- **Strategické smerovanie**: Väčší dôraz na MCP ako základnú platformu na nasadzovanie agentových systémov
- **Integrácia zdrojov**: Aktualizované ďalšie zdroje vrátane odkazu na GitHub MCP Registry

## 15. september 2025

### Rozšírenie pokročilých tém – vlastné transporty a kontextové inžinierstvo

#### Vlastné transporty MCP (05-AdvancedTopics/mcp-transport/) – Nová príručka pokročilej implementácie
- **README.md**: Kompletná implementačná príručka pre vlastné mechanizmy transportu MCP
  - **Transport Azure Event Grid**: Komplexná implementácia bezserverového, udalosťami riadeného transportu
    - Príklady v jazykoch C#, TypeScript a Python s integráciou Azure Functions
    - Vzory architektúry riadenej udalosťami pre škálovateľné riešenia MCP
    - Prijímače webhookov a spracovanie správ založené na odosielaní
  - **Transport Azure Event Hubs**: Implementácia vysokovýkonného streamovacieho transportu
    - Možnosti streamovania v reálnom čase pre scenáre s nízkou latenciou
    - Stratégie delenia na oblasti a správa kontrolných bodov
    - Dávkové spracovanie správ a optimalizácia výkonu
  - **Vzory podnikovej integrácie**: Príklady architektúry pripravené na produkčné nasadenie
    - Distribuované spracovanie MCP naprieč viacerými Azure Functions
    - Hybridné architektúry transportu kombinujúce viacero typov transportu
    - Trvácnosť, spoľahlivosť a stratégie spracovania chýb pri správach
  - **Zabezpečenie a monitorovanie**: Integrácia Azure Key Vault a vzory pozorovateľnosti
    - Overovanie pomocou spravovanej identity a prístup s najnižšími oprávneniami
    - Telemetria Application Insights a monitorovanie výkonu
    - Ističe a vzory odolnosti voči chybám
  - **Testovacie rámce**: Komplexné stratégie testovania vlastných transportov
    - Jednotkové testovanie s testovacími náhradami a frameworkmi na simulovanie
    - Integračné testovanie pomocou Azure Test Containers
    - Aspekty výkonového a záťažového testovania

#### Kontextové inžinierstvo (05-AdvancedTopics/mcp-contextengineering/) – Rozvíjajúca sa disciplína umelej inteligencie
- **README.md**: Komplexný prieskum kontextového inžinierstva ako rozvíjajúcej sa oblasti
  - **Základné princípy**: Úplné zdieľanie kontextu, informovanosť o rozhodnutiach pri vykonávaní akcií a správa kontextového okna
  - **Súlad s protokolom MCP**: Ako návrh MCP rieši výzvy kontextového inžinierstva
    - Obmedzenia kontextového okna a stratégie postupného načítavania
    - Určovanie relevantnosti a dynamické získavanie kontextu
    - Spracovanie multimodálneho kontextu a aspekty zabezpečenia
  - **Prístupy k implementácii**: Jednovláknové architektúry v porovnaní s architektúrami s viacerými agentmi
    - Techniky rozdeľovania kontextu na časti a určovania priorít
    - Stratégie postupného načítavania a kompresie kontextu
    - Vrstvené prístupy ku kontextu a optimalizácia vyhľadávania
  - **Rámec merania**: Rozvíjajúce sa metriky na hodnotenie efektívnosti kontextu
    - Efektivita vstupu, výkon, kvalita a používateľská skúsenosť
    - Experimentálne prístupy k optimalizácii kontextu
    - Metodiky analýzy zlyhaní a zlepšovania

#### Aktualizácie navigácie v učebných osnovách (README.md)
- **Vylepšená štruktúra modulov**: Aktualizovaná tabuľka učebných osnov o nové pokročilé témy
  - Pridané kontextové inžinierstvo (5.14) a vlastný transport (5.15) položky
  - Jednotné formátovanie a navigačné odkazy naprieč všetkými modulmi
  - Aktualizované opisy odrážajú aktuálny rozsah obsahu

### Vylepšenia štruktúry adresárov
- **Zjednotenie názvov**: Premenované „mcp transport“ na „mcp-transport“ v záujme konzistentnosti s ostatnými priečinkami pokročilých tém
- **Organizácia obsahu**: Všetky priečinky 05-AdvancedTopics teraz používajú jednotný vzor pomenovania (mcp-[topic])

### Vylepšenia kvality dokumentácie
- **Súlad so špecifikáciou MCP**: Všetok nový obsah odkazuje na aktuálnu špecifikáciu MCP 2025-06-18
- **Príklady vo viacerých jazykoch**: Komplexné príklady kódu v jazykoch C#, TypeScript a Python
- **Zameranie na podnikové prostredie**: Vzory pripravené na produkčné nasadenie a integrácia s cloudom Azure v celom obsahu
- **Vizuálna dokumentácia**: Diagramy Mermaid na vizualizáciu architektúry a tokov

## 18. august 2025

### Komplexná aktualizácia dokumentácie – štandardy MCP 2025-06-18

#### Osvedčené postupy zabezpečenia MCP (02-Security/) – Kompletná modernizácia
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Kompletné prepracovanie v súlade so špecifikáciou MCP 2025-06-18
  - **Povinné požiadavky**: Pridané výslovné požiadavky MUST/a MUST NOT z oficiálnej špecifikácie s jasnými vizuálnymi označeniami
  - **12 základných bezpečnostných postupov**: Zoznam s 15 položkami bol prepracovaný na komplexné bezpečnostné oblasti
    - Zabezpečenie tokenov a overovanie s integráciou externého poskytovateľa identity
    - Správa relácií a zabezpečenie transportu s kryptografickými požiadavkami
    - Ochrana pred hrozbami špecifickými pre AI s integráciou Microsoft Prompt Shields
    - Riadenie prístupu a oprávnenia podľa princípu najnižších oprávnení
    - Bezpečnosť obsahu a monitorovanie s integráciou Azure Content Safety
    - Zabezpečenie dodávateľského reťazca s komplexným overovaním komponentov
    - Zabezpečenie OAuth a prevencia útokov Confused Deputy s implementáciou PKCE
    - Reakcia na incidenty a obnova s automatizovanými funkciami
    - Súlad a správa v súlade s regulačnými požiadavkami
    - Pokročilé bezpečnostné kontroly s architektúrou nulovej dôvery
    - Integrácia s bezpečnostným ekosystémom Microsoftu a komplexnými riešeniami
    - Neustály vývoj zabezpečenia prostredníctvom adaptívnych postupov
  - **Bezpečnostné riešenia Microsoftu**: Rozšírené pokyny na integráciu Prompt Shields, Azure Content Safety, Entra ID a GitHub Advanced Security
  - **Zdroje na implementáciu**: Komplexné odkazy na zdroje rozdelené do kategórií: oficiálna dokumentácia MCP, bezpečnostné riešenia Microsoftu, bezpečnostné štandardy a implementačné príručky

#### Pokročilé bezpečnostné kontroly (02-Security/) – Podniková implementácia
- **MCP-SECURITY-CONTROLS-2025.md**: Kompletná generálna úprava s bezpečnostným rámcom na podnikovej úrovni
  - **9 komplexných bezpečnostných oblastí**: Rozšírené z úrovne základných kontrol na podrobný podnikový rámec
    - Pokročilé overovanie a autorizácia s integráciou Microsoft Entra ID
    - Zabezpečenie tokenov a ochrana pred ich preposielaním pomocou komplexného overovania
    - Bezpečnostné kontroly relácií s prevenciou ich únosu
    - Bezpečnostné kontroly špecifické pre AI s prevenciou vkladania pokynov a otrávenia nástrojov
    - Prevencia útokov Confused Deputy so zabezpečením proxy servera OAuth
    - Zabezpečenie vykonávania nástrojov pomocou izolovaného prostredia
    - Bezpečnostné kontroly dodávateľského reťazca s overovaním závislostí
    - Kontroly monitorovania a detekcie s integráciou SIEM
    - Reakcia na incidenty a obnova s automatizovanými funkciami
  - **Príklady implementácie**: Pridané podrobné konfiguračné bloky YAML a príklady kódu
  - **Integrácia riešení Microsoftu**: Komplexné pokrytie bezpečnostných služieb Azure, GitHub Advanced Security a správy podnikových identít

#### Zabezpečenie pokročilých tém (05-AdvancedTopics/mcp-security/) – Implementácia pripravená na produkčné nasadenie
- **README.md**: Kompletné prepracovanie zamerané na implementáciu podnikového zabezpečenia
  - **Súlad s aktuálnou špecifikáciou**: Aktualizované podľa špecifikácie MCP 2025-06-18 vrátane povinných bezpečnostných požiadaviek
  - **Vylepšené overovanie**: Integrácia Microsoft Entra ID s komplexnými príkladmi pre .NET a Java Spring Security
  - **Integrácia zabezpečenia AI**: Implementácia Microsoft Prompt Shields a Azure Content Safety s podrobnými príkladmi v jazyku Python
  - **Pokročilé zmierňovanie hrozieb**: Komplexné príklady implementácie pre
    - Prevencia útokov Confused Deputy pomocou PKCE a overovania súhlasu používateľa
    - Prevencia preposielania tokenov pomocou overovania príjemcu a bezpečnej správy tokenov
    - Prevencia únosu relácie pomocou kryptografického viazania a behaviorálnej analýzy
  - **Integrácia podnikového zabezpečenia**: Monitorovanie pomocou Azure Application Insights, kanály detekcie hrozieb a zabezpečenie dodávateľského reťazca
  - **Kontrolný zoznam implementácie**: Jasné rozlíšenie medzi povinnými a odporúčanými bezpečnostnými kontrolami a výhodami bezpečnostného ekosystému Microsoftu

### Kvalita dokumentácie a súlad so štandardmi
- **Odkazy na špecifikáciu**: Všetky odkazy aktualizované na aktuálnu špecifikáciu MCP 2025-06-18
- **Bezpečnostný ekosystém Microsoftu**: Rozšírené pokyny na integráciu v celej bezpečnostnej dokumentácii
- **Praktická implementácia**: Pridané podrobné príklady kódu v .NET, Jave a Pythone s podnikovými vzormi
- **Organizácia zdrojov**: Komplexná kategorizácia oficiálnej dokumentácie, bezpečnostných štandardov a implementačných príručiek
- **Vizuálne označenia**: Jasné označenie povinných požiadaviek a odporúčaných postupov


#### Základné koncepty (01-CoreConcepts/) – Kompletná modernizácia
- **Aktualizácia verzie protokolu**: Aktualizované tak, aby odkazovalo na aktuálnu špecifikáciu MCP 2025-06-18 s verziovaním podľa dátumu (formát RRRR-MM-DD)
- **Spresnenie architektúry**: Vylepšené opisy hostiteľov, klientov a serverov odrážajú aktuálne architektonické vzory MCP
  - Hostitelia sú teraz jasne definovaní ako aplikácie umelej inteligencie, ktoré koordinujú viacero pripojení klientov MCP
  - Klienti sú opísaní ako konektory protokolu, ktoré udržiavajú vzťahy servera jedna k jednej
  - Servery sú rozšírené o scenáre lokálneho a vzdialeného nasadenia
- **Prepracovanie primitív**: Kompletná generálna úprava primitív serverov a klientov
  - Primitíva servera: zdroje (zdroje údajov), výzvy (šablóny), nástroje (spustiteľné funkcie) s podrobnými vysvetleniami a príkladmi
  - Primitíva klienta: vzorkovanie (dokončovanie LLM), vyžiadanie údajov (vstup používateľa), zaznamenávanie (ladenie/monitorovanie)
  - Aktualizované tak, aby zahŕňalo aktuálne vzory zisťovania (`*/list`), získavania (`*/get`)a vykonávania (`*/call`) metód
- **Architektúra protokolu**: Predstavený dvojvrstvový architektonický model
  - Dátová vrstva: základ JSON-RPC 2.0 so správou životného cyklu a primitívami
  - Transportná vrstva: STDIO (lokálny) a Streamable HTTP so SSE (vzdialené) transportné mechanizmy
- **Bezpečnostný rámec**: Komplexné bezpečnostné princípy vrátane výslovného súhlasu používateľa, ochrany súkromia údajov, bezpečného vykonávania nástrojov a zabezpečenia transportnej vrstvy
- **Vzory komunikácie**: Aktualizované správy protokolu znázorňujú inicializáciu, zisťovanie, vykonávanie a toky oznámení
- **Príklady kódu**: Aktualizované viacjazyčné príklady (.NET, Java, Python, JavaScript) tak, aby odrážali aktuálne vzory súprav SDK MCP

#### Zabezpečenie (02-Security/) – Komplexná generálna úprava zabezpečenia  
- **Súlad so štandardmi**: Úplný súlad s bezpečnostnými požiadavkami špecifikácie MCP 2025-06-18
- **Vývoj overovania**: Zdokumentovaný vývoj od vlastných serverov OAuth k delegovaniu na externého poskytovateľa identity (Microsoft Entra ID)
- **Analýza hrozieb špecifických pre AI**: Rozšírené pokrytie moderných vektorov útokov na AI
  - Podrobné scenáre útokov vložením pokynov s príkladmi z reálneho sveta
  - Mechanizmy otrávenia nástrojov a vzory útokov typu „rug pull“
  - Otrávenie kontextového okna a útoky zmätením modelu
- **Bezpečnostné riešenia Microsoftu pre AI**: Komplexné pokrytie bezpečnostného ekosystému Microsoftu
  - AI Prompt Shields s pokročilou detekciou, zvýrazňovaním a technikami oddeľovačov
  - Vzory integrácie Azure Content Safety
  - GitHub Advanced Security na ochranu dodávateľského reťazca
- **Pokročilé zmierňovanie hrozieb**: Podrobné bezpečnostné kontroly pre
  - Únos relácií so scenármi útokov špecifickými pre MCP a požiadavkami na kryptografické ID relácií
  - Problémy Confused Deputy v scenároch proxy MCP s výslovnými požiadavkami na súhlas
  - Zraniteľnosti preposielania tokenov s povinnými kontrolnými mechanizmami overovania
- **Zabezpečenie dodávateľského reťazca**: Rozšírené pokrytie dodávateľského reťazca AI vrátane základných modelov, služieb vkladania, poskytovateľov kontextu a rozhraní API tretích strán
- **Základy zabezpečenia**: Vylepšená integrácia s podnikovými bezpečnostnými vzormi vrátane architektúry nulovej dôvery a bezpečnostného ekosystému Microsoftu
- **Organizácia zdrojov**: Komplexné odkazy na zdroje rozdelené podľa typu (Oficiálna dokumentácia, štandardy, výskum, riešenia Microsoftu, implementačné príručky)

### Vylepšenia kvality dokumentácie
- **Štruktúrované vzdelávacie ciele**: Vylepšené vzdelávacie ciele s konkrétnymi a uskutočniteľnými výsledkami 
- **Krížové odkazy**: Pridané odkazy medzi súvisiacimi témami zabezpečenia a základných konceptov
- **Aktuálne informácie**: Všetky dátumy a odkazy na špecifikácie aktualizované podľa aktuálnych štandardov
- **Pokyny na implementáciu**: Do oboch častí boli doplnené konkrétne a uskutočniteľné pokyny na implementáciu

## 16. júl 2025

### Vylepšenia README a navigácie
- Navigácia v učebných osnovách v README.md bola úplne prepracovaná
- Nahradené `<details>` značky prístupnejším formátom založeným na tabuľkách
- V novom priečinku „alternative_layouts“ boli vytvorené alternatívne možnosti rozloženia
- Pridané príklady navigácie vo forme kariet, kariet so záložkami a rozbaľovacích panelov
- Aktualizovaná časť o štruktúre repozitára tak, aby zahŕňala všetky najnovšie súbory
- Vylepšená časť „Ako používať tieto učebné osnovy“ s jasnými odporúčaniami
- Aktualizované odkazy na špecifikáciu MCP tak, aby smerovali na správne adresy URL
- Pridaná časť o kontextovom inžinierstve (5.14) do štruktúry učebných osnov

### Aktualizácie študijnej príručky
- Študijná príručka bola kompletne upravená tak, aby zodpovedala aktuálnej štruktúre repozitára
- Pridané nové časti o klientoch a nástrojoch MCP a populárnych serveroch MCP
- Vizuálna mapa učebných osnov aktualizovaná tak, aby presne odrážala všetky témy
- Rozšírené opisy pokročilých tém tak, aby pokrývali všetky špecializované oblasti
- Aktualizovaná časť Prípadové štúdie tak, aby zodpovedala skutočným príkladom
- Pridaný tento komplexný zoznam zmien

### Príspevky komunity (06-CommunityContributions/)
- Pridané podrobné informácie o serveroch MCP na generovanie obrázkov
- Pridaná komplexná časť o používaní Claude vo VSCode
- Pridané pokyny na nastavenie a používanie terminálového klienta Cline
- Aktualizovaná časť o klientoch MCP tak, aby zahŕňala všetky populárne možnosti klientov
- Vylepšené príklady prispievania presnejšími ukážkami kódu

### Pokročilé témy (05-AdvancedTopics/)
- Všetky priečinky so špecializovanými témami boli usporiadané a používajú jednotné názvy
- Pridané materiály a príklady z oblasti kontextového inžinierstva
- Pridaná dokumentácia k integrácii agentov Foundry
- Vylepšená dokumentácia k integrácii zabezpečenia Entra ID

## 11. jún 2025

### Prvé vytvorenie
- Vydaná prvá verzia učebných osnov MCP pre začiatočníkov
- Vytvorená základná štruktúra všetkých 10 hlavných sekcií
- Implementovaná vizuálna mapa učebných osnov na navigáciu
- Pridané úvodné ukážkové projekty vo viacerých programovacích jazykoch

### Začíname (03-GettingStarted/)
- Vytvorené ukážky prvej implementácie servera
- Pridané pokyny na vývoj klienta
- Zahrnuté pokyny na integráciu klienta LLM
- Pridaná dokumentácia integrácie s VS Code
- Implementované udalosti odosielané serverom (SSE) ukážky servera

### Základné koncepty (01-CoreConcepts/)
- Pridané podrobné vysvetlenie architektúry klient-server
- Vytvorená dokumentácia kľúčových komponentov protokolu
- Zdokumentované vzory výmeny správ v MCP

## 23. mája 2025

### Štruktúra úložiska
- Inicializované úložisko so základnou štruktúrou priečinkov
- Vytvorené súbory README pre každú hlavnú sekciu
- Nastavená infraštruktúra na preklad
- Pridané obrazové materiály a diagramy

### Dokumentácia
- Vytvorený úvodný súbor README.md s prehľadom učebných osnov
- Pridaný CODE_OF_CONDUCT.md a SECURITY.md
- Nastavený súbor SUPPORT.md s pokynmi, ako získať pomoc
- Vytvorená predbežná štruktúra študijnej príručky

## 15. apríla 2025

### Plánovanie a rámec
- Počiatočné plánovanie učebných osnov MCP pre začiatočníkov
- Definované vzdelávacie ciele a cieľová skupina
- Navrhnutá štruktúra učebných osnov s 10 sekciami
- Vypracovaný koncepčný rámec pre ukážky a prípadové štúdie
- Vytvorené úvodné prototypy ukážok kľúčových konceptov

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->