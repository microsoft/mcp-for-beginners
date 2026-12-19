# MCP-tanterv validációs audit

> **Történeti alapállapot, 2026. december 2.:** Ez a részleges jelentés megőrzi az
> eredeti auditpillanatképeket és mintavizsgálati eredményeket; nem aktuális migrációs
> állapotjelentés és nem biztonsági megfelelőségi igazolás. Lásd a
> [javítási jelentést](./REMEDIATION_REPORT.md) a későbbi módosításokért, az aktuális
> ellenőrzési lefedettségért és a fennmaradó akadályokért. A kiegészítő dokumentumot
> külön [PR-ben #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> küldjük el; a relatív hivatkozása csak a PR integrálása után működik.
>
> **Helyesbítés, 2026. december 3.:** A koordináló audit felülvizsgálata
> az egyes rekordok tényleges állapotát vizsgálta, és megállapította, hogy mindkét, 185 rekordot tartalmazó export
> **184 nyitott riasztást** (21 kritikus, 45 magas, 96 közepes, 22 alacsony) és egy közepes
> riasztást tartalmazott, amelyet már október 23-án, az audit előtt kijavítottak. Egy független
> lapozott lekérdezés megerősítette ezeket az állapotokat. A 184-es számú push-értesítés
> helyes volt; a visszaadott 185 rekord nem jelentett 185 nyitott riasztást. Egyetlen élő riasztás lezárását sem
> tulajdonítjuk a javasolt javításoknak. Az alábbi eredeti számadatokat
> történeti jelentésként őrizzük meg, nem aktuális állapotot tükröző összesítésként; lásd a
> [javítási jelentést](./REMEDIATION_REPORT.md) a végső egyeztetésért.
> A Dependabot elutasított
> riasztásai, a nyitott kódvizsgálati riasztások és a repository biztonsági közleményei egyaránt
> nullát adtak; ezek az értékek nem bizonyítják a vizsgálók lefedettségét. A titokvizsgálat
> HTTP 404-et, a biztonsági beállítások pedig HTTP 403/404-et adtak vissza, ezért ezek
> továbbra is **NEM ELLENŐRZÖTTEK**. A nyitott PR-ekben lévő javítások nem jelentenek élő riasztáslezárást.

## Vezetői összefoglaló

**Állapot: részleges; nem biztonsági megfelelőségi igazolás.** Az audit kiindulópontja
`main` volt, ekkor: `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026. december 2.
2026. A generált fordítások és a lefordított képek kimaradtak.
A javítások leírásai az előkészített pull requestekre vonatkoznak, nem már
beolvasztott változtatásokra. `main`.

A jelenlegi specifikáció dátuma továbbra is **2026-07-28**. Számos tesztelt példa
ezt a verziót használja; nyolc tesztelt JavaScript-/és TypeScript-szerver továbbra is
a 2025-11-25-i verzióval egyeztet. Ezek örökölt kompatibilitási példák, nem a jelenlegi protokoll
implementációi.

Mindkét lapozott GitHub-pillanatkép **185 nyitott Dependabot-riasztást tartalmaz**.
Nem utasítottunk el riasztásokat, nem olvasztottunk be pull requesteket, és nem
forgattunk újra titkot. A titokvizsgálat nem volt elérhető; az üres kódvizsgálati riasztási
válasz nem bizonyítja, hogy a CodeQL lefedi a repositoryt.

| Súlyosság | Élő, előtte | Élő, utána | Helyileg, az eredeti tartományon kívülre került újak | Az auditált main ágon már tisztázott | Helyileg továbbra is érintett vagy nem frissített |
|---|---:|---:|---:|---:|---:|
| Kritikus | 21 | 21 | 4 | 2 | 15 |
| Magas | 45 | 45 | 36 | 0 | 9 |
| Közepes | 97 | 97 | 89 | 1 | 7 |
| Alacsony | 22 | 22 | 20 | 0 | 2 |
| Összesen | 185 | 185 | 149 | 3 | 33 |

Ezek **riasztáspéldányok számai**, nem egyedi sebezhetőségek. A helyi
verziótartomány-összehasonlítások nem jelentenek GitHub-feloldást, új, átfogó biztonsági
tanácsadó vizsgálatot vagy a kihasználhatóság bizonyítékát. A GitHubon látható számok mindaddig változatlanok maradnak, amíg
a karbantartók be nem olvasztják az alkalmazandó módosításokat, és a GitHub újra nem számolja a riasztásokat.

A korlátozott hozzáférésű kiegészítő jelentés tartalmazza a 185 soros riasztásjegyzéket, az eredeti
és a végleges verzió-összehasonlításokat, a tanácsadói azonosítókat, a javításcsoportokat, az egyes
akadályokat és a teljes leltárt. A hitelesített riasztások nyers exportjai és a
kitakart titokvizsgálati találatok szándékosan **nincsenek beküldve ebbe a
nyilvános repositoryba**, a [SECURITY.md](./SECURITY.md).
előírásainak megfelelően. A kiegészítő dokumentumot és a parancsok bizonyítékait az audit munkamenetével együtt őrizzük meg.

## Alapállapot

A hivatalos forrásokat ellenőriztük: **2026-12-02 UTC**. A csomag verziója nem
protokollverzió, és egy kiadási bejelentés nem bizonyítja, hogy egy minta lefordul.

| Összetevő | Megfigyelt legújabb stabil verzió | Forrás és minősítés |
|---|---|---|
| MCP-specifikáció | 2026-07-28 | [Specifikáció](https://modelcontextprotocol.io/specification), [kiadási](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog). A teljes, lapozott kiadástörténetben nem volt újabb kiadás vagy RC; a 2026-07-28-RC megelőzi a végleges kiadást. |
| Python `mcp` | 2.3.0 | [Hivatalos kiadás](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 vagy újabb. |
| TypeScript felosztott SDK | 2.4.0 | [Hivatalos kiadás](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); a client, server, core és server-legacy külön csomagok. A Node adapter kiadása 2.1.2. |
| TypeScript monolitikus `@modelcontextprotocol/sdk` | 1.32.2 | [Hivatalos kiadás](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Ne telepítsen nem létező, 2.4.0-s monolitikus SDK-t. |
| C# `ModelContextProtocol` | 2.4.0 | [Hivatalos kiadás](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). A futásidejű végrehajtás itt továbbra sem ellenőrzött. |
| Java SDK | 2.2.0 | [Hivatalos kiadás](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Hivatalos kiadás](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). A Spring AI és az alapjául szolgáló Java SDK verziószámai eltérnek. |
| Rust `rmcp` | 3.12.1 | [Hivatalos kiadás](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nincs jelen | Az auditált angol nyelvű modulokban nem találtunk nyomon követett Go-függőségi jegyzékeket. |
| MCP Inspector | 2.17.0-s kiadás | [Hivatalos kiadás](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). A beállított npm-tükör 2.16.0-t jelzett; a közzétételi megfelelőség és az Inspector 2.17.0-s verziójának futtatása **NEM ELLENŐRZÖTT**. |
| Engedélyezés | 2026-07-28 | [Hivatalos engedélyezési követelmények](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Biztonsági bevált gyakorlatok | 2026-07-28 | [Hivatalos biztonsági útmutató](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Riasztásjegyzék

A korlátozott hozzáférésű jegyzék minden élő riasztáshoz tartalmaz egy sort, feltüntetve a forrást,
a számot, a GHSA-/és CVE-azonosítót, a súlyosságot és a megadott CVSS-pontszámot, a csomagot, az ökoszisztémát, a jegyzékfájlt,
a modult, az érintett verziótartományt, a javított verziót, a függőségi kapcsolatot és hatókört,
a Dependabot PR-t, az életkort UTC-napokban, az alap- és végleges verziókat, valamint az elintézés módját.
A hiányzó mezők jelölése: **NEM ELLENŐRZÖTT**, az értékeket nem következtettük ki.

Az export a nyitott és elutasított Dependabot-riasztások, a nyitott
kódvizsgálati riasztások és a repository biztonsági közleményeinek összes oldalát tartalmazza. Mindkét pillanatkép eredménye:

| Forrás | Megfigyelt eredmény |
|---|---|
| Nyitott Dependabot-riasztások | 185: 179 npm, 2 pip, 4 Rust |
| Elutasított Dependabot-riasztások | 0 |
| Nyitott kódvizsgálati riasztások | 0; a vizsgáló engedélyezése és a nyelvek lefedettsége nem ellenőrzött |
| Nyitott titokvizsgálati riasztások | **NEM ELLENŐRZÖTT: HTTP 404**, letiltva vagy nem elérhető |
| Repository biztonsági közleményei | 0 |
| Nyitott Dependabot PR-ek | 0; nincs felülvizsgálandó vagy beolvasztandó Dependabot PR |

Három élő riasztás elavult az auditált `main` lockfile-okhoz képest. A
korlátozott hozzáférésű függelék rögzíti a pontos bizonyítékokat, és az újraszámítást javasolja a
elutasítás megfontolása `inaccurate` előtt. Ezeket nem számítjuk be a javítások közé.
A többi megoldatlan csoporthoz megneveztünk egy felelős szerepkört és egyértelmű akadályt, valamint
átmeneti enyhítő intézkedést; a repository nem jelölt ki egyéni felelőst.

### Előkészített pull requestek

| Hatókör | Pull request | Újonnan kezelt, eredeti riasztáspéldányok | Korlátok |
|---|---|---:|---|
| 02. modul, npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Mind a 12 hitelesítési teszt sikeres; ez nem jelenti az npm audit tisztaságát. |
| 03. modul, npm és kalkulátorok | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Két helykitöltő tesztparancs hibát ad; az alap host tiszta telepítését akadályozza valami; az örökölt SDK migrációja nem teljes. |
| 10. modul, laborzárolások | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Két, már javított, árva lockbejegyzést is eltávolítottunk; külső Git-/asztali műveleteket nem hajtottunk végre. |

Natív csomagkezelői feloldást használtunk. A változatlan npm-összetevők meglévő SHA512-integritási értékeit
megőriztük. A Python lockfájlok megőrzik eredeti
nyilvános artefaktum-URL-jeiket és hashértékeiket; függőségi gráfjaik megegyeznek a natív `uv`
újragenerálás eredményeivel. Szándékosan nem vezettünk be tükörspecifikus registry-URL-eket.
A 04. modulban nincs nettó függőségváltozás: a megkísérelt frissítés nem oldotta meg
a fennmaradó riasztásokat.

## Leltár

A statikus leltár **77 lehetséges minta-/labor-gyökérkönyvtárat** és **46
függőségi jegyzékfájlt** tartalmaz a 00–12. modulokban. Néhány gyökérkönyvtár átfogó
tananyag vagy beágyazott kódot tartalmazó labor; ez nem jelenti azt, hogy 77 külön futtatható
alkalmazásról van szó, vagy hogy minden kódkerítésben szereplő részletet felsoroltunk.

<!-- audit:inventory-summary -->

| Felderített típus | Lehetséges gyökérkönyvtárak |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/beágyazott kódrészletek | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

A korlátozott hozzáférésű leltár minden gyökérkönyvtárhoz tartalmazza a kért mezőket: modul, útvonal,
nyelv, deklarált futtatókörnyezet, MCP SDK-deklaráció és – ha elérhető – feloldott verzió,
említett és megfigyelt protokollverziók, átviteli jelzések, hitelesítési
felülvizsgálati állapot, tesztészlelés, README/futtatási lépések felülvizsgálati állapota és a riasztások súlyosság szerinti száma
. A kulcsszavas találatok önmagukban nem bizonyítják a megfelelő engedélyezést
vagy átviteli viselkedést.

### Rögzített verziók és kompatibilitási döntések

- A hitelesítési mintában szereplő jelenlegi, moduláris TypeScript-csomagok SDK-verziója 2.4.0;
  a jegyzékben megadott verziótartományok kompatibilisek ezzel a stabil verziócsaláddal.
- A tesztelt monolitikus SDK 1.x-es példák örökölt példák. A címkéiket addig őrizzük meg, amíg
  az importok, API-k, jegyzékek, kliensek és protokollellenőrzések együtt nem migrálnak; önmagában egy
  sikeres TypeScript-fordítás nem elegendő.
- Az esettanulmány Python- `<2` korlátozása megőrzi a Chainlit/és a Semantic Kernel
  kompatibilitását. Egy friss, korlátozott verziófeloldás sikeres volt `pip-audit`. Az eltávolítása
  az integráció kipróbálása nélkül **NEM ELLENŐRZÖTT**.
- A Rust `rmcp` 2.1.0-s deklarációi elmaradnak a stabil 3.12.1-től. A Spring
  AI 2.0.2-t használó Java-példák elmaradnak a 2.1.0-től. Az ezekkel a korlátozásokkal való kompatibilitás és a javítás
  hiányzó eszközláncokat igényel; teszteletlen főverzió-frissítést nem végeztünk.
- A C# 2.4.0-s deklarációi megfelelnek a megfigyelt SDK-alapverziónak, de a csomag-visszaállítás,
  a fordítások, a tesztek és a protokoll végrehajtása továbbra is **NEM ELLENŐRZÖTT**.
- Az Inspector függőségei régebbi és előzetes SDK-összetevőket tartalmaznak. A
  tükör eltérése miatt nem állítható, hogy az Inspector legújabb verzióját telepítettük.

A korlátozott hozzáférésű függelék tartalmazza a forrássorokhoz kötött verziórögzítések jegyzékét és a döntéseket.
A prózai említéseket nem tekintjük automatikusan kikényszerített függőségi korlátozásnak.

## A specifikációnak való megfelelés

Az alábbi állapotok a **hivatkozott bizonyítékokra**, vonatkoznak, nem a
repository minden előfordulására. A helyes dokumentáció nem azonos a futásidejű megfeleléssel.

<!-- audit:conformance -->

| Követelmény | Értékelés | Fájl/sorbizonyíték | Minősítés |
|---|---|---|---|
| Állapot nélküli mag és kérésmetaadatok | Az útmutató helyes; az örökölt kód megmaradt | `01-CoreConcepts/mcp-2026-07-28.md:73` | Hét modern Python-felderítési ellenőrzés sikeres volt; nyolc tesztelt JS-/és TS-cél továbbra is az örökölt kézfogást használja. |
| Felderítési és verzióhibák | Az útmutató és a tesztelt modern részhalmaz helyes | `01-CoreConcepts/mcp-2026-07-28.md:73` | Hét cél elutasított egy nem támogatott verziót a -32022 kóddal. |
| Útválasztási fejlécek és az eltávolított GET-/folytathatóság | Az útmutató helyes; más HTTP-példák NEM ELLENŐRZÖTTEK | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | A hitelesítési HTTP-tesztek sikeresek; nincs repository-szintű HTTP-megfelelőségi állítás. |
| MRTR bemeneti kérések és válaszok | A hibás példát kijavítottuk | `01-CoreConcepts/mcp-2026-07-28.md:106` | A példa most a method/params mezőt és egy objektumsémát használ; az InputRequiredResult érvényességét az MCP 2.3.0 típusai alapján ellenőriztük. |
| Kötelező resultType | A hiányzó magyarázatot pótoltuk; a tesztelt részhalmaz helyes | `01-CoreConcepts/mcp-2026-07-28.md:135` | Minden megfigyelt sikeres modern tesztválasz tartalmazza a complete mezőt. |
| Eltávolított ping és logging/setLevel | A hiányzó magyarázatot pótoltuk | `01-CoreConcepts/mcp-2026-07-28.md:151` | A kérésenkénti naplózási szint dokumentált; ezen metódusok hiányát nem teszteltük kimerítően. |
| Feladatok és kiterjesztések | Az útmutató helyes; a tanulmányi útmutató címkéit kijavítottuk | `01-CoreConcepts/mcp-2026-07-28.md:170` | A kísérleti Tasks-integrációkat nem hajtottuk végre teljeskörűen. |
| Gyorsítótármezők és determinisztikus listák | A hiányos magyarázatot kijavítottuk; a tesztelt részhalmazt megfigyeltük | `01-CoreConcepts/mcp-2026-07-28.md:144` | Megvizsgáltuk a modern, gyorsítótárazható tesztválaszokat; az ismételt eszközlisták sorrendje folyamatonként változatlan maradt. |
| Hiányzó erőforrás hibája: -32602 | Az útmutató helyes; a futásidejű hibák lefedettsége NEM ELLENŐRZÖTT | `01-CoreConcepts/mcp-2026-07-28.md:225` | Nem állítjuk, hogy minden szerver hiányzó erőforrást kezelő ágát teszteltük. |
| 3.14 Mintavételezés | A helyes elavulási értesítés és a helyettesítő megoldás | `03-GettingStarted/14-sampling/README.md:4` | A szolgáltató által biztosított helyettesítő hívások hitelesítő adatok nélkül NEM ELLENŐRIZHETŐK. |
| 5.4 Gyökerek | A helyes elavulási értesítés és a helyettesítő megoldás | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | A gyökerek kifejezetten nem hozzáférés-vezérlési mechanizmusok. |
| 5.6 Mintavételezés | A helyes elavulási értesítés és a helyettesítő megoldás | `05-AdvancedTopics/mcp-sampling/README.md:4` | Hangolás/a szolgáltatói példákat nem hajtották végre kimerítően. |
| Kifejezett, hívások közötti fogantyúk | Az útmutatóban helyes; a jogosultságokra vonatkozó pontosítás hozzáadva | `01-CoreConcepts/mcp-2026-07-28.md:93` | Dokumentálva van a hívó kötése, a műveletenkénti jogosultság-ellenőrzés, a lejárat és a visszavonás. |
| Gazdagép/kliens/kiszolgáló/modellterminológia | A mintában szereplő alapdefiníciók helyesek; az átfogó felülvizsgálat NEM ELLENŐRZÖTT | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | A gazdagép klienskomponenseket hoz létre; a modell szándéka önmagában nem jelent MCP-átviteli megvalósítást. |

<!-- /audit:conformance -->

Hét Python-célpont elfogadta a 2026-07-28-i felderítést, és elutasított egy nem támogatott
verziót a `-32022`; nyolc JavaScript-/és TypeScript-célpont a régi
egyenértékű megoldást egyeztette ki. Az ismételt `tools/list` kérések sorrendje stabil volt az egyes tesztelt
folyamatokon belül. Ez nem bizonyítja a példányok közötti sorrendiséget vagy az összes
megfelelőségi tesztcsomag-forgatókönyv teljesülését.

## Mintavételi eredmények

**PASS** azt jelenti alább, hogy a megnevezett ellenőrzés sikeres volt, nem pedig azt, hogy minden kért
végpontok közötti forgatókönyv sikerült. **JAVÍTVA** olyan reprodukált és kijavított
hibát jelöl. **FAIL** azt jelenti, hogy egy végrehajtott ellenőrzés sikertelen volt. **BLOKKOLVA** azt jelenti, hogy a szükséges
lefedettség hiányos. Alább következik a teljes, gyökerenkénti mátrix.

<!-- audit:sample-results -->

| Gyökér | Végrehajtott ellenőrzések | Állapot | Kiegészítő megjegyzés |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-csomag PASS | BLOKKOLVA | A build/és a telepítési ellenőrzések sikeresek voltak; a teljes mintabeli/integrációs lefedettség továbbra is hiányos |
| `03-GettingStarted/01-first-server/solution/dotnet` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/01-first-server/solution/java` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/01-first-server/solution/rust` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-csomag PASS; stdio PASS (2025-11-25) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/02-client` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/02-client/solution/dotnet` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/02-client/solution/java` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/02-client/solution/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/02-client/solution/rust` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/02-client/solution/server` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/02-client/solution/typescript` | npm-csomag PASS; stdio PASS (2025-11-25) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/03-llm-client/solution/java` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/03-llm-client/solution/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/03-llm-client/solution/rust` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-csomag PASS; stdio PASS (2025-11-25) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-csomag PASS; stdio PASS (2025-11-25) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/06-http-streaming/solution/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `03-GettingStarted/10-advanced/code/typescript` | npm-csomag FAIL | FAIL | A build sikeres volt; a deklarált teszt egy sikertelen helykitöltő |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-csomag PASS | BLOKKOLVA | A build/és a telepítési ellenőrzések sikeresek voltak; a teljes mintabeli/integrációs lefedettség továbbra is hiányos |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-csomag PASS | BLOKKOLVA | A build/és a telepítési ellenőrzések sikeresek voltak; a teljes mintabeli/integrációs lefedettség továbbra is hiányos |
| `03-GettingStarted/11-simple-auth/solution/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-csomag PASS | BLOKKOLVA | A build/és a telepítési ellenőrzések sikeresek voltak; a teljes mintabeli/integrációs lefedettség továbbra is hiányos |
| `03-GettingStarted/14-sampling/code/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/14-sampling/solution/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-csomag FAIL | FAIL | A build sikeres volt; a deklarált teszt egy sikertelen helykitöltő |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-csomag FAIL | BLOKKOLVA | A tiszta telepítést egy nem elérhető, szükséges tükörkiszolgálói csomag akadályozta |
| `03-GettingStarted/samples/csharp/src` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/samples/java/calculator` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/samples/javascript` | npm-csomag PASS; stdio PASS (2025-11-25) | JAVÍTVA | A reprodukált stdout-protokollhibát kijavították; a számtani és nullával osztási regressziós teszt sikeres |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 pytest-teszt és közvetlen protokoll-/függvényellenőrzés PASS | PASS | A Calculator stdio-ellenőrzései sikeresek; ez nem általános megfelelőségi tanúsítvány |
| `03-GettingStarted/samples/rust` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `03-GettingStarted/samples/typescript` | npm-csomag PASS; stdio PASS (2025-11-25) | JAVÍTVA | A reprodukált stdout-protokollhibát kijavították; a számtani és nullával osztási regressziós teszt sikeres |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `04-PracticalImplementation/samples/java/containerapp` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `04-PracticalImplementation/samples/javascript` | npm-csomag PASS; stdio PASS (2025-11-25) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `04-PracticalImplementation/samples/typescript` | npm-csomag PASS; stdio PASS (2025-11-25) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `05-AdvancedTopics` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `05-AdvancedTopics/mcp-oauth2-demo` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `05-AdvancedTopics/web-search-mcp` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-eset PASS | PASS | A dokumentált helyi megbízhatósági teszt sikeres volt; hosztolt szolgáltatással való integrációt nem állítunk |
| `09-CaseStudy/docs-mcp/solution/python` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOKKOLVA | A stdio smoke teszt sikeres volt; nem teljes README-/felhőalapú/HTTP-ellenőrzés |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-csomag PASS | BLOKKOLVA | A build/és a telepítési ellenőrzések sikeresek voltak; a teljes mintabeli/integrációs lefedettség továbbra is hiányos |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOKKOLVA (2026-07-28) | BLOKKOLVA | A felderítés/és az ál-időjárás teszt sikeres volt; a külső Git- és VS Code-eszközöket szándékosan nem hívták meg |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-csomag PASS | BLOKKOLVA | A build/és a telepítési ellenőrzések sikeresek voltak; a teljes mintabeli/integrációs lefedettség továbbra is hiányos |
| `11-MCPServerHandsOnLabs/00-Introduction` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `11-MCPServerHandsOnLabs/01-Architecture` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `11-MCPServerHandsOnLabs/02-Security` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `11-MCPServerHandsOnLabs/03-Setup` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `11-MCPServerHandsOnLabs/04-Database` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Futásidejű működés NEM ELLENŐRZÖTT; csak statikus leltár készült | BLOKKOLVA | A szükséges, kizárólag a README alapján végzett tiszta beállítást, a futásidejű/eszközhívásokat vagy integrációkat nem tesztelték teljes körűen |
| `11-MCPServerHandsOnLabs/06-Tools` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |
| `11-MCPServerHandsOnLabs/08-Testing` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |
| `11-MCPServerHandsOnLabs/10-Deployment` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NEM ELLENŐRZÖTT futtatókörnyezet; csak statikus leltár | BLOKKOLVA | A szükséges, tiszta, kizárólag README-alapú beállítás, a futtatókörnyezeti/eszközhívások vagy integrációk teljes körű kipróbálása nem történt meg |

<!-- /audit:sample-results -->

### Parancsok és megfigyelt kimenet

| Ellenőrzés | Parancsok | Megfigyelt bizonyíték |
|---|---|---|
| npm-projektellenőrzések | Mind a 17 projektben: `npm ci --ignore-scripts --no-audit --no-fund`, a deklarált build, valamint ahol van, a deklarált tesztek | 14 parancscsomag sikeres, 3 sikertelen. A legtöbb projektnek nincs tesztje. Az életciklus-szkriptek szándékosan le voltak tiltva, ezért ez nem jelenti minden README-beállítási eljárás szó szerinti végrehajtását. |
| Számológép-regresszió | JavaScript `npm test`; TypeScript `npm test` buildjei, majd a közös teszt futtatása | Mindkettő sikeres volt. A javítás előtt az indításkor kiírt szöveg miatt meghiúsult a JSON elemzése. Mind a négy aritmetikai eszköz és a nullával való osztás ellenőrzése megtörtént. |
| TypeScript-hitelesítés | `npm run build` és `npm test` | A build és mind a 12 teszt sikeres volt. A külső hitelesítési szolgáltatóval történő bejelentkezést nem tesztelték. |
| Python-számológép | `python -m pytest -q`; meglévő `test_calculator.py` | két pytest-teszt és közvetlen protokoll-/függvényellenőrzések sikeresek voltak. |
| Megbízhatósági oldalkiszolgáló | `python -m unittest discover` a példakönyvtárában | Hat teszt sikeres volt, többek között a hibát követő/újraindítási/és párhuzamossági esetek. |
| Stdio-protokollgyorsellenőrzés | Munkamenetenkénti `smoke-stdio.py` indítja el az egyes kiszolgálókat, és JSON-RPC-t küld | 14 SIKERES, 1 BLOKKOLT. Az eszközök felfedezését vagy a régi inicializálást, az eszközlista ismételt lekérését, az ellenőrzött, biztonságos eszközhívásokat, a közzétett erőforrás-/sablonokat és promptokat kipróbálták. A szükséges modern `resultType` és gyorsítótármezőket ellenőrizték. |
| Python-szintaxis | Az összes követett angol Python-fájl elemzése a következővel: `ast.parse` | 39 fájl elemzése sikeres volt. Ez nem bizonyítja a futásidejű helyességet. |
| Laborzár-visszaállítás | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Mindkét végleges, kanonikus zárfájl visszaállítva; egyenként 38 csomaggal. A gyorsellenőrzések ezekben a pontos laboratóriumi környezetekben futottak. |

A fejlettebb TypeScript- és MCP Apps my-app projektek lefordulnak, de a deklarált
tesztszkriptjeik sikertelenséget jelző helykitöltők. A basic-host projekt tiszta
telepítése nem fejezhető be, mert a konfigurált tükör 404-et ad egy szükséges összetevőre.
Ne hagyjuk ezeket a hibákat említés nélkül, és ne nevezzük a mintákat teljes körűen teszteltnek.

Az elkülönített auditáló eszközökben Node 24.23.0 és Python 3.13.14 futott. A gazdagépen
volt .NET-futtatókörnyezet, de .NET SDK nem; Java/Maven- vagy Rust-/Cargo-eszközkészlet sem volt.
Ezek a buildek, tesztek, natív szkennerek és élő protokoll-ellenőrzések **NEM ELLENŐRZÖTTEK**.
A megosztott gépen nem történt globális futtatókörnyezet-módosítás.

Felhőalapú kód, modellek kivezetése,/telepítési elérhetőség, Azure-
konfiguráció, élő OAuth-szolgáltatói folyamatok, adatbázis-RLS-izoláció, VS Code-
interakció és az auth-teszteken kívüli HTTP-viselkedés továbbra is **NEM ELLENŐRZÖTT**.
Nem adtak meg hitelesítő adatokat. A telepítési aliasokról nem szabad feltételezni, hogy
kanonikus modellazonosítók. Nem minden README-kódrészletet fordítottak le vagy vetettek össze
a megvalósításával, és nem adtak hozzá hiányzó gyorsellenőrzéseket minden laborhoz.

## Biztonsági megállapítások

### Tartalmi áttekintés

A [forrás biztonsági útmutatója](./02-Security/mcp-security-best-practices.md)
már tárgyalja a tokenközönség ellenőrzését, az átengedés tilalmát, a hívóhoz kötött fogantyúkat,
a legkisebb jogosultság elvét, a bemeneti határokat, az eszközdefiníciók változásait és a proxy-hozzájárulást.
Az [auth-minta](./02-Security/samples/cimd-dcr-auth/README.md) megkülönbözteti
az erőforrás-kiszolgáló ellenőrzési és az ügyfél/engedélyezési kiszolgálóval kapcsolatos felelősségeket,
a CIMD-t részesíti előnyben, dokumentálja a PKCE-t és az SSRF-védelmet, valamint JWT- és
hatókörellenőrzésekkel rendelkezik. Ezek a megfigyelések nem jelentenek minden biztonsági kódrészletre kiterjedő áttekintést.

<!-- audit:security-coverage -->

| Téma | Értékelés | Fájl/sorokra vonatkozó bizonyíték |
|---|---|---|
| OAuth 2.1 / PKCE | Jelen van a hitelesítési beállításoknál; az élő szolgáltatói folyamat NEM ELLENŐRZÖTT | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Védett erőforrás metaadatai és erőforrás-azonosítók | Jelen van a hitelesítési útmutatóban; a szolgáltatók közötti együttműködés NEM ELLENŐRZÖTT | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Közönség ellenőrzése / átengedés tilalma | Jelen van; a JWT-/és hatókörellenőrzések sikeresek az auth-mintában | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207-kibocsátó ellenőrzése | A feltételes, kibocsátó hiányára vonatkozó szabály javítva; az ügyfél böngészős folyamata NEM ELLENŐRZÖTT | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| A CIMD előnyben részesítve / A DCR elavult | Jelen van; a mechanizmus besorolását tesztelték | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Összezavart helyettes | Jelen van; a teljes proxymegvalósítás NEM ELLENŐRZÖTT | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Az engedélyezési kiszolgáló felelősségeként dokumentálva; a megvalósítás terjedelme NEM ELLENŐRZÖTT | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Munkamenet- és fogantyú-eltérítés | A fogantyúk esetében jelen van; az összes megőrzött régi munkamenet NEM ELLENŐRZÖTT | `02-Security/mcp-security-best-practices.md:56` |
| Promptinjektálás, mérgezés és rug pull támadások | Határok/a metaadatváltozások ellenőrzése jelen van; hatékonysága NEM ELLENŐRZÖTT | `02-Security/mcp-security-best-practices.md:76` |
| Legkisebb jogosultság és bemenetellenőrzés | Jelen van; ez nem bizonyítja, hogy minden beágyazott példa érvényesíti ezeket | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS-újrakötés | NEM ELLENŐRZÖTT minden HTTP-példában | `03-GettingStarted/11-simple-auth/README.md:235` |
| Titokkezelés és tokenek/PII-naplózás | Részleges szkennerlefedettség; az előzmények és az összes naplózási útvonal NEM ELLENŐRZÖTT | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID és adatbázis-RLS | Kiválasztott szövegrészek ellenőrizve; a bérlők közötti izoláció és az élő identitásfolyamat NEM ELLENŐRZÖTT | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

A javított oktatási szöveg ismerteti a feltételesen hiányzó-`iss` elutasítást,
az integritásvédett MRTR-állapotot és a jogosultság ellenőrzését minden fogantyúműveletnél.
Az adatbázis, a fejlett OAuth, az Entra ID és más nagy, beágyazott példák
továbbra is futásidejű és sorról sorra történő szemantikai felülvizsgálatot igényelnek. Nem állítjuk, hogy
minden jogosultságkezelés, shell-, SQL-, fájlútvonal-, Origin-, tokennaplózási vagy PII-kezelés
biztonságos.

### Kódfelülvizsgálati lefedettség

Az ebben a környezetben elérhető biztonsági felülvizsgálati segéd csak a módosított
fájlokat fogadta el, és elutasította az alapállapot felülvizsgálatát, mivel a kezdeti diff üres volt. Ezért
az üres diffre adott válasza **nem** jelenti az alapállapot sebezhetőségi értékelését.
Itt nem állítjuk, hogy önállóan megerősített, új, alapállapotbeli forráskód-sebezhetőséget találtunk.

| # | Súlyosság | Fájl | Sorok | Sebezhetőség | Bizonyosság |
|---|----------|------|-------|---------------|------------|

Az üres táblázat azt rögzíti, hogy **az alapállapot felülvizsgálata hiányos,**, nem azt, hogy a tárház kockázata nulla.
Az ismert függőségi riasztások teljes körűen szerepelnek a korlátozott hozzáférésű riasztási nyilvántartásban.
Az esetlegesen érzékeny forráskóddal kapcsolatos megállapításokat az MSRC-nek kell továbbítani, nem nyilvános hibajelentésekben közzétenni.

### Függőség- és titokszkennerek

| Szkenner | Eredmény | Lefedettségi korlátok |
|---|---|---|
| `npm audit --package-lock-only --json` | Mind a 17 npm-manifeszt esetében megkíséreltük; a konfigurált auditáló szolgáltatás HTTP 429-es válasza nagyrészt megakadályozta | Egy későbbi, sikeres auth-projekt-audit továbbra is megoldatlan, ismert biztonsági figyelmeztetést jelez. A közvetlen registry-hozzáférés TLS-hibával meghiúsult. A hiba nem jelenti a sebezhetőségek hiányát; az új figyelmeztetések lefedettsége továbbra sem ellenőrzött. |
| `pip-audit` | Az öt Python-manifeszt mindegyikében nincs ismert sebezhetőség/áttekintett feloldási cél | A számológép környezete, a fejlett követelmények, az esettanulmány korlátozott követelményei és mindkét pontos, befagyasztott laboratóriumi környezet. Az eszközkészlet kezdetben elavult pipjét frissítettük az elkülönített környezetben, majd ismételt auditot végeztünk. Ezek újonnan feloldott függőségek vagy a pontos környezet ellenőrzései, ahogy megjelöltük; nem az összes korábbi zárfájl szkennelése. |
| NuGet natív szkennelés | **NEM ELLENŐRZÖTT** | `dotnet list package --vulnerable --include-transitive` hiányzik a szükséges SDK. |
| OWASP dependency-check | **NEM ELLENŐRZÖTT** | Java/A Maven-eszközök hiányoznak. |
| `cargo audit` | **NEM ELLENŐRZÖTT** | Rust/A Cargo-eszközök hiányoznak. Négy Rust-riasztás továbbra is dokumentálva van. |
| `govulncheck` | Nem alkalmazható | Nem találtunk Go-manifesztet. |
| Gitleaks 8.30.1 | Három, a munkakönyvtárban talált, kitakart jelölt | A bizalmas triázs során egy nem titkos shell-helyettesítést és két lejárt dokumentációs JWT-t azonosítottak. Az aláírás érvényessége és a tokenek jelenlegi elfogadása továbbra sem ellenőrzött; egyikről sem erősítették meg, hogy élő hitelesítő adat lenne. A generált fordítások, függőségek és buildtermékek kimaradtak. A Git-előzményeket nem szkennelték. |

Az elvégzett kiegészítő szkennelések az aktív nyilvántartásban szereplőkön túl nem tártak fel megerősített, új alkalmazásszintű figyelmeztetést
továbbá. A hiányos natív szkennelések miatt ez nem
bizonyítja, hogy a GitHub minden problémát megtalált. Ha egy jelölt valódi hitelesítő adat, tekintsük
kompromittáltnak: a tulajdonosnak azonnal cserélnie kell, és döntenie kell az előzmények
átírásáról. Ne másold a tokenek értékét hibajegyekbe, PR-ekbe vagy ebbe a jelentésbe.

### A tárház biztonsági beállításai

Csak a beállításokat tekintettük át; egyiket sem módosítottuk.

| Beállítás | Megfigyelés | Javasolt intézkedés |
|---|---|---|
| Dependabot-riasztások | A 185 aktív riasztáshoz működő olvasási hozzáférés; a beállításokat lekérő végpont HTTP 404-et adott | Egy rendszergazdának meg kell erősítenie a beállításokat, és az összeolvasztások után engedélyeznie kell az újraszámítást. |
| Biztonsági frissítések | **NEM ELLENŐRZÖTT: HTTP 404** | Rendszergazdai ellenőrzés szükséges; az, hogy nincs nyitott Dependabot PR, nem bizonyítja, hogy a frissítések le vannak tiltva. |
| Verziófrissítések | Nincs követett `.github/dependabot.yml` vagy `.yaml` talált | A karbantartók felülvizsgálata után minden manifesztkönyvtárra és ökoszisztémára ki kell terjeszteni a lefedettséget. |
| CodeQL alapértelmezett beállítása/nyelvek | **NEM ELLENŐRZÖTT: HTTP 403**, rendszergazdai jogosultság szükséges; nem találtunk követett CodeQL-munkafolyamatot | Ellenőrizni kell a tényleges konfigurációt és a jelen lévő nyelvek lefedettségét. |
| Titokszkennelés/push protection | **NEM ELLENŐRZÖTT**: a riasztási végpont 404-et adott, a tárház biztonsági beállításai hiányoznak a válaszból | A rendszergazdának kell megkülönböztetnie a letiltott funkciókat a hozzáférés hiányából eredő korlátozásoktól. |
| Privát sebezhetőség-bejelentés | Az API egyértelműen a következőt adta vissza: `enabled: false` | A szabályzatról egyeztetni kell a karbantartókkal; a dokumentált bejelentési csatorna az MSRC. Jóváhagyás nélkül ne engedélyezzünk konkurens bejelentési útvonalat. |

## Dokumentációs hibák

A hivatkozásellenőrző feldolgozta **a 158 angol nyelvű Markdown-fájlt,**, és talált **599 helyi
hivatkozás-előfordulást,** valamint **601 egyedi külső célt** az új jelentés előtt.
583 meglévő helyi útvonalat és 16 hiányzó útvonalra mutató előfordulást talált. A külső
eredmények közül 530 elérhető volt, 34 HTTP 404/és 410 jelöltet GET-kéréssel megerősítettek,
27 HTTP-válasz nem volt ellenőrizhető, 9 esetben hálózati hiba történt, és 1 példa/helyi URL-jét kihagyták.
A hitelesítést igénylő vagy környezettől függő 404-es válasz nem feltétlenül jelenti azt, hogy az erőforrást megszüntették.

<!-- audit:links -->

| Forrás | Cél | Megállapítás |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Hiányzó útvonal (4 előfordulás) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Hiányzó útvonal (2 előfordulás) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Hiányzó útvonal (2 előfordulás) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Hiányzó útvonal (4 előfordulás) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Hiányzó útvonal (2 előfordulás) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Hiányzó útvonal (2 előfordulás) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; a helyettesítő NEM ELLENŐRZÖTT |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; a csere NINCS ELLENŐRIZVE |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; a csere NINCS ELLENŐRIZVE |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; a csere NINCS ELLENŐRIZVE |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; a csere NINCS ELLENŐRIZVE |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; a csere NINCS ELLENŐRIZVE |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; a csere NINCS ELLENŐRIZVE |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; a csere NINCS ELLENŐRIZVE |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; a csere NINCS ELLENŐRIZVE |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; a csere NINCS ELLENŐRIZVE |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; a csere NINCS ELLENŐRIZVE |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; a csere NINCS ELLENŐRIZVE |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; a csere NINCS ELLENŐRIZVE |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; a csere NINCS ELLENŐRIZVE |

<!-- /audit:links -->

A nyers HTML-hivatkozásokat, címsorhorgonyokat, dinamikusan generált URL-eket és a következőkben szereplő URL-eket
a kódblokkokba foglalt példákban nem ellenőriztük teljes körűen. A korlátozott hozzáférésű bizonyítékok megőrzik
az összes URL/forrásmegfeleltetését. Nem találgattunk ki csere-URL-eket pusztán azért, hogy elnémítsunk egy
ellenőrzést.

A gyökérszintű README és a tanulmányi útmutató most hivatkozik erre az auditra, és megkülönbözteti a régi
mintákat a jelenlegi SDK-elérhetőségtől. A változásnapló rögzíti ezeket a javításokat.
A két kalkulátor README-je dokumentálja a tényleges régi protokolljukat, tesztelésüket és
stderr-követelményeiket. A többi kódrészletet és a teljes tantervi táblázatot nem
egyeztettük teljes körűen minden megváltozott függőséggel.

PR #1279 a first-server, client és LLM-client TypeScript README-k minimális Node.js-verzióját
Node.js 20-ra emeli, így az a zárolt Hono adapterhez igazodik, nem pedig Node.js 18-kompatibilitást ígér.
Az érintett projektekben minden zárolt Node-verziótartomány
elfogadja a 20.0.0 verziót; ez metaadat-ellenőrzés, nem Node.js 20-on végzett futtatás.

## Prioritás szerinti javítási intézkedések

| Prioritás | Teendő | Felelős modul/szerepkör | Ráfordítás |
|---|---|---|---|
| Kritikus | Tekintsétek át és egyesítsétek a három körülhatárolt PR-t, majd kérdezzétek le újra a riasztásokat; ne feltételezzétek, hogy automatikusan lezárulnak | A 02., 03. és 10. modul karbantartói | M |
| Kritikus | Oldjátok meg a fennmaradó tanácsadói csoportokat, és ellenőrizzétek az összes érintett útvonalat; az akadályozó tényezők a korlátozott hozzáférésű nyilvántartásban találhatók | A 03., 04. és 10. modul, valamint a Rust-minta karbantartói | L |
| Magas | Bizalmasan vizsgáljátok meg a titokgyanús elemeket és a hozzáférhetetlen titokfelderítési riasztásokat; csak valódi hitelesítő adat azonosítása esetén cseréljétek le azokat | A tároló biztonsági felelőse, a hitelesítő adatok tulajdonosai | M |
| Magas | Végezzétek el az alapvető forráskód-biztonsági felülvizsgálatot, az ökoszisztémák natív vizsgálatait, a HTTP-ellenőrzéseket, a felhő-/és adatbázis-ellenőrzéseket, valamint a kizárólag README-t tartalmazó projektek tiszta telepítését | Az összes minta felelőse | L |
| Magas | Migráljátok a régi SDK-mintákat protokollszintű regressziós tesztekkel; az ellenőrzésig őrizzétek meg a kifejezett „régi” címkéket | A 03., 04., 09. és 10. modul | L |
| Közepes | Cseréljétek le a hibás helykitöltő teszteket, és adjátok hozzá a hiányzó smoke teszteket; egészítsétek ki a mintánkénti futtatási bizonyítékokat | A 03. modul és a többi laborfeladat | L |
| Közepes | Mielőtt indokolt elutasításra kerülne sor, egyeztessétek a három elavult riasztást az alapértelmezett ág függőségi gráfjaival | A tároló biztonsági adminisztrátora | S |
| Közepes | Erősítsétek meg a biztonsági beállításokat, és a karbantartók felülvizsgálata mellett egészítsétek ki a verziófrissítések lefedettségét | A tároló adminisztrátorai | M |
| Alacsony | Javítsátok a megerősített helyi hivatkozásokat, és ellenőrizzétek a külső 404-es jelöltek helyettesítőit | A 02–12. modul és a gyökérszintű navigáció | M |
| Alacsony | Az elfogadott angol nyelvű forrásváltozások egyesítése után generáljátok újra a fordításokat | A fordításautomatizálás felelősei | S |

## Emberi döntések

- Rendeljetek felelősöket a megoldatlan riasztáscsoportokhoz és a befejezetlen minták
  futtatásához; a jelentésben szereplő felelősi szerepkörök nem név szerinti kijelölések.
- Döntsétek el, hogy megtartjátok-e a régi tananyagokat, vagy finanszírozzátok a teljes körűen ellenőrzött SDK-migrációkat.
- Állítsátok vissza a hozzáférést a nem elérhető, javított artefaktumokhoz, vagy válasszatok támogatott
  helyettesítőket kompatibilitási felülvizsgálat után. Ne kerüljétek meg a tanúsítvány-ellenőrzéseket.
- A riasztások elutasításáról csak a korlátozott hozzáférésű alkalmazhatósági
  bizonyítékok megvizsgálása után döntsetek; itt ilyenre nem került sor.
- Ha bármelyik titokgyanús elem valódi, cseréljétek le, és döntsétek el, szükséges-e az előzmények
  átírása. Nem kíséreltünk meg hitelesítőadat-cserét vagy az előzményeket módosító műveletet.
- Egy adminisztrátor ellenőrizze a hozzáférhetetlen vizsgálói beállításokat, és döntse el, hogy
  az MSRC irányelvei szerint szándékosan van-e letiltva a privát jelentéskészítés.
- Biztosítsatok jóváhagyott felhő-/és adatbázisteszt-környezeteket, valamint hitelesítő adatokat
  biztonságos csatornákon a fennmaradó éles ellenőrzésekhez.

## Bizonyítékok és értékelés

Az auditmunkamenet megőrzi az időbélyeggel ellátott, előtte és/utána készült riasztásexportokat, API-hibákat,
hivatalos kiadási metaadatokat, leltár- és rögzítési JSON-fájlokat, npm-parancsok naplóit,
`pip-audit` kimeneteit, a pontos stdio-kérésellenőrzési eredményeket, a hivatkozások eredményeit és egy
kitakart Gitleaks-jelentést. A korlátozott hozzáférésű kiegészítő ezekre az artefaktumokra hivatkozik
anélkül, hogy hitelesítő adatokat vagy nyers, hitelesített biztonsági rekordokat rögzítene.

**Részben felel meg a legújabb MCP-specifikációnak. Minden minta működik:
nem igazolt. Biztonságos: nem igazolt.** Az alapverzió naprakész, és
kijavítottunk bizonyos oktatási és kalkulátorhibákat, de a megfigyelt nyolc
szerver továbbra is egy régi protokollt használ, és a végrehajtásra, valamint a biztonságra vonatkozó jelentős/lefedettség
nem ellenőrzött. Az utolsó éles lekérdezésben továbbra is **185 nyitott Dependabot-riasztás szerepel:
21 kritikus, 45 magas, 97 közepes és 22 alacsony súlyosságú**. Három PR az eredeti
riasztáspéldányok közül 149-et újonnan a jelentett tartományokon kívülre helyez helyben; három másik éles riasztás
az auditált main ágban már korábban is megoldott volt, 33 pedig helyben továbbra is érintett vagy nincs orvosolva
A titokfelderítési riasztások száma ismeretlen, nem nulla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->