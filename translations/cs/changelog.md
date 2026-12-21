# Záznam změn: Kurikulum MCP pro začátečníky

Tento dokument slouží jako záznam všech významných změn provedených v (MCP) kurikulu pro začátečníky. Změny jsou zaznamenány v obráceném chronologickém pořadí (nejnovější změny jsou uvedeny jako první).

## 10. prosince 2026

### Aktualizace nástrojů, příkladů modelů a závislostí

- Přidáno volitelné cvičení [pro vyhledávání kódu v místním prostředí](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  s využitím jednorázového úložiště a klienta a serveru Python stdio. Vysvětluje
  oprávnění procesů, místní mezipaměti a vystavení dat modelu.
- Aktualizovány aktuální pokyny pro Inspector a spustitelné příkazy na opravenou verzi
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Starší verze 2.17.0 je ovlivněna
  [upozorněním od upstreamu](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  V historických záznamech ověření zůstávají uvedeny verze, které byly testovány.
- Nahrazeny příklady zastaralých modelů v konfiguraci Foundry Toolbox
  a [lekci přímého generování](./05-AdvancedTopics/mcp-sampling/README.md)
  za `gpt-5.6-sol`. Ukázka generování používá místo parametru temperature parametr reasoning effort rozhraní Responses API
  a vysvětluje limity počtu výstupních tokenů.
- Aktualizovány závislosti OpenAI, httpx2 a Azure Identity v dotčených ukázkách.
  Modul 10 nyní kontroluje konzistenci souboru zámků a ověřuje instalace s příznaky `uv` a
  kontrolou hashů `pip` v CI.
- Verze `httpx2` modulu 11 byla připnuta na `2.17.1`, která je kompatibilní s dokumentovaným běhovým prostředím
  Python 3.13; zároveň bylo přidáno `aiohttp`, které vyžaduje asynchronní Azure Identity.
- Opraveny [C# odkazy v lekci klienta](./03-GettingStarted/02-client/README.md)
  na oficiální příklady promptů a prostředků.

## 5. prosince 2026

### Řešení připomínek k připravenosti pro veřejnost

- Aktualizováno neměnné přepsání `cross-spawn` na upstreamovou verzi 7.1.1
  a obnoveny dotčené soubory zámků npm pro
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Tím se nahrazuje dřívější zmírnění dopadů verze 7.1.0 v souvislosti s nově zveřejněným upozorněním;
  záznam migrace s datem zůstává beze změny.
- Před přeposláním požadavků poskytovatelům byly odstraněny neschválené vlastnosti baggage
  a na obou místních koncových bodech tokenů bylo odmítnuto více metod ověřování klienta.
  Regresní testy v Pythonu a TypeScriptu pokrývají tyto opravy.
- Aktualizována šablona Microsoftu pro hlášení bezpečnostních problémů a byly ignorovány místní varianty
  prostředí, vnořený výstup sestavení a mezipaměti pytest, přičemž zůstaly zachovány
  šablony prostředí.
- Ze správy zdrojového kódu byly odstraněny tři vygenerované soubory MCP Apps. Pokyny
  ukázky nyní před spuštěním sestaví její balíček uživatelského rozhraní; čisté sestavení a
  test prostředků využívající SDK znovu vygenerují potřebný výstup.
- Opraveny aktuální souhrny shody, aktualizovány údaje README o CI ukázek
  na nejnovější běh 37/37 na hlavní větvi a nahrazeny dva nefunkční cíle odznaků Watch
  a Star. Dřívější výsledky auditů s datem zůstávají beze změny.

### Dokončení brány shody klienta/a serveru

- Přidán ovladač SDK v Pythonu omezený na loopback pro všech 32 požadovaných upstreamových scénářů klienta,
  bez výchozího stavu selhání; záznamy komunikace jednotlivých scénářů zůstávají zachovány.
- Přidán negativní klient, který musí selhat při přesné kontrole chybějících metadat.
  Testy spouštěče odmítají chybějící důkazy, neočekávané úspěchy i nesouvisející selhání.
- Opravena kanonická brána Pythonu, která ukládá odpovědi předplatných do vyrovnávací paměti, a přidána
  metadata identity repliky. Nyní procházejí čtyři kontroly, čímž se výchozí počet snižuje
  z 34 na 30; zbývající nedostatky jsou výslovně uvedeny, nejde o tvrzení úplné shody.
- Následná oprava loopback-Origin snižuje tento výchozí počet na 29 kontrol,
  každá je označena `not implemented in lesson scope`. Samostatná referenční
  fixture projde všech 37/požadovaných scénářů serveru bez výchozího stavu; její
  výsledek nepotvrzuje shodu ukázky lekce s basketem.
- Aktualizována [dokumentace brány](./.github/conformance/README.md), testování
  lekce, matice schopností a zpráva o implementaci. Tím se nahrazuje
  dřívější tvrzení o bráně pouze pro server; historické výsledky zůstávají v historii Git.

### Zachování datovaných důkazů vzdálené interoperability

- Přidána [pozorování komunikace v Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  včetně odmítnutého červencového zjišťovacího pokusu a samostatného výslovně uvedeného staršího připojení,
  které vyjednalo 2025-06-18 a vypsalo nástroje. Žádná volání nástrojů ani přihlašovací údaje.
- Přidán volitelný pozorovatel a pět offline testů, které odmítají tichý downgrade,
  rozlišují selhání autorizace a brání tomu, aby byl starší katalog
  popisován jako červencový důkaz. CI ukázek je také znovu spustí při změně záznamu.
- Aktualizována matice schopností a zpráva o implementaci; zachovány byly
  výhrady k hostovanému koncovému bodu Foundry a pozorování z 3. prosince.

## 4. prosince 2026

### Odstranění produkčních nedostatků v podkladech pro rozhodnutí

- Přidány praktické laboratoře, každá s místními fixture a negativními testy:
  - [Trvalé úlohy](./05-AdvancedTopics/mcp-tasks/README.md): volitelná,
    trvale uložená reference, `tasks/update` vstup, záměr zrušení a
    odmítnutí jiného volajícího.
  - [Zásady brány](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    směrování a `Mcp-Param-*` ověřování hlaviček podle těla, zvýšení oprávnění pro rozsah
    a kontext trasování W3C.
  - [Volitelná lekce podnikového ověřování](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegování uživatele, přihlašovací údaje klienta a výměna EMA ID-JAG se
    třemi odlišnými cílovými skupinami.
  - [Zjištění neznamená důvěru](./06-CommunityContributions/discover-vs-trust/README.md):
    místní `server.json` ověřování, rozšíření Beta označená podle fáze a
    volitelná lekce Skills porovnávající důvěryhodnou a pozměněnou dovednost.
  - [Migrace partnera z listopadu](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    staré a nové trasování, selhání při tichém downgradu a migrační karta
    pro každý jazyk. Řešení v Pythonu, TypeScriptu, C#, Rustu a Javě využívají
    stejné zmrazené partnery a vlastní SDK; každé dokládá, že chyba oprávnění nikdy nevybere
    starší revizi.
  - [Dvě skutečné repliky](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    a [návrh nástrojů](./08-BestPractices/tool-design/README.md).
- Rozšířeny stávající lekce:
  - 3.18 nyní obsahuje tok souhlasu v režimu URL.
  - 3.19 nyní obsahuje deduplikaci na úrovni aplikace a záznamník komunikace.
  - 5.4 nyní začíná explicitními argumenty, identifikátory URI prostředků a autorizací.
  - 5.6 byla přejmenována na „Přímé volání modelu“.
  - Věty o životním cyklu v lekcích 3.2 a 3.13 již netvrdí, že první
    požadavek je vždy stejný.
- Lekce o bezstavovém jádru byla převedena do Javy a Rustu a lekce s více výměnami
  do Javy. Všech pět jazyků nyní v CI ukázek přehrává jeden sdílený záznam komunikace.
  Záznam komunikace.
- Bylo zjištěno, že metoda `serveStdio` TypeScript SDK 2.4.0 přestává kontrolovat verzi protokolu
  po prvním moderním požadavku. Bezstavová ukázka jádra v TypeScriptu
  přidává označenou kontrolu pro každý požadavek, která vrací `-32022`, a
  [migrační karta TypeScriptu](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  vysvětluje proč.
- Aktualizovány ukázky a testy C# z verze `ModelContextProtocol` 2.4.0 na 2.4.1.
- Přidán upstreamový pracovní postup ověřování shody připnutý na
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Spouští server lekce 3.17
  podle zaznamenaného výchozího seznamu známých selhání, vyžaduje, aby testovací
  server prošel všemi požadovanými scénáři, a aby záměrně rozbitý
  server neprošel kontrolami verze.
- Aktualizován `AGENTS.md`: rozsah 00–12, datovaná matice SDK a
  rozdíly mezi výsledky Inspectoru, obnovením balíčků a shodou.
- Přidány porty do TypeScriptu pro
  [laboratoř ukládání do mezipaměti](./04-PracticalImplementation/caching/typescript/README.md),
  , [laboratoř zásad brány](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  a základní smlouvu
  [volitelné lekce podnikového ověřování](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  . Každá se spouští v CI ukázek.
- Přidána zaznamenaná komunikace do lekcí [streamování v reálném čase](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  a [postranních panelů spolehlivosti](./08-BestPractices/reliability-sidecars/README.md):
  „zkusit znovu později“, „říct mi, až se katalog změní“ a „říct mi, jak si vede tento
  požadavek“, vedle sebe, každé s jedním záznamem selhání.
- Přidána [matice schopností](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  uvádějící pro každou buňku jazyka důkazy, případně důvod stavu UNVERIFIED.

### Přidání laboratoří předplatného a ukládání do mezipaměti

- Přidána [lekce 3.19](./03-GettingStarted/19-subscriptions/README.md) v
  Pythonu: `subscriptions/listen` tok s filtrem prostředků,
  potvrzený filtr a ID předplatného, vyřazování položek z mezipaměti při `ResourceUpdated`,
  řádném ukončení serveru a opětovné naslouchání s novým načtením, protože zmeškané
  události se znovu nepřehrávají. Osm testů SDK se spouští v CI, včetně náhlého EOF přenosu,
  nového připojení, sladění zastaralé mezipaměti a aktualizací po obnovení.
- Přidána [laboratoř ukládání do mezipaměti](./04-PracticalImplementation/caching/README.md) do
  modulu 4: `ttlMs` a `cacheScope` nápovědy, `use`/`refresh`/`bypass` režimy
  mezipaměti, vyřazování zastaralých kurzorů a rozdělená sdílená úložiště. Soukromé oddíly mezipaměti
  zahrnují ověřené přihlašovací údaje a efektivní kontext autorizace,
  nejen ID uživatele. Regresní testy pokrývají zúžení rozsahů, rotaci tokenů,
  změny zásad a změny tenanta u stejného subjektu.
- Opraven protokol zpráv Inspectoru (jde o příklad, který začíná zjišťováním, nikoli o
  povinné navázání spojení), poznámky k lekci klienta o `ping` zjišťování, požadavky bezpečnostní lekce na
  a její `_meta` požadavky a položky zpevnění OAuth a také
  formulace o obnovení předplatného a fázích rozšíření v příručce z 28. 7. 2026.
  Osvědčené postupy nyní uvádějí `task` typ výsledku z rozšíření Tasks.

### Předávání blokovaných požadavků přes novou bránu

- Opravena brána TypeScriptu v lekci 3.17, která u platných blokovaných požadavků vracela HTTP 500,
  odstraněním hlavičky transfer-encoding příchozího požadavku před předáním jeho
  těla ve vyrovnávací paměti. Testy napříč replikami nyní posílají blokované požadavky přímo
  přes bránu každého jazyka, bez testovacího záznamníku.

### Oprava závislosti nových ukázek, která spouští procesy

- Připnuty tranzitivní závislosti obou nových ukázek v TypeScriptu `cross-spawn` na
  ověřené upstreamové potvrzení verze 7.1.0, stejně jako u stávajících ukázek.
  Tím se opravuje [vkládání příkazů do dávkových souborů systému Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  a [vkládání argumentů v systému Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  beze změny připnutí MCP SDK.

### Přidání ukázek vyžádání s více výměnami

- Přidána [lekce 3.18](./03-GettingStarted/18-multi-round-trip/README.md) v
  Pythonu, TypeScriptu a C#: výběr nenáročného na citlivé údaje s explicitními rozhodnutími
  uživatele, chráněným stavem, novými ID pro opakování pokusu a přesným ozvěnovým vrácením stavu.
- Přidány kontroly schopností, přijetí/odmítnutí/zrušení, chybného vstupu, manipulace, vypršení platnosti,
  volajícího/vazby argumentů a opakovaného přehrání proti skutečným serverům a klientům SDK.
  Náhled je pouze pro čtení; ochrana stavu nevynucuje jednorázové použití.
- Odkaz na nové lekce o vyžádání a explicitním kontextu byl přidán z poznámky
  [o náhradě Sampling](./03-GettingStarted/14-sampling/README.md).
  Jako doporučená náhrada generování zůstávají příklady s přímým poskytovatelem.

### Přidání moderních bezstavových ukázek

- Přidána [lekce 3.17](./03-GettingStarted/17-stateless-core/README.md) v Pythonu,
  TypeScriptu a C#: skutečné zjišťování, nezávislá metadata požadavků, explicitní
  reference basketu navázané na volajícího, dokumenty ze seznamu povolených položek a dva naslouchající klienti SDK
  za bránou s cyklickým rozdělováním požadavků.
- Přidány testy komunikace a klienta SDK pro pokračování napříč replikami, vlastnictví,
  konzistenci hlaviček, chyby verzí a soukromé nápovědy mezipaměti. Příklad používá
  výukové identity loopback a sdílené úložiště v rámci procesu, nikoli produkční
  ověřování ani distribuované uchovávání dat.

### Oprava zranitelných závislostí dotenv

- Aktualizována řešení klienta modelu v Pythonu a řešení omezeného ověřování z verze
  `python-dotenv==1.2.1` na `1.2.2`, první opravenou verzi pro
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Upozornění se týká následování symbolických odkazů při `.env` přepisování; tyto
  ukázky načítají soubory prostředí, místo aby volaly dotčená rozhraní API pro zápis.
- Další dvě upozornění dotenv se týkala manifestů lekce 3.14, které byly odstraněny ve vrstvě
  odstranění. GitHub nyní po odstranění/až na výchozí větev hlásí upozornění 1602 a 1603 jako opravená; nebyla ručně zamítnuta.
  Odebrání neplatných samostatných ukázek MCP

### Odstraněn osiřelý výpis klienta Rust: jeho zastaralý životní cyklus a neexistující

- sesterská cesta jsou nahrazeny spustitelným
  moderním klientem Rust
  [Odstraněny samostatný kód Sampling, zadání produktu a](./03-GettingStarted/02-client/solution/rust/README.md).
- duplicitní porovnání přímých poskytovatelů z lekce 3.14. Sampling zůstává zastaralý i
  v rámci MRTR;
  náhrada za něj [odkazuje na klienty přímých poskytovatelů, přímé generování a aktuální vyžádání.](./03-GettingStarted/14-sampling/README.md)
  .
- Aktualizována navigace a příslušnost ukázkové sady. Kontrola integrity pokračování,
  platnosti, vazby požadavku na volajícího/a opakovaného přehrání zůstává v
  testovací přípravě určené pouze pro elicitation; není potřeba žádný zastaralý payload Sampling.
- Zachována lekce [co se změnilo](./01-CoreConcepts/mcp-2026-07-28.md),
  lekce modulu 05 o explicitním kontextu a přímém generování i historické
  záznamy níže. Verze SDK se nezměnily a nebyla přidána žádná nová ukázka kurikula.
- Soubory překladů nebyly upraveny. Přesné odstranění, náhradní odkazy,
  omezení validace a zdroje pro opětovné generování jsou zaznamenány v
  [protokolu migrace](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit migrace ukázek MCP z 28. 7. 2026

Audit všech ukázek podle [specifikace MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28)
zjistil, že repozitář už používá cílové sady SDK, takže migrace je malá. Úplný
inventář a výsledky jsou v dokumentu
[pracovní/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Server databázových laboratoří (`11-MCPServerHandsOnLabs/solution`)** už nevolá
  zastaralou pomocnou funkci protokolu logování SDK. Nástroj pro sestavy zaznamenává sanitizovaný
  počet řádků do stderr pomocí modulu Pythonu `logging` , protože schopnost Logging
  je ve specifikaci 2026-07-28 zastaralá. Testy přenosu a anglický text laboratorní úlohy
  byly upraveny, aby tomu odpovídaly, a sada nyní prochází, když jsou upozornění na zastaralé funkce
  považována za chyby.
- **Server TypeScriptu používající stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  má nyní v popisu balíčku uvedenou specifikaci 2026-07-28 místo 2025-11-25.
  Kód už používal moderní `serveStdio` vstupní bod.
- Verze SDK se nezměnily; stávající pevně určené verze už odpovídají současným cílům.

## 3. prosince 2026

Záznamy k tomuto datu jsou uvedeny od nejnovějšího.

### Pokrytí Microsoft Foundry Toolbox (ve fázích 1–3)

Sloučeno 3. prosince 2026 jako tři navazující PR:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fáze 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fáze 2) a
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fáze 3),
, přičemž každá vychází z předchozí.

- **Vysvětlení rozdílů mezi Foundry Toolkit, Toolbox a mostem MCP** v lekci 3.7 a
  lekci 5.13. Přidány vzájemně propojené položky glosáře pro Foundry Toolkit, Foundry
  Toolbox a most MCP, čímž se počet položek v
  [glosáři](./00-Introduction/glossary.md) zvýšil na 45 (#1335).
- **Přidána volitelná lekce 3.16,
  [Co je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  označená jako *Volitelné – vyžaduje cloud*. Uvádí nástroje toolboxu pomocí MCP
  Inspectoru a klienta Pythonu, vysvětluje, že `require_approval=always`
  neblokuje volání na koncovém bodě, a obsahuje kroky pro vyčištění. Offline
  testy jsou v `03-GettingStarted/tests/python/test_toolbox.py`; živá spuštění
  se skutečným toolboxem neproběhla (#1336).
- **Přidána volitelná lekce 5.18,
  [Hostovaný agent s Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  označená jako *Volitelné – vyžaduje cloud*, s ukázkami pouze v Pythonu a .NET. Volající
  požádá uživatele o schválení před použitím každého nástroje, který je vyžaduje, a požadavek zamítne, pokud
  nikdo nemůže odpovědět. Lekce se věnuje také připínání verzí, vyhledávání nástrojů a
  přihlašování jménem uživatele, označuje funkce Preview a obsahuje
  kroky pro vyčištění. Offline testy schvalování se spouštějí v CI (pomocí pytest pro Python a
  testovacího spouštěče .NET); živá spuštění se skutečným toolboxem neproběhla
  (#1337).
- **Obě lekce jsou uvedeny jako *Volitelné – vyžaduje cloud*** v kořenovém souboru README,
  studijní příručce a seznamech lekcí modulů 03 a 05. U každé položky
  je uvedeno, že lekce vyžaduje placené prostředky (Azure). Registr validace ukázek
  (`.github/samples.json`) nyní obsahuje ukázku v Pythonu z lekce 3.16 a projekty .NET z lekce
  5.18 a Dependabot kontroluje balíčky NuGet v rámci
  `05-AdvancedTopics`.
- **Validace hlavní větve:** Při `main` revizi `8c13e61`proběhlo
  [spuštění validace ukázek](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  úspěšně ve všech 31 úlohách (, jedné úloze výběru a 30 úlohách projektů ukázek). Patří sem
  testy Pythonu v modulu 03, které pokrývají lekci 3.16, a úlohy Pythonu a .NET pro lekci 5.18. Spuštění
  CodeQL
  [úspěšně dokončilo analýzu všech šesti jazyků. Spuštění validace ukázek pro dva předchozí](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  revizní commity byla zrušena, protože workflow ruší právě probíhající běh,
  když dorazí novější push. Testy ukázek probíhají offline; žádný nepoužíval živý
  toolbox, prostředky Azure ani nasazený model.
  Kompatibilita Toolboxu s MCP
- nebyla v tomto kurzu `2026-07-28` testována. Sledovací issue,
  , byla
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)uzavřena s poznámkou, že se validace dále řeší s týmem Toolbox.
  Není zde zaznamenán žádný výsledek testu kompatibility.
  Změny anglického zdroje je potřeba automaticky znovu přeložit, včetně nové
- lekce a souborů README ukázek. Vygenerované překlady ani přeložené obrázky
  nebyly upraveny.
  Začátečnická výuková cesta a aktuální stav

### Sloučeno v PR

až [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
, po jednom [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)PR pro každou oblast. Šlo převážně o změny dokumentace, ale čtyři z PR upravovaly také
kód, notebooky nebo testy
uvedené níže (Přepracován kořenový soubor README).

- **se zaměřením na rychlý začátek, cíle učení, pětistupňovou** výukovou cestu, odhad úrovně a času a nezbytné vstupní znalosti.
  Informace o stavu údržby přesunuty z textu pro studenty do tohoto
  protokolu změn a
  zprávy o nápravných opatřeních [Přidán glosář](./REMEDIATION_REPORT.md).
- **42 základních pojmů v** a aktualizována
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) studijní příručka
  výukovými cestami včetně [zrychlené cesty](./study_guide.md) 00, 01, 03.01, 03.02, 03.13 a poté 02
  s odhady času. (Upraveno všech 13 modulů) pro začátečníky; cíle,
- **předpoklady a další kroky jsou nyní jasnější. PR jednotlivých modulů uvádí změněné anglické (00-12)** zdrojové soubory.
  Změny kódu a testů souběžně s úpravami lekcí
  Volání nástrojů navržená modelem nyní vyžadují schválení v řešeních s klientem LLM
- **ve všech pěti jazycích a lekce MCP Apps označuje své ovládací prvky:**
  - Řešení simple-auth v TypeScriptu zpracovává soubory tokenů ve vyhrazeném
    modulu a obsahuje testy tokenů
    (#1332).
  - Přidán test kalkulačky v Pythonu
    a (#1332).
  - test dokumentu databázové laboratoře
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) Upraveny dva notebooky modulu 05
    a aktualizován registr validace ukázek
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - a jeho testy (#1323) Validace hlavní větve
    Při (`.github/samples.json`) revizi (#1332).
- **proběhlo:** spuštění validace ukázek `main` úspěšně ve všech 29 úlohách `5fea3b7`, jedné úloze výběru a 28 úlohách projektů ukázek
  [a](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  spuštění CodeQL (úspěšně dokončilo analýzu všech šesti jazyků. Tyto počty se vztahují pouze k uvedeným workflow.)Nejde o důkaz, že se spustí každý úryvek lekce, a nezahrnují živé
  [poskytovatele, grafické nástroje ani asistenční technologie, ochranu soukromí souborů tokenů ve Windows](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  ani uzavření bezpečnostních upozornění.
  Změny anglického zdroje je potřeba automaticky znovu přeložit. Od 2. prosince nebyly
  sloučeny žádné změny překladů, takže lokalizované kopie mohou za těmito
  aktualizacemi zaostávat. Vygenerované překlady ani přeložené obrázky nebyly upraveny.
- Migrace MCP 2026-07-28, pokrytí CI a aktualizace závislostí
  Sloučeno 3. prosince 2026 v PR
  až

### Migrace lekcí a ukázek první strany v modulech 00–12

na MCP
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) : bezstavové požadavky,
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **, metadata požadavků,** a revidované pokyny k autorizaci a zabezpečení. PR
  `2026-07-28`modulů: `server/discover`a
  `resultType`Nahrazeny zastaralé nebo nepodporované příklady
  vymyšlená API, zastaralé postranní kanály [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)a nepodložená tvrzení o statistikách a dodržování předpisů
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **spustitelnými a aktuálními příklady.** (Sloučeny aktualizace závislostí pro jednotlivé moduly
  pro moduly 02, 03, 04 a) , a
  . Úplná
- **migrace modulu 04 v** PR 1301 nahrazuje minimální aktualizaci v PR
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)1282.
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))Přidáno pokrytí validace a aktualizací ukázek
  v #PR #: registr ukázek, nativní validace filtrovaná podle cest, vyhledávání manifestů a
- **pokrytí Dependabotem. Přidána také** zpráva o nápravných opatřeních
  [Chybějící příkazy, nenulové návratové kódy a prázdné vyhledání testů způsobí selhání, místo aby se #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)přeskočily.
  Sloučeny aktualizace historických dokumentů
  v [PR](./REMEDIATION_REPORT.md).
  Sloučeny běžné aktualizace závislostí
  2.1.0 v
- **ukázce ověřování DCR** CIMD
  [, nadřazený POM Spring Boot starteru 4.2.0 #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **a pydantic, httpx a python-dotenv:** `@modelcontextprotocol/node` 1314 až
  Sloučené opravy nedokládají, že jsou bezpečnostní upozornění GitHubu uzavřena./Správci by měli s oprávněným přístupem na kartu Security ověřit stav upozornění, skenování tajných údajů a účinná (#1304)nastavení CodeQL. Podrobnosti nejsou v tomto veřejném souboru. (#1313),
  Historický výchozí stav a navigace k nápravným opatřením (#Označena #1317).
- zpráva z auditu
  jako historický výchozí stav z 2. prosince, aniž by se přepisovaly původní počty nebo výsledky ukázek.
  Odkázáno na
  zprávu o nápravných opatřeních

### pro následné změny, aktuální pokrytí ověřováním a zbývající překážky. Tento doprovodný dokument byl sloučen v

- PR [Upřesněny odpovědnosti hostitele, klienta, serveru a modelu v kořenovém souboru](./AUDIT_REPORT.md) README a studijní příručce. Samotné verze SDK nedokládají shodu se specifikací.
  Zaznamenán historický snímek stránkovaných upozornění Dependabota z počátku 3. prosince
- obsahující vrácené záznamy, z nichž jeden už byl opraven [. Nejde o aktuální](./REMEDIATION_REPORT.md) stav upozornění. Otevřené opravy neznamenají, že byly problémy skutečně odstraněny; nepřístupné nastavení skenování tajných údajů
  a zabezpečení zůstává neověřené.
  2. prosince 2026
  [Audit validace a upřesnění protokolu #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Přidána datovaná
  zpráva z auditu
- s výchozím stavem založeným na oficiálních zdrojích, inventářem ukázek, pozorovanými výsledky příkazů, mezerami v pokrytí a (185
  prioritizovanými navazujícími úkoly. Jde o částečný audit, nikoli o bezpečnostní prověrku) ani o tvrzení, že všechny ukázky fungují.
  Opraven příklad MRTR, povinná pole výsledku a mezipaměti,
  odstranění transportů, požadavky na zjišťování a kontroly vystavitele v autorizační odpovědi.

## Upřesněna ochrana integrity a vazba na volajícího u vráceného stavu.

### Rozlišeny záměrně zachované příklady zastaralého SDK od dostupnosti současného SDK

- a opraveny popisky Tasks a SSE ve studijní příručce. [Přidána datovaná](./AUDIT_REPORT.md) zpráva z auditu
  s výchozím stavem založeným na oficiálních zdrojích, inventářem ukázek, pozorovanými výsledky příkazů, mezerami v pokrytí a
  prioritizovanými navazujícími úkoly. Jde o částečný audit, nikoli o bezpečnostní prověrku
  ani o tvrzení, že všechny ukázky fungují.
- Opraven `2026-07-28` příklad MRTR, povinná pole výsledku a mezipaměti,
  odstranění transportů, požadavky na zjišťování a kontroly vystavitele v autorizační odpovědi.
  Upřesněna ochrana integrity a vazba na volajícího u vráceného stavu.
- Rozlišeny záměrně zachované příklady zastaralého SDK od dostupnosti současného SDK
  a opraveny popisky Tasks a SSE ve studijní příručce.
- Připravili jsme samostatné opravy závislostí a kalkulačky v rámci jednotlivých modulů; jejich
  ověření a stav sloučení jsou zaznamenány ve zprávě o auditu a v případě
  pozdější migrace také ve [zprávě o nápravě](./REMEDIATION_REPORT.md).
- Dne 2. prosince byly sloučeny také tyto změny: klient Python nyní správně zpracovává stránkování
  katalogu nástrojů ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  byly opraveny nefunkční odkazy na zdroje pokročilého zabezpečení
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), příklady v Pythonu
  byly sladěny s podporovanými verzemi MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))a
  byly začleněny běžné aktualizace závislostí (#1257 až #1269 a #1273 až
  #1276).
- Změny anglického zdroje je nutné automaticky znovu přeložit. Vygenerované překlady
  ani přeložené obrázky nebyly upravovány.

## 9. září 2026

### Sladění s finální specifikací MCP 2026-07-28

Aktualizovali jsme anglické kurikulum z pokynů pro kandidátské vydání a `2025-11-25`
výchozích pokynů na finální specifikaci MCP `2026-07-28` .

- **Aktualizováno**: Odkazy na aktuální verzi a specifikaci, pokyny pro bezstavové
  požadavky, `server/discover`hlavičky Streamable HTTP a životní cyklus rozšíření Tasks v 38 anglických dokumentačních souborech.
  napříč 38 anglickými dokumentačními soubory.
- **Opraveno**: Elicitation nyní používá `elicitation/create`, Sampling používá
  `sampling/createMessage`a `InputRequiredResult.resultType` používá
  `"input_required"`.
- **Nahrazeno**: nepřesné téma konverzačního stavu Root Context lekcí o Roots, která odpovídá protokolu a pokrývá
  informativní nápovědy k souborovému systému,
  aktuální tok s více round tripy, bezpečnostní hranice a možnosti migrace.
- **Upřesněno**: Roots, Sampling, Logging a Dynamic Client Registration jsou
  zastaralé v `2026-07-28`, včetně doporučených náhrad a nejbližšího
  data odebrání.
- **Označeno**: Ukázky, které stále závisí na MCP `2025-11-25`, HTTP+SSE,
  inicializačních handshacích nebo protokolových relacích, jsou zachovány jako starší
  příklady kompatibility, nikoli jako současné implementace.
- **Bezpečnostní pokyny**: Samostatné bezpečnostní příručky byly aktualizovány tak, aby používaly
  autorizaci pro každý požadavek a explicitní obslužné prvky stavu aplikace namísto
  odebraných ID relací protokolu. Dokumenty metadat ID klienta jsou nyní
  preferovanou cestou registrace; DCR je zdokumentováno pouze jako možnost kompatibility.
- **Doplňkové materiály**: Byla aktualizována studijní příručka, kontrolní seznam přispěvatele,
  případová studie Publora a případová studie APIM. Návod k APIM nyní doporučuje
  její aktuální koncový bod Streamable HTTP `/mcp` místo zastaralého `/sse`.
- **Kanonické odkazy**: V anglickém zdrojovém Markdownu byly nahrazeny neplatné a návrhové adresy URL specifikací
  verzovanými `2026-07-28` odkazy a tam, kde ukázka zůstává připnutá ke starším nástrojům, byly zachovány výslovné
  odkazy na starší verze.
- **Stabilní názvy souborů**: Finální příručka ke specifikaci a dvě bezpečnostní příručky byly přejmenovány, aby se odstranily přípony kandidátského vydání a roku, a poté byly aktualizovány všechny anglické
  hypertextové odkazy na jejich stabilní cesty.
  na jejich stabilní cesty.
- **Nová ukázka autorizace**: Přidán otestovaný
  [server prostředků MCP v TypeScriptu `2026-07-28` prostředků MCP](./02-Security/samples/cimd-dcr-auth/README.md)
  který porovnává preferované dokumenty metadat ID klienta se zastaralým náhradním řešením Dynamic
  Client Registration. Ukázka zahrnuje zjišťování RFC 9728, ověření JWKS,
  rozsahy pro jednotlivé nástroje, dvanáct testů a návod k nastavení Auth0.
- **Rozsah překladů**: Upravovány byly pouze anglické zdrojové soubory; vygenerované
  překlady a přeložené obrázky zůstávají beze změny, protože se překládají automaticky.

## 29. července 2026

### Nový doprovodný materiál k modulu 08: Sidecary pro spolehlivost a bezpečné opakování

Přidána doprovodná lekce nezávislá na dodavateli pro nástroje MCP, které způsobují skutečné dopady,
v souladu s finální `2026-07-28` specifikací.

- **Nové**: Doprovodná lekce [o sidecarech pro spolehlivost][reliability-sidecar]
  používá jeden příběh z oblasti podpory, dva diagramy Mermaid a rozhodovací tok pro opakování
  a vysvětluje stabilní klíče operací, atomické přijímání duplicit,
  odsouhlasení, důkazy a hranice rozšíření Tasks.
- **Nové**: Cvičení s injektováním chyb v Pythonu a SQLite používající pouze standardní knihovnu
  odděluje úložiště operací a tiketů a ukazuje ztrátu odpovědi
  poté, co byl potvrzen externí účinek. Šest deterministických testů pokrývá naivní
  duplikování, zotavení po restartu s ochranou, konflikty datové části, výsledky z mezipaměti,
  aktivní nároky a souběžné přijímání duplicit.
- **Aktualizováno**: Modul 08 nyní odkazuje na doprovodnou lekci a uvádí
  finální `2026-07-28` bezstavový model požadavků, rozlišuje pozorovatelnost OpenTelemetry
  od zastaralé funkce protokolování MCP a omezuje svůj
  obecný příklad opakování pouze na operace jen pro čtení.
- **Volitelné**: Lekce mapuje své přenositelné koncepty na jednu označenou komunitní
  implementaci, aniž by se hostovaná služba nebo síťové volání staly součástí
  cvičení.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. července 2026

### Nová lekce: Kandidátské vydání specifikace MCP 2026-07-28

Přidáno pokrytí nadcházejícího kandidátského vydání `2026-07-28` specifikace MCP (oznámeného 21. května 2026; finální vydání je plánováno na 28. července 2026), shrnuté z [oficiálního blogového příspěvku s oznámením](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Výchozím bodem kurikula zůstává **specifikace MCP 2025-11-25** až do vydání nové verze, proto je toto téma uvedeno jako výhledový materiál, nikoli jako přepis stávajících lekcí.

- **Nové**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — úplná lekce pokrývající bezstavové jádro protokolu (odebrání `initialize` handshaku a `Mcp-Session-Id`), nové `Mcp-Method`/`Mcp-Name` směrovací hlavičky, `ttlMs`/`cacheScope` metadata mezipaměti, W3C Trace Context v `_meta`, formální rámec Extensions (MCP Apps a nové rozšíření Tasks), šest SEP pro posílení autorizace, zastarávání Roots/Sampling/Logging a přechod na plné JSON Schema 2020-12 pro schémata nástrojů.
- **Aktualizováno** s výhledovými upozorněními odkazujícími na novou lekci:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): poznámka k verzi protokolu, části Sampling/Roots/Logging/a Tasks a oddíl „Co dál“
  - [02-Security/README.md](./02-Security/README.md): upozornění na posílení autorizace
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): upozornění na bezstavový přenos
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): upozornění na zastarávání Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): upozornění na zastarávání Logging a rozšíření Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): bezstavové/upozornění ke směrování relací
  - [README.md](./README.md): poznámka „Výhled do budoucna“ v oddílu o specifikaci a nová `1.1` položka v tabulce modulů kurikula
  - [study_guide.md](./study_guide.md): výhledový bod pod přehledem základních konceptů a datovaná poznámka v dodatku
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): upozornění k `mcp-session-id` mapě přenosů před oddílem o bezstavovém modelu požadavků
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): upozornění v přehledu modulu týkající se Root Contexts/a zastarávání Sampling a rozšíření Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): upozornění na posílení autorizace

## 24. června 2026

### Nová lekce: Použití MCP v aplikaci Copilot

- [Sekce nástrojů](./12-tooling/README.md) Přidána sekce nástrojů.
- [MCP v aplikaci Copilot](./12-tooling/01-copilot-app/README.md)

## 16. června 2026

### Sladění se specifikací MCP a ověření ukázek

Ověřili jsme kurikulum podle aktuální **specifikace MCP 2025-11-25** a nejnovějších oficiálních sad SDK, opravili zbývající zastaralé odkazy na specifikaci a potvrdili, že základní ukázky se stále sestavují a spouštějí.

#### Opravy verzí specifikace (2025-06-18 / 2025-03-26 → 2025-11-25)

Aktualizovali jsme anglický obsah, kde se stále tvrdilo, že starší revize specifikace je *aktuálním/nejnovějším* standardem, a přesměrovali odkazy na kanonické `modelcontextprotocol.io` cesty ke specifikacím:
- **05-AdvancedTopics/mcp-security/README.md**: Aktualizován banner „Aktuální standard“, úvod, nadpis základních bezpečnostních principů, nadpis povinných požadavků, oddíl Microsoft Entra ID, odkazy v oddílu Reference a zdroje i závěrečné bezpečnostní upozornění (8 odkazů) na 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Aktualizován odkaz na specifikaci v části Další zdroje a banner „Aktuální standard“ na 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Nahrazen zastaralý odkaz `2025-03-26` na security-and-trust odkazem na aktuální stránku osvědčených bezpečnostních postupů 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Aktualizován odkaz na oficiální dokumentaci Sampling na 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Aktualizován odkaz v přítomném čase na „aktuální specifikaci MCP“ a odkaz na specifikaci v části Další zdroje na 2025-11-25 (historické poznámky o zastarávání SSE byly kvůli přesnosti ponechány beze změny)

#### Ověření ukázek vůči aktuálním SDK

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` vyřešeno `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` prošlo bez chyb typů — stávající `McpServer`/`StdioServerTransport` rozhraní API zůstávají platná
- **Python (03-GettingStarted/01-first-server/solution/python)**: Ověřeno v izolovaném `.venv` s `mcp[cli]` (1.27.2); `py_compile` prošlo a `FastMCP.list_tools()` správně vrátilo `add` a `subtract` nástroje
- Potvrzeno, že všechny rozsahy verzí `@modelcontextprotocol/sdk` ukázek (`>=1.26.0` / `^1.26.0` / `^1.27.0`) se bez problémů vyřeší na aktuální `1.29.0` bez zásadních změn v rozhraní API

#### Sladění připnutých verzí závislostí (doplnění chybějících verzí)

Zastaralé verze SDK byly zvýšeny, aby každá ukázka používala aktuální vydání MCP v souladu s konvencí pro celý repozitář:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Zvýšena verze `@modelcontextprotocol/sdk` z `^1.8.0` → `>=1.26.0` a zastaralý popis `"updated for MCP 2025-06-18"` balíčku byl aktualizován na `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** a **lab4/code/github_mcp_server/pyproject.toml**: Přesná připnutá verze byla zvýšena `mcp==1.23.0` → `mcp>=1.26.0`; oba soubory byly znovu vygenerovány `uv.lock` soubory (`uv lock`) takže se v souborech zámků vyřeší aktuální `mcp 1.27.2` a zůstanou synchronizované s manifesty

#### Analýza mezer v kurikulu — pokrytí funkcí nejnovější specifikace

Ověřili jsme, že kurikulum již pokrývá všechny primitivní prvky zavedené a/rozšířené v MCP 2025-11-25, takže žádné mezery v obsahu nezůstávají:
- **Sampling**: Lekce 03-GettingStarted/14-sampling a 05-AdvancedTopics/mcp-sampling
- **Elicitation (včetně režimu URL)**: Zdokumentováno v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Zdokumentováno v 00-Introduction, 01-CoreConcepts a 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimentální, dlouhotrvající operace)**: Zdokumentováno v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features
- **Anotace nástrojů** (`readOnlyHint` / `destructiveHint`): Zdokumentováno v 01-CoreConcepts a 05-AdvancedTopics/mcp-protocol-features

### Posílení zabezpečení a náprava zranitelností závislostí

Provedli jsme úplnou bezpečnostní kontrolu všech manifestů závislostí i ukázkového zdrojového kódu a následně napravili všechna nahlášená upozornění npm a jeden problém na úrovni kódu. Po nápravě `npm audit` zprávy uvádějí **0 zranitelností** v každém auditovaném adresáři.

#### Zranitelnosti závislostí npm (tranzitivní) — Opraveno

Bylo auditováno všech 15 odevzdaných `package-lock.json` souborů. Zranitelnosti se omezovaly na tranzitivní závislosti přitažené vývojovým nástrojem MCP Inspector, klientem OpenAI a MCP SDK; všechny jsou nyní vyřešeny, aniž by došlo k narušení ukázek:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** a **lab3/code/weather_mcp/inspector**: Byla aktualizována verze `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), čímž byly odstraněny přibalené `ajv`, `brace-expansion`, `diff`, `path-to-regexp` a `ws` upozornění. Byl přidán záznam npm `overrides` vynucující opravenou verzi `shell-quote@1.8.4` k odstranění zbývajícího kritického upozornění v `concurrently`; oba soubory zámků byly znovu vygenerovány (nyní 0 zranitelností)
- **03-GettingStarted/samples/typescript**: `npm audit fix` závislost `qs` (středně závažnou zranitelnost) na opravenou verzi
- **03-GettingStarted/samples/javascript**: `npm audit fix` závislost `hono` (středně závažnou zranitelnost) na opravenou verzi
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` závislost `form-data` (závažnou zranitelnost) na opravenou verzi
- **03-GettingStarted/11-simple-auth/solution/typescript**: Chybějící soubor `package-lock.json` takže je projekt reprodukovatelný a auditovatelný (0 zranitelností)

#### Oprava zabezpečení na úrovni kódu (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Bylo odstraněno `shell=True` z nástroje `open_in_vscode` . Předchozí `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` umožňoval interpretaci metaznaků shellu v cestě ke složce příkazem `cmd.exe` (vektorem pro vložení příkazu). Nyní spouští vyřešený `Code.exe` přímo se složkou jako argumentem — bez shellu — což je funkčně ekvivalentní a bezpečné

#### Audit závislostí Pythonu

- Byly zkontrolovány všechny sady požadavků Pythonu pomocí `pip-audit`. `05-AdvancedTopics` a `03-GettingStarted/samples/python` bylo nahlášeno **žádné známé zranitelnosti** (jejichž `mcp` / `httpx` / `pydantic` / `python-dotenv` rozsahy odpovídají aktuálním opraveným verzím)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` byla označena tranzitivní závislost **`werkzeug` 3.1.1** se třemi upozorněními `safe_join` na DoS útoky využívající názvy zařízení Windows — `CVE-2025-66221`, `CVE-2026-21860`, a `CVE-2026-27199` (všechny byly opraveny ve verzi 3.1.6). Bylo přidáno explicitní bezpečnostní omezení verze `werkzeug>=3.1.6` aby se použila opravená verze; ověřeno, že omezení lze bez problémů vyřešit pomocí zásobníku `chainlit` / `mcp` / `semantic-kernel` stack

### Změna značky produktu

Veškerý obsah vzdělávacích materiálů byl aktualizován tak, aby odrážel změnu značky produktů Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Aktualizován odkaz na komunitu Discord
- **AGENTS.md**: Aktualizován odkaz na server Discord
- **README.md**: Aktualizovány odkazy na technologický ekosystém
- **study_guide.md**: Aktualizovány odkazy na případové studie
- **05-AdvancedTopics/README.md**: Aktualizován název a popis modulu 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Aktualizován nadpis oddílu a popis
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Aktualizován celý název a obsah modulu
- **05-AdvancedTopics/mcp-security-entra/README.md**: Aktualizován odkaz na související obsah
- **07-LessonsfromEarlyAdoption/README.md**: Aktualizovány odkazy na případové studie
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Aktualizován nadpis oddílu 9, odznaky a možnosti
- **08-BestPractices/README.md**: Aktualizován odkaz na komunitu Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Aktualizován odkaz na kanál Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Aktualizován odkaz na nasazení modelu
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Aktualizována tabulka AI Services
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Aktualizovány odkazy na prostředky

#### AI Toolkit / AITK → Rozšíření Microsoft Foundry Toolkit pro VS Code
- **README.md**: Aktualizovány hlavní odkazy v učebních materiálech
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Aktualizován název modulu, přehled a všechny nadpisy modulů
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Aktualizován název, cíle výuky, pokyny k nastavení a zdroje
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Aktualizován název, cíle výuky, tabulka hostitelů MCP a odkazy na související obsah
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Aktualizován název, odznaky, předpoklady a zdroje
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Aktualizovány odkazy na Agent Builder a zpětnou vazbu
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Aktualizovány předpoklady a odkazy na rozšíření

---

## 11. dubna 2026

### Nová lekce, opravy dokumentace a aktualizace závislostí

#### Přidán nový obsah do učebních materiálů

**Modul 05 – Pokročilá témata**
- **Lekce 5.17: Adversariální uvažování více agentů s MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nový podrobný průvodce popisující vzorec adversariální debaty pro systémy s více agenty
  - Diagram architektury Mermaid: dva agenti → sdílený server MCP → přepis debaty → rozhodčí → verdikt
  - Sdílený nástrojový server MCP (`web_search` + `run_python`) implementovaný v Pythonu a TypeScriptu
  - Systémové výzvy protichůdných stran (PRO / PROTI / Rozhodčí) s výslovnými požadavky na používání nástrojů
  - Orchestrátor debaty v Pythonu, TypeScriptu a C# pro správu kol a směrování argumentů
  - Propojení MCP `ClientSession` orchestrátoru se skutečnými voláními nástrojů
  - Tabulka případů použití (detekce halucinací, modelování hrozeb, revize návrhu API, ověřování faktů, výběr technologií)
  - Bezpečnostní aspekty: izolované spouštění, ověřování volání nástrojů, omezení rychlosti, protokolování auditu
  - Strukturované cvičení se třemi praktickými scénáři (revize kódu, rozhodnutí o architektuře, moderování obsahu)

#### Opravy dokumentace

**Modul 03 – Začínáme**
- **05-stdio-server/README.md**: Opraven neúplný příklad serveru stdio v TypeScriptu — doplněna chybějící inicializace transportu (`new StdioServerTransport()`) a `server.connect(transport)` volání tak, aby odpovídaly příkladům Pythonu a .NET ve stejné části
- **14-sampling/README.md**: Opravena chyba — opraveno `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Aktualizace učebních materiálů

**Hlavní README.md**
- Přidána položka 5.17 (Adversariální uvažování více agentů s MCP) do tabulky učebních materiálů s přímým odkazem na novou lekci

**05-AdvancedTopics/README.md**
- Do tabulky lekcí přidán řádek pro lekci 5.17

**study_guide.md**
- Do myšlenkové mapy a textového popisu pokročilých témat přidáno téma adversariálního uvažování více agentů

#### Opravy kódu a zabezpečení

**Modul 05 – Adversariální agenti (`mcp-adversarial-agents`)**
- **Oprava zabezpečení — vložení příkazu**: Nahrazeno `execSync` interpolování shellu za `execFile` + `promisify` v nástroji TypeScriptu `run_python` , čímž se odstranila možnost vložení příkazu (Kód řízený LLM se nyní předává jako doslovný prvek argv bez použití shellu)
- **Propojení smyčky nástrojů MCP**: Orchestrátor debat v Pythonu byl aktualizován tak, aby používal `AsyncAnthropic` klienta (a nahradil blokující synchronní `Anthropic`), předával živý `ClientSession` přímo do každého tahu agenta, načítal definice nástrojů pomocí `session.list_tools()` v každém tahu a odesílal `tool_use` bloky pomocí `session.call_tool()` ve smyčce, dokud model nevygeneruje konečnou textovou odpověď

#### Aktualizace závislostí

- Aktualizována verze `hono` na 4.12.12 v několika balíčcích (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Aktualizována verze `@hono/node-server` z 1.19.11 na 1.19.13 v balíčcích TypeScriptu
- Aktualizována verze `cryptography` z 46.0.5 na 46.0.7 v balíčcích Pythonu (laboratoře 3 a 4 v 10-StreamliningAIWorkflows)
- Aktualizována verze `lodash` z 4.17.23 na 4.18.1 v nástroji inspector pro 10-StreamliningAIWorkflows

#### Překlady

- Synchronizovány překlady pro více než 48 jazyků s nejnovějšími změnami zdroje (aktualizace i18n)

---

## 5. února 2026

### Ověření celého repozitáře a vylepšení navigace

#### Přidán nový obsah do učebních materiálů

**Modul 03 – Začínáme**
- **12-mcp-hosts/README.md**: Nový podrobný průvodce nastavením hostitelů MCP
  - Příklady konfigurace Claude Desktop, VS Code, Cursor, Cline a Windsurf
  - Šablony konfigurace JSON pro všechny hlavní hostitele
  - Srovnávací tabulka typů transportu (stdio, SSE/HTTP, WebSocket)
  - Řešení běžných problémů s připojením
  - Doporučené bezpečnostní postupy pro konfiguraci hostitele

- **13-mcp-inspector/README.md**: Nový průvodce laděním MCP Inspector
  - Způsoby instalace (npx, globální npm, ze zdrojového kódu)
  - Připojování k serverům přes stdio a HTTP/SSE
  - Pracovní postupy pro testování nástrojů, prostředků a výzev
  - Integrace MCP Inspectoru s VS Code
  - Běžné scénáře ladění s řešeními

**Modul 04 – Praktická implementace**
- **pagination/README.md**: Nový průvodce implementací stránkování
  - Vzory stránkování založeného na kurzoru v Pythonu, TypeScriptu a Javě
  - Zpracování stránkování na straně klienta
  - Strategie návrhu kurzoru (neprůhledný vs. strukturovaný)
  - Doporučení pro optimalizaci výkonu

**Modul 05 – Pokročilá témata**
- **mcp-protocol-features/README.md**: Nový podrobný přehled funkcí protokolu
  - Implementace oznámení o průběhu
  - Vzory rušení požadavků
  - Šablony prostředků se vzory URI
  - Správa životního cyklu serveru
  - Řízení úrovní protokolování
  - Vzory zpracování chyb s kódy JSON-RPC

#### Opravy navigace (Aktualizováno více než 24 souborů)

**Hlavní soubory README modulů**
 Nyní odkazují na první lekci I následující modul

**Doplňkové soubory modulu 02-Security**
- Všech 5 doplňkových bezpečnostních dokumentů nyní obsahuje navigaci „Co dál“:

**Soubory modulu 09-CaseStudy**
- Všechny soubory případových studií nyní obsahují posloupnou navigaci:

**Laboratoře modulu 10-StreamliningAI**
Do přehledu modulu 10 a modulu 11 byl přidán oddíl „Co dál“

#### Opravy kódu a obsahu

**Aktualizace sad SDK a závislostí**
Opravena prázdná verze openai na `^4.95.0`
Sada SDK aktualizována z `^1.8.0` na `>=1.26.0`
Aktualizována připnutá verze mcp na `>=1.26.0`

**Opravy kódu**
Opraven neplatný model `gpt-4o-mini` na `gpt-4.1-mini`

**Opravy obsahu**
Opraven nefunkční odkaz `READMEmd` → `README.md`, opraven nadpis učebních materiálů `Module 1-3` → `Module 0-3`, opravena velikost písmen v cestě
Odstraněn poškozený duplicitní obsah případové studie 5

**Vylepšení pokynů pro začátečníky**
Doplněn řádný úvod, cíle výuky a předpoklady pro začátečníky

#### Aktualizace učebních materiálů

**Hlavní README.md**
- Přidány položky 3.12 (Hostitelé MCP), 3.13 (MCP Inspector), 4.1 (Stránkování), 5.16 (Funkce protokolu) do tabulky učebních materiálů

**Soubory README modulů**
Do seznamu lekcí byly přidány lekce 12 a 13
Přidán oddíl Praktické příručky s odkazem na stránkování
Přidány lekce 5.15 (Vlastní transport) a 5.16 (Funkce protokolu)

**study_guide.md**
- Myšlenková mapa byla aktualizována o všechna nová témata: nastavení hostitelů MCP, MCP Inspector, strategie stránkování a podrobný přehled funkcí protokolu

## 28. ledna 2026

### Kontrola souladu se specifikací MCP 2025-11-25

#### Rozšíření základních konceptů (01-CoreConcepts/)
- **Nová primitiva klienta – Roots**: Přidána podrobná dokumentace primitiva klienta Roots, které serverům umožňuje porozumět hranicím souborového systému a přístupovým oprávněním
- **Anotace nástrojů**: Přidána dokumentace behaviorálních anotací nástrojů (`readOnlyHint`, `destructiveHint`) pro lepší rozhodování při spouštění nástrojů
- **Volání nástrojů při vzorkování**: Dokumentace Sampling byla aktualizována a nyní obsahuje `tools` a `toolChoice` parametry pro vyvolání nástrojů řízené modelem během požadavků na vzorkování
- **Vyžádání adresy URL**: Přidána dokumentace vyžádání založeného na URL pro externí webové interakce iniciované serverem
- **Úkoly (Experimentální)**: Byla přidána nová část dokumentující experimentální funkci Tasks pro obálky trvalého vykonávání a odložené načítání výsledků
- **Podpora ikon**: Bylo uvedeno, že nástroje, prostředky, šablony prostředků a výzvy nyní mohou obsahovat ikony jako další metadata

#### Aktualizace dokumentace
- **README.md**: Byl přidán odkaz na verzi specifikace MCP 2025-11-25 a vysvětlení číslování verzí podle data
- **study_guide.md**: Aktualizována mapa studijního plánu tak, aby v části Základní koncepty zahrnovala Tasks a Anotace nástrojů; aktualizováno časové razítko dokumentu

#### Ověření souladu se specifikací
- **Verze protokolu**: Ověřeno, že všechny odkazy v dokumentaci odpovídají aktuální specifikaci MCP 2025-11-25
- **Soulad architektury**: Potvrzena dvouvrstvá architektura (Datová vrstva + Transportní vrstva) přesnost dokumentace
- **Dokumentace primitiv**: Ověřena primitiva serveru (Prostředky, výzvy, nástroje) a primitiva klienta (Vzorkování, vyžádání údajů, protokolování, kořeny)
- **Transportní mechanismy**: Ověřena přesnost dokumentace transportů STDIO a Streamable HTTP
- **Bezpečnostní pokyny**: Potvrzen soulad s aktuální dokumentací osvědčených bezpečnostních postupů MCP

#### Klíčové funkce MCP 2025-11-25 popsané v dokumentaci
- **Zjišťování OpenID Connect**: Zjišťování autorizačního serveru prostřednictvím OIDC
- **Dokumenty metadat ID klienta OAuth**: Doporučený mechanismus registrace klientů
- **JSON Schema 2020-12**: Výchozí dialekt pro definice schémat MCP
- **Systém úrovní SDK**: Formalizované požadavky na podporu funkcí a údržbu SDK
- **Struktura správy**: V rámci správy MCP formalizovány pracovní a zájmové skupiny

### Zásadní aktualizace bezpečnostní dokumentace (02-Security/)

#### Workshop MCP Security Summit (Sherpa) integrace
- **Nový praktický školicí zdroj**: Byla přidána komplexní integrace s [workshopem MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) v celé bezpečnostní dokumentaci
- **Pokrytí expediční trasy**: Zdokumentován úplný postup mezi tábory od základního tábora až po vrchol
- **Soulad s OWASP**: Všechny bezpečnostní pokyny nyní odpovídají rizikům v dokumentu OWASP MCP Azure Security Guide

#### Integrace OWASP MCP Top 10
- **Nová část**: Do hlavního bezpečnostního souboru README byla přidána tabulka deseti největších bezpečnostních rizik OWASP MCP s opatřeními Azure
- **Dokumentace založená na rizicích**: Soubor mcp-security-controls-2025.md byl aktualizován o odkazy na rizika OWASP MCP pro každou bezpečnostní oblast
- **Referenční architektura**: Přidán odkaz na referenční architekturu a implementační vzory v OWASP MCP Azure Security Guide

#### Aktualizované bezpečnostní soubory
- **README.md**: Přehled workshopu Sherpa, tabulka expediční trasy, souhrn deseti největších rizik OWASP MCP a část o praktickém školení byly doplněny
- **mcp-security-controls-2025.md**: Aktualizována hlavička na únor 2026, doplněny odkazy na rizika OWASP (MCP01–MCP08), opravena nesrovnalost ve verzi specifikace
- **mcp-security-best-practices-2025.md**: Přidána část se zdroji Sherpa a OWASP, aktualizováno časové razítko
- **mcp-best-practices.md**: Přidána část o praktickém školení s odkazy na Sherpa a OWASP
- **azure-content-safety-implementation.md**: Přidán odkaz na OWASP MCP06, soulad s táborem 3 Sherpa a část s dalšími zdroji

#### Přidány odkazy na nové zdroje
- [Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Jednotlivé stránky s riziky OWASP MCP (MCP01–MCP10)

### Soulad celého studijního plánu se specifikací MCP 2025-11-25

#### Modul 03 – Začínáme
- **Dokumentace SDK**: Do oficiálního seznamu SDK bylo přidáno Go SDK; všechny odkazy na SDK byly aktualizovány podle specifikace MCP 2025-11-25
- **Upřesnění transportu**: Popisy transportů STDIO a HTTP Streaming byly aktualizovány o výslovné odkazy na specifikaci

#### Modul 04 – Praktická implementace
- **Aktualizace SDK**: Přidáno Go SDK; seznam SDK aktualizován o odkaz na verzi specifikace
- **Specifikace autorizace**: Odkaz na specifikaci autorizace MCP byl aktualizován na aktuální verzi 2025-11-25

#### Modul 05 – Pokročilá témata
- **Nové funkce**: Přidána poznámka o nových funkcích specifikace MCP 2025-11-25 (Tasks, anotace nástrojů, vyžádání údajů v režimu URL, kořeny)
- **Bezpečnostní zdroje**: Do dalších odkazů byly přidány odkazy na OWASP MCP Top 10 a workshop Sherpa

#### Modul 06 – Příspěvky komunity
- **Seznam SDK**: Přidána SDK Swift a Rust; odkaz na specifikaci aktualizován na verzi 2025-11-25
- **Odkaz na specifikaci**: Odkaz na specifikaci MCP byl aktualizován na přímou URL specifikace

#### Modul 07 – Poučení z počátečního přijetí
- **Aktualizace zdrojů**: Do dalších zdrojů byl přidán odkaz na specifikaci MCP 2025-11-25 a OWASP MCP Top 10

#### Modul 08 – Osvědčené postupy
- **Verze specifikace**: Odkaz na specifikaci MCP byl aktualizován na verzi 2025-11-25
- **Bezpečnostní zdroje**: Do dalších odkazů byly přidány OWASP MCP Top 10 a workshop Sherpa

#### Modul 10 – Zjednodušení pracovních postupů AI
- **Aktualizace odznaku**: Odznak verze MCP byl změněn z verze SDK (1.9.3) na verzi specifikace (2025-11-25)
- **Odkazy na zdroje**: Odkaz na specifikaci MCP byl aktualizován; přidán OWASP MCP Top 10

#### Modul 11 – Praktické laboratoře se servery MCP
- **Odkaz na specifikaci**: Odkaz na specifikaci MCP byl aktualizován na verzi 2025-11-25
- **Bezpečnostní zdroje**: Do oficiálních zdrojů byl přidán OWASP MCP Top 10

## 18. prosince 2025

### Aktualizace bezpečnostní dokumentace – specifikace MCP 2025-11-25

#### Osvědčené bezpečnostní postupy MCP (02-Security/mcp-best-practices.md) – Aktualizace verze specifikace
- **Aktualizace verze protokolu**: Aktualizováno tak, aby odkazovalo na nejnovější specifikaci MCP 2025-11-25 (vydanou 25. listopadu 2025)
  - Všechny odkazy na verzi specifikace byly aktualizovány z 2025-06-18 na 2025-11-25
  - Odkazy na datum dokumentu byly aktualizovány z 18. srpna 2025 na 18. prosince 2025
  - Ověřeno, že všechny URL specifikace vedou na aktuální dokumentaci
- **Ověření obsahu**: Komplexní ověření osvědčených bezpečnostních postupů podle nejnovějších standardů
  - **Bezpečnostní řešení Microsoft**: Ověřena aktuální terminologie a odkazy pro Prompt Shields (dříve „detekce rizika jailbreaku“), Azure Content Safety, Microsoft Entra ID a Azure Key Vault
  - **Zabezpečení OAuth 2.1**: Potvrzen soulad s nejnovějšími osvědčenými bezpečnostními postupy OAuth
  - **Standardy OWASP**: Ověřeno, že odkazy na OWASP Top 10 for LLMs jsou aktuální
  - **Služby Azure**: Ověřeny všechny odkazy na dokumentaci Microsoft Azure a osvědčené postupy
- **Soulad se standardy**: Potvrzena aktuálnost všech odkazovaných bezpečnostních standardů
  - Rámec řízení rizik AI NIST
  - ISO 27001:2022
  - Osvědčené bezpečnostní postupy OAuth 2.1
  - Bezpečnostní a compliance rámce Azure
- **Implementační zdroje**: Ověřeny všechny odkazy a zdroje implementačních příruček
  - Vzory ověřování Azure API Management
  - Příručky k integraci Microsoft Entra ID
  - Správa tajných údajů v Azure Key Vault
  - Řešení DevSecOps pro kanály a monitorování

### Zajištění kvality dokumentace
- **Soulad se specifikací**: Bylo zajištěno, že všechny povinné bezpečnostní požadavky MCP (MUSÍ/NESMÍ) jsou v souladu s nejnovější specifikací
- **Aktuálnost zdrojů**: Ověřeny všechny externí odkazy na dokumentaci Microsoftu, bezpečnostní standardy a implementační příručky
- **Pokrytí osvědčených postupů**: Potvrzeno komplexní pokrytí ověřování, autorizace, hrozeb specifických pro AI, zabezpečení dodavatelského řetězce a podnikových vzorů

## 6. října 2025

### Rozšíření části Začínáme – pokročilé používání serveru a jednoduché ověřování

#### Pokročilé používání serveru (03-GettingStarted/10-advanced)
- **Přidána nová kapitola**: Představen komplexní průvodce pokročilým používáním serveru MCP, který se věnuje běžným serverovým architekturám i architekturám nízké úrovně.
  - **Běžný server vs. server nízké úrovně**: Podrobné srovnání a příklady kódu v Pythonu a TypeScriptu pro oba přístupy.
  - **Návrh založený na obslužných rutinách**: Vysvětlení správy nástrojů/prostředků/a výzev založené na obslužných rutinách pro škálovatelné a flexibilní implementace serveru.
  - **Praktické vzory**: Reálné scénáře, ve kterých jsou vzory serveru nízké úrovně přínosné pro pokročilé funkce a architekturu.

#### Jednoduché ověřování (03-GettingStarted/11-simple-auth)
- **Přidána nová kapitola**: Podrobný průvodce implementací jednoduchého ověřování na serverech MCP.
  - **Základy ověřování**: Srozumitelné vysvětlení rozdílu mezi ověřováním a autorizací a způsobů práce s přihlašovacími údaji.
  - **Implementace základního ověřování**: Vzory ověřování založené na middleware v Pythonu (Starlette) a TypeScriptu (Express), včetně ukázek kódu.
  - **Přechod k pokročilému zabezpečení**: Pokyny, jak začít s jednoduchým ověřováním a přejít k OAuth 2.1 a RBAC, s odkazy na pokročilé bezpečnostní moduly.

Tyto doplňky přinášejí praktické návody pro tvorbu robustnějších, bezpečnějších a flexibilnějších implementací serverů MCP a propojují základní koncepty s pokročilými produkčními vzory.

## 29. září 2025

### Laboratoře integrace databáze se serverem MCP – komplexní praktická studijní cesta

#### 11-MCPServerHandsOnLabs – nový kompletní studijní program integrace databází
- **Kompletní studijní cesta se 13 laboratořemi**: Přidán komplexní praktický studijní program pro tvorbu serverů MCP připravených pro produkční nasazení s integrací databáze PostgreSQL
  - **Implementace z reálného světa**: Případ použití analytiky maloobchodu Zava, který předvádí vzory podnikové úrovně
  - **Strukturovaný postup studiem**:
    - **Laboratoře 00–03: Základy** – Úvod, základní architektura, zabezpečení a víceklientské prostředí, nastavení prostředí
    - **Laboratoře 04–06: Tvorba serveru MCP** – Návrh databáze a schématu, implementace serveru MCP, vývoj nástrojů  
    - **Laboratoře 07–09: Pokročilé funkce** – Integrace sémantického vyhledávání, testování a ladění, integrace s VS Code
    - **Laboratoře 10–12: Produkční nasazení a osvědčené postupy** – Strategie nasazení, monitorování a pozorovatelnost, osvědčené postupy a optimalizace
  - **Podnikové technologie**: Framework FastMCP, PostgreSQL s pgvector, vektory Azure OpenAI, Azure Container Apps, Application Insights
  - **Pokročilé funkce**: Zabezpečení na úrovni řádků (RLS), sémantické vyhledávání, přístup k datům ve víceklientském prostředí, vektorové vektory, monitorování v reálném čase

#### Sjednocení terminologie – převod modulů na laboratoře
- **Komplexní aktualizace dokumentace**: Všechny soubory README v 11-MCPServerHandsOnLabs byly systematicky aktualizovány tak, aby používaly terminologii „laboratoř“ namísto „modul“
  - **Nadpisy oddílů**: Ve všech 13 laboratořích bylo „Co tento modul pokrývá“ změněno na „Co tato laboratoř pokrývá“
  - **Popis obsahu**: V celé dokumentaci bylo „Tento modul poskytuje…“ změněno na „Tato laboratoř poskytuje…“
  - **Studijní cíle**: „Na konci tohoto modulu…“ bylo změněno na „Na konci této laboratoře…“ 
  - **Navigační odkazy**: V odkazech a navigaci byly všechny výskyty „Modul XX:“ převedeny na „Laboratoř XX:“
  - **Sledování dokončení**: „Po dokončení tohoto modulu…“ bylo změněno na „Po dokončení této laboratoře…“
  - **Zachované technické odkazy**: Zachovány odkazy na moduly Pythonu v konfiguračních souborech (např. `"module": "mcp_server.main"`)

#### Vylepšení studijní příručky (study_guide.md)
- **Vizuální mapa studijního programu**: Přidána nová část „11. Laboratoře integrace databází“ s komplexním vizuálním znázorněním struktury laboratoří
- **Struktura úložiště**: Počet hlavních částí byl zvýšen z deseti na jedenáct a doplněn podrobný popis 11-MCPServerHandsOnLabs
- **Pokyny ke studijní cestě**: Vylepšeny pokyny k navigaci tak, aby zahrnovaly části 00–11
- **Pokryté technologie**: Doplněny podrobnosti o integraci FastMCP, PostgreSQL a služeb Azure
- **Výsledky studia**: Zdůrazněn vývoj serverů připravených pro produkční nasazení, vzory integrace databází a podnikové zabezpečení

#### Vylepšení struktury hlavního souboru README
- **Terminologie založená na laboratořích**: Hlavní soubor README.md v 11-MCPServerHandsOnLabs byl aktualizován, aby důsledně používal strukturu „laboratoří“
- **Organizace studijní cesty**: Jasný postup od základních konceptů přes pokročilou implementaci až po produkční nasazení
- **Zaměření na reálný svět**: Důraz na praktické učení s podnikovými vzory a technologiemi

### Vylepšení kvality a konzistence dokumentace
- **Důraz na praktické učení**: V celé dokumentaci byl posílen praktický přístup založený na laboratořích
- **Zaměření na podnikové vzory**: Zdůrazněny implementace připravené pro produkční nasazení a aspekty podnikového zabezpečení
- **Integrace technologií**: Komplexní pokrytí moderních služeb Azure a vzorů integrace AI
- **Postup studiem**: Jasná a strukturovaná cesta od základních konceptů až po produkční nasazení

## 26. září 2025

### Vylepšení případových studií – integrace registru GitHub MCP

#### Případové studie (09-CaseStudy/) – Zaměření na rozvoj ekosystému
- **README.md**: Výrazně rozšířeno o komplexní případovou studii registru GitHub MCP
  - **Případová studie registru GitHub MCP**: Nová komplexní případová studie zkoumající spuštění registru MCP na GitHubu v září 2025
    - **Analýza problému**: Podrobné zkoumání problémů s roztříštěným vyhledáváním a nasazováním serverů MCP
    - **Architektura řešení**: Přístup GitHubu s centralizovaným registrem a instalací do VS Code jedním kliknutím
    - **Dopad na podnikání**: Měřitelná zlepšení při zapracování vývojářů a jejich produktivitě
    - **Strategická hodnota**: Zaměření na modulární nasazování agentů a interoperabilitu napříč nástroji
    - **Rozvoj ekosystému**: Představení jako základní platformy pro agentní integraci
  - **Vylepšená struktura případových studií**: Všech sedm případových studií bylo aktualizováno jednotným formátováním a komplexními popisy
    - Cestovní agenti Azure AI: důraz na orchestraci více agentů
    - Integrace Azure DevOps: zaměření na automatizaci pracovních postupů
    - Načítání dokumentace v reálném čase: implementace klienta konzole Python
    - Generátor interaktivních studijních plánů: konverzační webová aplikace Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Komplexní závěr**: Přepracovaná část závěru zdůrazňující sedm případových studií zahrnujících více dimenzí implementace MCP
    - Podniková integrace, orchestrace více agentů, produktivita vývojářů
    - Rozvoj ekosystému, kategorizace vzdělávacích aplikací
    - Rozšířené poznatky o architektonických vzorech, strategiích implementace a osvědčených postupech
    - Důraz na MCP jako vyzrálý protokol připravený pro produkční nasazení

#### Aktualizace studijní příručky (study_guide.md)
- **Vizuální mapa kurikula**: Aktualizovaná myšlenková mapa zahrnující GitHub MCP Registry v části případových studií
- **Popis případových studií**: Rozšířeno z obecných popisů na podrobné členění sedmi komplexních případových studií
- **Struktura repozitáře**: Aktualizovaná část 10, která odráží komplexní pokrytí případových studií s konkrétními podrobnostmi implementace
- **Integrace protokolu změn**: Přidán záznam z 26. září 2025 dokumentující přidání GitHub MCP Registry a vylepšení případových studií
- **Aktualizace data**: Aktualizované časové razítko v zápatí, které odráží nejnovější revizi (26. září 2025)

### Vylepšení kvality dokumentace
- **Zlepšení konzistence**: Sjednocen formát a struktura případových studií ve všech sedmi příkladech
- **Komplexní pokrytí**: Případové studie nyní zahrnují podnikové scénáře, produktivitu vývojářů a rozvoj ekosystému
- **Strategické zaměření**: Větší důraz na MCP jako základní platformu pro nasazování agentních systémů
- **Integrace zdrojů**: Aktualizované další zdroje včetně odkazu na GitHub MCP Registry

## 15. září 2025

### Rozšíření pokročilých témat – vlastní přenosy a kontextové inženýrství

#### Vlastní přenosy MCP (05-AdvancedTopics/mcp-transport/) – Nová pokročilá příručka k implementaci
- **README.md**: Kompletní průvodce implementací vlastních mechanismů přenosu MCP
  - **Přenos Azure Event Grid**: Komplexní implementace bezserverového přenosu řízeného událostmi
    - Příklady v jazycích C#, TypeScript a Python s integrací Azure Functions
    - Vzory architektury řízené událostmi pro škálovatelná řešení MCP
    - Příjemci webhooků a zpracování zpráv založené na jejich odesílání
  - **Přenos Azure Event Hubs**: Implementace vysokokapacitního streamovacího přenosu
    - Možnosti streamování v reálném čase pro scénáře s nízkou latencí
    - Strategie dělení na oddíly a správa kontrolních bodů
    - Dávkování zpráv a optimalizace výkonu
  - **Vzory podnikové integrace**: Příklady architektury připravené pro produkční nasazení
    - Distribuované zpracování MCP napříč několika Azure Functions
    - Hybridní architektury přenosu kombinující více typů přenosu
    - Trvanlivost zpráv, spolehlivost a strategie zpracování chyb
  - **Zabezpečení a monitorování**: Integrace Azure Key Vault a vzory pozorovatelnosti
    - Ověřování spravovanou identitou a přístup s nejnižšími oprávněními
    - Telemetrie Application Insights a monitorování výkonu
    - Vzorové jističe a odolnost vůči chybám
  - **Testovací frameworky**: Komplexní strategie testování vlastních přenosů
    - Testování jednotek pomocí testovacích dvojníků a frameworků pro simulaci
    - Integrační testování pomocí Azure Test Containers
    - Aspekty testování výkonu a zátěže

#### Kontextové inženýrství (05-AdvancedTopics/mcp-contextengineering/) – Rozvíjející se obor umělé inteligence
- **README.md**: Komplexní zkoumání kontextového inženýrství jako rozvíjejícího se oboru
  - **Základní principy**: Úplné sdílení kontextu, povědomí při rozhodování o akcích a správa kontextového okna
  - **Soulad s protokolem MCP**: Jak návrh MCP řeší výzvy kontextového inženýrství
    - Omezení kontextového okna a strategie postupného načítání
    - Určování relevance a dynamické načítání kontextu
    - Zpracování multimodálního kontextu a bezpečnostní aspekty
  - **Přístupy k implementaci**: Architektury s jedním vláknem oproti architekturám s více agenty
    - Techniky dělení kontextu na části a určování priorit
    - Strategie postupného načítání a komprese kontextu
    - Vrstvené přístupy ke kontextu a optimalizace načítání
  - **Rámec měření**: Rozvíjející se metriky pro hodnocení účinnosti kontextu
    - Efektivita vstupů, výkon, kvalita a uživatelská zkušenost
    - Experimentální přístupy k optimalizaci kontextu
    - Analýza selhání a metodiky zlepšování

#### Aktualizace navigace kurikula (README.md)
- **Vylepšená struktura modulů**: Aktualizovaná tabulka kurikula zahrnující nová pokročilá témata
  - Přidáno kontextové inženýrství (5.14) a vlastní přenosy (5.15) záznamy
  - Sjednocené formátování a navigační odkazy napříč všemi moduly
  - Aktualizované popisy odrážející aktuální rozsah obsahu

### Vylepšení struktury adresářů
- **Sjednocení pojmenování**: Přejmenováno „mcp transport“ na „mcp-transport“, aby název odpovídal ostatním složkám pokročilých témat
- **Organizace obsahu**: Všechny složky 05-AdvancedTopics nyní používají jednotný vzor pojmenování (mcp-[topic])

### Vylepšení kvality dokumentace
- **Soulad se specifikací MCP**: Veškerý nový obsah odkazuje na aktuální specifikaci MCP 2025-06-18
- **Vícejazyčné příklady**: Komplexní ukázky kódu v jazycích C#, TypeScript a Python
- **Podnikové zaměření**: Vzory připravené pro produkční nasazení a integrace s cloudem Azure v celém dokumentu
- **Vizuální dokumentace**: Diagramy Mermaid pro vizualizaci architektury a toků

## 18. srpna 2025

### Komplexní aktualizace dokumentace – standardy MCP 2025-06-18

#### Doporučené postupy zabezpečení MCP (02-Security/) – Kompletní modernizace
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Kompletně přepracováno v souladu se specifikací MCP 2025-06-18
  - **Povinné požadavky**: Přidány výslovné požadavky MUST/a MUST NOT z oficiální specifikace s jasnými vizuálními indikátory
  - **12 základních bezpečnostních postupů**: Přepracováno z 15bodového seznamu na komplexní bezpečnostní oblasti
    - Zabezpečení tokenů a ověřování s integrací externího poskytovatele identity
    - Správa relací a zabezpečení přenosu s kryptografickými požadavky
    - Ochrana před hrozbami specifickými pro AI s integrací Microsoft Prompt Shields
    - Řízení přístupu a oprávnění na základě principu nejnižších oprávnění
    - Bezpečnost obsahu a monitorování s integrací Azure Content Safety
    - Zabezpečení dodavatelského řetězce s komplexním ověřováním komponent
    - Zabezpečení OAuth a prevence útoků typu confused deputy s implementací PKCE
    - Reakce na incidenty a obnova s automatizovanými možnostmi
    - Soulad s předpisy a správa v souladu s regulačními požadavky
    - Pokročilá bezpečnostní opatření s architekturou nulové důvěry
    - Integrace bezpečnostního ekosystému Microsoft s komplexními řešeními
    - Průběžný vývoj zabezpečení pomocí adaptivních postupů
  - **Bezpečnostní řešení Microsoft**: Rozšířené pokyny k integraci Prompt Shields, Azure Content Safety, Entra ID a GitHub Advanced Security
  - **Zdroje pro implementaci**: Komplexní odkazy na zdroje rozdělené do kategorií: oficiální dokumentace MCP, bezpečnostní řešení Microsoft, bezpečnostní standardy a příručky k implementaci

#### Pokročilá bezpečnostní opatření (02-Security/) – Podniková implementace
- **MCP-SECURITY-CONTROLS-2025.md**: Kompletně přepracováno s bezpečnostním rámcem podnikové úrovně
  - **9 komplexních bezpečnostních oblastí**: Rozšířeno od základních opatření k podrobnému podnikovému rámci
    - Pokročilé ověřování a autorizace s integrací Microsoft Entra ID
    - Zabezpečení tokenů a ochrana před jejich předáváním s komplexním ověřováním
    - Bezpečnostní opatření pro relace s prevencí jejich únosu
    - Bezpečnostní opatření specifická pro AI s prevencí prompt injection a otravy nástrojů
    - Prevence útoků typu confused deputy se zabezpečením proxy OAuth
    - Zabezpečení spouštění nástrojů pomocí sandboxu a izolace
    - Bezpečnostní opatření dodavatelského řetězce s ověřováním závislostí
    - Opatření pro monitorování a detekci s integrací SIEM
    - Reakce na incidenty a obnova s automatizovanými možnostmi
  - **Příklady implementace**: Přidány podrobné bloky konfigurace YAML a ukázky kódu
  - **Integrace řešení Microsoft**: Komplexní pokrytí bezpečnostních služeb Azure, GitHub Advanced Security a správy podnikových identit

#### Zabezpečení pokročilých témat (05-AdvancedTopics/mcp-security/) – Implementace připravená pro produkční nasazení
- **README.md**: Kompletně přepracováno pro implementaci zabezpečení v podnikovém prostředí
  - **Soulad s aktuální specifikací**: Aktualizováno podle specifikace MCP 2025-06-18 s povinnými bezpečnostními požadavky
  - **Vylepšené ověřování**: Integrace Microsoft Entra ID s komplexními příklady pro .NET a Java Spring Security
  - **Integrace zabezpečení AI**: Implementace Microsoft Prompt Shields a Azure Content Safety s podrobnými příklady v Pythonu
  - **Pokročilé zmírňování hrozeb**: Komplexní příklady implementace pro
    - Prevenci útoků typu confused deputy pomocí PKCE a ověřování souhlasu uživatele
    - Prevenci předávání tokenů pomocí ověřování cílové skupiny a zabezpečené správy tokenů
    - Prevenci únosu relace pomocí kryptografického svázání a behaviorální analýzy
  - **Integrace podnikového zabezpečení**: Monitorování Azure Application Insights, kanály detekce hrozeb a zabezpečení dodavatelského řetězce
  - **Kontrolní seznam implementace**: Jasné rozlišení povinných a doporučených bezpečnostních opatření a výhod bezpečnostního ekosystému Microsoft

### Kvalita dokumentace a soulad se standardy
- **Odkazy na specifikace**: Všechny odkazy aktualizovány na aktuální specifikaci MCP 2025-06-18
- **Bezpečnostní ekosystém Microsoft**: Vylepšené pokyny k integraci v celé bezpečnostní dokumentaci
- **Praktická implementace**: Přidány podrobné ukázky kódu v .NET, Javě a Pythonu s podnikovými vzory
- **Organizace zdrojů**: Komplexní kategorizace oficiální dokumentace, bezpečnostních standardů a příruček k implementaci
- **Vizuální indikátory**: Jasné označení povinných požadavků oproti doporučeným postupům


#### Základní koncepty (01-CoreConcepts/) – Kompletní modernizace
- **Aktualizace verze protokolu**: Aktualizováno tak, aby odkazovalo na aktuální specifikaci MCP 2025-06-18 s verzováním podle data (formát RRRR-MM-DD)
- **Upřesnění architektury**: Vylepšené popisy hostitelů, klientů a serverů odrážející současné architektonické vzory MCP
  - Hostitelé jsou nyní jasně definováni jako aplikace AI koordinující více připojení klientů MCP
  - Klienti jsou popsáni jako konektory protokolu udržující vztah jedna ku jedné se servery
  - Servery jsou rozšířeny o scénáře místního i vzdáleného nasazení
- **Restrukturalizace primitiv**: Kompletní přepracování primitiv serverů a klientů
  - Primitiva serveru: Zdroje (zdroje dat), Výzvy (šablony), Nástroje (spustitelné funkce) s podrobnými vysvětleními a příklady
  - Primitiva klienta: Vzorkování (dokončování LLM), Vyžádání vstupu (vstup od uživatele), Protokolování (ladění/monitorování)
  - Aktualizováno o současné vzory zjišťování (`*/list`), načítání (`*/get`)a spouštění (`*/call`) metod
- **Architektura protokolu**: Představen dvouvrstvý architektonický model
  - Datová vrstva: základ JSON-RPC 2.0 se správou životního cyklu a primitivy
  - Transportní vrstva: STDIO (místní) a Streamable HTTP se SSE (vzdálené) mechanismy přenosu
- **Bezpečnostní rámec**: Komplexní bezpečnostní principy zahrnující výslovný souhlas uživatele, ochranu soukromí dat, bezpečné spouštění nástrojů a zabezpečení transportní vrstvy
- **Vzory komunikace**: Aktualizované zprávy protokolu znázorňující toky inicializace, zjišťování, spouštění a oznámení
- **Příklady kódu**: Aktualizované vícejazyčné příklady (.NET, Java, Python, JavaScript) odrážející aktuální vzory MCP SDK

#### Zabezpečení (02-Security/) – Komplexní revize zabezpečení  
- **Soulad se standardy**: Plný soulad s bezpečnostními požadavky specifikace MCP 2025-06-18
- **Vývoj ověřování**: Zdokumentován vývoj od vlastních serverů OAuth k delegování na externího poskytovatele identity (Microsoft Entra ID)
- **Analýza hrozeb specifických pro AI**: Rozšířené pokrytí moderních vektorů útoků na AI
  - Podrobné scénáře útoků prompt injection s příklady z reálného světa
  - Mechanismy otravy nástrojů a vzory útoků „rug pull“
  - Otrava kontextového okna a útoky matoucí model
- **Bezpečnostní řešení AI společnosti Microsoft**: Komplexní pokrytí bezpečnostního ekosystému Microsoft
  - AI Prompt Shields s pokročilými technikami detekce, zvýrazňování a oddělovačů
  - Vzory integrace Azure Content Safety
  - GitHub Advanced Security pro ochranu dodavatelského řetězce
- **Pokročilé zmírňování hrozeb**: Podrobná bezpečnostní opatření pro
  - Únos relací se scénáři útoků specifickými pro MCP a požadavky na kryptografické ID relací
  - Problémy confused deputy v proxy scénářích MCP s výslovnými požadavky na souhlas
  - Zranitelnosti při předávání tokenů s povinnými ověřovacími opatřeními
- **Zabezpečení dodavatelského řetězce**: Rozšířené pokrytí dodavatelského řetězce AI, včetně základních modelů, služeb vektorových reprezentací, poskytovatelů kontextu a rozhraní API třetích stran
- **Základy zabezpečení**: Vylepšená integrace podnikových bezpečnostních vzorů včetně architektury nulové důvěry a bezpečnostního ekosystému Microsoft
- **Organizace zdrojů**: Komplexní odkazy na zdroje kategorizované podle typu (Oficiální dokumentace, standardy, výzkum, řešení Microsoft, příručky k implementaci)

### Vylepšení kvality dokumentace
- **Strukturované vzdělávací cíle**: Vylepšené vzdělávací cíle s konkrétními a prakticky využitelnými výsledky 
- **Křížové odkazy**: Přidány odkazy mezi souvisejícími tématy zabezpečení a základních konceptů
- **Aktuální informace**: Všechny odkazy na data a specifikace aktualizovány podle aktuálních standardů
- **Pokyny k implementaci**: V obou oddílech byly přidány konkrétní a prakticky využitelné pokyny k implementaci

## 16. července 2025

### Vylepšení souboru README a navigace
- Navigace kurikulem v README.md byla kompletně přepracována
- Nahrazeny `<details>` značky přístupnějším formátem založeným na tabulkách
- Vytvořeny alternativní možnosti rozvržení v nové složce „alternative_layouts“
- Přidány příklady navigace ve stylu karet, záložek a akordeonu
- Aktualizována část struktury repozitáře tak, aby zahrnovala všechny nejnovější soubory
- Vylepšena část „Jak používat toto kurikulum“ o jasná doporučení
- Aktualizovány odkazy na specifikaci MCP, aby vedly na správné URL
- Přidána část o kontextovém inženýrství (5.14) do struktury kurikula

### Aktualizace studijní příručky
- Studijní příručka byla kompletně přepracována tak, aby odpovídala aktuální struktuře repozitáře
- Přidány nové části o klientech a nástrojích MCP a oblíbených serverech MCP
- Aktualizována vizuální mapa kurikula, aby přesně odrážela všechna témata
- Vylepšeny popisy pokročilých témat tak, aby zahrnovaly všechny specializované oblasti
- Aktualizována část případových studií, aby odrážela skutečné příklady
- Přidán tento komplexní protokol změn

### Příspěvky komunity (06-CommunityContributions/)
- Přidány podrobné informace o serverech MCP pro generování obrázků
- Přidána komplexní část o používání Claude ve VSCode
- Přidány pokyny k nastavení a používání terminálového klienta Cline
- Aktualizována část o klientech MCP tak, aby zahrnovala všechny oblíbené možnosti klientů
- Vylepšeny příklady příspěvků přesnějšími ukázkami kódu

### Pokročilá témata (05-AdvancedTopics/)
- Všechny složky specializovaných témat byly uspořádány s jednotným pojmenováním
- Přidány materiály a příklady z oblasti kontextového inženýrství
- Přidána dokumentace k integraci agentů Foundry
- Vylepšena dokumentace k integraci zabezpečení Entra ID

## 11. června 2025

### Počáteční vytvoření
- Vydána první verze vzdělávacího programu MCP pro začátečníky
- Vytvořena základní struktura všech 10 hlavních částí
- Přidána vizuální mapa vzdělávacího programu pro snadnější orientaci
- Přidány ukázkové projekty v několika programovacích jazycích

### Začínáme (03-GettingStarted/)
- Vytvořeny první ukázky implementace serveru
- Přidány pokyny pro vývoj klientů
- Zahrnuty pokyny k integraci klientů LLM
- Přidána dokumentace k integraci s VS Code
- Implementovány události odesílané ze serveru (SSE) příklady serverů

### Základní koncepty (01-CoreConcepts/)
- Přidáno podrobné vysvětlení architektury klient-server
- Vytvořena dokumentace klíčových komponent protokolu
- Zdokumentovány vzory zasílání zpráv v MCP

## 23. května 2025

### Struktura repozitáře
- Inicializován repozitář se základní strukturou složek
- Vytvořeny soubory README pro každou hlavní část
- Zřízena infrastruktura pro překlady
- Přidány obrázky a diagramy

### Dokumentace
- Vytvořen úvodní soubor README.md s přehledem vzdělávacího programu
- Přidány soubory CODE_OF_CONDUCT.md a SECURITY.md
- Vytvořen soubor SUPPORT.md s pokyny, jak získat pomoc
- Vytvořena předběžná struktura studijní příručky

## 15. dubna 2025

### Plánování a rámec
- Počáteční plánování vzdělávacího programu MCP pro začátečníky
- Stanoveny vzdělávací cíle a cílová skupina
- Navržena struktura vzdělávacího programu o 10 částech
- Vytvořen koncepční rámec pro příklady a případové studie
- Vytvořeny počáteční prototypy příkladů klíčových konceptů

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->