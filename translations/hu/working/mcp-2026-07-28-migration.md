# MCP 2026-07-28 migrációs leltár

Ez a lecke a következőre vonatkozik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Leltár dátuma:** 2026-12-04.
**Alapállapot:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Állapot:** leltár az 1. réteg migrációjával, a 2. réteg eltávolításaival és a 3. réteg mintáinak eredményeivel;
nem a teljes adattárra kiterjedő teljesítési igazolás.
Az 1. réteg (migrációs) eredményeit a
[Az 1. réteg eredményei](#layer-1-outcomes-migration-pr). A tényleges törléseket a
részben található [eltávolítási napló](#removal-ledger) és a
[A 2. réteg eredményei](#layer-2-outcomes-removal-pr). Az új, futtatható példákat és
a fennmaradó hiányosságokat a [A 3. réteg eredményei](#layer-3-outcomes-feature-pr).

## Hatókör és módszer

Mielőtt az adattár bármely fájlját módosítottuk volna, felsoroltuk mind a 13 887 követett elérési utat.
A szövegfájlokban, beleértve az összes követett fordítást, megkerestük a kért
verzió-, életciklus-, Roots-, Sampling-, Logging-, átviteli, Tasks- és folyamatjelző
mintákat. A függőségi jegyzékeket a kulcsszavas találatoktól függetlenül vettük számba.
A leltár 77 jegyzéket, 160 angol nyelvű lecke/mintavételi README- vagy modul
Markdown-bejegyzést, 156, régi vagy új protokollkifejezéseket tartalmazó angol fájlt, valamint
2 896 egyező lefordított fájlt talált 55 nyelvi könyvtárban.
Ezek fájlszámok, nem hibás minták számai.

A keresések a következőket is tartalmazták: `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, munkamenet-tárolók,
ragadós útválasztás, `roots/list`, `list_roots`, `listRoots`, Roots-visszahívások/változás
értesítései, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, erőforrás-előfizetések, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, valamint az ügyféltől a szerver felé irányuló folyamatjelzés.
A kiterjesztéskészlet jegyzetfüzeteket, szkripteket, jegyzékeket és zárolási fájlokat is tartalmazott.

A minták többségét korábbi módosításokban már átültették. Egy kifejezés előfordulása nem
bizonyítja a régi vezetékprotokoll viselkedését. A negatív tesztek például azt ellenőrzik, hogy egy eltávolított
fejléc hiányzik; az Apps-leckében van egy szokványos, `ping`nevű eszköz; a Java pedig
a `initialize` kulcsgenerátorhoz használja. Ezek egyike sem protokollszintű életben tartó jelzés.

## Hiteles források és a kéréshez képesti eltérések

A minták besorolása előtt olvasd el:

- [Végleges változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Elavult funkciók jegyzéke](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Kiadásra jelölt verzióról szóló blogbejegyzés](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK-elavulások](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Meglévő migrációs lecke](../01-CoreConcepts/mcp-2026-07-28.md)
- [Végleges verziókezelési szabályok](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Végleges MRTR-szabályok](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks-kiterjesztés](https://modelcontextprotocol.io/extensions/tasks)

| Kért funkciócsoport | Ellenőrzött állapot és megvalósítási következmény |
| --- | --- |
| Kézfogás, protokoll-munkamenet fejléc, protokollszintű életben tartó jelzés | Eltávolítva a modern magból; a negatív teszteket és a szándékos kompatibilitási dokumentációt őrizzük meg, ne az aktív, ajánlott használatot. |
| Roots-, Sampling- és Logging-képességek | Elavultak, de nincsenek eltávolítva; legkorábban 2027-07-28-án vagy azután megjelenő revízióban távolíthatók el. Új példákban ne vezessük be őket. |
| A Sampling helyettesítése | A normatív jegyzék közvetlen szolgáltatói API-kat javasol. Az MRTR az elavult Sampling-adat kézbesítését módosítja; ettől a Sampling nem válik aktív, nem elavult funkcióvá. Részesítsük előnyben a meglévő, közvetlen szolgáltatói példákat. |
| Elicitation | Használjuk az MRTR-t. A végleges `inputRequests` értékek a `method` és `params`formát tartalmazzák; ne másoljuk át a kiadásra jelölt verzióról szóló blogbejegyzés elavult `type`/`schema` formátumát. |
| A Roots helyettesítése | Használjunk explicit eszközargumentumokat, erőforrás-URI-kat vagy szerverkonfigurációt. A beágyazott Roots-kérés kompatibilitási támogatás, nem pedig az új kialakítás előnyben részesített megoldása. |
| Kérés metaadatai | A protokollverzió és az ügyfél képességei kötelezők; az ügyfélazonosító AJÁNLOTT, nem KÖTELEZŐ. Ezekben a példákban küldjük el az azonosítót. Ez nem hitelesítés. |
| Felderítés és HTTP-útválasztás | Valósítsuk meg a felderítést; a metódust és a protokollverziót tükrözzük a HTTP-fejlécekben. `Mcp-Name` a névvel ellátott műveletekre vonatkozik, nem válogatás nélkül minden RPC-re. |
| Eredmények és gyorsítótár-jelzések | A szokásos alapvető eredmények a `complete`használják; az MRTR a `input_required`formátumot használja. A gyorsítótárazható, befejezett felderítési/listázási/eredményekhez a `ttlMs` és a `cacheScope`szükséges; nem minden eredmény gyorsítótárazható. |
| Tasks | A kiterjesztés bevezeti a `resultType: "task"`elemet. Őrizzük meg, ne kényszerítsük az összes választ `complete`formára. Használjuk a get/update/és cancel műveleteket; az eltávolított list/eredményműveletek nem helyettesítő megoldások. |
| Értesítések és adatfolyam | A változásokhoz használjunk POST-válaszhoz kötött, feliratkozással engedélyezett adatfolyamokat. A folyamatjelzés a szervertől az ügyfél felé irányul, és kéréshez kötött. Nincs önálló GET vagy esemény-visszajátszás/folytatása. |
| Naplók | Részesítsük előnyben a nyelvi naplózást a stderr-re és az OpenTelemetryt. A kérésenkénti protokollnaplózás továbbra is elavult kompatibilitási viselkedés, nem új megfigyelhetőségi példa. |
| Engedélyezés és sémák | Kódbeváltás előtt ellenőrizzük a megadott kibocsátót; kössük a hitelesítő adatokat a kibocsátóhoz; részesítsük előnyben a CIMD-t/a DCR előzetes regisztrációja helyett. Használjunk tényleges JSON Schema 2020-12-támogatást, beleértve a helyi hivatkozásokat és a korlátozott validálást. |
| Szó szerinti, nulla találatos ellenőrzés | Összeegyeztethetetlen a megtartott fordításokkal, a szükséges korábbi migrációs jelentés/figyelmeztetéseivel, a negatív tesztekkel és az érvényes, beágyazott kompatibilitási adatokkal. Jelentsük a nyers találatokat, és soroljuk be az összes kivételt; ne töröljünk hasznos teszteket, és ne írjuk át a múltat a nulla találat elérése érdekében. |

Az elavult funkciók jegyzékének azon állítása, hogy egyetlen funkciót sem távolítottak el, *a
életciklus-szabályzatban* nem cáfolja a változásnaplóban szereplő, kompatibilitást megtörő eltávolításokat.
A mérvadó forrás a végleges specifikáció, nem a korábbi, kiadásra jelölt verzióról szóló blogbejegyzés.

## SDK-támogatás

A protokolltámogatásra nem a főverzióból következtettünk, hanem a kiadási megjegyzéseket ellenőriztük.
A támogatás alsó verzióhatára és az adattár tesztelt,/rögzített célverziója külön fogalom.
Tartsuk meg a jelenlegi célverziókat, ahogy azt az [AGENTS.md](../AGENTS.md)megköveteli, ahelyett, hogy
a már migrált mintákat az első támogató kiadásra visszaminősítenénk.
Egy minta nem LEGACY pusztán azért, mert nem érhető el helyi fordító vagy csomagtükör.

| SDK | A kiadási bizonyítékok alapján megállapított első stabil támogatás | Meglévő adattári célverzió | Megjegyzések |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Használjuk a `MCPServer` és a modern `Client`megoldást; vizsgáljuk meg a tényleges felderítési forgalmat. |
| TypeScript/JavaScript moduláris SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) és a hozzá illő moduláris csomagok | 2.4.0; Node adapter 2.1.2 | A régi, monolitikus/örökölt adapter nem célverzió. A csomagok adaptereinek verziói egymástól függetlenek. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Ellenőrizzük a felderítést/kérésenkénti egyeztetését, ne csak a csomaghivatkozásokat. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Használjuk a `io.modelcontextprotocol.modern`megoldást. A kiadási megjegyzések kifejezetten jelzik, hogy a modern ügyfélkiterjesztések még nem támogatottak. |
| Spring AI | [2.1.0, ellenőrzötten támogató kiadás](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Az explicit `MODERN` jelen van a szerverkonfigurációkban. A legkorábbi támogató kiadást nem sikerült függetlenül megállapítani. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` önmagában továbbra is a régi életciklust választja; használjuk az explicit felderítési életciklust. |
| Inspector | [2.17.0, jelenlegi stabil kiadás](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | A kiadás biztonsági javításokat tartalmaz. Ne cseréljük le egy régebbi tükör alapértelmezett verziójára. |

## Mintaleltár és döntések

A kapcsos zárójelet tartalmazó elérési utak testvérkönyvtárakat sorolnak fel, nem további, át nem vizsgált projekteket.
`ok` azt jelenti, hogy a statikus leltárban nem azonosítottunk aktív tiltott használatot; a futtatás
továbbra is **ELLENŐRIZETLEN** marad az alábbi rögzítésig. A támogató SDK-verzió nem jelenti azt, hogy
minden opcionális kiterjesztés megvalósult. A megosztott tesztjegyzékek az őket használó minta SDK-ját öröklik; a kizárólag felhő-SDK-t használó példák nem MCP-szerver SDK-k.
A megosztott tesztjegyzékek az őket használó minta SDK-ját öröklik; a kizárólag felhő-SDK-t használó példák nem MCP-szerver SDK-k.

| fájl/mappa | lecke | nyelv/SDK | használt funkciók | állapot (eltávolítva/elavult/rendben) | támogatja az SDK a 2026-07-28-as verziót? (I/N + verzió) | döntés (MIGRÁLÁS / ELTÁVOLÍTÁS / LEGACY / MEGTARTÁS) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Biztonság | TypeScript moduláris SDK | Modern HTTP, CIMD, kibocsátó-ellenőrzések, explicit DCR-kompatibilitás | rendben | I, 2.4.0 | MEGTARTÁS |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Első szerver | C#, Spring AI, Python, Rust, TypeScript | Felderítés, eszközök, stdio/HTTP, metaadatok | rendben | I, 2.4.0 / 2.1.0 a Java 2.2.0-val / 2.3.0 / 3.12.1 / 2.4.0 | MEGTARTÁS |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Ügyfél | C#, Java, Python, Rust, TypeScript | Modern felderítés és számológéphívások | rendben | I, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | MEGTARTÁS |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Ügyféllisták | C#, Java, Python, TypeScript | A modern ügyfélpéldákra kiterjednek a tesztcsomagok | rendben | I, a használó tesztcsomag verziója rögzített | MEGTARTÁS |
| `03-GettingStarted/02-client/client_example_rust.rs` | Árván maradt ügyféllista | Rust | Örökölt `serve()` és nem létező testvér-számológép-útvonal | eltávolítva | I, az rmcp 3.12.1 támogatja a helyettesítő megoldást | ELTÁVOLÍTÁS: a 2. rétegben elvégezve; a futtatható Rust-megoldás duplikátuma |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Modellügyfél | C#, Java, Python, Rust, TypeScript | Közvetlen szolgáltatói integráció és eszköz-diszpécselés | rendben | I, a használó jegyzékek aktuális célverziókat használnak | MEGTARTÁS |
| `03-GettingStarted/04-vscode/solution` | VS Code | Gazdagép konfigurációja | Helyi számológép indítása | rendben | I, modern szerverekre hivatkozik; a gazdagép támogatása különálló | MEGTARTÁS |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Modern helyi adatátvitel | rendben | I, 2.4.0 / 2.3.0 | MEGTARTÁS |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktuális moduláris szerver, de elavult csomagleírás | rendben | I, 2.4.0 | MIGRÁLÁS: a specifikáció címkéjének javítása és a végrehajtható fájl ellenőrzése. **Elvégezve az 1. rétegben:** `package.json` a leírás most 2026-07-28-at jelez; a build, a nyers stdio-vezetékprotokoll és az Inspector 2.17.0 ellenőrizve (lásd az eredményeket) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Kéréshez kötött folyamatjelzés és állapot nélküli hívások | rendben | I, 2.4.0 / 2.3.0 | MEGTARTÁS |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Modern ügyfél, MODERN szerver, folyamatjelzés | rendben | I, 2.2.0 / Spring AI 2.1.0 | MEGTARTÁS |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicit felderítés, állapot nélküli HTTP | rendben | I, 3.12.1 | MEGTARTÁS |
| `03-GettingStarted/07-aitk/solution` | Eszközkészlet-hozzárendelés | Python-listázás | Számológép négyzetgyökvonó eszköze | rendben | I, a hivatkozott Python 2.3.0-s megoldás | MEGTARTÁS |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Speciális szerver | Python/TypeScript | Sémák és alacsony szintű eszközkezelők | rendben | I, 2.3.0 / 2.4.0 | MEGTARTÁS |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Helyi bearer-hitelesítés | Python/TypeScript | Védett modern végpont | rendben | I, 2.3.0 / 2.4.0 | MEGTARTÁS |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT-labor | JWT-könyvtárak, MCP SDK nélkül | Token-ellenőrzési gyakorlatok | rendben | I, a mellékelt modern hitelesítési mintákon keresztül; nincs önálló MCP-függőség | MEGTARTÁS |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Hatókörhöz kötött hitelesítés | Python/TypeScript | JWT hozzáférési tokenek és modern eszközök | rendben | I, 2.3.0 / 2.4.0 | MEGTARTÁS |
| `03-GettingStarted/14-sampling/code/python` | Ügyfél által kezdeményezett modellkérések | Python | MRTR, az elavult Sampling beágyazása, szolgáltatói visszahívás, közvetlen LLM-összehasonlítás | elavult | I, 2.3.0; nem nem támogatott SDK miatti kivétel | ELTÁVOLÍTÁS: a 2. rétegben elvégezve; a közvetlen szolgáltatói és elicitation-helyettesítésekre mutató hivatkozások |
| `03-GettingStarted/14-sampling/solution/python` | Termékleírási feladat | Python | Ugyanaz az elavult Sampling-tartalom az MRTR-en keresztül | elavult | Y, 2.3.0 | ELTÁVOLÍTÁS: a 2. rétegben elvégezve; a hasznos tanulságok megmaradtak a helyettesítő megjegyzésben |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI-erőforrások, sandboxolt host, alkalmazáseszköz-hívások | rendben | Y, core 2.4.0; ext-apps 2.0.4 | MEGTARTÁS; különítsd el az alkalmazás eszköznevét az eltávolított core RPC-től |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps-indító | npm-wrapper | Gyermekprojekt indítása | rendben | Y a gyermekmanifestben | MEGTARTÁS |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | Toolbox-felderítés külső szolgáltatáson | rendben | Y, MCP 2.3.0; az éles szolgáltatás ellenőrzése nem történt meg | MEGTARTÁS |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Számológépek | Mind a hat fő nyelv | Eszközök, felderítés, modern transzportok | rendben | Y, a jelenlegi célverziók rögzítve | MEGTARTÁS |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Közös ellenőrzések | C#, Node, Python | Pozitív, modern viselkedés és az eltávolított metódusokra vonatkozó negatív állítások | rendben | Y, a minták tulajdonosi verziói rögzítve | CSAK azokat a teszteket KELL MIGRÁLNI, amelyek az érintett/eltávolított mintáktól függenek; a negatív állításokat meg kell tartani |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Gyakorlati üzembe helyezés | C#/Aspire | Modern HTTP és szolgáltatási alapértelmezések | rendben | Y, MCP 2.4.0; az infrastruktúraprojektek nem függenek az MCP-től | MEGTARTÁS |
| `04-PracticalImplementation/samples/java/containerapp` | Tartalombiztonság | Java/LangChain4j | Modern eszközhívások és külső biztonsági szolgáltató | rendben | Y, modern kliens konfigurálva; a szolgáltatóhoz hitelesítő adatok szükségesek | MEGTARTÁS |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Gyakorlati szerverek | JavaScript, TypeScript, Python | Modern eszközök/erőforrások/utasítások | rendben | Y, 2.4.0 / 2.3.0 | MEGTARTÁS |
| `04-PracticalImplementation/pagination` | Lapozás | Python | Korlátozott listázás és kurzorok | rendben | Y, közös Python 2.3.0-s tesztcsomag | MEGTARTÁS |
| `05-AdvancedTopics/samples` és gyökérszintű requirements | Közös haladó tesztcsomag | Python | Kifejezett handle-ök, MRTR-elicitation, előrehaladás, közvetlen szolgáltató, soros transzport | rendben | Y, 2.3.0 | MEGTARTÁS; a nyelvek lefedettségét külön kell bővíteni |
| `05-AdvancedTopics/mcp-root-contexts` | Kifejezett kontextus | Közös Python-tesztcsomag | Kifejezett argumentumok/erőforrások és engedélyezett handle-ök, nem Roots-képesség | rendben | Y, 2.3.0 | MEGTARTÁS: már hasznos helyettesítő megoldás |
| `05-AdvancedTopics/mcp-sampling` | Közvetlen szolgáltatói generálás | Közös Python-tesztcsomag | A szolgáltató Responses API-ja, nem a protokoll Sampling funkciója | rendben | Y, 2.3.0 | MEGTARTÁS: a registry által ajánlott helyettesítő megoldás |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERN, védett szerver | rendben | Y, 2.2.0 / 2.1.0 | MEGTARTÁS |
| `05-AdvancedTopics/web-search-mcp` | Webes keresés | Közös Python-tesztcsomag | Keresőeszközök és közvetlen szolgáltatói hívások | rendben | Y, 2.3.0 | MEGTARTÁS |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Ügynökintegráció | Python/notebook | Helyi MCP-híd és felhőhatár | rendben | Y, közös 2.3.0-s verziórögzítés; az éles szolgáltatás ellenőrzése nem történt meg | MEGTARTÁS |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosztolt ügynök | Szolgáltató/ügynök-SDK-k | Külső Toolbox-jóváhagyás és eszközkeresés | rendben | Nincs közvetlen MCP-szerver-SDK; a külső protokoll ellenőrzése nem történt meg | MEGTARTÁS, a szolgáltatásverziókra vonatkozó fenntartásokat kifejezetten megtartva |
| `06-CommunityContributions/samples/python` | CSV-hozzájárulás | Python | Modern eszközök és korlátozott CSV-bemenet | rendben | Y, 2.3.0 | MEGTARTÁS |
| `07-LessonsfromEarlyAdoption/samples/python` | Korai alkalmazási forgatókönyvek | Python | Modern eszközök és szolgáltatótól független tesztek | rendben | Y, 2.3.0 | MEGTARTÁS |
| `08-BestPractices/samples/python` | Bevált gyakorlatok | Python | Eszközellenőrzés, korlátozott viselkedés, modern metaadatok | rendben | Y, 2.3.0 | MEGTARTÁS |
| `08-BestPractices/reliability-sidecars/python` | Megbízhatósági kiegészítő | Python, MCP-függőség nélkül | Alkalmazásszintű újrapróbálkozások és idempotencia | rendben | Nincs wire SDK; modern szerverek mellett használható | MEGTARTÁS |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentáció-visszakeresés | Python | Modern dokumentációs eszközök és tanulási tervek | rendben | Y, 2.3.0 | MEGTARTÁS |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Szerkesztői dokumentáció | Host-konfiguráció | Külső szerver a VS Code-ban | rendben | Külső host/a szerver viselkedése nincs ellenőrizve | MEGTARTÁS |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` és gyökérszintű pyproject | Munkafolyamat-laborok | Python | Böngésző/időjárás/GitHub-eszközök, felderítés, kifejezett jóváhagyások | rendben | Y, 2.3.0 | MEGTARTÁS |
| `11-MCPServerHandsOnLabs/solution` és requirements-test | Adatbázis/RAG-laborok | Python | Modern eszközök, MRTR, elavult protokollnaplózási hívás | elavult | Y, 2.3.0 | A naplóírást MIGRÁLNI kell stderr-re, és frissíteni kell a függő ellenőrzéseket/dokumentáció. **Az 1. rétegben elvégezve:** `sales_summary` naplók stderr-re a következőn keresztül `logging`; wire-teszt, öt labor README-je és `VALIDATION.md` frissítve (az eredményekért lásd) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Angol nyelvű tananyag | Tananyag | Dokumentáció és beágyazott kódrészletek | Jelenlegi magyarázatok és történeti/elavulásra vonatkozó hivatkozások | rendben | A kódrészletekre a megfelelő SDK-táblázatot kell alkalmazni | A fennmaradó ajánlásokat MIGRÁLNI kell/csak a navigációt illetően; a pontos figyelmeztetéseket meg kell őrizni |
| `01-CoreConcepts/mcp-2026-07-28.md` | Mi változott | Történeti összehasonlítás | Szándékosan korábbi/és későbbi wire-példák | rendben | Nem végrehajtható, régi minta | MEGTARTÁS; soha ne töröld |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Történeti bizonyítékok | Dokumentáció | Korábbi változatok és rögzített korlátozások | rendben | Nem futtatható minták | A történet megőrzése; a jelenlegi eredmények hozzáfűzése |
| `translations/**`, `translated_images/**` | Generált tananyag | Generált másolatok | Régebbi protokollhivatkozások, beleértve a már eltávolított angol leckéket is | elavult/eltávolított hivatkozások | A fordított szövegből ne következtess az SDK-támogatásra | Változatlanul MEGTARTÁS; az érintett angol forrásokból újragenerálandó |

A kezdeti leltárban nincsenek megerősített, nem támogatott SDK-t használó LEGACY minták.
Ne tegyél hamis legacy feliratot egy modern képességekkel rendelkező SDK-ra azért, mert a futtatás
ezen a gépen sikertelen. A hiányzó funkciótámogatás a hiányosságok táblázatába tartozik.

## Eltávolítási nyilvántartás

A 2. réteg az 1. réteg alapjából törli a következő fájlokat. Az alábbi útvonalak
történeti feljegyzések, nem már nem létező fájlokra mutató hivatkozások. A védett
„Mi változott” lecke és a generált fordítások változatlanok maradnak.

| Tényleges eltávolítás vagy megtartott terület | Indok | Mi lép a helyébe |
| --- | --- | --- |
| TÖRLÉS `03-GettingStarted/02-client/client_example_rust.rs` | Régi életciklus; megkettőzi a futtatható, modern Rust-klienst, és nincs önálló manifestje/tesztbejegyzés; egy nem létező testvérszerverre hivatkozik | [Modern Rust-megoldás](../03-GettingStarted/02-client/solution/rust/README.md); a klienslecke megtartja ezt a hivatkozást, és helyettesítő megjegyzést fűz hozzá |
| TÖRLÉS `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Az MRTR-transzport modern, de a Sampling továbbra is elavult; a közvetlen szolgáltatóval való összehasonlítás megkettőzi a meglévő generálási tananyagot | [Közvetlen szolgáltatói modellkliensek](../03-GettingStarted/03-llm-client/README.md), [közvetlen generálás](../05-AdvancedTopics/mcp-sampling/README.md), valamint [MRTR-elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| TÖRLÉS `03-GettingStarted/14-sampling/solution/README.md` és `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | A termékfeladat ugyanazt az elavult képességet ismétli meg, és a törölt szolgáltatói segédtől függ | [Leckét helyettesítő megjegyzés](../03-GettingStarted/14-sampling/README.md); nincs megkettőzött feladat vagy hibás, jövőbeli mintahivatkozás |
| Oktatóanyag-részek és kódrészletek ELTÁVOLÍTÁSA innen: `03-GettingStarted/14-sampling/README.md` | A régi szöveg tévesen azt állította, hogy az MRTR korszerűvé teszi a Samplinget | Rövid helyettesítő megjegyzés a meglévő útvonalon, közvetlen szolgáltatói/jelenlegi elicitationnel és a normatív elavulási/módosításokra mutató hivatkozásokkal |
| TÖRLÉS `03-GettingStarted/tests/python/test_sampling.py`; csak a képességektől független védelmi ellenőrzések helyettesítése | Mintaspecifikus katalógus/a szolgáltatóspecifikus ellenőrzéseknek már nincs gazdamintájuk; a kapcsolódó folytatás védelmének törlése visszalépést jelentene a lefedettségben | [Csak teszteléshez használt elicitation-fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-regressziók](../../../03-GettingStarted/tests/python/test_mrtr.py), valamint meglévő [közvetlen szolgáltatói tesztek](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` megőrzi a hitelesített alanyhoz való kötést |
| Önálló Roots/A Sampling-lecke mappanevei az 05. modulban | Nem eltávolítandó elemek: a tartalom már most is a kifejezett kontextust tanítja/közvetlen API-k | A jelenlegi helyettesítő megoldások megtartása és az elavulási megjegyzések pontosítása |
| Az Apps alkalmazáseszközének neve `ping` | Nem eltávolított core RPC; a szokásos `tools/call` neveket az alkalmazás határozza meg | Az Apps-funkciók megtartása; pontosítás vagy átnevezés csak szükség esetén, a félreértések elkerülésére |

Összesen 15 fájl eltávolítva: a Rust-listázás, a 14. leckéhez tartozó 13 kód- és/dokumentációs fájl, valamint a Sampling tesztfájl. A lecke útvonala rövid megjegyzésként megmarad.
Egyetlen SDK-verzió sem változott; két elavult manifest eltávolítása nem verzióemelés.
A bejövő navigáció javításai lefedik a gyökérszintű

útvonalat, a kliens- és haladószerver-leckéket, az Apps `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`navigációját, a közös Python-teszt dokumentációját és az aktuális
bejegyzést. A történeti changelog `changelog.md`
auditútvonalára vonatkozó említések történeti adatok maradnak, nem aktív/hivatkozások vagy útmutatások.
többé nem regisztrálja egyik `.github/samples.json` törölt mintát sem; a dokumentációs kódrészleteket ellenőrző tesztek már nem várnak Python-kódblokkokat
a helyettesítő megjegyzésben, a CI-kiválasztást ellenőrző regressziós tesztek pedig elutasítják a megszüntetett gyökérútvonalakat.
A folytatás sértetlenségét, a lejáratot, a kérés

hívójához való kötését és az azonos kérések visszajátszását/továbbra is valódi SDK-elicitation fedi le. A csak tesztelésre szolgáló fixture nem
új hiányossági minta, éles jóváhagyási rendszer vagy a 3. réteg helyettesítője.
Tananyag-térkép

## A nyelvek a futtatható forráskódot vagy a bemutatott kódrészleteket jelölik, nem a fordításokat.

A 03. modul jellemzően a Python, TypeScript, C
, Java és Rust nyelvet támogatja; a JavaScript#számológép szintén teljes értékű példa. A 05. modul főként Pythonból és Java
OAuthból, valamint Python
alapú hosztolt ügynökökből áll. Az alábbi nyelvi hiányok nem SDK-hibák./Modul# lecke

| Fogalmak/Nyelvek vagy forma | 00 Bevezetés; szójegyzék | Hostok, kliensek, szerverek, terminológia |
| --- | --- | --- |
| Fogalmi | 01 Alapfogalmak; mi változott | Eszközök |
| erőforrások | utasítások, metaadatok, felderítés, történeti különbségek/Python, JavaScript, C/, Java-kódrészletek; migrációs ábrák | 02 Biztonság; biztonsági kontrollok; bevált gyakorlatok és gyorsreferencia-oldalak#Engedélyezési határok, promptinjekció, bizalom, hatókörök |
| Fogalmak, TypeScript CIMD-minta | 02 Azure Content Safety és megvalósítási útmutató | Szolgáltatói biztonsági határ |
| Gyakorlati mintákhoz kapcsolódó fogalmak | 03.01 Első szerver | Eszközök és transzportok |
| Python, TypeScript, C | , Java, Rust | 03.02 Kliens#Felderítés, eszközlista |
| hívás | Python, TypeScript, C/, Java, Rust | 03.03 LLM-kliens#A kliens saját, közvetlen szolgáltatói integrációja |
| Python, TypeScript, C | , Java, Rust | 03.04 VS Code#Host-konfiguráció |
| JSON és futtatható szerverhivatkozások | 03.05 Stdio | Helyi folyamattranszport, stderr-használati szabályok |
| Python, TypeScript, C | 03.06 HTTP-streamelés | Állapot nélküli HTTP, kéréshez kötött előrehaladás# |
| Python, C | , Java, Rust | 03.07 Eszközkészlet#Host |
| modellkísérletek | Python-feladat és host-útmutatás/03.08 Tesztelés | Wire-állítások és szolgáltatói mockok |
| Közös Python-, Node-, C- | , Java- és Rust-tesztcsomagok | 03.09 Üzembe helyezés#Állapot nélküli üzembe helyezés és engedélyezés |
| Fogalmi | 03.10 Haladó | Alacsony szintű eszközök és ellenőrzés |
| Python, TypeScript | 03.11 Egyszerű hitelesítés | Bearer |
| JWT hozzáférési tokenek, hatókörök | Python, TypeScript/03.12 Hostok | Hostspecifikus konfiguráció |
| JSON és útmutatás | 03.13 Inspector | Eszközfelderítés, végrehajtás, hibakeresés |
| Inspector-parancsok | 03.14 Sampling helyettesítő megjegyzése | Közvetlen szolgáltatói és elicitation-hivatkozások; az elavult oktatóanyag a 2. rétegben eltávolítva |
| Csak referencia; nincs futtatható Sampling-bemutató | 03.15 Apps | UI-erőforrás, eszközök, sandboxolt host |
| Csak TypeScript | 03.16 Foundry Toolbox | Külső Toolbox-eszközök |
| Python; felhő szükséges | 03.17 Állapot nélküli core | Felderítés, metaadatok, kifejezett handle-ök, körkörös listener-kiosztás, privát gyorsítótárra vonatkozó tippek |
| Python, TypeScript, C | 03.18 Többkörös adatbevitel | Elicitation, felhasználói döntések, védett állapot, újrapróbálkozási azonosítók, visszajátszási korlátok# |
| Python, TypeScript, C | 03 Számológépek | Eszközmegvalósítások, hibák, modern wire-ellenőrzések# |
| Python, TypeScript, JavaScript, C | , Java, Rust | 04 Gyakorlati megvalósítás; lapozás#Eszközök |
| erőforrások | utasítások, tartalombiztonság, üzembe helyezés, lapozás/Python, TypeScript, JavaScript, C/, Java; lapozás Pythonban | 05.01 Integráció#Szolgáltatói határok |
| Közös Python | 05.02 Multimodális | Típusos kép |
| hang | szöveges tartalom/Közös Python/05.03 OAuth | OAuth által védett, modern MCP |
| Java | Spring AI | 05.04 Kifejezett kontextus/Engedélyezési listán szereplő argumentumok, erőforrás-URI-k, lejáró handle-ök |
| Közös Python | 05.05 Útválasztás | Alkalmazásszintű útválasztás; útmutatás a fejlécekhez |
| Közös Python; nincs futtatható fejlécátjáró | 05.06 Közvetlen generálás | Közvetlen szolgáltatói API, költségkeretek, hibakezelés |
| Közös Python | Közös Python | Közös Python |
| 05.07 Méretezés | Replikák és alkalmazásállapot | Fogalmi áttekintés; nincs futtatható körkörös terheléselosztási példa |
| 05.08 Biztonság | Műveletenkénti jogosultság-ellenőrzés | Python-hivatkozások és útmutatás |
| 05.09 Webes keresés | Szolgáltató által biztosított eszközök | Python |
| 05.10 Valós idejű adatfolyam | Korlátozott előrehaladás/megszakítás | Közös Python; nincs futtatható feliratkozási példa |
| 05.11 Valós idejű keresés | Kontextusérzékeny lekérdezések | Közös Python |
| 05.12 Entra | Identitás és jogosultság | Útmutatás; felhőhatár |
| 05.13 Foundry-ügynökintegráció | MCP-híd és szolgáltató-elkülönítés | Python/jegyzetfüzet |
| 05.14 Kontextustervezés | Kontextuskeretek és visszakeresés | Közös Python |
| 05.15 Egyéni transzport | Folyamaton belüli sor, amely tényleges MCP-üzeneteket továbbít | Python |
| 05.16 Protokollfunkciók | Felderítés, MRTR-kikérés, előrehaladás, gyorsítótár-hint | Közös Python |
| 05.17 Ellenséges ügynökök | Megosztott eszközök, egymással szemben álló következtetési szerepek | Közös Python |
| 05.18 Hosztolt ügynök | Eszköztár-felderítés, jóváhagyások, eszközkeresés | Python, C#; felhő szükséges |
| 06 Közösség | Közreműködés-tervezés és korlátozott CSV-eszközök | Python |
| 07 Korai bevezetés; Microsoft-kiszolgálók | Forgatókönyvek közötti kompromisszumok és hoszt/szolgáltatáshatárok | Python-forgatókönyvek és fogalmi útmutatás |
| 08 Ajánlott gyakorlatok; megbízhatósági mellékkomponensek | Érvényesítés, újrapróbálkozások, idempotencia, megszakítás | Python |
| 09 Esettanulmány-index | Éles környezeti minták és fenntartások | Fogalmi áttekintés |
| 09 Azure DevOps/YouTube | Külső automatizálás és írási műveletek jóváhagyása | Fogalmi áttekintés/külső |
| 09 API Management | API–eszköz átjáró | Külső/felhőre vonatkozó útmutatás |
| 09 Docs MCP, 1–3. forgatókönyv | Visszakeresés, tanulási tervek, szerkesztőintegráció | Python és hosztkonfiguráció |
| 09 Publora | Távoli közzététel és jogosultság-ellenőrzés | Külső szolgáltatásra vonatkozó útmutatás |
| 09 Utazási ügynökök | Ügynökök összehangolása | Külső minta útmutatója |
| 10. labor 1 | Modellek és hosztok | Eszközkészlet konfigurációja |
| 10. labor 2 | Böngészőeszközök és modellkliens | Python |
| 10. labor 3 | Időjárás-kiszolgáló és Inspector | Python |
| 10. labor 4 | Engedélyezett GitHub/VS Code-automatizálás | Python |
| 11.00 Bevezetés | Adatbázis-integráció | Közös Python-alapú kiskereskedelmi megoldás |
| 11.01 Architektúra | Adattár/szolgáltatói határok | Közös Python-alapú kiskereskedelmi megoldás |
| 11.02 Biztonság | Üzletengedélyezés és több-bérlős működés | Közös Python-alapú kiskereskedelmi megoldás |
| 11.03 Beállítás | Függőségek és helyi szolgáltatások | Python, SQL, konténerek |
| 11.04 Adatbázis | Séma, sorszintű biztonság, vektorok | SQL |
| 11.05 MCP-kiszolgáló | Modern életciklus és MRTR | Python |
| 11.06 Eszközök | Korlátozott kiskereskedelmi lekérdezések | Python |
| 11.07 Szemantikus keresés | Beágyazási határ és visszakeresés | Python, PostgreSQL/pgvector |
| 11.08 Tesztelés | Protokoll- és adatbázis-integráció | Python |
| 11.09 VS Code | Helyi hosztkonfiguráció | JSON |
| 11.10 Üzembe helyezés | Védett távoli határ | Útmutatás; a helyi minta stdio-t használ |
| 11.11 Felügyelet | Alkalmazásnaplók és metrikák | Python; a protokollnaplózást át kell állítani |
| 11.12 Ajánlott gyakorlatok | Jogosultság-ellenőrzés, hibakezelés, üzemeltetés | Közös Python-megoldás |
| 12 Eszközök; 12.01 Copilot-alkalmazás | Hosztbeállítás és eszközjóváhagyás | Konfiguráció és útmutatás |

## Hiányelemzés

A P1 a központi kiszolgáló/klienshelyesség és az eltávolított oktatási anyagok pótlása.
A P2 opcionális bővítményekre, mélyebb üzemeltetési ismeretekre és további nyelvek támogatására vonatkozik.
A P3 kiegészítő pedagógiai anyag. A javasolt útvonalak addig nem hivatkozások, amíg létre nem jönnek.
A teljes adattárban végzett forráskód-keresés nem talált kifejezetten futtatható `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, illetve JSON Schema- `2020-12` gyakorlatot.
Az SDK implicit támogatása nem ugyanaz, mint egy olyan lecke, amely gyakoroltatja ezt a funkciót.

| fogalom | jelenleg lefedett? (hol) | hiány | javasolt minta | célmodul | nyelvek | prioritás (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Állapot nélküli kérések és explicit fogantyúk | [03.17](../03-GettingStarted/17-stateless-core/README.md), a 3. rétegben hozzáadva | Három nyelven megoldva; az elosztott perzisztencia kívül esik a hatókörön | Megosztott alkalmazástároló, explicit kosárfogantyú, két figyelő, munkamenet-affinitás nélkül | 03 | Python, TypeScript, C# | P1 |
| Felderítés és verzióválasztás | [03.17](../03-GettingStarted/17-stateless-core/README.md), a 3. rétegben hozzáadva | Három nyelven megoldva; a pontos Python-verziórögzítéseket a CI ellenőrzi | Valódi STDIO-felderítés, nem támogatott nyitóverzió hibái, HTTP-helyreállítás, csak modern SDK-kliens | 03 | Python, TypeScript, C# | P1 |
| MRTR-kikérés | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), a 3. rétegben hozzáadva | Három nyelven megoldva; a pontos Python-verziórögzítéseket a CI ellenőrzi | Nem érzékeny felhasználói adatbevitel, elfogadás/elutasítás/megszakítás, védett állapot, pontos visszhang és új azonosítók | 03 | Python, TypeScript, C# | P1 |
| A gyökérkönyvtárak lecserélése | [03.17](../03-GettingStarted/17-stateless-core/README.md), a 3. rétegben hozzáadva | Három nyelven megoldva | Engedélyezőlistán szereplő dokumentumkulcsok közönséges argumentumként; tetszőleges útvonalak és Roots-képesség nélkül | 03 | Python, TypeScript, C# | P1 |
| A mintavételezés lecserélése | Közvetlen szolgáltatói kliensek a 03.03-ban; generálás a 05.06-ban; [helyettesítési megjegyzés](../03-GettingStarted/14-sampling/README.md) | Újrafelhasználással és új, több nyelvre kiterjedő felhasználói bemenettel megoldva/kontextushivatkozások | Nincs ismétlődő Sampling-payload-minta; az MRTR nem helyezi újra hatályba a Samplinget | 03 és 05 | Meglévő Python-, TypeScript- és C-#kliensek, Java, Rust | P1 |
| Változásfeliratkozások | Prózai leírás a protokoll-/adatfolyam-leckékben | Nincs futtatható, opt-in adatfolyam, nyugtázás, értesítéscímkézés vagy kapcsolatbontás utáni takarítás | `mcp-subscriptions` | 05 | Python, TypeScript, C# a forrás ellenőrzése után | P2 |
| Tasks-bővítmény | Alapfogalmakról és migrációról szóló lecke prózai leírása | Nincs futtatható, tartós feladat/lekérés/frissítés/megszakítási életciklus | `mcp-tasks` kifejezett bővítmény-egyeztetéssel és terminális hibákkal | 05 | Python, TypeScript, C# a forrás ellenőrzése után; a Java 2.2 modern kliensbővítményének hiánya megerősítve | P2 |
| MCP Apps | Futtatható TypeScript-kiszolgáló/hoszt a 03.15-ben | Python/C# egyenértékűség és hosztmátrix | A meglévő leckét bővítsd, ne készíts újabb TypeScript-másolatot | 03.15 | Python, C# csak a bővítmény-SDK API-k ellenőrzése után | P2 |
| Gyorsítótár-hatókör és útválasztási fejlécek | [03.17](../03-GettingStarted/17-stateless-core/README.md) átjáró- és vezetékszintű ellenőrzések | Fejlécek következetessége/a privát, nulla TTL-es hint lefedett; a gyorsítótár-találatok elkülönítése továbbra is halasztva | Nincs gyorsítótár-megvalósítás vagy tesztelt gyorsítótár-újrafelhasználásra vonatkozó állítás | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry és stderr | Stderr-naplózók és felügyeletről szóló prózai leírás | Nincs nyomkövetési kontextus továbbítását bemutató gyakorlat; a kiskereskedelmi megoldás továbbra is elavult protokollnaplókat bocsát ki | `mcp-observability`, explicit `_meta` kontextus és stderr-rögzítés | 05 | Python, TypeScript, C# a forrás ellenőrzése után | P2 |
| Jogosultság-ellenőrzés megerősítése | TypeScript CIMD-minta és kibocsátótesztek | További nyelvi támogatás; nem feltételezhető, hogy a külső hitelesítési szolgáltatást tesztelték | A meglévő hitelesítési leckét bővítsd, ne készíts róla másolatot | 02 | Python, C# az ellenőrzött hitelesítési SDK-támogatás után | P2 |
| Teljes JSON Schema 2020-12 | Szokásos generált sémák | Nincs célzott `$defs`/`$ref`/kompozíciós és nem objektum típusú kimenetet bemutató példa | `mcp-json-schema` csak helyi hivatkozásfeloldással és érvényesítési korlátokkal | 05 | Python, TypeScript, C# a forrás ellenőrzése után | P2 |
| Migráció előtt/után | Védett 01-es, a változásokat bemutató lecke | Nincs futtatható, egymás melletti migrációs diff | A helyettesítő példák igazolása után adj hozzá megjegyzésekkel ellátott diffet a meglévő leckéhez | 01 | Elsőként Python; ne élesszük fel az elavult ajánlásokat | P3 |

## Ellenőrzési terv és bizonyítékok

**Az összeírás befejeződött:** a teljes nyomon követett fájlkészlet vizsgálata, SDK-manifesztumok, angol tématérkép,
a hivatalos specifikációval való összevetés és a kiadási megjegyzések támogatási ellenőrzése.
**Az 1. réteg futtatási bizonyítékai:** rögzítve itt:
[Az 1. réteg eredményei](#layer-1-outcomes-migration-pr). Az 1. réteg által
nem módosított mintákat nem futtattuk újra, a korábbi adattárteszt-állítások pedig nem jelentenek friss
bizonyítékot.

A kezdeti környezetfelderítés csak egy Windows Store-os Python-indítót talált, a PATH-on nem volt
Node/npm/Java/Maven/vagy Rust-parancs, a .NET-indító pedig nem talált telepített
SDK-t. A Python-leltárkészítési kísérlet nem indított el Python-folyamatot, ezért
leállítottuk; az elkészült leltár PowerShellt és/.NET-et használt.
Próbálj eszközöket elkülönítetten telepíteni, miután konkrétan kiderült, hogy hiányoznak; a megosztott gép beállításait ne módosítsd.
Ne fogd a nem elérhető futtatókörnyezetet a homokozóra, és ne címkézd tévesen LEGACY-ként a mintát.
A

minden módosított vagy új mintához rögzítsd a következőket: az SDK pontos/verziója, futtatókörnyezet, build-/és/tesztparancs,
kilépési kód, protokoll-/verzióhibák, kérésmetaadatok, `resultType`gyorsítótár-hintek,
az általa közzétett funkciók, valamint az Inspector 2.17.0 eredménye. Elavultsági figyelmeztetés esetén a teszt legyen sikertelen.
Nyers HTTP esetén ellenőrizd a kötelező fejléceket és a protokoll-munkamenetállapot hiányát.
A szolgáltatói határokat csak a tesztekben mockold; az élő szolgáltatói ellenőrzésekről külön számolj be.
Takaríts el minden, az ellenőrzéshez elindított folyamatot.

Futtass helyi hivatkozáscél- és fragmentumellenőrzést az angol és a fordított anyagokon; különítsd el a már korábban is fennálló fordítási hibákat a regresszióktól.
A fordítási fájlokat nem szabad kézzel javítani. A külső hivatkozások elérhetőségének ellenőrzése külön hálózati
ellenőrzés; a csak szintaxist vizsgáló Markdown-grep nem hivatkozásellenőrző.
Ne állítsd, hogy nincs hibás hivatkozás, amíg bármelyik kategória ellenőrizetlen vagy hibás.
Az 1. réteg eredményei

## migrációs PR (Dátum: 2026-12-04. Ág)

Módosítások `leestott-migrate-samples-mcp-2026-07-28`.

### Útvonal

| Módosítás | Indok | naplók |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` Pythonon keresztül `sales_summary row_count=<n>` stderr `logging` (helyett) A protokoll Logging képessége 2026-07-28-án elavulttá vált; az SDK-segéd a kiindulási futásban `ctx.session.send_log_message` | 4 figyelmeztetést adott `MCPDeprecationWarning` (Hívások) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | a tesztkiszolgáló belépési pontjában `logging.basicConfig(level=logging.INFO)` Tedd megfigyelhetővé az stderr-sort a vezetéktesztben | a fixture rögzíti az stderr-t; |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` ellenőrzi, hogy nincs `test_wire_mrtr_and_stderr_logging` akkor is, ha van `notifications/message` , ellenőrzi az stderr-sort, valamint azt, hogy az újrapróbálkozás nem küld naplóértesítést `io.modelcontextprotocol/logLevel: info`Azt az ellenőrzést váltja fel, amely protokollszintű naplóértesítés érkezését várta | A lecke szövege most már azt írja, hogy az üzemeltetői naplók stderr-re kerülnek, protokollszintű naplóértesítések pedig nem keletkeznek; |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | bemutat egy `08-Testing` pytest-parancsot `-W error` Az angol leckék legyenek összhangban a kóddal | Frissített sorok, valamint egy „2026-12-04-i újraellenőrzés” című alfejezet |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Rögzítsd az eltérést és a bizonyítékokat | azt írja, hogy 2026-07-28 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2025-11-25 volt (Elavult címke; a kód már ezt használta:) | a `serveStdio` segítségével `legacy: "reject"` |
| `changelog.md` | Új, „2026. december 4.” bejegyzés | Az adattár konvenciója a jelentős változásokhoz |

### SDK-verziók frissítése

Nincs. Minden manifeszt már megfelel az AGENTS.md célverzióinek (Python `mcp`
2.3.0, TypeScript 2.4.0 Node adapter 2.1.2-vel, C# 2.4.0 net10.0-n, Java SDK
2.2.0 Spring AI 2.1.0-val, `rmcp` 3.12.1, Inspector 2.17.0). A fenti SDK-táblázat támogatási minimumai külön szerepelnek; semmit sem fokoztunk vissza.
Ellenőrzött belépési pontok

### statikus áttekintés, nincs szükség módosításra (Terület)

| Bizonyíték | Eredmény | TypeScript |
| --- | --- | --- |
| JavaScript-kliensek/rögzítve a 2026-07-28-as verzióra | `versionNegotiation` Modern; nincs módosítás | TypeScript |
| JavaScript stdio-kiszolgálók/Modern; nincs módosítás | `serveStdio(..., { legacy: "reject" })` | TypeScript |
| JavaScript HTTP-kiszolgálók/kérésenkénti transzport | `createMcpHandler` Modern; nincs módosítás | C |
| Minden kliens beállítja a# | értéket; a HTTP-kiszolgálók a `McpClientOptions { ProtocolVersion = "2026-07-28" }`értéket használják `WithHttpTransport(o => o.Stateless = true)` | Modern; nincs módosítás |
| Java | Minden import `io.modelcontextprotocol.modern.*`; a Spring AI-kiszolgálók ezt választják: `MODERN` | Modern; nincs módosítás |
| Rust stdio-kiszolgálók (`01-first-server/solution/rust`, `samples/rust`) | Ezt hívják: `.serve(stdio())` de felülírják a `supported_protocol_versions()` értéket erre: `[V_2026_07_28]` csak. Az rmcp 3.12.1-ben `serve_server_with_ct_inner` válaszol `server/discover`, elfogadja az első, teljes, beágyazott `_meta`kérést, és elutasítja a `initialize` értéket, mert a `negotiate_protocol_version` nem talál kézfogással egyeztetett verziót. A leltár figyelmeztetése a `serve()` kliensoldalra vonatkozik. | A forráskód áttekintése alapján modern; **FUTTATÁSSAL NEM ELLENŐRIZVE** (nem telepítettünk Rust-eszközláncot; egyetlen Rust-fájlt sem módosítottunk) |
| Python `docs_client.py` | Az alapértelmezett érték `PROTOCOL_VERSION` valódi `send_discover`; `--legacy-server` külső végpont explicit megadásával választható; stderr-üzenetet ír ki, és a mellékelt demóhoz elutasítja | Szándékos kompatibilitási beállítás; nincs változás |
| Python `ClientSession(*streams)` alatt `05-AdvancedTopics/samples/queue_transport.py` | A futtatás során `python -W error`: a felderítés a 2026-07-28 dátumot sorolja fel, `tools/list` és `tools/call` sikeres, a kilépési kód 0 | Korszerű; nincs változás |
| Árva `client_example_rust.rs`, lesson-14 mintavételezési mappák | Nem módosultak | Az eltávolítási réteghez tartoznak |

### Ellenőrzési bizonyítékok

A gazdagépen futó környezeteket egy elkülönített munkamenet-mappában telepítettük; egyetlen megosztott
környezet sem változott. Python 3.13.17 (hivatalos NuGet-csomag), Node 26.14.0
(SHA-256-értéke ellenőrizve a hivatalos `SHASUMS256.txt`) és npm 11.21.3 ellenében.

| Ellenőrzés | Parancs (a megadott könyvtárból) | Eredmény |
| --- | --- | --- |
| Labs-alapállapot a javítás előtt | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` alatt `11-MCPServerHandsOnLabs/solution` | 39 sikeres, 1 kihagyva, 4 `MCPDeprecationWarning` innen `server.py:99` |
| A szűrő elkapja a régi kódot | Ugyanaz a parancs a régi `server.py` visszaállításával | 4 sikertelen |
| Labs a javítás után | Ugyanaz a parancs | 39 sikeres, 1 kihagyva, nincs figyelmeztetés (végső futtatás: 2026-12-04 16:42 UTC) |
| Labs telepítése és fordítása (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Nincsenek hibás követelmények; a kilépési kód 0 |
| TypeScript stdio build | `npm ci` majd `npm run build` alatt `03-GettingStarted/05-stdio-server/solution/typescript` | Kilépési kód: 0 |
| TypeScript stdio vezetékes teszt | Nyers JSON-RPC stdio-n keresztül | `server/discover` visszaadja `resultType: "complete"` a `supportedVersions: ["2026-07-28"]`; `tools/list` és `tools/call` sikeres; `ping` és `initialize` -32601-et ad vissza; a stdout tiszta JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` és `tools/call` | Sikeres |
| Queue szállítási minta | `python -W error queue_transport.py` alatt `05-AdvancedTopics/samples` | Kilépési kód: 0 |
| Markdown-lintelés | `markdownlint-cli2` a 7 módosított Markdown-fájlon, az alapállapothoz képest | 351 észlelés előtte és utána; nincsenek új észlelések (mind előzetesen is létezett, főként MD013/MD022/MD032 a régi `changelog.md` bejegyzésekben) |
| Helyi hivatkozások és töredékek | Szkript a 7 módosított Markdown-fájlon | 80 helyi hivatkozás ellenőrizve, 0 hiányzó, 0 hibás töredék |

### NEM ELLENŐRZÖTT elemek és blokkoló tényezők

- **Labs-adatbázistesztek.** Egy teszt kimarad, mert `TEST_DATABASE_URL` nincs beállítva. Élő PostgreSQL/és pgvector nem állt rendelkezésre.
- **Helyi `httpx2` rögzítés.** `requirements-test.txt` a 2.17.0-s verziót rögzíti; az egyetlen elérhető index (egy elavult Microsoft-csomagproxy) legfeljebb a 2.16.2-es verziót kínálja, és `files.pythonhosted.org` erről a gazdagépről meghiúsul a TLS-kézfogás. A helyi labs tesztcsomag 2.16.2-vel futott. Nem használtunk TLS-megkerülő jelzőket és globális telepítéseket. **A koordinátor által jelzett upstream CI-frissítés:** [1. rétegbeli Linux labs feladat](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) a pontos verziót telepítette: `mcp==2.3.0` és `httpx2==2.17.0`; `python -m pytest -q` a következő eredménnyel tért vissza: `39 passed, 1 skipped in 3.00s` helyen `2026-12-04T16:51:34.6614726Z`. Ez megoldja a CI-ben a pontos verzióra rögzített, offline labs-futtatást, de a helyi tükrözési korlátozást nem.
- **Inspector a labs-kiszolgálóhoz.** Ehhez a módosításhoz nem futtattuk újra; a korábban rögzített futtatás itt található: `VALIDATION.md`. A stdio vezetékes tesztje ugyanazt a viselkedést vizsgálja.
- **Inspector webes mód.** Az Inspector 2.17.0 alapértelmezésben a régi protokollkorszakot használja, ezért a modern protokollt használó kiszolgálókhoz intézett alkalmi CLI-hívásokat elutasítja, hacsak nincs átadva a `--protocol-era modern` kapcsoló. A meglévő `npm run inspector` szkripteket és README-ket nem módosítottuk; a felhasználók a felületen választhatják ki a modern korszakot. Csak megfigyelésként rögzítettük.
- **TypeScript stdio-verziórögzítés.** `serveStdio` az első kérés verziójához rögzíti a kapcsolatot. Ha első kérésként érvénytelen `protocolVersion` érkezik, a válasz -32022, viszont az első érvényes kérés után egy másik verziót nem utasít el. Ez megfelel a TypeScript SDK 2.4.0 migrációs megjegyzésének, és nem a mintában lévő hiba.
- **Az 1. rétegben nem futtattuk:** Java-, C-# és Rust-mintákat (nem volt telepítve JDK,/Maven, .NET SDK vagy Rust-eszközkészlet, és ezek közül egyik kódja sem változott), valamint azokat a mintacsomagokat sem, amelyeket az 1. réteg nem érintett. Ne értelmezd ezeket támogatási hiányosságként vagy LEGACY-állapotként.
- **A repository hivatkozásainak alapállapota (a koordinátor jelentése szerint).** 8 375 követett Markdown-fájlt és 36 470 helyi céljelöltet vizsgáltunk meg, és kiszűrtünk 56, kódon belüli hamis pozitív találatot. Hiányzó helyi célok: angol 0, generált fordítások 2 413 (például `translations/ar/01-CoreConcepts/README.md:71` a(z) `./mcp-2026-07-28-release-candidate.md`és `translations/ar/02-Security/README.md:492` a(z) `./mcp-security-best-practices-2025.md`). Ezek már e munka előtt is hiányoztak, és kézzel nem szerkeszthetők. Külső HTTP-hivatkozások (54 630 előfordulás) és 973, töredéket tartalmazó hivatkozás ellenőrzése nem történt meg, ezért nem állítjuk, hogy „nincsenek hibás hivatkozások a repository egészében”.

### Besorolt grep-kivételek

Szándékosan nem készült olyan grep, amelynek eredménye nulla találat. A védett migrációs leckén kívül fennmaradó találatok:
a következők:

- Negatív állítások arról, hogy a `Mcp-Session-Id` hiányzik: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, valamint a Java- és Rust-tesztek.
- `05-AdvancedTopics/tests/test_advanced.py:195`, amelyek azt állítják, hogy a `ping` és a `logging/setLevel` utasításokat elutasítják.
- Korábbi vagy magyarázó `2025-11-25` szöveg itt: `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` és `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- A 14. lecke `sampling_callback` és `03-GettingStarted/tests/python/test_sampling.py` már az 1. rétegben is jelen volt; mindkettőt eltávolítja a 2. réteg.
- Minden `translations/` tartalom újragenerálódik, nem szerkesztjük.

### Az angol fájlok fordítását újra kell generálni

Csak a Markdown van lefordítva. `translations/` nem módosult.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

A nem Markdown típusú módosítások (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) és ez a munkajelentés nem igényel újragenerálást.

## A 2. réteg eredményei (eltávolítási PR)

Dátum: 2026-12-04. Ág `leestott-mcp-invalid-sample-removals`.
Alap: `leestott-migrate-samples-mcp-2026-07-28` állapotban
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Az [eltávolítási napló](#removal-ledger) rögzíti az egyes tényleges törléseket és azok
helyettesítését. Nem történt SDK-verziófrissítés, új tananyag-minta vagy kézi fordításszerkesztés.

### Az eltávolítások ellenőrzési bizonyítékai

Helyi futtatókörnyezet: elkülönített CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, és httpx2 **2.16.2**.
A szolgáltató verziója diagnosztikai helyettesítő, nem a repository
OpenAI 3.61.0-s rögzítése; lásd az alábbi korlátozást. Egyik jegyzékben sem csökkentettük a verziót.
A Node 26.14.0 közvetlenül, gyorsítótárazott Inspector 2.17.0 indítót futtat, amelynek hatóköre
`MCP_CATALOG_PATH` a munkamenet műtermékeire korlátozódik, nem a felhasználó saját könyvtárára.
Az alábbi parancsokat a repository gyökeréből futtattuk, hacsak nincs másképp jelezve.

| Ellenőrzés | Parancs vagy bizonyíték | Eredmény |
| --- | --- | --- |
| Célzott folytatás/hitelesítési regressziók | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 sikeres 4,20 s alatt; nincs figyelmeztetés |
| A megmaradt Module 03 Python tesztcsomag | Ugyanazok a figyelmeztetési jelzők, valamint `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 sikeres 39,72 s alatt; valódi SDK stdio/HTTP, közvetlen szolgáltatói határ szimulálva, nincs figyelmeztetés |
| Tesztgyűjtés, függőségek, szintaxis | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 teszt összegyűjtve; nincsenek hibás követelmények; a kilépési kód 0 |
| Tesztcsomag kiválasztása és jegyzék | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 sikeres; 30 végrehajtható tesztgyökér kiválasztva; nincs visszavont mintagyökér |
| A meglévő, aktuális MRTR-helyettesítő | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Kilépési kód 0; `Protocol: 2026-07-28 complete`, hét eszköz, erőforrás-/prompt eredményei, `beginner brief about weather`, három megfigyelés |
| Inspector, csak tesztelési célú fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ismétlés ezzel: `--method tools/call --tool-name list_records` | Felsorolja a `record` és a `list_records`értékeket; üres listát ad vissza, `isError: false`; a kilépési kód 0 |
| Inspector, a megmaradt MRTR-kiszolgáló | Ugyanaz a `tools/list` parancs ezzel: `05-AdvancedTopics/samples/advanced_server.py` | Hét aktuális eszköz; a kilépési kód 0. Az interaktív adatbekérést az SDK-kliens tesztjei vizsgálták,/nem ez a CLI-hívás |
| Minden angol helyi hivatkozás és horgony | Csak olvasható `md_link_audit.py --english` az 1. rétegbeli munkamenetből, JSON-jelentéssel ebben a munkamenetben | 177 angol Markdown-fájl, 1 696 helyi hivatkozás, 0 hiányzó cél, 0 hibás töredék; 1 061 külső hivatkozás nem lett lekérve |
| A teljes repository helyi céljai | A koordinátor kódon belüli/hivatkozású PowerShell-ellenőrzése, a törlések előkészítése után | 8 372 Markdown-fájl, 36 370 helyi céljelölt, angol hiányzó: 0; generált fordítások hiányzó céljai: 2 468 |
| Védett fájlok és törlések | `git diff --cached --exit-code` a fordítások, a lefordított képek, a „mi változott” lecke és mindkét Module 05-helyettesítő lecke esetén; a fájlrendszer ellenőrzi az összes törölt útvonal meglétét | A védett tartalom változatlan; a törölt célok hiányoznak |

A lefedettség megmaradt: közbenső `input_required` és befejezett eredmények, felderítés,
gyorsítótárra vonatkozó tippek, nem támogatott verzióval kapcsolatos hibák, hiányzó adatbekérési képesség,
manipulált/lejárt állapot, módosított argumentumok, rossz eszközön történő újrafelhasználás, hitelesített
tárgykötés, elfogadott/elutasított/megszakított bemenet és azonos újrajátszás.
A nyers hitelesítési újrapróbálkozások most új JSON-RPC-azonosítókat használnak. A meglévő negatív
vezetékes ellenőrzések az eltávolított fejlécekre/és metódusokra változatlanul megmaradtak.

### Az eltávolítás fennmaradó korlátai

- **A Markdown-lintelés nem tiszta.** Az alapértelmezett `markdownlint-cli2` a tíz
  módosított Markdown-fájlon 757 észlelést jelent a 1. rétegbeli alapállapot 747 észleléséhez képest.
  Csak az MD013 (a 80 oszlopos sorhosszra vonatkozó szabály) jelenik meg új sorokon, főként
  az előírt leltári/bizonyítéktáblázatokban; nincs új, nem sorhosszra vonatkozó szabálysértés.
  A repository ésszerű sorkorlátokat kér, nem szigorú határt. A meglévő
  formázást nem írtuk át az eltávolítási réteg részeként.
- **A helyi függőségek pontos készlete: NEM ELLENŐRZÖTT.** A beállított csomagproxy
  csak a 3.60.0-s verzióig kínál OpenAI-t, ezért a változatlan
  `openai==3.61.0` követelmény telepítése meghiúsul. A közvetlen PyPI-kapcsolatnál meghiúsul a TLS-kézfogás a következőhöz:
  `files.pythonhosted.org`. A 47 tesztből álló futtatás diagnosztikai célból az OpenAI 3.60.0-s verzióját használja;
  nem igazolja a szolgáltató pontos verzióra rögzített változatát. Nem használtunk nem biztonságos TLS-felülbírálást,
  nem módosítottuk a megosztott gép beállításait vagy a repository verziórögzítését.
- **A generált fordításokat újra kell generálni.** A 2 468 hiányzó helyi
  cél az alapállapotban szereplő 2 413 célból és **55 új, elavult hivatkozásból**:
  `translations/<language>/03-GettingStarted/02-client/README.md` még mindig ide mutat:
  a(z) `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Az angol kliensforrás most a futtatható megoldásra mutat. Generáld újra
  mind az 55 megfelelő fájlt a kézi szerkesztés vagy egy hamis kódhelyettesítő megtartása helyett.
- **A hivatkozások hatóköre.** A teljes repositoryra kiterjedő regexes audit nem kéri le az 54 491
  külső hivatkozásjelöltet, és nem ellenőrzi a 981, töredéket tartalmazó jelöltet sem.
  A külön angol audit a helyi Markdown-töredékeket ellenőrzi, nem az összes
  lefordított horgonyt vagy a teljesen renderelt webhelyet. A jelöltek száma eltér
  az eredeti auditétól, mert a kódon belüli hamis pozitív találatokat korábban kiszűrjük.
  Ez nulla hibás angol helyi hivatkozást jelent, nem nulla hibás hivatkozást a repository egészében.
- **A változatlan minták futtatókörnyezetei.** A Rust-, Java- és C-mintákat# nem futtattuk helyben;
  a megfelelő SDK-k nincsenek telepítve, és a forrásuk sem változott.
  Az élő szolgáltatói hívások és a felhőbeli hitelesítés továbbra is **NEM ELLENŐRZÖTT** hitelesítő adatok
  nélkül. Az új fixture csak tesztelési célú, nem telepíthető új lecke.
- **A szó szerinti nulla találatot a grepben szándékosan nem állítjuk.** Eltávolított funkciókra utaló szavak
  negatív tesztekben, korábbi feljegyzésekben, az elavulást magyarázó szövegekben,
  a védett, „mi változott” leckében, változatlan fordításokban és az Apps
  eszköz nevében is előfordulnak. A 14. leckéhez tartozó aktív Sampling-megvalósításokat töröltük; a neveket
  nem rejtettük el azért, hogy mesterségesen nulla találatot kapjunk.

### A 2. réteg újragenerálandó angol forrásai

Generáld újra ezeket a módosított angol forrásokat az alább felsorolt
generált nyelveken; ne szerkeszd kézzel a lefordított fájlokat:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Az elavult, generált megfelelőket egyeztesd vagy távolítsd el ezekhez a törölt forrásokhoz
a fordítási munkafolyamaton keresztül:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Ezt a munkajelentést és a nem Markdown formátumú tesztfixture/konfigurációs/fájljait nem
kell újrafordítani. A meglévő, generált hivatkozások a munkafolyamat futtatásáig elavultak maradhatnak;
ebben a PR-ben nem tüntetjük fel őket úgy, mintha már ki lennének javítva.

### Fordítási tisztítási kérelem: blokkolva

Egy utólagos kérés az elavult fordítások törlését kérte. A nyomon követett elérési utak ellenőrzése
azt találta, hogy **165 valóban árva, lefordított fájl van**: a három törölt angol
README-útvonalnak mind az 55 generált nyelven van megfelelője.
Az 55 lefordított, 14. leckéhez tartozó gyökér-README-nek továbbra is van angol forrása, (most
a helyettesítő megjegyzés,)ahogy az 55 kliensleckének is, amelyek elavult Rust
hivatkozásokat tartalmaznak. Ezt a 110 fájlt újra kell generálni, nem teljes egészében törölni.

A dokumentált Co-op Translator-munkafolyamat nincs jelen ezen az ágon:
`.github/workflows/` csak ezt tartalmazza: `samples-ci.yml`. A tároló aktuális
munkafolyamat-listáján sincs fordítási/tisztítási munkafolyamat. Következésképpen
az automatikus tisztítást nem lehetett futtatni. Nem szerkesztettünk kézzel generált fájlokat, és
nem használtunk kerülő megoldásként törlőszkriptet. A tároló karbantartóinak vissza kell állítaniuk
a jóváhagyott fordítási folyamatot, hogy egyeztessék a 165 árva fájlt, és
újragenerálják az érintett forrásokat; ez a PR nem állítja, hogy ez megtörtént.

## A 3. réteg eredményei (funkciót hozzáadó PR)

Dátum: 2026-12-04. Az új minták a tárolóban meglévő célverziókat használják,
nem pedig az első támogatott verziókra váltanak vissza. Generált fordításokat nem szerkesztettünk.

### Állapot nélküli alapminta

Hozzáadva [03.17](../03-GettingStarted/17-stateless-core/README.md) Python-,
TypeScript- és C-# szerverekkel és SDK-kliensekkel. Két egymástól független HTTP-figyelő
osztozik egy korlátozott méretű, folyamaton belüli tárolón; egy harmadik figyelő körkörösen továbbítja a kéréseket.
Ez a figyelők közötti handle-eket bizonyítja, nem pedig a külön folyamatok közötti tartós tárolást.
Minden figyelő csak loopback címen érhető el. A nyilvános oktatási hitelesítő adatok nem valódi
hitelesítést jelentenek, és a `clientInfo` soha nem adja meg a tulajdonost.

| Megvalósítás | Új verziók | Fordítási/és futtatási bizonyítékok | Inspector 2.17.0, modern STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Öt teszt sikeres volt Python 3.13.17-tel; a `-W error`helyi httpx2 2.16.2 volt, ezért a pontos verziójú httpx2-vel végzett HTTP-ellenőrzés **NINCS ELLENŐRIZVE** | `tools/list` és `tools/call create_basket` ugyanabban a diagnosztikai környezetben sikeres volt |
| TypeScript | moduláris kliens/szerver/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; öt teszt sikeres volt Node 26.14.0-val | `tools/list` és `tools/call create_basket` sikeres volt |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 build: nulla figyelmeztetés/hiba; öt teszt sikeres volt | `tools/list` és `tools/call create_basket` sikeres volt |

A parancsok az egyes nyelvek README-fájljában találhatók. A közös, szabványos könyvtárakat használó tesztillesztő
valódi SDK-megvalósításokat futtat, és rögzíti a tényleges SDK-kliens HTTP-
forgalmat. Ellenőrzi a felderítést, a metaadatokat minden kérésben, az egyező útválasztási
fejléceket, `complete`a privát/nulla TTL-es eszközlista-tippeket, a stabil eszközsorrendet,
a nem támogatott verziót (`-32022`), a hiányzó metaadatokat (`-32602`), az elnevezett fejléc
eltérését (`-32020`), a replikák közötti folytatást, a nem tulajdonos hozzáférésének megtagadását, a nem engedélyezett
dokumentumkulcsokat, az idempotens hozzáadásokat és a helyi HTTP-határ elutasítását.
A friss STDIO-folyamatok külön ellenőrzik a megnyitási verzió elutasítását.

Az átnézés során egy TypeScript-átjáróhibát találtunk, amelyet a tesztrögzítő fejlécnormalizálása elfedett.
A közvetlen, darabolt kérések az javítás előtt HTTP 500-as hibát okoztak.
Az átjáró most eltávolítja a beérkező `Transfer-Encoding` fejlécet
valamint a `Content-Length` fejlécet is, mielőtt továbbítja a pufferelt törzset a `fetch`.
megosztott, replikák közötti teszt valódi, darabolt létrehozási és folytatási kéréseket küld
mindhárom átjárón keresztül, közvetlenül, a rögzítő nélkül.

A pontos verzióra történő Python-visszaállítás meghiúsult a beállított proxyn keresztül, mert az a
httpx2 2.16.2-es verziónál megáll. A PyPI felé tett biztonságos újrapróbálkozás megtalálta a 2.17.0-s verziót, de a files.pythonhosted.org felé irányuló TLS
kézfogás meghiúsult. A verziókat nem csökkentettük, és a TLS-ellenőrzést
nem kapcsoltuk ki. A pontos verziót használó CI később sikeres volt, ahogy alább rögzítettük. A C Inspector# leállítási naplói
tartalmazzák az automatikus feliratkozás megszakítását; a parancsok nullás kilépési kóddal fejeződnek be.
Ez nem elavulásra vonatkozó figyelmeztetés és nem egy tesztelt feliratkozási lecke.

### Több oda-vissza kört bemutató minta

Hozzáadva [03.18](../03-GettingStarted/18-multi-round-trip/README.md) ugyanabban a három
nyelvben, ugyanazokkal az SDK-/és futtatókörnyezet-verziókkal. A csak olvasható `preview_note` eszköz
nem érzékeny stílusválasztást kér. A Python-/és TypeScript-kliensek kifejezett újrapróbálkozásokat mutatnak be; a
C# az SDK bemenetkezelőjét használja. Minden kliens megvárja a döntést.

| Megvalósítás | Állapotvédelem és képességkezelés | Fordítási/és futtatási bizonyítékok | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, véletlenszerű kulcs, hívóhoz/kötött kérés, tízperces TTL; kifejezett űrlapképesség-ellenőrzés | Öt teszt sikeres volt ezzel: `-W error`; a helyi httpx2 2.16.2 miatt a pontos 2.17.0-s verzió ellenőrzése **NINCS ELLENŐRIZVE** | Modern STDIO-felderítés és `tools/list` sikeres volt |
| TypeScript | SDK-aláírású kódoló, véletlenszerű kulcs, hívóhoz/kötött metódus, ellenőrzött eszköz/témakör, TTL; az SDK minden új bemeneti kérésnél ellenőrzi a képességeket | A build sikeres volt; öt teszt sikeres volt | Modern STDIO-felderítés és `tools/list` sikeres volt |
| C# | Ideiglenes, időkorlátos adatvédelem, hívóhoz/kötött metódus-/és eszköz-/témakör-kötés; kifejezett képességkivétel | Build: nulla figyelmeztetés/hiba; öt teszt sikeres volt | Modern STDIO-felderítés és `tools/list` sikeres volt |

A lefedettség része a nyers `input_required` és a `complete` eredmények kezelése, a hiányzó/csak URL-t megadó
űrlapképesség, az újrakérdezéskor végzett képesség-ellenőrzések, az elfogadás,/az elutasítás,/a megszakítás, az érvénytelen
stílus, a hiányzó válasz, a módosított állapot, a lejárat, az eltérő hívó/témakör, valamint
az írásvédett előnézet biztonságos újrajátszása. A tényleges SDK-klienseket STDIO-n és HTTP-n keresztül is teszteljük, beleértve az elutasítást,
a megszakítást/és a fel nem ismert bemenetet. A rögzített HTTP-/forgalom bizonyítja, hogy az újrapróbálkozások azonosítói újak, az állapot pontosan visszaküldődik, az argumentumok változatlanok maradnak,
és az űrlapképességek, a metaadatok, valamint az útválasztási fejlécek is szerepelnek.
`inputResponses`Az Inspector-futtatások csak a felderítést igazolják,
nem **az interaktív folyamat befejezését.** A Python- és a C-

implementáció minden eszközhívásnál elutasítja a hiányzó űrlapképességet. A TypeScript# egy új bemeneti kérést ellenőriz; egy meglévő válasz utáni teljes eredményhez
nem szükséges újabb képesség-ellenőrzés. Egyik nyelv sem kezeli az állapot sértetlenségét
egyszer használhatósági kényszerként. A TypeScript-tokenek alá vannak írva, nem titkosítottak. Minden kulcs
folyamaton belüli; nem állítjuk, hogy teszteltünk éles identitást, tartós nonce-tárolót, elosztott
kulcsszolgáltatást vagy külső szolgáltatót.
Fennmaradó hiányosságok és az ellenőrzés határai

### A P1 megvalósítás és az elsődleges nyelvek közötti paritás megvan. A Python-függőségek pontos

- verziójú futtatását helyi környezeti akadály gátolja, nem SDK-hiányosság;
  mindkét új Python-minta pontos verziókat használó Linux CI-je később sikeres volt.
  A 2. réteg Linux CI-je külön telepítette az mcp 2.3.0-t, és 47 közös tesztet futtatott sikeresen
  a 47383895934 számú futtatásban
  ([ami nem bizonyíték ezekre az új mintákra vagy a httpx2 2.17.0-ra.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  A P2-höz tartozó feliratkozások, a Tasks, az OpenTelemetry továbbítása, a fejlett JSON Schema-
- gyakorlatok, a gyorsítótár-találatok elkülönítése és további Apps-
  hitelesítési nyelvi paritás/elhalasztva. A meglévő TypeScript Apps-
  CIMD-példákat nem duplikáltuk./A Java 2.2 modernkliens-bővítményének korlátozása továbbra is a külön megállapított
  kiadási megjegyzésben szereplő hiányosság; nem következtettünk új, nem támogatott SDK-kra vonatkozó állításokra.
  Mindkét mintacsalád regisztrálva van a meglévő minta-CI-mechanizmusban. A közös
- illesztő módosításai mind a hat mintát kiválasztják; a leckespecifikus tesztek a
  megfelelő, három nyelven elkészített változatokat választják ki. A kiválasztócsomag 53 tesztje sikeres.
  Mind a nyolc új README megfelel a markdownlint-cli2 0.24.2 ellenőrzésének MD013 kikapcsolásával,
- mivel a tároló nem ír elő szigorú sorkorlátot. A függőségek
  dokumentációja ki van zárva.
  `node_modules` Az angol helyi célpontokat és címsorrészleteket a külső URL-ektől és a generált fordításoktól külön ellenőrizzük. Az előkészített források auditja
- 185 angol fájlt és 1748 helyi hivatkozást ellenőrzött: nem volt hiányzó célpont vagy hibás
  részlet; 1087 külső hivatkozást nem töltöttünk le. A külső HTTP-elérhetőség és a
  generált fordítások javítása itt továbbra is
  NINCS ELLENŐRIZVE
  ; a 2. réteg tisztítási **akadálya továbbra is fennáll. Nem állítjuk, hogy a tároló egészében nulla hibás hivatkozás van.** Az ismételt, nyomon követett fájlokra kiterjedő mintavizsgálat továbbra is talál korábbi magyarázatokat,
  negatív teszteket, meglévő kompatibilitási tartalmakat és generált fordításokat.
- Az új szerverek nem valósítják meg az eltávolított műveleteket; a közös illesztőben szereplő
  hiányra vonatkozó állítások szándékosak. A történeti leltárt nem töröljük azért, hogy
  szó szerinti nulla találatot állíthassunk elő.
  Biztonsági utókövetés
  A nyitott ügyek áttekintése nem talált olyan szokásos nyitott ügyet, amely biztonsági hibáról számolna be.

### A 1599-es Dependabot-riasztás

és az 1601-es a Python
modellkliens- és korlátozott hatókörű hitelesítési megoldásaiban azonosít/problémát. Egy külön commit mindkettőt 1.2.2-re rögzíti, `python-dotenv==1.2.1` ami az első javított kiadás a következőhöz:
GHSA-mf9w-mj56-hr94
CVE-2026-28684
[A hat célzott modellkliens- / hitelesítési teszt sikeres volt úgy, hogy a figyelmeztetéseket hibaként kezeltük.](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Ezek a minták dotenv-fájlokat töltenek be; nem találtuk nyomát annak, hogy használnák a biztonsági közleményben érintett átíró API-kat,/ezért nem állítjuk, hogy a minták kihasználhatók.
Az élő GitHub-ellenőrzések szerint a 1599-es
és az 1601-es riasztás a javítás alapértelmezett

ágra kerüléséig és az újraellenőrzésig nyitva marad. Az 1602-es/és az 1603-as riasztás most már javított, miután a 14. lecke
eltávolítása bekerült a main ágba; az 1310-es már korábban javítva lett. Riasztásokat nem zártunk le kézzel./A végső npm-visszaállítás két tranzitív
biztonsági problémát is feltárt

mindkét új TypeScript-zárolási fájlban: egy kritikus `cross-spawn` GHSA-ghv9-86vm-4v8m
és egy magas súlyosságú
[GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
Mindkettő a feloldott 7.0.6-os verziót érinti, és a 7.1.0 javítja. A mintakliensek [rögzített végrehajtható fájlokat indítanak, nem fogadnak el tetszőleges parancsokat;](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
a függőséggel kapcsolatos megállapítás nem jelenti azt, hogy a minták kihasználhatóságát bizonyítottuk.
A beállított npm-tükörön nincs meg a 7.1.0-s verzió, a közvetlen npm-regiszterrel végzett TLS-kézfogás pedig meghiúsult.
A 3.05-ös leckében meglévő konvenciót követve mindkét új jegyzék most a

változatlan commiton lévő, upstream 7.1.0-s kiadási archívumra mutat felülírásként:
. A címkézett kiadást
`cross-spawn` a GitHubon keresztül ellenőriztük; a címke aláírását nem ellenőriztük GPG-vel. Az npm hozta létre a zárolási bejegyzéseket és
`515dc55a97592a3d96745b8ed47d084baff00f1f`a SHA-512 integritási értékeket, az archívumot pedig a
ellenőrizte.
mintánként csak a 7.1.0-s verziót jelenti. Mindkét build és mind a tíz TypeScript-teszt `npm ci` ismét sikeres volt. Az MCP SDK-verziók változatlanok. `npm ls cross-spawn`
Egy későbbi
próbálkozás HTTP 429-es hibával meghiúsult a beállított auditproxyn.

A második minta duplikált auditját a sebességkorlátozás után nem próbáltuk meg. `npm audit --json` Ezért egy friss, teljes npm audit eredménye
NINCS ELLENŐRIZVE
; ez nem jelenti azt, hogy nulla sebezhetőség van. A két konkrét tanácsadási verziótartományt és a javított upstream verziót **a GitHub segítségével egymástól függetlenül ellenőriztük.**, A funkciót hozzáadó PR megnyitása utáni CI-bizonyítékok
A 47389520063 számú futtatás
sikeresen befejeződött a

### revizión, a külön cross-spawn utókövetés előtt. Mind a hat új mintafeladat sikeres volt.

[A Python állapot nélküli feladat](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
telepítette `271314b463f09e460101b68ab10130c1373491f5`,
a függőségeket, és
5 tesztet futtatott sikeresen 5,978 másodperc alatt; az MRTR-feladat `145239511138` ugyanazt a pontos verziót telepítette, és `httpx2==2.17.0` öt tesztet futtatott sikeresen 9,536 másodperc alatt. Ez megoldja a változatlan Python-források pontos verziójú futtatását,
anélkül, hogy elhallgatná a helyi tükör korlátját. `145239511018` A közös Python-feladat
telepítette a dotenv 1.2.2-t, és 47 tesztet futtatott sikeresen.
A későbbi, kizárólag a függőségeket érintő TypeScript-módosításokat helyben újraépítettük és újrateszteltük;
ez a korábbi CI-futtatás nem bizonyíték a végleges zárolási fájlokra. `145239515462` A 3. réteg újragenerálandó angol forrásai
A 3. réteg újragenerálandó angol forrásai
A 3. réteg újragenerálandó angol forrásai

### A 3. réteg újragenerálandó angol forrásai

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

A munkajelentést és a kódot/a konfigurációs/és a tesztfájlokat nem kell lefordítani.
Az eltávolítási réteg már összeolvadt a 1353-as PR révén; a funkciót érintő PR a main ágra irányul
újraalapozás és a törlések újbóli bevonása nélkül.

## A PR-ek szétválasztása és a fordítások újragenerálása

1. `chore(samples): migrate to MCP spec 2026-07-28`: ez a leltár, a fennmaradó
   migrációk, a függő tesztek/és dokumentáció, valamint a tényleges ellenőrzési bizonyítékok.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: a jóváhagyott hatókörű
   eltávolítások, helyettesítési megjegyzések, hivatkozások és tesztcsomag-regisztrációk; sorold fel az indokokat.
3. `feat(samples): add MCP 2026-07-28 samples`: először P1-es minták, mintánként egy
   új minta, futtatható nyelvi paritás, majd P2 csak ott, ahol támogatott és ellenőrzött.

Minden PR-nek tartalmaznia kell a vonatkozó táblázatokat, a tényleges verzióváltozásokat (beleértve
a „nincs” értéket is, ha a rögzített verziók már egyeznek), a végrehajtás bizonyítékait, a megoldatlan hiányosságokat, valamint a
fordítások újragenerálását igénylő pontos angol fájlokat.
A későbbi PR-ek az előző rétegtől függenek; ne olvaszd be az új tartalmat, mielőtt az
eltávolítási réteget át nem nézték. Egyetlen PR-t se vonj össze automatikusan.

Az 1. réteg tényleges angol forrásainak listája itt található:
[Az 1. réteg eredményei](#english-files-needing-translation-regeneration); a 2. réteg
listája itt található: [A 2. réteg eredményei](#english-sources-for-layer-2-regeneration).
A 3. rétegnek hozzá kell adnia a saját `git diff --name-only` listáját. A hozzá tartozó generált
nyelvek: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Az újragenerálásra az ezt a pillanatképet megelőző angol nyelvű migrációk esetében is szükség lehet:
2,896 egyező fordítás még mindig protokollterminológiát tartalmaz. Ez a szám
leltárjelzés, nem bizonyíték arra, hogy ezek a fordítások mind hibásak.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->