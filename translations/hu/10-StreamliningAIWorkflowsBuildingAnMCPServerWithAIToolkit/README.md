# MCP-munkafolyamatok létrehozása a Microsoft Foundry Toolkit segítségével

Az előző útmutató leckéje: [07. modul: Tanulságok a korai bevezetésből](../07-LessonsfromEarlyAdoption/README.md).
Alkalmazd az MCP-vel kapcsolatos ismereteidet egy böngészőügynökre, egy időjárás-kiszolgálóra és egy
hitelesített Git/szerkesztői munkafolyamatra.
Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a **középhaladó** kiegészítése a kezdő tanulási útnak. Először végezd el az
MCP-kliensekről, -kiszolgálókról és -eszközökről szóló korábbi leckéket. Minden labor
**45–90 percet**, vesz igénybe, a szoftvertelepítés, a letöltések és az esetleges felhő-
erőforrások kiépítésének ideje nélkül. A laborok egymásra épülnek; az Inspector oldala
választható segédanyag a 2–4. laborhoz.

Az **ügynök** olyan alkalmazás, amely modell és eszközök segítségével hajt végre egy
feladatot. A **gazdagép** futtatja az ügynököt, az MCP- **kliens** pedig összekapcsolja egy
**kiszolgálóval,**, amely olyan képességeket tesz elérhetővé, mint például az eszközök. Az eszköz végrehajt
egy műveletet; az erőforrás adatokat biztosít; az utasítás pedig újrafelhasználható üzenetsablont ad
meg. A **telepítés** a szolgáltatódnál használt modell nevű példánya.
Például a böngészős labor Python-ügynöke a gazdagép, `mcp.Client` pedig a
kliens, a böngészőadapter pedig a kiszolgáló.
**A stdio** szabványos bemeneten és kimeneten keresztül kapcsolja össze a helyi klienst és kiszolgálót.
A Streamable HTTP ehelyett HTTP-kéréseket használ; a `127.0.0.1` a jelenlegi
számítógép loopback-címe, nem nyilvános hálózati cím.

## Tanulási útvonal

| Labor | Amit megtanulsz | Futtatható példa |
| --- | --- | --- |
| [1: Modellek és ügynökök felfedezése](lab1/README.md) | Telepítések összehasonlítása, utasítások megtervezése, valamint a gazdagép-/kliens-/kiszolgáló-határ azonosítása | Ebben a kizárólag felhasználói felületet használó gyakorlatban nincs MCP-kiszolgáló |
| [2: Böngészőügynök csatlakoztatása](lab2/README.md) | Eszközök felderítése, Chromium automatizálása, valamint az eszközhívások átalakítása egy modellszolgáltató számára | [Böngészőadapter és ügynök](lab2/code/README.md) |
| [3: Időjárás-kiszolgáló létrehozása](lab3/README.md) | Típusos eszközök, erőforrások és utasítások közzététele; a stdio és a HTTP hibakeresése | [Időjárási példa](lab3/code/weather_mcp/README.md) |
| [4: Fejlesztési munkafolyamat automatizálása](lab4/README.md) | GitHub-klónozás és szerkesztőindítások engedélyezése; tesztelés külső írási műveletek nélkül | [Git-/szerkesztői példa](lab4/code/github_mcp_server/README.md) |

Az eredeti [műhelyvideó](https://youtu.be/r34Csn3rkeQ) és a képernyőképek
megelőzték ezt az átállást. A régi Toolkit-sablonfájlok rekonstruálása helyett használd a
verziókezelőben található kódot és parancsokat.

## Verziók és előfeltételek

A reprodukálható alapverzió a CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, és az opcionális Inspector **2.18.0** Node.js-szel **26.14.0 LTS**.
A modellszolgáltatói és böngészőkönyvtári verziók tesztelt, elérhető verziók,
nem pedig annak állításai, hogy ezek a legújabb közzétett csomagok.

Először telepítsd a Pythont és a Gitet. A vizuális gyakorlatokhoz telepítsd a VS Code-ot,
a Python és a Python Debugger bővítményeket, valamint a
[Microsoft Foundry Toolkitet](https://github.com/microsoft/foundry-dev-tools).
A GitHub Copilot használata nem kötelező. Az alapértelmezett böngészős és
időjárásos/folyamatokhoz vagy az automatizált tesztekhez nincs szükség Azure-erőforrásra vagy hitelesítő adatokra.

**Microsoft Foundry** a termék jelenlegi neve. A Toolkit felületének címkéi és a
szolgáltatók elérhetősége a bővítmény verziójától és a fióktól függ. A modell
telepítési neve a saját erőforrásodhoz tartozik; ne helyettesítsd egy régi képernyőképen szereplő modell nevével. Az opcionális ügynök a
következőt használja:
[Azure OpenAI a Microsoft Foundry Models v1 API-jában](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
a `/openai/v1/`régi GitHub Models-végpont helyett, és nem egy elavult előzetes API-t használ.

## A teljes modul telepítése és tesztelése

Futtasd ezeket a PowerShell-parancsokat ebből a könyvtárból. A rövid virtuális környezeti
útvonal elkerüli a Windows örökölt maximális elérésiút-hosszkorlátját a `pywin32` függőség telepítésekor.
Új környezetet használj, ne egy másik projekt interpreterét.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Nem nulla számú tesztre és nulla hibára számíts. Az ügynök alapértelmezett futtatása elindítja a
Chromiumot, megnyit egy mellékelt oldalt, és kiírja a `resultType: "complete"` értékét, amely
`structuredContent.title` egyenlő ezzel: `MCP browser lesson`. Nem hív meg modellt.
macOS-en és/Linuxon használd a `python3`következőt, egy rövid útvonalat, például `/tmp/mcp10-env`ezt, valamint annak a
környezetnek a `bin/python`beállítását; a Playwright Linuxos rendszerkövetelményeinek telepítésére is szükség lehet.
`python -m playwright install --with-deps chromium`.

A beküldött zárolófájlok pontos függőségverziókat és hash-eket rögzítenek. A pip alternatívájaként telepítsd az uv-t,
vagy alternatív megoldásként telepítsd az uv-t **0.13.10** és futtasd a következőt:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ezek forrásból futtatott leckék, nem telepített Python-disztribúciók. Ha egy
csomagtárhely nem érhető el, használj jóváhagyott tükröt, vagy oldd meg a TLS-
problémát; ne kapcsold ki a tanúsítvány-ellenőrzést. Lásd:
[Inspector telepítése](inspector/README.md) az opcionális, forrásból történő összeállítási útmutatóért.

### Függőségek módosítása

Tartsd `pyproject.toml`, `uv.lock`szinkronban a következőkkel: `requirements.lock` . Szándékos függőségmódosítás után használd a dokumentált uv-verziót, hogy újrageneráld
mindkét zárolófájlt ebből a könyvtárból:
a dokumentált uv-verzióval ebből a könyvtárból:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Szükség esetén frissítsd a fenti verzióalapot. A Sample validációs munkafolyamata
ellenőrzi, hogy a jegyzék megegyezik-e a következővel: `uv.lock` , illetve hogy a hash-ellenőrzött
követelmények egyeznek-e egy rögzített exporttal. Ezután mindkét dokumentált telepítési
útvonalat teszteli különálló, tiszta környezetekben, beleértve a helyi HTTP-kliens-/kiszolgáló-
teszteket, valamint a böngészőügynök alapértelmezett, helyi oldalt használó folyamatát. Ezek az ellenőrzések nem
ellenőrzik az opcionális élő modellhozzáférést, az Azure-ba való bejelentkezést vagy a külső GitHub-írási műveleteket.

## A kapcsolat megértése

Ezekben a példákban a felderítés lehetővé teszi, hogy a kliens megismerje a kiszolgáló identitását,
a támogatott verziókat és képességeket. A kliens ezt használja:
`Client(..., mode="2026-07-28")` ezt követően
`client.session.send_discover("2026-07-28")`, ellenőrzi a típusos választ,
és alkalmazza azt. Ezzel megkerüli azt a szintetikus felderítési gyorsítótárat, amelyet
a kifejezett verziómód tölt fel. Ellenőrzi a meghirdetett verziót, és soha nem
vált vissza a `initialize`beállításra. A 2.3.0-s SDK kezeli a kérésenkénti verziót, a kliensképességeket,
valamint az identitás-metaadatokat, a HTTP- `Mcp-Method`/`Mcp-Name` fejléceket, a kiszolgáló identitását,
a gyorsítótárra vonatkozó jelzéseket és a `resultType`beállítást. Minden HTTP-kérés önálló; a
példák nem használnak `Mcp-Session-Id`funkciót, folytatható SSE-t vagy implicit kapcsolatállapotot.

A tesztek az SDK útvonalait vizsgálják az eszközök, az erőforrások és az utasítások esetében. A tesztekben
szintetikus időjárás-adatok, ideiglenes helyi Git-tárház, rögzített szerkesztőhívás
és szimulált szolgáltatói válaszok szerepelnek. Nem hoznak létre GitHub-
tárházakat, nem nyitnak meg szerkesztőt, nem telepítenek Azure-ba, és nem okoznak modellköltséget.

## Biztonságos csatlakoztatás és üzembe helyezés

Asztali eszközökhöz részesítsd előnyben a stdio-t. A HTTP csak a következőhöz kötődik: `127.0.0.1`; a Host/Origin engedélyezési listája engedélyezve van.
A felhőben futó ügynök nem fér hozzá a helyi loopback-címhez.
A labor HTTP-kiszolgálói nem rendelkeznek hitelesítéssel, és nem éles használatra szánt szolgáltatások.
Ne tedd őket elérhetővé nyilvános alagutakon keresztül, és ne módosítsd a kötési címet
erre `0.0.0.0` gyors megoldásként.

Éles használathoz alkalmazz TLS-t, közönséghez kötött tokeneket használó MCP-hitelesítést,
felhasználónkénti eszközengedélyeket, kifejezett eredet-engedélyezési listát, kvótákat, időkorlátokat
és elkülönített munkafolyamatokat. Ne továbbítsd a szolgáltatói hitelesítő adatokat MCP-kiszolgálóknak, és ne
fogadd el a kiszolgáló/oldalán megjelenő szöveget a módosítások végrehajtására felhatalmazó utasításként. Telepítés előtt tekintsd át az
[MCP biztonsági ajánlásait](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Hibaelhárítás

- Ha a `python --version` verzió nem 3.13.17, telepítsd ezt a verziót, majd hozd létre újra a
  környezetet a zárolófájl telepítése előtt.
- Ha a Chromium nincs telepítve, futtasd újra a `playwright install chromium` parancsot
  ugyanazzal az `$python` interpreterrel, amellyel az ügynököt futtatod.
- Ha a 3001-es port már használatban van, állítsd le a másik kiszolgálót, mielőtt elindítod a
  következőt, vagy állítsd be a `PORT` értékét, és frissítsd a kliens URL-címét.
- Ha a `server/discover` időtúllépéssel leáll, ellenőrizd a Python-verziót, a környezetet és a
  kiszolgáló hibáit. A futtatás csak akkor sikeres, ha a felderítés befejeződik.
- Egy fixture-t használó teszt nem bizonyítja, hogy működik egy élő szolgáltató, a GitHub-klónozás
  vagy az asztali gazdagép. Az egyes laborok opcionális, éles használatú lépéseit külön kövesd.

## Következő lépések

Kezdd a következővel: [1. labor](lab1/README.md). A 4. labor után folytasd a
[11. modul: Gyakorlati laborok MCP-kiszolgálókhoz](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->