# Ülesanded Pythonis

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lülitage sisse `io.modelcontextprotocol/tasks` laiendus, salvestage ülesande viide,
taaskäivitage ja küsitlege sama viidet tulemuse saamiseni. Lugege kõigepealt
[õppetunni ülevaadet](../../README.md) läbi.

## Eeltingimused ja seadistamine

Kasutage Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveerige käsuga `source .venv/bin/activate` selle asemel.
Ainus fikseeritud sõltuvus on MCP SDK 2.3.0. SQLite tuleb Pythoniga kaasa.

## Failid

| Fail | Mida see teeb |
| --- | --- |
| `server.py` | Aruandeserver. `TasksExtension` teenindab Tasksi traadiprotokolli lepingut ja salvestab ülesanded SQLite’i. |
| `client.py` | Tasksi mudelid, `TaskClient`, `TasksClientExtension`ja stdio-demonstratsioon, mis taaskäivitub ülesande keskel. |
| `wire_trace.py` | Käivitab serveri mälusisese Streamable HTTP kaudu kahe näidiskliendiga ja salvestab protokollivahetuse. |
| `fixtures/wire-trace-2026-07-28.json` | Versioonihaldusse lisatud protokollijälg. |
| `test_tasks.py` | 21 testi, üks iga [õppetunni](../../README.md#verify-the-behavior). |

## Käivitamine

```powershell
python -W error client.py
```

Klient käivitab `server.py` stdio kaudu kolm korda. Iga serveriprotsess
kasutab sama SQLite-faili, nii et kolmas protsess saab jätkata ülesannet, mille teine
protsess lõi. Klient väljastab JSON-aruande. Võrrelge seda
[oodatava väljundiga](../../README.md#run-the-lab).

Klient kustutab oma olekukausta (`.task-state`) väljumisel. Säilitamaks
`tasks.db` ja `handle.json` et saaksite neid uurida, käivitage
`python -W error client.py --keep-state`.

## Protokollijälje kontrollimine

```powershell
python -W error wire_trace.py --check
```

Oodake rida, mis algab `Checked 8 exchanges` ja lõpeb
`every request sent 2026-07-28.` Kontroll kinnitab ka, et iga
`tasks/*` päring sisaldas oma ülesande ID-d `Mcp-Name` päises.

Testandmestik salvestab SDK enda kliendinime ja versiooni. Pärast SDK uuendamist
genereerige see uuesti käsuga `python -W error wire_trace.py` ja vaadake
diff enne sissekandmist üle.

## Kontrollimine

```powershell
python -W error -m unittest -v test_tasks
```

Oodake 21 edukalt läbitud testi. Enamik käivitatakse mälusisese Streamable HTTP-serveri vastu
koos võltsitud kellaga, nii et miski ei oota ega kuula pordil. Taaskäivitamise
test sulgeb ühe serveri ja kliendi ning käivitab seejärel uue serveri ja kliendi
sama SQLite-faili kasutades. Dokumenteeritud kliendi test käivitab `client.py` alamprotsessina
.

Samad testid saab käivitada ka pytestiga:

```powershell
python -m pytest -q -p no:cacheprovider
```

Oodake `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->