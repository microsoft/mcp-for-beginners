# Közösség és hozzájárulások

Ez a lecke az alábbi dokumentumra összpontosít [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült idő:** 20–40 perc, a beállítási időt nem számítva.
Az opcionális [CSV-gyakorlati feladat](samples/python/README.md) becslések szerint
45–90 percet vesz igénybe, a beállítási időt nem számítva.

**Mielőtt elkezdenéd:** Végezd el a [05. modul haladó témakörei](../05-AdvancedTopics/README.md),
vagy szükség szerint tekintsd át a leckéit. Tudnod kell, hogyan hív meg egy MCP-kliens egy
szervereszközt, és magabiztosan kell olvasnod a Python-függvényeket és a JSON-t. Az
opcionális gyakorlathoz terminálra és Pythonra is szükséged lesz; a példában található README
útmutatást ad a beállításhoz.

[![Hogyan járulhatsz hozzá az MCP-hez: eszközökkel, dokumentációval, kóddal és egyebekkel](../../../translated_images/hu/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Válaszd ki a képet a lecke megtekintéséhez. Használd az alábbi verziózott forrást, ha
a videó régebbi SDK-szintaxist vagy közreműködési eljárásokat mutat be.

## Áttekintés

Közreműködés a Model Context Protocol (MCP) terén dokumentációval, hibajelentésekkel,
szoftverfejlesztői készlet (SDK) javításaival és önállóan karbantartott
kiszolgálókkal. Ez a lecke közösségi útmutatást párosít egy futtatható eszközzel a
vesszővel elválasztott értékek (CSV), a táblázatos adatok szöveges formátuma.

Az SDK egy olyan könyvtár, amely segít a protokoll megvalósításában. A példa a következőt használja
Python SDK `mcp==2.3.0` és a CPython `3.13.17`. A csomagverziója és a
protokollrevízió különböző azonosítók.

## Tanulási célok

A lecke végére képes leszel:

- Találd meg a megfelelő MCP-közösséget és közreműködési csatornát.
- Különítsd el a specifikáció módosításait az SDK- és szerver-hozzájárulásoktól.
- Futtass és fedezz fel egy egyéni MCP-eszközt.
- Készíts elő egy célzott hozzájárulást reprodukálható bizonyítékokkal.
- Magyarázd el, hogyan lehet megosztani egy szervert anélkül, hogy protokollszintű csomag-API-t találnál ki.

## Az MCP közösségi ökoszisztémája

A protokoll karbantartói, az SDK-k karbantartói, a szerverkészítők, az integrációs szolgáltatók,
és a felhasználók különböző adattárakban járulnak hozzá. A projekt
közreműködési útmutatójával kezdd, és ne feltételezd, hogy mindenhol ugyanaz az eljárás érvényes.
Egy **hibajegy** egy problémát vagy javaslatot ír le; egy **módosítási kérelem (PR)** egy konkrét változtatást javasol
A szerver olyan műveleteket tesz elérhetővé, amelyeket
**eszközöknek neveznek**, az ügyfél pedig a gazdagépe nevében kéri ezeket a műveleteket.

### Hivatalos csatornák és források

- [MCP GitHub-szervezet](https://github.com/modelcontextprotocol)
- [MCP-dokumentáció](https://modelcontextprotocol.io/)
- [MCP-specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP-kommunikációs csatornák](https://modelcontextprotocol.io/community/communication)
- [Munkacsoportok és érdeklődési csoportok](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referenciakiszolgálók](https://github.com/modelcontextprotocol/servers)
- [A hivatalos SDK áttekintése](https://modelcontextprotocol.io/docs/sdk)
- [MCP-nyilvántartás](https://modelcontextprotocol.io/registry/about)

### Közösségi erőforrások

A közösség által karbantartott címtárak, például
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) és
[PulseMCP](https://www.pulsemcp.com/) segítenek projektek felfedezésében. Ezek nem
bizonyítékai annak, hogy egy szerver biztonságos, karbantartott vagy kompatibilis a gazdagépeddel.
Ellenőrizd a forráskódját, a kiadási előzményeit, a kért engedélyeket és a tesztelési bizonyítékokat.
Az aktuális beszélgetési csatornák megkereséséhez használd a hivatalos kommunikációs oldalt
ahelyett, hogy ellenőrizetlen meghívóra vagy címkére hagyatkoznál.

## Hozzájárulás az MCP-hez

### Válaszd ki a megfelelő hozzájárulást

A **séma** az adatok szerkezetét írja le. A **regressziós teszt** észleli a
korábban tapasztalt problémát, ha az visszatér.

| Hozzájárulás | Mellékelendő bizonyítékok |
| --- | --- |
| Specifikáció vagy séma | Probléma, átdolgozás, csoportos megbeszélés, prototípus |
| SDK-hibajavítás | Pontos kiadás, reprodukció, sikertelen regressziós teszt |
| Dokumentáció | Forrásokkal alátámasztott javítás, hivatkozások, futtatható példák |
| Új eszköz vagy szerver | Verziók, sémák, korlátok, tesztek, telepítés |
| Közösségi támogatás | A reprodukció részletei személyes adatok nélkül |

Protokollmódosításokhoz használd a specifikációhoz való hozzájárulási útmutatót, az érintett
SDK hibáihoz az SDK hibakövetőjét, dokumentációs javításokhoz pedig a dokumentációs tárház útmutatóját
Az új szerverek saját tárházukban is lehetnek.

A dokumentáció, a hibajegyek priorizálása, a tesztelés, a mentorálás és az akadálymentesítés javítása
szintén értékes hozzájárulásnak számítanak. Tartsd be minden adattár magatartási kódexét,
licencét, közreműködési követelményeit és a mesterséges intelligencia által nyújtott segítség feltüntetésére vonatkozó szabályzatát.

### Specifikációs közreműködési folyamat

A [hivatalos hozzájárulási útmutató](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
konkrét megvalósítási bizonyítékot követel meg, és a javaslatokat a
[Specifikációfejlesztési javaslat (SEP) folyamatán keresztül](https://modelcontextprotocol.io/community/sep-guidelines).
A javaslat megfogalmazása előtt beszéld meg azt az illetékes munkacsoporttal, és
szerezz támogatást, mielőtt a SEP pull requestet felülvizsgálatra késznek jelölnéd.

Az ellenőrzés időpontjában csak a `modelcontextprotocol` GitHub
szervezet tagjai küldhetnek be pull requesteket a specifikációs tárolóba.
A nem tagok a hozzá tartozó hibajegy-sablonokat vagy munkacsoportokat használják, hogy egy módosítást
elbíráljanak. Ez a korlátozás nem általános érvényű az SDK-kra vagy a független
szerver-repozitóriumokra; olvassák el azok saját útmutatóit.

### A cél repository beállítása

Specifikációs munkához kövesd az aktuális
[beállítási utasításokat](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Használd annak `.nvmrc` (Node-verzióját) és zárolófájlját (függőségi verzióit), ne pedig a
egy nem kapcsolódó SDK futtatókörnyezeti követelményeit. Az alábbi szkriptneveket összevetettük
[`package.json` a `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Feladat | Upstream szkript |
| --- | --- |
| TypeScript-sémaforrás ellenőrzése | `npm run check:schema:ts` |
| Sémaartefaktumok újragenerálása | `npm run generate:schema` |
| Dokumentáció ellenőrzése | `npm run check:docs` |
| Forráskód és dokumentáció formázása | `npm run format` |
| Dokumentáció előnézete | `npm run serve:docs` |

A helyi CSV-gyakorlat nem futtatja ezeket a upstream parancsokat. Néhányhoz egy
POSIX-kompatibilis shellre, például Bashre van szükség; tekintsd meg az upstream útmutatót a
környezetedhez. Ne szerkeszd kézzel a generált sémaartefaktumokat.

## Hozzájárulási feladat: helyi CSV-szerver

Az MCP-eszköz egy szerver által biztosított művelet, nem pedig egy
protokoll által meghatározott „standard könyvtár” alosztálya. Ez a tananyaghoz készített példa a hivatalos Python SDK
a hivatalos Python SDK `MCPServer` és `@mcp.tool()` API-jait használja.

Nyisd meg a [futtatható mintát és a beállítási útmutatót](samples/python/README.md).
A gyakorlat opcionális: elolvashatod a közreműködési útmutatót, és folytathatod
a 07. modulra bármi telepítése nélkül. A program szabványos
bemenetet és kimenetet (stdio)használ, amely helyi folyamatok közötti csatorna.
A teljes forráskód:

- [Szerver](../../../06-CommunityContributions/samples/python/csv_server.py): CSV összegzése, sorok szűrése egy
  szó szerinti részkarakterlánc alapján, vagy a sorok JSON-kompatibilis rekordokká alakítása.
- [Kliens](../../../06-CommunityContributions/samples/python/client.py): indítsa el a szervert stdio-n keresztül, küldjön
  felderítési kérést, listázza az eszközét, és próbálja ki az egyes műveleteket.
- [Tesztek](../../../06-CommunityContributions/samples/python/test_csv_server.py): a CSV-viselkedés, a korlátozott
  bemenetek, a látható hibák és a tényleges protokollkérések ellenőrzése.

A feladat csak CSV-szöveget fogad el. Nem tölt le URL-eket, nem olvas be helyi fájlokat,
nem tölt be modelleket, és nem igényel pandas használatát. A bemenet legfeljebb 16 384 bájt UTF-8
(karakterkódolás), 100 adatsor és 32 oszlop lehet. Elutasítja
az ismétlődő vagy üres fejléceket, valamint az inkonzisztens sorhosszakat. A CSV-értékek karakterláncok maradnak:
az átalakítás nem következtet
numerikus típusokra, nem hajt végre képleteket, és nem módosít fájlokat.

### Javíts ki egy hibát

Tegyük fel, hogy egy CSV-szűrő helytelenül reguláris kifejezésként kezeli a felhasználó keresési értékét.
Egy szó szerinti `.` ezután szinte minden sort illesztene, nem pedig egy
pontot. A minta
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) rögzíti a kívánt
viselkedést egy valódi eszközhívással. Ez tananyaggyakorlat, nem pedig annak állítása,
hogy egy hivatalos SDK tartalmazza ezt a hibát.

Közreműködés egy meglévő projektben:

1. Reprodukálja a jelentett viselkedést az adott pontos verzióban.
2. Adjon hozzá egy célzott regressziós tesztet, amely a javítás előtt megbukik.
3. Végezze el a lehető legkisebb módosítást, és futtassa a projekt által előírt ellenőrzéseket.
4. A PR-ben ismertesse az okot, az elvárt viselkedést és a tapasztalt eredményeket.

### Az eszköz kibővítése

Válasszon ki egy fejlesztést, például egy oszloprészhalmaz kiválasztását. Határozza meg a
bemeneti/és kimeneti szerződést, őrizze meg a meglévő korlátokat, utasítsa el az ismeretlen oszlopokat,
és adjon hozzá egy valódi kliensoldali tesztet a megvalósítás módosítása előtt. Ne adjon vissza
sikerüzenetet egy még meg nem valósított művelethez.

A szerver már megvalósítja az összegzést, a szűrést és az átalakítást. Egy transzformációs
műveletet szándékosan nem hirdetünk meg; annak hozzáadása bővítési feladat,
nem pedig egy sikeres válasz mögé rejtett, befejezetlen útvonal.

### A jelenlegi protokoll működésének megértése

MCP `2026-07-28` minden kérésben továbbítja a verziót, az identitást és a képességeket;
nem használ inicializálási kézfogást vagy MCP-munkamenet-azonosítót. Lásd
[verziókezelés és kompatibilitás](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

A mintakliens az `server/discover` kérést küldi el, hogy megkérdezze a szervert, melyik protokoll
verzióit és képességeit támogatja. Ellenőrzi a választ, és kiválasztja a
célrevíziót. A rögzített Python-kliens egyébként használhat helyben létrehozott
felderítési eredményt, ezért a kifejezett kérés a tényleges szervert ellenőrzi. Ezután
felsorolja az eszközt, és valódi stdio-hívásokat hajt végre.

Az SDK állítja elő és ellenőrzi az eszköz bemeneti sémáját (az
elfogadott argumentumok leírása) az annotációkkal ellátott függvényaláírásából. Az alkalmazás
ellenőrzése továbbra is érvényesíti az UTF-8-bájtszám- és sorkorlátokat.
Az érvénytelen CSV esetén az eszköz hibaeredményt ad vissza, nem kitalált adatokat vagy sikeres
üres választ. A tesztek a nem támogatott protokollverzió elutasítását is ellenőrzik.

## MCP-szerverek létrehozása és megosztása

### Használjon hivatalos SDK-t

Az [SDK áttekintése](https://modelcontextprotocol.io/docs/sdk) hivatkozásokat tartalmaz a nyelvi
implementációkra és azok támogatási szintjeire. Másik nyelv esetén kezdd az
adott nyelv aktuális példáival és csomagjegyzékeivel, ne pedig a Python
osztályneveit találgatott API-kra fordítsd le.

Ennek a modulnak a futtatható példája Pythonban készült. Másik nyelv esetén kövesse annak
SDK-hozzájárulási útmutatóját, és közzététel előtt ellenőrizze a kiválasztott kiadást.

### Oszd meg a kódot és a telepítési útmutatót

Ossz meg egy szervertárat licenccel, rögzített függőségekkel, futtatható
forráskóddal, tesztekkel és README-fájllal. Dokumentáld a kommunikációját, a támogatott protokoll
verzióit, a bemeneti/és kimeneti sémákat, a hibás eseteket, az engedélyeket és az erőforrás-korlátokat.
Különböztesd meg a helyi stdio-folyamatot a távoli szolgáltatástól.

Python-csomag terjesztése esetén kövesse a
[Python-csomagolási felhasználói útmutatót](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Használja annak aktuális `pyproject.toml` munkafolyamatát, és tesztelje a létrehozott
csomag telepítését tiszta környezetben. Ne feltételezze, hogy egy kitalált
`mcp_tools` vagy `mcp_server` csomag valósítja meg az MCP SDK-t. A hivatalos SDK
itt használt függősége a `mcp`.

Ez a gyakorlat nem tesz közzé csomagot, nem küld be bejegyzést a csomagregiszterbe, és nem telepít
távoli szolgáltatást. A közzétételhez saját csomagazonosító, hitelesítő adatok,
és kiadás előtti ellenőrzés szükséges. Soha ne tegyél hitelesítő adatokat a forráskódba vagy a naplókba.

### Használd a meglévő MCP Registryt

A [hivatalos MCP Registry](https://modelcontextprotocol.io/registry/about)
már biztosítja a szerverek metaadatainak felderítését. Csomagokra vagy távoli
szerverekre mutat; nem csomaghoszt vagy egyedi eszközhívások nyilvántartása.
Jelenleg előzetesként van dokumentálva, ezért ellenőrizd az aktuális sémát és
[közzétételi útmutatót](https://modelcontextprotocol.io/registry/quickstart)
a metaadatok beküldése előtt.

Egy közösségi projekthez fontold meg a dokumentáció fejlesztését vagy egy
csak olvasható címtár létrehozását a dokumentált API alapján. Ne téveszd össze a memóriában futó
CRUD-demót egy éles nyilvántartással. A közzétételhez és törléshez személyazonosság-
ellenőrzésre, engedélyezésre, tartós tárolásra, visszaélések elleni védelemre, valamint egy
üzemeltetésért felelős személyre van szükség. A nyilvántartás listája nem helyettesíti a szerver felülvizsgálatát.

### Labor: a felfedezés nem ugyanaz, mint a bizalom

[A felfedezés nem ugyanaz, mint a bizalom](discover-vs-trust/README.md) (45–60 perc,
plusz egy 15 perces, opcionálisan választható modullal) összevet egy Registry-bejegyzést, egy Server
Cardot, `server/discover`, valamint `tools/list`. Ellenőrzöd egy helyi `server.json`
érvényességét rögzített séma és annak csomagmetaadatai alapján, rögzíted az eszközdefiníciókat, hogy egy
megváltozott leírás friss jóváhagyást igényeljen, és a felfedezést különválaszd a
jogosultságoktól. A [bővítmények összehasonlítása](discover-vs-trust/extensions-comparison.md)
a Skills, Server Cards és Events elemeket a közzétett életciklus-állapotukkal jelöli.
Semmi sem kerül közzétételre egy valódi Registryben.

## Együttműködési és megosztási bevált gyakorlatok

Tartsd a pull requesteket fókuszban, és reagálj konstruktívan a véleményezésre. Egy hasznos
kódellenőrzés ellenőrzi:

- **Egyértelműség:** képes egy másik közreműködő telepíteni és megérteni a példát?
- **Helyesség:** a tesztek a protokoll tényleges működését és a hibautakat fedik le?
- **Kompatibilitás:** egyértelműen meg van adva az SDK, a futtatókörnyezet és a protokollverzió?
- **Engedélyek:** egyértelmű az adatokhoz való hozzáférés, a külső hívások és a mellékhatások?
- **Teljesség:** dokumentálva vannak a függőségek, a korlátozások és a parancsok?

Jelentsd bizalmasan a biztonsági aggályokat a célprojekt biztonsági
szabályzatán keresztül. Ne tegyél közzé nem nyilvános részleteket, tokeneket, privát CSV-adatokat vagy érzékeny
reprodukciós naplókat nyilvános issue-ban vagy PR-ban.

## A legfontosabb tudnivalók

- Válaszd ki a megfelelő repositoryt, és kövesd annak aktuális közreműködési folyamatát.
- Használd a hivatalos SDK-k API-jait, és őszintén jelöld meg a tananyagpéldákat.
- Teszteld a sikeres műveleteket és a hibákat a valódi adatátviteli csatornán keresztül.
- Ossz meg reprodukálható bizonyítékokat, ne állítsd azt, hogy a le nem futtatott példák működnek.
- Különítsd el a csomag terjesztését, a szerverek felderítését és az eszközök meghívását.

## Ellenőrizd a tudásodat

1. A kiszolgáló hibás sorokat ad vissza egy szó szerinti szűrőre. Hol jelentené
   a problémát, és milyen bizonyíték segítene a karbantartónak reprodukálni?
2. Miért nem bizonyítja a registry listája, hogy biztonságos a kiszolgáló futtatása?
3. Miért kéri a példa kifejezetten a `server/discover`?

<details>
<summary>Javasolt válaszok</summary>

1. Használd az adott szerver hibakövetőjét, és add meg annak verzióját, valamint egy kis méretű, nem érzékeny
   bemenetet, a várt eredményt, a tényleges eredményt és a reprodukálás lépéseit.
2. Egy adatlap leír egy szervert; önmagában nem ellenőrzi annak kódját,
   jogosultságait, karbantartását vagy kompatibilitását.
3. A kérés a tényleges szerver által meghirdetett verziókat és képességeket ellenőrzi,
   ahelyett, hogy az ügyfél által helyben létrehozott felderítési eredményre támaszkodna.

</details>

Gyakorlásképpen végezd el az [opcionális CSV-gyakorlatot](samples/python/README.md), majd
próbáld ki [az eszköz továbbfejlesztését](#extend-the-tool). Ha megosztasz egy
módosítást, kövesd a célprojekt közreműködési szabályzatát.

## További források

- [Python SDK `v2.3.0` forrás](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK hozzájárulási útmutató](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP közösségi projektek](https://github.com/topics/model-context-protocol)

## Mi következik

Előző: [Haladó témák](../05-AdvancedTopics/README.md) |
Opcionális gyakorlat: [Helyi CSV-példa](samples/python/README.md) |
Következő: [Tanulságok a korai bevezetésből](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->