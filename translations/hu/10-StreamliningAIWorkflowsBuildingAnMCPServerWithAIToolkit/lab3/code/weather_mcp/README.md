# Időjárási MCP-kiszolgáló

Ismerje meg a típusos eszközöket, erőforrásokat és promptokat.
Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a CPython **3.13.17**, MCP SDK **2.3.0**, opcionális debugpy **1.8.22**,
és opcionális Inspector **2.18.0**. Az időjárási adatok determinisztikus tesztadatok,
nem élő előrejelzés; nincs szükség külső időjárási fiókra.

Ez a futtatható kiegészítője ennek: [3. labor](../../README.md). Egy eszköz hajtja végre
az időjárás-lekérdezést, egy erőforrás ismerteti a tesztadatokat, egy prompt pedig
újrafelhasználható kérést ad a modellnek.

## Telepítés és futtatás

Ebből a könyvtárból, PowerShellben:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Hagyja futni a kiszolgálót. A végpontja: `http://127.0.0.1:3001/mcp`.
A stdio használatához futtassa ehelyett `& $python .\src\__init__.py stdio` egy MCP
kliensen keresztül; a stdout kizárólag protokollüzenetek számára van fenntartva. Ha végzett, állítsa le a HTTP-kiszolgálót a
Ctrl+C billentyűkombinációval.

uv esetén állítsa be a `UV_PROJECT_ENVIRONMENT` rövid, erre a célra szolgáló útvonalra, például
`$env:TEMP\mcp10-weather-uv`. A rögzített tranzitív függőségfeloldás használatához futtassa
`uv sync --frozen --extra dev
--python 3.13.17`, majd `uv run --frozen python src/__init__.py http`.
Lásd a [modul beállítási és platformra vonatkozó megjegyzéseit](../../../README.md#install-and-test-the-complete-module).

## Az összes képesség kipróbálása

Kövesse a [közös Inspector-beállítási útmutatót](../../../inspector/README.md) ahelyett, hogy
telepítené a régi Inspector 2.0 függőségcsomagot. Ez opcionális, és nem része
a kiszolgáló futásidejű függőségeinek.

| Művelet | Bemenet | Várt eredmény |
| --- | --- | --- |
| `server/discover` | Nincsenek argumentumok | Tartalmazza a `2026-07-28` és a kiszolgáló azonosítóját |
| `tools/list` | Nincsenek argumentumok | `get_weather` bemeneti és kimeneti sémákkal |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, és egy szintetikus adatforrást |
| `resources/read` | `weather://guide` | Ismerteti a tesztadatokat |
| `prompts/get` | `weather_report`, Seattle | Szintetikus adatokra vonatkozó figyelmeztetés |

Az erőforrásokat és a promptokat olvasás előtt listázza ki. Üres helyszínek esetén az eszköz eredménye
ezt tartalmazza: `isError: true`; a hiányzó erőforrások JSON-RPC-hibát eredményeznek:
`-32602`. Az SDK biztosítja a szükséges `resultType`értékeket, az identitás-metaadatokat és a
gyorsítótárra vonatkozó tippeket egyéni protokoll-szerializálás nélkül.

Az Agent Builderhez manuálisan adja hozzá a helyi Streamable HTTP-végpontot, és
válassza ki az Ön számára elérhető saját üzembe helyezést. Nincs `.aitk` konfiguráció vagy automatikus
kapcsolat. Egy felhőben üzemeltetett ügynök nem fér hozzá a loopback-kiszolgálóhoz.

## Hibakeresés és tesztelés

Állítsa le a meglévő figyelőt, válassza ki ezt a környezetet a VS Code-ban, majd indítsa el:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

A Python Debugger csatolása ehhez: `127.0.0.1:5678`, állítson be töréspontot a `get_weather`,
fájlban, és csatlakoztassa külön az Inspectort. Nincs előre konfigurált összetett indítási profil. Automatizált ellenőrzéshez telepítse a
modul gyökérkönyvtárának tesztkörnyezetét
[modult,](../../../README.md#install-and-test-the-complete-module),
majd futtassa a modul könyvtárából:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

A tesztek a valódi SDK-n keresztül ellenőrzik az időjárási eszközt, az erőforrást és a promptot.
A vizuális hibakeresést és az Agent Builder-kapcsolatokat interaktívan kell ellenőrizni.

## A HTTP biztonságos konfigurálása

Állítsa be a `PORT` indítás előtt egy másik port kiválasztásához, és frissítse az ügyfél URL-címét.
A kiszolgáló csak a megfelelő loopback Host/Origin értékeket fogadja el. Nincs
hitelesítés: ne tegye közzé alagúton keresztül, és ne kösse nyilvános címhez.
Éles környezetben szükséges engedélyezéssel, TLS-sel, elkülönítéssel és felhasználónkénti jogosultságokkal kapcsolatban lásd
a [telepítési határokról szóló részt](../../../README.md#connect-and-deploy-safely).

## Hibaelhárítás

- Ha a figyelő nem indul, mert a 3001-es port foglalt, állítsa le a másik
  kiszolgálót, vagy állítsa be a `PORT` értékét, és frissítse az ügyfél URL-címét.
- Ha az Inspector nem tud csatlakozni, ellenőrizze, hogy fut-e a kiszolgáló, és hogy
  a loopback URL-hez a HTTP-t, vagy a Python-parancshoz a stdio-t választotta-e.
- Ha egy eszköz érvénytelen helyszínt jelez, adjon meg egy legfeljebb
  120 karakter hosszú, nem üres karakterláncot. A hiányzó erőforrás protokollhiba, nem időjárási adat.

Vissza a [3. laborhoz](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->