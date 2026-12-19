# 3. labor: Időjárási szerver létrehozása és hibakeresése

Típusos időjárási eszköz, erőforrás és prompt közzététele az MCP SDK-val **2.3.0**,
majd viselkedésük vizsgálata stdio-n és Streamable HTTP-n keresztül.
Ez a lecke a következőre készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Szint:** Középhaladó. **Időtartam:** 45–90 perc, a beállítást, a letöltéseket
és a felhő-erőforrások kiépítését nem számítva.

## Tanulási célok

- Bemeneti korlátozások és strukturált eszközkimenetek megadása.
- Az eszköz végrehajtási hibáinak megkülönböztetése a JSON-RPC protokollhibáktól.
- Erőforrás és prompt elérhetővé tétele az eszköz mellett.
- Jelenlegi protokollú szerver hibakeresése a régi kézfogás nélkül.
- Kompatibilis asztali gazdagép csatlakoztatása generált Toolkit-fájlok meglétének feltételezése nélkül.

## Előfeltételek

Végezze el a következőt: [2. labor](../lab2/README.md). Használja a CPython **3.13.17**, opcionális
debugpy-t **1.8.22**, és az opcionális Inspectort **2.18.0** Node.js-szel **26.14.0 LTS**.
Minden telepítési/és futtatási parancs megtalálható a [időjárási mintaprojekt README-fájljában](code/weather_mcp/README.md).

## A szerver vizsgálata

Az MCP **eszköz** műveletet hajt végre, az **erőforrás** pedig adatokat szolgáltat egy URI alapján,
a **prompt** pedig újrafelhasználható üzenetsablon. A séma leírja
azokat a mezőket és korlátozásokat, amelyeket az ügyfél az eszköz meghívása előtt megvizsgálhat.

Nyissa meg a következőt: [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` az SDK 2.x magas szintű szerverosztálya; ez váltja fel az 1.x-es
`FastMCP` nevet. A `get_weather` függvény nem üres, korlátozott hosszúságú
helyet fogad el, és egy Pydantic `Weather` modellt ad vissza. Az SDK létrehozza a bemeneti és a kimeneti sémát is, valamint előállítja
és kimeneti sémákat, és létrehozza `structuredContent`.

Az eszköz véletlenszerű előrejelzés helyett determinisztikus oktatási adatokat ad vissza.
A `source` mező jelzi, hogy az eredmény nem aktuális időjárási adat. Az üres vagy csak szóközöket tartalmazó
helyek hibát okoznak; a hiba nem sikeres karakterláncként kerül visszaadásra.

Az `weather://guide` erőforrás ismerteti ezt a korlátozást. A `weather_report`
prompt arra kéri a modellt, hogy közölje ezt. Az Inspectorral sorolja fel és hívja meg mindhárom képességtípust; ne tévessze össze a prompt sablonját azzal az utasítással, hogy egy eszköz automatikusan fusson.
eszközt automatikusan.
futtassa.

## Futtatás és csatlakozás

Kövesse a [mintaprojekt beállítási útmutatóját](code/weather_mcp/README.md#install-and-run).
A belépési pont a következőket támogatja: `stdio`, `http`, valamint a `streamable-http` álnevet.
A HTTP ezen a címen figyel: `http://127.0.0.1:3001/mcp`, explicit Host-/és Origin-ellenőrzésekkel,
JSON-válaszokkal és állapot nélküli kérésekkel.

Egy jelenlegi protokollt használó Toolkit Agent Builderben adja hozzá ezt a végpontot egyéni
Streamable HTTP MCP-szerverként, és válasszon egy elérhető modelltelepítést. Tegye fel a kérdést:
`What does the Seattle weather fixture say, and is it a live forecast?`
Ellenőrizze, hogy a válasz jelzi-e a szintetikus adatok használatát.

Ha nincs jóváhagyott modelltelepítése, hagyja ki az Agent Buildert, és használja
az Inspectort vagy az alábbi automatizált teszteket. A mintaprojekt nem biztosít
automatikus Agent Builder-indítási profilt.

## Hibakeresés és ellenőrzés

Használja a következőket: [Inspector-forrás beállítása és CLI-parancsok](../inspector/README.md).
Fedezze fel a szervert, listázza az eszközöket,/az erőforrásokat/és a promptokat, hívja meg a következőt: `get_weather`, olvassa be a következőt:
`weather://guide`, és kérje le a következőt: `weather_report` helyargumentummal.
Vizsgálja meg az eszköz strukturált tartalmát és az elérhető gyorsítótárra vonatkozó jelzéseket. Az Inspector
CLI-je kihagyhatja a vezetékes üzenetburkolat `resultType: "complete"`.
Seattle esetén a következőkre számítson: `temperature_c` 21, `condition` `Sunny`, valamint egy olyan `source`
értékre, amely jelzi, hogy az eredmény oktatási célú tesztadat. Ugyanezek az értékek nem jelentenek
előrejelzést egyetlen városra sem.

A [mintaprojekt hibakeresési útmutatója](code/weather_mcp/README.md#debug-and-test)
a debugpy-t csak loopback interfészen indítja el. Helyezzen el egy töréspontot a következőben: `get_weather`, majd csatlakoztassa a
VS Code-ot, és hívja meg az ügyfélből. A hibakereső folyamat elindulása még nem
bizonyítja, hogy vizuális gazdagép csatlakozott.

A modul gyökérkönyvtárában lévő ellenőrzési környezetből futtassa:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Ezek valódi SDK-útvonalak, nem csupán a Python-függvény közvetlen hívásai. A tesztek ellenőrzik
az aktuális metaadatokat és útválasztási fejléceket, az erőforrásokat/a promptokat, az érvénytelen bemeneteket,
a hiányzó erőforrás miatti hibát `-32602`, valamint a különálló HTTP-kéréseket
inicializálás és munkamenet-azonosító nélkül.

## Ellenőrzés és hibaelhárítás

Miért teszünk elérhetővé eszközt és erőforrást is? Az eszköz strukturált
megfigyelést ad vissza egy adott helyre; az erőforrás pedig elmagyarázza, hogyan kell értelmezni. A
prompt sablon, és önmagában nem hívja meg az eszközt. Az üres hely
hiba, nem pedig előrejelzés.

Ha a HTTP-port foglalt, vagy az Inspector nem tud csatlakozni, állítsa le a másik figyelő folyamatot,
és ellenőrizze az URL-t és az átviteli módot a
[mintaprojekt hibaelhárítási útmutatójában](code/weather_mcp/README.md#troubleshooting).

Megismerte mindhárom képességtípust és azok korlátait. Térjen vissza a következőhöz:
[előző lecke: 2. labor](../lab2/README.md), vagy folytassa ezzel:
[4. labor: Fejlesztési munkafolyamat automatizálása](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->