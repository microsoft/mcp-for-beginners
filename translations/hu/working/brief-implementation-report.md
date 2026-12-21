# Jelentés a termelési környezetre való felkészültség hiányosságairól: megvalósítási jelentés

Ez a lecke a következőre összpontosít: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Jelentés dátuma:** 2026-12-05.
**Tájékoztató:** „MCP kezdőknek: hol marad el a jelenlegi kurzus a termelési környezetre való felkészültségtől”,
auditálva `063e064` a 2026-07-28-i stabil változat alapján.
**Ág alapja:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Hatókör:** Angol nyelvű források a 00–12. modulokban, a gyökérkönyvtár dokumentumaiban és a CI-ben. A következő alatti fájl
`translations/` vagy `translated_images/` nem módosult.

> [!NOTE]
> Ez a jelentés felülírja a hiányosságokra vonatkozó, még nyitott megállapításokat a következőben:
> [a 2026-07-28-i migrációs leltár](mcp-2026-07-28-migration.md) abban az esetben,
> ha a kettő nem ért egyet. A leltár változatlanul megmarad dátummal ellátott auditelőzményként.

## Az eredmények értelmezése

**A hiányzó kliens-/szerverkapu most már megvalósult.** A terv egyeztetése
december 5-én feltárta, hogy az eredeti kapu csak a szervereket tesztelte. A kiegészítés
hozzáadja mind a 32 előírt upstream kliensforgatókönyvet és egy negatív kliensforgatókönyvet, megőrzött
bizonyítékokkal. A 36 mátrixsor megfelel az alábbi oktatási/tesztkörnyezet
kritériumainak, nem pedig a termelési környezetre való felkészültség tanúsítványa. Öt kanonikus
szerverhibát kijavítottunk; **29-et továbbra is kifejezetten úgy rögzítünk, hogy nincs
megvalósítva a lecke hatókörében**.

- **Tesztelt** azt jelenti, hogy egy verziókezelésbe felvett teszt ellenőrzi a viselkedést, és az az alábbi
  környezetben sikeres volt.
- **Tanított** azt jelenti, hogy egy lecke ismerteti a szabályt, de a kurzus egyik mintája sem biztosít hozzá
  végrehajtható felületet. Az ok meg van adva.
- **NEM ELLENŐRZÖTT** azt jelenti, hogy egy ellenőrzést nem futtattak le, az ok megadásával.
- A hiányosságmátrix OK állapota azt jelenti, hogy elvégeztük a tájékoztatóban javasolt műveletet, és a tesztkörnyezete vagy tesztje sikeres volt. Ez nem tanúsítja a kurzus valamennyi
  megvalósításának
  megfelelőségét.

## Környezet

| Eszköz | Használt verzió | A tárolóban megcélzott verzió |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (nem érhető el a buildgépen; a pontos javításon NEM ELLENŐRZÖTT) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream-megfelelőség | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ennél: `c37eec8` | Lásd: [megfelelőségi rögzített verzió](#open-decisions-and-defaults) |

Minden helyi futtatás Windows 11-en történt. A csomagok visszaállítása belső tükröt használt, ezért egy
nyilvános npm- vagy PyPI-visszaállítás NEM ELLENŐRZÖTT.

A fenti helyi környezet különbözik a következőktől:
[megfigyelt GitHub Actions-futtatások](#observed-github-actions). A
[dátummal ellátott távoli megfigyelések](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ugyanazt a Python-klienst használták, hitelesítő adatok és eszközhívások nélkül.

## A 10. szakasz reprodukálása

| Parancs | Eredmény |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 teszt sikeres, beleértve a localhost/127.0.0.1 Origin elfogadását és a külső Origin elutasítását |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 teszt sikeres |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 sikeres |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 sikeres |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 sikeres |

Mind az öt parancsot december 5-én ismét lefuttattuk, a távoli megfigyeléseket érintő módosítások után.
A loopback-Origin módosítása után újrafuttattuk a 3.17 protokollteszteket és mindkét upstream
szerverfuttatást: a lecke szerverének 29 ismert, 0 váratlan és 0 elavult
alapellenőrzése van, a referenciatesztkörnyezet pedig mind a 37 előírt forgatókönyvet teljesíti
alapállapot nélkül. A kiterjesztett migrációs tesztcsomag külön is sikeres volt: **25 teszt,
21 alteszt;**; az öt megfigyelési teszt csak loopbacket vagy rögzített kereteket használ.

A 3.18-as HTTP-készenléti próba már nem fut időtúllépésbe az első, hidegindítás utáni futásnál. A javítás
itt található: [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
egyik állítás ellenőrzését sem gyengítettük.

### Példaprojekt CI- és nyelvi tesztcsomagjai

A példafuttató [`samples_ci.py`](../../../.github/scripts/samples_ci.py); ezt vezérli
a [`samples.json`](../../../.github/samples.json). Saját egységtesztjei sikeresek: (55 sikeres,
beleértve a távoli rögzítés megváltozásakor az offline migrációs tesztcsomag kiválasztását).
Ezek az eredmények tesztcsomagonkéntiek, nem a teljes kurzus sikerességi arányát mutatják.

| Ökoszisztéma | Eredmény | Nem futtattuk le, az ok |
| --- | --- | --- |
| npm (TypeScript) | Sikeres | Nincs |
| pip (Python) | Sikeres | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEM ELLENŐRZÖTT (az AI Toolkit-gazdagépre van szükség). Az 05. modul tesztcsomag-parancsa sikeres: (33 sikeres,)a CI-telepítés azonban NEM ELLENŐRZÖTT, mert a tükör késésben van `openai==3.61.0`, egy upstream Dependabot-rögzített verzióval |
| NuGet (.NET) | Sikeres | Nincs |
| Maven (Java) | Sikeres | Nincs |
| Cargo (Rust) | Sikeres | `03-llm-client` és a `06-http-streaming` HTTP-szerverhez C-fordító szükséges a következőhöz: `ring`/`aws-lc-sys`; ezen a gépen NEM ELLENŐRZÖTT |
| Upstream-megfelelőség | Utólagos helyi futtatások: a 32 előírt kliensforgatókönyv sikeres, (402 ellenőrzés); a tesztszerver 37 előírt forgatókönyve sikeres; mindkét negatív kontroll pontosan a vártak szerint hibázik; a kanonikus szervernek 29 ismert, 0 váratlan és 0 elavult hibája van | A korábbi GitHub Actions-futtatások ekkor: `def2bac38` csak a szervereket vizsgálták, és 34 kanonikus hibát rögzítettek; ezek nem igazolják az utólagos kiegészítést |

Egy önálló `pytest` az alábbi mappában `05-AdvancedTopics` korábban rekurzívan gyűjtötte össze a labormappákat,
ahol `client.py` és a `server.py` nevek ütköznek.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) most erre korlátozza a gyűjtést
a modul tesztcsomagjára, a CI-paranccsal összhangban. A laborok saját
`unittest` parancsokat használnak.

### Megfigyelt GitHub Actions-futtatások

A [megfelelőségi futtatás](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
sikeresen befejeződött ekkor: **2026-12-05 01:58:02 UTC** a következőhöz:
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. A naplói ezt mutatják:

- Kanonikus szerver: 34 rögzített ismert hiba, 0 váratlan, 0 elavult.
- Tesztkiszolgáló: egyetlen előírt ellenőrzés sem vallott kudarcot.
- Negatív tesztkörnyezet: kilépési kódja 1 pontosan a három várt verzióellenőrzésnél.

A [példaprojekt CI-futtatása](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
ugyanahhoz a változathoz sikeresen befejeződött ekkor: **2026-12-05 02:08:12 UTC**:
mind a **58 feladat** sikeres volt (a kiválasztási feladattal és az 57 példaprojekt-feladattal együtt). Ez magában foglalja a következőket:
TypeScript-hitelesítési tesztek, wire-illesztőprogramok, Python-/.NET-szerződések és Java-/Rust-tesztcsomagok.
A munkafolyamat ezen futott: `ubuntu-24.04`; az 3.20-as lecke mind az öt nyelvi feladata, beleértve
az új, offline távoli megfigyelési teszteket, sikeres volt. Ezek munkafolyamat-feladatok
eredményei, nem a teljes kurzus teszteseteinek sikerességi aránya.

Ezek a futtatások felülírják a korábbi bizonyítékokat itt: `da9ffd081`, beleértve a jelentés
korábbi, függőben lévő Linux-ellenőrzésre vonatkozó fenntartását. Csak a megadott változatot igazolják;
sem egy sorban álló feladat, sem egy korábbi változat sikere nem tanúsít egy újabb véglegesítést.

### Megfelelőségi kiegészítés, december 5.

Az új [klienskapu](../.github/conformance/README.md#sdk-client-and-negative-client)
nem használ hiba-alapállapotot. Mind a 32 előírt forgatókönyv sikeres, beleértve a
kibocsátói negatív eseteket, a hatókör-emelést, a metaadatokat, a fejléctükrözést és az MRTR-t.
Hét további, tájékoztató jellegű forgatókönyvet ez az illesztőprogram kifejezetten nem támogat,
upstream-hibáikat pedig külön megőrzi.

A metaadat nélküli kliens kizárólag ekkor hibázik:
`request-metadata:sep-2575-client-populates-meta`. Hét futtatóteszt ellenőrzi a
hiányzó eredményeket, a váratlan sikereket és a helytelen hibákat. Két valódi átjáróteszt
a kijavított előfizetési adatfolyamot és az identitásmetaadatokat ellenőrzi. Mind az öt §10-es
parancs esetén változtatás után is megmaradnak a rögzített sikerességi számok.

A kanonikus alapállapot 34-ről 29-re csökkent a pufferelt figyelési
válaszok javításával, a replika verziómetaadatainak hozzáadásával, valamint a kizárólag loopbackről érkező Originok engedélyezésével
a 3.17-es, HTTP-t használó nyelvi változatokban.
Minden fennmaradó bejegyzés címkéje: `not implemented in lesson scope`; a
két eszközt tartalmazó kosárpélda nem teszi elérhetővé ezeket az upstream tesztkörnyezet-funkciókat.
Ettől különállóan, a teljes referenciatesztkörnyezet mind a 37 előírt szerverforgatókönyvet teljesíti
alapállapot nélkül. A tesztkörnyezet eredménye nem tanúsítja a leckében szereplő mintát.

A rögzített verziójú `json-schema-ref-no-deref` kliensmaketthez kifejezetten egy
korábbi életciklust kell kiválasztani. A sikeres teszt a biztonságos `$ref` kezelést bizonyítja, nem a júliusi wire-protokoll
támogatását. Az illesztőprogram ezt a kivételt a többi wire-bizonyíték mellett rögzíti.

## Frissített hiányosságmátrix

Minden sor megőrzi a tájékoztatóban használt megnevezést. A tájékoztatóban szereplő sorszámok
az auditált véglegesítésre vonatkoznak.

| Specifikációs terület | Korábban | Most | Bizonyíték | Fennmaradó hiányosság vagy akadály |
| --- | --- | --- | --- | --- |
| Modern kérésboríték és verzióhibák | OK | OK | Megjegyzésekkel ellátott boríték itt: [az első szerver](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ellenőrzései `-32022` a következővel: `supported`/`requested` | Nincs |
| A kliensnek kell elsőként felderítenie a szervert? | HIBÁS | OK | [Az ellenőrző](../03-GettingStarted/13-mcp-inspector/README.md) most azt mondja: „ez a kliens elsőként végez felderítést”, és két érvényes első kérést mutat; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) küldi el `tools/list` az első modern kérésként öt nyelven | Nincs |
| Identitásmezők és hitelesítés | ELTÉRŐ | OK | [A biztonság](../02-Security/README.md) és az [Alapfogalmak](../01-CoreConcepts/README.md) egybehangzóan állítják: az identitás SHOULD szintű ajánlás, a minták pedig egyezményt követnek. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Nincs |
| Stdio-kompatibilitás és tartalék megoldás | FELSZÍNES | OK | Rögzített partnerek itt: [3.20-as lecke](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 teszt, köztük a távoli megfigyelést biztosító óvintézkedések) valamint TypeScript-, C-#, Rust- és Java-portok. Az engedélyezési hibákat külön kezeljük a tartalék megoldástól | A távoli megfigyelések nem igazolják a júliusi, üzemeltetett támogatást |
| Nincsenek munkamenetek; a fogantyúkat a szerver bocsátja ki | OK | OK | A „claim ticket” megfogalmazás itt: [3.17](../03-GettingStarted/17-stateless-core/README.md); A hívó fogantyúját a B hívó nem használhatja itt: [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nincs |
| Kötelező HTTP-fejlécek és elavult GET | OK | OK | A negatív fejléceseteket újra felhasználja itt: [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), beleértve a következőt: `test_tools_list_without_mcp_name_passes` | Nincs |
| Egyéni paramétertükrözés és átjárószabályzat | FELSZÍNES | OK | [Átjárólabor](../05-AdvancedTopics/mcp-gateway-policy/README.md): megjegyzésekkel ellátott, nem titkos `region`, érvényes/érvénytelen megjegyzések, törzsegyezési eltérés; Python (44 teszt) és [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Az opcionális APIM-szabályzat nincs éles átjáróra alkalmazva (NEM ELLENŐRZÖTT; nincsenek fizetős erőforrások) |
| Eldobott SSE-válasz, újrapróbálkozások | FELSZÍNES | OK | Átjáró eldobott válaszait vizsgáló tesztek (az új kérésazonosítóval nem ismétlődik meg az írás); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [valós idejű nyomkövetések](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | A valós idejű nyomkövetések memóriabeli átviteli rétegeket használnak |
| Előfizetések és kérésértesítések | FELSZÍNES | OK | [3.19-es lecke](../03-GettingStarted/19-subscriptions/README.md): nyugtázás, szűrő, előfizetés-azonosító, bontás és újbóli figyelés, `test_graceful_close_then_relisten_and_refetch`; [wire-rögzítő](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | csak Pythonban |
| Gyorsítótármezők és stabil eszközsorrend | OK | OK | 3.17-es ellenőrzések; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Nincs |
| Privát gyorsítótár, lapozás, prompt-gyorsítótár gazdaságossága | FELSZÍNES | OK | [Gyorsítótárazási labor](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: hideg/meleg/lejárt darabszámok, különböző kurzorok, hívóváltás, egy `listChanged` érvénytelenítés, az MRTR sosem kerül gyorsítótárba, a promptelőtag stabilitásának külön mérése); [TypeScript-port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | A promptelőtag stabilitását bájtokban mérjük, nem a szolgáltató gyorsítótár-találataiban |
| Erőforrás- és fenntartott hibák | OK | OK | A hibák gyors áttekintése a [2026-07-28-as útmutatóban](../01-CoreConcepts/mcp-2026-07-28.md) kitér `-32021`, a régi szerverre `-32002` és a fenntartott tartományra | Nincs |
| Eltávolított metódusok és elavult naplózás | OK | OK | Naplószintre vonatkozó megjegyzés a referenciakártyán; `ping` és `logging/setLevel` visszatérés `404` a `-32601` ban [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Nincs |
| Nyomkövetés továbbítása az MCP-ugráson | FELSZÍNES | OK | W3C `traceparent`/`tracestate`/`baggage` állítások az átjáró tesztjeiben; korrelált nyomkövetések két folyamat között a [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nem fut exportáló háttérrendszer |
| MRTR és `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) elutasítja az ismeretlen értéket, és a „hiányzó azt jelenti, hogy teljes” szabályt a korábbi partnerekre korlátozza | Nincs |
| URL-módú adatbekérés | FELSZÍNES | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): pontos cél, hozzájárulás, előzetes lekérés nélkül, titok ne kerüljön a keretekbe, újrapróbálkozás az eredmény lekéréséhez, nincs `elicitation/complete`; Java-paritás [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nem indul böngésző; a cél egy loopback tesztfixture |
| Gyökerek/Mintavételezés mint kompatibilitási fogalmak | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) megtartja az URL-jét és az átirányítást; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) a kifejezett argumentumokat helyezi előtérbe; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) „Modell közvetlen meghívása” | Nincs |
| Általános bővítmény-egyeztetés | FELSZÍNES | OK | Ugyanaz a kérés a bővítménnyel és anélkül a [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) és [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); az EMA nem támogatásakor alkalmazott visszaesési megoldás | Nincs |
| Bővítmények kiadási szabályzata | ELAVULT | OK | Kísérleti, béta és stabil állapot, valamint a csomag-, vezeték- és gazdagéptámogatás a [2026-07-28-as útmutatóban](../01-CoreConcepts/mcp-2026-07-28.md) | Nincs |
| Aszinkron feladatok | FELSZÍNES | OK | [Feladatok labor](../05-AdvancedTopics/mcp-tasks/README.md): önkéntes bekapcsolás, azonnali vagy feladatként végrehajtott működés, újraindítás, lekérdezés jitterrel, `tasks/update`, végleges eredmény, megszakítási szándék, hibás hívó; Python (21 teszt) és C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | A Feladatok specifikációja a következő verzióra rögzítve: `ext-tasks@cc9aaac`; nincs TypeScript- vagy Rust-feladatlabor |
| MCP-alkalmazások | OK | OK | A felhasználói felület nélküli gazdagép összehasonlítása a [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Nincs |
| Vállalati, felügyelt hitelesítés és M2M-bővítmény | HIÁNYZIK | OK | [Vállalati választható modul](../05-AdvancedTopics/mcp-enterprise-auth/README.md): hét HTTP-átirat, Python (33 teszt) és TypeScript (13); három különböző célközönség, a hibás célközönség elutasítása és a nem támogatott eset tartalékmegoldása | Csak helyi kibocsátók: valódi Entra és Okta, SAML-állítások, valamint a fixture `server/discover` részei NEM ELLENŐRZÖTTEK |
| Készségek, szerverkártyák, események | HIÁNYZIK | OK | [Összehasonlító oldal](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) szakasszal és dátummal; egy korlátozott választható modul a következőben: [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 teszt); kártya- és készségellenőrzések a [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | A készségeket csak a gazdagép oldalán tesztelik |
| OAuth, erőforrás-metaadatok, CIMD/DCR | OK | OK | A regisztráció sorrendje szerepel a következőben: [Biztonság](../02-Security/README.md); a DCR tartalékmegoldását tesztelő eset megmaradt | Nincs |
| RFC 9207 keveredési ellenőrzések | OK | OK | A lecke hivatkozik a `flow.test.ts` esetre, és megnevezi a három kibocsátót | Nincs |
| Hatókörök és magasabb jogosultsági szint | FELSZÍNES | OK | Hatókörök egyesítése, korlátozott újrapróbálkozások, elutasításkor megmarad a meglévő hozzáférés: átjáró-szintemelési tesztek | Nincs PKCE-böngészős folyamat (NEM ELLENŐRZÖTT) |
| Frissítési tokenek és útvonalalapú kibocsátófelderítés | FELSZÍNES | OK | Útvonalas kibocsátófelderítési sorrend és elutasított frissítési token a vállalati tesztekben; egyik sem bővíti a hozzáférést | Nincs |
| Tokenátadás, deputy, SSRF, kezelőazonosító-lopás | OK | OK | „Állapotkezelő-azonosító eltérítése” modern végpontok esetén a következőben: [Biztonság](../02-Security/README.md) | Nincs |
| Eszközmérgezés, injektált eszközkimenet, ellátási lánc | FELSZÍNES | OK | Offline ellenőrzési kapu a következőben: [felderítés kontra bizalom](../06-CommunityContributions/discover-vs-trust/README.md): a módosított leíráshoz új jóváhagyás szükséges, a kimenet adat marad; eszköztervezési ellenőrzések | Nincs |
| Nyilvántartás/felderítés/közzététel | FELSZÍNES | OK | Helyi `server.json` rögzített sémához validálva; a csomagazonosság és a névtér egyeztetve; nincs nyilvános beküldés | Nincs |
| Inspector, szerződések és regresszió | FELSZÍNES | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) most 32 kötelező SDK-kliensforgatókönyvet és 37 kötelező fixture-szerver-forgatókönyvet, megőrzött vezetékes rekordokat, valamint mindkét szerepkörhöz pontos hibát ellenőrző negatív teszteket tartalmaz; [utókövetési eredmények](#conformance-follow-up-december-5) | A kanonikus szerver 29, címkével ellátott ellenőrzést tartalmaz `not implemented in lesson scope`; a fixture hibátlan eredménye nem igazolja a szervert. Az egyik upstream kliensmock kifejezetten régi; hét tájékoztató jellegű forgatókönyvet ez a meghajtó nem támogat. Az Inspector 2.17.0 továbbra sincs ellenőrizve |
| Horizontális skálázás, szerver nélküli működés és költség/késleltetés | FELSZÍNES | OK | [Két replika labor](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): külön folyamatok, megosztott tároló, újrahasznosított replika, késleltetés és korrelált nyomkövetések (7 teszt) | Az ACA-telepítés választható modul, nem futtatták (NEM ELLENŐRZÖTT; fizetős) |
| Eszköztervezés és strukturált eredmények | FELSZÍNES | OK | [Eszköztervezés](../08-BestPractices/tool-design/README.md) (37 teszt): tömbös és skaláris kimenetek, sémameghibásodás, korlátozott összeállítás, csak helyi `$ref` | Az eszköz modell általi kiválasztása determinisztikus stubot használ, nem élő modellt |
| Üres lapozási kurzor | OK | OK | Az üres és a kihagyott kurzor külön tesztelve a következőben: [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Nincs |
| Nyelvek közötti migráció | INKONZISZTENS | OK | Egy [megosztott vezetékes átirat](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kártya](../../../03-GettingStarted/20-migrate-legacy-peer/cards) nyelvenként; [képességmátrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) a következővel: [dátummal ellátott Learn-rögzítések](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) és egy várt, nem támogatott modern próba | A Go és a Ruby csak referenciajegyzetek; a Foundry üzemeltetett változatai NEM ELLENŐRZÖTTEK |
| Közreműködői útmutató és a bizonyítékok aktualitása | ELAVULT | OK | [AGENTS.md](../AGENTS.md) a 00–12-es számozást, a C# 2.4.1-es sort és a kifejezett felülírási szabályt használja | Nincs |

## A normatív ellenőrzőlista lefedettsége

| Ellenőrzőlista-elemek | Lecke | Teszt | Eredmény |
| --- | --- | --- | --- |
| M1 Nincsenek munkamenetek; a kezelőazonosítók nem jogosultságok | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Biztonság](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (B hívó megtagadva A hívó kezelőazonosítójához); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Tesztelve |
| M2 Nincs inicializálás; kérésenkénti `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [első szerver](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Tesztelve |
| M3 `server/discover`; stdio-próbák szabályai | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) és portok | Tesztelve |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Tesztelve (Python) |
| M5 Nincs `ping`/`logging/setLevel`; kérésenkénti `logLevel` | [2026-07-28-as útmutató](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Tesztelve |
| M6 Feladatok bekapcsolása; lekérés/frissítés/megszakítás | [Feladatok labor](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tesztelve |
| M7 MRTR `input_required`, friss azonosító, átlátszatlan, kötött állapot | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Tesztelve |
| M8 `resultType`; az ismeretlen elutasítva; a hiányzó csak a régebbi partnerek esetén elfogadott | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Tesztelve |
| M9 Nincs SSE-folytatás; új azonosító; alkalmazásszintű visszajátszásbiztonság | [Átjárólabor](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecarok](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Tesztelve |
| m1 Bővmény-egyeztetés | [Feladatok labor](../05-AdvancedTopics/mcp-tasks/README.md), [Béta választható modul](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Tesztelve |
| m2 W3C nyomkövetési kulcsok a következőben: `_meta` | [Átjárólabor](../05-AdvancedTopics/mcp-gateway-policy/README.md), [két replika](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tesztelve |
| m3 Determinisztikus `tools/list` sorrend | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Tesztelve |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nem hitelesítő adatok | [Átjárólabor](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Tesztelve |
| m5 `ttlMs`/`cacheScope`; privát gyorsítótárak; az TTL nem lekérdezés | [Gyorsítótárazási labor](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Tesztelve |
| m6 Hiányzó erőforrás `-32602`; régi elfogadása `-32002` | [2026-07-28-as útmutató](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` tesztelve; az elfogadás `-32002` tananyag része (nincs régi erőforrás-szerveres fixture) |
| m7 RFC 9207 `iss` | [Biztonság](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; vállalati tesztek | Tesztelve |
| m8 DCR `application_type` | [Biztonság](../02-Security/README.md), [07-es vállalati átirat](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR-teszt; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tesztelve |
| m9 Kibocsátó szerint kulcsolt hitelesítő adatok | [Biztonság](../02-Security/README.md) | `flow.test.ts`; vállalati Python- és TypeScript-tesztek | Tesztelve |
| m10 JSON Schema 2020-12; bármilyen JSON-érték; nincs hálózat `$ref`; korlátozott összeállítás | [Eszköztervezés](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 kimeneti séma tesztjei | Tesztelve |
| m11 Nem `elicitation/complete`; URL-mód érzékeny bemenethez | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Tesztelve |
| m12 Hibakiosztás | [2026-07-28-i útmutató](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` átjáró, `-32021` feladatok, `-32022` 3.17 | Tesztelve; a „soha ne bocsáss ki `-32002` vagy `-32042`” szabályt tanítja |
| D1 Roots, mintavételezés, protokollnaplózás | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Tesztelt helyettesítések: a kifejezett kezelőmegtagadás az alábbiakban: `test_advanced.py`; kérésenkénti `logLevel` az [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | A helyettesítések tesztelve; a 2027-07-28-i jogosultsági dátumot tanítja, nem ígér eltávolítást |
| D2 Régi HTTP+SSE | [2026-07-28-i útmutató](../01-CoreConcepts/mcp-2026-07-28.md) | Régi, önálló `404` az `05-AdvancedTopics/tests/conftest.py` | Tesztelve |
| D3 Mintavételezés `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Nincs | Tanítja: jelenleg egyetlen minta sem küld Samplinget |
| D4 DCR, csak kompatibilitási célból | [Biztonság](../02-Security/README.md) | A DCR tartalékmegoldás tesztje megmaradt | Tesztelve |
| PR 2710 numerikus korlátok | [2026-07-28-i útmutató](../01-CoreConcepts/mcp-2026-07-28.md) | Nincs | Tanítja: sémagenerátor-javítás futásidejű felület nélkül |
| SEP-2596 életciklus, SEP-1850 folyamat | [2026-07-28-i útmutató](../01-CoreConcepts/mcp-2026-07-28.md) | Nincs | Folyamatként tanítja, nem RPC-ként |
| SEP-2207 frissítési tokenek | [Vállalati választható anyag](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Elutasított frissítésitoken-teszt | Tesztelve |
| SEP-2350 hatókörök felhalmozása | [Átjáró-labor](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Magasabb jogosultsági szintre lépési tesztek | Tesztelve |
| SEP-2351 AS metaadatok sorrendje | [Vállalati választható anyag](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Útvonalat tartalmazó kibocsátó tesztje | Tesztelve |
| PR 2463 lista = engedélyezett halmaz, lehet üres | [2026-07-28-i útmutató](../01-CoreConcepts/mcp-2026-07-28.md), [gyorsítótárazási labor](../04-PracticalImplementation/caching/README.md) | Hívóváltás az alábbiakban: `test_caching.py` | Tanítja; a hívónkénti listákat kipróbálják, az üres engedélyezett listát nem |
| Lapozás: üres kurzor, egy hatókör, jitter/visszalépési várakozás | [Lapozás](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Tesztelve |
| Megszakítás és HTTP-keretezés | [Protokollfunkciók](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` üres) | Tesztelve |
| SSE-életben tartó üzenetek, `X-Accel-Buffering: no` | [Protokollfunkciók](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Tesztelve |
| stdio-élettartam, leállítás, kérésazonosítók egyedisége | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [valós idejű](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-lezárási tesztek; kérésazonosító-teszt itt: [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Tesztelve |
| Nincsenek titkok az űrlapokon; a Roots nem kényszeríti ki; a kiegészítések száma legfeljebb 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | A keretekben lévő titkok tesztjei itt: `test_url_mode.py` | Űrlapok tesztelve; a 100-as korlátot tanítja (a kurzuspéldák egyike sem valósít meg kiegészítést) |
| A SEP-2484 SEP-kapu | [Megfelelőségi README](../.github/conformance/README.md) | Nincs | Tanítja |
| Bővítmény: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Meglévő Apps-gazdaprojekt | A felhasználói felület nélküli gazdával való összehasonlítással tanítja |
| Bővítmény: EMA, ügyfél-hitelesítő adatok (Stabil) | [Vállalati választható anyag](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Tesztelve (helyi kibocsátók) |
| Bővítmény: Tasks (Béta) | [Tasks-labor](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` a feladatazonosító; a megszakítás nem jelent befejezést | Tesztelve |
| Bővítmény: Skills, Server Cards, Events (Béta) | [Összehasonlító oldal](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Tesztelve (választható) |
| Bővítmény: kísérleti | [Összehasonlító oldal](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Nincs | Tanítja: rögzítsd a verziókat; csak választható anyagok |

## A változtatások összefoglalása

| Rövid szakasz | Elem | Mi változott | Fájlok | Tesztelés | Eredmény |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 1. hiányosság: privát gyorsítótárazás | Két főhöz tartozó gyorsítótár-kliens; egy `listChanged` érvénytelenítés; az MRTR soha nincs gyorsítótárazva | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Megfelelt |
| §1, §6.2 | 2. hiányosság: figyelés és helyreállás | 3.19. lecke két rögzített adatfolyammal, újrafigyeléssel és műveletkulccsal | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Megfelelt |
| §1, §6.3 | 3. hiányosság: tartós Tasks | Tasks-labor Pythonban és C-ben# (2.4.1 Tasks-csomag) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Megfelelt |
| §1, §6.5 | 4. hiányosság: átjáró | `x-mcp-header` tükrözés, hitelesített szabályzat, magasabb jogosultsági szintre lépés és W3C-nyomkövetés | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Megfelelt |
| §1, §6.7 | 5. hiányosság: migrációs kapu | 3.20. lecke öt nyelven rögzített partnerekkel | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Megfelelt |
| §2 | SDK-migrációs kártyák | TypeScript-, Python- és C-kártyák#, Rust- és Java-kártyák; Go/Ruby-referenciamagyarázat; szint- és eszközhasználati megjegyzések | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 3.20. lecke tesztcsomagjai | Megfelelt |
| §2, §4 | C# 2.4.1 | A rögzített verziók a regressziós futtatások után 2.4.0-ról módosultak; a Tasks-csomag hozzáadva | `.csproj` fájlok a 03–05. modulokban | NuGet-tesztcsomagok | Megfelelt |
| §3 | Hiánymátrix-sorok | Mind a 36 sor most OK, a fennmaradó megjegyzésekkel együtt | Lásd: [hiánymátrix](#updated-gap-matrix) | A felsoroltak szerint | Megfelelt |
| §4 | 3.18. készenléti próba | A próba valódi válaszra vár; egyetlen állítás sem lett enyhítve | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 futtatás | Megfelelt |
| §4 | Java- és Rust-egyezőség | Csak az alap Java 3.17/3.18-as tesztadatok és a Java 3.20 régi partnerre épülő portja; Rust 3.17 a Discover-kiválasztással | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven- és Cargo-tesztcsomagok | Megfelelt |
| §4 | Hosztolt szolgáltatásokra vonatkozó fenntartások | A Foundry-oldalak közlik, hogy a hosztolt végpont verziója nincs hitelesítve | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nincs (próza) | Kész |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | A régi navigációs címkék kivezetve, az URL-ek megmaradtak; az életciklusra vonatkozó mondatok átírva | Lecke-README-k | Nincs (próza) | Kész |
| §5 | Valós idejű működés és mellékfolyamatok | „Kérdezd meg később újra”, „szólj, ha megváltozik”, „mondd el, hogyan halad” egymás mellett, mindegyikhez egy hibakövetéssel | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Megfelelt |
| §6.4 | Hozzájárulás URL-módban | Űrlap- és URL-mód, pontos célállomás, hozzájárulás, előzetes lekérés nélkül, újrapróbálás az eredményért | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Megfelelt |
| §6.6 | A Discover nem jelent bizalmat | Registry, Server Cards, `server/discover` és `tools/list` összehasonlítva; helyi `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Megfelelt |
| §6.8 | Vállalati választható anyag | Felhasználói delegálás, M2M, EMA ID-JAG, három közönség, tartalékmegoldás | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Megfelelt |
| §6.9 | Két replika | Külön folyamatok, megosztott tár, újrahasznosított replika, késleltetés és nyomkövetések | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Megfelelt; ACA UNVERIFIED |
| §3 | Eszköztervezés | Strukturált eredmények és sémabiztonság | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Megfelelt |
| §3 | Béta-bővítmények | Szakaszok szerint címkézett összehasonlítás és egy választható Events-anyag | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Megfelelt |
| §3, §7 | Megfelelőségi kapu | Rögzített kliens- és szerverteszt-csomagok; negatív kontrollok; adatfolyam-kezelés/azonosság/a kanonikus szerver eredetének javítása | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [átjáró](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 kliensforgatókönyv, 37 tesztkiszolgáló-forgatókönyv, mindkét negatív kontroll és az átjáró regressziós tesztjei | A tesztkörnyezet hibátlanul megfelel; a lecke példája 29, kifejezetten körülhatárolt alapellenőrzést tartalmaz |
| §7 Később | Dátummal ellátott távoli megfigyelések | Rögzítve egy elutasított júliusi felderítési próbát és egy egymástól függetlenül kiválasztott régi kapcsolatot, amely 2025-06-18-at egyeztetett ki; nincsenek hitelesítő adatok vagy eszközhívások | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Öt `RemoteObservationTests` a 25 tesztből álló migrációs tesztcsomagban; csak helyi partnerek és megőrzött keretek | Megfelelt; nincs állítás a júliusi távoli támogatásról |
| §8 | Lefedettség | Minden ellenőrzőlistaelem hozzá van rendelve | Lásd: [lefedettség](#coverage-of-the-normative-checklist) | A felsoroltak szerint | Kész |
| §0.7 | Közreműködői útmutató | 00–12-es hatókör, dátumozott SDK-táblázat, felülírási szabály | [AGENTS.md](../AGENTS.md), [változásnapló](../changelog.md) | Nincs (próza) | Kész |
| §10 | Tesztgyűjtemény-javítás | Az önálló `pytest` az 05. modulban csak a modul tesztcsomagját futtatja | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 sikeres | Megfelelt |

## Az ütemterv készre jelentési feltételei

| Fázis | Készre jelentési feltétel | Állapot |
| --- | --- | --- |
| Most | A tanulói útvonalon nincs univerzális kézfogásra vagy első hívásra vonatkozó állítás | Teljesült: az Inspector és a kliensleckék átírva; a megosztott átirat elküldi az `tools/list` első |
| Most | A gyorsítótárteszt meghiúsul, ha a kulcsok különböző főkhöz kerülnek | Teljesült: `test_caching.py` partíció- és hívóváltási tesztek |
| Most | A CI megnevezi a pontos upstream-verziót, verziót és forgatókönyvet; egy negatív tesztadat meghiúsítja a feladatot | Teljesült: `conformance.yml` rögzíti a verziót, a revíziót és a követelménykészletet; `broken_server.py` meghiúsul `sep-2575`. [GitHub Actions-bizonyíték](#observed-github-actions) a megadott revízión |
| Most | .NET-javítócsomag kiértékelve | Teljesítve: a 2.4.1-et ellenőriztük, a verziórögzítéseket frissítettük |
| Következő | Két külön adatfolyam rögzítve | Teljesítve: 3.19-es wire-rögzítő |
| Következő | Egy feladat túléli az ügyfél újraindítását; a Tasks opt-in nélkül nincs használatban | Teljesítve: `test_tasks.py` |
| Következő | Fejléc/és törzs konzisztenciája és identitása ellenőrizve | Teljesítve: átjárótesztek |
| Következő | Egyetlen teszthez sem kellenek éles hitelesítő adatok | Teljesítve: csak helyi kibocsátók, loopback partnerek és rögzített adatok |
| Később | Képességmátrix bizonyítékokkal vagy minden cellához egy NEM ELLENŐRZÖTT indoklással | Teljesítve: [képességmátrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Később | Dátummal ellátott távoli megfigyelések | A nyilvános Learn-végpontra teljesült: [UTC-dátummal ellátott képkockák és reprodukció](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) különítse el a várt, nem támogatott júliusi próbát a 2025-06-18-i katalógustól. A Foundry és az interaktív gazdagépek továbbra is NEM ELLENŐRZÖTTEK |
| Később | A közzététel után ellenőrizze újra a Beta-bővítményeket és a 2027. márciusi célt | Elhalasztva, amíg nem létezik megcímkézett stabil verzió, ahogy azt a feladatleírás előírja |

### Az implementáció elfogadásának egyeztetése

A Most fázis szerveroldali smoke tesztje nem fedte le a 3. § teljes ajánlását. Az
utókövetés biztosítja a forgatókönyv-tudatos SDK-ügyfelet, mind a 32 kötelező ügyféloldali
forgatókönyvet, egy külön ügyféloldali CI-feladatot és a megőrzött eredményeket. A
[megfelelőségi korlátozások](../.github/conformance/README.md#read-the-results-with-care)
továbbra is különválasztják a teljes fixture-lefedettséget a kanonikus kosárkiszolgálótól, valamint
a nem támogatott tájékoztató forgatókönyveket a kötelező hibáktól.

A korábban nyitott implementációs tételeket a commitjaik és a végrehajtási bizonyítékok alapján egyeztettük
össze. A fordításkövetést a felhasználó kérésére kihagytuk,
mivel a fordítások automatikusan készülnek.

## Nyitott döntések és alapértelmezések

A karbantartóknak meg kell erősíteniük ezeket az alapértelmezéseket.

1. **Kötelező együttműködési kapu:** Python és TypeScript. A kanonikus
   megfelelőségi cél a 3.17-es lecke Python-kiszolgálója.
2. **Garantált bővítmények:** Apps (Stable) és Tasks (Beta). Minden más
   választható.
3. **Fizetős felhőtelepítés:** választható feladat, nem értékelt eredmény.
4. **Nincs garancia minden cellára:** A Java bővítményeinek korlátai, a két hosztolt
   megjegyzés és a hiányzó Go-modul szerepel a képességmátrixban.
5. **Megfelelőségi verziórögzítés:** a feladatleírás a v0.1.16-ot nevezte meg, amely megelőzi a júliusi
   követelménykészletet. A kapu a `0.2.0-alpha.12` verziót `c37eec8` értékre rögzíti, a
   `--requirements 2026-07-28`használatával. Cserélje le az első olyan stabil kiadásra, amely
   tartalmazza a júliusi készletet.

### Karbantartói megjegyzések

- TypeScript, C# és Rust `Auto` erre esik vissza: `initialize` egy stdio
  `-32010`. A laborok megakadályozzák ezt a visszaminősítést; ez a védelem gyakorlati megoldás, nem
  specifikációs szabály. Még nem nyújtottak be upstream hibajegyet.
- A belső npm-proxy egyes lockfile-okban a `resolved` URL-ekben jelenik meg.
- Az Aspire- és Foundry-példák továbbra is régebbi MCP-csomagokat húznak be tranzitívan.
- `openai==3.61.0` (egy upstream Dependabot-verziórögzítés) nem volt elérhető a buildgép
  tükrén; a 05-ös modul CI-telepítését nem sikerült helyben reprodukálni.
- A markdownlint (alapértelmezett szabályai) az alapverzióhoz képest nem jeleznek új szabálysértést, kivéve a sorhosszt
  a commitban, (az MD013-at, amely a meglévő alapállapot része,) valamint egy MD034-et a
  `08-BestPractices/tool-design/README.md`fájlban. Ez a csupasz e-mail-cím szándékosan maradt így:
  `test_lesson_readme_lists_every_fixture_request` ellenőrzi, hogy a README
  szó szerint tartalmazza-e az egyes fixture-kéréseket.

## NEM ELLENŐRZÖTT tételek

| Tétel | Indok |
| --- | --- |
| Helyi Windows-futtatások Python 3.13.17-tel | Helyben csak a 3.13.14 volt elérhető; a megfigyelt Linux-munkafolyamat 3.13.17-re van konfigurálva |
| Nyilvános npm- és PyPI-visszaállítások | A visszaállítások belső tükröt használtak |
| Az ügyfélkapu tájékoztató forgatókönyvei | Hét meg nem valósított bővítmény/kiadás utáni esete támogatottként marad meg, nem számít bele a júliusi értékelésbe. A kötelező forgatókönyveket végrehajtjuk |
| Inspector 2.17.0 | Interaktív böngésző-munkamenetet igényel |
| APIM-szabályzat | Nincs alkalmazva; fizetős átjáróra lenne szükség |
| ACA két replikával történő telepítése | Választható, fizetős feladat |
| Valódi Entra vagy Okta, SAML, PKCE böngészős folyamat | Tervezési okokból csak helyi kibocsátók |
| Helyi Windowsos Rust-példák, amelyekhez C-fordító szükséges | A helyi gépen nincs fordító; a hozzájuk tartozó minta-CI-feladatok az adott verzión Linuxon sikeresen lefutottak |
| A 10. modul AI Toolkit-gazdagéppel való integrációja | Az offline mintához tartozó CI-feladat sikeresen lefutott; ez nem teszteli a valódi AI Toolkit-gazdagépet |
| A Foundry hosztolt verziói és az együttműködés interaktív gazdagéppel | A dátummal ellátott távoli megfigyelés csak a nyilvános Learn-végpontra és a Python SDK-ügyfélre terjed ki; nem használtunk tenant-végpontot, valódi hitelesítő adatot, Inspectort vagy VS Code-ot |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` valódi partnertől | A tesztcsomag közvetlenül az SDK-t használja; egyetlen rögzített partner sem küldi ezeket a hibákat, ezért egy stub átviteli réteg fedi le őket |
| A Tasks specifikációja ezen túl `ext-tasks@cc9aaac` | A Beta-bővítmény változhat |
| TypeScript- vagy Rust-Tasks; Rust 3.18; nem Python-alapú feliratkozások | Kívül esnek a feladatleírásban megkövetelt nyelveken |

## Fordítási utókövetés

A felhasználó kérésére kihagyva: a fordítások automatikusan készülnek.
Nem módosultak lefordított fájlok vagy fordítási konfiguráció.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->