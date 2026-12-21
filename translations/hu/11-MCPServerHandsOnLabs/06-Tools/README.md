# Eszközfejlesztés

Ez a lecke a következőkre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használj CPython **3.13.17**, **mcp 2.3.0**, és opcionálisan Inspectort **2.18.0**.
Minden eszköz itt található: [a kanonikus szerver](../../../../11-MCPServerHandsOnLabs/solution/server.py); ne állíts össze
részleges kódrészletekből egy második alkalmazást.
A beállítási időn felül 45–90 percet szánj rá. Fejezd be a
[szerver megvalósítását](../05-MCP-Server/README.md) és telepítsd a
[tesztelési követelményeket](../solution/README.md#run-without-external-services).

## Tanulási célok

- Tervezz eszközöket ellenőrzött paraméterekkel.
- Valósíts meg SQL-injekcióval szemben ellenálló adatbázis-hozzáférést.
- Tedd lehetővé a séma hasznos feltárását.
- Készíts egyedi értékesítési elemzéseket.
- Tedd egyértelművé a hibákat, és ne találj ki adatokat, ha azok nem állnak rendelkezésre.
- Korlátozd az eszközök munkáját, és mérd a teljesítményt.

## Válassz szűk körű szerződést

| Eszköz | Szükséges üzleti argumentumok | Eredmény |
| --- | --- | --- |
| `health` | `store_id` | Adatbázis rendelkezésre állása |
| `schema` | `store_id` | Látható kiskereskedelmi tábla/oszlopmetaadatai |
| `sales_summary` | `start`, `end`; `store_id` MRTR-en keresztül megadva vagy kiválasztva | Az 50 legnagyobb termékbevétel-összesítés |
| `search_products` | `store_id`, `query`; opcionálisan korlátozott számú `limit`, `mode` | Szemantikus vagy hibrid termékegyezések |
| `recommend_products` | `store_id`, pozitív `product_id`; opcionálisan korlátozott számú `limit` | Hasonló, engedélyezett termékek, a kiinduló termék nélkül |

A dátumok egy félig nyitott intervallumot jelölnek `[start, end)` legfeljebb 366 napra. A keresési
szöveg hossza 1–1000 karakter; az eredménykorlát 1–50. Az áruházazonosítók
formátuma korlátozott, de **a megbízó engedélyezési listája**, — nem az azonosító formátuma — biztosít hozzáférést.

A csak olvasásra szolgáló eszközannotációk segítenek a gazdagépeknek a döntéshozatalban. Nem érvényesítik a
jogosultságokat. Ezt az engedélyezés, a csak olvasási tranzakciók, a SELECT-hozzáférésre korlátozott jogosultságok, az RLS
és a paraméterezés biztosítja.

## A tetszőleges SQL helyett használj névvel ellátott lekérdezéseket

Az alkalmazás explicit műveletekkel támogatja a sémák feltárását és a bevételek elemzését.
A modell nem küldhet be SQL-t, nem választhat adatbázis-kapcsolati
szerepkört, nem állíthatja be közvetlenül az RLS környezetét, és nem adhat meg tetszőleges azonosítókat.

Vizsgáld meg `SALES_SQL` és `SEARCH_SQL` a [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Az áruházazonosítók, dátumok, vektorok, szövegek és korlátok kötött értékek. Kulcsszavas tiltólista
vagy a „csak SELECT” karakterlánc-ellenőrzése nem SQL-elemző, és nem biztonsági határ.

Új jelentés hozzáadásához határozd meg az üzleti paramétereit, írj rögzített lekérdezést,
korlátozd a bérlőkhöz kapcsolódó illesztéseket, majd az eszköz regisztrálása előtt teszteld az engedélyezést és az SQL-paraméterezést.
Ha az azonosítók változhatnak, rendelj egy szűk körű, explicit felsorolást rögzített SQL-
részletekhez; a helyőrzők értékeket kötnek be, SQL-szintaxist nem.

## Kövesd az MRTR-folyamatot

Hívd meg a `sales_summary` eszközt dátumokkal, de áruház megadása nélkül:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Ez egy eszközhívás paraméterobjektuma, nem teljes, nyers JSON-RPC-boríték.
Az SDK hozzáadja az aktuális kérés metaadatait.

A szerver egy `input_required` olyan bejegyzéssel tér vissza, amelynek `inputRequests.store` a
metódusa `elicitation/create` és amelynek `params.requestedSchema` objektum
sémája. A kompatibilis kliens bekéri a választ, majd ugyanazt az eszközt és argumentumokat
újrapróbálja, a következővel: `inputResponses`. Az átlátszatlan értéket változatlanul `requestState` add vissza, ha
az SDK ilyet adott vissza.

A kezelő Pythonban a `ctx.input_responses` és az `types.ElicitResult` értéket használja,
nem pedig a vezetékprotokoll camelCase attribútumneveit találgatja. Ellenőrzi az elfogadást,/az elutasítást,/a megszakítást,
érvényesíti a kiválasztott értéket, és a lekérdezés előtt ismét ellenőrzi az engedélyezést. Semmilyen adatbázis-
művelet nem történik a kérdéskörben vagy megszakításkor.

Az aktuális folyamathoz nincs szükség alkalmazásszintű folytatóazonosítóra: a dátumok
továbbra is explicit módon szerepelnek, az áruházra adott válasz pedig nem jogosultság. Az újrajátszott vagy
kéretlen bemeneti válaszokat ne tekintsd engedélyezésnek. Ha egy későbbi feladat
jóváhagyást igénylő műveletet vezet be, kösd a jóváhagyási/állapotot a hitelesített hívóhoz és a
pontos művelethez; ez az áruházválasztási példa nem jóváhagyás mellékhatásokra.

## Tényeket és hasznos hibaüzeneteket adj vissza

A jelentés egy `CallToolResult` ember által olvasható tartalommal és
`structured_content`formáját használja. Más eszközök szótárakat adnak vissza, amelyeket az SDK aktuális eredményekké alakít.
Az áruházhoz való hozzáférés megtagadása, érvénytelen tartomány, hiányzó beágyazás vagy függőségi
hiba hibát eredményez, soha nem sikeres, üres visszatérést.

A keresés nem tér vissza csendben kulcsszavas találatokkal, ha a beágyazási szolgáltatás hibát jelez.
Tedd láthatóvá a hibát, hogy a gazdagép megmagyarázhassa, kifejezetten
korlátozott szabályzat szerint újrapróbálkozhasson, vagy másik eszközt választhasson. Ne szivárogtass szolgáltatói válaszokat vagy
adatbázis-kapcsolati adatokat a modellnek.

## Gyakorlati feladat

A(z) `solution`könyvtárból futtasd az MRTR- és az érvényesítési teszteket:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Hasonlítsd össze az áruház megadása nélküli, a megszakított áruházválasztású és a jogosulatlan áruházra irányuló hívásokat a
[tesztforrásban](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Ellenőrizd,
hogy egy kizárólag Seattle-re jogosult megbízó Redmond kiválasztása esetén sem a
tárolót, sem a szolgáltatót nem éri el.

Tervezz korlátozott készletjelentést a meglévő termékkészlet-oszlop használatával.
Mielőtt hozzáadnád, határozd meg az engedélyezési és kimeneti szerződést. Mérd meg a
lekérdezést valódi adatokon, és ne tekintsd a kis offline tesztek futásidejét terheléses
teszteredménynek.

Ellenőrizd, hogy érted-e: az áruház bekérése MRTR-en keresztül bemenetet szolgáltat,
nem jogosultságot. A szervernek engedélyeznie kell a kiválasztott áruházhoz való hozzáférést, mielőtt elérné
a tárolót vagy a szolgáltatót.

## A tanultak összefoglalása

A jó eszközök üzleti műveleteket, nem pedig közvetlen jogosultságot biztosítanak.
[Előző: szerver megvalósítása](../05-MCP-Server/README.md) |
[Következő: szemantikus keresés](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->