# Záznam zmien: Učebné osnovy MCP pre začiatočníkov

Tento dokument zaznamenáva všetky významné zmeny v učebných osnovách (MCP) pre začiatočníkov. Zmeny sú uvedené v obrátenom chronologickom poradí (od najnovších).

## 10. decembra 2026

### Obnovenie nástrojov, príkladov modelov a závislostí

- Pridané voliteľné cvičenie [na vyhľadávanie kódu v lokálnom prostredí](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  s použitím dočasného repozitára a klienta a servera Python stdio. Vysvetľuje
  oprávnenia procesov, lokálne vyrovnávacie pamäte a vystavenie údajov modelu.
- Aktualizované aktuálne pokyny pre Inspector a spustiteľné príkazy na opravenú verziu
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Predchádzajúca verzia 2.17.0 je ovplyvnená
  [upstream bezpečnostným upozornením](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  V historických záznamoch o overení zostávajú verzie, ktoré sa testovali.
- Nahradené príklady zastaraných modelov v konfigurácii Foundry Toolbox
  a [lekcii o priamom generovaní](./05-AdvancedTopics/mcp-sampling/README.md)
  pomocou `gpt-5.6-sol`. Ukážka generovania používa uvažovanie v Responses API
  namiesto parametra temperature a vysvetľuje limity počtu výstupných tokenov.
- Aktualizované závislosti OpenAI, httpx2 a Azure Identity v dotknutých ukážkach.
  Modul 10 teraz kontroluje konzistentnosť súboru zámku a overuje zmrazené inštalácie `uv` aj
  s kontrolou hashov `pip` v CI.
- Uzamknutá verzia balíka `httpx2` v Module 11 bola aktualizovaná na `2.17.1`, kompatibilnú so zdokumentovaným
  prostredím Python 3.13, a pridaný balík `aiohttp`, ktorý vyžaduje asynchrónne Azure Identity.
- Opravené odkazy v lekcii klienta [C# na](./03-GettingStarted/02-client/README.md)
  oficiálne príklady promptov a zdrojov.

## 5. decembra 2026

### Riešenie zistení týkajúcich sa pripravenosti na verejné použitie

- Aktualizované nemenné prepísanie `cross-spawn` na upstream vydanie 7.1.1
  commitu a obnovené príslušné súbory npm lock pre
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Týmto sa nahrádza predchádzajúce zmiernenie vo verzii 7.1.0 pre novo zverejnené upozornenie;
  datovaný záznam o migrácii zostáva nezmenený.
- Pred preposlaním požiadaviek poskytovateľom odstránené neschválené vlastnosti baggage
  a na oboch lokálnych koncových bodoch tokenov odmietnuté viaceré metódy
  overovania klienta. Regresné testy v Pythone a TypeScripte pokrývajú opravy.
- Obnovená šablóna Microsoftu na hlásenie bezpečnostných problémov a ignorované lokálne
  varianty prostredia, vnorené výstupy zostavenia a vyrovnávacie pamäte pytest pri zachovaní
  šablón prostredia.
- Z riadenia zdrojového kódu odstránené tri vygenerované súbory MCP Apps. Pokyny ukážky
  teraz pred spustením zostavia jej balík používateľského rozhrania; čisté zostavenie a
  test zdrojov založený na SDK znova vygenerujú požadovaný výstup.
- Opravené aktuálne súhrny zhody, aktualizovaný dôkaz zo vzorového CI v README
  na najnovší beh vetvy main 37/zo 37 a nahradené dva nefunkčné ciele odznakov Watch
  a Star. Výsledky starších datovaných auditov zostávajú nezmenené.

### Dokončenie brány zhody klienta/a servera

- Pridaný ovládač SDK v Pythone obmedzený na loopback pre všetkých 32 požadovaných upstream klientskych
  scenárov bez východiskového stavu zlyhaní; zachované sú záznamy komunikácie pre každý scenár.
- Pridaný negatívny klient, ktorý musí zlyhať pri presnej kontrole chýbajúcich metadát.
  Testy spúšťača odmietajú chýbajúce dôkazy, neočakávané úspechy aj nesúvisiace zlyhania.
- Opravené ukladanie odpovedí na odbery do vyrovnávacej pamäte v kanonickej bráne Pythonu a pridané
  metadáta identity repliky. Štyri kontroly teraz prechádzajú, čím sa východiskový stav znížil z
  34 na 30; zostávajúce nedostatky sú výslovne uvedené, nejde o tvrdenie o úplnej zhode.
- Následná oprava pôvodu loopback znižuje tento východiskový stav na 29 kontrol,
  každá označená `not implemented in lesson scope`. Samostatná referenčná
  zostava prechádza 37/zo 37 požadovaných serverových scenárov bez východiskového stavu; jej
  výsledok nepotvrdzuje zhodu ukážky lekcie basket.
- Aktualizovaná dokumentácia [brány zhody](./.github/conformance/README.md), testovacia
  lekcia, matica schopností a správa o implementácii. Týmto sa nahrádza
  predchádzajúce tvrdenie o bráne zhody len pre server; historické výsledky zostávajú v histórii Git.

### Zachovanie datovaných dôkazov o vzdialenej interoperabilite

- Pridané [pozorovania komunikácie v Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  odmietnutá júlová sonda zisťovania a samostatné, výslovné staršie pripojenie
  vyjednané na verziu 2025-06-18 a so zoznamom nástrojov. Bez volaní nástrojov či prihlasovacích údajov.
- Pridaný pozorovateľ s možnosťou aktivácie a päť offline testov, ktoré odmietajú tiché zníženie verzie,
  oddeľujú zlyhania autorizácie a bránia tomu, aby sa starší katalóg označoval ako
  júlský dôkaz. Vzorové CI ich tiež znova spúšťa pri zmene záznamu.
- Aktualizované matica schopností a správa o implementácii, pričom zachované sú
  upozornenia týkajúce sa hostovaného koncového bodu Foundry a pozorovanie z 3. decembra.

## 4. decembra 2026

### Odstránenie produkčných nedostatkov v rozhodovacom dokumente

- Pridané praktické laboratóriá, každé s lokálnymi prípravkami a negatívnymi testami:
  - [Trvalé úlohy](./05-AdvancedTopics/mcp-tasks/README.md): voliteľné,
    trvalo uložené identifikátory, `tasks/update` vstup, zámer zrušenia a
    zamietnutý iný volajúci.
  - [Politika brány](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    smerovanie a `Mcp-Param-*` hlavičky kontrolované oproti telu, zvýšenie úrovne oprávnení podľa rozsahu
    a kontext sledovania W3C.
  - [Voliteľná téma podnikovej autentifikácie](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegovanie používateľa, poverenia klienta a výmena EMA ID-JAG s
    tromi odlišnými cieľovými skupinami.
  - [Zisťovanie neznamená dôveru](./06-CommunityContributions/discover-vs-trust/README.md):
    lokálne `server.json` overenie, rozšírenia Beta označené podľa fázy a
    voliteľná téma Skills porovnávajúca dôveryhodnú zručnosť so zmenenou.
  - [Migrácia novembrového partnerského uzla](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    staré a nové trasovania, zlyhanie pri tichom znížení verzie a migračná karta
    pre každý jazyk. Riešenia v Pythone, TypeScripte, C#, Ruste a Jave používajú
    rovnaké zmrazené partnerské uzly s vlastným SDK a každé dokazuje, že chyba
    oprávnení nikdy nevyberie staršiu revíziu.
  - [Dve skutočné repliky](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    a [návrh nástrojov](./08-BestPractices/tool-design/README.md).
- Rozšírené existujúce lekcie:
  - 3.18 doplnená o tok súhlasu v režime URL.
  - 3.19 doplnená o deduplikáciu na úrovni aplikácie a záznamník komunikácie.
  - 5.4 teraz kladie dôraz na explicitné argumenty, URI zdrojov a autorizáciu.
  - 5.6 premenovaná na „Priame volanie modelu“.
  - Vety o životnom cykle v lekciách 3.2 a 3.13 už netvrdia, že prvá
    požiadavka je vždy rovnaká.
- Bezstavová lekcia o jadre prenesená do Javy a Rustu a lekcia o viacerých okrúhlych cestách
  do Javy. Všetkých päť jazykov teraz v ukážkovom CI prehráva jeden spoločný záznam komunikácie.
  vo vzorovom CI.
- Zistené, že `serveStdio` SDK TypeScript 2.4.0 prestáva kontrolovať verziu protokolu
  po prvej modernej požiadavke. Bezstavová ukážka jadra v TypeScripte
  pridáva označenú kontrolu pre každú požiadavku, ktorá vracia `-32022`, a
  [migračná karta pre TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  vysvetľuje prečo.
- Aktualizované ukážky a testy jazyka C# z verzie `ModelContextProtocol` 2.4.0 na 2.4.1.
- Pridaný upstream pracovný postup overenia zhody uzamknutý na verziu
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Spúšťa server lekcie 3.17
  oproti zaznamenanému východiskovému stavu známych zlyhaní, vyžaduje, aby prípravný
  server prešiel všetkými požadovanými scenármi, a vyžaduje, aby zámerne poškodený
  server zlyhal pri kontrolách verzie.
- Aktualizované `AGENTS.md`: rozsah 00–12, datovaná matica SDK a
  rozlíšenie medzi výsledkami Inspector, obnovy balíkov a zhody.
- Pridané porty laboratórií v TypeScripte pre
  [laboratórium ukladania do vyrovnávacej pamäte](./04-PracticalImplementation/caching/typescript/README.md),
  a [laboratórium politiky brány](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  a základnú zmluvu
  [voliteľnej témy podnikovej autentifikácie](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Každé sa spúšťa vo vzorovom CI.
- Pridané zaznamenané trasovania do lekcií [streamovania v reálnom čase](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  a [doplnkových modulov spoľahlivosti](./08-BestPractices/reliability-sidecars/README.md):
  „opýtaj sa znova neskôr“, „daj mi vedieť, keď sa zmení katalóg“ a „povedz mi, ako sa darí tejto
  požiadavke“, vedľa seba, každé s jedným trasovaním zlyhania.
- Pridaná [matica schopností](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  uvádzajúca dôkaz alebo dôvod stavu NEOVERENÉ pre každú jazykovú bunku.

### Pridanie laboratórií pre odbery a ukladanie do vyrovnávacej pamäte

- Pridaná [lekcia 3.19](./03-GettingStarted/19-subscriptions/README.md) v
  Pythone: `subscriptions/listen` prúd s filtrom zdrojov,
  potvrdeným filtrom a ID odberu, vyprázdnenie vyrovnávacej pamäte pri `ResourceUpdated`,
  riadnom zatvorení servera a opätovné počúvanie s novým načítaním, pretože zmeškané
  udalosti sa neprehrávajú. V CI sa spúšťa osem testov SDK vrátane náhleho EOF prenosu,
  nového pripojenia, zosúladenia zastaranej vyrovnávacej pamäte a aktualizácií po obnove.
- Pridané [laboratórium ukladania do vyrovnávacej pamäte](./04-PracticalImplementation/caching/README.md) do
  modulu 4: `ttlMs` a `cacheScope` tipy, `use`/`refresh`/`bypass` režimy vyrovnávacej pamäte
  a vyraďovanie zastaraných kurzorov a zdieľané úložiská rozdelené na oddiely. Súkromné oddiely vyrovnávacej pamäte
  zahŕňajú overené poverenie a efektívny kontext autorizácie,
  nielen ID používateľa. Regresné testy pokrývajú znížené rozsahy, rotáciu tokenov,
  zmeny politiky a zmeny tenanta pre toho istého používateľa.
- Opravený denník správ v Inspector (príklad založený na prvotnom zisťovaní, nie
  povinné nadviazanie spojenia), poznámky k `ping` lekcii klienta a zisťovaniu,
  požiadavky `_meta` bezpečnostnej lekcie a položky spevnenia OAuth a
  formulácia o obnove odberov a fázy rozšírení v príručke z 2026-07-28.
  Osvedčené postupy teraz uvádzajú `task` typ výsledku z rozšírenia Tasks.

### Preposielanie blokovaných požiadaviek cez novú bránu

- Opravená brána TypeScriptu v lekcii 3.17, ktorá vracala HTTP 500 pre platné blokované
  požiadavky: pred preposlaním vyrovnávacej pamäte tela sa odstráni hlavička transfer-encoding
  prichádzajúcej požiadavky. Testy naprieč replikami teraz odosielajú blokované požiadavky priamo
  cez bránu každého jazyka bez testovacieho záznamníka.

### Oprava závislosti spúšťajúcej procesy v nových ukážkach

- Uzamknutá tranzitívna závislosť oboch nových ukážok TypeScriptu `cross-spawn` na
  overený upstream commit vydania 7.1.0, rovnako ako v existujúcich ukážkach.
  Tým sa opravuje [vloženie príkazu do dávkového súboru systému Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  a [vloženie argumentu v systéme Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  bez zmeny uzamknutých verzií MCP SDK.

### Pridanie ukážok elicitation s viacerými okružnými cestami

- Pridaná [lekcia 3.18](./03-GettingStarted/18-multi-round-trip/README.md) v
  Pythone, TypeScripte a C#: výber necitlivého štýlu s výslovnými rozhodnutiami
  používateľa, chráneným stavom, novými ID opakovaného pokusu a presným ozvením stavu.
- Pridané kontroly schopností, prijatia/odmietnutia/zrušenia, chybného vstupu, falšovania, vypršania platnosti,
  väzby/argumentov volajúceho a opakovaného prehratia oproti skutočným serverom a klientom SDK.
  Ukážka je iba na čítanie; ochrana stavu neznamená vynútenie jednorazového použitia.
- Odkaz na nové lekcie elicitation a explicitného kontextu z poznámky o náhrade
  [Sampling](./03-GettingStarted/14-sampling/README.md).
  Naďalej sa odporúčajú príklady priameho poskytovateľa ako náhrada generovania.

### Pridanie moderných bezstavových ukážok

- Pridaná [lekcia 3.17](./03-GettingStarted/17-stateless-core/README.md) v Pythone,
  TypeScripte a C#: skutočné zisťovanie, nezávislé metadáta požiadaviek, explicitné
  identifikátory basket viazané na volajúceho, dokumenty zo zoznamu povolených a dva poslucháče SDK
  za bránou s cyklickým rozdeľovaním požiadaviek.
- Pridané testy komunikácie a klienta SDK pre pokračovanie naprieč replikami, vlastníctvo,
  konzistentnosť hlavičiek, chyby verzie a súkromné tipy vyrovnávacej pamäte. Príklad používa
  výučbové identity loopback a zdieľané úložisko v rámci procesu, nie produkčné
  overovanie ani distribuovanú perzistenciu.

### Oprava zraniteľných závislostí dotenv

- Aktualizované riešenia klienta modelu Python a overovania s obmedzeným rozsahom z verzie
  `python-dotenv==1.2.1` na `1.2.2`, prvé opravené vydanie pre
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Upozornenie sa týka nasledovania symbolických odkazov počas `.env` prepisovania; tieto
  ukážky načítavajú súbory prostredia a nevolajú ovplyvnené API na zápis.
- Zvyšné dve upozornenia dotenv odkazovali na manifesty lekcie 3.14, odstránené vo vrstve
  odstránenia. GitHub teraz po odstránení hlási upozornenia 1602/a 1603 ako opravené
  po zlúčení odstránení do predvolenej vetvy; neboli manuálne zamietnuté.

### Odstránenie neplatných samostatných ukážok MCP

- Odstránený osamotený záznam klienta Rust: jeho zastaraný životný cyklus a neexistujúca
  sesterská cesta sú nahradené spustiteľným
  [moderným klientom Rust](./03-GettingStarted/02-client/solution/rust/README.md).
- Odstránený samostatný kód Sampling z lekcie 3.14, produktové zadanie a
  duplicitné porovnanie priameho poskytovateľa. Sampling zostáva zastaraný aj
  v rámci MRTR; [čím bol nahradený](./03-GettingStarted/14-sampling/README.md)
  odkazuje na klientov priameho poskytovateľa, priame generovanie a aktuálne elicitation.
- Aktualizovaná navigácia a členstvo v ukážkovej sade. Integrita pokračovania,
  expirácia, požiadavka/väzba na volajúceho a kontroly opakovaného prehratia zostávajú v
  testovacej fixtúre určenej iba na elicitation; nie je potrebný žiadny zastaraný payload Sampling.
- Zachovaná [lekcia o novinkách](./01-CoreConcepts/mcp-2026-07-28.md),
  lekcie modulu 05 o explicitnom kontexte a priamej generácii, ako aj historické
  záznamy uvedené nižšie. Verzie SDK sa nezmenili a nebola pridaná žiadna nová ukážka do učebných osnov.
- Prekladové súbory neboli upravené. Presné odstránenia, náhradné odkazy,
  limity overovania a zdroje na opätovné generovanie sú zaznamenané v
  [denníku migrácie](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit migrácie ukážok MCP 2026-07-28

Audit všetkých ukážok podľa [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
zistil, že úložisko už používa cieľové SDK, takže migrácia je malá. Celý
súpis a výsledky nájdete v súbore
[pracovnom/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Server databázových laboratórií (`11-MCPServerHandsOnLabs/solution`)** už nepoužíva
  zastaranú pomocnú funkciu SDK na zaznamenávanie protokolových správ. Nástroj reportu zaznamenáva sanitizovaný
  počet riadkov do stderr prostredníctvom modulu Pythonu `logging` , pretože schopnosť Logging
  je v špecifikácii 2026-07-28 zastaraná. Testy prenosu a anglický text laboratória
  boli aktualizované, aby tomu zodpovedali, a sada teraz prechádza bez upozornení na
  zastarané funkcie.
- **Server TypeScriptu cez stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  má teraz v popise balíka uvedenú špecifikáciu 2026-07-28 namiesto 2025-11-25.
  Kód už používal moderný `serveStdio` vstupný bod.
- Verzie SDK sa nezmenili; existujúce pripnuté verzie už zodpovedajú aktuálnym cieľom.

## 3. decembra 2026

Záznamy z tohto dátumu sú uvedené od najnovších.

### Pokrytie Microsoft Foundry Toolbox (vo fázach 1–3)

Zlúčené 3. decembra 2026 ako tri nadväzujúce PR:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fáza 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fáza 2) a
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fáza 3),
pričom každá nadväzovala na predchádzajúcu.

- **Vysvetlenie rozdielov medzi Foundry Toolkit, Toolbox a mostom MCP** v lekcii 3.7 a
  lekcii 5.13. Pridané vzájomne prepojené heslá do glosára pre Foundry Toolkit, Foundry
  Toolbox a most MCP, čím sa počet hesiel v
  [glosári](./00-Introduction/glossary.md) zvýšil na 45 (#1335).
- **Pridaná voliteľná lekcia 3.16,
  [Čo je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  označená ako *Voliteľné – vyžaduje cloud*. Uvádza nástroje toolboxu pomocou MCP
  Inspector a klienta Pythonu, vysvetľuje, že `require_approval=always`
  neblokuje volanie na koncovom bode a obsahuje kroky na vyčistenie. Offline
  testy sú v `03-GettingStarted/tests/python/test_toolbox.py`; živé testy
  so skutočným toolboxom sa nevykonali (#1336).
- **Pridaná voliteľná lekcia 5.18,
  [Hosťovaný agent s Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  označená ako *Voliteľné – vyžaduje cloud*, iba s ukážkami Pythonu a .NET. Volajúci
  sa pred použitím každého nástroja vyžadujúceho schválenie opýta používateľa a požiadavku zamietne, ak nikto
  nemôže odpovedať. Lekcia sa venuje aj pripínaniu verzií, vyhľadávaniu nástrojov a
  prihlasovaniu v mene používateľa, označuje funkcie Preview a obsahuje
  kroky na vyčistenie. Offline testy schvaľovania sa spúšťajú v CI (pytest pre Python a
  testovacím programom .NET); živé testy so skutočným toolboxom sa nevykonali
  (#1337).
- **Obe lekcie boli uvedené ako *Voliteľné – vyžaduje cloud*** v koreňovom súbore README,
  študijnej príručke a zoznamoch lekcií modulov 03 a 05. Pri každom zázname
  sa uvádza, že lekcia vyžaduje platené (zdroje Azure). Register overovania ukážok
  (`.github/samples.json`) teraz obsahuje ukážku Pythonu z lekcie 3.16 a
  projekty .NET z lekcie 5.18 a Dependabot kontroluje balíky NuGet v rámci
  `05-AdvancedTopics`.
- **Overovanie hlavnej vetvy:** Pri `main` revizii `8c13e61`bol
  [beh overovania ukážok](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  úspešný vo všetkých 31 úlohách (— jednej úlohe výberu a 30 úlohách projektov ukážok). Zahŕňajú
  testy Pythonu v module 03, ktoré pokrývajú lekciu 3.16, a úlohy Pythonu a .NET pre lekciu 5.18. Beh
  úloh
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  úspešne dokončil analýzu všetkých šiestich jazykov. Behy overovania ukážok pre dve skoršie
  zlúčené revízie boli zrušené, pretože pracovný postup ruší prebiehajúci beh,
  keď príde novší push. Testy ukážok sa spúšťajú offline; nepoužívali živý
  toolbox, zdroje Azure ani nasadený model.
- Kompatibilita Toolboxu s MCP `2026-07-28` nebola v tomto
  kurze otestovaná. Sledovací problém
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), bol
  uzavretý s poznámkou, že overovanie sa rieši s tímom Toolbox.
  Výsledok testu kompatibility tu nie je zaznamenaný.
- Zmeny anglického zdrojového textu si vyžadujú automatický opätovný preklad vrátane novej
  lekcie a súborov README ukážok. Vygenerované preklady a preložené obrázky
  neboli upravené.

### Vzdelávacia cesta pre začiatočníkov a aktuálny stav

Zlúčené v PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
až [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), jeden
PR pre každú oblasť. Išlo prevažne o zmenu dokumentácie, no štyri PR upravili aj
kód, notebooky alebo testy (uvedené nižšie).

- **Prepracovanie koreňového súboru README** so zameraním na rýchly začiatok, vzdelávacie ciele, päťstupňovú
  vzdelávaciu cestu, odhad úrovne a času a potrebné základné znalosti.
  Informácie o stave údržby boli presunuté z textu pre študentov do tohto
  zoznamu zmien a [správy o nápravných opatreniach](./REMEDIATION_REPORT.md).
- **Pridaný glosár** 42 základných pojmov v
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) a aktualizovaná
  bola [študijná príručka](./study_guide.md) o vzdelávacie cesty vrátane
  zrýchlenej trasy (00, 01, 03.01, 03.02, 03.13 a potom 02) s odhadmi času.
- **Upravených všetkých 13 modulov (00-12)** pre začiatočníkov, s jasnejšími cieľmi,
  predpokladmi a ďalšími krokmi. V každom PR modulu sú uvedené zmenené anglické
  zdrojové súbory.
- **Úpravy kódu a testov súvisiace s lekciami:**
  - Volania nástrojov navrhnuté modelom teraz vyžadujú schválenie v riešeniach klientskej knižnice LLM
    vo všetkých piatich jazykoch a lekcia MCP Apps označuje svoje ovládacie prvky
    (#1332).
  - Jednoduché riešenie autentifikácie v TypeScripte spracúva súbory tokenov v samostatnom
    module a obsahuje testy tokenov (#1332).
  - Pridaný test kalkulačky v Pythone
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) a
    test dokumentu databázového laboratória
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Upravené dva notebooky modulu 05 (#1323) a aktualizovaný register
    overovania ukážok (`.github/samples.json`) a jeho testy (#1332).
- **Overovanie hlavnej vetvy:** Pri `main` revizii `5fea3b7`bol
  [beh overovania ukážok](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  úspešný vo všetkých 29 úlohách (— jednej úlohe výberu a 28 úlohách projektov ukážok), pričom beh
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  úspešne dokončil analýzu všetkých šiestich jazykov. Tieto počty sa týkajú iba uvedených pracovných postupov.
  Nedokazujú, že sa spúšťa každý útržok z lekcií, a nepokrývajú živých
  poskytovateľov, grafické nástroje ani asistenčné technológie, ochranu súkromia súborov tokenov v systéme Windows
  ani uzavretie akéhokoľvek bezpečnostného upozornenia.
- Zmeny anglického zdrojového textu si vyžadujú automatický opätovný preklad. Od 2. decembra
  neboli zlúčené žiadne zmeny prekladov, takže preložené kópie môžu za týmito
  aktualizáciami zaostávať. Vygenerované preklady a preložené obrázky neboli upravené.

### Migrácia MCP 2026-07-28, pokrytie CI a aktualizácie závislostí

Zlúčené 3. decembra 2026 v PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) až
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Migrácia lekcií a ukážok prvej strany v moduloch 00–12** na MCP
  `2026-07-28`: bezstavové požiadavky, `server/discover`, metadáta požiadaviek,
  `resultType`a revidované pokyny k autorizácii a zabezpečeniu. Modulové
  PR: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)a
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Nahradenie zastaraných alebo nepodporovaných príkladov** (vymyslených API, zastaraných
  pomocných kanálov a nepodložených štatistických a súladových tvrdení) s
  aktuálnymi spustiteľnými príkladmi.
- **Zlúčené aktualizácie závislostí pre jednotlivé moduly** pre moduly 02, 03, 04 a
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), ako aj
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Úplná
  migrácia modulu 04 v #1301 nahrádza minimálnu aktualizáciu #1282.
- **Pridané overovanie ukážok a pokrytie aktualizácií** v
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): register
  ukážok, natívne overovanie filtrované podľa ciest, zisťovanie manifestov a
  pokrytie cez Dependabot. Pridaná bola aj [správa o nápravných opatreniach](./REMEDIATION_REPORT.md).
  Chýbajúce príkazy, nenulové kódy ukončenia a prázdne zisťovanie testov spôsobia zlyhanie namiesto
  preskočenia.
- **Zlúčené aktualizácie historických dokumentov** v
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Zlúčené bežné aktualizácie závislostí:** `@modelcontextprotocol/node` 2.1.0 v
  ukážke autentifikácie CIMD/DCR (#1304), nadradený rodičovský balík Spring Boot starter 4.2.0 (#1313),
  a pydantic, httpx a python-dotenv (#1314 až #1317).
- Zlúčené opravy nedokazujú, že bezpečnostné upozornenia GitHubu sú uzavreté.
  Správcovia by mali s oprávneným prístupom na kartu Security potvrdiť stavy upozornení, kontrolu tajných údajov a účinné
  nastavenia CodeQL. Podrobnosti zostávajú mimo tohto
  verejného súboru.

### Historický východiskový stav a navigácia k nápravným opatreniam

- Označená [správa o audite](./AUDIT_REPORT.md) ako historický východiskový stav k 2. decembru
  bez úprav jej pôvodných počtov alebo výsledkov ukážok.
- Pridaný odkaz na [správu o nápravných opatreniach](./REMEDIATION_REPORT.md) pre následné
  zmeny, aktuálne pokrytie overovaním a zostávajúce prekážky. Tento
  súvisiaci dokument bol zlúčený v
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Objasnené zodpovednosti hostiteľa, klienta, servera a modelu v koreňovom
  súbore README a študijnej príručke. Samotné verzie SDK nepreukazujú súlad.
- Zaznamenaný historický výpis stránkovaných upozornení Dependabot zo začiatku 3. decembra (185
  vrátených záznamov, z ktorých jeden už bol opravený) ako historický, nie ako aktuálny
  stav upozornení. Otvorené opravy neznamenajú aktuálne uzavretie; nedostupné nastavenia kontroly tajných údajov
  a zabezpečenia zostávajú neoverené.

## 2. decembra 2026

### Audit overovania a objasnenia protokolu

- Pridaná datovaná [správa o audite](./AUDIT_REPORT.md) s východiskovým stavom založeným na oficiálnych zdrojoch,
  inventárom ukážok, pozorovanými výsledkami príkazov, medzerami v pokrytí a
  zoradenými následnými úlohami. Ide o čiastočný audit, nie o potvrdenie bezpečnosti
  ani tvrdenie, že všetky ukážky fungujú.
- Opravený `2026-07-28` príklad MRTR, povinné polia výsledku a vyrovnávacej pamäte,
  odstránenia prenosov, požiadavky na zisťovanie a kontroly vydavateľa v odpovedi autorizácie.
  Objasnená ochrana integrity a väzba na volajúceho pri odrazenom stave.
- Rozlíšené zámerne zachované príklady starých SDK od dostupnosti aktuálnych SDK
  a opravené označenia Tasks a SSE v študijnej príručke.
- Pripravili sme samostatné opravy závislostí a kalkulačky v rozsahu modulov; ich
  overenie a stav zlúčenia sú zaznamenané v audítorskej správe a v prípade
  neskoršej migrácie aj v [správe o náprave](./REMEDIATION_REPORT.md).
- Zlúčili sme aj 2. decembra: klient Python teraz podporuje stránkovanie
  katalógu nástrojov ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  opravili sa nefunkčné odkazy na zdroje pokročilého zabezpečenia
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), príklady v jazyku Python
  sa zosúladili s podporovanými verziami MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))a
  prešli aj bežné aktualizácie závislostí (#1257 až #1269 a #1273 až
  #1276).
- Zmeny v anglickom zdroji si vyžadujú automatické opätovné preloženie. Vygenerované preklady
  ani preložené obrázky sa neupravovali.

## 9. septembra 2026

### Zosúladenie so záverečnou špecifikáciou MCP 2026-07-28

Aktualizovali sme anglické učebné materiály z odporúčaní pre kandidáta na vydanie a `2025-11-25`
základných odporúčaní na finálnu `2026-07-28` špecifikáciu MCP.

- **Aktualizovali sme**: odkazy na aktuálnu verziu a špecifikáciu, odporúčania pre bezstavové
  požiadavky `server/discover`, hlavičky Streamable HTTP a životný cyklus rozšírenia Tasks v 38 anglických dokumentačných súboroch.
  rozšírenia Tasks naprieč 38 anglickými dokumentačnými súbormi.
- **Opravili sme**: Elicitation teraz používa `elicitation/create`, Sampling používa
  `sampling/createMessage`a `InputRequiredResult.resultType` používa
  `"input_required"`.
- **Nahradili sme**: nepresnú lekciu o stave konverzácie Root Context lekciou o Roots zodpovedajúcou protokolu, ktorá pokrýva informatívne rady o súborovom systéme,
  aktuálny postup s viacerými výmenami a hranicami zabezpečenia
  a možnosti migrácie.
- **Objasnili sme, že**: Roots, Sampling, Logging a Dynamic Client Registration sú
  zastarané v `2026-07-28`, pričom sme zdokumentovali odporúčané náhrady a najskorší dátum
  odstránenia.
- **Označili sme**: ukážky, ktoré stále závisia od MCP `2025-11-25`, HTTP+SSE,
  inicializačných nadviazaní spojenia alebo relácií protokolu, ako zastarané príklady
  kompatibility namiesto toho, aby sa prezentovali ako súčasné implementácie.
- **Odporúčania týkajúce sa zabezpečenia**: Samostatné príručky zabezpečenia sme aktualizovali tak, aby používali
  autorizáciu pri každej požiadavke a explicitné identifikátory stavu aplikácie namiesto
  odstránených ID relácií protokolu. Uprednostňovaným spôsobom registrácie sú teraz Client ID Metadata Documents, pričom DCR je zdokumentované len na účely kompatibility.
  Uprednostňovaným spôsobom registrácie sú teraz Client ID Metadata Documents, pričom DCR je zdokumentované len na účely kompatibility.
- **Podporné materiály**: Aktualizovali sme študijnú príručku, kontrolný zoznam pre prispievateľov,
  prípadovú štúdiu Publora a prípadovú štúdiu APIM. Návod na APIM teraz odporúča
  aktuálny koncový bod Streamable HTTP `/mcp` namiesto zastaraného `/sse`.
- **Kanonické odkazy**: Nahradili sme vyradené a návrhové adresy URL špecifikácií v anglickom
  zdrojovom Markdowne verziovanými `2026-07-28` odkazmi, pričom sme zachovali explicitné
  odkazy na staršie verzie tam, kde ukážka naďalej používa staršie nástroje.
- **Stabilné názvy súborov**: Premenovali sme príručku k finálnej špecifikácii a dve príručky zabezpečenia,
  aby sme z názvov odstránili príponu kandidáta na vydanie a rok, a potom aktualizovali všetky anglické
  hypertextové odkazy na ich stabilné cesty.
- **Nová ukážka autorizácie**: Pridali sme otestovaný
  [zdrojový server MCP v jazyku TypeScript `2026-07-28` s prostriedkom](./02-Security/samples/cimd-dcr-auth/README.md)
  ktorý porovnáva uprednostňované Client ID Metadata Documents so zastaranou záložnou možnosťou Dynamic
  Client Registration. Ukážka obsahuje zisťovanie RFC 9728, overovanie JWKS,
  rozsahy pre jednotlivé nástroje, dvanásť testov a návod na nastavenie Auth0.
- **Rozsah prekladu**: Upravovali sa iba anglické zdrojové súbory; vygenerované
  preklady a preložené obrázky zostávajú nezmenené, pretože sa prekladajú automaticky.

## 29. júla 2026

### Nový sprievodný materiál k modulu 08: Bočné moduly spoľahlivosti a bezpečné opakovanie

Pridali sme sprievodnú lekciu nezávislú od dodávateľa pre nástroje MCP, ktoré spôsobujú skutočné
dôsledky v reálnom svete, v súlade s finálnou `2026-07-28` špecifikáciou.

- **Nové**: Sprievodná lekcia o bočnom module spoľahlivosti [používa príbeh z oblasti podpory, dva diagramy Mermaid a rozhodovací tok opakovania][reliability-sidecar]
  na vysvetlenie stabilných kľúčov operácií, atomického prijatia duplicít,
  zosúladenia, dôkazov a hraníc rozšírenia Tasks.
  zosúladenia, dôkazov a hraníc rozšírenia Tasks.
- **Nové**: Cvičenie s vkladaním porúch, napísané v Pythone so štandardnou knižnicou a SQLite,
  používa samostatné úložiská operácií a požiadaviek na podporu na znázornenie straty odpovede
  po potvrdení externého účinku. Šesť deterministických testov pokrýva naivné
  duplicitné vykonanie, obnovenie po reštarte so strážením, konflikty dátovej časti, výsledky z vyrovnávacej pamäte,
  aktívne nároky a súbežné prijatie duplicít.
- **Aktualizované**: Modul 08 teraz odkazuje na sprievodnú lekciu, uvádza
  finálny `2026-07-28` bezstavový model požiadaviek, rozlišuje pozorovateľnosť OpenTelemetry
  od zastaranej funkcie protokolovania MCP a obmedzuje svoj
  všeobecný príklad opakovania na operácie iba na čítanie.
- **Voliteľné**: Lekcia prepája prenosné koncepty s jednou označenou komunitnou
  implementáciou bez toho, aby sa hostovaná služba alebo sieťové volanie stali súčasťou
  cvičenia.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. júla 2026

### Nová lekcia: Kandidát na vydanie špecifikácie MCP 2026-07-28

Pridali sme informácie o pripravovanom `2026-07-28` kandidátovi na vydanie špecifikácie MCP (oznámenom 21. mája 2026; vydanie finálnej verzie je naplánované na 28. júla 2026), zhrnuté z [oficiálneho príspevku na blogu s oznámením](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Základom učebných materiálov naďalej zostáva **špecifikácia MCP 2025-11-25** až do vydania novej verzie, preto sa tieto informácie uvádzajú ako výhľadové odporúčania, nie ako prepísanie existujúcich lekcií.

- **Nové**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — úplná lekcia pokrývajúca bezstavové jadro protokolu (odstránenie `initialize` nadviazania spojenia a `Mcp-Session-Id`)nové `Mcp-Method`/`Mcp-Name` smerovacie hlavičky, `ttlMs`/`cacheScope` metadáta vyrovnávacej pamäte, W3C Trace Context v `_meta`formálny rámec rozšírení (MCP Apps a nové rozšírenie Tasks)šesť SEP na posilnenie autorizácie, zastaranie Roots/Sampling/Logging a prechod na plnú podporu JSON Schema 2020-12 pre schémy nástrojov.
- **Aktualizované** s výhľadovými odkazmi na novú lekciu:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): poznámka o verzii protokolu, sekcie Sampling/Roots/Logging/Tasks a „Čo ďalej“
  - [02-Security/README.md](./02-Security/README.md): upozornenie o posilnení autorizácie
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): upozornenie o bezstavovom prenose
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): upozornenie o zastaraní Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): upozornenie o zastaraní Logging a rozšírení Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): bezstavové/smerovanie relácií
  - [README.md](./README.md): poznámka „Výhľad“ v časti o špecifikácii a nová `1.1` položka v tabuľke modulov učebných materiálov
  - [study_guide.md](./study_guide.md): výhľadová odrážka v prehľade základných konceptov a datovaná doplňujúca poznámka
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): upozornenie o `mcp-session-id` prenose pred bezstavovým modelom požiadaviek
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): upozornenie v prehľade modulu o Root Contexts/a zastaraní Sampling a rozšírení Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): upozornenie o posilnení autorizácie

## 24. júna 2026

### Nová lekcia: Používanie MCP v aplikácii Copilot

- [časť Nástroje](./12-tooling/README.md) Pridaná časť o nástrojoch.
- [MCP v aplikácii Copilot](./12-tooling/01-copilot-app/README.md)

## 16. júna 2026

### Zosúladenie so špecifikáciou MCP a overenie ukážok

Overili sme učebné materiály podľa aktuálnej **špecifikácie MCP 2025-11-25** a najnovších oficiálnych súprav SDK, opravili zostávajúce zastarané odkazy na špecifikáciu a potvrdili, že základné ukážky sa stále zostavujú a spúšťajú.

#### Opravy verzií špecifikácie (2025-06-18 / 2025-03-26 → 2025-11-25)

Aktualizovali sme anglický obsah, ktorý stále uvádzal staršiu revíziu špecifikácie ako *aktuálny/najnovší* štandard, a odkazy sme presmerovali na kanonické `modelcontextprotocol.io` cesty k špecifikácii:
- **05-AdvancedTopics/mcp-security/README.md**: Aktualizovali sme banner „Aktuálny štandard“, úvod, nadpis základných princípov zabezpečenia, nadpis povinných požiadaviek, sekciu Microsoft Entra ID, odkazy v časti Referencie a zdroje a záverečné upozornenie o zabezpečení (8 odkazov) na verziu 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Aktualizovali sme odkaz na špecifikáciu v časti Ďalšie zdroje a banner „Aktuálny štandard“ na verziu 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Nahradili sme zastaraný odkaz na `2025-03-26` security-and-trust aktuálnou stránkou osvedčených postupov zabezpečenia pre verziu 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Aktualizovali sme odkaz na oficiálnu dokumentáciu Sampling na verziu 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Aktualizovali sme odkaz v prítomnom čase na „aktuálnu špecifikáciu MCP“ a odkaz na špecifikáciu v časti Ďalšie zdroje na verziu 2025-11-25 (historické poznámky o zastaraní SSE sme ponechali, aby zostali presné)

#### Overenie ukážok podľa aktuálnych súprav SDK

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` vyriešené `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` prešli bez chýb typov — existujúce `McpServer`/`StdioServerTransport` rozhrania API zostávajú platné
- **Python (03-GettingStarted/01-first-server/solution/python)**: Overené v izolovanom prostredí `.venv` s `mcp[cli]` (1.27.2); `py_compile` prešlo a `FastMCP.list_tools()` správne vrátilo `add` aj `subtract` nástroje
- Potvrdili sme, že všetky rozsahy verzií `@modelcontextprotocol/sdk` ukážok (`>=1.26.0` / `^1.26.0` / `^1.27.0`) sa bez problémov vyriešia na aktuálnu verziu `1.29.0` bez nekompatibilných zmien v rozhraní API

#### Zosúladenie pripnutých verzií závislostí (uzavretie rozdielov vo verziách)

Aktualizovali sme zastarané pripnuté verzie SDK, aby každá ukážka používala aktuálne vydanie MCP v súlade s konvenciou platnou v celom repozitári:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Aktualizovali sme `@modelcontextprotocol/sdk` z `^1.8.0` → `>=1.26.0` a aktualizovali zastaraný `"updated for MCP 2025-06-18"` popis balíka na `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** a **lab4/code/github_mcp_server/pyproject.toml**: Aktualizovali sme presnú pripnutú verziu `mcp==1.23.0` → `mcp>=1.26.0`; znova sme vygenerovali oba `uv.lock` súbory (`uv lock`) aby sa verzie v súboroch zámku vyriešili na aktuálnu verziu `mcp 1.27.2` a zostali zosúladené s manifestmi

#### Analýza medzier v učebných materiáloch — pokrytie funkcií najnovšej špecifikácie

Overili sme, že učebné materiály už pokrývajú všetky primitíva zavedené alebo/rozšírené v MCP 2025-11-25, takže v obsahu nezostali žiadne medzery:
- **Sampling**: Lekcia 03-GettingStarted/14-sampling a 05-AdvancedTopics/mcp-sampling
- **Elicitation (vrátane režimu URL)**: Zdokumentované v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Zdokumentované v 00-Introduction, 01-CoreConcepts a 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimentálne, dlhotrvajúce operácie)**: Zdokumentované v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features
- **Anotácie nástrojov** (`readOnlyHint` / `destructiveHint`): zdokumentované v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features

### Posilnenie zabezpečenia a náprava zraniteľností závislostí

Vykonali sme úplnú kontrolu zabezpečenia všetkých manifestov závislostí a zdrojového kódu ukážok a následne sme napravili všetky nahlásené odporúčania npm a jeden problém v kóde. Po náprave `npm audit` správy uvádzali **0 zraniteľností** v každom auditovanom adresári.

#### Zraniteľnosti závislostí npm (tranzitívne) — Opravené

Skontrolovali sme všetkých 15 potvrdených `package-lock.json` súborov. Zraniteľnosti sa obmedzovali na tranzitívne závislosti zavedené vývojovým nástrojom MCP Inspector, klientom OpenAI a MCP SDK; všetky sú teraz vyriešené bez narušenia funkčnosti ukážok:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** a **lab3/code/weather_mcp/inspector**: Aktualizoval `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), čím sa odstránili pribalené `ajv`, `brace-expansion`, `diff`, `path-to-regexp` a `ws` pridalo sa npm `overrides` záznam vynucujúci opravenú verziu `shell-quote@1.8.4` na odstránenie zostávajúcej kritickej bezpečnostnej chyby, ktorú obsahoval `concurrently`; oba súbory zámkov boli znovu vygenerované (teraz 0 zraniteľností)
- **03-GettingStarted/samples/typescript**: `npm audit fix` závislosť v tranzitívnom reťazci `qs` (stredne závažné zraniteľnosti) na opravenú verziu
- **03-GettingStarted/samples/javascript**: `npm audit fix` závislosť v tranzitívnom reťazci `hono` (stredne závažné zraniteľnosti) na opravenú verziu
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` závislosť v tranzitívnom reťazci `form-data` (závažnú zraniteľnosť) na opravenú verziu
- **03-GettingStarted/11-simple-auth/solution/typescript**: Vygeneroval chýbajúci `package-lock.json` aby bol projekt reprodukovateľný a auditovateľný (0 zraniteľností)

#### Oprava zabezpečenia na úrovni kódu (OWASP A03: Injekcia)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Odstránené `shell=True` z nástroja `open_in_vscode` predchádzajúce `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` umožňovalo interpretovať metaznaky shellu v ceste k priečinku ako príkazy `cmd.exe` (vektor injekcie príkazov). Teraz spúšťa vyriešený `Code.exe` priamo s priečinkom ako argumentom — bez shellu — čo je funkčne rovnocenné a bezpečné

#### Audit závislostí Pythonu

- Skontroloval som všetky sady požiadaviek Pythonu pomocou `pip-audit`. `05-AdvancedTopics` a `03-GettingStarted/samples/python` sa nenašli **žiadne známe zraniteľnosti** (ich `mcp` / `httpx` / `pydantic` / `python-dotenv` rozsahy sa vyriešia na aktuálne opravené verzie)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` označil tranzitívnu závislosť **`werkzeug` 3.1.1** s tromi upozorneniami na DoS útoky využívajúce názvy zariadení systému Windows — `safe_join` so tromi `CVE-2025-66221`, `CVE-2026-21860`, a `CVE-2026-27199` (všetky boli opravené vo verzii 3.1.6). Pridal sa explicitný bezpečnostný pin `werkzeug>=3.1.6` aby sa použila opravená verzia; overilo sa, že obmedzenie sa správne vyrieši pomocou `chainlit` / `mcp` / `semantic-kernel` zásobníka

### Zmena značky produktu

Celý obsah učebných materiálov bol aktualizovaný podľa zmeny značky produktov Microsoftu:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Aktualizovaný odkaz na komunitu Discord
- **AGENTS.md**: Aktualizovaná zmienka o serveri Discord
- **README.md**: Aktualizované zmienky o technologickom ekosystéme
- **study_guide.md**: Aktualizované zmienky o prípadových štúdiách
- **05-AdvancedTopics/README.md**: Aktualizovaný názov a opis modulu 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Aktualizovaná hlavička a opis sekcie
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Aktualizovaný celý názov a obsah modulu
- **05-AdvancedTopics/mcp-security-entra/README.md**: Aktualizovaný odkaz na súvisiacu časť
- **07-LessonsfromEarlyAdoption/README.md**: Aktualizované zmienky o prípadových štúdiách
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Aktualizovaná hlavička, odznaky a možnosti sekcie 9
- **08-BestPractices/README.md**: Aktualizovaný odkaz na komunitu Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Aktualizovaná zmienka o kanáli Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Aktualizovaná zmienka o nasadení modelu
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Aktualizovaná tabuľka služieb AI
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Aktualizované zmienky o prostriedkoch

#### AI Toolkit / AITK → Rozšírenie Microsoft Foundry Toolkit pre VS Code
- **README.md**: Aktualizované hlavné zmienky v učebných materiáloch
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Aktualizovaný názov modulu, prehľad a všetky hlavičky modulu
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Aktualizovaný názov, ciele vzdelávania, pokyny na nastavenie a zdroje
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Aktualizovaný názov, ciele vzdelávania, tabuľka hostiteľov MCP a odkazy na súvisiace časti
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Aktualizovaný názov, odznaky, predpoklady a zdroje
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Aktualizované zmienky o Agent Builderi a odkaz na spätnú väzbu
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Aktualizované predpoklady a zmienky o rozšírení

---

## 11. apríla 2026

### Nová lekcia, opravy dokumentácie a aktualizácie závislostí

#### Pridaný nový obsah učebných materiálov

**Modul 05 – Pokročilé témy**
- **Lekcia 5.17: Adverzariálne uvažovanie viacerých agentov s MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nová komplexná príručka o vzore adverzariálnej debaty pre systémy s viacerými agentmi
  - Diagram architektúry Mermaid: dvaja agenti → zdieľaný server MCP → prepis debaty → rozhodca → verdikt
  - Zdieľaný server nástrojov MCP (`web_search` + `run_python`) implementovaný v jazykoch Python a TypeScript
  - Protichodné systémové pokyny (ZA / PROTI / Rozhodca) s explicitnými požiadavkami na používanie nástrojov
  - Orchestrátor debaty v jazykoch Python, TypeScript a C# na správu kôl a smerovanie argumentov
  - Prepojenie MCP `ClientSession` na skutočné volania nástrojov orchestrátora
  - Tabuľka prípadov použitia (detekcia halucinácií, modelovanie hrozieb, kontrola návrhu API, overovanie faktov, výber technológií)
  - Bezpečnostné opatrenia: izolované spúšťanie, overovanie volaní nástrojov, obmedzenie rýchlosti, protokolovanie auditu
  - Štruktúrované cvičenie s tromi praktickými scenármi (kontrola kódu, architektonické rozhodnutie, moderovanie obsahu)

#### Opravy dokumentácie

**Modul 03 – Začíname**
- **05-stdio-server/README.md**: Opravený neúplný príklad servera TypeScript stdio — doplnená chýbajúca inštancia transportu (`new StdioServerTransport()`) a `server.connect(transport)` volanie, aby zodpovedali príkladom v jazykoch Python a .NET v rovnakej sekcii
- **14-sampling/README.md**: Opravený preklep — opravené `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Aktualizácie učebných materiálov

**Hlavný súbor README.md**
- Pridaná položka 5.17 (Adverzariálne uvažovanie viacerých agentov s MCP) do tabuľky učebných materiálov s priamym odkazom na novú lekciu

**05-AdvancedTopics/README.md**
- Do tabuľky lekcií pridaný riadok pre lekciu 5.17

**study_guide.md**
- Do myšlienkovej mapy a textového opisu pokročilých tém pridaná téma adverzariálneho uvažovania viacerých agentov s MCP

#### Opravy kódu a zabezpečenia

**Modul 05 – Adverzariálni agenti (`mcp-adversarial-agents`)**
- **Bezpečnostná oprava — injekcia príkazov**: Nahradená `execSync` interpolácia shellu použitím `execFile` + `promisify` v nástroji TypeScript `run_python` čím sa odstránila možnosť injekcie príkazov (Kód riadený LLM sa teraz odovzdáva ako doslovný prvok argv bez použitia shellu)
- **Prepojenie slučky nástrojov MCP**: Aktualizovaný orchestrátor debaty v jazyku Python tak, aby používal `AsyncAnthropic` klienta (namiesto blokujúceho synchrónneho volania `Anthropic`), odovzdával živý `ClientSession` priamo každému ťahu agenta, načítaval definície nástrojov pomocou `session.list_tools()` pri každom ťahu a odosielal `tool_use` bloky pomocou `session.call_tool()` v slučke, kým model nevygeneruje konečnú textovú odpoveď

#### Aktualizácie závislostí

- Aktualizovaná verzia `hono` na 4.12.12 vo viacerých balíkoch (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Aktualizovaná verzia `@hono/node-server` z 1.19.11 na 1.19.13 v balíkoch TypeScript
- Aktualizovaná verzia `cryptography` z 46.0.5 na 46.0.7 v balíkoch Python (laboratórne cvičenia 3 a 4 v 10-StreamliningAIWorkflows)
- Aktualizovaná verzia `lodash` z 4.17.23 na 4.18.1 v inspectore 10-StreamliningAIWorkflows

#### Preklady

- Synchronizované preklady pre viac ako 48 jazykov s najnovšími zmenami zdrojového textu (aktualizácia i18n)

---

## 5. februára 2026

### Overenie naprieč celým úložiskom a vylepšenia navigácie

#### Pridaný nový obsah učebných materiálov

**Modul 03 – Začíname**
- **12-mcp-hosts/README.md**: Nová komplexná príručka na nastavenie hostiteľov MCP
  - Príklady konfigurácie pre Claude Desktop, VS Code, Cursor, Cline a Windsurf
  - Šablóny konfigurácie JSON pre všetkých hlavných hostiteľov
  - Porovnávacia tabuľka typov transportu (stdio, SSE/HTTP, WebSocket)
  - Riešenie bežných problémov s pripojením
  - Osvedčené bezpečnostné postupy pri konfigurácii hostiteľa

- **13-mcp-inspector/README.md**: Nová príručka ladenia pre MCP Inspector
  - Spôsoby inštalácie (npx, globálne npm, zo zdrojového kódu)
  - Pripájanie k serverom cez stdio a HTTP/SSE
  - Testovanie postupov s nástrojmi, zdrojmi a výzvami
  - Integrácia MCP Inspector s VS Code
  - Bežné scenáre ladenia a ich riešenia

**Modul 04 – Praktická implementácia**
- **pagination/README.md**: Nová príručka implementácie stránkovania
  - Vzory stránkovania založeného na kurzoroch v jazykoch Python, TypeScript a Java
  - Spracovanie stránkovania na strane klienta
  - Stratégie návrhu kurzorov (nepriehľadné verzus štruktúrované)
  - Odporúčania na optimalizáciu výkonu

**Modul 05 – Pokročilé témy**
- **mcp-protocol-features/README.md**: Nový podrobný prehľad funkcií protokolu
  - Implementácia oznámení o priebehu
  - Vzory rušenia požiadaviek
  - Šablóny zdrojov so vzormi URI
  - Správa životného cyklu servera
  - Ovládanie úrovní protokolovania
  - Vzory spracovania chýb s kódmi JSON-RPC

#### Opravy navigácie (Aktualizovaných viac ako 24 súborov)

**Hlavné súbory README modulov**
 Teraz obsahujú odkazy na prvú lekciu AJ nasledujúci modul

**Doplnkové súbory 02-Security**
- Všetkých 5 doplnkových bezpečnostných dokumentov teraz obsahuje navigáciu „Čo ďalej“:

**Súbory 09-CaseStudy**
- Všetky súbory prípadových štúdií teraz obsahujú postupnú navigáciu:

**Laboratórne cvičenia 10-StreamliningAI**
Do prehľadu modulu 10 a modulu 11 bola pridaná sekcia „Čo ďalej“

#### Opravy kódu a obsahu

**Aktualizácie SDK a závislostí**
Opravená prázdna verzia openai na `^4.95.0`
Aktualizované SDK z verzie `^1.8.0` na `>=1.26.0`
Aktualizované pripnuté verzie mcp na `>=1.26.0`

**Opravy kódu**
Opravený neplatný model `gpt-4o-mini` na `gpt-4.1-mini`

**Opravy obsahu**
Opravený nefunkčný odkaz `READMEmd` → `README.md`, opravená hlavička učebných materiálov `Module 1-3` → `Module 0-3`, opravená cesta s rozlišovaním veľkých a malých písmen
Odstránený poškodený duplicitný obsah prípadovej štúdie 5

**Vylepšenia úvodných pokynov**
Doplnený vhodný úvod, ciele vzdelávania a predpoklady pre začiatočníkov

#### Aktualizácie učebných materiálov

**Hlavný súbor README.md**
- Pridané položky 3.12 (Hostitelia MCP), 3.13 (MCP Inspector), 4.1 (Stránkovanie), 5.16 (Funkcie protokolu) do tabuľky učebných materiálov

**Súbory README modulov**
Do zoznamu lekcií pridané lekcie 12 a 13
Pridaná sekcia Praktické príručky s odkazom na stránkovanie
Pridané lekcie 5.15 (Vlastný transport) a 5.16 (Funkcie protokolu)

**study_guide.md**
- Aktualizovaná myšlienková mapa o všetky nové témy: nastavenie hostiteľov MCP, MCP Inspector, stratégie stránkovania, podrobný prehľad funkcií protokolu

## 28. januára 2026

### Kontrola súladu so špecifikáciou MCP 2025-11-25

#### Rozšírenie základných konceptov (01-CoreConcepts/)
- **Nová primitíva klienta – Roots**: Pridaná komplexná dokumentácia o primitíve klienta Roots, ktorá umožňuje serverom porozumieť hraniciam súborového systému a povoleniam na prístup
- **Anotácie nástrojov**: Pridaná dokumentácia k anotáciám správania nástrojov (`readOnlyHint`, `destructiveHint`) pre lepšie rozhodovanie o vykonávaní nástrojov
- **Volanie nástrojov pri vzorkovaní**: Aktualizovaná dokumentácia o vzorkovaní tak, aby zahŕňala `tools` a `toolChoice` parametre na vyvolávanie nástrojov riadené modelom počas požiadaviek na vzorkovanie
- **Vyžiadanie údajov v režime URL**: Pridaná dokumentácia o vyžiadaní údajov prostredníctvom URL pri externých webových interakciách iniciovaných serverom
- **Úlohy (Experimentálne)**: Pridaná nová časť dokumentujúca experimentálnu funkciu Tasks na obaly trvalého vykonávania a odložené načítanie výsledkov
- **Podpora ikon**: Uvedené, že nástroje, zdroje, šablóny zdrojov a výzvy teraz môžu obsahovať ikony ako dodatočné metadáta

#### Aktualizácie dokumentácie
- **README.md**: Pridaný odkaz na verziu špecifikácie MCP 2025-11-25 a vysvetlenie verzovania podľa dátumu
- **study_guide.md**: Aktualizovaná mapa učebných osnov tak, aby v časti Základné koncepty zahŕňala Tasks a anotácie nástrojov; aktualizovaná časová značka dokumentu

#### Overenie súladu so špecifikáciou
- **Verzia protokolu**: Overené, že všetky odkazy v dokumentácii sa týkajú aktuálnej špecifikácie MCP 2025-11-25
- **Súlad architektúry**: Potvrdená dvojvrstvová architektúra (Dátová vrstva + transportná vrstva) presnosť dokumentácie
- **Dokumentácia primitív**: Overené primitíva servera (Zdroje, výzvy, nástroje) a primitíva klienta (Vzorkovanie, vyžiadanie údajov, zaznamenávanie, korene)
- **Transportné mechanizmy**: Overená presnosť dokumentácie transportov STDIO a Streamable HTTP
- **Bezpečnostné pokyny**: Potvrdený súlad s aktuálnou dokumentáciou osvedčených bezpečnostných postupov MCP

#### Zdokumentované kľúčové funkcie MCP 2025-11-25
- **Zisťovanie OpenID Connect**: Zisťovanie autorizačného servera prostredníctvom OIDC
- **Dokumenty metadát ID klienta OAuth**: Odporúčaný mechanizmus registrácie klientov
- **JSON Schema 2020-12**: Predvolená dialektová špecifikácia definícií schém MCP
- **Systém úrovní SDK**: Formalizované požiadavky na podporu funkcií SDK a ich údržbu
- **Štruktúra riadenia**: Formalizované pracovné skupiny a záujmové skupiny v riadení MCP

### Významná aktualizácia bezpečnostnej dokumentácie (02-Security/)

#### Workshop bezpečnostného summitu MCP (Sherpa) Integrácia
- **Nový praktický školiaci zdroj**: Pridaná komplexná integrácia s [Workshop bezpečnostného summitu MCP (Sherpa)](https://azure-samples.github.io/sherpa/) v celej bezpečnostnej dokumentácii
- **Pokrytie expedičnej trasy**: Zdokumentovaný celý postup medzi tábormi od základného tábora až po vrchol
- **Súlad s OWASP**: Všetky bezpečnostné pokyny sú teraz priradené k rizikám v príručke OWASP MCP Azure Security Guide

#### Integrácia OWASP MCP Top 10
- **Nová časť**: Do hlavného bezpečnostného súboru README pridaná tabuľka bezpečnostných rizík OWASP MCP Top 10 s opatreniami v Azure
- **Dokumentácia založená na rizikách**: Aktualizovaný súbor mcp-security-controls-2025.md; pre každú bezpečnostnú oblasť boli pridané odkazy na riziká OWASP MCP
- **Referenčná architektúra**: Pridaný odkaz na referenčnú architektúru a implementačné vzory v príručke OWASP MCP Azure Security Guide

#### Aktualizované bezpečnostné súbory
- **README.md**: Pridaný prehľad workshopu Sherpa, tabuľka expedičnej trasy, súhrn rizík OWASP MCP Top 10 a časť o praktickom školení
- **mcp-security-controls-2025.md**: Hlavička aktualizovaná na február 2026, pridané odkazy na riziká OWASP (MCP01-MCP08), opravený nesúlad verzie špecifikácie
- **mcp-security-best-practices-2025.md**: Pridaná časť o zdrojoch Sherpa a OWASP, aktualizovaná časová značka
- **mcp-best-practices.md**: Pridaná časť praktického školenia s odkazmi na Sherpa a OWASP
- **azure-content-safety-implementation.md**: Pridaný odkaz na OWASP MCP06, súlad s táborom 3 Sherpa a časť s ďalšími zdrojmi

#### Pridané odkazy na nové zdroje
- [Workshop bezpečnostného summitu MCP (Sherpa)](https://azure-samples.github.io/sherpa/)
- [Príručka OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Jednotlivé stránky rizík OWASP MCP (MCP01-MCP10)

### Súlad učebných osnov s celou špecifikáciou MCP 2025-11-25

#### Modul 03 – Začíname
- **Dokumentácia SDK**: Do oficiálneho zoznamu SDK pridané Go SDK; všetky odkazy na SDK aktualizované tak, aby zodpovedali špecifikácii MCP 2025-11-25
- **Vysvetlenie transportu**: Popisy transportov STDIO a HTTP Streaming aktualizované o výslovné odkazy na špecifikáciu

#### Modul 04 – Praktická implementácia
- **Aktualizácie SDK**: Pridané Go SDK; zoznam SDK aktualizovaný o odkaz na verziu špecifikácie
- **Špecifikácia autorizácie**: Odkaz na špecifikáciu autorizácie MCP aktualizovaný na aktuálnu verziu 2025-11-25

#### Modul 05 – Pokročilé témy
- **Nové funkcie**: Pridaná poznámka o nových funkciách špecifikácie MCP 2025-11-25 (Tasks, anotácie nástrojov, vyžiadanie údajov v režime URL, korene)
- **Bezpečnostné zdroje**: Do ďalších referencií pridané odkazy na OWASP MCP Top 10 a workshop Sherpa

#### Modul 06 – Príspevky komunity
- **Zoznam SDK**: Pridané SDK Swift a Rust; odkaz na špecifikáciu aktualizovaný na verziu 2025-11-25
- **Odkaz na špecifikáciu**: Odkaz na špecifikáciu MCP aktualizovaný na priamu adresu URL špecifikácie

#### Modul 07 – Poučenia z prvého nasadenia
- **Aktualizácie zdrojov**: Do ďalších zdrojov pridaný odkaz na špecifikáciu MCP 2025-11-25 a OWASP MCP Top 10

#### Modul 08 – Osvedčené postupy
- **Verzia špecifikácie**: Odkaz na špecifikáciu MCP aktualizovaný na verziu 2025-11-25
- **Bezpečnostné zdroje**: Do ďalších referencií pridané OWASP MCP Top 10 a workshop Sherpa

#### Modul 10 – Zefektívnenie pracovných postupov AI
- **Aktualizácia odznaku**: Odznak verzie MCP zmenený z verzie SDK (1.9.3) na verziu špecifikácie (2025-11-25)
- **Odkazy na zdroje**: Odkaz na špecifikáciu MCP aktualizovaný; pridaný OWASP MCP Top 10

#### Modul 11 – Praktické laboratóriá so serverom MCP
- **Odkaz na špecifikáciu**: Odkaz na špecifikáciu MCP aktualizovaný na verziu 2025-11-25
- **Bezpečnostné zdroje**: Do oficiálnych zdrojov pridaný OWASP MCP Top 10

## 18. decembra 2025

### Aktualizácia bezpečnostnej dokumentácie – špecifikácia MCP 2025-11-25

#### Osvedčené bezpečnostné postupy MCP (02-Security/mcp-best-practices.md) – Aktualizácia verzie špecifikácie
- **Aktualizácia verzie protokolu**: Aktualizované tak, aby odkazovalo na najnovšiu špecifikáciu MCP 2025-11-25 (vydanú 25. novembra 2025)
  - Všetky odkazy na verziu špecifikácie aktualizované z 2025-06-18 na 2025-11-25
  - Odkazy na dátum v dokumente aktualizované z 18. augusta 2025 na 18. decembra 2025
  - Overené, že všetky adresy URL špecifikácie smerujú na aktuálnu dokumentáciu
- **Overenie obsahu**: Komplexné overenie osvedčených bezpečnostných postupov podľa najnovších štandardov
  - **Bezpečnostné riešenia Microsoft**: Overená aktuálna terminológia a odkazy pre Prompt Shields (predtým „Detekcia rizika jailbreaku“), Azure Content Safety, Microsoft Entra ID a Azure Key Vault
  - **Zabezpečenie OAuth 2.1**: Potvrdený súlad s najnovšími osvedčenými bezpečnostnými postupmi OAuth
  - **Štandardy OWASP**: Overené, že odkazy na OWASP Top 10 for LLMs sú aktuálne
  - **Služby Azure**: Overené všetky odkazy na dokumentáciu Microsoft Azure a osvedčené postupy
- **Súlad so štandardmi**: Potvrdená aktuálnosť všetkých uvedených bezpečnostných štandardov
  - Rámec riadenia rizík AI NIST
  - ISO 27001:2022
  - Osvedčené bezpečnostné postupy OAuth 2.1
  - Bezpečnostné rámce a rámce súladu Azure
- **Implementačné zdroje**: Overené všetky odkazy a zdroje implementačných príručiek
  - Vzory autentifikácie Azure API Management
  - Príručky integrácie Microsoft Entra ID
  - Správa tajných údajov v Azure Key Vault
  - Kanály DevSecOps a riešenia monitorovania

### Zabezpečenie kvality dokumentácie
- **Súlad so špecifikáciou**: Zabezpečené splnenie všetkých povinných bezpečnostných požiadaviek MCP (MUSÍ/NESMIE) byť v súlade s najnovšou špecifikáciou
- **Aktuálnosť zdrojov**: Overené všetky externé odkazy na dokumentáciu Microsoftu, bezpečnostné štandardy a implementačné príručky
- **Pokrytie osvedčených postupov**: Potvrdené komplexné pokrytie autentifikácie, autorizácie, hrozieb špecifických pre AI, zabezpečenia dodávateľského reťazca a podnikových vzorov

## 6. októbra 2025

### Rozšírenie časti Začíname – pokročilé používanie servera a jednoduchá autentifikácia

#### Pokročilé používanie servera (03-GettingStarted/10-advanced)
- **Pridaná nová kapitola**: Predstavená komplexná príručka pokročilého používania serverov MCP, ktorá sa venuje bežným aj nízkoúrovňovým architektúram serverov.
  - **Bežný a nízkoúrovňový server**: Podrobné porovnanie a príklady kódu v jazykoch Python a TypeScript pre oba prístupy.
  - **Návrh založený na obslužných rutinách**: Vysvetlenie správy nástrojov/zdrojov/a výziev založenej na obslužných rutinách pri vytváraní škálovateľných a flexibilných implementácií serverov.
  - **Praktické vzory**: Príklady z reálneho sveta, v ktorých sú vzory nízkoúrovňových serverov užitočné pre pokročilé funkcie a architektúru.

#### Jednoduchá autentifikácia (03-GettingStarted/11-simple-auth)
- **Pridaná nová kapitola**: Podrobný návod na implementáciu jednoduchej autentifikácie v serveroch MCP.
  - **Koncepty autentifikácie**: Zrozumiteľné vysvetlenie rozdielu medzi autentifikáciou a autorizáciou a správy prihlasovacích údajov.
  - **Implementácia základnej autentifikácie**: Vzory autentifikácie založené na middleware v jazyku Python (Starlette) a TypeScripte (Express), s ukážkami kódu.
  - **Prechod k pokročilému zabezpečeniu**: Odporúčania, ako začať s jednoduchou autentifikáciou a prejsť na OAuth 2.1 a RBAC, s odkazmi na pokročilé bezpečnostné moduly.

Tieto doplnenia poskytujú praktické návody na vytváranie robustnejších, bezpečnejších a flexibilnejších implementácií serverov MCP a prepájajú základné koncepty s pokročilými vzormi pre produkčné prostredie.

## 29. septembra 2025

### Laboratóriá integrácie databáz do servera MCP – komplexná praktická vzdelávacia cesta

#### 11-MCPServerHandsOnLabs – nový ucelený učebný plán integrácie databáz
- **Kompletná vzdelávacia cesta pozostávajúca z 13 laboratórií**: Pridaný komplexný praktický učebný plán na vytváranie serverov MCP pripravených na produkciu s integráciou databázy PostgreSQL
  - **Implementácia z reálneho sveta**: Prípad použitia analytiky Zava Retail demonštrujúci vzory na podnikovej úrovni
  - **Štruktúrovaný postup učenia**:
    - **Laboratóriá 00–03: Základy** – Úvod, základná architektúra, zabezpečenie a viacerí nájomníci, nastavenie prostredia
    - **Laboratóriá 04–06: Vytvorenie servera MCP** – Návrh databázy a schémy, implementácia servera MCP, vývoj nástrojov  
    - **Laboratóriá 07–09: Pokročilé funkcie** – Integrácia sémantického vyhľadávania, testovanie a ladenie, integrácia s VS Code
    - **Laboratóriá 10–12: Produkcia a osvedčené postupy** – Stratégie nasadenia, monitorovanie a pozorovateľnosť, osvedčené postupy a optimalizácia
  - **Podnikové technológie**: Framework FastMCP, PostgreSQL s pgvector, vektory Azure OpenAI, Azure Container Apps, Application Insights
  - **Pokročilé funkcie**: Zabezpečenie na úrovni riadkov (RLS), sémantické vyhľadávanie, prístup k údajom viacerých nájomníkov, vektorové reprezentácie, monitorovanie v reálnom čase

#### Štandardizácia terminológie – prevod modulov na laboratóriá
- **Komplexná aktualizácia dokumentácie**: Systematicky aktualizované všetky súbory README v 11-MCPServerHandsOnLabs, aby používali terminológiu „Laboratórium“ namiesto „Modul“
  - **Nadpisy sekcií**: Vo všetkých 13 laboratóriách zmenené „Čo zahŕňa tento modul“ na „Čo zahŕňa toto laboratórium“
  - **Popis obsahu**: V celej dokumentácii zmenené „Tento modul poskytuje...“ na „Toto laboratórium poskytuje...“
  - **Ciele vzdelávania**: Zmenené „Na konci tohto modulu...“ na „Na konci tohto laboratória...“ 
  - **Navigačné odkazy**: Vo vzájomných odkazoch a navigácii prevedené všetky výskyty „Modul XX:“ na „Laboratórium XX:“
  - **Sledovanie dokončenia**: Zmenené „Po dokončení tohto modulu...“ na „Po dokončení tohto laboratória...“
  - **Zachované technické odkazy**: Zachované odkazy na moduly Pythonu v konfiguračných súboroch (napr. `"module": "mcp_server.main"`)

#### Vylepšenie študijnej príručky (study_guide.md)
- **Vizuálna mapa učebných osnov**: Pridaná nová časť „11. Laboratóriá integrácie databáz“ s komplexnou vizualizáciou štruktúry laboratórií
- **Štruktúra repozitára**: Rozšírené z desiatich na jedenásť hlavných častí s podrobným opisom 11-MCPServerHandsOnLabs
- **Pokyny k vzdelávacej ceste**: Vylepšené navigačné pokyny zahŕňajúce časti 00–11
- **Pokrytie technológií**: Pridané podrobnosti o integrácii FastMCP, PostgreSQL a služieb Azure
- **Výsledky vzdelávania**: Zdôraznený vývoj serverov pripravených na produkciu, vzory integrácie databáz a podnikové zabezpečenie

#### Vylepšenie štruktúry hlavného súboru README
- **Terminológia založená na laboratóriách**: Hlavný súbor README.md v 11-MCPServerHandsOnLabs aktualizovaný tak, aby sa dôsledne používala štruktúra „Laboratórium“
- **Organizácia vzdelávacej cesty**: Jasný postup od základných konceptov cez pokročilú implementáciu až po nasadenie do produkcie
- **Zameranie na reálny svet**: Dôraz na praktické vzdelávanie založené na práci s podnikovými vzormi a technológiami

### Zlepšenia kvality a jednotnosti dokumentácie
- **Dôraz na praktické učenie**: V celej dokumentácii posilnený praktický prístup založený na laboratóriách
- **Zameranie na podnikové vzory**: Zdôraznené implementácie pripravené na produkciu a bezpečnostné aspekty podnikových prostredí
- **Integrácia technológií**: Komplexné pokrytie moderných služieb Azure a vzorov integrácie AI
- **Postup učenia**: Jasná a štruktúrovaná cesta od základných konceptov po nasadenie do produkcie

## 26. septembra 2025

### Rozšírenie prípadových štúdií – integrácia s registrom GitHub MCP

#### Prípadové štúdie (09-CaseStudy/) – Zameranie na rozvoj ekosystému
- **README.md**: Významné rozšírenie o komplexnú prípadovú štúdiu registra GitHub MCP
  - **Prípadová štúdia registra GitHub MCP**: Nová komplexná prípadová štúdia skúmajúca spustenie registra MCP spoločnosťou GitHub v septembri 2025
    - **Analýza problému**: Podrobná analýza problémov s roztriešteným vyhľadávaním a nasadzovaním serverov MCP
    - **Architektúra riešenia**: Prístup spoločnosti GitHub s centralizovaným registrom a inštaláciou do VS Code jediným kliknutím
    - **Vplyv na podnikanie**: Merateľné zlepšenia pri zaškoľovaní vývojárov a ich produktivite
    - **Strategická hodnota**: Zameranie na modulárne nasadzovanie agentov a interoperabilitu medzi nástrojmi
    - **Rozvoj ekosystému**: Vymedzenie pozície ako základnej platformy na agentovú integráciu
  - **Vylepšená štruktúra prípadových štúdií**: Všetkých sedem prípadových štúdií aktualizovaných jednotným formátovaním a komplexnými opismi
    - Agenti pre cestovanie Azure AI: dôraz na orchestráciu viacerých agentov
    - Integrácia Azure DevOps: zameranie na automatizáciu pracovných postupov
    - Načítavanie dokumentácie v reálnom čase: implementácia konzolového klienta v jazyku Python
    - Generátor interaktívnych študijných plánov: konverzačná webová aplikácia Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Komplexný záver**: Prepracovaná záverečná časť zdôrazňujúca sedem prípadových štúdií pokrývajúcich viacero rozmerov implementácie MCP
    - Podniková integrácia, orchestrácia viacerých agentov, produktivita vývojárov
    - Kategorizácia vývoja ekosystému a vzdelávacích aplikácií
    - Rozšírené poznatky o architektonických vzoroch, stratégiách implementácie a osvedčených postupoch
    - Dôraz na MCP ako vyspelý protokol pripravený na produkčné nasadenie

#### Aktualizácie študijnej príručky (study_guide.md)
- **Vizuálna mapa učebných osnov**: Aktualizovaná myšlienková mapa zahŕňajúca GitHub MCP Registry v časti Prípadové štúdie
- **Opis prípadových štúdií**: Všeobecné opisy boli rozšírené na podrobný rozpis siedmich komplexných prípadových štúdií
- **Štruktúra úložiska**: Aktualizovaná časť 10, ktorá odráža komplexné pokrytie prípadových štúdií a konkrétne podrobnosti implementácie
- **Integrácia záznamu zmien**: Pridaný záznam z 26. septembra 2025 dokumentujúci pridanie GitHub MCP Registry a vylepšenia prípadových štúdií
- **Aktualizácie dátumov**: Aktualizovaná časová pečiatka v päte tak, aby odrážala najnovšiu revíziu (26. septembra 2025)

### Zlepšenia kvality dokumentácie
- **Zlepšenie konzistentnosti**: Zjednotené formátovanie a štruktúra prípadových štúdií vo všetkých siedmich príkladoch
- **Komplexné pokrytie**: Prípadové štúdie teraz zahŕňajú podnikové scenáre, produktivitu vývojárov a rozvoj ekosystému
- **Strategické umiestnenie**: Väčší dôraz na MCP ako základnú platformu na nasadzovanie agentových systémov
- **Integrácia zdrojov**: Aktualizované ďalšie zdroje vrátane odkazu na GitHub MCP Registry

## 15. septembra 2025

### Rozšírenie pokročilých tém – vlastné prenosy a kontextové inžinierstvo

#### Vlastné prenosy MCP (05-AdvancedTopics/mcp-transport/) – Nová príručka pokročilej implementácie
- **README.md**: Kompletná príručka implementácie vlastných mechanizmov prenosu MCP
  - **Prenos Azure Event Grid**: Komplexná implementácia bezserverového prenosu založeného na udalostiach
    - C#, TypeScript a Python s integráciou Azure Functions
    - Vzory architektúry riadenej udalosťami pre škálovateľné riešenia MCP
    - Prijímače webhookov a spracovanie správ založené na odosielaní
  - **Prenos Azure Event Hubs**: Implementácia prenosu na streamovanie s vysokou priepustnosťou
    - Možnosti streamovania v reálnom čase pre scenáre s nízkou latenciou
    - Stratégie rozdelenia na oblasti a správa kontrolných bodov
    - Dávkovanie správ a optimalizácia výkonu
  - **Vzory podnikovej integrácie**: Príklady architektúry pripravené na produkčné nasadenie
    - Distribuované spracovanie MCP naprieč viacerými Azure Functions
    - Hybridné architektúry prenosu kombinujúce viaceré typy prenosu
    - Trvácnosť a spoľahlivosť správ a stratégie spracovania chýb
  - **Zabezpečenie a monitorovanie**: Integrácia Azure Key Vault a vzory pozorovateľnosti
    - Autentifikácia pomocou spravovanej identity a princíp najnižších oprávnení
    - Telemetria v Application Insights a monitorovanie výkonu
    - Poistky proti kaskádovému zlyhaniu a vzory odolnosti voči chybám
  - **Testovacie platformy**: Komplexné stratégie testovania vlastných prenosov
    - Testovanie jednotiek pomocou testovacích náhrad a frameworkov na simuláciu
    - Integračné testovanie pomocou Azure Test Containers
    - Aspekty testovania výkonu a záťaže

#### Kontextové inžinierstvo (05-AdvancedTopics/mcp-contextengineering/) – Rozvíjajúca sa disciplína v oblasti AI
- **README.md**: Komplexný prieskum kontextového inžinierstva ako rozvíjajúcej sa oblasti
  - **Základné princípy**: Úplné zdieľanie kontextu, uvedomovanie si rozhodnutí o činnostiach a správa kontextového okna
  - **Súlad s protokolom MCP**: Ako návrh MCP rieši výzvy kontextového inžinierstva
    - Obmedzenia kontextového okna a stratégie postupného načítavania
    - Určovanie relevantnosti a dynamické získavanie kontextu
    - Spracovanie multimodálneho kontextu a bezpečnostné aspekty
  - **Prístupy k implementácii**: Jednovláknové architektúry v porovnaní s architektúrami viacerých agentov
    - Techniky rozdeľovania kontextu na časti a určovania priorít
    - Stratégie postupného načítavania a kompresie kontextu
    - Vrstvené prístupy ku kontextu a optimalizácia získavania
  - **Rámec merania**: Rozvíjajúce sa metriky na hodnotenie efektívnosti kontextu
    - Efektivita vstupov, výkon, kvalita a používateľská skúsenosť
    - Experimentálne prístupy k optimalizácii kontextu
    - Analýza zlyhaní a metodiky zlepšovania

#### Aktualizácie navigácie v učebných osnovách (README.md)
- **Vylepšená štruktúra modulov**: Aktualizovaná tabuľka učebných osnov tak, aby zahŕňala nové pokročilé témy
  - Pridané kontextové inžinierstvo (5.14) a vlastný prenos (5.15) položky
  - Jednotné formátovanie a navigačné odkazy vo všetkých moduloch
  - Aktualizované opisy tak, aby zodpovedali aktuálnemu rozsahu obsahu

### Vylepšenia štruktúry adresárov
- **Štandardizácia názvov**: Premenované „mcp transport“ na „mcp-transport“ kvôli konzistentnosti s ostatnými priečinkami pokročilých tém
- **Usporiadanie obsahu**: Všetky priečinky 05-AdvancedTopics teraz používajú jednotný vzor pomenovania (mcp-[topic])

### Vylepšenia kvality dokumentácie
- **Súlad so špecifikáciou MCP**: Všetok nový obsah odkazuje na aktuálnu špecifikáciu MCP 2025-06-18
- **Príklady vo viacerých jazykoch**: Komplexné príklady kódu v jazykoch C#, TypeScript a Python
- **Zameranie na podnikové prostredie**: Vzory pripravené na produkčné nasadenie a integrácia s cloudom Azure v celom obsahu
- **Vizuálna dokumentácia**: Diagramy Mermaid na vizualizáciu architektúry a tokov

## 18. augusta 2025

### Komplexná aktualizácia dokumentácie – štandardy MCP 2025-06-18

#### Osvedčené bezpečnostné postupy MCP (02-Security/) – Kompletná modernizácia
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Úplne prepracované v súlade so špecifikáciou MCP 2025-06-18
  - **Povinné požiadavky**: Doplnené výslovné požiadavky MUST/a MUST NOT z oficiálnej špecifikácie s jasnými vizuálnymi označeniami
  - **12 základných bezpečnostných postupov**: Zoznam 15 položiek bol prepracovaný na komplexné bezpečnostné oblasti
    - Zabezpečenie tokenov a autentifikácia s integráciou externého poskytovateľa identity
    - Správa relácií a zabezpečenie prenosu s kryptografickými požiadavkami
    - Ochrana pred hrozbami špecifickými pre AI s integráciou Microsoft Prompt Shields
    - Riadenie prístupu a oprávnenia podľa princípu najnižších oprávnení
    - Bezpečnosť obsahu a monitorovanie s integráciou Azure Content Safety
    - Zabezpečenie dodávateľského reťazca s komplexným overovaním komponentov
    - Zabezpečenie OAuth a prevencia útokov „Confused Deputy“ s implementáciou PKCE
    - Reakcia na incidenty a obnova s automatizovanými možnosťami
    - Súlad a riadenie v súlade s regulačnými požiadavkami
    - Pokročilé bezpečnostné opatrenia s architektúrou nulovej dôvery
    - Integrácia s bezpečnostným ekosystémom Microsoftu pomocou komplexných riešení
    - Neustály vývoj zabezpečenia s adaptívnymi postupmi
  - **Bezpečnostné riešenia Microsoftu**: Rozšírené pokyny na integráciu Prompt Shields, Azure Content Safety, Entra ID a GitHub Advanced Security
  - **Zdroje k implementácii**: Komplexné odkazy na zdroje rozdelené do kategórií: oficiálna dokumentácia MCP, bezpečnostné riešenia Microsoftu, bezpečnostné štandardy a príručky implementácie

#### Pokročilé bezpečnostné opatrenia (02-Security/) – Podniková implementácia
- **MCP-SECURITY-CONTROLS-2025.md**: Kompletná modernizácia s bezpečnostným rámcom na podnikovej úrovni
  - **9 komplexných bezpečnostných oblastí**: Základné opatrenia boli rozšírené na podrobný podnikový rámec
    - Pokročilá autentifikácia a autorizácia s integráciou Microsoft Entra ID
    - Zabezpečenie tokenov a ochrana pred ich preposielaním s komplexným overovaním
    - Bezpečnostné opatrenia pre relácie s prevenciou ich únosu
    - Bezpečnostné opatrenia špecifické pre AI s prevenciou vkladania pokynov a otrávenia nástrojov
    - Prevencia útokov „Confused Deputy“ pomocou zabezpečenia proxy OAuth
    - Zabezpečenie vykonávania nástrojov pomocou izolovaného prostredia a izolácie
    - Bezpečnostné opatrenia dodávateľského reťazca s overovaním závislostí
    - Opatrenia na monitorovanie a detekciu s integráciou SIEM
    - Reakcia na incidenty a obnova s automatizovanými možnosťami
  - **Príklady implementácie**: Pridané podrobné bloky konfigurácie YAML a príklady kódu
  - **Integrácia riešení Microsoftu**: Komplexné pokrytie bezpečnostných služieb Azure, GitHub Advanced Security a správy podnikových identít

#### Zabezpečenie pokročilých tém (05-AdvancedTopics/mcp-security/) – Implementácia pripravená na produkčné nasadenie
- **README.md**: Úplne prepracované pre implementáciu zabezpečenia v podnikovom prostredí
  - **Súlad s aktuálnou špecifikáciou**: Aktualizované podľa špecifikácie MCP 2025-06-18 s povinnými bezpečnostnými požiadavkami
  - **Vylepšená autentifikácia**: Integrácia Microsoft Entra ID s komplexnými príkladmi pre .NET a Java Spring Security
  - **Integrácia zabezpečenia AI**: Implementácia Microsoft Prompt Shields a Azure Content Safety s podrobnými príkladmi v jazyku Python
  - **Pokročilé zmierňovanie hrozieb**: Komplexné príklady implementácie pre
    - Prevencia útokov „Confused Deputy“ pomocou PKCE a overovania súhlasu používateľa
    - Prevencia preposielania tokenov pomocou overovania cieľovej skupiny a bezpečnej správy tokenov
    - Prevencia únosu relácií pomocou kryptografického viazania a behaviorálnej analýzy
  - **Integrácia podnikového zabezpečenia**: Monitorovanie v Azure Application Insights, kanály detekcie hrozieb a zabezpečenie dodávateľského reťazca
  - **Kontrolný zoznam implementácie**: Jasné rozlíšenie povinných a odporúčaných bezpečnostných opatrení a výhod bezpečnostného ekosystému Microsoftu

### Kvalita dokumentácie a súlad so štandardmi
- **Odkazy na špecifikácie**: Všetky odkazy aktualizované na aktuálnu špecifikáciu MCP 2025-06-18
- **Bezpečnostný ekosystém Microsoftu**: Rozšírené pokyny na integráciu v celej bezpečnostnej dokumentácii
- **Praktická implementácia**: Pridané podrobné príklady kódu v jazykoch .NET, Java a Python s podnikovými vzormi
- **Usporiadanie zdrojov**: Komplexná kategorizácia oficiálnej dokumentácie, bezpečnostných štandardov a príručiek implementácie
- **Vizuálne označenia**: Jasné rozlíšenie povinných požiadaviek a odporúčaných postupov


#### Základné pojmy (01-CoreConcepts/) – Kompletná modernizácia
- **Aktualizácia verzie protokolu**: Aktualizované odkazy na aktuálnu špecifikáciu MCP 2025-06-18 s verziovaním podľa dátumu (formát YYYY-MM-DD)
- **Spresnenie architektúry**: Vylepšené opisy hostiteľov, klientov a serverov tak, aby odrážali súčasné architektonické vzory MCP
  - Hostitelia sú teraz jasne definovaní ako aplikácie AI, ktoré koordinujú viacero pripojení klientov MCP
  - Klienti sú opísaní ako konektory protokolu, ktoré udržiavajú vzťah jedna k jednej so servermi
  - Servery sú rozšírené o scenáre lokálneho a vzdialeného nasadenia
- **Reštrukturalizácia primitív**: Kompletná modernizácia primitív servera a klienta
  - Primitívy servera: zdroje (zdroje údajov), výzvy (šablóny), nástroje (spustiteľné funkcie) s podrobnými vysvetleniami a príkladmi
  - Primitívy klienta: vzorkovanie (dokončovania LLM), získavanie informácií (vstup používateľa), zaznamenávanie (ladenie/monitorovanie)
  - Aktualizované o súčasné vzory zisťovania (`*/list`), získavania (`*/get`)a vykonávania (`*/call`) metód
- **Architektúra protokolu**: Predstavený model dvojvrstvovej architektúry
  - Dátová vrstva: základ JSON-RPC 2.0 so správou životného cyklu a primitívami
  - Transportná vrstva: STDIO (lokálny) a Streamable HTTP so SSE (vzdialený) mechanizmy prenosu
- **Bezpečnostný rámec**: Komplexné bezpečnostné princípy vrátane výslovného súhlasu používateľa, ochrany súkromia údajov, bezpečného vykonávania nástrojov a zabezpečenia transportnej vrstvy
- **Vzory komunikácie**: Aktualizované správy protokolu zobrazujú toky inicializácie, zisťovania, vykonávania a oznamovania
- **Príklady kódu**: Aktualizované viacjazyčné príklady (.NET, Java, Python, JavaScript) tak, aby odrážali súčasné vzory súpravy SDK MCP

#### Zabezpečenie (02-Security/) – Komplexná generálna oprava zabezpečenia  
- **Súlad so štandardmi**: Úplný súlad s bezpečnostnými požiadavkami špecifikácie MCP 2025-06-18
- **Vývoj autentifikácie**: Zdokumentovaný vývoj od vlastných serverov OAuth k delegovaniu na externých poskytovateľov identity (Microsoft Entra ID)
- **Analýza hrozieb špecifických pre AI**: Rozšírené pokrytie moderných vektorov útokov na AI
  - Podrobné scenáre útokov pomocou vkladania pokynov s príkladmi z reálneho sveta
  - Mechanizmy otrávenia nástrojov a vzory útokov typu „rug pull“
  - Otrávenie kontextového okna a útoky spôsobujúce zmätenie modelu
- **Bezpečnostné riešenia Microsoftu pre AI**: Komplexné pokrytie bezpečnostného ekosystému Microsoftu
  - AI Prompt Shields s pokročilými technikami detekcie, zvýrazňovania a oddeľovania
  - Vzory integrácie Azure Content Safety
  - GitHub Advanced Security na ochranu dodávateľského reťazca
- **Pokročilé zmierňovanie hrozieb**: Podrobné bezpečnostné opatrenia pre
  - Únos relácie so scenármi útokov špecifickými pre MCP a požiadavkami na kryptografické ID relácií
  - Problémy „Confused Deputy“ v scenároch proxy MCP s výslovnými požiadavkami na súhlas
  - Zraniteľnosti spôsobené preposielaním tokenov s povinnými overovacími opatreniami
- **Zabezpečenie dodávateľského reťazca**: Rozšírené pokrytie dodávateľského reťazca AI vrátane základných modelov, služieb vkladania, poskytovateľov kontextu a rozhraní API tretích strán
- **Základné zabezpečenie**: Vylepšená integrácia podnikových bezpečnostných vzorov vrátane architektúry nulovej dôvery a bezpečnostného ekosystému Microsoftu
- **Usporiadanie zdrojov**: Komplexné odkazy na zdroje kategorizované podľa typu (Oficiálna dokumentácia, štandardy, výskum, riešenia Microsoftu, príručky implementácie)

### Zlepšenia kvality dokumentácie
- **Štruktúrované vzdelávacie ciele**: Vylepšené vzdelávacie ciele s konkrétnymi a realizovateľnými výsledkami 
- **Krížové odkazy**: Pridané odkazy medzi súvisiacimi témami zabezpečenia a základných pojmov
- **Aktuálne informácie**: Všetky dátumy a odkazy na špecifikácie aktualizované podľa aktuálnych štandardov
- **Pokyny k implementácii**: V oboch častiach doplnené konkrétne a realizovateľné pokyny k implementácii

## 16. júla 2025

### Vylepšenia súboru README a navigácie
- Navigácia v učebných osnovách v README.md bola úplne prepracovaná
- Nahradené značky `<details>` prístupnejším formátom založeným na tabuľkách
- V novom priečinku „alternative_layouts“ boli vytvorené alternatívne možnosti rozloženia
- Pridané príklady navigácie vo forme kariet, kariet so záložkami a akordeónov
- Aktualizovaná časť o štruktúre úložiska tak, aby zahŕňala všetky najnovšie súbory
- Vylepšená časť „Ako používať tieto učebné osnovy“ s jasnými odporúčaniami
- Odkazy na špecifikáciu MCP aktualizované tak, aby smerovali na správne adresy URL
- Pridaná časť o kontextovom inžinierstve (5.14) do štruktúry učebných osnov

### Aktualizácie študijnej príručky
- Študijná príručka bola kompletne upravená tak, aby zodpovedala aktuálnej štruktúre úložiska
- Pridané nové časti o klientoch a nástrojoch MCP a obľúbených serveroch MCP
- Vizuálna mapa učebných osnov aktualizovaná tak, aby presne odrážala všetky témy
- Vylepšené opisy pokročilých tém tak, aby zahŕňali všetky špecializované oblasti
- Časť Prípadové štúdie aktualizovaná tak, aby odrážala skutočné príklady
- Pridaný tento komplexný záznam zmien

### Príspevky komunity (06-CommunityContributions/)
- Pridané podrobné informácie o serveroch MCP na generovanie obrázkov
- Pridaná komplexná časť o používaní Claude v aplikácii VSCode
- Pridané pokyny na nastavenie a používanie terminálového klienta Cline
- Časť o klientoch MCP aktualizovaná tak, aby zahŕňala všetky obľúbené možnosti klientov
- Vylepšené príklady príspevkov pomocou presnejších ukážok kódu

### Pokročilé témy (05-AdvancedTopics/)
- Všetky priečinky špecializovaných tém usporiadané pomocou jednotného pomenovania
- Pridané materiály a príklady kontextového inžinierstva
- Pridaná dokumentácia k integrácii agentov Foundry
- Vylepšená dokumentácia k bezpečnostnej integrácii Entra ID

## 11. júna 2025

### Počiatočné vytvorenie
- Vydaná prvá verzia učebných materiálov MCP pre začiatočníkov
- Vytvorená základná štruktúra všetkých 10 hlavných sekcií
- Implementovaná vizuálna mapa učebných materiálov na navigáciu
- Pridané úvodné ukážkové projekty vo viacerých programovacích jazykoch

### Začíname (03-GettingStarted/)
- Vytvorené prvé príklady implementácie servera
- Pridané pokyny na vývoj klienta
- Zahrnuté pokyny na integráciu klienta LLM
- Pridaná dokumentácia k integrácii s VS Code
- Implementované príklady (SSE) servera Server-Sent Events

### Základné koncepty (01-CoreConcepts/)
- Pridané podrobné vysvetlenie architektúry klient-server
- Vytvorená dokumentácia o kľúčových komponentoch protokolu
- Zdokumentované vzory zasielania správ v MCP

## 23. mája 2025

### Štruktúra repozitára
- Inicializovaný repozitár so základnou štruktúrou priečinkov
- Vytvorené súbory README pre každú hlavnú sekciu
- Nastavená infraštruktúra prekladov
- Pridané obrázky a diagramy

### Dokumentácia
- Vytvorený úvodný súbor README.md s prehľadom učebných materiálov
- Pridané CODE_OF_CONDUCT.md a SECURITY.md
- Nastavený súbor SUPPORT.md s pokynmi, ako získať pomoc
- Vytvorená predbežná štruktúra študijnej príručky

## 15. apríla 2025

### Plánovanie a rámec
- Počiatočné plánovanie učebných materiálov MCP pre začiatočníkov
- Definované vzdelávacie ciele a cieľová skupina
- Navrhnutá štruktúra učebných materiálov s 10 sekciami
- Vypracovaný koncepčný rámec pre príklady a prípadové štúdie
- Vytvorené úvodné prototypy príkladov kľúčových konceptov

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->