# Eszköztervezés Pythonban

> Ez a lecke a következőt veszi alapul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Építs egy rendeléskezelőt, amelynek eszközei közül a modell választhat, a kliens pedig
ellenőrizheti őket, mielőtt megbízna bennük. Először olvasd el a [lecke áttekintését](../../README.md) először.

## Előfeltételek és beállítás

Használd a Python 3.13.17-et. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en/Linuxon, aktiváld a következővel: `source .venv/bin/activate` helyette.
`requirements.txt` rögzíti az MCP SDK 2.3.0-s verzióját, valamint a Pydantic és a `jsonschema`
az általa feloldott verziókat is, így a generált sémák és a hash-ek a
`tool_pins.json` fájlban változatlanok maradnak.

## Futtatás

```powershell
python -W error demo.py
python pin_tools.py --check
```

A demó csatlakozik a `server.py` és a `untrusted_server.py` folyamaton belül, majd kiír
egy JSON-jelentést. Hasonlítsd össze a [várt kimenettel](../../README.md#run-the-lab).
A verziórögzítés ellenőrzése ezt írja ki: `All 4 tool definitions match their pins.` és a következő kilépési kóddal fejeződik be:
0. 1-es kóddal lép ki, ha valamelyik eszközdefiníció vagy az eszközök sorrendje megváltozott.

A rendeléskezelő stdio-n keresztüli futtatásához, például az MCP Inspectorral, használd a következőt:

```powershell
python server.py
```

Ha szándékosan módosítod egy eszköz nevét, címét, leírását, sémáit vagy annotációit,
nézd át az új definíciót, majd futtasd a `python pin_tools.py` az átíráshoz
`tool_pins.json`.

## Ellenőrzés

```powershell
python -W error -m unittest -v test_tool_design
```

37 sikeres tesztre számíts. A legtöbb közvetlenül egy folyamaton belüli szerverhez csatlakozik. Az egyik teszt
elindítja a `server.py` kétszer stdio-alfolyamatként, hogy ellenőrizze, az eszközlista
újraindítás után is változatlan-e. A hálózati teszt blokkolja a DNS-lekérdezéseket és a nem loopback címre irányuló
socketkapcsolatokat, valamint az URL-lekéréseket, miközben ellenőrzi a távoli `$ref` értékeket.

Ha telepítve van a `pytest` ugyanazt a tesztcsomagot futtatja:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->