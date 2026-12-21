# MCP kezdőknek – tanulási útmutató

Haladj végig öt szakaszon az MCP megértésétől a saját integráció létrehozásán, biztonságossá tételén és alkalmazásán át.
Kezdd a [fő README-fájllal](./README.md), használd az alábbi tanulási
útvonalat a tanulás megtervezéséhez, és tartsd kéznél a
[szójegyzéket](./00-Introduction/glossary.md) az ismeretlen kifejezésekhez.

Ez a lecke az MCP-specifikáció [2026-07-28-as verzióját](https://modelcontextprotocol.io/specification/2026-07-28).
célozza. A specifikációt és a hivatkozott tantervi belépési pontokat 2026. december 3-án ellenőriztük. Egy lecke célzott verziója nem garantálja, hogy minden
külső gazdagép vagy szolgáltatás támogatja azt; kövesd az adott lecke kompatibilitási megjegyzéseit.
A lecke célzott verziója nem garantálja, hogy minden külső gazdagép vagy szolgáltatás támogatja azt; kövesd az adott lecke kompatibilitási megjegyzéseit.

## Válaszd ki az útvonaladat

- **Ha most ismerkedsz az MCP-vel:** Kezdd itt: [Megértés](#stage-1-understand), majd végezd el a
  [Létrehozás](#stage-2-build), [Biztonságossá tétel](#stage-3-secure)és
  [Alkalmazás](#stage-4-apply) szakaszokat, mielőtt választanál egy [További elmélyülés](#stage-5-go-further) témát.
- **Opcionális gyorsított útvonal:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Becsült idő: 180–345 perc (körülbelül 3–6 óra), a beállítási idő nélkül.** Ez az útvonal
  kihagyja a Létrehozás leckéit; térj vissza hozzájuk a [2. szakaszból](#stage-2-build) mielőtt
  LLM-kliensekre, gazdagépintegrációkra vagy távoli átviteli módokra támaszkodnál.
- **Már készítettél helyi kiszolgálót:** Ellenőrizd a Megértés és a Létrehozás mérföldköveit,
  majd kezdd a Biztonságossá tétel szakasznál. Válassz egy programozási nyelvet, ne próbáld ki az összes megvalósítást.
- **Felhőhozzáférés nélkül szeretnél tanulni:** Haladj végig a Megértés szakaszon, majd végezd el a Létrehozás helyi
  kiszolgáló-/és kliensgyakorlatait. A modell- és identitásszolgáltatóval, valamint az üzembe helyezéssel kapcsolatos
  gyakorlatoknak külön előfeltételeik vannak; ne hozz létre szolgáltatásokat
  csak azért, hogy elolvasd a tantervet.

## Mielőtt belevágsz

A Megértés szakaszhoz nem kell MCP-tapasztalat vagy felhőfiók. A Létrehozás szakaszhoz tudnod kell
fájlt szerkeszteni és terminálparancsot futtatni egy támogatott nyelven.
Használd a [Kezdő lépések](./03-GettingStarted/README.md) útmutatót az adott nyelv
futásidejének, csomagkezelőjének és szerkesztőjének előkészítéséhez. Minden mintaprojekt README-fájlja tartalmazza a saját
függőségeit és parancsait.

A [gazdagép](./00-Introduction/glossary.md#host) kezeli a modellhez való hozzáférést és az engedélyeket;
az [ügyfelei](./00-Introduction/glossary.md#client) kommunikálnak a
[kiszolgálókkal](./00-Introduction/glossary.md#server). A modell javasolhat egy
[eszköz](./00-Introduction/glossary.md#tool) hívást, de nem ő az MCP-kliens.
Kezdj egy helyi számológéppel, mielőtt valódi adatokat vagy írásra képes eszközöket csatlakoztatnál.

**A szintek a belépéshez szükséges készségeket jelölik:** Kezdő szint: nincs korábbi MCP-tapasztalat;
középhaladó szint: tudsz helyi eszközt építeni és megvizsgálni; haladó szint: emellett tesztelni is tudod, és el tudod magyarázni az engedélyezési határait.
középhaladó szint: tudsz helyi eszközt építeni és megvizsgálni; haladó szint: emellett tesztelni is tudod, és el tudod magyarázni az engedélyezési határait.

**Az időtartamok tervezési becslések, nem mért teljesítési idők.** Számolj
20–40 perccel egy fogalmi vagy esettanulmány-olvasmányra, 45–90 perccel egy szokásos
gyakorlati leckére, és 60–120 perccel egy haladó integrációra. A kivételeket
alább jelezzük. Az időbecslések nem tartalmazzák a futtatókörnyezet telepítését, a letöltéseket, a felhő-erőforrások létrehozását
és a hibaelhárítást. A navigációs indexek és az alternatív nyelvi megoldások
nem számítanak további, időzített leckének.

## Ötszakaszos tanulási útvonal

| Szakasz | Cél | Akkor léphetsz tovább, ha már tudod... |
| --- | --- | --- |
| [1. Megértés](#stage-1-understand) | Elmagyarázni a protokollt és annak határait | Megkülönböztetni a gazdagépet, a klienst, a kiszolgálót, az eszközt, az erőforrást és a promptot. |
| [2. Létrehozás](#stage-2-build) | Helyi kiszolgálót és klienst futtatni és megvizsgálni | Eszközhívást kezdeményezni, megvizsgálni annak argumentumait és eredményét, valamint elmagyarázni az átviteli módot. |
| [3. Biztonságossá tétel](#stage-3-secure) | Megvédeni a hozzáférést az integráció megosztása előtt | Megkülönböztetni a hitelesítést a jogosultság-ellenőrzéstől, és elutasítani a jogosulatlan műveleteket. |
| [4. Alkalmazás](#stage-4-apply) | Tesztelni és valós helyzetben használni az integrációt | Bemutatni egy sikeres tesztet, elmagyarázni egy hibát, és megindokolni az üzembe helyezés biztonsági intézkedéseit. |
| [5. További elmélyülés](#stage-5-go-further) | Szakterületet választani vagy közreműködni | Elvégezni egy kiválasztott ágat, és dokumentálni a feltételezéseit, illetve korlátait. |

Minden leckének egyetlen **elsődleges szakasza van** az alábbiakban. A mappaszámok változatlanok maradnak:
a tanulási sorrend nem egyszerűen a könyvtárak sorrendje. A támogató mintaprojektek és megoldások
README-fájljai ugyanahhoz a szakaszhoz tartoznak, mint a szülőleckéjük. A hivatkozásokhoz és a
szójegyzékhez bármelyik szakaszban visszatérhetsz.

## 1. szakasz: Megértés

**Belépési feltétel:** Nincs szükség MCP-tapasztalatra. **Szint:** Kezdő.
Ebben a sorrendben olvass; a szójegyzéket referenciaként használd, ne bemagolandó anyagként.

| Sorrend | Lecke | Becsült idő |
| --- | --- | --- |
| 1 | [00 Bevezetés](./00-Introduction/README.md) | 20–40 perc |
| 2 | [01 Alapfogalmak](./01-CoreConcepts/README.md) | 20–40 perc |
| 3 | [A 2026-07-28-as specifikáció](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 perc |

**Ellenőrzőpont:** Írd le, hogyan használ egy gazdagép egy klienst kiszolgáló hívására, és adj egy-egy példát
az alábbiakra: [erőforrás](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), valamint eszköz. Magyarázd el, miért nem ad jogosultságot egy eszköz
leírása annak végrehajtására. Ezután folytasd a Létrehozás szakasszal.

## 2. szakasz: Létrehozás

**Belépési feltétel:** A Megértés ellenőrzőpontjának teljesítése és egy konfigurált programozási környezet.
**Szint:** Kezdő. Először végezd el a
[környezet beállítását](./03-GettingStarted/README.md), majd haladj végig az alapvető leckéken a megadott sorrendben.
Az LLM-klienshez szükség van az adott leckében leírt szolgáltatói konfigurációra;
ne helyezz hitelesítő adatokat forrásfájlokba.

| Sorrend | Lecke | Becsült idő |
| --- | --- | --- |
| 1 | [03.01 Az első kiszolgálód](./03-GettingStarted/01-first-server/README.md) | 45–90 perc |
| 2 | [03.02 Kliens](./03-GettingStarted/02-client/README.md) | 45–90 perc |
| 3 | [03.03 Kliens LLM-mel](./03-GettingStarted/03-llm-client/README.md) | 45–90 perc |
| 4 | [03.04 VS Code-integráció](./03-GettingStarted/04-vscode/README.md) | 45–90 perc |
| 5 | [03.05 stdio átviteli mód](./03-GettingStarted/05-stdio-server/README.md) | 45–90 perc |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 perc |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 perc |
| Opcionális | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 perc |
| Opcionális | [03.12 MCP-gazdagépek konfigurálása](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 perc |
| Opcionális – felhő szükséges | [03.16 Mi az a Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, fizetős erőforrások) | 30–45 perc |

A 03.02 leckéhez a [teljes klienspéldák](./03-GettingStarted/02-client/complete_examples.md)
opcionális kiegészítő anyagok, nem újabb, időzített alaplépések.

Az opcionális leckék alternatív gazdagép-/eszközökkel való gyakorlást jelentenek, nem minden későbbi lecke előfeltételei
. Tartsd szem előtt az általuk felsorolt szerkesztő- és fiókkövetelményeket.
Ha nincs modell-szolgáltatói fiókod, előbb végezd el a helyi kiszolgáló/és kliens
feladatait, valamint az átviteli módokkal kapcsolatos gyakorlatokat; az LLM-feladatra később is visszatérhetsz.

Az Inspectorhoz használd a javított 2.18.0-s kiadást, és válaszd a modern protokollt.
Ha a csomagtárolódban nem érhető el ez a verzió,
[az Inspector útmutatója](./03-GettingStarted/13-mcp-inspector/README.md) hivatkozik egy
forrásból összeállítható CLI-alternatívára. Ne használd helyette az érintett 2.17.0-s kiadást.

**Ellenőrzőpont:** Kezdeményezz számológéphívást a klienseden keresztül, vizsgáld meg az eredményt,
és magyarázd el a különbséget a [stdio](./00-Introduction/glossary.md#stdio) és a
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
között. Ha hasznos, már most [gyakorold a 03.08 Tesztelés lecke helyi ellenőrzéseit](./03-GettingStarted/08-testing/README.md)
; ennek elsődleges szakasza az Alkalmazás. A hitelesítés nélküli példákat tartsd helyben,
majd folytasd a Biztonságossá tétel szakasszal, mielőtt érzékeny adatokat használnál vagy megosztanád a kiszolgálót.

## 3. szakasz: Biztonságossá tétel

**Belépési feltétel:** A Létrehozás ellenőrzőpontjának teljesítése. **Szint:** A gyakorlati feladatokhoz középhaladó;
a biztonsági áttekintés kezdőknek is megfelelő. A kiegészítő olvasmányoknak
alább saját szintbesorolásuk van.
Mielőtt hitelesítő adatokat adnál az alkalmazásodhoz, olvasd el az áttekintést.

| Sorrend | Lecke | Becsült idő |
| --- | --- | --- |
| 1 | [02 Biztonsági áttekintés](./02-Security/README.md) | 20–40 perc |
| 2 | [03.11 Egyszerű hitelesítés](./03-GettingStarted/11-simple-auth/README.md) | 60–120 perc |
| 3 | [05 OAuth-jogosultság-ellenőrzés](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 perc |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 perc |

Az Entra-gyakorlathoz szükség van a bérlő/alkalmazás-konfigurációjára, amelyet a lecke
README-fájlja ismertet. Ha nincs ilyen hozzáférésed, olvasd el a megoldás tervét erőforrások létrehozása nélkül.
Az egyszerű hitelesítés vagy egy önálló
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) bemutató nem helyettesíti
az MCP HTTP-jogosultság-ellenőrzési folyamatát.

Szükség szerint használd ezeket a Biztonságossá tétel szakaszhoz tartozó kiegészítő olvasmányokat. A nagyvállalati
ellenőrzőlisták opcionális referenciák, nem előfeltételei az első helyi kiszolgálónak.

| Olvasmány vagy gyakorlat | Szint | Becsült idő |
| --- | --- | --- |
| [Biztonsági ajánlott eljárások](./02-Security/mcp-security-best-practices.md) | Középhaladó–haladó | 30 perc |
| [Biztonsági intézkedések](./02-Security/mcp-security-controls.md) | Haladó | 40 perc |
| [Az ajánlott eljárások gyorsreferenciája](./02-Security/mcp-best-practices.md) | Középhaladó | 30 perc |
| [Az Azure Content Safety alapfogalmai](./02-Security/azure-content-safety.md) | Kezdő–középhaladó | 20 perc |
| [Az Azure Content Safety megvalósítása](./02-Security/azure-content-safety-implementation.md) (tervezési referencia) | Középhaladó | 20 perc |
| [A CIMD és a régi DCR összehasonlítása](./02-Security/samples/cimd-dcr-auth/README.md) | Haladó | 60–120 perc |

[A CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) ismerteti a
kliens metaadatait; [a DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
az elavult regisztrációs alternatíva.

**Ellenőrzőpont:** Magyarázd el a [hitelesítés](./00-Introduction/glossary.md#authentication)
és a [jogosultság-ellenőrzés](./00-Introduction/glossary.md#authorization)közötti különbséget, azonosítsd,
melyik szolgáltatás számára készült egy hozzáférési token, és mutasd be egy jogosulatlan
kérés elutasítását a helyi gyakorlatban. Az OAuth- és Entra-leckék
itt találhatók, noha az 05-ös modulban vannak tárolva. Térj vissza hozzájuk az
üzembe helyezési lecke és minden identitásfüggő, további elmélyülést célzó integráció előtt.

## 4. szakasz: Alkalmazás

**Belépési feltétel:** A Biztonságossá tétel ellenőrzőpontjának teljesítése. **Szint:** Középhaladó.
Térj vissza a 03-as modulhoz a teszteléshez és az üzembe helyezéshez, majd alkalmazd ezeket a készségeket
a 04-es modulban, tekintsd át a megbízhatóságot a 08-as modulban, és válassz esettanulmányt a 09-es modulból.
Az üzembe helyezéshez szükség van a leckében ismertetett, platformfüggő előfeltételekre, és
költségekkel járhat; egy üzembe helyezési terv nem bizonyítja, hogy a környezet készen áll.

| Sorrend | Lecke | Becsült idő |
| --- | --- | --- |
| 1 | [03.08 Tesztelés](./03-GettingStarted/08-testing/README.md) | 45–90 perc |
| 2 | [03.09 Üzembe helyezés](./03-GettingStarted/09-deployment/README.md) | 60–120 perc |
| 3 | [04 Gyakorlati megvalósítás](./04-PracticalImplementation/README.md) | 60–120 perc |
| 4 | [04 Lapozás](./04-PracticalImplementation/pagination/README.md) | 45–90 perc |
| Opcionális gyakorlat | [04 Gyorsítótárazás](./04-PracticalImplementation/caching/README.md) | 30–45 perc |
| 5 | [08 Ajánlott eljárások](./08-BestPractices/README.md) | 20–40 perc |
| Opcionális gyakorlat | [08 Megbízhatósági sidecarok](./08-BestPractices/reliability-sidecars/README.md) | 60–120 perc |
| Opcionális gyakorlat | [08 Eszköztervezés](./08-BestPractices/tool-design/README.md) | 60–90 perc |
| 6 | [09 Esettanulmányok áttekintése](./09-CaseStudy/README.md) | 20–40 perc |

Az alapgyakorlatok után válassz egy esettanulmányt. Ezek választható lehetőségek, nem követelmény, hogy minden hivatkozott szolgáltatást
üzembe helyezz:

| Esettanulmány | Becsült idő |
| --- | --- |
| [Utazási ügynökök](./09-CaseStudy/travelagentsample.md) | 20–40 perc |
| [Azure DevOps és YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 perc |
| [Dokumentáció-visszakeresés, tanulási tervek és szerkesztőintegráció](./09-CaseStudy/docs-mcp/README.md) | 45–90 perc |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 perc |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 perc |
| [Közösségi közzététel](./09-CaseStudy/publora-social-publishing.md) | 20–40 perc |

**Ellenőrzőpont:** Futtasd a kiválasztott mintához tartozó ellenőrzéseket, magyarázz el egy várható
hibát, és azonosítsd a külső szolgáltatási és engedélyezési követelményeket.
A megosztás előtt térj vissza a Biztonság részhez, és a konfiguráció
módosítása után ismételd meg a Tesztelést. Folytasd egy Továbbhaladási ággal; nem kell minden ágat teljesítened.

## 5. szakasz: Haladj tovább

**Belépési feltétel:** Teljesítsd az ellenőrzőpontot, valamint az alábbi ág előfeltételeit.
A célodat támogató témákat válaszd ki, ne az összes haladó leckét olvasd el
a könyvtár sorrendjében. A [haladó témák tárgymutatója](./05-AdvancedTopics/README.md)
és a [minták tárgymutatója](./05-AdvancedTopics/samples/README.md) összekapcsolja az olvasnivalókat
a megvalósításukkal. Az OAuth és az Entra továbbra is a Biztonság részhez tartozik.

### Bővítsd a megvalósításodat

**Szint:** Haladó. Kiindulásként használd a tesztelt helyi kiszolgálódat.
A szolgáltatói háttérrel rendelkező témákhoz szükség van a leckékben megnevezett
hitelesítő adatokra és erőforrásokra; a szolgáltatón keresztüli közvetlen generálás nem az elavult MCP Sampling funkció.
A közvetlen generálási feladathoz válassz egy támogatott,
a Responses API-val és a reasoning-effort beállításokkal kompatibilis telepítést. Ellenőrizd a lecke
előfeltételeit és költségeit; a helyi tesztekhez nem kell felhőfiók.

| Lecke | További előfeltétel vagy fókusz | Becsült idő |
| --- | --- | --- |
| [03.10 Haladó kiszolgálóhasználat](./03-GettingStarted/10-advanced/README.md) | Eszközök, erőforrások és promptok | 60–120 perc |
| [03.14 Kérdezz meg egy felhasználót vagy egy modellt (áthelyezve)](./03-GettingStarted/14-sampling/README.md) | A régi könyvjelzők kedvéért megőrizve; a 3.18-as leckére mutat (kérdezz meg egy felhasználót) és az 5.6-os vagy a 3.3-as lecke (kérdezz meg egy modellt) | 5 perc |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Apps-támogatással rendelkező kompatibilis gazdaalkalmazás | 60–120 perc |
| [03.16 Mi az a Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (nem kötelező – felhő szükséges) | Azure-előfizetés és egy Toolboxszal rendelkező Foundry-projekt (fizetős erőforrások) | 30–45 perc |
| [03.17 Állapot nélküli kérések és explicit fogantyúk](./03-GettingStarted/17-stateless-core/README.md) | Az első kiszolgáló/kliensleckéi; Python, TypeScript vagy C# (A Java- és Rust-portok csak az alapvető kommunikációt fedik le); felhőfüggőség nélkül | 45–60 perc |
| [03.18 Többkörös felhasználói bevitel](./03-GettingStarted/18-multi-round-trip/README.md) | Állapot nélküli kérések; Python, TypeScript vagy C#; nem érzékeny helyi bevitel; URL-mód Pythonban, Java-klienssel az URL-mód kompatibilitásához | 45–60 perc |
| [03.19 Feliratkozások és változási események](./03-GettingStarted/19-subscriptions/README.md) | Állapot nélküli kérések és gyorsítótárazási labor; csak Python; felhőfüggőség nélkül | 30–45 perc |
| [03.20 Novemberi partner migrálása és a használt protokoll bizonyítása](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Állapot nélküli kérések; Python-labor, migrációs kártyákkal Pythonhoz, TypeScripthöz, C-hez#, Javához és Rusthoz; felhőfüggőség nélkül | 60–75 perc |
| [05 Azure-integráció](./05-AdvancedTopics/mcp-integration/README.md) | Azure-konfiguráció éles használathoz | 60–120 perc |
| [05 Multimodalitás](./05-AdvancedTopics/mcp-multi-modality/README.md) | Modell/szolgáltatói támogatás a kiválasztott médiatípusokhoz | 60–120 perc |
| [05 OAuth-telepítési terv függelék](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (nem kötelező) | [Helyi OAuth-lecke](./05-AdvancedTopics/mcp-oauth2-demo/README.md) és [esettanulmányok](./09-CaseStudy/README.md) | 60–120 perc |
| [05 Explicit kontextus](./05-AdvancedTopics/mcp-root-contexts/README.md) | Erőforrás-URI-k és jogosultságkezelés | 60–120 perc |
| [05 Útválasztás](./05-AdvancedTopics/mcp-routing/README.md) | Kérések kezelése és eszközsémák | 60–120 perc |
| [05 Modell közvetlen meghívása](./05-AdvancedTopics/mcp-sampling/README.md) | Explicit modell-szolgáltatói konfiguráció, költségkorlátok és hozzájárulás | 60–120 perc |
| [05 Skálázás](./05-AdvancedTopics/mcp-scaling/README.md) | A megbízhatósági és telepítési leckék alkalmazása | 60–120 perc |
| [05 Biztonsági megerősítés](./05-AdvancedTopics/mcp-security/README.md) | Először térj vissza a Biztonság részhez | 60–120 perc |
| [05 Webes keresőeszköz mintája](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-hitelesítő adatok élő kereséshez | 60–120 perc |
| [05 Valós idejű adatfolyam](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP és megszakítás | 60–120 perc |
| [05 Valós idejű keresés](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Keresési munkafolyamat és az eredmények kezelése | 60–120 perc |
| [05 Foundry-ügynök integrációja](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-konfiguráció az éles integrációhoz | 60–120 perc |
| [05 Kontextustervezés](./05-AdvancedTopics/mcp-contextengineering/README.md) | Explicit kontextus és eszközeredmények | 60–120 perc |
| [05 Egyéni transzportok](./05-AdvancedTopics/mcp-transport/README.md) | Szabványos transzportok és JSON-RPC | 60–120 perc |
| [05 Protokollfunkciók](./05-AdvancedTopics/mcp-protocol-features/README.md) | Felderítés, metaadatok és hibák | 60–120 perc |
| [05 Ellenséges többügynökös következtetés](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Ügynökök vezénylése és korlátozott eszközhozzáférés | 60–120 perc |
| [05.18 Hosztolt ügynök Foundry Toolboxszal](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (nem kötelező – felhő szükséges) | 03.16-os lecke; Azure-előfizetés, Toolboxszal rendelkező Foundry-projekt és üzembe helyezett modell (fizetős erőforrások); csak Python vagy .NET | 60–90 perc |
| [05.19 Béta-bővítmények: Skills, Server Cards és Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (választható) | Protokollfunkciók; csak Python; helyi, lekérdezési módú Events-fixture | 45–60 perc |
| [05.20 Tasks-bővítmény: feladat visszaadása, nem ígéret](./05-AdvancedTopics/mcp-tasks/README.md) | Protokollfunkciók; Python vagy C#; helyi feladattároló | 60–75 perc |
| [05.21 Átjáróházirend: a ténylegesen továbbított kérés engedélyezése](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Állapot nélküli kérések és OAuth-alapok; Python vagy TypeScript; helyi kibocsátó; az opcionális APIM-házirend nincs alkalmazva | 75–90 perc |
| [05.22 Vállalati hitelesítés: ki bocsátotta ki ezt a tokent, és kinek?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth-alapok és a [biztonsági lecke](./02-Security/README.md); Python vagy TypeScript; csak helyi kibocsátók, Entra- vagy Okta-bérlő nélkül | 60–90 perc |

### Tanulás a közösségtől

**Szint:** Középhaladó. Hozz egy konkrét kérdést vagy egy megvitatandó kisebb módosítást.
Olvasd el a 06-os, majd a 07-es részt; a kiszolgáló útmutatóját hivatkozásként használd, ne pedig minden felsorolt integráció
ajánlásaként.

| Lecke | Becsült idő |
| --- | --- |
| [06 Közösségi hozzájárulások](./06-CommunityContributions/README.md) | 20–40 perc |
| [06 A felfedezhetőség nem egyenlő a bizalommal](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 perc |
| [07 A korai bevezetés tanulságai](./07-LessonsfromEarlyAdoption/README.md) | 20–40 perc |
| [07 Microsoft MCP-kiszolgáló útmutató](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 perc |

### Teljes munkafolyamat összeállítása

**Szint:** Középhaladó. Kövesd a
[10. modul előfeltételeit](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
a Pythonhoz, a Githez, a szerkesztőhöz és a kiválasztott böngészős/modellgyakorlatokhoz.
Végezd el ezeket a laborokat sorrendben:

| Labor | Becsült idő |
| --- | --- |
| [10.1 Modellek és ügynökök felfedezése](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 perc |
| [10.2 Böngészőügynök csatlakoztatása](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 perc |
| [10.3 Időjárási kiszolgáló összeállítása](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 perc |
| [10.4 Fejlesztési munkafolyamat automatizálása](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 perc |

### Adatbázisból történő információ-visszakeresés hozzáadása

**Szint:** Haladó. Használd az
[adatbázis- és RAG-labor áttekintését](./11-MCPServerHandsOnLabs/README.md)
offline gyakorlatok vagy konfigurált PostgreSQL- és/Azure-feladatok kiválasztásához.
Ismerd meg a [RAG-ot](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
és a [beágyazásokat](./00-Introduction/glossary.md#embedding) alkalmazási fogalmakként,
ne újabb MCP-primitívekként. Kövesd sorrendben a laborokat; egyetlen alkalmazást építenek fel.

| Labor | Becsült idő |
| --- | --- |
| [11.00 Bevezetés](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 perc |
| [11.01 Architektúra](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 perc |
| [11.02 Biztonság](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 perc |
| [11.03 Beállítás](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 perc |
| [11.04 Adatbázis](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 perc |
| [11.05 MCP-kiszolgáló](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 perc |
| [11.06 Eszközök](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 perc |
| [11.07 Szemantikus keresés](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 perc |
| [11.08 Tesztelés](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 perc |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 perc |
| [11.10 Üzembe helyezés](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 perc |
| [11.10 Választható: két valódi replika](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 perc |
| [11.11 Monitorozás](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 perc |
| [11.12 Ajánlott eljárások](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 perc |

### Másik gazdaalkalmazás felfedezése

**Szint:** Középhaladó. Használd az
[eszközök áttekintését](./12-tooling/README.md) és ellenőrizd a gazdaalkalmazás által támogatott
protokollrevíziót és engedélyezési modellt, mielőtt kiszolgálót csatlakoztatsz.

| Lecke | Becsült idő |
| --- | --- |
| [12.01 MCP a GitHub Copilot alkalmazásban](./12-tooling/01-copilot-app/README.md) | 45–90 perc |

**Ellenőrzőpont:** Magyarázd el, mit ad hozzá a kiválasztott ág, hajtsd végre újra a helyi
gyakorlatot, ahol elérhető, és különböztesd meg a helyi tesztadatokat az éles szolgáltató
viselkedésétől. A transzportok, a hitelesítő adatok, az adathozzáférés
vagy a mellékhatások módosításakor térj vissza a Tesztelés és a Biztonság részhez.

## Tanulj tovább

A [szószedetben](./00-Introduction/glossary.md) találod a fogalmak meghatározásait, az
[hivatalos MCP-dokumentációban](https://modelcontextprotocol.io/) a protokollra vonatkozó
útmutatást, az [MCP GitHub-szervezetben](https://github.com/modelcontextprotocol)
pedig az SDK és a specifikáció fejlesztését követheted.

Ha egy kisebb fejlesztéssel szeretnél hozzájárulni, kövesd a
[Közösségi hozzájárulások](./06-CommunityContributions/README.md).
A tananyag nyelvspecifikus mintákat, forráskód-illusztrációkat és
automatikusan generált fordításokat is tartalmaz; a forrás módosításához kiindulásként használd az angol leckét és a hozzá tartozó minta
README-fájlját.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->