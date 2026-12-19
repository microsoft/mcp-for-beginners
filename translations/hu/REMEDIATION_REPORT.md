<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP-tanterv helyreállítási jelentés

## Összegzés és hatókör

**Az állapot 2026. december 3-án frissítve, az alábbiak alapján: `main` az
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Az alább ismertetett migrációs PR-ek
(#1277-től #1302) és a kezdői útvonal PR-jei (#1318-tól #1332) számúak
beolvasztva ide: `main`; az állapot ellenőrzésekor nem volt nyitva más PR. Az első féltől származó
példák az MCP-t célozzák `2026-07-28`; az alábbi hatókörökhöz natív, offline futtatási bizonyíték tartozik
hatókörökkel. Ez **nem biztonsági engedély, és nem jelenti az összes
SDK, telepítés, külső integráció vagy dokumentációs kódrészlet tanúsítását**.

Az eredeti audit kiindulási revíziója: `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Az
összevont forrásellenőrzési revízió:
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Az alábbi modulonkénti bizonyítékokat
ezekhez a beolvasztás előtti revíziókhoz viszonyítva **rögzítettük**; a jelenlegi
hosztolt bizonyíték itt található: [CI, frissítési lefedettség és
reprodukálás](#ci-update-coverage-and-reproduction). Ez a jelentés felülírja a dátummal ellátott
korábbi audit migrációs állapotra vonatkozó állításait [korábbi audit](AUDIT_REPORT.md); az
eredeti eredményeit nem írja át.

A **00–12. modulokra** kiterjed a lefedettség. A generált `translations/` és a
`translated_images/` fájlokat nem módosítottuk, és nem számítottuk első féltől származó programoknak.
A hitelesített biztonsági exportok nyers adatai, a teljes riasztási nyilvántartás, a forráskód biztonsági
bizonyítékai és a részletes parancsnaplók korlátozott hozzáférésű munkamenet-artefaktumokban maradnak, nem ebben a nyilvános
tárházban.

## Hivatalos alapállapot

Hivatalos kiadási/specifikációs forrásokat ellenőriztük 2026. december 2–3-án. A
teljes specifikációs kiadási előzmény nem tartalmazott újabb stabil verziót vagy
újabb RC-t. A régebbi `2026-07-28-RC` nem a végleges revízió.

| Összetevő                            | Megfigyelt célverzió                                          | Hivatalos bizonyíték                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, végleges                                      | [Specifikáció][spec], [kiadási][spec-release], [változásnapló][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Kiadás][python-release]                                                                  |
| TypeScript SDK                       | Moduláris kliens/szerver/mag `2.4.0`; Node-adapter `2.1.2` | [Kiadás][typescript-release]                                                              |
| Régi, monolitikus TypeScript-csomag | `@modelcontextprotocol/sdk` kiadás `1.32.2`             | [Kiadás][legacy-typescript-release]; nem monolitikus SDK `2.4.0`                         |
| C## SDK                               | `ModelContextProtocol` `2.4.0`                           | [Kiadás][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Kiadás][rust-release]                                                                    |
| Go                                   | Nem alkalmazható                                           | Nincs nyomon követett Go-forrás vagy `go.mod` az érintett körben                                                  |
| MCP Inspector                        | Hivatalos forráskiadás `2.17.0`                         | [Kiadás][inspector-release]; forrásból történő futtatás, nem sikeres telepítés npm-artefaktumból |
| Biztonsági / engedélyezési             | revízió `2026-07-28`                                    | [Biztonsági útmutató][security-spec], [engedélyezés][authorization-spec]                    |

Tesztelt eszközláncok: Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
futtatókörnyezet `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`és Rust `1.100.1`.
Ezek **tesztelt verziók**, nem bizonyítják, hogy az összes deklarált minimális futtatókörnyezet
működik. Az eszközöket és környezeteket elkülönítettük; nem módosítottunk globális futtatókörnyezeteket, hitelesítő adatokat,
biztonsági beállításokat vagy tanúsítvány-ellenőrzést.

## Korábbi biztonsági riasztási pillanatkép és helyi alkalmazhatóság

> **Korábbi pillanatkép, nem a riasztások aktuális állapota.** Az ebben a szakaszban található összes adatot
> 2026. december 3-án, körülbelül 02:00 és 02:32 UTC között gyűjtöttük, még a
> migrációs PR-ek beolvasztása előtt. A jelentéshez nem kérdeztük le újra az aktuális riasztási állapotot, ezért
> arról itt nem teszünk állítást. A beolvasztott módosítások nem bizonyítják, hogy bármelyik
> GitHub-riasztás lezárult. Egy jogosult karbantartónak ellenőriznie kell a Security
> lapot, és újra le kell futtatnia a lapozott lekérdezéseket (lásd: [a kezelő további
> teendői](#documentation-and-remaining-operator-work)).

A végső, lapozott API-lekérdezés **2026. december 3-án, körülbelül 02:00
UTC-kor**, kezdetben ugyanazt a **185 rekordazonosítót** adta vissza, mint az eredeti
lekérdezés. Minden oldalt begyűjtöttünk. Fontos, hogy a lekérdezési végpont
`state=open` egy olyan rekordot is **tartalmazott, amelyet már október 23-án javítottként jelöltek**. . Egy
független, ismételt lekérdezés is megerősítette ezt az eltérést. A tényleges rekordállapotok alapján
a számítás szerint **184 nyitott riasztás volt**, nem 185. A korábbi exportot megőriztük
a javított rekord csendes törlése nélkül. Egy végső lekérdezés **02:32 UTC-kor**
182 nyitott rekordot **és a már javított rekordot adta vissza**. A különálló
API-lekérdezések megerősítették, hogy a másik két, az alapállapotban elavult kritikus rekord 02:28-kor javítottá vált
. Egyik lezárást sem tulajdonítjuk a migrációs PR-eknek, amelyek akkor még
nem voltak beolvasztva.

| Súlyosság  | Korábban nyitott | Végül nyitott | Helyileg újonnan az eredeti tartományon kívülre került | Az audit során javítottá vált, az alapállapotban elavult | Helyileg továbbra is az eredeti tartományba esik |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritikus  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Magas      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Közepes    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Alacsony       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Összesen** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Ezek **riasztáspéldányok darabszámai**, nem egyedi tanácsok vagy bizonyított kihasználási
útvonalak. Az egyeztetés minden tanács által megadott tartományt összevetett az eredeti
és a véglegesített integrációs lockfile-okkal:

- **75** példány esetében a csomagok az eredeti tartományon kívülre kerültek.
- **98** példány csomagjai hiányoznak az újragenerált függőségi fákból.
- **9** példány eltávolított, elavult, beágyazott függőségi jegyzékekhez kapcsolódik.
- **Kezdetben nyitott rekordból kettő** már az alapállapotban is rendben volt, és
  a GitHub a pillanatkép készítése közben javítottként jelölte meg.
- **Egy további, javított rekord** szintén már az alapállapotban is rendben volt.

A hiány önmagában nem teszteredmény: a helyettesítő programokra vonatkozó bizonyítékokat külön rögzítettük
. A tartományok helyi összehasonlítása nem jelenti az összes tanács friss újbóli vizsgálatát, a riasztások
elutasítását vagy GitHub általi lezárását. A leküldéskor megjelenő figyelmeztető számlálók a megfelelő
tényleges nyitott állapotokkal egyeztek, nem a szűretlen visszaadott sorok számával.

| Forrás vagy beállítás                  | Megfigyelt eredmény ((pillanatkép))                   | Hátralévő teendő                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Nyitott Dependabot-riasztások / elutasított        | `182` / `0`; egy további javított rekord is visszaérkezett | Futtassák újra a lapozott lekérdezést, és ellenőrizzék az állapotokat most, hogy a PR-eket beolvasztották                  |
| Kódelemzési nyitott riasztások          | `0`                                          | Üres lista alapján ne következtessenek a szkenner teljes konfigurációjára                            |
| A tárházra vonatkozó tanácsok              | `0`                                          | Nem bizonyítja a fel nem tárt hibák hiányát                                               |
| Titokfelderítési riasztások             | **NEM ELLENŐRZÖTT**, HTTP `404`                   | A rendszergazdának kell megkülönböztetnie a hozzáférés hiányát a szkennelés letiltásától                  |
| Nyitott, Dependabot által létrehozott PR-ek       | `0`                                          | A javítási PR-eket kézzel készítettük elő, nem a bot hozta létre őket                                   |
| CodeQL alapértelmezett konfigurációjú beállítása | **NEM ELLENŐRZÖTT**, HTTP `403`                   | A rendszergazdának ellenőriznie kell a tényleges beállításokat                                             |
| Biztonsági frissítések / riasztási beállítások | **NEM ELLENŐRZÖTT**, HTTP `404`                   | Nem módosítottunk beállításokat                                                                  |
| Privát jelentés                  | Az API ezt adta vissza: `enabled: false`                | Kövesse a [SECURITY.md](SECURITY.md) és az MSRC útmutatását; jóváhagyás nélkül ne engedélyezzen alternatívát |

A privát **185 soros riasztási nyilvántartás** megőrzi mind a 182 rekordot, amely a pillanatkép készítésekor nyitott volt,
valamint a három, az alapállapotban már javított rekordot. Tartalmazza a forrás/azonosítóját,
a GHSA- és/CVE-azonosítót, a CVSS-adatokat, a csomag/ökoszisztémáját, a jegyzéket és az alapállapot sorait, a mintát, az érintett
tartományt, az első javított verziót, a függőségi kapcsolatot, a bot által létrehozott PR állapotát, az UTC szerinti kort,
az alapállapotot,/az aktuális verziókat, a GitHub állapotát, a javítási csoportot és az intézkedést. A hiányzó API-adatokat kifejezetten
NEM ELLENŐRZÖTT **értékkel jelöljük. A három, az alapállapotban már javított bejegyzést nem**. tulajdonítjuk ezeknek a módosításoknak
és nem utasítottuk el őket. A jelenlegi lezárások egyikét sem tulajdonítjuk
ennek a munkának.

### Függőség-helyreállítási csoportok

Az alábbi nyolc PR-t mind beolvasztottuk ide: `main` 2026. december 3-án.

| Hatókör                     | Az eredeti példányok közül újonnan kezelt | Biztonsági PR     | Aktuális migráció |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| 02. modul                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| 03. modul, a Rusttal együtt |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| 04. modul                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| 10. modul                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

A 04. modul teljes migrációja (#1301) lecseréli a minimális, örökölt függőség
frissítését (#1282); mindkettőt beolvasztottuk. A példányszámok az eredeti tartományok
egyeztetései, amelyeket a fenti pillanatkép rögzít; nem az aktuális riasztások számai.

## Migrációs és natív futtatási nyomkövető

A táblázatban szereplő összes PR-t beolvasztottuk ide: `main` (2026. december 3-án). A helyi
bizonyítékokat az egyes PR-ek beolvasztás előtti forrásán rögzítettük, nem a `main`később
hosztolt futtatás a `main` részben, az alábbi helyen található leírás szerint: [CI, frissítési lefedettség és
reprodukálás](#ci-update-coverage-and-reproduction). **azt jelenti, hogy a megnevezett** helyi ellenőrzés a rögzített forrásverzión sikeres volt. A szolgáltatókat helyettesítő tesztobjektumok az SDK-integrációt ellenőrzik,
de nem bizonyítják az éles szolgáltatói hozzáférést. A megosztott tesztkészleteket és az átfedő
natív
Inspector-ellenőrzéseket nem szabad összeadni független alkalmazásszámként./Natív
Inspector-ellenőrzések nem adhatók össze független alkalmazásszámként.

| Modul | Művelet és bizonyíték                                                                                                                                                                                                                   | Beolvasztott PR       | Kifejezett korlátozás                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Javított gazdagép/kliens/modellbeli szerepek, felderítés, MRTR, föderáció és adatkezelési állítások; négy helyi hivatkozás és a korlátozott Markdown-lint sikeres                                                                                           | [#1293][pr1293] | Három diagram forrását ellenőriztük, renderelés nélkül                                                                                  |
| 01     | A kitalált/elavult, négy nyelvhez tartozó API-k helyett újak; a C#/Java-fordítás, a Python/JS-betöltés/szintaxisellenőrzése sikeres; 36 korlátozott, valódi vezetéken végrehajtott üzenetváltás; végső JSON-séma-ellenőrzések                                                                                | [#1302][pr1302] | A beágyazott példákat külön teszteltük; a teljes upstream megfelelőség nincs tanúsítva                                                    |
| 02     | Aktuális OAuth/biztonsági tanulságok és védett, hivatalos SDK-minta; tiszta npm-telepítés/build, 21 teszt, külön védett Inspector-listázás/két hívása                                                                                      | [#1284][pr1284] | Böngésző/szolgáltató/CIMD/felhőintegráció és a végső tanácsfrissítés ellenőrzése még nem történt meg                                          |
| 03     | Mind a 14 npm-gyökér visszaállítása; 13 build, valamint JS-szintaxisellenőrzés, hat célzott tesztkészlet és 14 központi protokollellenőrzés; hét .NET-build/megosztott füstteszt; hat Java-gyökér/19 teszt; hat natív Rust-csoport; 46 Python-ellenőrzés                              | [#1289][pr1289] | Egy Python gyermekfolyamat-indítási időtúllépés történt; a változatlan, teljes ismételt futtatás sikeres volt; éles modellek/azonossága/szerkesztő/telepítése nem ellenőrzött |
| 04     | JS/TS négy valódi protokollteszt; Python/lapozás öt teszttel és mindkét dokumentált klienssel; önálló .NET- és Aspire által kezelt HTTP-füstteszt; három Java-teszt és tiszta verify; nyolc Inspector-művelet                                | [#1301][pr1301] | A befejezési adatokat kifejezetten szimuláltuk; a felhőtelepítés és a végső npm-audit frissítése nem ellenőrzött                              |
| 05     | Az örökölt kerülőutakat kifejezett, aktuális folyamatokkal, a szolgáltatók által kezelt hívásokkal és végrehajtható példákkal váltottuk fel; 31 Python-ellenőrzés, négy Java-teszt, offline notebook-ellenőrzések és öt Inspector-művelet                                      | [#1285][pr1285] | Éles Azure/Foundry/keresési/közvetítők/minősége és az NVD-vizsgálat nem ellenőrzött                                                             |
| 06     | A kitalált, szabványos könyvtári/hozzájárulási API-kat korlátozott, valódi CSV-szerverrel váltottuk fel; hat teszt, dokumentált kliens és Inspector-listázás/és szűrőhívás sikeres                                                                                   | [#1296][pr1296] | Nincs URL- vagy/fájlhozzáférés; a közzététel és más platformok nem ellenőrzöttek                                                                 |
| 07     | Nem támogatott API-k lecserélése/statisztikák/megfelelőségi állítások három szintetikus, forrásalapú forgatókönyvre; kilenc teszt, kliens és Inspector-lista/decimális veszteség nélküli hívás sikeres                                                                  | [#1298][pr1298] | Nincs klinikai érvényesség vagy élő EHR/pénzügyi/szolgáltatói igény; a külső szerver revíziótámogatása nincs ellenőrizve                          |
| 08     | A hiányos pszeudokódot aktuális dokumentumkeresésre és kliens-munkafolyamatra cseréltük; hét új teszt, hat megtartott SQLite-oldalkocsi-teszt és Inspector-lista/a keresési hívás sikeres                                                               | [#1297][pr1297] | Az oldalkocsi egy szokásos Python-segédeszköz, nem MCP-végpont                                                                     |
| 09     | A Chainlit/Semantic Kernel `mcp<2` akadály eltávolítva; aktuális helyi stdio/HTTP-alapértelmezés és korlátozott tanulási terv CLI; 11 unittest-ellenőrzés, fordítás és dokumentált parancsok sikeresek                                                           | [#1286][pr1286] | A nyilvános Learn-végpont elutasította a modern felderítést; az opcionális, kifejezett örökölt együttműködési mód különálló                        |
| 10     | Az aktuális SDK-laborok egységesítése és az elavult, csomagolt Inspector-fák eltávolítása; 17 teszt hash-rögzített pip- és befagyasztott uv-környezetben; valódi figyelők, Chromium, ideiglenes Git és rögzített szerkesztőindítás; CLI- és tényleges Inspector GUI-bizonyíték | [#1290][pr1290] | Élő következtetés, hitelesített Toolkit/Copilot felhasználói felület, külső klón és tényleges szerkesztő-GUI nincs ellenőrizve                             |
| 11     | Egyetlen kanonikus adatbázis/RAG-alkalmazás a 13 leckéhez; 39 teszt sikeres, egy élőadatbázis-teszt kihagyva; tényleges felderítési regressziós és Inspector-eszközellenőrzések                                                                                 | [#1283][pr1283] | Élő PostgreSQL/Az RLS, az identitás, a beágyazások, a telepítés és a terhelés nincs ellenőrizve                                                     |
| 12     | Az eszközbeállítás és a kompatibilitás javítása/biztonsági határok; a helyi és külső célpontok tesztje sikeres; a meglévő kalkulátor- és nyers modern ellenőrzések sikeresek                                                                                   | [#1288][pr1288] | Az aktuális alkalmazás felhasználói felülete/OAuth/a felhőlépések nem kerültek végrehajtásra                                                                                 |

A korlátozott aktuális leltár kiegészíti az eredeti 77 jelölt gyökérkönyvtárat
az újonnan bevezetett megosztott tesztcsomagokkal és lecserélt példákkal. Külön rögzíti
a deklarált függőségeket a tesztelt futtatókörnyezetektől és a megfigyelt protokollszintű
viselkedéstől. A dokumentációs leckék, összesített gyökérkönyvtárak, jegyzetfüzetek, segédeszközök, kliensek és
eltávolított indítócsomagok nem szerepelnek önállóan futó szerverként.
Az aktuális SDK-deklarációk és zárolófájlok megmaradnak, hogy reprodukálható legyen az összevetés
a rögzített natív bizonyítékokkal; ezek nem jelentenek állandó kompatibilitási garanciát. A
09-es modul alapértelmezésének régi `mcp<2` korlátozását eltávolítottuk. Egyetlen megtartott deklaráció sem
akadályozza az eredeti riasztási tartományok javítását; ez a következtetés nem helyettesíti
az elakadt, új biztonsági tanácsadói ellenőrzéseket. A korlátozott hozzáférésű pin-döntési leltár
megkülönbözteti a tényleges SDK-deklarációkat az olyan széles keresési találatoktól, amelyek projektnevekre vagy
tulajdonságokra vonatkoznak.

## A protokollra és biztonsági útmutatásra vonatkozó változások

| Követelmény             | Megvalósítva vagy tesztelve                                                                                                             | Korlát                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Állapot nélküli mag          | Tényleges felderítés; kérés `_meta`, szerverazonosító, teljes eredmények; nincs örökölt kézfogás/munkamenet-fejléc a tesztelt modern útvonalakon        | Nem teljes körű upstream SDK-megfelelőségi tesztcsomag                                                            |
| Átvitel               | Natív stdio- és Streamable HTTP-kliensek/szerverek; modern HTTP-útválasztás/eredmény-ellenőrzések                                                  | Az éles proxy, böngésző, telepítés és eredetkezelési irányelvek környezetfüggő ellenőrzést igényelnek              |
| MRTR                    | A tényleges kliens által feloldott bemenetek/szolgáltatói integráció, típusos válaszok és védett állapot az alkalmazható mintákban                 | Az integritás nem jelent egyszeri felhasználást vagy hatás-idempotenciát; a pontosan engedélyezett ismételt kérés újra kiválthat egy hatást |
| Felderítési bizonyíték      | A Python-kliensek kifejezetten elküldik a felderítést, ellenőrzik `DiscoverResult`-t, majd alkalmazzák                                                   | A kényszerített mód `discover()` önmagában szintetikus, gyorsítótárazott adatot adhat vissza, és nem bizonyíték a protokollszintű működésre                       |
| Eredmény/gyorsítótárazási viselkedés   | A nyers ellenőrzések lefedik a `resultType`-t, a gyorsítótármezőket, a szerverazonosítót, a determinisztikus listázást és az érvénytelen/hiányzó bemeneteket a megnevezett tesztcsomagokban       | Az Inspector normalizálása nem bizonyíték minden nyers mezőre                                                 |
| Lapozás              | Változtathatatlan, 12 erőforrásból álló katalógus, négy elemes oldalak, kurzor-ellenőrzés, olvasható bejegyzések és elavult/érvénytelen kurzorhibák                  | Nincs állítás az éles, több íróra kiterjedő pillanatkép-szemantikáról                                                      |
| Elavult funkciók     | Mintavételezés/Gyökerek/Naplózási különbségek, aktuális helyettesítők, opcionális feliratkozások/a folyamatjelzés és a Tasks-bővítmény címkézése                | Nincs állítás arról, hogy minden opcionális bővítményt telepítettek vagy teszteltek                                            |
| OAuth és jogosultságkezelés | Erőforrás-kiszolgáló és kliens/szolgáltatói felelősségi körök, célközönség/kiállító/hatókör-ellenőrzések, tokenek továbbadása nélkül, CIMD/PKCE/SSRF-útmutatás | Az interaktív kiállítóintegráció és az éles, több-bérlős vezérlők nincsenek ellenőrizve                              |
| Bizalom és mellékhatások  | Hívóhoz kötött jogosultságkezelés, korlátozott bemenetek, minimális jogosultság, nem megbízható eszköztartalom és egyeztetési útmutatás                      | Nincs általános állítás arról, hogy a handle-ök, annotációk vagy tartalomszűrők érvényesítik a jogosultságkezelést                         |

A követett forráskódon végzett, elavult mintákat kereső vizsgálat **19** találatot hozott; ezeket osztályoztuk, nem pedig
vakon eltávolítottuk: négy érvényes C# stdio-builder-hívás, hat állítás arról, hogy
nincsenek munkamenet-fejlécek, egy beágyazott MRTR-mintavételezési metódusra vonatkozó állítás, egy RSA
kulcsgenerátor-inicializálás, valamint a következők hét használata:/az SDK osztályának tesztjei. Ezek nem bizonyítják az örökölt protokollszintű viselkedést. A korábbi összehasonlítások, `ClientSession`
kifejezett külső kompatibilitási módok, CLI-aliasok és az elavult funkciók
magyarázatai szándékosan meg vannak jelölve.
Azok az elavult funkciókat bemutató magyarázatok szándékosan meg vannak jelölve.

A módosított, éles bizalmi határok független, célzott statikus felülvizsgálata
azt jelentette, hogy **az általa vizsgált körben nem talált új, nagy bizonyossággal azonosított forráskód-sebezhetőséget
a vizsgált körben**. Ez nem jelentett teljes alapverzióra kiterjedő, futásidejű, függőségi, telepítési vagy formális
biztonsági értékelést. A korlátozott bizonyítékanyag megőrzi az SDK szélső eseteire vonatkozó korlátokat; nem
tettünk közzé érzékeny megállapítást nyilvános biztonsági közleményként.

## Vizsgálati bizonyítékok és hiányosságok

| Ellenőrzés                           | Aktuális bizonyíték                                                                                                              | Minősítés                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Eredeti GitHub-riasztási tartományok    | Az eredeti 185 azonosító mindegyikét egyeztettük a december 3-i pillanatfelvétel alapján: 182 nyitott, három már az alapverzióban javított; helyben 182-t újonnan tisztáztunk       | Múltbeli állapot, nem az aktuális riasztási állapot; nem terjed ki új biztonsági tanácsadói közleményekre, és ez a munka nem kapott jóváírást élő lezárásként         |
| npm-auditok                      | Több, meghatározott körre korlátozott audit sikeres volt; több végső frissítés HTTP `429`hibával tért vissza; a közvetlen végpont TLS-hibáit megőriztük            | **NEM IGAZOLT** ahol hiba történt; a korábbi, kizárólag biztonsági célú függőségi gráfok nem a modern migráció auditjának eredményei             |
| NuGet                           | Tizenkét projekten végzett vizsgálat nem talált ismert sebezhetőséget a lefordított tulajdonosi ellenőrzésekben                                           | Nem bizonyítja az alkalmazásbiztonság egészét                                                                        |
| Cargo                           | Hat natív audit sikeres volt a javítások után; a tájékoztató jellegű karbantartási figyelmeztetések megmaradtak                                       | A biztonsági tanácsadói egyezések és a GitHub-riasztási példányok száma különböző mérőszámok                                     |
| Java dependency-check           | NVD-adatbázis/Az API-hozzáférés nem teljes                                                                                            | **NEM IGAZOLT**, nem tiszta vizsgálat                                                                             |
| Python                          | A korábbi natív audit bizonyítékai megmaradtak; az új, rögzített környezetek visszaállítása és tesztelése sikeres `pip check`                                  | A függőségek konzisztenciája nem sebezhetőségvizsgálat; a korábbi eredmények nem tanúsítják minden végső környezetet |
| Az Inspector opcionális forráskódú összeállítása | A 10-es modul kifejezett felülbírálásai: a gyökér, a webes és az indító auditja nulla találatot adott; a külön CLI-alprojekt frissítése TLS `429`/hiba miatt meghiúsult | A forráskiadás, az npm-közzététel, a CLI, a GUI és a teljes fa vizsgálata különálló állítások                           |
| CodeQL                          | A 03-as modul PR-ellenőrzései öt nyelvi elemzést teljesítettek; a [`main` futtatás a következő napon `5fea3b7`][main-codeql] mind a hat ellenőrzést teljesítette (Actions-t ad hozzá)   | A megfigyelt futások nem bizonyítják a teljes adattár konfigurációját; az alapértelmezett beállítás **NEM IGAZOLT**       |
| Titkok                         | A végső, kitakart munkafakönyvtár-vizsgálat egy változatlan, lejárt labor-JWT-t talált; megerősített, élő hitelesítő adatot nem; az API nem volt elérhető         | Nem igazolja, hogy a hitelesítő adatok érvényesek-e, és nem teljes előzményvizsgálat; nem történt rotáció vagy előzmény-átírás                      |

Az Inspector CLI-ellenőrzései a hivatalos forráskód-commitot használták
`2069a1a4d8c777360621f4c90c04017012bd5fae`. A verzió `2.17.0` végrehajtását
az adott forrásból állapítottuk meg. Az npm-közzététellel való egyezés nem volt ellenőrizhető.
A 10-es modul szűk körű, reprodukálható, opcionális eszközfelülbírálásokat és külön
GUI-bizonyítékot dokumentál; ezek az eredmények nem tanúsítják a máshol használt, érintetlen CLI-fát.

## CI, frissítési lefedettség és reprodukálhatóság

[A PR #1281][pr1281] útvonal-szűrt natív ellenőrzést, jegyzékfelderítést,
megosztott tesztcsomag-függőségi éleket és Dependabot-lefedettséget adott hozzá. A változtatás beolvadt a
`main`.

### Aktuális, hosztolt bizonyíték a következő napon `main`

A következő időpontban: `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`amely tartalmazza az összes
migrációs és kezdői útvonalhoz kapcsolódó PR-t:

- A [mintavizsgálati futtatás][main-ci] (push-eseményre indult; a [munkafolyamat
  definíciója](.github/workflows/samples-ci.yml)) **sikeres volt: mind a 29 feladatból 29
  sikeresen lefutott**. Ezek közé tartozott a kiválasztási feladat és **28 natív végrehajtási egység**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet és 9 pip). Egyiket sem hagyták ki.
- A [CodeQL-futtatás][main-codeql] mind a **hat** elemzési feladatot teljesítette: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin és C#. A GitHub eseményt így jelentette:
  az eseménytípusa `dynamic`; az effektív, alapértelmezett beállítás
  **NEM IGAZOLT** (lásd [a beállításokat tartalmazó táblázatot](#historical-security-alert-snapshot-and-local-applicability)).
- Az ugyanazon a commiton végzett helyi újrafuttatás sikeres volt **50** infrastruktúra-regresszió
  (az alábbi korábbi pillanatfelvétel 49-et rögzített). A teljes kiválasztási jelentés ismét
  felderített **71** ökoszisztémához tartozó/könyvtárbejegyzést, amelyek a **99** követett
  jegyzék- és zárolófájlokat, **28** végrehajtható egységeket és **43** megosztott tesztcsomaggal lefedett tagokat tartalmaznak.
  A kezdői útvonalat érintő későbbi PR-ek többnyire dokumentációs változtatások, de közülük négy

főként dokumentációt módosított; négy azonban
(#1323, #1325, #1329 és #1332) jegyzetfüzeteket, kódot vagy teszteket is módosított, továbbá
a PR #1332 módosította a mintajegyzéket. Ezek a módosítások a modul
követőjének beolvadás előtti bizonyítékai után történtek; a sikeres, hosztolt futtatás a következő commiton `main` ezeket is lefedi.
Ez a futtatás nem bizonyítja az élő szolgáltatói hozzáférést, a grafikus eszközök vagy a
segítő technológiák viselkedését, a Windows tokenfájljainak adatvédelmét, illetve az összes beágyazott
dokumentációs példát.
A 00., 01. és 12. modulhoz nincs hosztolt végrehajtási egység; ezek bizonyítékai a
fent rögzített korábbi helyi és beágyazott ellenőrzések, nem a hosztolt mátrix.

### Történeti, beolvadás előtti bizonyítékok

A korábbi integrált forráskód-pillanatfelvételben (`a76d99d1…`):

- **77** az eredeti auditjelöltek besorolása kifejezetten megmaradt.
- **71** felderített ökoszisztémához tartozó/könyvtárbejegyzés fedi le a **99** követett jegyzék-
  és zárolófájlokat.
- **28** A natív végrehajtási egységek lefedik önmagukat és **43** a megosztott tesztcsomag
  tagjait; a 71 bejegyzés egyikét sem hagytuk ki észrevétlenül.
- **49** Az infrastruktúra-regressziók sikeresek voltak, beleértve a tényleges Dependabot-YAML-
  lefedettséget, az önálló kliens/lapozását,/a segédeszköz útválasztását és a követett megoldás
  útvonalait.
- Az újragenerált statikus leltár a következőt találta: **72** függőségi deklarációt és
  feldolgozott **96** Python-fájlt. A szintaktikai feldolgozás nem programvégrehajtás.

A számok különböző, egyértelműen meghatározott nevezőket használnak. Egy megosztott tesztcsomag nem ismétlődik
minden éles projektnél. A Markdownba ágyazott példákat nem hajtja végre mind a
munkafolyamat; az 01-es modul különálló, négy nyelvre kiterjedő bizonyítékát nem szabad
hosztolt mátrixlefedettségként feltüntetni.

Az egységenkénti pontos telepítési,/összeállítási és/tesztparancs-argumentumlistákat a következő helyen tartjuk karban:
[a mintajegyzékben](../../.github/samples.json) és itt magyarázzuk el:
[a futtató dokumentációjában](.github/scripts/README.md). A hiányzó parancsok, a nem nulla
kilépési kódok és az üres tesztfelderítés hibát okoznak, nem kihagyást.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

A fenti parancs helyi kiválasztási jelentést készít; a generált naplókat vagy hitelesített exportokat ne commitold
vagy hitelesített exportokat ne commitolj. A Python-szintaxis fordítása nem csomag-összeállítás,
és a sikeres kiválasztó nem jelent sikeres alkalmazásmátrixot.

Az [első integrációs futtatás][initial-ci] hibás, 04-es modulhoz tartozó megoldásútvonalon bukott el
és hiányoztak a korábbi 08-as modul/10-es jegyzékfájljai. Ez utóbbiakat
a migrációik biztosították. A második futtatás megerősítette a megoldásútvonal hibáját. Ezt
a PR-ben javítottuk #1281; a regressziós teszt a javítás előtt meghiúsul. A
második futtatás további 28 feladata sikeres volt, köztük a 08-as modul/10-es moduljához tartozó helyettesítések.
A [javított, egyesített forráskódú futtatás][final-ci] ellenőrizte a beolvadás előtti verziót
`a76d99d1…`: **SIKERES, mind a 29 feladatból 29 sikeres**. Ezek között volt a felderítési
és infrastruktúra-feladat, valamint mind a **28 natív végrehajtási egység**. Egyetlen feladat sem volt
függőben, megszakítva, sikertelen vagy kihagyott a végső eredmény leolvasásakor. A dokumentált
teszteset-kihagyások, például az élőadatbázis-eset, továbbra is érvényesek; a sikeres feladatok nem
bizonyítják az élő integrációs lefedettséget vagy az összes beágyazott dokumentációs példát.

### Integrációs előzmények

A modulok PR-jeit natív veremként és önálló PR-ként készítettük elő, majd beolvasztottuk
a `main` ágba 2026. december 3-án. A korábbi felülvizsgálati sorrendet referenciaként
megőrizzük:

- Natív verem **1287**: [#1278][pr1278] majd [#1284][pr1284].
- Natív verem **1299**: [#1279][pr1279], [#1289][pr1289], majd [#1301][pr1301];
  A 04-es modul .NET-tesztcsomagja a 03-as modul segédeszközét használja.
- Natív verem **1300**: [#1277][pr1277] majd [#1290][pr1290].
- A többi modul PR-je egymástól független volt. A gyökérkönyvtár történeti dokumentumainak frissítései a következő helyen vannak:
  itt [#1280][pr1280]; ez a jelentés és a CI-infrastruktúra pedig a következőben:
  [#1281][pr1281].

Veremalap/sorrend/a fej/a sorba állítás előtti ellenőrzéseket, a pontos
utófeltételeket pedig utána ellenőriztük. A verem regisztrálása önmagában **nem** olvasztotta be
a PR-eket, nem engedélyezte az automatikus beolvasztást, nem zárta le a riasztásokat, nem rebase-elte más tulajdonosok ágait, és nem módosította
beállítások. Az ezt követő összeolvasztásokat a PR-előzmények rögzítik.

## Dokumentáció és a még hátralévő üzemeltetői feladatok

Az eredetileg megerősített hiányzó helyi hivatkozásokat és megszűnt célhelyeket
a tulajdonos modulok PR-jaiban javították vagy eltávolították. A helyettesítő hivatkozásokat
ellenőrizték, nem találomra adták meg. A hozzáférés-korlátozott/feltételes célhelyek továbbra is
kifejezetten ellenőrizetlenek. A korlátozott hatókörű lintelés eredménye nem jelenti azt, hogy az egész adattár hibamentes: a megmaradt formázási problémákat, különösen az 01.
modulban található hosszú sorokat és/02/a 04. modul, valamint
néhány haladó anyag problémáit az egyes PR-ok ismertetik. Az összeolvasztás előtti teljes Markdown-hivatkozás-ellenőrzés során
818 helyi hivatkozást **oldottak fel** a **174
dokumentumban**. A **449 külső célhely közül**, **441** sikeres választ adott; nyolc továbbra is
ellenőrizetlen maradt a megtagadott/feltételes válaszok, hálózati időtúllépések, illetve két olyan
GitHub közösségi navigációs oldal miatt, amely névtelen hozzáférés esetén HTTP 404-es hibát ad. A horgonyokat, a nyers HTML-t,
az éles környezetben használt URL-eket és a bejelentkezett felhasználói felület viselkedését nem tanúsították. Egy külön, csak helyi ellenőrzés
a frissítés idején az angol nyelvű dokumentumokon, ezen kívül (és `translations/` azt
`translated_images/`) találta, hogy **1520 helyi fájlhivatkozás van** 175 **dokumentumban**
és egyetlen ténylegesen hiányzó célhely sincs; az egyetlen jelzett elem egy kódblokk
téves pozitív találata a `03-GettingStarted/10-advanced/README.md`fájlban. Az ellenőrzés
a fenti történeti adatoktól eltérő
számlálási módszert használt, ezért a két adatsor nem hasonlítható össze, és a külső hivatkozásokat sem ellenőrizte újra, így azok továbbra is **ELLENŐRIZETLENEK**
az összeolvasztott állapotban.

Minden módosított angol Markdown-forrást újra kell fordítani az ellenőrzést követően. Minden
modulhoz és kezdő útvonalhoz tartozó PR felsorolja a pontos forrásútvonalakat; a korlátozott hozzáférésű
záró fájl `retranslation-paths.json` a migrációs PR-ok összesített listáját tartalmazza. Ez a
frissítés módosítja továbbá a `README.md`, `changelog.md` és a `REMEDIATION_REPORT.md`.
Ne szerkessze kézzel a létrehozott fordításokat. A `main` commitnál `5fea3b7`, egyetlen commit sem
érintette a `translations/` fájlt 2026. december 2. óta, ezért a lefordított példányok lemaradtak
az összeolvasztott angol módosításoktól. Csak a `samples-ci.yml` fájlt tartjuk nyilván a
`.github/workflows/`alatt; az a fordítási munkafolyamat, amely `AGENTS.md` erre hivatkozik,
nem található meg ebben a munkapéldányban. A karbantartóknak meg kell erősíteniük a fenntartott
Co-op Translator-folyamatot, és nem szabad feltételezniük, hogy a fordítások újragenerálása lefutott.

A hátralévő lépésekhez felhatalmazott karbantartóra vagy jóváhagyott környezetre van szükség:

1. Most, hogy a PR-ok össze vannak olvasztva, futtassák újra az összes lapozott riasztásexportot és a friss natív
   biztonsági tanácsadó ellenőrzéseket, majd hasonlítsák össze az eredményeket a fenti korábbi pillanatfelvétellel.
   Ne tekintsék lezártnak a riasztásokat pusztán azért, mert a javításokat összeolvasztották. Az elutasítás előtt egyeztessék a három
   alapállapot szerint elavult rekordot.
2. Erősítsék meg a titokfelderítés, a push protection, a biztonsági frissítési beállítások és a
   CodeQL tényleges lefedettségét. Érzékeny bejelentések esetén kövessék az MSRC útmutatását.
3. Végezzék el az éles környezetű kibocsátó,/PKCE-,/CIMD-, adatbázis-/RLS-, modell-, felhő-/proxy-, felhasználói felületi és
   telepítési ellenőrzéseket jóváhagyott erőforrásokkal és hitelesítő adatokkal. Ne tekintsék a mockokat
   vagy a loopback tesztkörnyezeteket ezekkel az integrációkkal egyenértékűnek.
4. Vizsgálják meg a külső SDK-k korlátait és a blokkolt szkenner bizonyítékait, és ellenőrizzék a
   teljes megfelelőségi tesztcsomagot, mielőtt teljes megfelelőséget állítanának.
5. Generálják újra a fordításokat a fenntartott folyamaton keresztül, és erősítsék meg, hogy az
   lefutott, mert az összeolvasztott angol módosítások még nem jelennek meg bennük.

**Összefoglalás:** a migrációs és a kezdő útvonalat érintő módosításokat összeolvasztották a
`main`ágba. A `5fea3b7`hosztolt Sample-ellenőrzésnél (mind a 29 feladat) és a CodeQL
(mind a hat elemzési) futás sikeres volt, az első féltől származó oktatási példákhoz naprakész,
offline is működő helyettesítések állnak rendelkezésre, a fennmaradó hiányosságokat pedig rögzítették. A jelentéshez nem kérdezték le újra a
Security lap aktuális állapotát: a korábbi pillanatfelvételben szereplő 182 nyitott riasztás az összeolvasztások előtti állapotot tükrözi, és nem tekinthető aktuális darabszámnak.
A telepítés, a szkenner és a protokoll teljes körű tanúsítása
nincs megállapítva **.**.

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
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->