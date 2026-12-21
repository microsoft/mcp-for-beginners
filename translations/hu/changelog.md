# Változásnapló: MCP kezdőknek tananyag

Ez a dokumentum a Model Context Protocol (MCP) kezdőknek szóló tananyagának minden jelentős változását rögzíti. A változások fordított időrendben szerepelnek (a legújabbak elöl).

## 2026. december 10.

### Eszközök, modellpéldák és függőségek frissítése

- Bekerült egy választható [helyi kódkeresési gyakorlat](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  egy ideiglenes tárhely, valamint egy Python stdio-kliens és -kiszolgáló használatával. A gyakorlat
  ismerteti a folyamatok jogosultságait, a helyi gyorsítótárakat és a modell számára hozzáférhetővé tett adatokat.
- Az aktuális Inspector-útmutató és a futtatható parancsok a javított
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  verzióra frissültek. A korábbi 2.17.0 kiadást érinti egy
  [upstream biztonsági figyelmeztetés](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  A korábbi ellenőrzési feljegyzések megtartják a bennük tesztelt verziókat.
- Az elavult modelleket használó példák a Foundry Toolbox konfigurációjában
  és a [közvetlen generálásról szóló leckében](./05-AdvancedTopics/mcp-sampling/README.md)
  erre lettek cserélve: `gpt-5.6-sol`. A generálási példa a Responses API következtetési
  ráfordítását használja a temperature helyett, és ismerteti a kimeneti tokenek korlátait.
- Az érintett példákban frissültek az OpenAI, httpx2 és Azure Identity függőségek.
  A 10. modul most ellenőrzi a zárolófájlok konzisztenciáját, és a CI-ben validálja a rögzített `uv` és a
  hash-ellenőrzött `pip` telepítéseket.
- A 11. modul `httpx2` függősége erre a verzióra lett rögzítve: `2.17.1`, amely kompatibilis a dokumentált
  Python 3.13 futtatókörnyezetével, és bekerült a `aiohttp`is, amelyet az aszinkron Azure Identity igényel.
- Javítva lettek a [C# kliensről szóló lecke](./03-GettingStarted/02-client/README.md)
  hivatalos prompt- és erőforráspéldákra mutató hivatkozásai.

## 2026. december 5.

### A nyilvános használatra való felkészültség során feltárt problémák kezelése

- A megváltoztathatatlan `cross-spawn` felülbírálás az upstream 7.1.1 kiadás
  commitjára frissült, és az érintett npm zárolófájlok is frissültek a következő miatt:
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Ez felváltja az újonnan közzétett figyelmeztetésre adott korábbi 7.1.0-s kockázatcsökkentést;
  a dátummal ellátott migrációs feljegyzés változatlan marad.
- A nem jóváhagyott baggage tulajdonságok el lesznek távolítva a szolgáltatói kérések továbbítása előtt,
  és mindkét helyi tokenvégpont elutasítja a többféle klienshitelesítési módszer egyidejű használatát.
  A javításokat Python és TypeScript regressziós tesztek fedik le.
- Frissült a Microsoft biztonsági hibabejelentési sablonja, és a helyi
  környezetváltozatok, a beágyazott buildkimenetek és a pytest gyorsítótárai figyelmen kívül lesznek hagyva,
  a környezeti sablonok megtartása mellett.
- Három generált MCP Apps fájl kikerült a verziókezelésből. A példa
  utasításai szerint a felhasználói felület csomagját most indítás előtt kell lefordítani; a tiszta build és
  az SDK-t használó erőforrásteszt újragenerálja a szükséges kimenetet.
- Javítva lettek az aktuális megfelelőségi összefoglalók, a README példa-CI-re vonatkozó
  bizonyítéka a main ág legutóbbi 37/37-es futására frissült, és két hibás Watch
  és Star jelvényhivatkozás cserélve lett. A korábbi, dátummal ellátott auditeredmények változatlanok maradnak.

### A kliens/kiszolgáló megfelelőségi kapu teljessé tétele

- Bekerült egy kizárólag loopbacket használó Python SDK-meghajtó mind a 32 kötelező upstream kliensforgatókönyvhöz,
  hiba-alapállapot nélkül, a forgatókönyvenkénti hálózati feljegyzések megtartásával.
- Bekerült egy negatív tesztkliens, amelynek pontosan a hiányzó metaadat ellenőrzésén kell elbuknia.
  A futtató tesztjei elutasítják a hiányzó bizonyítékokat, a váratlan sikereket és a nem kapcsolódó hibákat.
- Javítva lett a kanonikus Python-átjáró, amely pufferelte a feliratkozási válaszokat, és bekerültek
  a replikaazonossági metaadatok. Négy ellenőrzés most már sikeres, így az alapállapot
  34-ről 30-ra csökkent; a fennmaradó hiányosságok egyértelműen szerepelnek, ez nem jelent teljes megfelelőséget.
- Az ezt követő loopback Origin-javítás 29 ellenőrzésre csökkenti ezt az alapállapotot,
  mindegyik címkéje `not implemented in lesson scope`. A különálló referencia
  tesztkörnyezet alapállapot nélkül teljesíti mind a 37/37 kötelező kiszolgálói forgatókönyvet; az
  eredménye nem tanúsítja a kosárleckéhez tartozó példát.
- Frissült a [kapu dokumentációja](./.github/conformance/README.md), a tesztelési
  lecke, a képességmátrix és a megvalósítási jelentés. Ez felváltja a
  korábbi, csak a kiszolgálóra vonatkozó kapuállítást; a korábbi eredmények a Git-előzményekben maradnak.

### Dátummal ellátott távoli interoperabilitási bizonyítékok megőrzése

- Bekerültek a [Microsoft Learn hálózati megfigyelései](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  egy elutasított júliusi felderítési próba és egy különálló, kifejezetten régi típusú kapcsolat,
  amely a 2025-06-18 verziót egyeztette, és listázta az eszközöket. Eszközhívás vagy hitelesítő adat nem szerepelt.
- Bekerült egy külön engedélyezhető megfigyelő és öt offline teszt, amelyek elutasítják a csendes verzió-visszalépést,
  elkülönítik az engedélyezési hibákat, és megakadályozzák, hogy egy régi katalógust
  júliusi bizonyítékként tüntessenek fel. A példa CI-je rögzített adatok változásakor is újrafuttatja őket.
- Frissült a képességmátrix és a megvalósítási jelentés, miközben megmaradtak a
  Foundry hosztolt végpontjára vonatkozó fenntartások és a december 3-i megfigyelés.

## 2026. december 4.

### Az üzemeltetési hiányosságok megszüntetése a döntési összefoglalóban

- Gyakorlati feladatok kerültek be, mindegyik helyi tesztkörnyezettel és negatív tesztekkel:
  - [Tartós feladatok](./05-AdvancedTopics/mcp-tasks/README.md): külön engedélyezhető,
    tartósan tárolt kezelők, `tasks/update` bemenet, megszakítási szándék és egy
    másik hívó elutasítása.
  - [Átjárószabályzat](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    útválasztás és `Mcp-Param-*` fejlécek ellenőrzése a törzs alapján, emelt hatókör kérése
    és W3C nyomkövetési kontextus.
  - [Vállalati hitelesítési választható feladat](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    felhasználói delegálás, kliens-hitelesítő adatok és az EMA ID-JAG csere,
    három különböző célközönséggel.
  - [A felderítés nem jelent bizalmat](./06-CommunityContributions/discover-vs-trust/README.md):
    helyi `server.json` validálás, a Beta bővítmények szakasz szerinti címkézése és egy
    választható Skills-feladat, amely egy megbízható készséget hasonlít össze annak módosított változatával.
  - [Novemberi partner migrálása](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    régi és új nyomvonalak, hiba csendes verzió-visszalépéskor, valamint migrációs kártya
    nyelvenként. A Python, TypeScript, C#, Rust és Java megoldások
    saját SDK-jukkal ugyanazokat a rögzített partnereket használják, és mindegyik bizonyítja, hogy jogosultsági
    hiba esetén soha nem a régebbi verziót választja.
  - [Két valódi replika](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    és [eszköztervezés](./08-BestPractices/tool-design/README.md).
- A meglévő leckék bővültek:
  - A 3.18 URL-módú hozzájárulási folyamattal bővült.
  - A 3.19 alkalmazásszintű deduplikációval és hálózati forgalmat rögzítő eszközzel bővült.
  - Az 5.4 most a kifejezett argumentumokkal, az erőforrás-URI-kkal és az engedélyezéssel kezdődik.
  - Az 5.6 új címe: „Modell közvetlen meghívása”.
  - A 3.2 és 3.13 életciklusra vonatkozó mondatai már nem állítják, hogy létezik univerzális első
    kérés.
- A hontalan alapműködésről szóló lecke Java és Rust, a több kérés-válasz fordulóból álló
  lecke pedig Java változatot kapott. A példa CI-jében immár mind az öt nyelv ugyanazt a közös hálózati átiratot
  játssza vissza.
- Kiderült, hogy a TypeScript SDK 2.4.0 `serveStdio` eleme nem ellenőrzi tovább a protokoll
  verzióját az első modern kérés után. A TypeScript hontalan alapműködési példa
  kérésenkénti, címkézett ellenőrzéssel bővült, amely ezt adja vissza: `-32022`, és a
  [TypeScript migrációs kártya](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  elmagyarázza, miért.
- A C# példák és tesztek frissültek a `ModelContextProtocol` 2.4.0 verzióról a 2.4.1 verzióra.
- Bekerült egy upstream megfelelőségi munkafolyamat, amely ehhez van rögzítve:
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. A 3.17-es lecke
  kiszolgálóját az ismert hibák rögzített alapállapotához viszonyítva futtatja, megköveteli, hogy egy tesztkiszolgáló
  minden kötelező forgatókönyvet teljesítsen, és hogy egy szándékosan hibás
  kiszolgáló elbukjon a verzióellenőrzéseken.
- Frissült: `AGENTS.md`: a 00–12 hatókör, a dátummal ellátott SDK-mátrix, valamint az
  Inspector, a csomag-visszaállítás és a megfelelőségi eredmények közötti különbség.
- TypeScript-változatot kapott a
  [gyorsítótárazási gyakorlat](./04-PracticalImplementation/caching/typescript/README.md),
  az [átjárószabályzati gyakorlat](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  és a
  [vállalati hitelesítési választható feladat](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  alapvető szerződése. Mindegyik fut a példa CI-jében.
- Rögzített nyomvonalak kerültek a [valós idejű streameléshez](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  és a [megbízhatósági oldalkocsikhoz](./08-BestPractices/reliability-sidecars/README.md):
  „kérdezd meg újra később”, „szólj, ha megváltozik a katalógus” és „mondd el, hogyan halad ez
  a kérés”, egymás mellett, mindegyikhez egy-egy hibanyomvonallal.
- Bekerült egy [képességmátrix](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  amely minden nyelvi cellához megadja a bizonyítékot vagy az UNVERIFIED besorolás okát.

### Feliratkozási és gyorsítótárazási gyakorlatok hozzáadása

- Bekerült a [3.19-es lecke](./03-GettingStarted/19-subscriptions/README.md) Python
  nyelven: egy `subscriptions/listen` stream erőforrásszűrővel, a
  visszaigazolt szűrő és feliratkozási azonosító, a gyorsítótár ürítése `ResourceUpdated`,
  a kiszolgáló szabályos leállásakor, valamint újrahallgatás ismételt lekéréssel, mivel a kimaradt
  események nem játszódnak vissza. Nyolc SDK-teszt fut a CI-ben, köztük a hirtelen átviteli
  EOF, az új kapcsolat, az elavult gyorsítótár egyeztetése és a helyreállítás utáni frissítések tesztje.
- Bekerült a [gyorsítótárazási gyakorlat](./04-PracticalImplementation/caching/README.md) a
  4. modulba: `ttlMs` és `cacheScope` jelzések, `use`/`refresh`/`bypass` gyorsítótár-
  módok, elavult kurzorok eltávolítása és particionált közös tárolók. A privát gyorsítótár
  partíciói tartalmazzák az ellenőrzött hitelesítő adatot és az érvényes engedélyezési
  kontextust, nem csupán egy felhasználói azonosítót. A regressziós tesztek lefedik a szűkített hatóköröket, a tokenek cseréjét,
  a szabályzatváltozásokat és az ugyanahhoz az alanyhoz tartozó bérlőváltásokat.
- Javítva lett az Inspector üzenetnaplója (először felderítést végző példa, nem
  kötelező kézfogás), a kliensleckében a `ping` és a felderítési megjegyzések, a
  biztonsági leckében a `_meta` követelmények és az OAuth-megerősítési tételek, valamint a
  2026-07-28-i útmutató feliratkozás-helyreállításra vonatkozó megfogalmazása és a bővítmények szakaszai.
  A bevált gyakorlatok most felsorolják a Tasks bővítmény `task` eredménytípusát is.

### Darabolt kérések továbbítása az új átjárón keresztül

- Javítva lett a 3.17-es lecke TypeScript-átjárója, amely HTTP 500 hibát adott érvényes darabolt
  kérésekre: a beérkező transfer-encoding fejlécet eltávolítja a
  pufferelt törzs továbbítása előtt. A replikák közötti tesztek most közvetlenül,
  a tesztrögzítő nélkül küldenek darabolt kéréseket minden nyelv átjáróján keresztül.

### Az új példák folyamatindítási függőségének javítása

- Mindkét új TypeScript-példa tranzitív `cross-spawn` függősége az
  ellenőrzött upstream 7.1.0 kiadás commitjára lett rögzítve, a meglévő példákkal összhangban.
  Ez javítja a [Windows kötegfájlokkal kapcsolatos parancsinjektálási](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  és a [Windows argumentuminjektálási](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  hibát az MCP SDK rögzített verzióinak módosítása nélkül.

### Több fordulóból álló adatbekérési példák hozzáadása

- Bekerült a [3.18-as lecke](./03-GettingStarted/18-multi-round-trip/README.md) Python,
  TypeScript és C#nyelven: nem érzékeny stílus kiválasztása kifejezett felhasználói
  döntésekkel, védett állapottal, újrapróbálkozásonként új azonosítókkal és az állapot pontos visszaadásával.
- Bekerültek a képesség-, elfogadási/elutasítási/megszakítási, hibás bemeneti, manipulációs, lejárati,
  hívóhoz/argumentumhoz kötési és visszajátszási ellenőrzések tényleges SDK-kiszolgálókkal és
  kliensekkel. Az előnézet csak olvasható; az állapotvédelem nem kényszerít ki egyszeri használatot.
- Az új adatbekérési és kifejezett kontextusról szóló leckék hivatkozást kaptak a
  [Sampling helyettesítéséről szóló megjegyzésből](./03-GettingStarted/14-sampling/README.md).
  A generálás ajánlott helyettesítői továbbra is a közvetlen szolgáltatói példák.

### Modern hontalan példák hozzáadása

- Bekerült a [3.17-es lecke](./03-GettingStarted/17-stateless-core/README.md) Python,
  TypeScript és C#nyelven: valódi felderítés, független kérésmetaadatok, kifejezetten
  a hívóhoz kötött kosárkezelők, engedélyezési listán szereplő dokumentumok és két SDK-figyelő
  egy körkörös terheléselosztású átjáró mögött.
- Hálózati és SDK-kliens tesztek kerültek be a replikák közötti folytatáshoz, a tulajdonjoghoz,
  a fejlécek konzisztenciájához, a verzióhibákhoz és a privát gyorsítótárazási jelzésekhez. A példa
  loopback oktatási identitásokat és folyamaton belüli közös tárolást használ, nem éles
  hitelesítést vagy elosztott perzisztenciát.

### A sérülékeny dotenv-függőségek javítása

- A Python modellkliens és a korlátozott hatókörű hitelesítési megoldások frissültek erről:
  `python-dotenv==1.2.1` erre: `1.2.2`, amely az első javított kiadás a következőhöz:
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  A figyelmeztetés a szimbolikus hivatkozások követésére vonatkozik a `.env` újraírása során; ezek a
  példák környezeti fájlokat töltenek be, és nem hívják az érintett írási API-kat.
- A másik két dotenv-riasztás a 3.14-es lecke eltávolítási rétegben törölt
  manifestfájljaira hivatkozott. A GitHub most az 1602/1603 riasztásokat javítottnak jelzi, miután az eltávolítások
  elérték az alapértelmezett ágat; nem kézzel lettek elutasítva.

### Érvénytelen önálló MCP-példák eltávolítása

- El lett távolítva a magára maradt Rust-kliens listája: elavult életciklusát és nem létező
  testvérútvonalát a futtatható
  [modern Rust-kliens váltja fel](./03-GettingStarted/02-client/solution/rust/README.md).
- El lett távolítva a 3.14-es lecke önálló Sampling-kódja, termékfeladata és
  a közvetlen szolgáltatók duplikált összehasonlítása. A Sampling továbbra is elavult, még
  az MRTR-en belül is; [mi váltotta fel](./03-GettingStarted/14-sampling/README.md)
  a közvetlen szolgáltatói kliensekre, a közvetlen generálásra és az aktuális adatbekérésre hivatkozik.
- Frissítettük a navigációt és a mintacsomag tagságát&#46; A folytatás integritása,
  a lejárat, a kérés/hívóhoz kötése és az ismétlés elleni ellenőrzések továbbra is egy
  csak elicitationt használó tesztfixture&#45;ben szerepelnek; nincs szükség elavult Sampling&#45;adattartalomra&#46;
- Megőriztük a [„What&#39;s changed” leckét](./01-CoreConcepts/mcp-2026-07-28.md),
  a Module 05 kifejezett kontextust és közvetlen generálást bemutató leckéit, valamint az alábbi korábbi
  bejegyzéseket&#46; Nem változtak az SDK&#45;verziók, és nem került be új tantervi minta&#46;
- A fordítási fájlokhoz nem nyúltunk&#46; A pontos eltávolításokat, cserehivatkozásokat,
  érvényesítési korlátokat és újragenerálási forrásokat a
  [migrációs napló](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026&#45;07&#45;28 mintamigrációs audit

Az összes mintának a [MCP 2026&#45;07&#45;28 specifikációval](https://modelcontextprotocol.io/specification/2026-07-28)
való összevetése azt mutatta, hogy a repository már a cél&#45;SDK&#45;kat használta, ezért a migráció csekély mértékű&#46; A
teljes leltár és az eredmények itt találhatók&#58;
[munkafájl&#58;/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Adatbázis&#45;labor szerver (`11-MCPServerHandsOnLabs/solution`)** már nem hívja
  az SDK elavult protokollnaplózó segédfüggvényét&#46; A jelentéskészítő eszköz a megtisztított
  sorszámot a standard hibakimenetre naplózza a Python `logging` modulján keresztül, mivel a Logging
  képesség a 2026&#45;07&#45;28&#45;as verzióban elavult&#46; A vezetékprotokoll&#45;teszteket és az angol labor
  szövegét ennek megfelelően frissítettük, a tesztcsomag pedig most már úgy is sikeresen lefut, hogy az elavultsági
  figyelmeztetések hibának számítanak&#46;
- **TypeScript stdio szerver (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  csomagleírása most már a 2025&#45;11&#45;25 helyett a 2026&#45;07&#45;28&#45;as specifikációt nevezi meg&#46;
  A kód már a korszerű `serveStdio` belépési pontot használta&#46;
- Nem változtak az SDK&#45;verziók; a meglévő rögzített verziók már megfelelnek az aktuális célverzióknak&#46;

## 2026&#46; december 3&#46;

Az adott nap bejegyzései a legújabbal kezdve szerepelnek&#46;

### A Microsoft Foundry Toolbox lefedettségének (1–3&#46; fázisa)

2026&#46; december 3&#45;án három egymásra épülő PR&#45;ként egyesítettük&#58;
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (1&#46; fázis),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (2&#46; fázis) és
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (3&#46; fázis),
mindegyik az előzőre épül&#46;

- **A Foundry Toolkit, a Toolbox és az MCP&#45;híd közötti különbség ismertetése** a 3&#46;7&#45;es leckében és az
  5&#46;13&#45;as leckében&#46; Kölcsönösen hivatkozó szójegyzék&#45;bejegyzéseket adtunk a Foundry Toolkitről, a Foundry
  Toolboxról és az MCP&#45;hídról, így a
  [szójegyzék](./00-Introduction/glossary.md) 45 kifejezésre bővült (#1335).
- **Hozzáadtuk a választható 3&#46;16&#45;os leckét&#58;
  [Mi az a Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  megjelöléssel *Választható – felhő szükséges*. A lecke az MCP
  Inspector és egy Python&#45;kliens segítségével felsorolja egy toolbox eszközeit, elmagyarázza, hogy a `require_approval=always`
  nem akadályozza meg a hívást a végponton, és tartalmazza a törlési lépéseket&#46; Az offline
  tesztek itt találhatók&#58; `03-GettingStarted/tests/python/test_toolbox.py`; éles futtatások
  valódi toolboxszal nem történtek (#1336).
- **Hozzáadtuk a választható 5&#46;18&#45;as leckét&#58;
  [Hosztolt ügynök Foundry Toolboxszal](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  megjelöléssel *Választható – felhő szükséges*, kizárólag Python&#45; és &#46;NET&#45;mintákkal&#46; Egy
  hívó minden jóváhagyást igénylő eszköz használata előtt megkérdezi a felhasználót, és megtagadja a műveletet, ha senki sem
  tud válaszolni&#46; A lecke a verziók rögzítésével, az eszközkereséssel és a
  felhasználó nevében történő bejelentkezéssel is foglalkozik, előzetes verzióként jelöli meg a funkciókat, és
  törlési lépéseket is tartalmaz&#46; A Pythonhoz tartozó offline jóváhagyási tesztek a CI&#45;ben futnak (Pythonhoz a pytestet, a
  &#46;NET&#45;hez pedig egy füstteszt&#45;futtatót használva); éles futtatások valódi toolboxszal nem történtek
  (#1337).
- **Mindkét leckét feltüntettük a következőként&#58; *Választható – felhő szükséges*** a gyökér README&#45;ben,
  a tanulási útmutatóban, valamint a Module 03 és Module 05 leckelistáiban&#46; Mindegyik felsorolás
  jelzi, hogy a leckéhez Azure (fizetős erőforrásokra van szükség)&#46; A minták érvényesítési nyilvántartása
  (`.github/samples.json`) most már tartalmazza a 3&#46;16&#45;os lecke Python&#45;mintáját, valamint az
  5&#46;18&#45;as lecke &#46;NET&#45;projektjeit, a Dependabot pedig ellenőrzi a NuGet&#45;csomagokat a
  `05-AdvancedTopics`.
- **főág érvényesítése:** A&#40;z&#41; `main` véglegesítésnél `8c13e61`a
  [minták érvényesítési futása](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  mind a 31 feladatot sikeresen teljesítette (egyetlen kiválasztási feladatot és 30 mintaprojekt&#45;feladatot)&#46; Ezek
  közé tartoznak a Module 03 Python&#45;tesztjei, amelyek a 3&#46;16&#45;os leckét fedik le, valamint az 5&#46;18&#45;as
  Python&#45; és &#46;NET&#45;feladatok&#46; A
  [CodeQL&#45;futás](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  mind a hat nyelvi elemzést sikeresen teljesítette&#46; A két korábbi
  egyesítési véglegesítés mintafuttatásait megszakítottuk, mert a munkafolyamat leállítja a folyamatban lévő futást,
  amikor újabb push érkezik&#46; A mintatesztek offline futnak; egyik sem használt éles
  toolboxot, Azure&#45;erőforrásokat vagy üzembe helyezett modellt&#46;
- A Toolbox MCP&#45;vel való kompatibilitását `2026-07-28` ebben a
  kurzusban nem teszteltük&#46; A követési ügyet,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)&#45;t
  lezártuk azzal a megjegyzéssel, hogy az érvényesítésről a Toolbox
  csapatával egyeztetünk&#46; Itt nincs rögzítve kompatibilitási teszteredmény&#46;
- Az angol forrás változásai automatikus újrafordítást igényelnek, beleértve az új
  leckét és a minták README&#45;fájljait is&#46; A generált fordításokat és a lefordított képeket
  nem módosítottuk&#46;

### Kezdő tanulási út és aktuális állapot

Egyesítve a következő PR&#45;ekben&#58; [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
&#45;től [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)&#45;ig, területenként egy
PR&#45;rel&#46; Ez főként dokumentációs változtatás volt, de a PR&#45;ek közül négy a kódot, jegyzetfüzeteket vagy teszteket is
érintette (az alábbiak szerint).

- **Átalakítottuk a gyökér README&#45;t** gyors kezdő útmutatóvá, amely bemutatja a tanulási célokat, az öt szakaszból álló
  tanulási utat, a nehézségi szintet, az időbecsléseket és az alapvető előismereteket&#46;
  A karbantartói státuszra vonatkozó anyagokat kivettük a tanulóknak szóló szövegből, és ebbe a
  változásnaplóba, valamint a [javítási jelentésbe](./REMEDIATION_REPORT.md).
- **Hozzáadtunk egy szójegyzéket** 42 alapvető kifejezéssel a
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) részben, és frissítettük
  a [tanulási útmutatót](./study_guide.md) tanulási útvonalakkal, köztük egy
  gyorsított útvonallal (00, 01, 03&#46;01, 03&#46;02, 03&#46;13, majd 02) időbecslésekkel&#46;
- **Mind a 13 modult átdolgoztuk (00-12)** kezdők számára, egyértelműbb célokkal,
  előfeltételekkel és következő lépésekkel&#46; Minden modulhoz tartozó PR felsorolja a módosított angol
  forrásokat&#46;
- **A leckékkel együtt a kódot és a teszteket is módosítottuk:**
  - Az LLM&#45;klienses megoldásokban mind az öt nyelven jóváhagyás szükséges a modell által javasolt eszközhívásokhoz
    az MCP Apps leckében pedig ismertettük a vezérlőelemeket
    (#1332).
  - Az egyszerű hitelesítést használó TypeScript&#45;megoldás egy erre kijelölt
    modulban kezeli a tokenfájlokat, és teszteket is tartalmaz a tokenekhez (#1332).
  - Hozzáadtunk egy Python&#45;számológéptesztet
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) és egy
    adatbázis&#45;laborhoz tartozó dokumentumtesztet
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Átdolgoztunk két Module 05&#45;ös jegyzetfüzetet (#1323) és frissítettük a minták érvényesítési
    nyilvántartását (`.github/samples.json`) és annak tesztjeit (#1332).
- **Főág&#45;érvényesítés:** A&#40;z&#41; `main` véglegesítésnél `5fea3b7`a
  [minták érvényesítési futása](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  mind a 29 feladatot sikeresen teljesítette (egyetlen kiválasztási feladatot és 28 mintaprojekt&#45;feladatot), a
  [CodeQL&#45;futás pedig](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  mind a hat nyelvi elemzést sikeresen teljesítette&#46; Ezek a számok csak az említett munkafolyamatokra vonatkoznak&#46;
  Nem bizonyítják, hogy minden lekerészlet futtatható, és nem terjednek ki az éles
  szolgáltatókra, grafikus eszközökre vagy kisegítő technológiákra, a Windows tokenfájljainak
  védelmére, illetve bármely biztonsági riasztás lezárására&#46;
- Az angol forrás változásai automatikus újrafordítást igényelnek&#46; December 2&#46; óta nem
  történt fordítási változtatás, ezért a lefordított példányok elmaradhatnak a frissítésektől&#46;
  A generált fordításokat és a lefordított képeket nem módosítottuk&#46;

### MCP 2026&#45;07&#45;28&#45;as migráció, CI&#45;lefedettség és függőségi frissítések

2026&#46; december 3&#45;án egyesítettük a következő PR&#45;ekben&#58;
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) &#45;től
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Migráltuk a 00–12&#45;es modulok első féltől származó leckéit és mintáit** az MCP&#45;re
  `2026-07-28`&#58; állapot nélküli kérések, `server/discover`, kérésmetaadatok,
  `resultType`, valamint a módosított hitelesítési és biztonsági útmutatás&#46; Modulonkénti
  PR&#45;ek&#58; [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), valamint
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Elavult vagy nem támogatott példákat cseréltünk le** (kitalált API&#45;kat, régi
  csatornán kívüli kommunikációt, valamint nem alátámasztott statisztikai és megfelelőségi állításokat) helyettesítettünk
  futtatható, korszerű példákkal&#46;
- **Egyesítettük a modulokhoz kapcsolódó függőségi frissítéseket** a 02&#45;es, 03&#45;as, 04&#45;es és
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)modulokhoz, valamint
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))&#46; A 04&#45;es modul
  teljes migrációja a #1301&#45;es PR&#45;ben felülírja a minimális #1282&#45;es frissítést&#46;
- **Hozzáadtuk a minták érvényesítését és a frissítések lefedettségét** a
  [PR&#45;ben #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)&#58; mintanyilvántartást, útvonal szerint szűrt natív érvényesítést, jegyzékfelfedezést és
  Dependabot&#45;lefedettséget&#46; Emellett hozzáadtuk a
  javítási jelentést [is](./REMEDIATION_REPORT.md).
  A hiányzó parancsok, a nullától eltérő kilépési kódok és az üres tesztfelfedezés hibát okoznak, nem pedig
  kihagyást&#46;
- **Egyesítettük a történeti dokumentumokat frissítő módosításokat** a
  [PR&#45;ben #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Egyesítettük a szokásos függőségi frissítéseket:** `@modelcontextprotocol/node` 2&#46;1&#46;0&#45;ra a
  CIMD/DCR&#45;hitelesítési mintában (#1304), a Spring Boot starter parentet pedig 4&#46;2&#46;0&#45;ra (#1313),
  és a pydantic, httpx, valamint python&#45;dotenv csomagokat (#1314&#45;től #1317).
- Az egyesített javítások nem bizonyítják, hogy a GitHub biztonsági riasztásai lezárultak&#46;
  A karbantartóknak jogosult hozzáféréssel kell ellenőrizniük a Security lapon a riasztások állapotát, a titkok keresését és a
  CodeQL tényleges beállításait&#46; A részletek nem kerülnek bele ebbe a
  nyilvános fájlba&#46;

### Korábbi alapállapot és navigáció a javításokhoz

- A [auditjelentést](./AUDIT_REPORT.md) 2026&#46; december 2&#45;i korábbi
  kiindulási állapotként jelöltük meg, az eredeti számadatok és minták eredményeinek átírása nélkül&#46;
- Hivatkoztunk a [javítási jelentésre](./REMEDIATION_REPORT.md) a későbbi
  változtatások, az aktuális ellenőrzési lefedettség és a még fennálló akadályok bemutatásához&#46; Ezt a
  kísérőanyagot a következőben egyesítettük&#58;
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Tisztáztuk a hoszt, a kliens, a szerver és a modell feladatköreit a gyökér README&#45;ben
  és a tanulási útmutatóban&#46; Az SDK&#45;verziók önmagukban nem bizonyítják a megfelelőséget&#46;
- Rögzítettük a december 3&#46; eleji, lapozott Dependabot&#45;riasztások pillanatképét&#58; (185
  visszaadott rekordok, amelyek közül az egyiket már javították) történeti adatként, nem pedig az aktuális
  riasztási állapotként&#46; A nyitott javítások nem jelentenek tényleges lezárást; a nem hozzáférhető titokkeresési
  és biztonsági beállítások ellenőrizetlenek maradnak&#46;

## 2026&#46; december 2&#46;

### Érvényesítési audit és protokollpontosítások

- Hozzáadtunk egy dátummal ellátott [auditjelentést](./AUDIT_REPORT.md) hivatalos forrásokra támaszkodó
  alapállapottal, mintaleltárral, a megfigyelt parancseredményekkel, lefedettségi hiányosságokkal és
  fontossági sorrendbe állított további teendőkkel&#46; Ez részleges audit, nem biztonsági tanúsítvány,
  és nem állítja, hogy minden minta működik&#46;
- Javítottuk az `2026-07-28` MRTR&#45;példát, az eredmény és a gyorsítótár kötelező mezőit,
  az átviteli réteg eltávolításait, a felfedezési követelményeket és az engedélyezési válasz kibocsátójának
  ellenőrzéseit&#46; Tisztáztuk a visszhangozott állapot integritásvédelmét és hívóhoz kötését&#46;
- Elkülönítettük a szándékosan megtartott, régi SDK&#45;példákat a jelenlegi SDK&#45;k
  elérhetőségétől, és kijavítottuk a tanulási útmutató Tasks&#45; és SSE&#45;címkéit&#46;
- Külön, modulhatókörű függőségi és kalkulátorjavításokat készítettünk; ezek
  ellenőrzési és egyesítési állapotát az auditjelentés rögzíti, a
  későbbi migrációét pedig a [javítási jelentés](./REMEDIATION_REPORT.md).
- December 2-án ezeket is egyesítettük: a Python-ügyfél mostantól követi az eszközkatalógus
  lapozását ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  kijavítottuk a hibás speciális biztonsági erőforrás-hivatkozásokat
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), a Python-
  példákat a támogatott MCP SDK-verziókhoz igazítottuk
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), és
  bekerültek a szokásos függőségi frissítések (#1257-től #1269-ig, valamint #1273-tól
  #1276).
- Az angol forrás módosításait automatikusan újra kell fordítani. A generált fordításokat
  és a lefordított képeket nem módosítottuk.

## 2026. szeptember 9.

### MCP 2026-07-28 – végleges specifikációhoz igazítás

Az angol tananyagot a kiadásra jelölt verzió és az `2025-11-25`
alapértelmezett útmutatás helyett a végleges MCP- `2026-07-28` specifikációhoz frissítettük.

- **Frissítettük a**: az aktuális verzióra hivatkozó részeket, a specifikációs hivatkozásokat, az állapot nélküli
  kérésekre vonatkozó útmutatást, `server/discover`a Streamable HTTP-fejléceket és a Tasks
  bővítmény életciklusát 38 angol dokumentációs fájlban.
- **Javítottuk, hogy**: az Elicitation mostantól a következőt használja: `elicitation/create`a Sampling a következőt használja:
  `sampling/createMessage`, a `InputRequiredResult.resultType` pedig a következőt használja:
  `"input_required"`.
- **Lecseréltük**: a pontatlan, Root Context-beszélgetési állapotot tárgyaló leckét egy
  protokollhű Roots-leckére, amely bemutatja a fájlrendszerre vonatkozó tájékoztató jellegű utalásokat, az
  aktuális, több oda-vissza kört igénylő folyamatot, a biztonsági határokat és a migrációs lehetőségeket.
- **Pontosítottuk, hogy**: a Roots, a Sampling, a Logging és a Dynamic Client Registration
  elavult a `2026-07-28`verzióban; az ajánlott helyettesítőik és a legkorábbi
  eltávolítási dátumuk is szerepel a dokumentációban.
- **Megjelöltük azokat a**: mintákat, amelyek még az MCP-től, `2025-11-25`a HTTP+SSE-től,
  az inicializálási kézfogásoktól vagy a protokollmunkamenetektől függenek; ezek örökölt
  kompatibilitási példaként maradnak meg, nem pedig aktuális megvalósításként.
- **Biztonsági útmutatás**: Az önálló biztonsági útmutatókat úgy frissítettük, hogy
  az eltávolított protokoll-munkamenetazonosítók helyett kérésenkénti engedélyezést és explicit
  alkalmazásállapot-azonosítókat használjanak. A Client ID Metadata Documents mostantól az
  ajánlott regisztrációs megoldás; a DCR csak kompatibilitási célra dokumentált.
- **Kiegészítő anyagok**: Frissítettük a tanulási útmutatót, a közreműködői ellenőrzőlistát,
  a Publora-esettanulmányt és az APIM-esettanulmányt. Az APIM-útmutató mostantól a jelenlegi
  Streamable HTTP- `/mcp` végpontot ajánlja az elavult `/sse`.
- **Kanonikus hivatkozások**: Az angol
  forrásként szolgáló Markdown-fájlokban lecseréltük a megszűnt és piszkozat specifikációs URL-eket verziózott `2026-07-28` hivatkozásokra, miközben megtartottuk az explicit
  hivatkozásokat a korábbi verziókra, ha egy minta régebbi eszközökhöz kötődik.
- **Stabil fájlnevek**: A végleges specifikációs útmutatót és két biztonsági
  útmutatót átneveztük, eltávolítva belőlük a kiadásra jelölt verzióra és az évre utaló utótagokat, majd az angol
  hiperhivatkozásokat a stabil elérési utakra frissítettük.
- **Új engedélyezési minta**: Hozzáadtunk egy tesztelt
  [TypeScript-alapú MCP- `2026-07-28` erőforrás-kiszolgálót,](./02-Security/samples/cimd-dcr-auth/README.md)
  amely összehasonlítja az előnyben részesített Client ID Metadata Documents megoldást az elavult Dynamic
  Client Registration tartalékmegoldással. A minta RFC 9728 szerinti felderítést, JWKS-
  érvényesítést, eszközönkénti hatóköröket, tizenkét tesztet és egy Auth0-beállítási útmutatót tartalmaz.
- **A fordítás hatóköre**: Csak az angol forrásfájlokat szerkesztettük; a generált
  fordítások és a lefordított képek változatlanok maradnak, mivel ezek automatikusan fordulnak.

## 2026. július 29.

### Új, 08-as modulhoz készült kiegészítő anyag: megbízhatósági sidecarok és biztonságos újrapróbálkozások

Hozzáadtunk egy szállítófüggetlen kiegészítő leckét az MCP-eszközökről, amelyek valós
hatásokat váltanak ki, és amely összhangban van a végleges `2026-07-28` specifikációval.

- **Új**: A [megbízhatósági sidecarokról szóló kiegészítő lecke][reliability-sidecar]
  egyetlen támogatási jegy történetét, két Mermaid-diagramot és egy újrapróbálkozási döntési
  folyamatábrát használ a stabil műveleti kulcsok, az atomikus duplikátumfelvétel,
  az egyeztetés, a bizonyítékok és a Tasks-bővítmény határainak bemutatására.
- **Új**: A kizárólag szabványkönyvtárat és Pythont, valamint SQLite-ot használó, hibabefecskendezéses gyakorlat
  külön műveleti és jegytárolót használ annak bemutatására, amikor egy külső hatás végrehajtása után elvész a válasz. Hat determinisztikus teszt vizsgálja a naiv
  duplikációt, az őrzött újraindítás utáni helyreállítást, a hasznosadat-ütközéseket, a gyorsítótárazott eredményeket,
  az aktív igényeket
  és a párhuzamos duplikátumfelvételt.
- **Frissítettük**: a 08-as modult, amely most már hivatkozik a kiegészítő leckére, megadja a
  végleges `2026-07-28` állapot nélküli kérésmodellt, megkülönbözteti az OpenTelemetry
  megfigyelhetőségét az elavult MCP-naplózási funkciótól, és az általános
  újrapróbálkozási példát csak olvasási műveletekre korlátozza.
- **Választható**: A lecke hordozható fogalmait egy megcímkézett közösségi
  megvalósításhoz kapcsolja, anélkül hogy a hosztolt szolgáltatást vagy hálózati hívást a gyakorlat részévé
  tenné.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026. július 2.

### Új lecke: az MCP 2026-07-28-as specifikációjának kiadásra jelölt verziója

Hozzáadtuk a soron következő `2026-07-28` MCP-specifikáció kiadásra jelölt verziójának ismertetését (— a bejelentés 2026. május 21-én történt; a végleges kiadás tervezett dátuma 2026. július 28.), összefoglalva a [hivatalos bejelentő blogbejegyzésből](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). A tananyag alapértelmezett verziója továbbra is **az MCP Specification 2025-11-25** marad az új verzió megjelenéséig, így ez előretekintő útmutatásként szerepel, nem pedig a meglévő leckék átírásaként.

- **Új**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — teljes lecke, amely bemutatja az állapot nélküli protokollmagot (a `initialize` kézfogás eltávolítását, valamint `Mcp-Session-Id`)az új `Mcp-Method`/`Mcp-Name` útválasztási fejléceket, `ttlMs`/`cacheScope` a gyorsítótárazási metaadatokat, a W3C Trace Contextet a `_meta`részben, a formális Extensions-keretrendszert, (az MCP Apps és az új Tasks-bővítményt), a hat, engedélyezést szigorító SEP-et, a Roots elavulttá nyilvánítását,/a Sampling,/a Logging elavulttá nyilvánítását, valamint az eszközsémák teljes átállását a JSON Schema 2020-12-re.
- **Frissítettük** az új leckére mutató, előretekintő kiemelésekkel az alábbiakat:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): protokollverzióra vonatkozó megjegyzés, valamint a Sampling/a Roots,/a Logging,/a Tasks részek és a „Mi következik?”
  - [02-Security/README.md](./02-Security/README.md): az engedélyezés szigorítására vonatkozó kiemelés
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): kiemelés az állapot nélküli átviteli módról
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): kiemelés a Sampling elavulttá nyilvánításáról
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): kiemelés a Logging elavulttá nyilvánításáról és a Tasks-bővítményről
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): kiemelés az állapot nélküli/munkamenet-útválasztásról
  - [README.md](./README.md): „Előretekintés” megjegyzés a specifikációs részben, valamint új `1.1` bejegyzés a tananyag moduljainak táblázatában
  - [study_guide.md](./study_guide.md): előretekintő felsoroláspont a Core Concepts áttekintése alatt, valamint dátummal ellátott kiegészítő megjegyzés
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): kiemelés a `mcp-session-id` átviteli térképen, az állapot nélküli kérésmodell előtt
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): modulszintű áttekintő kiemelés a Root Contexts témaköréről/a Sampling elavulttá nyilvánításáról és a Tasks-bővítményről
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): kiemelés az engedélyezés szigorításáról

## 2026. június 24.

### Új lecke: az MCP használata a Copilot alkalmazásban

- [Eszközök szakasz](./12-tooling/README.md) Hozzáadtunk egy eszközökkel foglalkozó szakaszt.
- [MCP a Copilot alkalmazásban](./12-tooling/01-copilot-app/README.md)

## 2026. június 16.

### Az MCP-specifikációhoz igazítás és a minták ellenőrzése

Ellenőriztük a tananyagot az aktuális **MCP Specification 2025-11-25** és a legújabb hivatalos SDK-k alapján, majd kijavítottuk a megmaradt elavult specifikációs hivatkozásokat, és megerősítettük, hogy az alapvető minták továbbra is lefordíthatók és futtathatók.

#### A specifikáció verziójára vonatkozó javítások (2025-06-18 / 2025-03-26 → 2025-11-25)

Frissítettük az angol tartalmat, ahol még a specifikáció egy régebbi változatát jelölte meg *aktuális/legújabb* szabványként, a hivatkozásokat pedig a kanonikus `modelcontextprotocol.io` specifikációs útvonalakra irányítottuk át:
- **05-AdvancedTopics/mcp-security/README.md**: Frissítettük az „Aktuális szabvány” kiemelést, a bevezetőt, az alapvető biztonsági elvekről szóló címsort, a kötelező követelmények címsorát, a Microsoft Entra ID szakaszt, a Hivatkozások és források részt, valamint a záró biztonsági megjegyzést (8 hivatkozást) a 2025-11-25-ös verzióra
- **05-AdvancedTopics/mcp-transport/README.md**: A További források specifikációs hivatkozását és az „Aktuális szabvány” kiemelést a 2025-11-25-ös verzióra frissítettük
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: A következő elavult hivatkozást lecseréltük: `2025-03-26` a security-and-trust hivatkozást a 2025-11-25-ös aktuális, biztonsági ajánlásokat tartalmazó oldalra
- **03-GettingStarted/14-sampling/README.md**: A Sampling hivatalos dokumentációjára mutató hivatkozást a 2025-11-25-ös verzióra frissítettük
- **03-GettingStarted/05-stdio-server/README.md**: A jelen idejű „aktuális MCP-specifikáció” hivatkozást és a További források specifikációs hivatkozását a 2025-11-25-ös verzióra frissítettük (A korábbi SSE-elavulásra vonatkozó megjegyzéseket a pontosság kedvéért változatlanul hagytuk)

#### Minták ellenőrzése az aktuális SDK-kkal

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` sikeresen feloldódott `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` hiba nélkül ment át a típusellenőrzésen — a meglévő `McpServer`/`StdioServerTransport` API-k továbbra is érvényesek
- **Python (03-GettingStarted/01-first-server/solution/python)**: Ellenőrzés elkülönített környezetben, a `.venv` segítségével `mcp[cli]` (1.27.2); `py_compile` sikeresen lefutott, és `FastMCP.list_tools()` helyesen adta vissza a `add` valamint az `subtract` eszközöket
- Megerősítettük, hogy minden mintában a `@modelcontextprotocol/sdk` verziótartományok (`>=1.26.0` / `^1.26.0` / `^1.27.0`) problémamentesen feloldódnak az aktuális `1.29.0` verzióra, API-törést okozó módosítások nélkül

#### A függőségek verzióinak egységesítése (a verzióbeli eltérések megszüntetése)

Frissítettük az elavult SDK-verziórögzítéseket, hogy minden minta az aktuális MCP-kiadást kövesse, összhangban a teljes tárhelyen alkalmazott gyakorlattal:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Frissítettük `@modelcontextprotocol/sdk` erről a verzióról `^1.8.0` → `>=1.26.0` és javítottuk az elavult `"updated for MCP 2025-06-18"` csomagleírást erre: `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** és **lab4/code/github_mcp_server/pyproject.toml**: A pontos verziórögzítést frissítettük `mcp==1.23.0` → `mcp>=1.26.0`; mindkét `uv.lock` fájlt újrageneráltuk, (`uv lock`) hogy a zárolófájlok az aktuális `mcp 1.27.2` verzióra oldódjanak fel, és szinkronban maradjanak a jegyzékfájlokkal

#### Tantervi hiányelemzés — a legújabb specifikáció funkcióinak lefedettsége

Ellenőriztük, hogy a tananyag már tartalmazza az MCP 2025-11-25-ben bevezetett összes primitívet, és/bővítést, így nincs további tartalmi hiányosság:
- **Sampling**: 03-GettingStarted lecke/14-sampling, valamint 05-AdvancedTopics/mcp-sampling
- **Elicitation (beleértve az URL-módot)**: Dokumentálva az 01-CoreConcepts és a 05-AdvancedTopics/mcp-protocol-features részeiben
- **Roots**: Dokumentálva a 00-Introduction, az 01-CoreConcepts és az 05-AdvancedTopics/mcp-root-contexts részeiben
- **Tasks (kísérleti, hosszan futó műveletek)**: Dokumentálva az 01-CoreConcepts és a 05-AdvancedTopics/mcp-protocol-features részeiben
- **Eszközannotációk** (`readOnlyHint` / `destructiveHint`): dokumentálva az 01-CoreConcepts és az 05-AdvancedTopics/mcp-protocol-features részeiben

### Biztonsági szigorítás és a függőségek sérülékenységeinek javítása

Teljes körű biztonsági ellenőrzést végeztünk minden függőségi jegyzék és a minták forráskódja alapján, majd kijavítottuk az összes jelentett npm-tanácsot és egy kódszintű hibát. A javítás után `npm audit` a jelentések **0 sérülékenységet** mutattak minden auditált könyvtárban.

#### npm-függőségek sérülékenységei (tranzitív) — Javítva

Mind a 15 verziókezelt `package-lock.json` fájlt auditáltuk. A sérülékenységek az MCP Inspector fejlesztői eszköz, az OpenAI-ügyfél és az MCP SDK által behúzott tranzitív függőségekre korlátozódtak; mindet kijavítottuk anélkül, hogy a minták működése sérült volna:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** és **lab3/code/weather_mcp/inspector**: Frissítette `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), amivel a csomagban található `ajv`, `brace-expansion`, `diff`, `path-to-regexp` és `ws` figyelmeztetések megszűntek. Hozzáadott egy npm `overrides` bejegyzést, amely kikényszeríti a javított `shell-quote@1.8.4` használatát a fennmaradó, a(z) által hordozott kritikus figyelmeztetés megszüntetésére `concurrently`; mindkét lockfájl újragenerálva (most 0 sebezhetőség)
- **03-GettingStarted/samples/typescript**: `npm audit fix` tranzitív függőséget frissítette `qs` (közepes súlyosságú) egy javított kiadásra
- **03-GettingStarted/samples/javascript**: `npm audit fix` tranzitív függőséget frissítette `hono` (közepes súlyosságú) egy javított kiadásra
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` tranzitív függőséget frissítette `form-data` (magas súlyosságú) egy javított kiadásra
- **03-GettingStarted/11-simple-auth/solution/typescript**: Létrehozta a hiányzó `package-lock.json` így a projekt reprodukálható és auditálható (0 sebezhetőség)

#### Kód szintű biztonsági javítás (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Eltávolította `shell=True` a(z) elemet a `open_in_vscode` eszközből. Az előző `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` lehetővé tette, hogy egy mappa elérési útjában lévő shell-meta-karaktereket a rendszer a(z) segítségével értelmezze `cmd.exe` (parancsinjektálási vektor). Most közvetlenül indítja el a feloldott `Code.exe` elemet a mappával argumentumként — shell nélkül —, ami funkcionálisan egyenértékű és biztonságos

#### Python-függőségek auditja

- A Python requirements-készletek mindegyikét auditálta a következővel: `pip-audit`. `05-AdvancedTopics` és `03-GettingStarted/samples/python` az eredmény szerint **nincsenek ismert sebezhetőségek** (azok `mcp` / `httpx` / `pydantic` / `python-dotenv` tartományai jelenleg javított kiadásokra oldódnak fel)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` jelezte a tranzitív függőséget **`werkzeug` 3.1.1** három `safe_join` Windows-eszköznévvel kapcsolatos DoS-figyelmeztetéssel — `CVE-2025-66221`, `CVE-2026-21860`, és `CVE-2026-27199` (mindegyik javítva a 3.1.6-os verzióban). Kifejezett biztonsági rögzítést adott hozzá `werkzeug>=3.1.6` így a javított kiadás kerül feloldásra; ellenőrizte, hogy a megkötés megfelelően oldódik fel a(z) használatával `chainlit` / `mcp` / `semantic-kernel` készlet

### A terméknév márkaváltása

A tananyag teljes tartalmát frissítette, hogy tükrözze a Microsoft termékeinek márkaváltását:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Frissítette a Discord-közösség hivatkozását
- **AGENTS.md**: Frissítette a Discord-szerverre való hivatkozást
- **README.md**: Frissítette a technológiai ökoszisztémára vonatkozó hivatkozásokat
- **study_guide.md**: Frissítette az esettanulmányokra vonatkozó hivatkozásokat
- **05-AdvancedTopics/README.md**: Frissítette az 5.13-as modul címét és leírását
- **05-AdvancedTopics/mcp-integration/README.md**: Frissítette a szakasz fejlécét és leírását
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Frissítette a modul teljes címét és tartalmát
- **05-AdvancedTopics/mcp-security-entra/README.md**: Frissítette a kereszthivatkozást
- **07-LessonsfromEarlyAdoption/README.md**: Frissítette az esettanulmányokra vonatkozó hivatkozásokat
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Frissítette a 9. szakasz fejlécét, jelvényeit és képességeit
- **08-BestPractices/README.md**: Frissítette a Discord-közösség hivatkozását
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Frissítette a Discord-csatornára való hivatkozást
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Frissítette a modelltelepítésre való hivatkozást
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Frissítette az AI-szolgáltatások táblázatát
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Frissítette az erőforrásokra való hivatkozásokat

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: Frissítette a tananyag fő hivatkozásait
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Frissítette a modul címét, áttekintését és az összes modulfejlécet
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Frissítette a címet, tanulási célokat, beállítási útmutatót és forrásokat
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Frissítette a címet, tanulási célokat, az MCP-gazdagépek táblázatát és a kereszthivatkozásokat
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Frissítette a címet, jelvényeket, előfeltételeket és forrásokat
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Frissítette az Agent Builderre való hivatkozásokat és a visszajelzési hivatkozást
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Frissítette az előfeltételeket és a bővítményekre való hivatkozásokat

---

## 2026. április 11.

### Új lecke, dokumentációs javítások és függőségfrissítések

#### Új tananyagtartalom

**05. modul – Haladó témakörök**
- **5.17. lecke: Ellenséges többügynökös érvelés MCP-vel** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Átfogó új útmutató, amely a többügynökös rendszerek ellenséges vitázási mintáját mutatja be
  - Mermaid architektúraábra: két ügynök → megosztott MCP-kiszolgáló → vitajegyzőkönyv → bíró → ítélet
  - Megosztott MCP-eszközkiszolgáló (`web_search` + `run_python`) Pythonban és TypeScriptben megvalósítva
  - Ellentétes rendszerutasítások (MELLETTE / ELLENE / Bíró) kifejezett eszközhasználati követelményekkel
  - Vitakoordinátor Pythonban, TypeScriptben és C-ben# a fordulók kezelésére és az érvek irányítására
  - MCP `ClientSession` a koordinátor valódi eszközhívásokhoz való kapcsolására
  - Felhasználási esetek táblázata (hallucinációk észlelése, fenyegetésmodellezés, API-tervezés felülvizsgálata, tények ellenőrzése, technológiaválasztás)
  - Biztonsági szempontok: elkülönített végrehajtás, eszközhívások ellenőrzése, sebességkorlátozás, auditnaplózás
  - Strukturált gyakorlat három gyakorlati forgatókönyvvel (kódellenőrzés, architekturális döntés, tartalommoderálás)

#### Dokumentációs javítások

**03. modul – Bevezetés**
- **05-stdio-server/README.md**: Javította a hiányos TypeScript stdio-kiszolgálópéldát — hozzáadta a hiányzó transzportpéldányosítást (`new StdioServerTransport()`) és `server.connect(transport)` hívást, hogy megfeleljenek az ugyanebben a szakaszban lévő Python- és .NET-példáknak
- **14-sampling/README.md**: Javította az elírást — a következőt javította: `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Tananyagfrissítések

**Fő README.md**
- Hozzáadta az 5.17-es bejegyzést (Ellenséges többügynökös érvelés MCP-vel) a tananyag táblázatához, közvetlen hivatkozással az új leckére

**05-AdvancedTopics/README.md**
- Hozzáadta az 5.17. lecke sorát a leckék táblázatához

**study_guide.md**
- Hozzáadta az ellenséges többügynökös érvelés témáját a gondolattérképhez és a Haladó témakörök prózai leírásához

#### Kód- és biztonsági javítások

**05. modul – Ellenséges ügynökök (`mcp-adversarial-agents`)**
- **Biztonsági javítás — parancsinjektálás**: A következőt lecserélte: `execSync` shell-interpolációt erre: `execFile` + `promisify` a TypeScript `run_python` eszközben, megszüntetve a parancsinjektálás lehetőségét (Az LLM által vezérelt kód most szó szerinti argv-elemként kerül átadásra, shell használata nélkül)
- **MCP-eszközciklus bekötése**: Frissítette a Python vitakoordinátort, hogy ezt használja: `AsyncAnthropic` klienst (a blokkoló szinkron megoldás helyett `Anthropic`), egy élő `ClientSession` közvetlen átadásával minden ügynökfordulónak, az eszközdefiníciók lekérésével a következőn keresztül: `session.list_tools()` minden fordulóban, valamint a dispatch végrehajtásával `tool_use` blokkokat a következőn keresztül: `session.call_tool()` ciklusban, amíg a modell végleges szöveges választ nem ad

#### Függőségfrissítések

- Frissítette `hono` 4.12.12-re több csomagban (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Frissítette `@hono/node-server` 1.19.11-ről 1.19.13-ra a TypeScript-csomagokban
- Frissítette `cryptography` 46.0.5-ről 46.0.7-re a Python-csomagokban (10-StreamliningAIWorkflows 3. és 4. labor)
- Frissítette `lodash` 4.17.23-ról 4.18.1-re a 10-StreamliningAIWorkflows inspectorában

#### Fordítások

- Összehangolta több mint 48 nyelv fordítását a legújabb forrásváltozásokkal (i18n-frissítés)

---

## 2026. február 5.

### Teljes tárházra kiterjedő ellenőrzés és navigációs fejlesztések

#### Új tananyagtartalom

**03. modul – Bevezetés**
- **12-mcp-hosts/README.md**: Új, átfogó útmutató MCP-gazdagépek beállításához
  - Claude Desktop, VS Code, Cursor, Cline és Windsurf konfigurációs példái
  - JSON-konfigurációs sablonok az összes fontosabb gazdagéphez
  - A transzporttípusok összehasonlító táblázata (stdio, SSE/HTTP, WebSocket)
  - Gyakori kapcsolódási problémák hibaelhárítása
  - Biztonsági bevált módszerek a gazdagépek konfigurálásához

- **13-mcp-inspector/README.md**: Új hibaelhárítási útmutató az MCP Inspectorhoz
  - Telepítési módszerek (npx, globális npm, forrásból)
  - Csatlakozás kiszolgálókhoz stdio-n és HTTP-n keresztül/SSE
  - Eszközök, erőforrások és promptmunkafolyamatok tesztelése
  - VS Code-integráció az MCP Inspectorral
  - Gyakori hibakeresési helyzetek megoldásokkal

**04. modul – Gyakorlati megvalósítás**
- **pagination/README.md**: Új útmutató a lapozás megvalósításához
  - Kurzoralapú lapozási minták Pythonban, TypeScriptben és Javában
  - Kliensoldali lapozás kezelése
  - Kurzor-tervezési stratégiák (átlátszatlan vagy strukturált)
  - Teljesítményoptimalizálási javaslatok

**05. modul – Haladó témakörök**
- **mcp-protocol-features/README.md**: Az új protokollfunkciók részletes bemutatása
  - Folyamatértesítések megvalósítása
  - Kérések megszakításának mintái
  - URI-mintákat használó erőforrássablonok
  - Kiszolgáló-életciklus kezelése
  - Naplózási szint vezérlése
  - Hibakezelési minták JSON-RPC-kódokkal

#### Navigációs javítások (Több mint 24 fájl frissítve)

**Fő modulok README-fájljai**
 Mostantól az első leckére ÉS a következő modulra is hivatkoznak

**02-Security almappák**
- Mind az 5 kiegészítő biztonsági dokumentum mostantól tartalmaz „Mi következik?” navigációt:

**09-CaseStudy fájlok**
- Mostantól minden esettanulmány-fájlban van sorrendi navigáció:

**10-StreamliningAI laborok**
Hozzáadta a „Mi következik?” szakaszt a 10. modul áttekintéséhez és a 11. modulhoz

#### Kód- és tartalmi javítások

**SDK- és függőségfrissítések**
Javította az üres openai-verziót erre: `^4.95.0`
Frissítette az SDK-t erről: `^1.8.0` erre: `>=1.26.0`
Frissítette az mcp-verziórögzítéseket erre: `>=1.26.0`

**Kódjavítások**
Javította az érvénytelen modellt erre: `gpt-4o-mini` erre: `gpt-4.1-mini`

**Tartalmi javítások**
Javította a hibás hivatkozást `READMEmd` → `README.md`, javította a tananyag fejlécét `Module 1-3` → `Module 0-3`, javította a kis- és nagybetűket megkülönböztető elérési utat
Eltávolította az 5. esettanulmány sérült, duplikált tartalmát

**Útmutatás kezdőknek**
Megfelelő bevezetőt, tanulási célokat és előfeltételeket adott hozzá kezdők számára

#### Tananyagfrissítések

**Fő README.md**
- Hozzáadta a 3.12-es bejegyzéseket (MCP-gazdagépek), 3.13 (MCP Inspector), 4.1 (Lapozás), 5.16 (Protokollfunkciók) a tananyag táblázatához

**Modulok README-fájljai**
Hozzáadta a 12. és 13. leckét a leckék listájához
Hozzáadta a Gyakorlati útmutatók szakaszt a lapozásra mutató hivatkozással
Hozzáadta az 5.15. leckét: (Egyéni transzport) és az 5.16. leckét: (Protokollfunkciók)

**study_guide.md**
- Frissítette a gondolattérképet az összes új témával: MCP-gazdagépek beállítása, MCP Inspector, lapozási stratégiák, a protokollfunkciók részletes bemutatása

## 2026. január 28.

### Az MCP-specifikáció 2025-11-25-ös megfelelőségi felülvizsgálata

#### Az alapfogalmak bővítése (01-CoreConcepts/)
- **Új kliensprimitív – Roots**: Átfogó dokumentációt adott hozzá a Roots kliensprimitívről, amely lehetővé teszi a kiszolgálóknak a fájlrendszer határainak és hozzáférési engedélyeinek megértését
- **Eszközannotációk**: Dokumentációt adott hozzá az eszközök viselkedését leíró annotációkról (`readOnlyHint`, `destructiveHint`) az eszközök végrehajtásával kapcsolatos jobb döntések érdekében
- **Eszközhívás mintavételezés közben**: Frissítette a mintavételezés dokumentációját, és beillesztette a következőket: `tools` és `toolChoice` paraméterek a modell által vezérelt eszközhíváshoz a mintavételezési kérések során
- **URL-módú elicitation**: Dokumentációt adott hozzá az URL-alapú elicitationről a kiszolgáló által kezdeményezett külső webes interakciókhoz
- **Feladatok (Kísérleti)**: Új szakasz került be a tartós végrehajtást biztosító burkolók és a késleltetett eredmény-lekérés kísérleti Tasks funkciójának dokumentálására
- **Ikontámogatás**: Megjegyzés arról, hogy az eszközök, erőforrások, erőforrás-sablonok és promptok mostantól további metaadatként ikonokat is tartalmazhatnak

#### Dokumentációfrissítések
- **README.md**: Hivatkozás került bele az MCP Specification 2025-11-25 verziójára, valamint a dátumalapú verziózás magyarázata
- **study_guide.md**: A tantervi térkép frissült: a Tasks és a Tool Annotations bekerült az Alapfogalmak szakaszba; frissült a dokumentum időbélyege

#### A specifikációs megfelelőség ellenőrzése
- **Protokollverzió**: Ellenőriztük, hogy a dokumentáció minden hivatkozása az aktuális MCP Specification 2025-11-25 verzióra mutat
- **Az architektúrával való összhang**: Megerősítettük a kétrétegű architektúrát (Adatréteg + átviteli réteg) a dokumentáció pontossága
- **A primitívek dokumentációja**: Ellenőriztük a szerverprimitíveket (Erőforrások, promptok, eszközök) és a kliensprimitíveket (Mintavételezés, elicitation, naplózás, gyökerek)
- **Átviteli mechanizmusok**: Ellenőriztük az STDIO és a Streamable HTTP átviteli dokumentációjának pontosságát
- **Biztonsági útmutatás**: Megerősítettük, hogy összhangban van az aktuális MCP Security Best Practices dokumentációval

#### Az MCP 2025-11-25 dokumentált főbb funkciói
- **OpenID Connect-felderítés**: A hitelesítési kiszolgáló felderítése OIDC-n keresztül
- **OAuth Client ID metaadat-dokumentumok**: Ajánlott kliensregisztrációs mechanizmus
- **JSON Schema 2020-12**: Az MCP-sémadefiníciók alapértelmezett dialektusa
- **SDK-szintezési rendszer**: Az SDK-funkciók támogatására és karbantartására vonatkozó követelmények formalizálása
- **Irányítási struktúra**: A munkacsoportok és érdeklődési csoportok formalizálása az MCP irányításában

### A biztonsági dokumentáció jelentős frissítése (02-Biztonság/)

#### MCP Security Summit Workshop (Sherpa) integráció
- **Új, gyakorlati képzési anyag**: Átfogó integráció került be a következővel: [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) a teljes biztonsági dokumentációban
- **Az expedíció útvonalának lefedése**: A teljes, alaptábortól a csúcsig tartó táborok közötti útvonal dokumentálása
- **Összhang az OWASP-pal**: Mostantól minden biztonsági útmutatás megfeleltethető az OWASP MCP Azure Security Guide kockázatainak

#### Integráció az OWASP MCP Top 10-zel
- **Új szakasz**: Az OWASP MCP Top 10 biztonsági kockázatait és az Azure enyhítő intézkedéseit bemutató táblázat került a fő Security README-ba
- **Kockázatalapú dokumentáció**: Az mcp-security-controls-2025.md frissült: az egyes biztonsági területekhez OWASP MCP-kockázati hivatkozások kerültek
- **Referenciarchitektúra**: Hivatkozás került az OWASP MCP Azure Security Guide referenciarchitektúrájára és megvalósítási mintáira

#### Frissített biztonsági fájlok
- **README.md**: Bekerült a Sherpa Workshop áttekintése, az expedíciós útvonal táblázata, az OWASP MCP Top 10 kockázatainak összefoglalója és a gyakorlati képzési szakasz
- **mcp-security-controls-2025.md**: A fejléc február 2026-ra frissült, és OWASP-kockázati hivatkozások kerültek bele (MCP01-MCP08), javítva a specifikáció verziójának következetlensége
- **mcp-security-best-practices-2025.md**: Sherpa- és OWASP-erőforrások szakasszal bővült, frissült az időbélyeg
- **mcp-best-practices.md**: Gyakorlati képzési szakasz került bele Sherpa- és OWASP-hivatkozásokkal
- **azure-content-safety-implementation.md**: OWASP MCP06-hivatkozással, a Sherpa 3. táborához való igazítással és további erőforrások szakasszal bővült

#### Új erőforrás-hivatkozások
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Egyedi OWASP MCP-kockázati oldalak (MCP01-MCP10)

### Az MCP Specification 2025-11-25 verziójához való igazítás a teljes tantervben

#### 03. modul – Első lépések
- **SDK-dokumentáció**: A hivatalos SDK-k listájára felkerült a Go SDK; az összes SDK-hivatkozás frissült az MCP Specification 2025-11-25 verziójához igazítva
- **Az átviteli módok pontosítása**: Az STDIO és a HTTP Streaming átviteli módok leírása kifejezett specifikációs hivatkozásokkal frissült

#### 04. modul – Gyakorlati megvalósítás
- **SDK-frissítések**: Felkerült a Go SDK; az SDK-lista frissült a specifikáció verziójára való hivatkozással
- **Engedélyezési specifikáció**: Az MCP engedélyezési specifikációjára mutató hivatkozás az aktuális, 2025-11-25-ös verzióra frissült

#### 05. modul – Haladó témakörök
- **Új funkciók**: Megjegyzés került bele az MCP Specification 2025-11-25 új funkcióiról (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Biztonsági erőforrások**: Az OWASP MCP Top 10 és a Sherpa Workshop hivatkozásai bekerültek a további hivatkozások közé

#### 06. modul – Közösségi közreműködés
- **SDK-lista**: A Swift és a Rust SDK bekerült a listába; a specifikációra mutató hivatkozás 2025-11-25-re frissült
- **Specifikációs hivatkozás**: Az MCP Specification hivatkozása közvetlen specifikációs URL-re frissült

#### 07. modul – A korai bevezetés tanulságai
- **Erőforrás-frissítések**: Az MCP Specification 2025-11-25 hivatkozása és az OWASP MCP Top 10 bekerült a további erőforrások közé

#### 08. modul – Bevált gyakorlatok
- **Specifikáció verziója**: Az MCP Specification hivatkozása 2025-11-25-re frissült
- **Biztonsági erőforrások**: Az OWASP MCP Top 10 és a Sherpa Workshop bekerült a további hivatkozások közé

#### 10. modul – AI-munkafolyamatok egyszerűsítése
- **Jelvényfrissítés**: Az MCP-verziójelvény SDK-verzióról megváltozott (1.9.3) specifikációs verzióra (2025-11-25)
- **Erőforrás-hivatkozások**: Az MCP Specification hivatkozása frissült; bekerült az OWASP MCP Top 10

#### 11. modul – Gyakorlati laborok MCP-szerverekhez
- **Specifikációs hivatkozás**: Az MCP Specification hivatkozása a 2025-11-25-ös verzióra frissült
- **Biztonsági erőforrások**: Az OWASP MCP Top 10 bekerült a hivatalos erőforrások közé

## 2025. december 18.

### A biztonsági dokumentáció frissítése – MCP Specification 2025-11-25

#### Az MCP biztonságos használatának bevált gyakorlatai (02-Biztonság/mcp-best-practices.md) - A specifikáció verziójának frissítése
- **A protokollverzió frissítése**: A legújabb MCP Specification 2025-11-25 verzióra hivatkozik (megjelent: 2025. november 25.)
  - A specifikáció összes verzióhivatkozása 2025-06-18-ról 2025-11-25-re frissült
  - A dokumentumban szereplő dátumok 2025. augusztus 18-ról 2025. december 18-ra frissültek
  - Ellenőriztük, hogy minden specifikációs URL az aktuális dokumentációra mutat
- **Tartalomellenőrzés**: A biztonsági bevált gyakorlatok átfogó ellenőrzése a legújabb szabványok alapján
  - **Microsoft biztonsági megoldások**: Ellenőriztük a Prompt Shields aktuális terminológiáját és hivatkozásait (korábban „Jailbreak-kockázat észlelése”), az Azure Content Safety, a Microsoft Entra ID és az Azure Key Vault esetében
  - **OAuth 2.1 biztonság**: Megerősítettük az összhangot a legújabb OAuth biztonsági bevált gyakorlatokkal
  - **OWASP-szabványok**: Ellenőriztük, hogy az OWASP Top 10 for LLMs hivatkozásai továbbra is aktuálisak
  - **Azure-szolgáltatások**: Ellenőriztük az összes Microsoft Azure-dokumentációs hivatkozást és bevált gyakorlatot
- **Szabványokkal való összhang**: Megerősítettük, hogy minden hivatkozott biztonsági szabvány aktuális
  - NIST AI kockázatkezelési keretrendszer
  - ISO 27001:2022
  - Az OAuth 2.1 biztonságának bevált gyakorlatai
  - Azure biztonsági és megfelelőségi keretrendszerek
- **Megvalósítási erőforrások**: Ellenőriztük az útmutatók és erőforrások összes megvalósítási hivatkozását
  - Azure API Management-hitelesítési minták
  - Microsoft Entra ID-integrációs útmutatók
  - Titokkezelés az Azure Key Vaulttal
  - DevSecOps-folyamatok és megfigyelési megoldások

### Dokumentáció-minőségbiztosítás
- **A specifikációnak való megfelelés**: Biztosítottuk, hogy az MCP összes kötelező biztonsági követelménye (KÖTELEZŐ/TILOS) összhangban legyen a legújabb specifikációval
- **Az erőforrások aktualitása**: Ellenőriztük a Microsoft dokumentációjára, a biztonsági szabványokra és a megvalósítási útmutatókra mutató összes külső hivatkozást
- **A bevált gyakorlatok lefedettsége**: Megerősítettük a hitelesítés, az engedélyezés, a mesterséges intelligenciát érintő fenyegetések, az ellátási lánc biztonsága és a vállalati minták átfogó lefedettségét

## 2025. október 6.

### Az Első lépések szakasz bővítése – Haladó szerverhasználat és egyszerű hitelesítés

#### Haladó szerverhasználat (03-ElsőLépések/10-haladó)
- **Új fejezet**: Átfogó útmutatóval bővült az MCP-szerverek haladó használata, a hagyományos és az alacsony szintű szerverarchitektúrákat egyaránt bemutatva.
  - **Hagyományos és alacsony szintű szerver**: Részletes összehasonlítás és kódpéldák Pythonban és TypeScriptben mindkét megközelítéshez.
  - **Kezelőalapú tervezés**: A kezelőalapú eszközök magyarázata/erőforrás-/és promptkezelés a skálázható, rugalmas szervermegvalósításokhoz.
  - **Gyakorlati minták**: Valós példák arra, mikor előnyösek az alacsony szintű szerverminták a haladó funkciók és architektúrák megvalósításához.

#### Egyszerű hitelesítés (03-ElsőLépések/11-egyszerű-hitelesítés)
- **Új fejezet**: Lépésről lépésre bemutatott útmutató az egyszerű hitelesítés MCP-szervereken való megvalósításához.
  - **Hitelesítési alapfogalmak**: A hitelesítés és az engedélyezés, valamint a hitelesítő adatok kezelésének világos magyarázata.
  - **Alapszintű hitelesítés megvalósítása**: Middleware-alapú hitelesítési minták Pythonban (Starlette) és TypeScriptben (Express), kódmintákkal.
  - **Továbblépés a haladó biztonság felé**: Útmutatás az egyszerű hitelesítéssel való kezdéshez, majd az OAuth 2.1 és az RBAC alkalmazásához, hivatkozásokkal a haladó biztonsági modulokra.

Ezek a bővítések gyakorlati, részletes útmutatást adnak robusztusabb, biztonságosabb és rugalmasabb MCP-szerverek építéséhez, összekapcsolva az alapfogalmakat a haladó, éles környezetre szánt mintákkal.

## 2025. szeptember 29.

### MCP-szerverek adatbázis-integrációs laborjai – Átfogó, gyakorlati tanulási útvonal

#### 11-MCPServerHandsOnLabs – Új, teljes adatbázis-integrációs tananyag
- **Teljes, 13 laborból álló tanulási útvonal**: Átfogó, gyakorlati tananyag került be éles használatra kész MCP-szerverek PostgreSQL-adatbázis-integrációval történő építéséhez
  - **Valós megvalósítás**: A Zava Retail analitikai felhasználási esete vállalati szintű mintákat mutat be
  - **Strukturált tanulási folyamat**:
    - **00–03. labor: Alapok** - Bevezetés, alapvető architektúra, biztonság és több-bérlős működés, környezet beállítása
    - **04–06. labor: Az MCP-szerver építése** - Adatbázis-tervezés és séma, MCP-szerver megvalósítása, eszközfejlesztés  
    - **07–09. labor: Haladó funkciók** - Szemantikus keresés integrálása, tesztelés és hibakeresés, VS Code-integráció
    - **10–12. labor: Éles környezet és bevált gyakorlatok** - Telepítési stratégiák, monitorozás és megfigyelhetőség, bevált gyakorlatok és optimalizálás
  - **Vállalati technológiák**: FastMCP keretrendszer, PostgreSQL pgvectorral, Azure OpenAI-beágyazások, Azure Container Apps, Application Insights
  - **Haladó funkciók**: Sorszintű biztonság (RLS), szemantikus keresés, több-bérlős adathozzáférés, vektorbeágyazások, valós idejű monitorozás

#### Terminológia egységesítése – Modulokról laborokra való átállás
- **Átfogó dokumentációfrissítés**: A 11-MCPServerHandsOnLabs összes README-fájlja következetesen frissült: a „Module” helyett a „Lab” kifejezést használja
  - **Szakaszfejlécek**: A „What This Module Covers” szöveg mind a 13 laborban „What This Lab Covers” szövegre változott
  - **Tartalom leírása**: A dokumentációban mindenütt a „This module provides...” szöveg helyére a „This lab provides...” került
  - **Tanulási célok**: A „By the end of this module...” szöveg „By the end of this lab...” szövegre frissült 
  - **Navigációs hivatkozások**: A kereszthivatkozásokban és a navigációban minden „Module XX:” hivatkozás „Lab XX:” formára változott
  - **A teljesítés nyomon követése**: Az „After completing this module...” szöveg „After completing this lab...” szövegre frissült
  - **A technikai hivatkozások megőrzése**: A Python-modulokra mutató hivatkozások megmaradtak a konfigurációs fájlokban (például `"module": "mcp_server.main"`)

#### A tanulási útmutató bővítése (study_guide.md)
- **Vizuális tantervi térkép**: Új, „11. Adatbázis-integrációs laborok” szakasz került bele, a laborok felépítésének átfogó vizuális bemutatásával
- **A tárház felépítése**: A tíz fő szakasz tizenegyre bővült, részletes leírással a 11-MCPServerHandsOnLabs szakaszról
- **Útmutatás a tanulási útvonalhoz**: A navigációs utasítások kibővültek a 00–11. szakaszok lefedésével
- **Technológiák lefedettsége**: A FastMCP, a PostgreSQL és az Azure-szolgáltatások integrációjának részleteivel bővült
- **Tanulási eredmények**: Hangsúlyosabbá vált az éles használatra kész szerverfejlesztés, az adatbázis-integrációs minták és a vállalati biztonság

#### A fő README felépítésének továbbfejlesztése
- **Laboralapú terminológia**: A 11-MCPServerHandsOnLabs fő README.md fájlja következetesen a „Lab” struktúrát használja
- **A tanulási útvonal szervezése**: Világos előrehaladás az alapfogalmaktól a haladó megvalósításon át az éles környezetbe történő telepítésig
- **Valós alkalmazásokra összpontosítás**: A gyakorlati, vállalati szintű mintákkal és technológiákkal végzett tanulás hangsúlyozása

### A dokumentáció minőségének és következetességének javítása
- **A gyakorlati tanulás hangsúlyozása**: A gyakorlati, laboralapú megközelítés megerősítése a teljes dokumentációban
- **Fókusz a vállalati mintákon**: Az éles környezetre kész megvalósítások és a vállalati biztonsági szempontok kiemelése
- **Technológiaintegráció**: A modern Azure-szolgáltatások és az AI-integrációs minták átfogó bemutatása
- **Tanulási folyamat**: Világos, strukturált út az alapfogalmaktól az éles környezetben történő telepítésig

## 2025. szeptember 26.

### Esettanulmányok bővítése – Integráció a GitHub MCP Registryvel

#### Esettanulmányok (09-Esettanulmány/) - Fókusz az ökoszisztéma fejlesztésén
- **README.md**: Jelentősen bővült egy átfogó esettanulmánnyal a GitHub MCP Registryről
  - **Esettanulmány a GitHub MCP Registryről**: Új, átfogó esettanulmány vizsgálja a GitHub MCP Registry 2025. szeptemberi elindítását
    - **Problémaelemzés**: Az MCP-szerverek felderítésének és telepítésének széttagoltságával járó kihívások részletes elemzése
    - **Megoldásarchitektúra**: A GitHub központosított regiszter-megközelítése, egykattintásos VS Code-telepítéssel
    - **Üzleti hatás**: Mérhető javulás a fejlesztők betanulásában és termelékenységében
    - **Stratégiai érték**: Fókusz a moduláris ügynöktelepítésen és az eszközök közötti együttműködési képességen
    - **Az ökoszisztéma fejlesztése**: Az ügynökalapú integráció alapvető platformjaként való pozicionálás
  - **Továbbfejlesztett esettanulmány-struktúra**: Mind a hét esettanulmány frissült: egységes formázást és átfogó leírásokat kapott
    - Azure AI Travel Agents: hangsúly a többügynökös összehangoláson
    - Azure DevOps-integráció: fókusz a munkafolyamatok automatizálásán
    - Valós idejű dokumentáció-lekérés: Python-konzolkliens megvalósítása
    - Interaktív tanulási terv készítő: Chainlit-alapú társalgási webalkalmazás
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Átfogó összegzés**: Átdolgozott összegző szakasz, amely hét esettanulmányt mutat be az MCP-megvalósítás több dimenziójából
    - Vállalati integráció, többügynökös összehangolás, fejlesztői hatékonyság
    - Ökoszisztéma-fejlesztési és oktatási alkalmazások kategorizálása
    - Bővített betekintés az architekturális mintákba, megvalósítási stratégiákba és bevált gyakorlatokba
    - Az MCP érett, éles környezetben használatra kész protokollként való kiemelése

#### Tanulmányi útmutató frissítései (study_guide.md)
- **Vizuális tantervi térkép**: A gondolattérkép frissítése a GitHub MCP Registry felvételével az esettanulmányok közé
- **Az esettanulmányok leírása**: Az általános leírások helyett a hét átfogó esettanulmány részletes ismertetése
- **Adattárstruktúra**: A 10. szakasz frissítése az esettanulmányok átfogó bemutatásának és a konkrét megvalósítási részleteknek a tükrözésére
- **Változásnapló-integráció**: A GitHub MCP Registry hozzáadását és az esettanulmányok bővítését dokumentáló, 2025. szeptember 26-i bejegyzés hozzáadása
- **Dátumfrissítések**: A lábléc időbélyegének frissítése a legutóbbi módosítás tükrözésére (2025. szeptember 26.)

### A dokumentáció minőségének javítása
- **Következetesség javítása**: Az esettanulmányok formázásának és szerkezetének egységesítése mind a hét példában
- **Átfogó lefedettség**: Az esettanulmányok immár a vállalati, fejlesztői hatékonysági és ökoszisztéma-fejlesztési helyzeteket is lefedik
- **Stratégiai pozicionálás**: Az MCP mint az ügynökalapú rendszerek üzembe helyezésének alapvető platformja még hangsúlyosabb szerepet kap
- **Erőforrás-integráció**: A további erőforrások frissítése a GitHub MCP Registry hivatkozásával

## 2025. szeptember 15.

### Speciális témák bővítése – egyéni transzportok és kontextusmérnökség

#### Egyéni MCP-transzportok (05-AdvancedTopics/mcp-transport/) – Új, speciális megvalósítási útmutató
- **README.md**: Teljes megvalósítási útmutató az egyéni MCP-transzportmechanizmusokhoz
  - **Azure Event Grid-transzport**: Átfogó, kiszolgáló nélküli, eseményvezérelt transzportmegvalósítás
    - C#, TypeScript- és Python-példák Azure Functions-integrációval
    - Eseményvezérelt architekturális minták skálázható MCP-megoldásokhoz
    - Webhook-fogadók és leküldéses üzenetkezelés
  - **Azure Event Hubs-transzport**: Nagy áteresztőképességű adatfolyam-transzport megvalósítása
    - Valós idejű adatfolyam-képességek alacsony késleltetésű helyzetekhez
    - Particionálási stratégiák és ellenőrzőpont-kezelés
    - Üzenetkötegelés és teljesítményoptimalizálás
  - **Vállalati integrációs minták**: Éles használatra kész architekturális példák
    - Elosztott MCP-feldolgozás több Azure Functions-példányon keresztül
    - Többféle transzporttípust ötvöző hibrid transzportarchitektúrák
    - Üzenettartóssági, megbízhatósági és hibakezelési stratégiák
  - **Biztonság és felügyelet**: Azure Key Vault-integrációs és megfigyelhetőségi minták
    - Felügyelt identitással történő hitelesítés és a legkisebb jogosultság elve
    - Application Insights-telemetria és teljesítményfelügyelet
    - Megszakítókapcsolók és hibatűrési minták
  - **Tesztelési keretrendszerek**: Átfogó tesztelési stratégiák egyéni transzportokhoz
    - Egységtesztelés tesztduplumokkal és helyettesítő keretrendszerekkel
    - Integrációs tesztelés Azure Test Containers használatával
    - Teljesítmény- és terheléstesztelési szempontok

#### Kontextusmérnökség (05-AdvancedTopics/mcp-contextengineering/) – Újonnan kialakuló MI-szakterület
- **README.md**: A kontextusmérnökség mint újonnan kialakuló terület átfogó feltárása
  - **Alapelvek**: Teljes kontextusmegosztás, a cselekvési döntések ismerete és a kontextusablak kezelése
  - **Az MCP-protokoll illeszkedése**: Hogyan kezeli az MCP kialakítása a kontextusmérnökség kihívásait
    - A kontextusablak korlátai és fokozatos betöltési stratégiák
    - Relevancia-meghatározás és dinamikus kontextuslekérés
    - Többmódú kontextuskezelés és biztonsági szempontok
  - **Megvalósítási módszerek**: Egyszálú és többügynökös architektúrák
    - Kontextusdarabolási és rangsorolási technikák
    - Fokozatos kontextusbetöltési és tömörítési stratégiák
    - Rétegzett kontextusmegközelítések és lekérésoptimalizálás
  - **Mérési keretrendszer**: Újonnan kialakuló mérőszámok a kontextus hatékonyságának értékelésére
    - A bemeneti hatékonyság, a teljesítmény, a minőség és a felhasználói élmény szempontjai
    - Kísérleti megközelítések a kontextus optimalizálására
    - Hibaelemzési és fejlesztési módszertanok

#### A tantervi navigáció frissítései (README.md)
- **Továbbfejlesztett modulszerkezet**: A tantervi táblázat frissítése az új speciális témák felvételével
  - A kontextusmérnökség hozzáadása (5.14) és az egyéni transzport (5.15) bejegyzések
  - Egységes formázás és navigációs hivatkozások minden modulban
  - A leírások frissítése az aktuális tartalmi kör határainak tükrözésére

### A könyvtárstruktúra fejlesztései
- **Elnevezések egységesítése**: Az „mcp transport” átnevezése „mcp-transport”-ra, a többi speciális témakönyvtárral való egységesség érdekében
- **Tartalom rendszerezése**: Az összes 05-AdvancedTopics mappa immár egységes elnevezési mintát követ (mcp-[topic])

### A dokumentáció minőségének javítása
- **Igazodás az MCP specifikációjához**: Minden új tartalom a jelenlegi MCP Specification 2025-06-18 dokumentumra hivatkozik
- **Többnyelvű példák**: Átfogó kódpéldák C#-, TypeScript- és Python-nyelven
- **Vállalati fókusz**: Mindenütt éles használatra kész minták és Azure-felhőintegráció
- **Vizuális dokumentáció**: Mermaid-diagramok az architektúra és a folyamatok szemléltetésére

## 2025. augusztus 18.

### A dokumentáció átfogó frissítése – az MCP 2025-06-18 szabványai

#### Az MCP biztonságának bevált gyakorlatai (02-Security/) – Teljes korszerűsítés
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Teljes átdolgozás az MCP Specification 2025-06-18 dokumentumhoz igazítva
  - **Kötelező követelmények**: A hivatalos specifikáció kifejezett MUST/és MUST NOT követelményeinek hozzáadása egyértelmű vizuális jelölésekkel
  - **12 alapvető biztonsági gyakorlat**: A 15 elemből álló lista átalakítása átfogó biztonsági területekké
    - Jogkivonat-biztonság és hitelesítés külső identitásszolgáltató-integrációval
    - Munkamenet- és transzportbiztonság kriptográfiai követelményekkel
    - MI-specifikus fenyegetések elleni védelem a Microsoft Prompt Shields integrációjával
    - Hozzáférés-vezérlés és engedélyek a legkisebb jogosultság elvével
    - Tartalombiztonság és felügyelet az Azure Content Safety integrációjával
    - Ellátásilánc-biztonság átfogó komponens-ellenőrzéssel
    - OAuth-biztonság és a zavaros megbízott probléma megelőzése PKCE-megvalósítással
    - Incidenskezelés és helyreállítás automatizált képességekkel
    - Megfelelőség és irányítás a szabályozási követelményekhez igazítva
    - Speciális biztonsági vezérlők zéró bizalmi architektúrával
    - Integráció a Microsoft biztonsági ökoszisztémájával átfogó megoldásokkal
    - Folyamatos biztonsági fejlődés adaptív gyakorlatokkal
  - **Microsoft biztonsági megoldások**: Bővített integrációs útmutatás a Prompt Shields, az Azure Content Safety, az Entra ID és a GitHub Advanced Security használatához
  - **Megvalósítási erőforrások**: Átfogó erőforráshivatkozások kategorizálása a hivatalos MCP-dokumentáció, a Microsoft biztonsági megoldásai, a biztonsági szabványok és a megvalósítási útmutatók szerint

#### Speciális biztonsági vezérlők (02-Security/) – Vállalati megvalósítás
- **MCP-SECURITY-CONTROLS-2025.md**: Teljes átdolgozás vállalati szintű biztonsági keretrendszerrel
  - **9 átfogó biztonsági terület**: Az alapvető vezérlők kibővítése részletes vállalati keretrendszerré
    - Speciális hitelesítés és jogosultságkezelés Microsoft Entra ID-integrációval
    - Jogkivonat-biztonsági és továbbengedést megakadályozó vezérlők átfogó ellenőrzéssel
    - Munkamenet-biztonsági vezérlők eltérítés elleni védelemmel
    - MI-specifikus biztonsági vezérlők promptinjektálás és eszközmérgezés elleni védelemmel
    - A zavaros megbízott támadásainak megelőzése OAuth-proxybiztonsággal
    - Eszközvégrehajtási biztonság sandboxolással és elkülönítéssel
    - Ellátásilánc-biztonsági vezérlők függőség-ellenőrzéssel
    - Felügyeleti és észlelési vezérlők SIEM-integrációval
    - Incidenskezelés és helyreállítás automatizált képességekkel
  - **Megvalósítási példák**: Részletes YAML-konfigurációs blokkok és kódpéldák hozzáadása
  - **Integráció a Microsoft megoldásaival**: Az Azure biztonsági szolgáltatásainak, a GitHub Advanced Securitynek és a vállalati identitáskezelésnek az átfogó bemutatása

#### Speciális témák biztonsága (05-AdvancedTopics/mcp-security/) – Éles környezetben használatra kész megvalósítás
- **README.md**: Teljes átdolgozás a vállalati biztonság megvalósításához
  - **Igazodás az aktuális specifikációhoz**: Frissítés az MCP Specification 2025-06-18 dokumentumhoz, a kötelező biztonsági követelményekkel
  - **Továbbfejlesztett hitelesítés**: Microsoft Entra ID-integráció átfogó .NET- és Java Spring Security-példákkal
  - **MI-biztonsági integráció**: Microsoft Prompt Shields és Azure Content Safety megvalósítása részletes Python-példákkal
  - **Speciális fenyegetéscsökkentés**: Átfogó megvalósítási példák a következőkhöz:
    - A zavaros megbízott támadásainak megelőzése PKCE-vel és a felhasználói hozzájárulás ellenőrzésével
    - Jogkivonat-továbbengedés megelőzése közönség-ellenőrzéssel és biztonságos jogkivonat-kezeléssel
    - Munkamenet-eltérítés megelőzése kriptográfiai kötésekkel és viselkedéselemzéssel
  - **Vállalati biztonsági integráció**: Azure Application Insights-felügyelet, fenyegetésészlelési folyamatok és ellátásilánc-biztonság
  - **Megvalósítási ellenőrzőlista**: A kötelező és az ajánlott biztonsági vezérlők egyértelmű megkülönböztetése, a Microsoft biztonsági ökoszisztémájának előnyeivel

### A dokumentáció minősége és a szabványokhoz való igazodás
- **Specifikációs hivatkozások**: Minden hivatkozás frissítése az aktuális MCP Specification 2025-06-18 dokumentumra
- **A Microsoft biztonsági ökoszisztémája**: Bővített integrációs útmutatás a teljes biztonsági dokumentációban
- **Gyakorlati megvalósítás**: Részletes kódpéldák hozzáadása .NET, Java és Python nyelven vállalati mintákkal
- **Erőforrások rendszerezése**: A hivatalos dokumentáció, a biztonsági szabványok és a megvalósítási útmutatók átfogó kategorizálása
- **Vizuális jelölések**: A kötelező követelmények és az ajánlott gyakorlatok egyértelmű megjelölése


#### Alapfogalmak (01-CoreConcepts/) – Teljes korszerűsítés
- **Protokollverzió frissítése**: Frissítés az aktuális MCP Specification 2025-06-18 dokumentumra, dátumalapú verziózással (YYYY-MM-DD formátum)
- **Az architektúra finomítása**: A Hosts, Clients és Servers leírásának bővítése az aktuális MCP-architektúraminták tükrözésére
  - A Hosts egyértelmű meghatározása MI-alkalmazásokként, amelyek több MCP-klienskapcsolatot hangolnak össze
  - A Clients leírása protokoll-összekötőkként, amelyek egy az egyhez kiszolgálókapcsolatokat tartanak fenn
  - A Servers bővítése helyi és távoli üzembehelyezési helyzetekkel
- **A primitívek átszervezése**: A kiszolgáló- és kliensprimitívek teljes átdolgozása
  - Kiszolgálóprimitívek: erőforrások (adatforrások), promptok (sablonok), eszközök (végrehajtható függvények) részletes magyarázatokkal és példákkal
  - Kliensprimitívek: mintavételezés (LLM-kiegészítések), adatbekérés (felhasználói bevitel), naplózás (hibakeresés/felügyelet)
  - Frissítés az aktuális felderítési (`*/list`), lekérési (`*/get`)és végrehajtási (`*/call`) metódusmintákkal
- **Protokollarchitektúra**: Kétrétegű architekturális modell bevezetése
  - Adatréteg: JSON-RPC 2.0 alapok életciklus-kezeléssel és primitívekkel
  - Transportréteg: STDIO (helyi) és Streamable HTTP SSE-vel (távoli) transzportmechanizmusok
- **Biztonsági keretrendszer**: Átfogó biztonsági alapelvek, beleértve a kifejezett felhasználói hozzájárulást, az adatvédelem biztosítását, az eszközvégrehajtás biztonságát és a transzportréteg biztonságát
- **Kommunikációs minták**: A protokollüzenetek frissítése az inicializálási, felderítési, végrehajtási és értesítési folyamatok bemutatására
- **Kódpéldák**: A többnyelvű példák frissítése (.NET, Java, Python, JavaScript) az aktuális MCP SDK-minták tükrözésére

#### Biztonság (02-Security/) – Átfogó biztonsági átalakítás  
- **Szabványokhoz való igazodás**: Teljes összhang az MCP Specification 2025-06-18 biztonsági követelményeivel
- **A hitelesítés fejlődése**: Az egyéni OAuth-kiszolgálóktól a külső identitásszolgáltatókhoz történő delegálásig vezető fejlődés dokumentálása (Microsoft Entra ID)
- **MI-specifikus fenyegetések elemzése**: A modern MI-támadási vektorok bővített bemutatása
  - Részletes promptinjektálási támadási forgatókönyvek valós példákkal
  - Eszközmérgezési mechanizmusok és „rug pull” támadási minták
  - Kontextusablak-mérgezés és modellösszezavarási támadások
- **A Microsoft MI-biztonsági megoldásai**: A Microsoft biztonsági ökoszisztémájának átfogó bemutatása
  - AI Prompt Shields fejlett észlelési, kiemelési és elválasztójel-technológiákkal
  - Azure Content Safety-integrációs minták
  - GitHub Advanced Security az ellátási lánc védelmére
- **Speciális fenyegetéscsökkentés**: Részletes biztonsági vezérlők a következőkhöz:
  - Munkamenet-eltérítés MCP-specifikus támadási forgatókönyvekkel és a munkamenet-azonosítókra vonatkozó kriptográfiai követelményekkel
  - Zavaros megbízott problémák MCP-proxyhelyzetekben, a kifejezett hozzájárulás követelményeivel
  - Jogkivonat-továbbengedési sebezhetőségek kötelező ellenőrzési vezérlőkkel
- **Ellátásilánc-biztonság**: A MI-ellátási lánc átfogóbb lefedettsége, beleértve az alapmodelleket, a beágyazási szolgáltatásokat, a kontextusszolgáltatókat és a külső API-kat
- **Alapvető biztonság**: Bővített integráció a vállalati biztonsági mintákkal, többek között a zéró bizalmi architektúrával és a Microsoft biztonsági ökoszisztémájával
- **Erőforrások rendszerezése**: Átfogó erőforráshivatkozások típus szerinti kategorizálása (Hivatalos dokumentáció, szabványok, kutatások, Microsoft-megoldások, megvalósítási útmutatók)

### A dokumentáció minőségének javítása
- **Strukturált tanulási célok**: A tanulási célok továbbfejlesztése konkrét, megvalósítható eredményekkel 
- **Kereszthivatkozások**: Hivatkozások hozzáadása a kapcsolódó biztonsági és alapfogalmi témák között
- **Aktuális információk**: Minden dátumhivatkozás és specifikációs hivatkozás frissítése az aktuális szabványok szerint
- **Megvalósítási útmutatás**: Konkrét, megvalósítható megvalósítási irányelvek hozzáadása mindkét szakaszban

## 2025. július 16.

### A README és a navigáció fejlesztései
- A tantervi navigáció teljes újratervezése a README.md fájlban
- A címkék lecserélése `<details>` hozzáférhetőbb, táblázatalapú formátumra
- Alternatív elrendezési lehetőségek létrehozása az új „alternative_layouts” mappában
- Kártyás, füles és harmonikaszerű navigációs példák hozzáadása
- Az adattárstruktúra szakasz frissítése az összes legújabb fájl felvételével
- A „Hogyan használjuk ezt a tantervet?” szakasz bővítése egyértelmű ajánlásokkal
- Az MCP-specifikációra mutató hivatkozások frissítése a helyes URL-ekre
- A kontextusmérnökség szakasz hozzáadása (5.14) a tanterv szerkezetéhez

### Tanulmányi útmutató frissítései
- A tanulmányi útmutató teljes átdolgozása az aktuális adattárstruktúrához igazítva
- Új szakaszok hozzáadása az MCP-kliensekről és -eszközökről, valamint a népszerű MCP-kiszolgálókról
- A vizuális tantervi térkép frissítése az összes téma pontos feltüntetésére
- A speciális témák leírásának bővítése az összes szakterület lefedésére
- Az esettanulmányok szakasz frissítése a tényleges példák bemutatására
- Az átfogó változásnapló hozzáadása

### Közösségi hozzájárulások (06-CommunityContributions/)
- Részletes információk hozzáadása a képgeneráláshoz használható MCP-kiszolgálókról
- Átfogó szakasz hozzáadása a Claude VSCode-ban történő használatáról
- A Cline terminálkliens beállítására és használatára vonatkozó útmutató hozzáadása
- Az MCP-kliensszakasz frissítése az összes népszerű klienslehetőség felvételével
- A hozzájárulási példák bővítése pontosabb kódmintákkal

### Speciális témák (05-AdvancedTopics/)
- Az összes szakterületi témamappa rendszerezése egységes elnevezéssel
- Kontextusmérnökségi anyagok és példák hozzáadása
- A Foundry-ügynök integrációs dokumentációjának hozzáadása
- Az Entra ID biztonsági integrációs dokumentációjának bővítése

## 2025. június 11.

### Kezdeti létrehozás
- Kiadta az MCP kezdőknek tananyag első verzióját
- Létrehozta mind a 10 fő szakasz alapstruktúráját
- Navigációs célból hozzáadta a tananyag vizuális térképét
- Kezdeti mintaprojekteket adott hozzá több programozási nyelven

### Első lépések (03-GettingStarted/)
- Létrehozta az első szerverimplementációs példákat
- Útmutatást adott a kliensfejlesztéshez
- Utasításokat adott az LLM-kliensek integrációjához
- Hozzáadta a VS Code-integráció dokumentációját
- Megvalósította a Server-Sent Events (SSE) szerverpéldákat

### Alapfogalmak (01-CoreConcepts/)
- Részletesen ismertette a kliens-szerver architektúrát
- Dokumentációt készített a protokoll fő összetevőiről
- Dokumentálta az MCP üzenetküldési mintáit

## 2025. május 23.

### A tárház felépítése
- A tárházat alapvető mappastruktúrával hozta létre
- README-fájlokat készített minden fő szakaszhoz
- Beállította a fordítási infrastruktúrát
- Képfájlokat és diagramokat adott hozzá

### Dokumentáció
- Létrehozta a kezdeti README.md fájlt a tananyag áttekintésével
- Hozzáadta a CODE_OF_CONDUCT.md és SECURITY.md fájlokat
- Létrehozta a SUPPORT.md fájlt, amely útmutatást ad a segítségkéréshez
- Létrehozta az előzetes tanulási útmutató vázlatát

## 2025. április 15.

### Tervezés és keretrendszer
- Megkezdte az MCP kezdőknek tananyag tervezését
- Meghatározta a tanulási célokat és a célközönséget
- Vázlatosan kidolgozta a tananyag 10 szakaszból álló felépítését
- Kidolgozta a példák és esettanulmányok koncepcionális keretrendszerét
- Kezdeti prototípusokat készített a főbb fogalmak bemutatásához

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->