# Tanulságok a korai alkalmazóktól

[![Videó a korai MCP-alkalmazóktól levont tanulságokról](../../../translated_images/hu/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Ha a videó régebbi SDK-szintaxist mutat, használd az alábbi verziózott forrást.

Az MCP szabványosítja az eszközökhöz, erőforrásokhoz és promptokhoz való hozzáférést. Nem választ ki
modellt, nem kényszeríti ki az iparági megfelelőséget, és önmagában nem teszi biztonságossá egy eszköz műveleteit.
Ez a modul elkülöníti **a szemléltető tanulási forgatókönyveket** a **dokumentált
külső projektektől**, majd futtatható helyi alkalmazássá alakítja a forgatókönyveket.

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó, kezdőbarát útmutatással. **Idő:** 20–40 perc
az alapleckére és a helyi gyakorlatra, a telepítést és a letöltéseket nem számítva. Az
opcionális projektek több időt igényelnek.

## Mielőtt elkezdenéd

Folytasd innen: [06. modul: Közösség és közreműködés](../06-CommunityContributions/README.md).
Tekintsd át a fogalmait, és ismerd meg, hogyan illeszkedik egymáshoz a host, a kliens, a szerver, az eszköz, az erőforrás és a
prompt.
Ha ezek nem ismerősek, térj vissza az [Alapfogalmakhoz](../01-CoreConcepts/README.md).
A helyi gyakorlathoz Pythonra és terminálra lesz szükséged; a
[telepítési útmutató](samples/python/README.md) felsorolja a verziókat. Nincs szükség felhőbeli
fiókra vagy valódi ügyféladatokra.

Ebben a leckében a **tesztadat** rögzített tesztadatot jelent, a **modellirányítás** pedig azt, hogy
melyik modellszolgáltató kezel egy kérést, az **engedélyezés** pedig azt, hogy
ellenőrizzük, jogosult-e egy identitás egy művelet végrehajtására.
Az **SDK** szoftverfejlesztői készletet jelent, a **séma** pedig leírja az
adatok szerkezetét; az **átviteli réteg** üzeneteket továbbít a kliens és a szerver között.
**A JSON-RPC** az MCP által a kérésekhez, válaszokhoz és
értesítésekhez használt üzenetformátum; a **metaadat** az üzenethez csatolt kiegészítő információ.
A **gyorsítótár** ideiglenesen tárolja az eredményeket későbbi felhasználásra; a **bérlő** egy
szervezet vagy más, elkülönített ügyfél.

Kövesd ezt az útvonalat: futtasd a helyi klienst, olvasd el a három forgatókönyvet, ellenőrizd a
megértésedet, majd döntsd el, hogy szeretnéd-e felfedezni a
[Microsoft szerverútmutatóját](microsoft-mcp-servers.md). Az útmutató egy választható
elágazás, mielőtt továbblépnél a következőre: [10. modul: MCP-munkafolyamatok létrehozása](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Tanulási célok

A modul végére képes leszel:

- Elemezni az ügyfélszolgálati, egészségügyi és pénzügyi integrációs követelményeket.
- MCP-alkalmazást építeni és kipróbálni eszközökkel, erőforrásokkal és promptokkal.
- Elkülöníteni a protokoll képességeit a host-, szolgáltatói és engedélyezési szabályoktól.
- Források és futtatható bizonyítékok alapján értékelni egy külső megvalósítást.
- Kísérleteket tervezni az irányításhoz, a promptkezeléshez és az ellenőrzött generáláshoz.

## A tanulóalkalmazás futtatása

Kezdd a [Python-példával](samples/python/README.md). Ez kizárólag a hivatalos
`mcp==2.3.0` SDK-t és szintetikus adatokat használja. Nincs szükség fiókra, API-kulcsra, modellletöltésre,
betegrekordra, adatbázisra vagy fizetős erőforrásra.

A [szerver](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) három csak olvasható eszközt, egy erőforrást
és egy promptot tesz elérhetővé. A [kliens](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) szabványos bemeneten és kimeneten
keresztül ((stdio))indítja el a szervert, felderíti a képességeit, majd meghív minden
funkciót. Kövesd a mintaprojekt README-fájljának utasításait, futtasd egyszer, majd olvasás közben tartsd nyitva az alábbi JSON-kimenetet. Ha a felderítés időtúllépéssel leáll, nézd meg a
mintaprojekt hibaelhárítási részét, és a felsorolt elvárt értékek segítségével kövesd
a fogalmakat, miközben vizsgálod
a hibát.

Egyetlen futtatható nyelv használata összehasonlíthatóvá teszi a tartományi leckéket. Más nyelvek esetén
tanulmányozd a verziózott
[C# mintát](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
és a [Java-mintát](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Ezek különálló, a 04. modulhoz tartozó minták, nem a#/C és Java nyelven készült megvalósításai
ennek a 07. modulban szereplő forgatókönyvnek.

### Mi változott a protokollban

A [2026-07-28-i változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ismerteti az ezeknél a példáknál fontos változásokat. Az SDK kezeli a protokoll
üzeneteit, így az alkalmazáskód az eszközökre és az adatokra összpontosíthat.

- A modern kérések önállóak; nincs szükség
  `initialize`/`notifications/initialized` kézfogásra vagy protokollszintű munkamenetre.
- `server/discover` hirdeti meg a támogatott verziókat és képességeket.
- Minden kérés tartalmazza a protokollverziót és a kliens képességeit a `_meta`.
  Az eredmények a típusuk azonosítására szolgáló `resultType` mezőt tartalmaznak. Gyorsítótárazható eredményeknél a
  `ttlMs` mező ezredmásodpercben adja meg az érvényességi időt, a `cacheScope` mező pedig jelzi,
  hogy a válasz nyilvános vagy privát felhasználásra készült-e.
- A nem létező erőforrások JSON-RPC `-32602`hibát adnak; a nem támogatott verziók pedig `-32022`.
- A Streamable HTTP-kérésekhez szükséges a `Mcp-Method` fejléc, és ahol alkalmazható, a `Mcp-Name`.
  Ez a minta stdio-t használ, és **nem teszteli a HTTP-fejléceket vagy a távoli engedélyezést**.
- Az új alkalmazások ne használják az elavult Roots, Sampling vagy Logging funkciókat.
  A modellszolgáltatói hívásokat tartsd az alkalmazásban, a stdio-diagnosztikát pedig a stderr-en.

Az SDK kezeli a burkolóüzeneteket. A Python `Client(mode="2026-07-28")` önmagában nem
bizonyítéka a felderítésnek: ez az üzemmód helyi felderítési eredményt állít be. A minta
kifejezetten elküldi a felderítési kérést az alfolyamatnak, és átveszi az ellenőrzött választ.
Az SDK támogathat régebbi klienseket is; ez nem példa a régi verziók elutasítására.

## Három szemléltető forgatókönyv

Ezek **kitalált oktatási forgatókönyvek,**, nem megnevezett vagy névtelen
ügyfelekről szóló beszámolók. Nincs mögöttük mért költségcsökkenés, klinikai javulás,
gyorsabb bevezetés vagy megfelelőségi tanúsítvány.

### 1. forgatókönyv: Vállalati ügyfélszolgálat

**Probléma:** A különböző ügyfélszolgálati csapatok egységes válaszokat szeretnének, miközben különféle modellszolgáltatókkal kísérleteznek. A közös tudásnak nem szabad egy modell
tanítóadataitól függenie, és nem adhat engedélyt a modellnek az ügyfélfiókok
módosítására.

**Alkalmazástervezés:** Helyezd a jóváhagyott ügyfélszolgálati cikkeket egy csak olvasható eszköz mögé,
tedd láthatóvá a verzióikat, és tegyél elérhetővé egy újrafelhasználható ellenőrző promptot. A host
választja ki a modellt, és egy ellenőr elé tárja a javasolt választ. Egy külön
jegyíró eszközhöz, ha később hozzáadod, saját engedélyezési és megerősítési szabályzat kell;
a jóváhagyást kérő prompt nem kikényszerítési mechanizmus.

**Próbáld ki:** A kliens kimenetében keresd meg a `support`részt. A kliens meghívja a
`lookup_support_article` következő paraméterrel: `topic="billing"`.
Az eredmény tartalmazza a cikk `KB-DEMO-001`azonosítóját, a verzióját, a rögzített útmutatást és a
`requires_human_review=true`mezőt. A `account_access` téma arra figyelmeztet, hogy ne kérjünk
jelszavakat vagy hozzáférési tokeneket. Az ismeretlen témák kifejezett eszközhibát eredményeznek.

A `review_support_response` prompt tartalmazza a kiválasztott cikket és annak verzióját.
A prompt lekérése nem futtat modellt, és nem küld ügyfélválaszt. Az
`training://scenarios` erőforrás a rögzített adathalmazt és az adathatárt írja le.

**Tanulság:** Az MCP szabványosítja a jóváhagyott kontextushoz való hozzáférést. A modellirányítás,
a hitelesítő adatok tárolása, a gyorsítótárak elkülönítése, az ellenőrzés kikényszerítése és a jegyrendszer
engedélyei továbbra is az alkalmazás felelősségi körébe tartoznak. Az eszközannotációk útmutatást adnak,
nem hozzáférés-vezérlések.

**Tervezési gyakorlat:** Javasolj olyan gyorsítótárkulcsot, amely tartalmazza a bérlőt, a cikk verzióját,
az engedélyezési kontextust és a modellkonfigurációt. Magyarázd el, hogyan érvényteleníti a hozzáférés visszavonása a gyorsítótárazott válaszokat. Ne gyorsítótárazz ügyfélszöveget pusztán azért, mert két
kérés hasonlónak tűnik.
Ne gyorsítótárazz ügyfélszöveget pusztán azért, mert két kérés hasonlónak tűnik.

**Mérj, mielőtt javulást állítasz:** Minden szolgáltatónál ugyanazokat a szintetikus kérdéseket és
ellenőrzési szempontrendszert használd. Külön rögzítsd a válaszok helyességét, a forrásmegjelölést,
a késleltetést, a tokeneket és a tényleges áradatokat. A minta nem hív meg modellt,
így nem szolgáltat bizonyítékot a modellköltségre vagy a válaszminőségre.

### 2. forgatókönyv: Egészségügyi referenciák és emberi ellenőrzés

**Probléma:** Egy klinikai csapat gyakorolni szeretné a mesterséges intelligencia által készített összefoglalók ellenőrzését,
anélkül, hogy betegadatokat tenne közzé, vagy összekeverné a referenciák lekérését a diagnózissal.

**Alkalmazástervezés:** Kezdj egy rögzített, kitalált esettel és egyértelmű eredetmegjelöléssel.
Egy valódi bevezetéshez ellenőrizni kellene az identitást, a rekordok szintjén engedélyezni a hozzáférést,
alkalmazni kellene az adatokhoz való legszükségesebb hozzáférés elvét, meg kellene határozni a megőrzési szabályokat, és megfelelően védeni kellene az audit
eseményeit. Az egészségügyi szervezetnek önállóan kell felmérnie a vonatkozó jogi,
klinikai és szerződéses követelményeket; egy SDK-beállítás nem tanúsíthatja a HIPAA-
megfelelőséget.

**Próbáld ki:** Keresd meg a `healthcare` részt a kliens kimenetében. A kliens meghívja a
`get_training_case` következő paraméterrel: `case_id="DEMO-001"` és visszaad egy
kitalált munkafolyamatot három ellenőrzési lépéssel: ellenőrizd a tesztadatot, hasonlítsd össze
egy jóváhagyott forrással, és az értelmezéshez kérj képzett klinikai szakembertől felülvizsgálatot.
Nem fogad el tüneteket, kórelőzményt, betegazonosítót vagy tetszőleges lekérdezést.
Más esetazonosítók és a kötelező argumentumok hiánya hibát eredményez.

**Tanulság:** Az elektronikus egészségügyi nyilvántartás
((EHR)) csatlakozójának hozzáadása előtt határozd meg az adathatárt. Ez a példa oktatási referenciát kér le; nem
állít fel diagnózist, nem javasol kezelést, nem integrálódik EHR-rendszerrel, és nem bizonyít klinikai
hatékonyságot.

**Tervezési gyakorlat:** Rajzold fel a host, az MCP-
szerver és az EHR-adattár közötti engedélyezési határt. Döntsd el, hol ellenőrzöd a szakember
hozzáférési jogosultságát **minden egyes kérésnél. Írd le**. a hasznos audit-eseményeket úgy, hogy
a diagnosztikai naplókba ne kerüljenek betegszövegek.

**Mérj, mielőtt javulást állítasz:** Klinikus által jóváhagyott szintetikus
tesztadatokkal értékeld a forráshűséget és a kihagyott információkat. A példa nem igazolja a klinikai biztonságot, a valós hatékonyságot vagy a jogi
megfelelőséget: nem végeztek klinikai vizsgálatot, valós bevezetést vagy megfelelőségi felmérést.
megfelelőséget: nem végeztek klinikai vizsgálatot, valós bevezetést vagy megfelelőségi felmérést.

### 3. forgatókönyv: Pénzügyi kockázati számítás

**Probléma:** Több részlegnek van szüksége reprodukálható számításra, egyértelmű
bemenetekkel és nyomon követhető képlettel, nem pedig ellenőrizetlen, modell által generált számokra.

**Alkalmazástervezés:** A determinisztikus számításokat tartsd az alkalmazáskódban.
Az MCP-n keresztül korlátozott bemeneteket és strukturált kimeneteket tegyél elérhetővé. A képletet
a protokolltól függetlenül verziózd, és őrizz meg elegendő eredetinformációt az ellenőrzéshez.

**Próbáld ki:** Keresd meg a `finance` részt a kliens kimenetében. A kliens meghívja a
`estimate_demo_expected_loss` következő karakterlánc-argumentumokkal:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

A szemléltető képlet a kitettség összegét megszorozza a nemteljesítési valószínűséggel,
majd megszorozza eggyel mínusz a megtérülési rátával. A várható veszteség `"12.00"` USD.
A kimenet tartalmazza a bemeneti karakterláncokat, `formula_version="demo-el-v1"`,
`synthetic=true`a számított eredményt, valamint egy korlátozást, miszerint ez nem kalibrált kockázati
modell és nem pénzügyi tanácsadás.

Az összegek nulla és `999999999.99`közötti decimális karakterláncok, legfeljebb két
tizedesjeggyel. A valószínűségek és a megtérülési ráták nullától egyig terjednek,
legfeljebb négy tizedesjeggyel. A tudományos jelölést, a nem véges értékeket és
a tartományon kívüli bemeneteket a rendszer elutasítja. `Decimal` A számítás
elkerüli a bináris lebegőpontos pontatlanságot; a végösszeget fél felfelé kerekítéssel, centre kerekíti.

**Tanulság:** Egy reprodukálható képlet önmagában nem igazolja a modell kalibráltságát,
méltányosságát, hatósági jóváhagyását vagy hitelezési, illetve befektetési célú alkalmasságát.
Ezekhez külön bizonyíték és irányítás szükséges.

**Tervezési gyakorlat:** Adj hozzá egy második képletverziót szintetikus tesztadatokkal.
Követeld meg a verzió kifejezett kiválasztását és a kerekítési határértékekre vonatkozó regressziós eseteket.
Magyarázd el, hogyan tudná egy auditor megkülönböztetni a képlet módosulását a bemenetek változásától.

**Mérj, mielőtt javulást állítasz:** Ellenőrizd az ismert kimeneteket, a határeseteket
és az elutasítási viselkedést. A tesztek a számtani és átviteli viselkedést ellenőrzik,
nem az előrejelzett kockázat pontosságát, a csalások felderítését vagy a szabályozási megfelelést.

## Tanulj dokumentált külső projektekből

Olvasd el a [Microsoft MCP-szerverekről szóló útmutatóját](microsoft-mcp-servers.md) a források,
a telepítési korlátozások és az egyes szerverek kompatibilitási állapotának megismeréséhez. Egy nyilvános adattár
vagy elérhető weboldal önmagában nem bizonyítja a `2026-07-28` protokollszintű kompatibilitást.

### Böngészőautomatizálás a Playwright MCP-vel

A [Playwright MCP forrása](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
olyan böngészőeszközöket ismertet, amelyek strukturált akadálymentességi pillanatképeket használnak.
Az akadálymentességi pillanatkép strukturált adatként jeleníti meg az oldal akadálymentesen elérhető elemeit és
azok kapcsolatait.
A kiadó megvalósítását használd, ne próbáld egy
kitalált `createServer` API-val újraalkotni.

Tanulási kísérlethez használj elkülönített böngészőprofilt és eldobható
helyi oldalt. Először navigációt és vizsgálatot kérj, majd hasonlítsd össze a generált
teszteket a kifejezett állításokkal. Az oldal tartalmát kezeld nem megbízható bemenetként.
A böngésző-hozzáférés hitelesítő adatokat tehet elérhetővé és írási műveleteket hajthat végre; az MCP önmagában nem
helyez karanténba egy böngészőt, és nem tesz minden interakciót auditálhatóvá.

Mielőtt a Playwright MCP-re támaszkodnál, ellenőrizd, hogy az általad használt verzió mely protokollverziókat és böngészőviselkedést támogatja; a
termelékenységre gyakorolt hatást
külön mérd.

### Az Azure MCP és a tárhelyszolgáltatás két külön kérdés

Az [Azure MCP README-fájlja](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
az Azure-szolgáltatásokhoz használható eszközöket és külön távoli tárhelyszolgáltatási lehetőségeket ismertet.
Az Azure MCP Server nem azonos az tetszőleges MCP-alkalmazásokhoz nyújtott felügyelt tárhelyszolgáltatással. Ha úgy döntesz, hogy telepítesz, használd a dokumentált telepítési sablonokat;
ebben a leckében nincs futtatható
egyéni erőforrás. `mcp.microsoft.com/v1` ebben a leckében.

Kísérlethez csatlakoztatás előtt határozz meg egy csak olvasható műveletet és az ahhoz szükséges legkisebb jogosultságú
szerepkört. Ne engedélyezz írási műveleteket
csak azért, hogy felfedezd a katalógust.

Ellenőrizd az Azure-szolgáltatások elérését, a telepítést, az identitás konfigurációját, a felhőbeli
jogosultsági határokat és a protokollverziókat a saját környezetedben.

### NLWeb és Foundry

Az [NLWeb README-fájlja](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
strukturált webes tartalmat használó társalgási webhelyfelületeket ismertet, valamint egy
MCP-n keresztül elérhető `ask` képességet. A leírás proof-of-concept megvalósításokat mutat be,
nem garantálja feltétel nélkül minden telepítés megfelelőségét.

A [régi kísérleti Foundry-adattár](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
most a távoli Foundry MCP Server előzetes verziójához irányítja a felhasználókat. Ne kövesd a
régi kísérleti indítási utasításokat úgy, mintha azok az aktuális szolgáltatásra vonatkoznának.

Ellenőrizd az adott telepítés protokolltámogatását és éles környezetre való alkalmasságát;
ne feltételezd, hogy bármelyik projekt ügyfél-eredményeket mért.

## Gyakorlati projektek

Ezek bővítő feladatok, nem további, elkészült vagy tesztelt minták.
Kezdd helyben, szintetikus tesztadatokkal és szimulált szolgáltatókkal.

### 1. projekt: Több szolgáltató közötti irányítás létrehozása

**Cél:** Egyetlen MCP-interfész fenntartása három modelladapter összehasonlítása mellett.

Kliensoldali útválasztási szabályzat megvalósítása explicit szolgáltató- és modellazonosítókkal.
Kezdésként három determinisztikus helyi stub használata, majd a nem elérhető szolgáltatók,
az időtúllépések és az eltérő válaszformátumok tesztelése. A szolgáltatói hitelesítő adatokat
a promptokon és a verziókezelés alatt álló forráskódon kívül kell tartani. Csak a
érvénytelenítési szabályok meghatározása után kerüljön sor a bérlőfüggő gyorsítótár hozzáadására. Az útválasztási döntésekről, a késleltetésről és a hibákról úgy kell jelentést készíteni, hogy
az érzékeny kérés törzse ne kerüljön naplózásra.

**Az elfogadás igazolása:** Ugyanazt a tesztesetkészletet kell lefuttatni minden adapteren; meg kell mutatni,
hogy melyik szolgáltató kezelte az egyes kéréseket, tesztelni kell az időtúllépések továbbítását, és be kell mutatni,
hogy egy gyorsítótár-bejegyzés nem kerülhet át bérlők vagy jogosultsági határok között. Az irányítópult
csak akkor hasznos, ha ezeket a méréseket tükrözi, nem pedig kitalált megtakarításokat.

### 2. projekt: Jóváhagyott promptverziók kezelése

**Cél:** A promptok verziózása, felülvizsgálata és lekérése egységes API-n keresztül.

A támogatási forgatókönyv kibővítése verziózott prompttárral. A piszkozat- és
a jóváhagyott verziók szétválasztása, a jóváhagyás érvényesítése az alkalmazáskódban, valamint az olvasási
és módosítási műveletek külön engedélyezése. A promptverziót fel kell venni az értékelési rekordokba.
Modern MCP esetén ne függjön az eszközkatalógus egy kapcsolat korábbi
kéréseitől; a védett adatokhoz való hozzáférést a végrehajtás idején kell érvényesíteni.

**Az elfogadás igazolása:** Be kell mutatni, hogy a jogosulatlan módosítás sikertelen, egy nem jóváhagyott
verzió nem szolgálható ki jóváhagyottként, és egy értékelés reprodukálható
egy megadott verzió alapján. Csak helyi teszttár használható.

### 3. projekt: Tartalom létrehozása felülvizsgálattal

**Cél:** Tartalomgenerálási munkafolyamat kialakítása felülvizsgálattal, visszajelzéssel és eredetigazolással.

A támogatási eszköz és a prompt használata a helyi modellstub kontextusának előkészítéséhez.
A lekért tartalmat el kell különíteni a megbízható utasításoktól. Minden piszkozat mellett tárolni kell a forrás
verzióját, a modell konfigurációját és a felülvizsgáló döntését.
A közzététel külön, kifejezetten engedélyezett művelet legyen; ehhez a gyakorlathoz ne adjunk hozzá valódi
e-mail-, hibajegy- vagy közösségimédia-bejegyzés-létrehozást.

**Az elfogadás igazolása:** Be kell mutatni a piszkozatok létrehozását, az elutasított és jóváhagyott
felülvizsgálati útvonalakat, valamint egy félrevezető, beágyazott utasításokat tartalmazó bemenetet.
A rögzített cikkekkel való tényszerű egyezést kell mérni, nem csupán a szöveg gördülékenységét.

## Jövőbeli irányok és kutatás

Ezeket vizsgálandó kérdésekként kezeljük, nem megvalósított protokollgaranciákként:

- Hogyan kell összehangolni a jogosultságkezelést és a gyorsítótár frissességét a szervezetek között?
- Mely multimodális munkafolyamatok profitálnak az MCP-erőforrások használatából az eszközbemenet helyett?
- Hogyan hasonlíthatja össze egy gazdagép a sémában, a jogosultságokban és a verzióban bekövetkezett változásokat, mielőtt engedélyezné
  a frissített szervert?
- Milyen bizonyítékokat kell megkövetelnie egy nyilvántartásnak a közzétevő leírásán túl?
- Hogyan mérlegelje egy peremhálózati telepítés az erőforrás-korlátokat a válasz késleltetésével szemben?

Hasonlítsd össze a javaslatokat a
[jelenlegi specifikációval](https://modelcontextprotocol.io/specification/2026-07-28/)
és a [bővítményekkel](https://modelcontextprotocol.io/extensions/overview).
Ne írd le a javasolt megfelelőségi bővítményt vagy tanúsítási eljárást úgy, mintha már létező
funkció lenne.

## Ellenőrizd a megértésedet

1. A kliens kimenetében melyik mező mutatja, hogy az egészségügyi eset
   szintetikus? Miért nem bizonyítja ez az eredmény a klinikai hatékonyságot?
2. Ellenőrizd, hogy `finance.expected_loss_usd` értéke `"12.00"`. Számítsd ki
   1,000 × 0.02 × (1 − 0.40) az értékét, és hasonlítsd össze az eredménnyel.
3. Ha egy prompt emberi jóváhagyást kér, mit kell még tennie az alkalmazásnak
   a válasz közzététele előtt?

**Ellenőrzés:** Az egészségügyi objektum `synthetic` mezője `true`; egy kitalált
teszteset nem klinikai vizsgálat. A számítás eredménye 12 USD. Az alkalmazásnak
magának kell érvényesítenie a felülvizsgálatot és a jogosultságokat: önmagában a prompt szövege nem
akadályozza meg az írást.

## További gyakorlatok

1. Cseréld le az egyik forgatókönyv alkalmazásszintű szabályzatát az MCP-interfész megtartásával.
   Határozd meg, mely teszteknek kell változniuk, és melyeknek kell változatlannak maradniuk.
2. Írj műszaki specifikációt az egyik gyakorlati projekthez, beleértve az adatok
   határait, a hibakezelést és a végrehajtható elfogadási feltételeket.
3. Válassz egy külső szervert a kísérő útmutatóból. Jegyezd fel a pontos kiadást,
   a gazdagép verzióját, az átviteli módot, a felderítési választ és egy csak olvasási eszköz eredményét.
   Jegyezd fel, ha valamelyik lépést nem tudod végrehajtani, és magyarázd el, miért.
4. Javasolj egy kísérletet egy másik iparágban. Válaszd külön a szemléltető célokat a
   mért eredményektől, és írd le, mi cáfolná a hipotézisedet.

## További források

- [Hivatalos Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 – életciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 – jogosultságkezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [A Microsoft MCP-projektjegyzéke](https://github.com/microsoft/mcp)

## Összefoglalás és következő lépések

A példa az MCP használatával szintetikus referenciákat és determinisztikus
aritmetikát tesz elérhetővé. Az alkalmazás felel továbbra is a jogosultságokért, a felülvizsgálatért és minden modellhívásért.
A külső szerverek forrásleírásai nem igazolják a kompatibilitást
vagy a biztonságot.

Opcionálisan tekintsd meg a [Microsoft szerverútmutatóját](microsoft-mcp-servers.md), vagy
folytasd az irányított tanulási útvonalat a következővel: [10. modul: MCP-munkafolyamatok készítése](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->