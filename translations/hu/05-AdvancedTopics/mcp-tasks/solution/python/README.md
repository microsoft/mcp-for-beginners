# Feladatok Pythonban

A lecke ezt a specifikációt követi: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Engedélyezze a `io.modelcontextprotocol/tasks` bővítményt, mentsen el egy feladatkezelőt,
indítsa újra a folyamatot, majd kérdezze le ugyanazt a kezelőt az eredményéig. Először olvassa el a
[lecke áttekintését](../../README.md) .

## Előfeltételek és beállítás

Használja a Python 3.13.17-es verzióját. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS rendszeren/Linuxon aktiválja ezzel: `source .venv/bin/activate` helyett.
Az egyetlen rögzített verzió az MCP SDK 2.3.0. Az SQLite a Python része.

## Fájlok

| Fájl | Feladat |
| --- | --- |
| `server.py` | A jelentésszerver `TasksExtension` a Tasks protokollt szolgálja ki, és SQLite-ban tárolja a feladatokat. |
| `client.py` | A Tasks adatmodelljei, `TaskClient`, `TasksClientExtension`, valamint egy stdio-bemutató, amely a feladat közben újraindul. |
| `wire_trace.py` | A szervert memóriabeli Streamable HTTP-n futtatja két bemutató ügyféllel, és rögzíti a protokollüzeneteket. |
| `fixtures/wire-trace-2026-07-28.json` | A verziókezelt protokollüzenet-nyomkövetés. |
| `test_tasks.py` | 21 teszt, mindegyik a [leckében bemutatott viselkedések egyikéhez](../../README.md#verify-the-behavior). |

## Futtatás

```powershell
python -W error client.py
```

Az ügyfél háromszor indítja el `server.py` stdio-n keresztül. Minden szerverfolyamat
ugyanazt az SQLite-fájlt használja, így a harmadik folyamat folytatni tudja a feladatot, amelyet a második
folyamat hozott létre. Az ügyfél JSON-jelentést ír ki. Hasonlítsa össze az
[elvárt kimenettel](../../README.md#run-the-lab).

Az ügyfél kilépéskor törli az állapotkönyvtárát (`.task-state`) . Ha meg szeretné tartani
`tasks.db` és `handle.json` azért, hogy megvizsgálhassa őket, futtassa a
`python -W error client.py --keep-state`.

## A protokollüzenet-nyomkövetés ellenőrzése

```powershell
python -W error wire_trace.py --check
```

Várjon egy olyan sort, amely ezzel kezdődik: `Checked 8 exchanges` és ezzel végződik:
`every request sent 2026-07-28.` Az ellenőrzés azt is megerősíti, hogy minden
`tasks/*` kérés a feladatazonosítóját a(z) `Mcp-Name` fejlécben továbbította.

A fixture az SDK saját ügyfélnevét és verzióját rögzíti. Az SDK frissítése után
generálja újra ezzel: `python -W error wire_trace.py` majd ellenőrizze a
diffet, mielőtt véglegesíti.

## Ellenőrzés

```powershell
python -W error -m unittest -v test_tasks
```

21 sikeres teszt várható. A legtöbb egy memóriabeli Streamable HTTP-kiszolgálón fut
hamis órával, így nincs várakozás, és egyetlen porton sem figyel. Az
újraindítási teszt bezár egy szervert és egy ügyfelet, majd új szervert és ügyfelet indít
ugyanazon az SQLite-fájlon. A dokumentált ügyfél tesztje `client.py` alfolyamatként fut
.

Ugyanezeket a teszteket a pytesttel is futtathatja:

```powershell
python -m pytest -q -p no:cacheprovider
```

A következő eredmény várható: `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->