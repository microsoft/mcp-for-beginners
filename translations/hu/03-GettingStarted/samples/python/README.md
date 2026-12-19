# Python-számológép MCP-minta

Ez a lecke az alábbiakhoz készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használj CPythont **3.13.17** és **mcp==2.3.0**.

Ez az opcionális minta kiegészíti [az első szerveredről szóló leckét](../../01-first-server/README.md).
Négy aritmetikai eszközt tesz elérhetővé egy helyi stdio-kapcsolaton keresztül; nincs
szükség AI-szolgáltatásra vagy API-kulcsra.

## Amit megtanulsz

Futtass egy helyi számológépet, és figyeld meg, hogyan jelzi az érvénytelen osztást.

## Előfeltételek

Tekintsd át a fenti, első szerverről szóló leckét, és használd a CPython 3.13.17-et az MCP
Python SDK-val.

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS vagy Linux alatt aktiváld a környezetet ezzel: `source .venv/bin/activate`.
A szerver JSON-RPC-kérésekre vár a szabványos bemeneten. Állíts be egy korszerű MCP-gazdagépet
ennek a környezetnek a Python-végrehajtható fájljával és a szkript abszolút elérési útjával.
Normális, ha a folyamat egy kliensre vár, nem pedig weboldalt jelenít meg.
A leállításához nyomd meg a Ctrl+C billentyűkombinációt.

## Amit megtanulsz és ellenőrzöl

Az SDK sémákat generál a következőkhöz: `add`, `subtract`, `multiply`, valamint `divide`.
Mindegyik séma leírja az eszköz által elvárt bemeneteket. A stdio azt jelenti, hogy a kliens és a
szerver szabványos bemeneten és kimeneten keresztül kommunikál.
A nullával való osztás eredménye `isError: true`; ez nem sikeres eredménynek látszó szöveg.
A minta az SDK saját felderítési és metaadat-funkcióit használja, nem egyéni adatfolyam-
burkolókat, amelyek verziókat illesztenek be vagy átírják a hibaválaszokat.

A repository gyökeréből:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Tekintsd meg a [közös tesztmátrixot](../../tests/python/README.md) a protokollszintű tesztlefedettségért
és a korlátozásokért. `test_calculator.py` önállóan is futtatható a pytest használatával.

## Hibaelhárítás

Ha a Python nem tudja importálni a `mcp`kódot, aktiváld a virtuális környezetet, és telepítsd
`requirements.txt` a csomagot ebből a mintakönyvtárból. Ha hiányzik a `pytest` modul, telepítsd
a fent ismertetett tesztkövetelményeket. A gazdagépnek stdio-alfolyamatként kell elindítania a szervert,
nem pedig HTTP-porthoz kell kapcsolódnia.

Forrásminta: [a hivatalos SDK-eszközök](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Ellenőrizd a tudásodat

Mi történik, ha az osztó nulla? Az eszköz hibaeredményt ad vissza.

## Összefoglalás

A helyi szerver négy aritmetikai eszközt tesz elérhetővé, és elutasítja a nullával való osztást.

## Mi következik?

Folytasd ezzel: [az első klienseddel](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->