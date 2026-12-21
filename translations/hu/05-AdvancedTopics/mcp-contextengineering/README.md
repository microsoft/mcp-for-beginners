# Kontextustervezés az MCP-ökoszisztémában

Ez a lecke a [2026-07-28-as MCP-specifikációra](https://modelcontextprotocol.io/specification/2026-07-28).
A végrehajtható kontextuspéldák a Pythont **3.13.17** és a hivatalos
`mcp` SDK-t **2.3.0**, a következő fájlban rögzített [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, a letöltések
és a felhő-erőforrások kiépítésének ideje nélkül. Végezze el a [09. modult](../../09-CaseStudy/README.md)
és a [kifejezett kontextusról szóló leckét](../mcp-root-contexts/README.md).
A tokenizálás olyan egységekre bontja a szöveget, amelyeket a modell feldolgoz; a tokenek nem mindig
feleltethetők meg egy az egyben a szavaknak.

Az MCP nem őriz meg automatikusan egy beszélgetést, és nem inicializál protokoll-munkamenetet.
A kiválasztott kontextust adja át az eszközhívások argumentumaiban vagy az erőforrás-URI-kban, és használjon engedélyezett,
szerver által létrehozott azonosítókat a hívások közötti alkalmazásállapothoz. A
[kifejezett kontextusról szóló lecke](../mcp-root-contexts/README.md) alternatívákat mutat be
az elavult Roots helyett. Az üzemi naplók a stderr kimenetre vagy az
OpenTelemetry rendszerbe kerüljenek, ne az elavult Logging protokollképesség használatával.

## Áttekintés

A kontextustervezés az MI területén kialakulóban lévő fogalom, amely azt vizsgálja, hogyan strukturáljuk, adjuk át és kezeljük az információkat az ügyfelek és az MI-szolgáltatások közötti interakciók során. Ahogy a Model Context Protocol ((MCP)) ökoszisztémája fejlődik, egyre fontosabbá válik annak megértése, hogyan kezelhető hatékonyan a kontextus. Ez a modul bemutatja a kontextustervezés fogalmát, és feltárja annak lehetséges alkalmazásait az MCP-megvalósításokban.

## Tanulási célok

A modul végére képes lesz a következőkre:

- Megérteni a kontextustervezés kialakulóban lévő fogalmát és annak lehetséges szerepét az MCP-alkalmazásokban
- Azonosítani a kontextuskezelés azon fő kihívásait, amelyekre az MCP protokolltervezése választ ad
- Megvizsgálni, hogyan javítható a modellek teljesítménye a kontextus jobb kezelésével
- Megfontolni a kontextus hatékonyságának mérésére és értékelésére szolgáló módszereket
- Alkalmazni ezeket az újonnan kialakuló fogalmakat az MI-élmények MCP-keretrendszerrel történő javítására

## Bevezetés a kontextustervezésbe

A kontextustervezés az információáramlás felhasználók, alkalmazások és MI-modellek közötti tudatos megtervezésére és kezelésére összpontosító, kialakulóban lévő fogalom. A már megalapozott területektől, például a prompttervezéstől eltérően a kontextustervezést a szakemberek még most határozzák meg, miközben az MI-modellek megfelelő információval, a megfelelő időben történő ellátásának egyedi kihívásait igyekeznek megoldani.

Ahogy a nagy nyelvi modellek ((LLM-ek)) fejlődtek, egyre nyilvánvalóbbá vált a kontextus jelentősége. Az általunk megadott kontextus minősége, relevanciája és szerkezete közvetlenül befolyásolja a modell kimenetét. A kontextustervezés ezt a kapcsolatot vizsgálja, és a hatékony kontextuskezelés alapelveit igyekszik kidolgozni.

> „2025-ben a rendelkezésre álló modellek rendkívül intelligensek. De még a legokosabb ember sem tudja hatékonyan végezni a munkáját anélkül, hogy ismerné a feladat kontextusát... A »kontextustervezés« a prompttervezés következő szintje. Arról szól, hogy ezt dinamikus rendszerben automatikusan végezzük.” — Walden Yan, Cognition AI

A kontextustervezés többek között a következő területekre terjedhet ki:

1. **Kontextuskiválasztás**: Annak meghatározása, hogy egy adott feladathoz mely információk relevánsak
2. **Kontextus strukturálása**: Az információk rendszerezése a modell megértésének maximalizálása érdekében
3. **Kontextus átadása**: Az információk modelleknek történő átadásának módja és időzítése
4. **Kontextus karbantartása**: A kontextus állapotának és időbeli változásának kezelése
5. **Kontextusértékelés**: A kontextus hatékonyságának mérése és javítása

Ezek a fókuszterületek különösen relevánsak az MCP-ökoszisztémában, amely szabványos módot biztosít arra, hogy az alkalmazások kontextust adhassanak át az LLM-eknek.


## A kontextus útjának szemlélete

A kontextustervezés szemléltetésének egyik módja az információ MCP-rendszeren belüli útjának végigkövetése:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### A kontextus útjának fő szakaszai:

1. **Felhasználói bemenet**: A felhasználótól származó nyers információ (szöveg, képek, dokumentumok)
2. **Kontextus összeállítása**: A felhasználói bemenet kombinálása a rendszerkontextussal, a beszélgetési előzményekkel és más lekért információkkal
3. **Modellfeldolgozás**: Az MI-modell feldolgozza az összeállított kontextust
4. **Válaszgenerálás**: A modell a megadott kontextus alapján állítja elő a kimenetet
5. **Állapotkezelés**: A rendszer az interakció alapján frissíti a belső állapotát

Ez a szemlélet kiemeli a kontextus MI-rendszerekben betöltött dinamikus szerepét, és fontos kérdéseket vet fel azzal kapcsolatban, hogyan kezeljük legjobban az információkat az egyes szakaszokban.

## A kontextustervezés kialakulóban lévő alapelvei

Ahogy a kontextustervezés területe formálódik, a szakemberek tapasztalatai nyomán néhány kezdeti alapelv kezd kirajzolódni. Ezek segíthetnek az MCP-megvalósításokkal kapcsolatos döntésekben:

### 1. alapelv: Osszon meg releváns, engedélyezett kontextust

A döntéshez szükséges bizonyíték legyen egységes minden olyan összetevőnél, amely
jogosult meghozni a döntést. Ne ossza meg a teljes előzményt, hitelesítő adatokat
vagy bizalmas dokumentumokat csak azért, hogy elkerülje a széttöredezettséget. Válassza ki a releváns bizonyítékokat,
őrizze meg azok eredetét, és érvényesítse az egyes címzettek jogosultságait.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Az MCP-alkalmazásokban kifejezett bizonyítékcsomagokat adjon át az engedélyezett
határokon belül. Az egységesség nem írja felül a legkisebb jogosultság elvét.

### 2. alapelv: Ismerje fel, hogy a műveletek implicit döntéseket hordoznak

A modell minden művelete implicit döntéseket tartalmaz arról, hogyan értelmezze a kontextust. Ha több összetevő eltérő kontextus alapján cselekszik, ezek az implicit döntések ütközhetnek, és következetlen eredményekhez vezethetnek.

Ennek az alapelvnek fontos következményei vannak az MCP-alkalmazásokra nézve:
- Összetett feladatoknál részesítse előnyben a lineáris feldolgozást a töredezett kontextussal végzett párhuzamos végrehajtással szemben
- Minden döntési pontnak azokat a releváns információkat adja meg, amelyek olvasására jogosult
- Őrizze meg a korábbi döntéseket és a forrásazonosítókat anélkül, hogy titkokat továbbítana

### 3. alapelv: Teremtsen egyensúlyt a kontextus mélysége és az ablak korlátai között

Ahogy a beszélgetések és folyamatok egyre hosszabbá válnak, a kontextusablakok végül túlcsordulnak. A hatékony kontextustervezés olyan módszereket vizsgál, amelyek kezelik az átfogó kontextus és a műszaki korlátok közötti feszültséget.

A vizsgált lehetséges megközelítések többek között:
- A lényeges információk megőrzése mellett a tokenhasználat csökkentésére szolgáló kontextustömörítés
- A kontextus fokozatos betöltése az aktuális igényekhez való relevancia alapján
- A korábbi interakciók összefoglalása a fontos döntések és tények megőrzésével

## Kontextuskihívások és az MCP protokolltervezése

A Model Context Protocolt ((MCP-t)) a kontextuskezelés egyedi kihívásainak figyelembevételével tervezték. E kihívások megértése segít megmagyarázni az MCP protokolltervezésének főbb jellemzőit:


### 1. kihívás: A kontextusablak korlátai
A legtöbb MI-modell kontextusablakának mérete rögzített, ami korlátozza, hogy egyszerre mennyi információt tudnak feldolgozni.

**Az MCP tervezési válasza:** 
- A protokoll támogatja a strukturált, erőforrás-alapú kontextust, amely hatékonyan hivatkozható
- Az erőforrások lapozhatók és fokozatosan betölthetők

### 2. kihívás: A relevancia meghatározása
Nehéz meghatározni, hogy mely információk a legrelevánsabbak a kontextusba illesztéshez.

**Az MCP tervezési válasza:**
- A rugalmas eszközök lehetővé teszik az információk igény szerinti dinamikus lekérését
- A strukturált promptok következetes kontextusrendszerezést tesznek lehetővé

### 3. kihívás: A kontextus megőrzése
Az interakciók közötti állapot kezelése a kontextus gondos nyomon követését igényli.

**Az MCP tervezési válasza:**
- Nincs implicit protokoll-munkamenet vagy beszélgetési előzmény
- Az alkalmazás kifejezett állapotát argumentumként vagy engedélyezett azonosítóként kell átadni
- A tárolt azonosító feloldásakor újbóli engedélyezés, lejárat és visszavonás alkalmazandó

### 4. kihívás: Többmódú kontextus
Az adattípusok különböző fajtái (szöveg, képek, strukturált adatok) eltérő kezelést igényelnek.

**Az MCP tervezési válasza:**
- A protokoll kialakítása különféle tartalomtípusokat kezel
- A többmódú információ szabványos megjelenítése

### 5. kihívás: Biztonság és adatvédelem
A kontextus gyakran védendő érzékeny információkat tartalmaz.

**Az MCP tervezési válasza:**
- Világos határok az ügyfél és a kiszolgáló felelősségei között
- Helyi feldolgozási lehetőségek az adatok kitettségének minimalizálására

E kihívások és az MCP által kínált megoldások megértése alapot nyújt a kontextustervezés fejlettebb technikáinak vizsgálatához.

## A kontextustervezés kialakulóban lévő megközelítései

A kontextustervezés területének fejlődésével több ígéretes megközelítés is kialakulóban van. Ezek a jelenlegi gondolkodásmódot tükrözik, nem pedig bevett legjobb gyakorlatokat, és valószínűleg változni fognak, ahogy egyre több tapasztalatot szerzünk az MCP-megvalósításokkal.

### 1. Egyszálú, lineáris feldolgozás

A kontextust elosztó többügynökös architektúrákkal ellentétben egyes szakemberek azt tapasztalják, hogy az egyszálú, lineáris feldolgozás következetesebb eredményeket hoz. Ez összhangban áll az egységes kontextus fenntartásának alapelvével.
Az alábbi ábra azt mutatja, ahogy egy feladat három egymást követő feldolgozási
lépésen halad át, mielőtt eredményt ad.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

A lineáris feldolgozás során minden lépés megkapja az előző lépések eredményeit. Hogy ez
megbízhatóbb vagy hatékonyabb-e a párhuzamos feldolgozásnál, az a feladattól függ;
hasonlítsa össze a két megközelítést ugyanazzal az értékelési adathalmazzal.

### 2. Kontextusdarabolás és rangsorolás

A nagy kontextus kezelhető részekre bontása és a legfontosabb elemek előnyben részesítése.

Kezdje a futtatható [kontextuskiszolgálóval](../../../../05-AdvancedTopics/samples/advanced_server.py) és a
[ügyféllel](../../../../05-AdvancedTopics/samples/advanced_client.py). A kiszolgáló engedélyezési listán szereplő
katalógust és dokumentumerőforrás-sablont tesz elérhetővé; az ügyfél kiválaszt egy dokumentumot, és
kifejezett azonosítót ad át az eszközhívások között. A tesztkörnyezet nem valósít meg darabolást, rangsorolást vagy generálást.

Nagyobb korpusz esetén a rangsorolás előtt engedélyezze a dokumentumokat, bontsa őket
korlátozott méretű darabokra, rangsorolja őket a lekérdezés alapján, és a kiválasztott kontextus
összeállításakor őrizze meg a forrásazonosítókat. Mérje a visszakeresés teljességét és a tokenhasználatot egy
rögzített értékelési adathalmaz alapján. Ez alkalmazásszintű információ-visszakeresési logika, nem az MCP
képessége. Csak releváns, engedélyezett kontextust osszon meg, ne minden rendelkezésre álló
dokumentumot.

A `05-AdvancedTopics`fájlból futtassa a példát:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

A tesztkörnyezet nyilvános, helyi dokumentumokat használ; nem kérdez le élő visszakeresési
indexet, és nem értékeli a modell kimenetét. Ezek külön vizsgálatához állítsa be a
szolgáltatókat, és hasonlítsa össze az eredményeket egy értékelési adathalmazzal.

Ellenőrizze a kimenetben a katalógus bejegyzéseit `security` és `weather`azt, hogy ezt követi-e
a kiválasztott időjárási dokumentum és egy kezdőknek szóló összefoglaló. A kontextusazonosító
a szerveren tárolt állapotra mutat; nem hitelesítő adat és nem protokoll-munkamenet.
Ha az ügyfél nem tudja importálni a `mcp`modult, aktiválja a környezetet a
[modul beállítási útmutatója](../README.md#run-and-validate) szerint, majd futtassa újra.

Próbálja ki ezt az ellenőrzést: ha a kérdés az időjárásra vonatkozik, melyik tesztfájlt
válassza ki, és elküldje-e a teljes katalógust bizalmas kontextusként? Csak
`weather` releváns, engedélyezett információt válasszon ki és küldjön el. A katalógus
mesterséges; a kiválasztása nem bizonyítja egy éles visszakeresési rendszer minőségét.

### 3. Fokozatos kontextusbetöltés

A kontextus igény szerinti, fokozatos betöltése az egyszerre történő betöltés helyett.
Az alábbi ábrán az alkalmazás elküld egy kezdeti kérést, a kiszolgáló minimális kontextussal
kérdezi meg a modellt, majd szükség esetén további kontextust ad hozzá, mielőtt
visszaküldi a végső választ a felhasználónak.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

A fokozatos kontextusbetöltés minimális kontextussal indul, és csak szükség esetén bővíti azt. Ez jelentősen csökkentheti a tokenhasználatot az egyszerű lekérdezéseknél, miközben továbbra is lehetővé teszi az összetett kérdések kezelését.

### 4. Kontextustömörítés és -összefoglalás

A kontextus méretének csökkentése a lényeges információk megőrzésével.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

A kontextustömörítés a következőkre összpontosít:
- A redundáns információk eltávolítása
- A hosszú tartalmak összefoglalása
- A kulcsfontosságú tények és részletek kinyerése
- A kritikus kontextuselemek megőrzése
- A tokenhatékonyság optimalizálása

Ez a megközelítés különösen értékes lehet a hosszú beszélgetések kontextusablakon belüli kezeléséhez, illetve a nagy dokumentumok hatékony feldolgozásához. Egyes szakemberek kifejezetten a kontextus tömörítésére és a beszélgetési előzmények összefoglalására szolgáló, speciális modelleket használnak.


## A kontextustervezés feltáró jellegű szempontjai

A kontextustervezés kialakulóban lévő területének vizsgálatakor érdemes szem előtt tartani néhány szempontot az MCP-megvalósításokkal való munka során. Ezek nem előíró jellegű legjobb gyakorlatok, hanem olyan vizsgálati területek, amelyek az adott felhasználási esetben javulást hozhatnak.

### Gondolja át a kontextussal kapcsolatos céljait

Mielőtt összetett kontextuskezelési megoldásokat vezetne be, fogalmazza meg világosan, mit szeretne elérni:
- Milyen konkrét információkra van szüksége a modellnek a sikeres működéshez?
- Mely információk nélkülözhetetlenek, és melyek csak kiegészítő jellegűek?
- Milyen teljesítménykorlátai vannak (késleltetés, tokenkorlátok, költségek)?

### Vizsgálja meg a rétegzett kontextus megközelítéseit

Egyes szakemberek eredményesnek találják, ha a kontextust fogalmi rétegekbe rendezik:
- **Alapréteg**: A modell számára mindig szükséges alapvető információk
- **Helyzeti réteg**: Az aktuális interakcióhoz kapcsolódó kontextus
- **Támogató réteg**: További, hasznos információk
- **Tartalékréteg**: Csak szükség esetén elért információk

### Vizsgálja meg az információ-visszakeresési stratégiákat

A kontextus hatékonysága gyakran attól függ, hogyan keresi vissza az információkat:
A beágyazás a szemantikai hasonlóság összehasonlítására használt numerikus reprezentáció.

- Szemantikus keresés és beágyazások a fogalmilag releváns információk megtalálásához
- Kulcsszóalapú keresés konkrét tények megtalálásához
- Többféle visszakeresési módszert kombináló hibrid megközelítések
- Metaadatok szerinti szűrés a kategóriák, dátumok vagy források alapján történő szűkítéshez

### Kísérletezzen a kontextus koherenciájával

A kontextus szerkezete és áramlása befolyásolhatja a modell megértését:
- A kapcsolódó információk csoportosítása
- Következetes formázás és rendszerezés használata
- A logikus vagy időrendi sorrend fenntartása, ahol ez megfelelő
- Az ellentmondó információk elkerülése

### Mérlegelje a többügynökös architektúrák kompromisszumait

Bár a többügynökös architektúrák számos MI-keretrendszerben népszerűek, jelentős kihívásokat jelentenek a kontextus kezelése szempontjából:
- A kontextus széttöredezettsége következetlen döntésekhez vezethet az ügynökök között
- A párhuzamos feldolgozás nehezen feloldható konfliktusokat idézhet elő
- Az ügynökök közötti kommunikáció többletterhe ellensúlyozhatja a teljesítménybeli előnyöket
- Az összhang fenntartásához összetett állapotkezelés szükséges

Sok esetben az átfogó kontextuskezeléssel párosított, egyetlen ügynökön alapuló megközelítés megbízhatóbb eredményeket hozhat, mint a töredezett kontextussal dolgozó több specializált ügynök.

### Dolgozzon ki értékelési módszereket

A kontextustervezés időbeli javításához gondolja át, hogyan méri majd a sikert:
- A/B/teszt különböző kontextusszerkezetek összehasonlítására
- A tokenhasználat és a válaszidők nyomon követése
- A felhasználói elégedettség és a feladatvégrehajtási arányok követése
- Annak elemzése, hogy mikor és miért vallanak kudarcot a kontextusstratégiák

Ezek a szempontok a kontextustervezés területén aktívan vizsgált kérdések. A terület fejlődésével várhatóan határozottabb minták és gyakorlatok alakulnak ki.

## A kontextus hatékonyságának mérése: kialakuló keretrendszer

Ahogy a kontextustervezés fogalma kialakul, a szakemberek elkezdik vizsgálni, hogyan mérhető a hatékonysága. Még nem létezik bevett keretrendszer, de számos lehetséges mérőszámot mérlegelnek, amelyek irányt adhatnak a jövőbeli munkának.

### Lehetséges mérési szempontok


#### 1. A bemenet hatékonyságával kapcsolatos szempontok

- **Kontextus-válasz arány**: Mennyi kontextusra van szükség a válasz méretéhez képest?
- **Tokenkihasználtság**: A megadott kontextustokenek hány százaléka befolyásolja a választ?
- **Kontextuscsökkentés**: Mennyire hatékonyan tömöríthetők a nyers információk?

#### 2. Teljesítménnyel kapcsolatos szempontok

- **Késleltetésre gyakorolt hatás**: Hogyan befolyásolja a kontextus kezelése a válaszidőt?
- **Tokenhatékonyság**: Hatékonyan optimalizáljuk a tokenhasználatot?
- **A visszakeresés pontossága**: Mennyire releváns a visszakeresett információ?
- **Erőforrás-kihasználtság**: Milyen számítási erőforrásokra van szükség?

#### 3. Minőségi szempontok

- **A válasz relevanciája**: Mennyire jól ad választ a lekérdezésre?
- **Ténybeli pontosság**: Javítja-e a kontextus kezelése a ténybeli helyességet?
- **Következetesség**: Következetesek-e a válaszok hasonló lekérdezések esetén?
- **Hallucinációs arány**: Csökkenti-e a jobb kontextus a modell hallucinációit?

#### 4. Felhasználói élménnyel kapcsolatos szempontok

- **Utánkövetési arány**: Milyen gyakran van szükségük a felhasználóknak pontosításra?
- **Feladatvégrehajtás**: Sikeresen elérik-e a felhasználók a céljaikat?
- **Elégedettségi mutatók**: Hogyan értékelik a felhasználók az élményt?

### Feltáró mérési megközelítések

Az MCP-megvalósítások kontextustervezésével végzett kísérletezés során érdemes megfontolni az alábbi feltáró megközelítéseket:

1. **Kiindulási értékek összehasonlítása**: Az összetettebb módszerek tesztelése előtt egyszerű kontextuskezelési megközelítésekkel határozzon meg egy kiindulási értéket

2. **Fokozatos módosítások**: Egyszerre csak a kontextuskezelés egyetlen elemét módosítsa, hogy elkülöníthesse annak hatásait

3. **Felhasználóközpontú értékelés**: A mennyiségi mutatókat egészítse ki a felhasználóktól kapott minőségi visszajelzésekkel

4. **Hibaanalízis**: Vizsgálja meg azokat az eseteket, amikor a kontextusstratégiák nem működnek, hogy megértse, hol lehet javítani

5. **Többdimenziós értékelés**: Vegye figyelembe a hatékonyság, a minőség és a felhasználói élmény közötti kompromisszumokat

Ez a kísérleti, több szempontot figyelembe vevő mérési megközelítés összhangban áll a kontextustervezés kialakulóban lévő jellegével.

## Záró gondolatok

A kontextustervezés egy kibontakozó terület, amely kulcsfontosságúvá válhat a hatékony MCP-alkalmazások számára. Ha átgondolja, hogyan áramlik az információ a rendszeren keresztül, olyan AI-élményeket hozhat létre, amelyek hatékonyabbak, pontosabbak és értékesebbek a felhasználók számára.

Az ebben a modulban bemutatott technikák és megközelítések korai elképzelések ezen a területen, nem pedig bevett gyakorlatok. Ahogy fejlődnek az AI-képességek és bővül a tudásunk, a kontextustervezés egy pontosabban körülhatárolt szakterületté válhat. Egyelőre úgy tűnik, a kísérletezés és a gondos mérés kombinációja a leghasznosabb megközelítés.

## Lehetséges jövőbeli irányok

A kontextustervezés területe még korai szakaszban jár, de már több ígéretes irány is körvonalazódik:

- A kontextustervezés alapelvei jelentősen befolyásolhatják a modell teljesítményét, hatékonyságát, a felhasználói élményt és a megbízhatóságot
- Sok felhasználási esetben az átfogó kontextuskezelést alkalmazó, egyszálú megközelítések felülmúlhatják a többügynökös architektúrákat
- A specializált kontextustömörítő modellek az AI-folyamatok általános összetevőivé válhatnak
- A kontextus teljessége és a tokenkorlátok közötti feszültség valószínűleg ösztönzi majd a kontextuskezelés innovációját
- Ahogy a modellek egyre hatékonyabban kommunikálnak az emberihez hasonló módon, a valódi többügynökös együttműködés is megvalósíthatóbbá válhat
- Az MCP-megvalósítások fejlődésük során szabványosíthatják a jelenlegi kísérletezésből kialakuló kontextuskezelési mintákat

Az alábbi ábra egy ciklust szemléltet: a feltárás kialakulóban lévő
mintákhoz vezet, az érvényesítés bevett gyakorlatokhoz, az alkalmazás új kihívásokhoz,
az innováció pedig visszavezet a feltáráshoz.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Források

### Hivatalos MCP-források
- [A Model Context Protocol webhelye](https://modelcontextprotocol.io/)
- [A Model Context Protocol specifikációja](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-dokumentáció](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Vizuális tesztelőeszköz MCP-szerverekhez

### Cikkek a kontextustervezésről
- [Ne építsen többügynökös rendszereket: a kontextustervezés alapelvei](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan meglátásai a kontextustervezés alapelveiről
- [Gyakorlati útmutató ügynökök készítéséhez](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Az OpenAI útmutatója a hatékony ügynökök tervezéséhez
- [Hatékony ügynökök készítése](https://www.anthropic.com/engineering/building-effective-agents) - Az Anthropic megközelítése az ügynökfejlesztéshez

### Kapcsolódó kutatások
- [Dinamikus visszakeresés-kiegészítés nagy nyelvi modellekhez](https://arxiv.org/abs/2310.01487) - Kutatás a dinamikus visszakeresési megközelítésekről
- [Elveszve a közepén: hogyan használják a nyelvi modellek a hosszú kontextusokat](https://arxiv.org/abs/2307.03172) - Fontos kutatás a kontextusfeldolgozási mintákról
- [Hierarchikus, szöveggel vezérelt képgenerálás CLIP-latensekkel](https://arxiv.org/abs/2204.06125) - A DALL-E 2 tanulmánya, amely betekintést nyújt a kontextus strukturálásába
- [A kontextus szerepének vizsgálata a nagy nyelvi modellek architektúráiban](https://aclanthology.org/2023.findings-emnlp.124/) - Friss kutatás a kontextuskezelésről
- [Többügynökös együttműködés: áttekintés](https://arxiv.org/abs/2304.03442) - Kutatás a többügynökös rendszerekről és kihívásaikról

### További források
- [Beszélgetési előzmények és kontextusablakok kezelése](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dinamikus közösségválasztás](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel-dokumentáció](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Mi következik? 

**Előző:** [Foundry-ügynök integrációja](../mcp-foundry-agent-integration/README.md) ·
**Következő:** [Egyéni MCP-átvitel](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->