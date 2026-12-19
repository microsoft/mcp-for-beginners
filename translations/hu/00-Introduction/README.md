# Bevezetés a Model Context Protocolba (MCP)

[![Opcionális videó: bevezetés a Model Context Protocolba](../../../translated_images/hu/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

A videó megtekintése nem kötelező; ez az írásos lecke tartalmazza a szükséges információkat.
A videóhoz angol automatikus felirat készült, de annak pontosságát nem
ellenőrizték. Előfordulhat, hogy a protokoll egy korábbi verzióját mutatja be.

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Előfordulhat, hogy egy AI-asszisztensnek meg kell keresnie egy dokumentumot, vagy ki kell számítania egy eredményt, mielőtt
válaszol. Hogyan kapcsolódik az alkalmazása ezekhez a funkciókhoz anélkül, hogy
mindegyikhez külön integrációt készítene? Az MCP közös módot biztosít arra, hogy az
alkalmazás kommunikáljon az ezeket kínáló szoftverekkel.

**Becsült idő:** 20–40 perc a fogalmak áttekintéséhez, a beállítás nélkül. A lecke elolvasásához
és a gondolatébresztő feladat elvégzéséhez nincs szükség telepítésre, fiókra, API-kulcsra vagy programozási tapasztalatra.
Az AI-asszisztensek ismerete hasznos, de nem feltétel.
A lecke végén található opcionális helyi gyakorlat további
45–90 percet vesz igénybe, a csomagok letöltése nélkül számítva.

## Tanulási célok

A lecke végére képes leszel:

- Elmagyarázni, mit kapcsol össze az MCP, és miért hasznos a közös protokoll.
- Azonosítani a gazdagépet, az ügyfelet, a kiszolgálót és a modellt egy egyszerű interakcióban.
- Megkülönböztetni az eszközöket, az erőforrásokat és a promptokat.
- Leírni, hol kapnak szerepet az engedélyek és a felhasználói jóváhagyás egy eszközkérés során.

## Mi a Model Context Protocol?

A **Model Context Protocol (MCP)** egy **nyílt protokoll,** amelyen keresztül az AI-
alkalmazások adatforrásokhoz és műveletekhez kapcsolódnak. A **protokoll** üzenetváltási szabályok összessége.
A **nagy nyelvi modell ((LLM))** olyan modell, amelyet nyelvértésre
és -generálásra tanítottak. Az **eszköz** az alkalmazás által
kérhető művelet, például keresés vagy számítás. Az MCP- **kiszolgáló** olyan program,
amely eszközöket vagy adatokat kínál. Az MCP- **ügyfél** az alkalmazás azon része, amely
kéréseket küld egy kiszolgálónak. Az alkalmazásprogramozási felület ((API)) olyan
mód, amellyel egy szoftver egy másik komponens funkcióit kérheti. Egy LLM
javasolhat egy műveletet, de az alkalmazás dönti el, hogy végrehajtja-e, és milyen
eredményeket oszt meg a modellel.

---

## Miért fontos a közös protokoll?

Az AI-alkalmazások fejlődésével egy közös protokoll megkönnyítheti az integrációk
kialakítását, módosítását és újrafelhasználását. Az MCP ebben segít:

- Közös felületet biztosít az alkalmazások ügyfelei és a kiszolgálók között
- Csökkenti a törékeny, egyszeri, egyedi megoldások számát
- Lehetővé teszi a kompatibilis kiszolgálók újrafelhasználását különböző gazdaalkalmazásokban

Kövesd a
[hivatalos MCP-repozitóriumot](https://github.com/modelcontextprotocol/modelcontextprotocol)
a protokoll változásaiért és irányításáért. A nyílt protokoll nem garantálja,
hogy minden megvalósítás ugyanazt a verziót vagy opcionális funkciókat támogatja.

## Hogyan csökkenti az MCP az ismétlődő integrációs munkát?

Közös protokoll nélkül egy alkalmazásnak minden eszközhöz vagy adatforráshoz
külön integrációra lehet szüksége. Az MCP ezt az ismétlődő munkát részben
közös üzenetekkel váltja ki. Minden kiszolgálónak továbbra is saját integrációra van szüksége az általa elérhetővé tett szolgáltatással,
és a kompatibilitás, valamint a karbantartás továbbra is fontos.

### A közös protokoll előnyei

| Előny | Leírás |
| --- | --- |
| Kompatibilitás | Közös mód arra, hogy különböző alkalmazások kommunikáljanak |
| Következetesség | Közös üzenetformátumok |
| Újrafelhasználás | A kiszolgálók megoszthatók az őket használni jogosult gazdaalkalmazásokkal |
| Gyorsabb fejlesztés | A megosztott könyvtárak csökkentik az ismétlődő integrációs munkát |

---

## Az MCP architektúrája

Az MCP **ügyfél–kiszolgáló modellt**, követ, amelyben:

- **Az MCP-gazdák** olyan alkalmazások, például kódszerkesztők vagy asszisztensek, amelyek összehangolják
  a modell elérését, a felhasználói interakciót és az engedélyeket. A gazda helyi modellt
  vagy távoli modell-szolgáltatót is használhat.
- **Az MCP-ügyfelek** a gazdán belüli protokollkomponensek, amelyek kéréseket küldenek az
  MCP-kiszolgálóknak.
- **Az MCP-kiszolgálók** eszközöket, erőforrásokat, promptokat és más protokollfunkciókat kínálnak.

### Mit kínálhat egy kiszolgáló?

- **Erőforrások** – Az ügyfél által olvasható adatok, például egy dokumentum.
- **Promptok** – Újrafelhasználható üzenetsablonok, amelyek segítik a felhasználókat vagy az alkalmazásokat
  a modell irányításában.
- **Eszközök** – Az ügyfél által kérhető műveletek, például keresés vagy számítás.

A következő opcionális protokollrészletekre a feladat elvégzéséhez nincs szükség:

- **További bemenet** – Ha egy kiszolgálónak további információra van szüksége egy
  művelet befejezéséhez, megkérheti a gazdát, hogy kérje be ezt az információt. A gazda megkérdezheti
  a felhasználót, ellenőrizheti a szabályait, majd új kérést küldhet a jóváhagyott válasszal.
- **Mintavételezés** – Egy korábbi funkció, amely lehetővé tette, hogy a kiszolgáló megkérje a gazdát a modell
  használatára. A mintavételezés elavult (új megvalósításokhoz már nem ajánlott
  az MCP-ben) funkcióként `2026-07-28`. Az új kiszolgálóknak nem szabad bevezetniük a mintavételezést.
  Ha egy kiszolgálónak modellre van szüksége, külön, jóváhagyott kapcsolaton keresztül használhat egy
  modellt kínáló szolgáltatást. Az MCP nem futtat modelleket.
- **Gyökérkönyvtárak** – Egy korábbi funkció, amellyel fájlrendszerbeli helyeket lehetett megosztani a kiszolgálóval.
  A gyökérkönyvtárak elavultak (új megvalósításokhoz már nem ajánlottak) az MCP-ben
  `2026-07-28`. Helyettük eszközbemeneteket, erőforrás-azonosítókat vagy megbízható kiszolgáló-
  konfigurációt használj.

### Hogyan haladnak az üzenetek?

Az MCP meghatározza az üzeneteket és azok továbbításának módját is:

- **Üzenetek**: Az MCP a JSON-RPC 2.0-t használja, amely a szoftverek közötti üzenetküldés
  és -fogadás elterjedt módja.
- **Átvitel**: A szabványos bemenet és kimenet ((stdio)) lehetővé teszi, hogy a gazda kommunikáljon
  egy helyi programmal. A Streamable HTTP HTTP-n keresztül kapcsolódik egy kiszolgálóhoz; a
  kiszolgáló ugyanazon a számítógépen vagy egy másikon is futhat. Használhat kiszolgáló által küldött
  eseményeket ((SSE),) hogy a választ részenként küldje el, amint azok elkészülnek. A régebbi HTTP+SSE
  átviteli mód elavult, (új megvalósításokhoz már nem ajánlott.).

Az üzenetek részleteit egyelőre nem kell megjegyezned. Az MCP-ben `2026-07-28`, minden
kérés protokoll- és ügyféladatokat tartalmaz a metaadatokban ((kiegészítő
információ, amely a kéréshez van csatolva)). A kiszolgáló tájékoztathatja az ügyfelet arról, hogy mely
funkciókat támogatja. Ha a protokollverzióik nem egyeznek, a kiszolgáló
hibát ad vissza. Az alkalmazás felel továbbra is saját állapotának követéséért, és azért, hogy eldöntse,
ki hajthat végre egy-egy műveletet.

---

## Hogyan működik egy MCP-kérés?

Például egy asszisztens egy számológép-kiszolgálót használhat egy kérdés megválaszolásához:

1. A felhasználó kérdést tesz fel a gazdának. A gazda ellenőrzi, milyen funkciókat kínál a kiszolgáló,
   majd MCP-ügyfelén keresztül lekéri az elérhető eszközöket.
2. A modell megkapja az engedélyezett kontextust és az eszközök leírását, majd javasolhat
   egy eszközhívást.
3. A gazda ellenőrzi, hogy a szabályai engedélyezik-e a műveletet, beszerzi a szükséges jóváhagyást,
   majd az ügyfélen keresztül elküldi a hívást. A kiszolgáló önállóan ellenőrzi,
   hogy engedélyezett-e a kérés.
4. A kiszolgáló végrehajtja a műveletet, és visszaküldi az eredményt a gazdának. A
   gazda megoszthatja azt a modellel, majd megjeleníti a választ a felhasználónak.

A következő ábra egy opcionális második kiszolgálót is bemutat. A gazda
az MCP-ügyfelektől elkülönülten kommunikál a modellel.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Szöveges leírás:** Az alkalmazás külön kommunikál az AI-modellel. Egy
MCP-ügyféllel egy helyi számológép-kiszolgálóval, egy másikkal pedig egy távoli keresőkiszolgálóval kommunikál.
A felhasználó kérdést küld az alkalmazásnak,
és megkapja a választ.

## Kiszolgáló létrehozása később

Az MCP-kiszolgálók lehetővé teszik, hogy az AI-alkalmazások több eszközt és adatot használjanak.

Az alapfogalmakat bemutató lecke után az első lépésekről szóló leckék végigvezetnek
egy kiszolgáló és egy ügyfél létrehozásán. A szoftverfejlesztői készlet ((SDK)) olyan
könyvtárakat és példákat kínál, amelyekkel MCP-vel dolgozhatsz:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Az [első kiszolgáló létrehozásáról szóló lecke](../03-GettingStarted/01-first-server/README.md) a
gyakorlati kezdőpont az alapfogalmak után. A
[gyakorlati megvalósítások](../04-PracticalImplementation/README.md) pedig
opcionális, később használható referenciák. Kövesd az egyes leckék beállítási és kompatibilitási
útmutatóját; az SDK verziója önmagában nem garantálja a protokollkompatibilitást.

## Példák az MCP használatára

Az MCP segítségével az AI-alkalmazások különféle eszközöket és adatokat használhatnak:

| Alkalmazás | Leírás |
| --- | --- |
| Üzleti információk | Információk keresése jóváhagyott üzleti rendszerekben |
| Többlépéses feladatok | Engedélyezett eszközök kombinálása egy feladat elvégzéséhez |
| Szöveges, képi és hangalkalmazások | Támogatott tartalomtípusok kezelése |
| Aktuális adatok | Friss információk lekérése egy adatforrásból |

### Közös felület, nem modell-API

A USB-C hasonlat segít megérteni a közös felületet, de vannak
korlátai. Az MCP szabványosítja az alkalmazásügyfelek és a kiszolgálók közötti kommunikációt,
de nem azt, hogyan hoz létre választ egy nyelvi modell, és azt sem, hogyan működik minden szolgáltatás. Egy kiszolgálónak
továbbra is szüksége van kódra az adatforráshoz való kapcsolódáshoz, a gazdának pedig
kapcsolódnia kell egy nyelvi modellhez, ellenőriznie kell az engedélyeket, és támogatnia kell ugyanazt az MCP-
verziót, mint a kiszolgálói.

Egy kiszolgáló több eszközt is kínálhat. Minden eszköznek van neve, leírása és
bemeneti sémája ((az általa elvárt információ leírása)). Egy kompatibilis
ügyfél listázhatja az eszközöket, és kérheti, hogy a kiszolgáló futtasson egyet. Az eszköz a kiszolgáló által kínált egyetlen
művelet, nem pedig a kiszolgáló másik elnevezése.

### Hozzáférés az információkhoz

A kiszolgáló információkat is elérhetővé tehet az alkalmazás számára. Például egy
kiszolgáló lehetővé teheti az alkalmazásnak, hogy dokumentumokat keressen egy vállalati könyvtárban. Egy másik
kiszolgáló e-mail-küldésre vagy rekordok frissítésére szolgáló eszközöket kínálhat. Az ügyfél például elolvashat egy
dokumentumot erőforrásként, vagy megkérheti a kiszolgálót egy keresőeszköz futtatására; az erőforrások és az
eszközök különböző funkciók.

Miután beállították a kiszolgálót, és jóváhagyták a használatát, a gazda lekérdezheti, milyen
funkciókat kínál, és szabványos formátumban listázhatja az engedélyezett eszközöket vagy erőforrásokat.
Továbbra is szükség lehet konfigurációra, bejelentkezési adatokra, felhasználói jóváhagyásra vagy támogatott modellre.
A visszakapott leírások és tartalmak nem megbízható adatok, nem pedig
engedélyek arra, hogy felülírják a gazda szabályait.

A következő ábra azt mutatja, ahogy egy alkalmazás két kiszolgálót használ különböző
információkhoz és műveletekhez.

### Példa: két kiszolgálót használó alkalmazás

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Szöveges leírás:** A felhasználó kérdést tesz fel az alkalmazásnak. Az alkalmazás
egy modellkapcsolaton keresztül kommunikál az AI-modellel, két külön MCP-ügyféllel pedig két
kiszolgálóval. Mindkét kiszolgáló nyújthat információkat és eszközöket. Az alkalmazás
szabályozza, mely eredményeket osztja meg a modellel.

A gazda több kiszolgálótól származó, engedélyezett eszközöket és adatokat egyesít. Az MCP nem
kapcsolja össze automatikusan a kiszolgálókat. Egy kiszolgáló MCP-
ügyféllel is kapcsolódhat egy másik kiszolgálóhoz, ehhez azonban saját beállításra,
bejelentkezési adatokra, engedélyekre és biztonsági ellenőrzésekre van szükség.

A kiszolgálók összekapcsolása nem egyesíti az engedélyeiket. Minden kapcsolatnak csak a szükséges
hozzáférést add meg. Soha ne add át az egyik szolgáltatás hozzáférési tokenjét ((egy olyan hitelesítő adatot, amely
igazolja a hozzáférést)) egy másik szolgáltatáshoz.

### Opcionális: további bemenet eszközhívás közben

Ez a választható példa a fent ismertetett kiegészítő bemeneti funkciót mutatja be részletesebben. Ha egy
kiszolgáló nem tud befejezni egy műveletet további információ nélkül, kéri azt a gazdától.
A gazda dönti el, hogy megkérdezi-e a felhasználót, és hogy a válasz megengedett-e.
Ezután új kérést küld a kiszolgálónak. A kiszolgáló visszaküldi az eredményt a gazdának,
amely eldönti, milyen információt oszt meg a modellel.

## Gyakorlati előnyök és korlátok

Az MCP segíthet az alkalmazásoknak:

- **Aktuális információk keresése**: A modellek a tanítóadataikon kívüli forrásokból is
  használhatnak információkat.
- **Speciális műveletek használata**: A modellek olyan feladatok elvégzésére kérhetik meg az eszközöket, amelyeket önállóan nem tudnak
  végrehajtani.
- **További kontextus használata**: A lekért információ segíthet egy kérdés megválaszolásában,
  de lehet hiányos, téves vagy rosszindulatú, ezért ellenőrizni kell.
- **A megosztott adatok szabályozása**: A gazda korlátozhatja, milyen adatok jutnak el a modellhez.
  Az MCP önmagában nem garantálja az adatvédelmet, és nem akadályozza meg, hogy bizalmas adatok kerüljenek
  a promptokba, naplókba vagy eszközök eredményeibe.

## Opcionális gyakorlati feladat: helyi számológép-kiszolgáló futtatása

Az alábbi gondolatébresztő feladathoz nincs szükség szoftverre. Ha szeretnéd látni, hogyan kommunikál egy MCP-
ügyfél egy valódi kiszolgálóval, futtasd a repozitórium Python-alapú számológép-
tesztjét. A teszt helyi folyamatként indítja el a kiszolgálót, ellenőrzi annak protokoll-
támogatását, majd meghívja a számológép eszközeit szabványos bemeneten és kimeneten
((stdio)). Nem hív felhőszolgáltatást, és nem igényel API-kulcsot. A kiszolgáló forráskódja
és tesztjei itt találhatók:
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Követelmények:** A repozitórium helyi példánya, CPython 3.13.17 és
internetkapcsolat a csomagok letöltéséhez. Töltsd le és csomagold ki a repozitóriumot,
vagy használj egy már meglévő helyi példányt. Az alábbi parancsokban a repozitórium gyökérkönyvtára az a
mappa, amely a `03-GettingStarted`fájlt tartalmazza; innen indítsd a parancsokat. A példában a Python
MCP SDK 2.3.0-s verziója van rögzítve. Ezek a parancsok virtuális környezetet hoznak létre a
példamappában, így a csomagok nem a rendszer Python-telepítésébe kerülnek. Nem
kell aktiválnod a környezetet, és a kiszolgálót sem kell önállóan elindítanod.

1. Lépj a példamappába, és ellenőrizd, hogy telepítve van-e a Python. A verziót kiíró
   parancsnak a következőt kell jeleznie: `Python 3.13.17`.
2. Hozz létre elszigetelt környezetet, telepítsd a példa és a teszt függőségeit,
   majd futtasd a tesztet.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS és Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Várt eredmény:** A Pytest eredménye: `1 passed`. A teszt megerősíti, hogy az
ügyfél felismeri a kiszolgáló MCP-támogatását, `2026-07-28`majd meghívja a
számológépes eszközökkel ellenőrizd, hogy az összeadás, a kivonás, a szorzás és a
osztás a várt eredményt adja-e, az osztás nullával pedig hibát jelez-e.

**Hibaelhárítás:** Ha a Python más verziót jelez, telepítsd a CPythont
3.13.17-es verzióban, és ezzel az interpreterrel hozd létre a környezetet. Ha ezt látod:
`ModuleNotFoundError` esetén `mcp` vagy `pytest`, futtasd újra a `pip install` parancsot
fent, majd futtasd a tesztet ugyanannak a virtuális környezetnek a Python
végrehajtható fájljával. Ha nem találod a mintamappát, térj vissza a tároló gyökérkönyvtárába
és próbáld újra. A sikertelen teszt tartalmazza a figyelmet igénylő állítást vagy szerverhibát;
ne tekintsd sikeres eredménynek.

## Gyakorlat: kövess nyomon egy kérést

Ehhez a gyakorlathoz nincs szükség szoftverre vagy fiókra. Képzeld el, hogy megkéred az asszisztenst,
hogy számoljon ki valamit `12 + 8`. A gazdagépén elérhető egy számológép MCP-szerver.

1. Azonosítsd a gazdagépet, a klienst, a szervert és a modellt ebben a helyzetben.
2. Kövesd végig a kérést a felhasználó kérdésétől a válaszig. Ki dönti el,
   hogy lefusson-e a javasolt számítás?
3. Ha a szerver egy fájlt törlő eszközt is kínál, elegendő-e önmagában a modell
   javaslata a művelet engedélyezéséhez?

### Ellenőrizd, hogy megértetted-e

1. Az asszisztensalkalmazás a **gazdagép**. Az MCP **kliense** kéréseket küld
   a számológép **szervernek**. A nyelvi **modell** értelmezi
   a kérdést, és javaslatot tehet a számításra.
2. A gazdagép megadja a modellnek az engedélyezett eszközök leírását. Ha a modell
   számítást javasol, a gazdagép ellenőrzi a szabályzatot és a szükséges jóváhagyásokat,
   majd a kliense elküldi a kérést a szervernek. A szerver visszaküldi `20`;
   az eredményt, amelyet a gazdagép továbbíthat a modellnek, és megjelenítheti válaszként. Ebben a gondolatkísérletben
   valójában egyetlen szerver sem futott.
3. Nem. A gazdagépnek kell érvényesítenie a szabályzatát és beszereznie a szükséges jóváhagyásokat;
   a szerver pedig önállóan érvényesíti a hozzáférés-vezérlést. Az eszközök eredményeit
   nem megbízható adatként kezeld, ne pedig olyan utasításként, amellyel megkerülhetők ezek az ellenőrzések.

Ha összekeverted a klienst és a szervert, tekintsd át újra a [MCP architektúráját](#mcp-architecture)
és olvasd el az ábra utáni szöveges leírást. Ha nem vagy biztos a jóváhagyás kérdésében, nézd át:
Hogyan működik egy MCP-kérés? [Hogyan működik egy MCP-kérés?](#how-an-mcp-request-works).

## A legfontosabb tudnivalók

Az MCP használatának legfontosabb tudnivalói:

- **Az MCP** szabványosítja, hogyan kommunikálnak az alkalmazások kliensei az eszközöket és adatokat
  kínáló szerverekkel; a modellintegráció ettől különálló
- Megkönnyíti **eszközök és adatok hozzáadását** egy alkalmazáshoz
- Egységes **üzeneteket** használ a kommunikációhoz
- Lehetővé teszi az alkalmazások számára, hogy **újra felhasználják a kompatibilis szervereket** több feladathoz

## További források

- [MCP GitHub-tároló](https://github.com/modelcontextprotocol)

## Folytasd az ismerkedést

Előző: [A tananyag áttekintése](../README.md) · Következő:
[Alapfogalmak](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->