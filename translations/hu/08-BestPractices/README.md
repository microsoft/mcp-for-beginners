# Az MCP-fejlesztés bevált gyakorlatai

[![Videólecke az MCP-fejlesztés bevált gyakorlatairól](../../../translated_images/hu/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

A videó kiegészítő anyag. A jelenlegi protokollhoz használd a verziózott útmutatót és a végrehajtható példákat
lent.

## Áttekintés

Megbízható Model Context Protocol (MCP-) eszközök készítéséhez három dolgot ellenőrizz:
az ügyfél és a kiszolgáló közötti üzeneteket, az alkalmazásod viselkedését és az általa hívott
külső szolgáltatásokat. Egy sikeres egységteszt önmagában nem bizonyítja, hogy az
ügyfél és a kiszolgáló képes kommunikálni, vagy hogy egy telepítés éles használatra kész.

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Helyi Python MCP-kiszolgálót és ügyfelet, valamint egy opcionális SQLite
megbízhatósági gyakorlatot tartalmaz. A példák kitalált adatokat használnak, és nem igényelnek felhőfiókot
vagy modell-API-kulcsot.

**Szint:** Középhaladó. **Idő:** 20–40 perc, a beállítás és a letöltések nélkül.

## Mielőtt elkezded

Végezd el a [Gyakorlati megvalósítás](../04-PracticalImplementation/README.md)
leckét vagy egy azzal egyenértékű első MCP-kiszolgáló- és ügyfélgyakorlatot. Ismerned kell
a Python-függvényeket, a JSON-objektumokat, a parancssori eszközöket és az MCP fogalmait:
*ügyfél*, *kiszolgáló*, és *eszköz*. Nincs szükséged éles telepítési tapasztalatra.

Kezdd az alábbi dokumentumkereséssel, majd a tesztekkel kapcsold össze az egyes
gyakorlatokat a megfigyelhető eredményekkel. A tudásellenőrzés után válaszd az
opcionális megbízhatósági leckét, vagy folytasd az esettanulmányokkal.

## Tanulási célok

A lecke végére képes leszel:

- Körülhatárolt bemenetű és strukturált kimenetű, célzott eszközöket tervezni.
- Megkülönböztetni a protokollhibákat az eszközvégrehajtási hibáktól.
- Eszközöket összeállítani a hibák elrejtése és a bizonytalan írási műveletek ismétlése nélkül.
- Külön tesztelni az alkalmazás viselkedését, az ügyfél és a kiszolgáló közötti kommunikációt, valamint a nyers üzeneteket
  .
- Hozzáférés-vezérlést, megfigyelést, gyorsítótárazást és teljesítményteszteket tervezni anélkül, hogy
  összetévesztenéd a gyakorlatot az éles telepítéssel.

## Az MCP alapelvei

Az MCP a JSON-RPC 2.0-t használja (a kérések megadják a metódust, és az egyeztetéshez azonosítót tartalmaznak
a válaszban), nem pedig REST-útvonalak szabványosított gyűjteményét, például
`GET /tools` vagy `POST /mcp/execute`esetén. Streamable HTTP használatakor a JSON-RPC-metódusokat
a kiszolgáló MCP POST-végpontjára küldd. A stdio esetén újsorral elválasztott
üzeneteket válts a kiszolgálófolyamattal a szabványos bemeneti és kimeneti adatfolyamokon keresztül.

Egy SDK ( (szoftverfejlesztői készlet) ) kódot biztosít egy ügyfél vagy
kiszolgáló megvalósításához. A séma leírja a bemenet vagy kimenet alakját és korlátait.
A hitelesítési jogosultság dönti el, hogy az azonosított hívó végrehajthat-e egy műveletet.
Egy művelet akkor *idempotens* , ha az ismétlése nem ismétli meg a hatását.

### Kezdd a felderítéssel és egy eszközhívással

A lecke későbbi helyi példája az alábbi lépéseket követi:

1. Az ügyfél megkérdezi a kiszolgálótól, hogy milyen protokollverziókat és képességeket
   kínál. Ezt a lépést *felderítésnek* nevezzük, és a következőt használja: `server/discover`.
2. Az ügyfél ellenőrzi, hogy a kiszolgáló kínálja-e a következőt: `2026-07-28` és meghívja a következőt:
   `search_documents`. A tesztek az elérhető eszközöket is ellenőrzik.
3. A kiszolgáló eredményt ad vissza; az ügyfél ellenőrzi, hogy történt-e eszközhiba, és
   a használat előtt érvényesíti az eredményt.

Minden kérés a protokoll verzióját, az ügyfél azonosítóját és az ügyfél
képességeit egy elnevezett metaadat-objektumban tartalmazza: `_meta`. Ez a metaadat nem bizonyítja a
személyazonosságot: a védett műveletekhez továbbra is hitelesítésre és jogosultság-ellenőrzésre van szükség.
Ebben a változatban a kérések nem támaszkodnak MCP-kézfogásra vagy protokoll-munkamenetre.

Streamable HTTP esetén küldd el az `MCP-Protocol-Version` és a `Mcp-Method` fejléceket.
Küldd el a `Mcp-Name` fejléceket is a következőhöz: `tools/call`, `resources/read`, valamint a `prompts/get`.
fejlécértékeknek meg kell egyezniük a kérés törzsében lévő megfelelő mezőkkel.
A helyi gyakorlat stdio-t használ, ezért nem teszteli ezeket a HTTP-fejléceket.

### Ellenőrizendő funkciók, ha szükséged van rájuk

A példa az MCP kis részhalmazát használja. Ha az alkalmazásod további
funkciókat is hozzáad, teszteld őket külön:

| Ha az alkalmazásodnak szüksége van erre… | Ezt a viselkedést ellenőrizd |
| --- | --- |
| Eredmények vagy újrafelhasználható válaszok | `resultType` az `"complete"` vagy `"input_required"`értéke, illetve `"task"` a Tasks bővítmény egyeztetésekor. Utasítsd el a nem felismert értéket. A felderítés, a listák és az erőforrás-olvasások gyorsítótárazási útmutatót tartalmaznak: a `ttlMs` megadja, mennyi ideig használható fel újra egy válasz, a `cacheScope` pedig azt, hogy hol használható fel újra. |
| Módosítási értesítések | Engedélyezd ezzel: `subscriptions/listen`. A módosítási értesítés elkülönül egy adott kérés folyamatjelentéseitől. |
| Egy kérés befejezéséhez egynél több oda-vissza üzenetváltás szükséges | A több oda-vissza üzenetváltást igénylő kérés (MRTR) ugyanazzal a `requestState` értékkel és egy új JSON-RPC-azonosítóval folytatódik. Mielőtt megbíznál ebben az állapotban, a kiszolgáló ellenőrzi annak sértetlenségét, a hívót, az eredeti kérést és a lejárati időt. |
| Hosszan futó munka | A kísérleti Tasks API helyett használd az opcionális Tasks bővítményt `2025-11-25`. A Task ID nem akadályozza meg az ismétlődő írásokat. |

A kiválasztott változatot megvalósító SDK-t használj, majd teszteld a tényleges átviteli módon küldött
üzeneteket. A sikeres importálás vagy egy verzióbeállítás önmagában
nem bizonyítja a kompatibilitást. A régebbi ügyfelek támogatása külön
döntés, amelyhez saját tesztek szükségesek. A [verziókezelési szabályok][versioning],
[átviteli kötés][http]és a [változásnapló][changelog] tartalmazza a részleteket.

## Az MCP hivatalos bevált gyakorlatai

### Felhasználói vezérlés és jogosultságkezelés

Az [eszközspecifikáció][tools] emberi felügyeletet, látható eszköztevékenységet
és megerősítési kéréseket javasol, különösen az érzékeny műveleteknél. Nem
ír elő **viszont** egyetlen konkrét felhasználói felületet vagy minden eszközhívás előtti új
megerősítési párbeszédablakot. Válassz olyan alkalmazásszintű jóváhagyási szabályzatot, amely
figyelembe veszi a művelet kockázatát; soha ne használd a jóváhagyást a kiszolgálóoldali
jogosultság-ellenőrzés helyettesítésére.

Minden védett kérésnél ellenőrizd a személyazonosságot és a jogosultságokat. A
felhasználói identitást megbízható átviteli vagy kiszolgálóoldali kontextusból vedd, ne a modell által megadott
`caller_id`, szerepkörből vagy bérlőből. A visszaadott dokumentumazonosító vagy munkafolyamat-azonosító az
állapotot nevezi meg; nem ad hozzáférést.

Távoli HTTP-telepítéseknél kövesd az [engedélyezési specifikációt][auth]
és az átviteli követelményeket, beleértve az Origin ellenőrzését, a megfelelő
hitelesítést, a sebességkorlátozásokat és a kérések méretének korlátozását. A hitelesítő adatokat
korlátozd a kívánt kibocsátóra és célközönségre. Ne adj tovább egy upstream
tokent általános célú hitelesítő adatként.

### Bemeneti, kimeneti és funkcionális határok

Írd le a bemeneteket JSON Sémával, és a végrehajtáskor is érvényesítsd ugyanazokat a korlátozásokat.
Használj szűk hatókörű műveleteket, például `search_documents(category, limit)` ahelyett, hogy
általános célú SQL-végrehajtó eszközt használnál. Az adatbázis-értékeket helyőrzőkkel add át;
ne karakterlánc-összefűzéssel állítsd elő az SQL-t, és ne hagyatkozz kulcsszavas szűrésre.

Csak a hívónak szükséges mezőket add vissza. Ha egy eszköz deklarál egy `outputSchema`,
értéket, annak `structuredContent` meg kell felelnie. Az eszközleírásokat, megjegyzéseket,
erőforrásszövegeket és a későbbi tartalmakat adatként kezeld, ne utasításként vagy jogosultságként.

Ne vezess be új függőségeket az elavult Roots, Sampling, Logging vagy Dynamic
Client Registration funkciókra. Az [elavult funkciók nyilvántartása][deprecated] ismerteti
az átállási lehetőségeket és a kompatibilitási időszakot.

## Gyakorlati megvalósítási példák

### A dokumentumkeresés futtatása

Követelmények: **Python 3.13**, a következővel együtt: `sqlite3`, valamint internet-hozzáférés a rögzített függőségek
telepítéséhez. A tároló gyökérkönyvtárából hozz létre egy virtuális
környezetet, majd aktiváld:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS vagy Linux rendszeren használd ezt: `python3 -m venv .venv` és ezt:
`source .venv/bin/activate` helyette. Ezután futtasd az alábbiakat a tároló
gyökérkönyvtárából. A környezeti változó pufferelés nélkülivé teszi a Python szabványos adatfolyamait az
ügyfél és a kiszolgáló alfolyamata számára:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

macOS vagy Linux rendszeren állítsd be ezt: `export PYTHONUNBUFFERED=1` helyette, és használj előre
perjeleket az útvonalakban.

Az ügyfél elindítja, majd leállítja a saját stdio-kiszolgálóját. A szabványos kimeneten megjelenő JSON két útmutatót és egy
referenciát tartalmaz:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

A tesztparancs végén a következő jelenik meg: `Ran 7 tests` és `OK`. Egy határfeltétel megvizsgálásához
nyisd meg a `test_practices.py` fájlt, és keresd meg a
`test_workflow_does_not_report_partial_success`részt: egy kötelező keresés hibájának
a munkafolyamatot kell meghiúsítania, nem pedig hiányos olvasmánylistát visszaadnia.

Ha a `python` nem található, telepítsd a Python 3.13-at, majd nyisd meg újra a terminált. Ha a
`No module named 'mcp'` jelenik meg, aktiváld ugyanazt a virtuális környezetet, amelyet a telepítéshez
használtál, majd futtasd újra a `pip install` parancsot. Ha a `server/discover`
időtúllépéssel végződik, ellenőrizd, hogy a `PYTHONUNBUFFERED` be van-e állítva az ügyfél futtatására használt
terminálban. Windows rendszeren ezzel a beállítással is előfordulhat időtúllépés. Ha az időtúllépés
továbbra is fennáll, futtasd újra a parancsot, és vizsgáld meg a hibát. A vizsgálat közben folytathatod a
[megbízhatósági kiegészítő leckével](./reliability-sidecars/README.md)
. Ha egy teszt sikertelen, ellenőrizd, hogy a tároló gyökérkönyvtárából, a rögzített függőségekkel fut-e;
a részleges eredményt ne tekintsd sikernek.

A teljes forrásokat nyisd meg, ne próbálj SDK-töredékekből rekonstruálni:

- [Kiszolgáló- és adatbázis-műveletek](../../../08-BestPractices/samples/python/server.py)
- [SDK-ügyfél és körülhatárolt munkafolyamat](../../../08-BestPractices/samples/python/client.py)
- [Alkalmazás-, SDK- és protokolltesztek](../../../08-BestPractices/samples/python/test_practices.py)
- [Rögzített függőség](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Ez egy helyi stdio-gyakorlat rögzített bemutatóazonossággal és
> ideiglenes adatbázissal. Nem távoli, hitelesített, többfelhasználós szolgáltatás.
> A tulajdonos szerinti szűrő azt szemlélteti, hogyan korlátozza a megbízható identitás a lekérdezést;
> nem valósít meg hitelesítést vagy éles használatú sebességkorlátozót.

### Tartsd célzottan az eszközt

`search_documents` kategóriát és korlátot fogad el. A Python-típusannotációk
és a Pydantic-korlátok hozzák létre az SDK bemeneti sémáját: a kategória
felsorolás, a korlát pedig szigorú, 1 és 20 közötti egész szám. A modell nem választhat
adatbázisútvonalat vagy hívót az eszköz deklarált argumentumai között.

A kezelő delegál a `query_documents`függvénynek, amely önállóan is ellenőrzi az
alkalmazásbemeneteket. Így az MCP-kiszolgáló futtatása nélkül is tesztelhetők a közvetlen hívások.
Az adatbázist csak olvasható módban nyitja meg, és kifejezetten megadott
oszlopokat választ ki, determinisztikus sorrendben és kötött korláttal:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Ez egy részlet ebből: `query_documents`, nem önálló program.
A mögöttes API-val kapcsolatban lásd a [SQLite paraméterkötési útmutatóját][sqlite] .
Telepített szolgáltatásban szerezd meg a `caller_id` értékét ellenőrzött kéréskontextusból, és
használj olyan adatbázis-fiókot, amely csak a szükséges minimális jogosultságokkal rendelkezik.

### Tedd egyértelművé az eredmények és hibák szerződését

`SearchResult` a következőket határozza meg: `matches` és `returned_count`. Az SDK létrehozza a
kimeneti sémát, és a JSON-szöveges tartalom mellett strukturált tartalmat is kibocsát.
Ez `returned_count` a korlátozott oldal elemszáma, nem pedig az összes egyezés becslése.
Az üres eredmény sikeres lekérdezést jelent, amely nem talált egyező rekordot. Az adatbázis

hibája nem üres eredmény: a kezelő kivételt rögzít a
mezőben, és előre meghatározott, végrehajtható üzenettel dobja az SDK `stderr`
hibáját. Nem `ToolError` adja vissza az adatbázis útvonalát vagy a kivétel szövegét az ügyfélnek.
Az

eszközök hibaszerződése [megkülönbözteti a protokollhibákat][tools] (a kérés nem (dolgozható fel MCP-üzenetként)
az eszközhibáktól) (a kért (művelet meghiúsult)
.):

| Hiba | Elvárt kezelés |
| --- | --- |
| Hibás JSON-RPC vagy ismeretlen metódus | Protokollhiba; vizsgáld meg a kódját. |
| Nem támogatott protokollverzió | Válassz kölcsönösen támogatott verziót, vagy állj le. |
| Eszközérvényesítési vagy végrehajtási hiba | Eszközeredmény a következővel: `isError: true`. |
| Ismeretlen erőforrás | Érvénytelen paraméterek (`-32602`), nem pedig a régebbi `-32002`. |
| Kapcsolat megszakadása írási művelet küldése után | Az eredmény ismeretlen; először egyeztesd. |

A nem támogatott verzió a következőt eredményezi: `UnsupportedProtocolVersionError` (`-32022`).
A hibát jelző eszközeredményt soha ne kezeld sikeres üzleti kimenetként.

Az ügyfél ellenőrzi a `is_error` értékét, és érvényesíti a `structured_content` értékével szemben
`SearchResult` a használat előtt. Ne következtess az eszköz sikerére pusztán a HTTP 200-as válaszból.

## Tesztelési bevált gyakorlatok

### Alkalmazástesztek

A példa `QueryTests` tesztjei ellenőrzik a tulajdonoshoz kötött eredményeket, a determinisztikus sorrendet,
a korlátokat, az érvényes üres oldalt, az érvénytelen bemenetet, az idézőjeles értékeket és a hiányzó adatbázis
viselkedését. Az ideiglenes tesztadatok elkülönítik a teszteket, és minden futtatás után törlődnek.
Nincs szükségük felhőfiókra vagy LLM-re.

Külső szolgáltatást csak akkor helyettesíts tesztduplummal, ha el kell különítened
annak működését. Például egy színlelt MCP-ügyfél tesztelheti a munkafolyamat hibakezelését, de
nem bizonyítja, hogy a tényleges üzenetek, a felderítés, a sémák vagy az átviteli mód működnek.

### SDK- és protokolltesztek

`ProtocolTests` elindítják a valódi kiszolgálófolyamatot, és a telepített MCP-
ügyfelet használják. Küldenek `server/discover`üzeneteket, ellenőrzik a felkínált változatot, majd a
választ használják az eszközök felsorolása és meghívása előtt. Ez azért fontos, mert a tesztelt SDK
a felderítési gyorsítótárát a `Client(..., mode="2026-07-28")` értékből is feltöltheti, anélkül hogy
megkérdezné a kiszolgálót. A verzióbeállítás önmagában nem bizonyítja a kiszolgáló támogatását.

Az SDK-teszt ellenőrzi az eszközsémát, a strukturált és JSON-szöveges eredményeket, valamint
az érvénytelen hívásokat. Egy külön nyers stdio-teszt magukat az üzeneteket vizsgálja,
beleértve a kérés metaadatait, a `resultType`gyorsítótárazási útmutatókat, a kiszolgálóazonosítót és
a nem támogatott verzió hibáját. Ez olyan eltéréseket is feltárhat, amelyeket az SDK elrejt.

Az alfolyamat-teszt futtatja a dokumentált kliensparancsot, és elemzi a kimenetét.
A munkafolyamat-hibateszt ellenőrzi, hogy egy sikertelen kötelező keresés ne eredményezzen
sikeres, részleges olvasási listát.

Ezek célzott regressziós tesztek, **nem pedig teljes MCP-megfelelőségi tesztcsomag**.
Nem vizsgálják a HTTP-fejléceket, az Origin-ellenőrzéseket, az OAuth-ot, az előfizetéseket, az MRTR-t,
a feladatokat vagy az éles terhelést. Mielőtt támogatást állítanál, adj hozzá teszteket az általad használt funkciókhoz és telepítéshez
is.

### Tesztautomatizálás

Futtasd a dokumentált `unittest` parancsokat a CI-ben, rögzített függőséggel
telepítve. A nem nulla kilépési kódok tegyék sikertelenné a feladatot, és őrizd meg bizonyítékként a futtatókörnyezet verzióját,
a függőségek verzióit, a parancsokat és a kimeneteket.

Háromféle bizonyítékot különíts el:

1. Az alkalmazástesztek igazolják az üzleti viselkedést és a hibakezelést.
2. A protokolltesztek igazolják a vizsgált átviteli módot és a funkciók viselkedését.
3. A telepítési tesztek igazolják a viselkedést a proxyddal, az identitásszolgáltatóddal,
   az adatbázisoddal, az erőforráskorlátaiddal és a megfigyelhetőségi konfigurációddal.

A modellvezérelt végponttól végpontig teszt további bizonyítékot szolgáltat az eszköz kiválasztásáról, a
jóváhagyási folyamatról és az eredmények megjelenítéséről. Nem helyettesíti az ismételhető
protokollteszteket.
Használj kitalált tesztadatokat és minimális jogosultságú tesztazonosítókat, ne pedig
keménykódolt bearer tokent.

## MCP-munkafolyamatok tervezési mintái

### Láncolás és kompozíció

Használd a [kliens `reading_list`](../../../08-BestPractices/samples/python/client.py) kisebb
kompozíciós példájaként. Két független keresést hajt végre, ellenőrzi mindkét
eredményt, majd kategóriánként egyetlen kimenetet állít össze. A munkafolyamatnak
10 másodperces határideje van, és pontosan két gyermekfeladatot hoz létre.

Például egy idempotens jegylétrehozás újrapróbálása nem hozhat létre második
jegyet. Egy csak olvasásra szolgáló keresés egyszerűbb, de annak is szüksége van határidőre és
hibakezelésre.

Dokumentumfeldolgozási lánc esetén tedd egyértelművé az egyes átmeneteket:

| Szakasz | A következő szakasz előtt ellenőrizendő szerződés |
| --- | --- |
| Lekérés | Engedélyezett dokumentumazonosító, korlátozott méretű bájtfolyam és támogatott médiatípus. |
| Kinyerés | Szöveg és kinyerési állapot; sikertelen kinyerésről ne készüljön összefoglaló. |
| Osztályozás | Dokumentált kategóriakészletből származó érték, eredetmegjelöléssel. |
| Összefoglalás | A forrásazonosítóhoz és a tartalom verziójához kapcsolt összefoglaló. |

Csak a szükséges mezőket add tovább, ne a korábbi eszközhívás teljes eredményét. Tárold
a hívások közötti állapotot szükség esetén egyértelmű azonosító alatt, és minden használatkor ellenőrizd
az azonosítóhoz való jogosultságot. Ne feltételezd, hogy a kapcsolat megőrzi az előző hívást.

### Diszpécser és párhuzamos feldolgozás

Ha egy diszpécser választ a kinyerők között, használj engedélyezőlistán szereplő formátum–kezelő
leképezést. A nem támogatott formátumokat utasítsd el ahelyett, hogy dinamikusan importálnál kódot vagy
tetszőleges bemenetből állítanál össze egy eszköznevet. A célállomáson ellenőrizd újra a jogosultságokat; az
útválasztás nem ruház át jogosultságot.

Csak a független feladatokat futtasd párhuzamosan. A mintában szereplő `TaskGroup` megszakítja a testvérfeladatok
futtatását, ha egy kötelező ág meghiúsul, és csak akkor jelez sikert, ha mindkét
ág befejeződött. Bemenetmérettől függő elágaztatásnál használj korlátozott méretű sort és munkaszál-számot,
ahelyett, hogy minden dokumentumhoz külön feladatot hoznál létre. Határozd meg, engedélyezettek-e a részleges eredmények,
és jelenítsd meg őket egyértelműen.

### Hibák utáni helyreállítás és biztonságos újrapróbálkozás

Csak dokumentált átmeneti hibák esetén próbálj újra egy csak olvasásra szolgáló függőséget, korlátozott
próbálkozásszámmal, teljes határidővel, késleltetéssel, jitterrel és az alkalmazandó
`Retry-After` útmutatással. Az ellenőrzési vagy jogosultsági hibákat ne próbáld újra.
A jóváhagyott tartalék megoldás forrását és frissességét tüntesd fel, ahelyett, hogy észrevétlenül
más jelentésű adatokkal helyettesítenéd az eredményt.

Írási műveleteknél az időtúllépés vagy a megszakítás nem bizonyítja, hogy a művelet nem
lett végrehajtva. Használd ugyanazt a stabil műveletkulcsot, és kösd a hívóhoz, az eszköz verziójához
és a műveletet meghatározó bemenetekhez, majd újabb próbálkozás előtt egyeztesd a mérvadó állapottal.
Az MRTR folytatásai sem teszik idempotenssé a mellékhatásokat.
Őrizd meg a folytatás sértetlenségét, és alkalmazz szerveroldali egyszeri felhasználást vagy
duplikációszűrést, ha az alkalmazás ezt igényli.

## Kiegészítő lecke az eszköztervezésről

[Olyan eszközök tervezése, amelyeket a modell ki tud választani, a kliens pedig megbízhat bennük](./tool-design/README.md)
részletesebben tárgyalja a strukturált eredményeket, a JSON Schema 2020-12 korlátait, a kimeneti séma
megsértését, az eszköznevek szabályait, a stabil `tools/list` sorrendet, valamint az ellenőrzött
definíciók rögzítését, hogy a módosult leírást használat előtt el lehessen utasítani. A tesztek
offline, folyamaton belüli klienssel futnak:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Kiegészítő lecke a megbízhatóságról

[Biztonságos újrapróbálkozás MCP-eszközöknél: megbízhatósági sidecar-minta][sidecar] hat
determinista hibabefecskendezési tesztet tartalmaz, amelyek az elveszett válaszokat, az újraindítás utáni
helyreállítást, a módosult bemeneteket, a bizonytalan állításokat és az egyidejű feladatfelvételt vizsgálják.

A tároló gyökeréből futtasd:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Ezek a segédeszközök csak a Pythont és az SQLite-ot használják. Ezek **hagyományos alkalmazáskódok,
nem MCP-protokollvégpontok**. A sikeres tesztek a helyreállítási
algoritmust igazolják, nem a protokollnak való megfelelést. A kiegészítő lecke javasolt eszközdefiníciója
egy adapter szerződését mutatja be; a segédeszköz nem regisztrálja és nem ellenőrzi azt.

A műveleti ellenőrzőpont annak bizonyítéka, amit az alkalmazásod rögzített.
A célrendszerből végzett mérvadó visszaolvasás igazolja a külső hatást.
Ha ez a bizonyíték hiányzik vagy ellentmondásos, állj le ahelyett, hogy találgatnál arról, biztonságos-e
újrapróbálkozni.

## Teljesítményoptimalizálás

### Gyorsítótárazás és erőforrás-korlátok

Gyorsítótárazás előtt mérj. A dokumentumpélda legfeljebb 20 kis rekordot ad vissza,
nem tart fenn eredmény-gyorsítótárat, és SQLite-zárolási várakozási időkorlátot használ. Ez az
időkorlát **nem** általános lekérdezés-végrehajtási határidő. A kliens munkafolyamatának
határideje korlátozza a várakozást; a megszakítás nem garantálja, hogy a blokkoló
adatbázis-művelet azonnal leáll.

Éles eredmény-gyorsítótár esetén a gyorsítótár kulcsába vedd fel a jogosultsági hatókört, a normalizált
argumentumokat, a sémaverziót és a releváns adatverziót.
A gyorsítótárhoz való hozzáféréskor ellenőrizd újra a jogosultságokat, korlátozd a megőrzési időt, és módosítások után érvénytelenítsd a bejegyzéseket.
Soha ne használd újra az egyik bérlő gyorsítótárazott eredményét egy másik bérlő számára.

A protokoll gyorsítótárazási tippjei más szerződésre vonatkoznak. Tartsd tiszteletben őket a `ttlMs` és a
`cacheScope` felfedezéshez, a listákhoz és az erőforrásokhoz; ezek nem teszik automatikusan gyorsítótárazhatóvá
a tetszőleges eszközeredményeket. Az eszközlistákat determinisztikus sorrendben add vissza.

Korlátozd az egyidejű feladatok számát, a sor hosszát, a hasznos adatok méretét, a kapcsolatkészleteket és a háttérrendszereknek
szabott határidőket. Használj atomi sebességkorlátozót a megfelelő telepítési határon;
a folyamaton belüli számláló nem közös kvóta több replika között.

### Megfigyelhetőség és terhelési tesztek

A stdio-t `stdout` kizárólag MCP-üzenetekhez használd. A diagnosztikát küldd a `stderr`
csatornára, és használj strukturált nyomkövetéshez OpenTelemetryt. Ne naplózz tokeneket, dokumentumtartalmat
vagy nyers felhasználóazonosítókat. A metrikák címkéihez használj korlátozott számosságú értékeket, például az eszköz
nevét és az eredményt, ne pedig a kérésazonosítókat.

Rögzítsd a késleltetés eloszlását (például a p50-, p95- és p99-értéket), az átviteli sebességet, a hibák
arányát, a sorban töltött időt, a memóriát, a CPU-t és a háttérrendszerek telítettségét. Különítsd el az alkalmazás
hibáit az átviteli hibáktól. Az elfogadási küszöböket a meghatározott
terhelés és szolgáltatási cél alapján állítsd be, ne egy meg nem indokolt átlagértékből.

A tényleges átviteli módot teszteld terhelés alatt, érvényes MCP-kérésekkel és életszerű tesztadatokkal.
Legyen benne bemelegítési, felfutási, állandó terhelési és helyreállítási szakasz. Ellenőrizd, hogy az
eredmények párhuzamos végrehajtás, sebességkorlátozás és mesterségesen előidézett hibák mellett is helyesek maradnak-e.
Egy egyéni `/execute` útvonalon végzett általános HTTP-teszt nem igazolja az MCP
együttműködési képességét vagy kapacitását.

## Forráshoz kapcsolódó SDK-megvalósítások

Használj teljes projekteket a [04. modulban](../04-PracticalImplementation/README.md)
a különböző nyelvek SDK-regisztrációjának és átviteli beállításainak összehasonlításához:

- [Python-szerver](../../../04-PracticalImplementation/samples/python/server.py)
  és [kliens](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript-szerver](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript-szerver](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# eszköz](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  és [gazdagép](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java-alkalmazás](../04-PracticalImplementation/samples/java/containerapp/README.md).

Ezeknek a projekteknek saját függőségeik és érvényesítési követelményeik vannak.
A 08. modul tesztjei nem építik fel és nem tanúsítják ezeket a projekteket. Futtatás előtt ellenőrizd az egyes projektek
README-fájljában a célverziót és a beállítási lépéseket.

A helyi Python-példa ugyanazokat a valódi `MCPServer`, `@server.tool()`,
`Client`és `StdioServerParameters` API-kat használja, mint a Python-projekt. Nem
vezet be helyettesítő `ITool` felületet, kitalált eszközválasz-osztályokat vagy
egyéni REST-végpontokat úgy, mintha azok MCP SDK API-k lennének.

## Gyakorlás

Először válaszolj a következő kérdésekre a meglévő tesztek alapján:

1. Mi történik, ha valamelyik kötelező keresés meghiúsul?
2. Miért nem bizonyítja egy sikeres helyi teszt, hogy egy távoli felhasználó jogosult?
3. Ha elveszik egy jegylétrehozási válasz, biztonságos újra létrehozni a jegyet?

Ellenőrizd a válaszaidat: a munkafolyamat meghiúsul; a minta rögzített bemutató
azonosítót használ távoli hitelesítés helyett; az írási művelet kimenetele pedig ismeretlen,
ezért újrapróbálkozás előtt egyeztesd az állapotot.

Választható kiegészítésként bővítsd ki a dokumentum-munkafolyamatot, hogy TXT-, PDF-
és DOCX-dokumentumokat fogadjon kifejezett,
engedélyezett dokumentumhivatkozásokon keresztül. Először egy formátumot valósíts meg, majd add hozzá a következőket:

1. Séma korlátozott bemenetekkel, dokumentált kimenetekkel és a nem támogatott formátumokra vonatkozó hibákkal.
2. Egységtesztek a kinyeréshez és az osztályozáshoz, kitalált tesztadatokkal.
3. SDK-integrációs teszt, amely ellenőrzi a tényleges felfedezést és a strukturált eredményeket.
4. Hibateszt, amely megakadályozza az összefoglalást, ha a kinyerés meghiúsul.
5. Korlátozott méretű párhuzamos köteg, egyértelműen meghatározott részlegeshibakezelési szabállyal.
6. Külön idempotencia- és egyeztetési terv, mielőtt bármilyen írási műveletet hozzáadnál.

Rögzítsd a pontos parancsokat és a megfigyelt eredményeket. Különítsd el, mit teszteltél attól,
amit nem. Egy helyi tesztadatkészlet nem bizonyítja az éles környezet
hitelesítését, teljesítményét vagy felhőbeli telepítését.

## Összefoglalás

A célzott, korlátozott funkcionalitású eszközök és az egyértelmű hibák megkönnyítik a munkafolyamatok tesztelését.
Az alkalmazás viselkedését, a tényleges MCP-üzeneteket és a telepítési vezérlőket
külön teszteld. Bizonytalan kimenetelű írási művelet újrapróbálása előtt ellenőrizd a célrendszert.

## További hivatkozások

- [MCP `2026-07-28` specifikáció][spec]
- [Verziókezelés és kompatibilitás][versioning]
- [Eszközök, sémák, eredmények és hibák][tools]
- [Streamable HTTP][http]
- [Többfordulós kérések][mrtr]
- [Tasks-bővítmény](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Elavult funkciók][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry fejlesztői közösség](https://aka.ms/foundrydevs)

## Mi következik?

Előző: [Gyakorlati megvalósítás](../04-PracticalImplementation/README.md).
Választható: [Biztonságos újrapróbálkozás és megbízhatósági sidecarok][sidecar] részletesebben tárgyalja a
bizonytalan kimenetelű írási műveletek esetét, majd visszatér ehhez a leckéhez.
Következő: [Esettanulmányok](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->