# Model Context Protocol (MCP) kezdőknek

![MCP-for-beginners](../../translated_images/hu/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-közreműködők](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-problémák](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-pull requestek](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PR-eket szívesen fogadunk](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-figyelők](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-forkok](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-csillagok](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ez a nyílt forráskódú tananyag a Model Context Protocol alapjait mutatja be (MCP) valós, több nyelven bemutatott példákon keresztül, .NET-ben (C##), Java, TypeScript, JavaScript, Rust és Python használatával. Fejlesztőknek készült, és gyakorlati módszereket mutat be moduláris, skálázható és biztonságos AI-munkafolyamatok létrehozásához, az első kérésalapú szervertől a felderítésen, az engedélyezésen, a tesztelésen, a telepítésen, az útválasztáson és a skálázáson át.

## Amit megtanulsz

- Magyarázd el az MCP-gazdagépek, -kliensek és -szerverek szerepét, valamint képességeiket.
- Magyarázd el, hogyan működik az MCP állapot nélküli, kérésalapú modellje: nincs szükség munkamenet beállítására, a szerverek pedig önmagukat a `server/discover`segítségével írják le, és minden kérés saját metaadatokat hordoz.
- Építs és tesztelj egy MCP-szervert, majd csatlakoztass hozzá egy klienst.
- Alkalmazz biztonsági gyakorlatokat MCP-alkalmazásokban.
- Használd az MCP-t gyakorlati projektekben, és ismerkedj meg a haladó mintákkal.

## Gyors kezdés

Alapvető programozási ismeretekre, [a Gitre](https://git-scm.com/downloads), [a Visual Studio Code-ra](https://code.visualstudio.com/)és [a Node.js 26.14.0 LTS-re](https://nodejs.org/dist/v26.14.0/)van szükséged, amely az npm-et is tartalmazza.

1. Klónozd a tárolót, majd nyisd meg a VS Code-ban:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Fordítások nélküli letöltéshez használd a [Többnyelvű támogatás](#multi-language-support).
2. Telepítsd és építsd le a [TypeScript első szerveres mintapéldáját](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Futtasd `npm run inspector` a mintában leírtak szerint. Használd az Inspector javított 2.18.0-s kiadását, válaszd ki a modern protokollt, csatlakozz, majd hívd meg a(z) `add` a(z) `1` és `2`; az eredménynek ennek kell lennie: `3`. Az [Inspector útmutató](./03-GettingStarted/13-mcp-inspector/README.md) ismerteti az eszközt és a 2.17.0-s biztonsági közleményt.

   Ha az Inspector-csomag nem érhető el a csomagtárolódból, kövesd a [forrásból történő buildelésre vonatkozó útmutatót](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), majd futtasd ezt a parancsot a mintakönyvtárból, és cseréld le `<inspector-cli-path>` értékét a lefordított CLI elérési útjára:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4&#46; Folytasd az [első szerverről szóló leckével](./03-GettingStarted/01-first-server/README.md) és a [tanulási úttal](#your-learning-journey)&#46; Másik nyelv használatához válassz egy [számológépes mintát](#basic-mcp-calculator-samples), például a [Python&#45;számológépet](./03-GettingStarted/samples/python/README.md).

## MCP&#45;verzió

Ez a tananyag az MCP [2026&#45;07&#45;28&#45;as specifikációját](https://modelcontextprotocol.io/specification/2026-07-28)célozza&#46; Az MCP protokollverziói dátumalapúak; lásd a [specifikáció verziózásáról](https://modelcontextprotocol.io/specification/versioning) és a [MCP újdonságairól](./01-CoreConcepts/mcp-2026-07-28.md) szóló részeket a részletekért&#46;

A `2026-07-28` verzió eltávolítja a `initialize` kézfogást és a `Mcp-Session-Id` protokollmunkamenetet&#46; Eszköz meghívása előtt nem kell munkamenetet nyitni&#58; minden kérés tartalmazza a protokollverziót és az ügyfél képességeit, az ügyfél pedig először meghívhatja a `server/discover` végpontot, hogy megtudja, mit támogat a szerver&#46; Az alkalmazások továbbra is kezelhetik a saját állapotukat; az MCP&#45;nek egyszerűen nem kell azt a protokollban továbbítania&#46; Azokat a leckéket, amelyek szándékosan megtartják a régebbi működést, örököltként jelöljük&#46;

## Aktuális állapot

2026&#46; december 4&#45;i állapot szerint a 00–12&#46; modulok leckéi és első féltől származó mintái az MCP `2026-07-28`verzióját célozzák&#46; A leckékben említett külső szerverek, gazdagépek és szolgáltatók más verziókat is támogathatnak&#46;

- **Automatizált ellenőrzések:** Az [minták érvényesítésére szolgáló munkafolyamat](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definíciója](../../.github/workflows/samples-ci.yml)) 60 feladatot teljesített a következőn&#58; `main` ezen a véglegesítésen&#58; `7977ad14`; egy feltételes feladat kimaradt&#46; A folyamat a Rust, Java, JavaScript és TypeScript, &#46;NET, valamint Python nyelveket foglalja magában&#46; Egyes feladatok több mintát lefedő, közös tesztcsomagok&#46; A későbbi módosításokat a saját lekéréseikben ellenőrzik&#46;
- **Amit az ellenőrzések nem bizonyítanak:** Az ellenőrzések offline buildeket és teszteket futtatnak&#46; Nem hajtják végre a leckék minden kódrészletét, és nem tesztelnek élő modell&#45; vagy felhőszolgáltatókat, bejelentkezési folyamatokat vagy grafikus eszközöket&#46; Azokhoz a lépésekhez, amelyekhez saját fiókra vagy erőforrásokra van szükség, nézd meg az egyes leckék előfeltételeit&#46;
- **Részletek és előzmények:** A [változásnapló](./changelog.md) dátum szerint sorolja fel a tananyag módosításait&#46; A [javítási jelentés](./REMEDIATION_REPORT.md) rögzíti az ellenőrzés hatókörét és a fennmaradó hiányosságokat, az [auditjelentés](./AUDIT_REPORT.md) pedig a december 2&#45;i történeti alapállapotot mutatja&#46;
- **Fordítások:** Csak az angol fájlokat frissítjük kézzel&#46; A lefordított példányok automatikusan készülnek, és lemaradhatnak a legújabb angol módosításoktól&#46;

## A tanulási utad

Haladj végig ezeken a szakaszokon sorrendben, vagy válassz témát a tananyag táblázatából&#46;

1. **Megértés:** Kezdd a [bevezetéssel](./00-Introduction/README.md) és az [alapfogalmakkal](./01-CoreConcepts/README.md).
2. **Építés:** Hozz létre egy [első szervert](./03-GettingStarted/01-first-server/README.md), [klienst](./03-GettingStarted/02-client/README.md), valamint [LLM-klienst](./03-GettingStarted/03-llm-client/README.md). Ezután fedezd fel a [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)és az [Inspectort](./03-GettingStarted/13-mcp-inspector/README.md). Opcionálisan próbáld ki a [Foundry Toolkitet](./03-GettingStarted/07-aitk/README.md) és más [MCP-gazdagépeket](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Biztonság:** Tanulmányozd a [biztonságot](./02-Security/README.md), [egyszerű hitelesítést](./03-GettingStarted/11-simple-auth/README.md), [az OAuthot](./05-AdvancedTopics/mcp-oauth2-demo/README.md)és a [Microsoft Entra ID-t](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Alkalmazás:** Fedezd fel a [tesztelést](./03-GettingStarted/08-testing/README.md), [az üzembe helyezést](./03-GettingStarted/09-deployment/README.md), [a gyakorlati megvalósítást](./04-PracticalImplementation/README.md), [a bevált gyakorlatokat](./08-BestPractices/README.md)és az [esettanulmányokat](./09-CaseStudy/README.md).
5. **Haladj tovább:** Válassz a fennmaradó témák közül: [haladó témakörök](./05-AdvancedTopics/README.md), [közösségi hozzájárulások](./06-CommunityContributions/README.md), [a korai bevezetés tanulságai](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [adatbázis-laborok](./11-MCPServerHandsOnLabs/README.md)és [eszközök](./12-tooling/README.md). Opcionálisan fedezd fel a [haladó szerverhasználatot](./03-GettingStarted/10-advanced/README.md), [az MRTR-elicitationt](./05-AdvancedTopics/mcp-protocol-features/README.md)és az [MCP Apps alkalmazásokat](./03-GettingStarted/15-mcp-apps/README.md).

## A teljes tanterv

Az időtartamok hozzávetőleges tervezési becslések, nem mért értékek, és nem tartalmazzák a beállítást, a letöltéseket vagy a felhő-erőforrások létrehozását. Az indexek navigációra szolgálnak, nem jelentenek további, időzített leckéket. **Kezdő szintű** nem feltételez MCP-tapasztalatot; a **középhaladó szintű** feltételezi, hogy tudsz helyi eszközt készíteni; a **haladó szintű** pedig feltételezi, hogy képes vagy biztonságossá tenni és tesztelni egyet. Minden hivatkozott lecke ismerteti a saját előfeltételeit.

| Modul | Téma | Leírás | Hivatkozás | Szint | Becsült idő |
|--------|-------|-------------|------|-------|----------------|
| 00 | Bevezetés az MCP-be | A Model Context Protocol áttekintése és jelentősége az AI-folyamatokban | [További információ](./00-Introduction/README.md) | Kezdő | 20–40 perc |
| 0.1 | MCP-szójegyzék | Közérthető meghatározások a gazdagépekről, kliensekről, szerverekről, felderítésről, engedélyezésről és más alapvető fogalmakról | [Szójegyzék](./00-Introduction/glossary.md) | Kezdő | Referencia |
| 01 | Az alapfogalmak magyarázata | Az MCP alapfogalmainak részletes bemutatása | [További információ](./01-CoreConcepts/README.md) | Kezdő | 20–40 perc |
| 1.1 | Mi változott az MCP-ben? (2026-07-28) | Állapot nélküli protokoll, Extensions keretrendszer és funkciók kivezetése az aktuális specifikációban | [Útmutató](./01-CoreConcepts/mcp-2026-07-28.md) | Kezdő | 20–40 perc |
| 02 | Biztonság az MCP-ben | Biztonsági fenyegetések és bevált gyakorlatok; a vállalati ellenőrzőlisták opcionálisak | [További információ](./02-Security/README.md) | Kezdő | 20–40 perc |
| 2.1 | CIMD- és DCR-engedélyezés | Hasonlítsd össze az előnyben részesített CIMD-regisztrációt az elavult DCR-tartalékmegoldással egy védett MCP-szerver használatával | [Példa](./02-Security/samples/cimd-dcr-auth/README.md) | Haladó | 60–120 perc |
| 03 | Ismerkedés az MCP-vel | Környezet beállítása, alapvető szerverek/kliensek, integráció | [További információ](./03-GettingStarted/README.md) | Kezdő | Navigáció |
| 3.1 | Első szerver | Hozd létre az első MCP-szerveredet | [Útmutató](./03-GettingStarted/01-first-server/README.md) | Kezdő | 45–90 perc |
| 3.2 | Első kliens | Készíts egy egyszerű MCP-klienst | [Útmutató](./03-GettingStarted/02-client/README.md) | Kezdő | 45–90 perc |
| 3.3 | Kliens LLM-mel | Nagy nyelvi modellek integrálása | [Útmutató](./03-GettingStarted/03-llm-client/README.md) | Kezdő | 45–90 perc |
| 3.4 | VS Code-integráció | MCP-szerverek használata a VS Code-ban | [Útmutató](./03-GettingStarted/04-vscode/README.md) | Kezdő | 45–90 perc |
| 3.5 | stdio-szerver | Szerverek létrehozása stdio-átvitellel | [Útmutató](./03-GettingStarted/05-stdio-server/README.md) | Kezdő | 45–90 perc |
| 3.6 | HTTP-adatfolyam | HTTP-adatfolyam megvalósítása az MCP-ben | [Útmutató](./03-GettingStarted/06-http-streaming/README.md) | Kezdő | 45–90 perc |
| 3.7 | Microsoft Foundry Toolkit | A Microsoft Foundry Toolkit használata MCP-vel | [Útmutató](./03-GettingStarted/07-aitk/README.md) | Kezdő | 45–90 perc |
| 3.8 | Tesztelés | Teszteld az MCP-szervered megvalósítását | [Útmutató](./03-GettingStarted/08-testing/README.md) | Középhaladó | 45–90 perc |
| 3.9 | Üzembe helyezés | MCP-szerverek üzembe helyezése éles környezetben | [Útmutató](./03-GettingStarted/09-deployment/README.md) | Középhaladó | 60–120 perc |
| 3.10 | Haladó szerverhasználat | Használj haladó szervereket a fejlett funkciókhoz és a jobb architektúrához | [Útmutató](./03-GettingStarted/10-advanced/README.md) | Haladó | 60–120 perc |
| 3.11 | Egyszerű hitelesítés | Fejezet a hitelesítés alapoktól történő bemutatásáról és az RBAC-ról | [Útmutató](./03-GettingStarted/11-simple-auth/README.md) | Középhaladó | 60–120 perc |
| 3.12 | MCP-gazdagépek | A Claude Desktop, a Cursor, a Cline és más MCP-gazdagépek konfigurálása | [Útmutató](./03-GettingStarted/12-mcp-hosts/README.md) | Kezdő | 45–90 perc |
| 3.13 | MCP Inspector | MCP-szerverek hibakeresése és tesztelése az Inspector eszközzel | [Útmutató](./03-GettingStarted/13-mcp-inspector/README.md) | Kezdő | 30–45 perc |
| 3.14 | Kérdezz meg egy felhasználót vagy egy modellt (áthelyezve) | A régi könyvjelzők miatt maradt itt: felhasználó megkérdezése a 3.18-ban, modell megkérdezése az 5.6-ban vagy a 3.3-ban | [Merre tovább?](./03-GettingStarted/14-sampling/README.md) | Referencia | 5 perc |
| 3.15 | MCP Apps | Készíts MCP Apps-alkalmazásokat | [Útmutató](./03-GettingStarted/15-mcp-apps/README.md) | Haladó | 60–120 perc |
| 3.16 | Mi az a Foundry Toolbox? | **Opcionális – felhő szükséges.** A Microsoft Foundry eszköztárában található eszközök listázása az MCP Inspector és a Python segítségével; Azure szükséges (fizetős erőforrások) | [Útmutató](./03-GettingStarted/16-foundry-toolbox/README.md) | Középhaladó | 30–45 perc |
| 3.17 | Állapotmentes kérések és explicit fogantyúk | Felderítés, metaadatok, hívóhoz kötött kosarak és két replika körkörös útválasztás mögött; Python, TypeScript, C#, valamint a Java- és Rust-portok a központi adatcseréhez | [Útmutató](./03-GettingStarted/17-stateless-core/README.md) | Középhaladó | 45–60 perc |
| 3.18 | Több oda-vissza fordulós felhasználói bevitel | Elicitation, explicit hozzájárulás, védett folytatási állapot és biztonságos újrapróbálkozások; az URL-mód a böngészőben kérdez rá az adatok felfedése nélkül; Python, TypeScript, C#, valamint egy Java-kliens az URL-mód paritásához | [Útmutató](./03-GettingStarted/18-multi-round-trip/README.md) | Középhaladó | 45–60 perc |
| 3.19 | Feliratkozások és módosítási események | Figyelje a módosításokat, nyugtázza őket, szűrjön, indítsa újra a figyelést megszakadt adatfolyam után, és műveleti kulccsal szűrje ki az ismétléseket; Python | [Útmutató](./03-GettingStarted/19-subscriptions/README.md) | Középhaladó | 30–45 perc |
| 3.20 | Novemberi partner migrálása | Vizsgálja meg a régi és az új partnereket, csak akkor váltson tartalékra, ha az engedélyezett, és soha ne tegye ezt jogosultsági hiba esetén; vezetékes nyomkövetéssel igazolja, melyik revízió futott le; Python-labor migrációs kártyákkal Pythonhoz, TypeScripthoz és C-hez#, Javához és Rusthoz | [Útmutató](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Haladó | 60–75 perc |
| 04 | Gyakorlati megvalósítás | SDK-k, hibakeresés, tesztelés, újrafelhasználható prompt-sablonok | [További információ](./04-PracticalImplementation/README.md) | Középhaladó | 60–120 perc |
| 4.1 | Lapozás | Nagy eredményhalmazok kezelése kurzoralapú lapozással | [Útmutató](./04-PracticalImplementation/pagination/README.md) | Középhaladó | 45–90 perc |
| 4.2 | Gyorsítótárazás | Katalógus gyorsítótárazása a bérlők adatainak megosztása nélkül: `ttlMs`, `cacheScope`, elkülönített gyorsítótárak engedélyezési környezetenként és érvénytelenítés módosításkor | [Útmutató](./04-PracticalImplementation/caching/README.md) | Középhaladó | 30–45 perc |
| 05 | Haladó témák az MCP-ben | Multimodális MI, skálázás, vállalati használat | [További információ](./05-AdvancedTopics/README.md) | Haladó | Navigáció |
| 5.1 | Azure-integráció | MCP-integráció az Azure-ral | [Útmutató](./05-AdvancedTopics/mcp-integration/README.md) | Haladó | 60–120 perc |
| 5.2 | Multimodalitás | Munka több modalitással | [Útmutató](./05-AdvancedTopics/mcp-multi-modality/README.md) | Haladó | 60–120 perc |
| 5.3 | OAuth2-demó | OAuth2-hitelesítés megvalósítása | [Útmutató](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Középhaladó | 60–120 perc |
| 5.4 | Explicit kontextus | Használjon argumentumokat, erőforrás-URI-kat és a szerver által létrehozott fogantyúkat; az örökölt Roots elavult az MCP-ben `2026-07-28` | [Útmutató](./05-AdvancedTopics/mcp-root-contexts/README.md) | Haladó | 60–120 perc |
| 5.5 | Útválasztás | MCP-útválasztási stratégiák | [Útmutató](./05-AdvancedTopics/mcp-routing/README.md) | Haladó | 60–120 perc |
| 5.6 | Modell közvetlen meghívása | Generálás közvetlenül egy modellszolgáltatóval, költségkorlátok és külön hozzájárulás mellett; az örökölt Sampling elavult az MCP-ben `2026-07-28` | [Útmutató](./05-AdvancedTopics/mcp-sampling/README.md) | Haladó | 60–120 perc |
| 5.7 | Skálázás | MCP-megvalósítások skálázása | [Útmutató](./05-AdvancedTopics/mcp-scaling/README.md) | Haladó | 60–120 perc |
| 5.8 | Biztonság | Haladó biztonsági megfontolások | [Útmutató](./05-AdvancedTopics/mcp-security/README.md) | Haladó | 60–120 perc |
| 5.9 | Webes keresés | Webes keresési képességek megvalósítása | [Útmutató](./05-AdvancedTopics/web-search-mcp/README.md) | Haladó | 60–120 perc |
| 5.10 | Valós idejű adatfolyam | Valós idejű adatfolyam-funkciók létrehozása | [Útmutató](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Haladó | 60–120 perc |
| 5.11 | Valós idejű keresés | Valós idejű keresés megvalósítása | [Útmutató](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Haladó | 60–120 perc |
| 5.12 | Entra ID-hitelesítés | Hitelesítés Microsoft Entra ID-val | [Útmutató](./05-AdvancedTopics/mcp-security-entra/README.md) | Középhaladó | 60–120 perc |
| 5.13 | Foundry-integráció | Integráció a Microsoft Foundryval | [Útmutató](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Haladó | 60–120 perc |
| 5.14 | Kontextustervezés | Hatékony kontextustervezési technikák | [Útmutató](./05-AdvancedTopics/mcp-contextengineering/README.md) | Haladó | 60–120 perc |
| 5.15 | Egyéni MCP-átvitel | Egyéni átviteli megvalósítások | [Útmutató](./05-AdvancedTopics/mcp-transport/README.md) | Haladó | 60–120 perc |
| 5.16 | Protokollfunkciók | Folyamatjelzések, megszakítás, erőforrás-sablonok | [Útmutató](./05-AdvancedTopics/mcp-protocol-features/README.md) | Haladó | 60–120 perc |
| 5.17 | Ellenséges többügynökös érvelés | Két ügynök ellentétes álláspontokat képvisel megosztott MCP-eszközök használatával, és egy bíróügynök értékeli őket | [Útmutató](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Haladó | 60–120 perc |
| 5.18 | Üzemeltetett ügynök Foundry-eszköztárral | **Választható – felhő szükséges.** Python- vagy .NET-alapú üzemeltetett ügynök, amely Foundry-eszköztárat használ, hívóoldali jóváhagyás-ellenőrzéssel, verziórögzítéssel és eszközkereséssel; Azure szükséges (fizetős erőforrások) | [Útmutató](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Haladó | 60–90 perc |
| 5.19 | Béta-bővítmények | **Választható.** Hasonlítsa össze a Skills, a Server Cards és az Events megoldásokat életciklus-szakaszonként; futtasson egy helyi, lekérdezési módú Events-fixture-t | [Útmutató](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Haladó | 45–60 perc |
| 5.20 | Tasks-bővítmény | Feladatot adjon vissza, ne ígéretet: iratkozzon fel, kérdezze le, adjon meg bemenetet, szakítsa meg, majd indítsa újra a folytatást újraindítás után (Béta-bővítmény); Python, C# | [Útmutató](./05-AdvancedTopics/mcp-tasks/README.md) | Haladó | 60–75 perc |
| 5.21 | Átjáróházirend | Engedélyezze azt a kérést, amelyet az átjáró ténylegesen továbbít: ellenőrizze az útválasztást és `Mcp-Param-*` a fejléceket a törzshöz képest, az engedélyezést a token alapján végezze, emelje a hatókörök szintjét, továbbítsa a W3C nyomkövetési kontextust, és biztonságosan próbálja újra az elveszett írásokat; Python, TypeScript; választható APIM-házirend | [Útmutató](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Haladó | 75–90 perc |
| 5.22 | Vállalati hitelesítés (választható) | Ki bocsátotta ki ezt a tokent, és kinek szól? Hasonlítsa össze a felhasználói delegálást és az ügyfél-hitelesítő adatokat (M2M) valamint az Enterprise-Managed Authorization ID-JAG cserét a kibocsátó és a célközönség szerint, kizárólag helyi kibocsátókkal; Python, TypeScript | [Útmutató](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Haladó | 60–90 perc |
| 06 | Közösségi hozzájárulások | Hogyan járulhat hozzá az MCP-ökoszisztémához | [Útmutató](./06-CommunityContributions/README.md) | Középhaladó | 20–40 perc |
| 6.1 | A felderítés nem egyenlő a megbízhatósággal | Ellenőrizzen egy regiszterbejegyzést, rögzítse az eszközdefiníciókat, és válassza külön a felderítést az engedélyezéstől | [Útmutató](./06-CommunityContributions/discover-vs-trust/README.md) | Középhaladó | 45–60 perc |
| 07 | Korai bevezetésből származó tapasztalatok | Valós megvalósítási történetek | [Útmutató](./07-LessonsfromEarlyAdoption/README.md) | Középhaladó | 20–40 perc |
| 7.1 | Microsoft MCP-szerverek | Microsoft MCP-szerverek példáinak felfedezése | [Útmutató](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Középhaladó | 20–40 perc |
| 08 | Az MCP bevált gyakorlatai | Teljesítmény, hibatűrés, rugalmasság | [Útmutató](./08-BestPractices/README.md) | Középhaladó | 20–40 perc |
| 8.1 | Megbízhatósági sidecarok | Megbízhatósági minták felfedezése | [Útmutató](./08-BestPractices/reliability-sidecars/README.md) | Középhaladó | 60–120 perc |
| 8.2 | Eszköztervezés | Tervezzen olyan eszközöket, amelyeket a modell ki tud választani, a kliens pedig megbízhat bennük: strukturált eredmények, sémakorlátok, rögzített definíciók | [Útmutató](./08-BestPractices/tool-design/README.md) | Középhaladó | 60–90 perc |
| 09 | MCP-esettanulmányok | Gyakorlati megvalósítási példák | [Útmutató](./09-CaseStudy/README.md) | Középhaladó | 20–40 perc |
| 9.1 | Dokumentációs MCP-esettanulmány | Dokumentációs szerverrel kapcsolatos forgatókönyv felfedezése | [Útmutató](./09-CaseStudy/docs-mcp/README.md) | Középhaladó | 45–90 perc |
| 10 | Gyakorlati műhelymunka | MCP-szerver készítése a Microsoft Foundry Toolkit segítségével | [Műhelymunka](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Középhaladó | Navigáció |
| 10.1 | Modellek és ügynökök | Modellek és ügynökök felfedezése | [1. labor](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Középhaladó | 45–90 perc |
| 10.2 | Böngészőügynök | Böngészőügynök csatlakoztatása | [2. labor](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Középhaladó | 45–90 perc |
| 10.3 | Időjárás-szerver | Időjárás-szerver létrehozása | [3. labor](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Középhaladó | 45–90 perc |
| 10.4 | Fejlesztési munkafolyamat | Git- és szerkesztői munkafolyamat automatizálása | [4. labor](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Középhaladó | 45–90 perc |
| 11 | MCP-szerver adatbázis-integrációja | Átfogó, 13 laborból álló gyakorlati tanulási út PostgreSQL-integrációhoz | [Laborok](./11-MCPServerHandsOnLabs/README.md) | Haladó | Navigáció |
| 11.1 | Bevezetés | Az MCP és az adatbázis-integráció áttekintése, kiskereskedelmi analitikai felhasználási esettel | [00. labor](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Haladó | 45–90 perc laboronként |
| 11.2 | Alapvető architektúra | Az MCP-szerver architektúrájának, az adatbázisrétegeknek és a biztonsági mintáknak a megismerése | [01. labor](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Haladó | 45–90 perc laboronként |
| 11.3 | Biztonság és több-bérlős működés | Sor szintű biztonság, hitelesítés és több-bérlős adathozzáférés | [02. labor](./11-MCPServerHandsOnLabs/02-Security/README.md) | Haladó | 45–90 perc laboronként |
| 11.4 | Környezet beállítása | Fejlesztési környezet, Docker és Azure-erőforrások beállítása | [03. labor](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Haladó | 45–90 perc laboronként |
| 11.5 | Adatbázis-tervezés | PostgreSQL beállítása, kiskereskedelmi séma tervezése és mintaadatok | [04. labor](./11-MCPServerHandsOnLabs/04-Database/README.md) | Haladó | 45–90 perc laboronként |
| 11.6 | MCP-szerver megvalósítása | Szerver létrehozása adatbázis-integrációval | [05. labor](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Haladó | 45–90 perc laboronként |
| 11.7 | Eszközfejlesztés | Adatbázis-lekérdező eszközök és sémavizsgálat létrehozása | [06. labor](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Haladó | 45–90 perc laboronként |
| 11.8 | Szemantikus keresés | Vektorbeágyazások megvalósítása Azure OpenAI és pgvector használatával | [07. labor](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Haladó | 45–90 perc laboronként |
| 11.9 | Tesztelés és hibakeresés | Tesztelési stratégiák, hibakereső eszközök és ellenőrzési módszerek | [08. labor](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Haladó | 45–90 perc laboronként |
| 11.10 | VS Code-integráció | VS Code MCP-integráció és MI-csevegés használatának beállítása | [09. labor](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Haladó | 45–90 perc laboronként |
| 11.11 | Üzembe helyezési stratégiák | Docker-telepítés, Azure Container Apps és skálázási megfontolások | [10. labor](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Haladó | 45–90 perc laboronként |
| 11.11a | Két valódi replika | **Választható.** Futtassa ugyanazt a hívást két, közös tárolót használó replika-folyamaton, indítsa újra az egyiket, próbálkozzon újra biztonságosan, és kapcsolja össze a nyomkövetéseket; választható, költségkerettel korlátozott Azure-sablon | [Útmutató](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Haladó | 45–60 perc |
| 11.12 | Felügyelet | Application Insights, naplózás, teljesítményfigyelés | [11. labor](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Haladó | 45–90 perc laboronként |
| 11.13 | Bevált gyakorlatok | Teljesítményoptimalizálás, a biztonság megerősítése és éles környezetre vonatkozó tippek | [12. labor](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Haladó | 45–90 perc laboronként |
| 12 | Eszközök | MCP-szerverek csatlakoztatása gazdaalkalmazásokhoz | [Útmutató](./12-tooling/README.md) | Középhaladó | 20–40 perc |
| 12.1 | Copilot alkalmazás | MCP-szerverek használata a Copilot alkalmazásban | [Útmutató](./12-tooling/01-copilot-app/README.md) | Középhaladó | 45–90 perc |

## Mintakód-projektek

Kezdésként válasszon egy számológépes példát, majd fedezze fel a gyakorlati megvalósításokat.

### Alapvető MCP-számológép-példák

| Nyelv | Leírás | Hivatkozás |
|----------|-------------|------|
| C# | MCP-szerver példa | [Kód megtekintése](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-számológép | [Kód megtekintése](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-bemutató | [Kód megtekintése](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-kiszolgáló | [Kód megtekintése](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-példa | [Kód megtekintése](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-példa | [Kód megtekintése](./03-GettingStarted/samples/rust/README.md) |

### Haladó MCP-megvalósítások

| Nyelv | Leírás | Hivatkozás |
|----------|-------------|------|
| C# | Haladó példa | [Kód megtekintése](./04-PracticalImplementation/samples/csharp/README.md) |
| Java Springgel | Konténeralkalmazás-példa | [Kód megtekintése](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Haladó példa | [Kód megtekintése](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Összetett megvalósítás | [Kód megtekintése](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Konténerpélda | [Kód megtekintése](./04-PracticalImplementation/samples/typescript/README.md) |

## Alapvető háttérismeretek

Az MCP egy protokoll: az információcsere közös szabályrendszere. Egy MCP- **gazda** olyan alkalmazás, amely kezeli a modellel való interakciókat, és minden MCP- **klienst** minden egyes MCP- **kiszolgálóhoz** csatlakozik. Minden kliens pontosan egy kiszolgálóval kommunikál. A kiszolgálók olyan képességeket tesznek elérhetővé, mint az eszközök, az erőforrások és az utasítások. Maga a modell nem MCP-kliens.

## Segítség és források

- Használd a [tanulási útmutatót](./study_guide.md) a vizuális áttekintéshez és az ajánlott tanulási útvonalakhoz, a [fogalomtárat](./00-Introduction/glossary.md) az ismeretlen kifejezésekhez, az [változásnaplót](./changelog.md) pedig a tananyag frissítéseihez.
- Csatlakozz a [Microsoft Foundry Discord-szerveréhez](https://discord.gg/nTYy5BXMWG) az MCP megvitatásához, vagy látogasd meg a [Microsoft Foundry fejlesztői fórumot](https://aka.ms/foundry/forum) a termékekkel kapcsolatos visszajelzések és hibák jelzéséhez.
- Fedezd fel az [MCP dokumentációját](https://modelcontextprotocol.io/) és az [MCP-közösséget](https://modelcontextprotocol.io/community/communication).

### Többnyelvű támogatás

#### Fordítások a következő közreműködésével: [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arab](../ar/README.md) | [bengáli](../bn/README.md) | [bolgár](../bg/README.md) | [burmai (mianmari)](../my/README.md) | [kínai (egyszerűsített)](../zh-CN/README.md) | [kínai (hagyományos, hongkongi)](../zh-HK/README.md) | [kínai (hagyományos, makaói)](../zh-MO/README.md) | [kínai (hagyományos, tajvani)](../zh-TW/README.md) | [horvát](../hr/README.md) | [cseh](../cs/README.md) | [dán](../da/README.md) | [holland](../nl/README.md) | [észt](../et/README.md) | [finn](../fi/README.md) | [francia](../fr/README.md) | [német](../de/README.md) | [görög](../el/README.md) | [héber](../he/README.md) | [hindi](../hi/README.md) | [magyar](./README.md) | [indonéz](../id/README.md) | [olasz](../it/README.md) | [japán](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [koreai](../ko/README.md) | [litván](../lt/README.md) | [maláj](../ms/README.md) | [malajálam](../ml/README.md) | [maráthi](../mr/README.md) | [nepáli](../ne/README.md) | [nigériai pidzsin](../pcm/README.md) | [norvég](../no/README.md) | [perzsa (fárszi)](../fa/README.md) | [lengyel](../pl/README.md) | [portugál (brazíliai)](../pt-BR/README.md) | [portugál (portugáliai)](../pt-PT/README.md) | [pandzsábi (gurmukhi)](../pa/README.md) | [román](../ro/README.md) | [orosz](../ru/README.md) | [szerb (cirill)](../sr/README.md) | [szlovák](../sk/README.md) | [szlovén](../sl/README.md) | [spanyol](../es/README.md) | [szuahéli](../sw/README.md) | [svéd](../sv/README.md) | [tagalog (filippínó)](../tl/README.md) | [tamil](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [török](../tr/README.md) | [ukrán](../uk/README.md) | [urdu](../ur/README.md) | [vietnámi](../vi/README.md)

> **Klónozás helyi gépre?**
>
> Ez a tárház több mint 50 nyelvű fordítást tartalmaz, ami jelentősen megnöveli a letöltés méretét. A fordítások nélküli klónozáshoz használd a sparse checkout funkciót:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Így mindent megkapsz, amire a kurzus elvégzéséhez szükséged van, jóval gyorsabb letöltéssel.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Közreműködés a tanulóközösségben

Ez a tananyag a hozzád hasonló tanulók közreműködésével válik még értékesebbé! Akár elírást javítasz, érthetőbb magyarázatot javasolsz, vagy új példát adsz hozzá, a közreműködésed segít más kezdőknek a sikerben.

Köszönet a Microsoft kiemelt szakemberének, [Shivam Goyalnak](https://www.linkedin.com/in/shivam2003/) a kódmintákhoz való hozzájárulásért.

A közreműködés folyamata befogadó és támogató. A legtöbb közreműködéshez Közreműködői licencszerződés szükséges (CLA), de az automatizált eszközök gördülékenyen végigvezetnek a folyamaton.

## 📜 Nyílt forráskódú tananyag

A teljes tananyag MIT [LICENC](../../LICENSE)alatt érhető el, vagyis szabadon felhasználhatod, módosíthatod és megoszthatod. Ez támogatja küldetésünket, hogy az MCP-ismeretek mindenütt elérhetők legyenek a fejlesztők számára.
## 🤝 Közreműködési irányelvek

A projekt örömmel fogadja a közreműködéseket és javaslatokat. A legtöbb közreműködéshez el kell fogadnod a
Közreműködői licencszerződést (CLA) amelyben kijelented, hogy jogosult vagy megadni nekünk, és ténylegesen meg is adod nekünk
a közreműködésed felhasználásának jogát. Részletekért látogasd meg a következő oldalt: <https://cla.opensource.microsoft.com>.

Pull request beküldésekor egy CLA-bot automatikusan megállapítja, hogy szükséges-e benyújtanod
CLA-t, és ennek megfelelően jelöli meg a PR-t ((például állapotellenőrzéssel vagy megjegyzéssel)). Egyszerűen kövesd a bot által
adott utasításokat. Ezt csak egyszer kell megtenned az összes olyan tárházban, amely a CLA-nkat használja.

A projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/).
További információért lásd a [Magatartási kódex GYIK-jét](https://opensource.microsoft.com/codeofconduct/faq/) vagy
írj a következő címre: [opencode@microsoft.com](mailto:opencode@microsoft.com) ha további kérdésed vagy észrevételed van.

---

*Készen állsz, hogy belevágj az MCP világába? Kezdd a következővel: [00. modul – Bevezetés az MCP-be](./00-Introduction/README.md) és tedd meg az első lépéseidet a Model Context Protocol fejlesztésének világában!*



## 🎒 További kurzusok
Csapatunk más kurzusokat is készít! Nézd meg ezeket:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j kezdőknek](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js kezdőknek](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain kezdőknek](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ügynökök
[![AZD kezdőknek](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI kezdőknek](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP kezdőknek](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-ügynökök kezdőknek](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatív AI-sorozat
[![Generatív AI kezdőknek](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Alapvető tananyagok
[![Gépi tanulás kezdőknek](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Adattudomány kezdőknek](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI kezdőknek](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kiberbiztonság kezdőknek](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webfejlesztés kezdőknek](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT kezdőknek](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-fejlesztés kezdőknek](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sorozat
[![Copilot AI-val támogatott páros programozáshoz](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-kaland](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->