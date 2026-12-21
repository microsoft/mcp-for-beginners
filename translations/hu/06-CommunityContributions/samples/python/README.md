# Helyi CSV-hozzájárulási példa

Ez a lecke a következőhöz készült: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült idő:** 45–90 perc, a beállítást és a
függőségek letöltését nem számítva.

Ez a tananyaghoz készített szerver a hivatalos Python SDK-val mutat be
egy hasznos hozzájárulást adatbázis, modell, API-kulcs vagy hálózati szolgáltatás nélkül.
A következőt használja: `mcp==2.3.0` és a CPythont `3.13.17`. Az SDK minimális Python-verziója
3.10; más futtatókörnyezeteket ehhez a példához nem ellenőriztünk teljes körűen.

## Mit fogsz csinálni?

Futtatsz egy klienst, amely elindít egy helyi szervert, felderíti annak eszközét, majd megkéri, hogy
foglalja össze, szűrje és alakítsa át a CSV (vesszővel elválasztott értékeket tartalmazó) szöveget. Ezután módosítod
a kliens szűrőjét, és megjósolod az eredményt. Alapvető Python-, JSON- és
terminálismeretekre, valamint az MCP-eszközhívások ismeretére lesz szükséged a
[közösségi leckéből](../../README.md).

Szükséged lesz a tároló helyi példányára, a CPython `3.13.17`egy terminálra,
valamint hálózati kapcsolatra a rögzített csomagok telepítéséhez. Fiókra vagy API-kulcsra
nincs szükség. Használj szintetikus adatokat: ne tegyél személyes vagy bizalmas CSV-adatokat
a példakódba, nyilvános hibajegyekbe vagy naplókba.

## Beállítás és futtatás

A tároló gyökérkönyvtárából lépj be a példakönyvtárba, és hozz létre egy elkülönített
Python-környezetet. A csomagok telepítéséhez hálózati kapcsolat szükséges; a példa
futtatásához nem.

Windows PowerShellben, a kiválasztott CPythonnal ezen: `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS-en vagy Linuxon:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Ellenőrizd a verziókimenetet, mielőtt továbblépsz. A teszteket és a klienst
Linuxon, CPython `3.13.17`-nal futtattuk. A pontos, új virtuális környezet létrehozására vonatkozó lépéseket és a
CPythont `3.13.17` macOS-en és Windowson **NEM ELLENŐRIZTÜK** mert még
nem futtattuk le. Windowson, CPython `3.13.14`-nal időnként a felderítés és a
leállítás időtúllépése fordult elő; ez nem feltétlenül jelent beállítási hibát.
Ha csak futtatni szeretnéd, telepítsd a következőt: `requirements.txt` helyette; a tesztparancsnak szüksége van a
következőre: `requirements-test.txt`.

A kliens elindítja a `csv_server.py` programot ugyanazzal az értelmezővel, tényleges
`server/discover`-t küld, ellenőrzi és átveszi az eredményét, felsorolja az eszközt, majd meghívja mindhárom
műveletet. A modern verziót rögzíti; nem tér vissza egy örökölt inicializálási kézfogáshoz.
A hibák továbbterjednek, nem sikeres eredményként jelennek meg.
A szerver kizárólag a szabványos kimenetre írja a protokollüzeneteket;
az SDK diagnosztikai üzenetei a szabványos hibakimenetre kerülnek.

A JSON-kimenet tartalmazza a következőt: `protocol: "2026-07-28"`, egy nevű eszközt:
`csv_processor`, egy összefoglalót, amelyben szerepel `rowCount: 2`, egy szűrést, amely a New York-i Grace-t adja vissza
New Yorkból, valamint két átalakított rekordot. `supported_versions` a tényleges
szerver által meghirdetett lista, nem pedig az a rögzített feltételezés, hogy csak egyetlen verziót támogat.
csak egy verziót.

## Próbálj ki egy másik szűrőt

1. Nyisd meg a következőt: `client.py` egy szövegszerkesztőben. Keresd meg a `filter_value="York"` részt, és módosítsd
   `York` erre: `London`. Mentsd a fájlt.
2. A példakönyvtárból futtasd újra a klienst ugyanazzal az értelmezővel:
   `.\.venv\Scripts\python.exe client.py` PowerShellben, vagy
   `.venv/bin/python client.py` macOS-en/és Linuxon.
3. A `results.filter`részben az az elvárt, hogy `filteredRowCount` legyen `1` és `data` pedig
   az Ada Londonban eredményt tartalmazza Grace New Yorkban helyett. Az összefoglaló és az
   átalakítás továbbra is mindkét rekordot tartalmazza.
4. Módosítsd vissza a `London` értékre, majd mentsd el. Futtasd újra a klienst és a teszteket, hogy `York` visszaállítsd és ellenőrizd az eredeti példát.
   az eredeti példa visszaállításához és ellenőrzéséhez.

Miért találta meg a szűrő Londont? Azt ellenőrzi, hogy a szűrő értéke előfordul-e
kis- és nagybetűket megkülönböztető literális részsztringként a `city` mezőben.

## Hibaelhárítás

- **Eltér a Python-verzió, vagy a parancs nem található:** Telepítsd a CPythont
  `3.13.17` és győződj meg róla, hogy a verziózott értelmező elérhető a terminál elérési útján.
  Hozd létre újra a virtuális környezetet ezzel az értelmezővel.
- **Nem sikerül a csomagok telepítése:** Ellenőrizd a hálózati kapcsolatot, majd futtasd újra a telepítési
  parancsot ebből a könyvtárból. A tesztekhez szükséges csomagok az SDK-t is telepítik.
- **`No module named mcp` vagy `pytest`:** használd a virtuális környezet Pythonját
  a fentiek szerint, és telepítsd a `requirements-test.txt` csomagot abba a környezetbe.
- **`server/discover` időtúllépés történik:** Ellenőrizd, hogy a virtuális környezet a
  dokumentált Python-verziót és függőségeket használja-e, majd próbáld újra. A kliens
  tíz másodpercet vár a válaszra; a szerver lassú indulása túllépheti ezt az időt.
- **Hiba a CSV-fejlécekkel vagy a sorok mezőinek számával kapcsolatban:** Adj meg nem üres, egyedi fejléceket,
  és minden sorban ugyanannyi mezőt. Lásd az alábbi korlátozásokat.
- **A kliens vagy a tesztek hibát jeleznek a szűrő kipróbálása után:** Állítsd vissza a `York` értéket a
  `client.py`fájlban; a dokumentált kliens tesztje az eredeti példát várja.

## Az eszköz szerződése

Minden híváshoz szükséges a `csv_data` (CSV-szöveg) és a `operation`.

| Művelet | További argumentumok | Strukturált eredmény |
| --- | --- | --- |
| `summary` | Nincs | Oszlopok, elemszámok, az első öt mintasor |
| `filter` | `filter_column`, `filter_value` | Elemszámok és egyező rekordok |
| `convert` | Nincs | `columns`, `rowCount`, minden sor a `data` |

Az összefoglaló mezői: `columns`, `columnCount`, `rowCount`, valamint `sampleRows`.
A szűrő mezői: `originalRowCount`, `filteredRowCount`, valamint `data`.

A szűrés kis- és nagybetűket megkülönböztető, **literális részsztringre** illeszkedik, nem reguláris kifejezésre.
Az üres szűrőérték minden sorra illeszkedik. Más művelethez tartozó szűrőargumentumok
hibát okoznak. Az átalakítás karakterláncként őrzi meg az értékeket,
beleértve az olyan azonosítókat is, mint a `"001"`. A csak fejlécet tartalmazó CSV érvényes, és
nem ad vissza adatsorokat.

A szerver legfeljebb 16 384 UTF-8-bájtot, 100 adatsort és 32 oszlopot fogad el.
A fejléceknek nem üresnek és egyedinek kell lenniük, és minden rekordnak meg kell egyeznie a fejléc
szélességével. Az idézőjelek közé tett vesszők és újsorok támogatottak. A mező nélküli üres sorok
szélességi eltérésként elutasításra kerülnek. A hiányzó bemenetek, a nem támogatott műveletek,
a hibás CSV és a túllépett korlátozások látható eszközeredményben jelennek meg hibaként.

A szerver nem fogad el URL-eket, nem nyit meg fájlokat, nem értékel ki képleteket, és nem következtet
a számadatok típusára. Az átalakítás JSON-kompatibilis rekordokat ad vissza; nem
exportál táblázatot. Ezek alkalmazásszintű korlátozások, nem átviteli szintű
üzenetméret- vagy sebességkorlátozások. A gazdagépnek ettől függetlenül korlátoznia kell a bejövő üzeneteket,
a párhuzamosságot és a teljes folyamat erőforrás-használatát. Ez a helyi gyakorlat nem
mutat be távoli HTTP-telepítést, hitelesítést, nyilvántartásba történő közzétételt
vagy a gazdagép felhasználói felületével való integrációt.

## Tesztelés

`python -m pytest -q` a telepített hivatalos SDK-t valódi alfolyamatokkal
és stdio-val teszteli, nem pedig szimulált átvitellel. Lefedi a felderítést, a létrehozott bemeneti
sémát, mindhárom műveletet, a literális szűrést, az idézőjeles mezőket, a megőrzött
karakterlánc-értékeket, az üres eredményeket, a hibás bemenetet, a pontos korlátozásokat és azok
túllépését, valamint a dokumentált klienst. Egy nyers protokollüzeneteket vizsgáló teszt ellenőrzi a modern
metaadatokat, a teljes eredményburkokat és a nem támogatott verzió elutasítását,
anélkül, hogy elküldené a `initialize`.

Ezekhez a Python-forrásfájlokhoz nincs fordítási vagy/buildlépés. A telepítés,
az importálások, a tesztek és a kliens végpontok közötti futtatása a releváns végrehajtható
ellenőrzések; ez nem csomagolt terjesztési build.

## Hivatkozások

A CSV-viselkedés tananyaghoz készített kód, nem az MCP beépített szabványos könyvtárának része.
Az itt használt SDK API-k megismeréséhez lásd:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, a típusokból származtatott sémák és a hivatalos csomagnév.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  eszközregisztráció és stdio-kiszolgálás.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` a látható alkalmazáshibákhoz.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  rögzített kliensmód és típusos felderítés/listázási/hívási eredmények.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` és `adopt`.

Protokollreferencia:
[az MCP verziózása és kompatibilitása](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Főbb tanulságok

A kliens felderít egy helyi eszközt, és CSV-szöveggel hívja meg. A szerver
strukturált eredményeket ad vissza, megőrzi a karakterláncokat, és elutasítja az érvénytelen bemeneteket.

## Mi következik?

Térj vissza a [közösségi leckéhez](../../README.md), vagy folytasd itt:
[A korai alkalmazás tanulságai](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->