# Opravila v Pythonu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Omogočite `io.modelcontextprotocol/tasks` razširitev, shranite ročaj opravila,
znova zaženite in preverjajte isti ročaj, dokler ne dobite rezultata. Najprej preberite
[pregled lekcije](../../README.md) najprej.

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V macOS/Linuxu aktivirajte z `source .venv/bin/activate` namesto tega.
Edina fiksna različica je MCP SDK 2.3.0. SQLite je priložen Pythonu.

## Datoteke

| Datoteka | Kaj počne |
| --- | --- |
| `server.py` | Strežnik poročil `TasksExtension` zagotavlja pogodbo Tasks za komunikacijo in shranjuje opravila v SQLite. |
| `client.py` | Modeli Tasks, `TaskClient`, `TasksClientExtension`, in predstavitev stdio, ki se znova zažene sredi opravila. |
| `wire_trace.py` | Zažene strežnik prek Streamable HTTP v pomnilniku z dvema predstavitvenima odjemalcema in beleži komunikacijo. |
| `fixtures/wire-trace-2026-07-28.json` | Zabeležena sled komunikacije. |
| `test_tasks.py` | 21 testov, po enega za vsako vedenje v [lekciji](../../README.md#verify-the-behavior). |

## Zaženi

```powershell
python -W error client.py
```

Odjemalec zažene `server.py` trikrat prek stdio. Vsak strežniški proces
uporablja isto datoteko SQLite, zato lahko tretji proces nadaljuje opravilo, ki ga je ustvaril drugi
proces. Odjemalec izpiše poročilo JSON. Primerjajte ga s
[pričakovanim izhodom](../../README.md#run-the-lab).

Odjemalec ob izhodu izbriše svoj imenik stanja (`.task-state`) Ko se konča. Če želite ohraniti
`tasks.db` in `handle.json` za pregled, zaženite
`python -W error client.py --keep-state`.

## Preverite sled komunikacije

```powershell
python -W error wire_trace.py --check
```

Pričakujte vrstico, ki se začne z `Checked 8 exchanges` in konča z
`every request sent 2026-07-28.` Preverjanje potrdi tudi, da je vsaka
`tasks/*` zahteva vključila ID opravila v `Mcp-Name` glavi.

Datoteka z vzorcem vsebuje ime in različico odjemalca SDK-ja. Ko nadgradite
SDK, jo znova ustvarite z `python -W error wire_trace.py` in preglejte
razliko pred potrditvijo.

## Preverite

```powershell
python -W error -m unittest -v test_tasks
```

Pričakujte 21 uspešno opravljenih testov. Večina se izvaja s strežnikom Streamable HTTP v pomnilniku
in ponarejeno uro, zato ni čakanja in nič ne posluša na vratih. Test
ponovnega zagona zapre en strežnik in odjemalca, nato pa zažene nov strežnik in odjemalca
z isto datoteko SQLite. Test dokumentiranega odjemalca se izvaja `client.py` kot
podproces.

Iste teste lahko zaženete tudi s pytestom:

```powershell
python -m pytest -q -p no:cacheprovider
```

Pričakujte `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->