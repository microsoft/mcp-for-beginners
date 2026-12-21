# Érvényesítési bizonyítékok

Ez a lecke a következőre irányul: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Érvényesítés dátuma: **2026-12-03 UTC**. Környezet: Windows x64, izolált
**CPython 3.13.17** virtuális környezet, hivatalos **mcp 2.3.0**.

## Az ellenőrzések megismétlése

A következőből: `11-MCPServerHandsOnLabs/solution`, futtassa ezt:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

A virtuális környezet a kiválasztott CPython 3.13.17
értelmezővel jött létre. A függőségek telepítése a szokásos pip használatával és
tanúsítvány-ellenőrzéssel sikerült, miután az uv csomagletöltés közbeni TLS-kézfogása meghiúsult.
Nem használtunk globális csomagokat vagy TLS-ellenőrzést megkerülő jelzőket.

## Megfigyelt bizonyítékok

| Ellenőrzés | Eredmény és korlát |
| --- | --- |
| Függőségek visszaállítása | SIKERES új, izolált környezetben, a rögzített követelmények használatával |
| Alapértelmezett pytest-tesztcsomag | SIKERES: **39 sikeres, 1 kihagyva**, a figyelmeztetéseket hibaként kezelve (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nem maradtak SDK-elavulási figyelmeztetések |
| Függőségek konzisztenciája | SIKERES: `python -m pip check` nem jelez hibás követelményeket |
| Python-fordítás | SIKERES: a futásidejű forráskód és a tesztek lefordulnak |
| Markdown-lintelés | SIKERES: markdownlint-cli2 0.24.2, 17 Markdown-fájl, nulla probléma; hosszú táblázat/kódsorai mentesülnek a modul hatókörére korlátozott konfiguráció alapján |
| PowerShell-példák | SIKERES: minden PowerShell-kódblokkot feldolgozott a natív PowerShell-elemző; a külső parancsokat nem futtattuk le pusztán azért, mert elemezhetők |
| Hivatalos SDK-eszközútválasztás | SIKERES mind az öt eszköz esetében, mindkét keresési módban, az érvényesítésnél, a megtagadott tárolóknál, a megszakításnál és a függőségi hibák esetén; az explicit protokollon keresztüli felderítés ellenőrzi, hogy/átveszi a szerver válaszát, és ellenőrzi a kiválasztott verziót |
| Stdio JSON-RPC | SIKERES: felderítés, az eredmény szükséges típusai, nem támogatott verzió miatti hiba `-32022`, hiányzó erőforrás miatti hiba `-32602`, MRTR, kezelői naplózás stderrre, valamint protokoll-naplóértesítés hiánya akkor is, ha `logLevel` meg van adva |
| Adatbázis-határ | SIKERES beinjektált pool használatával: tranzakción belüli tenantkörnyezet, paraméterezett SQL-értékek, visszagörgetés/felszabadítás hibák és megszakítás esetén |
| Szolgáltatói határ | SIKERES valódi HTTP-klienssel és beinjektált átviteli réteggel: telepítés, hatókör, kérés törzse, vektor-ellenőrzés és kitakart hibák |
| Dokumentumpéldák | Python-forráskódrészletek és SQL/konfigurációs szintaxis/alakellenőrzések futnak az alapértelmezett pytest-tesztcsomagban; ezek nem külső szolgáltatás végrehajtását igazolják |
| Inspector 2.17.0 | SIKERES: modern `tools/list` és `tools/call` mind az öt eszköz esetében, a valódi stdio-alkalmazás/útválasztóján, kizárólag teszteléshez használt külső függőségekkel |

Az Inspectort a hivatalos 2.17.0-s kiadás forráskódjából építettük
`2069a1a4d8c777360621f4c90c04017012bd5fae`Node.js használatával **26.14.0**.
Ez **forráskódból történő builddel igazolt együttműködési bizonyíték,**, nem pedig annak állítása, hogy a
közzétett npm-csomagot telepítettük. A CLI-meghívás az alkalmazás Python-
értelmezőjét és
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`valamint
`--connect-timeout 15000`használta. Ezután minden eszközt meghívtunk a következővel: `--method tools/call`,
saját `--tool-name`értékkel és explicit `--tool-args-json`.

Az SDK elavultnak jelöli a naplóértesítési segédfüggvényét (SEP-2577). Az
alkalmazás már nem hívja meg: a jelentéskészítő eszköz a megtisztított sorok számát naplózza
a Python `logging` modulján keresztül, stderrre. A módosítás előtt a tesztcsomag
négy `MCPDeprecationWarning` üzenetet írt ki a segédfüggvény hívásából; most
figyelmeztetéseket hibaként kezelve is tisztán lefut. A stdio protokollteszt ellenőrzi,
hogy nem küldünk `notifications/message` még akkor sem, ha a kérés megad
`io.modelcontextprotocol/logLevel`értéket, hogy megjelenik a stderr-sor, és hogy nincs
tartós naplószint-módosítás.

### 2026-12-04-i újbóli érvényesítés a naplózási módosítás után

A tesztcsomagot 2026-12-04 UTC-n ismét lefuttattuk CPython 3.13.17-tel, valamint a rögzített
`mcp 2.3.0`. `httpx2` feloldása erre az értékre vezetett: **2.16.2** nem pedig a rögzített
**2.17.0**: az elérhető csomagindex a 2.16.2-es verziónál megállt, a PyPI-fájl
gazdagépe pedig nem tudta végrehajtani a TLS-kézfogást erről a gépről. `mcp 2.3.0` csak ezt igényli:
`httpx2>=2.10.0`, de a pontos **2.17.0-s verziórögzítés itt NINCS ELLENŐRIZVE** . Sem
TLS-ellenőrzést megkerülő jelzőket, sem globális telepítést nem használtunk. Az Inspectort **nem** futtattuk újra
ehhez a naplózási módosításhoz; a fenti Inspector-bizonyíték korábbi.

## Hiba a rögzített módú felderítésben

Az SDK 2.3.0 szintetikus felderítést tölt elő a következőhöz: `Client(mode="2026-07-28")`;
`session.discover()` és kérés küldése nélkül is visszaadhatja azt. A példa és a
protokolltesztek most meghívják a következőt: `send_discover("2026-07-28")`, ellenőrzik a nyers választ
mint `DiscoverResult`, átveszik, majd ellenőrzik `session.protocol_version`.

Az új mintabelépési pont regressziós tesztje az eredeti klienssel megbukott:
nem észlelt felderítési kérést. A javított klienssel, a
valódi SDK-útválasztáson keresztül sikeres. A célzott protokoll-, stdio- és dokumentumellenőrzések eredménye:
**24 sikeres** (akkoriban négy SDK-naplózási segédfüggvényre vonatkozó figyelmeztetéssel, amelyeket azóta eltávolítottunk):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

A teljes tesztcsomagot a fenti eredménnyel futtattuk újra. A korábbi Inspector-bizonyíték
ettől független; az Inspectort nem futtattuk újra ehhez a Python-kliensjavításhoz.

## Kifejezetten nem ellenőrzött

- **Élő PostgreSQL/pgvector/RLS:** nincs előkészített tesztadatbázis.
  `test_live_database.py` kifejezetten kihagyja `TEST_DATABASE_URL`.
  A mockok és az SQL-elemző nem számítanak az RLS bizonyítékának.
- **Foundry:** nincs élő végpont, telepítés vagy Azure-hitelesítő adat; a valódi adatbetöltés,
  a szolgáltató általi engedélyezés, a hasonlóság minősége, a késleltetés és a kvóták viselkedése nincs ellenőrizve.
- **VS Code:** nincs asztali környezetben végzett interakció vagy pontos gazdagép-builddel végzett együttműködési teszt.
- **Konténerek:** nincs Docker-build/futtatás vagy alaplemezkép-/platform-ellenőrzés.
- **Felhő:** nincs Azure-telepítés, HTTP-hitelesítési kiszolgáló/átjáróteszt,
  PostgreSQL HA-/átállás, Application Insights-nyugta vagy felhőköltség-mérés.
- **Terhelés/biztonsági mentés:** nincs éles rendszert terhelő teljesítményteszt vagy élő biztonságimentés-/visszaállítási teszt.

Ezek külső átvételi tesztek egyértelmű előfeltételekkel, nem pedig okok arra,
hogy a futtatható MCP-alkalmazás egy régebbi protokollon maradjon. A
[lecke/forrástérképe](../README.md) különválasztja a megvalósítást az irányított
üzemeltetői munkától.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->