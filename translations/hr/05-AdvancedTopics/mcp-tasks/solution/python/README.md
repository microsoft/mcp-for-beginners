# Zadaci u Pythonu

Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uključite `io.modelcontextprotocol/tasks` proširenje, spremite identifikator zadatka,
ponovno pokrenite poslužitelj i provjeravajte stanje istog identifikatora dok ne dobijete rezultat. Najprije pročitajte
[pregled lekcije](../../README.md) najprije.

## Preduvjeti i postavljanje

Koristite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u//Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
Jedina fiksirana ovisnost je MCP SDK 2.3.0. SQLite dolazi uz Python.

## Datoteke

| Datoteka | Namjena |
| --- | --- |
| `server.py` | Poslužitelj izvješća. `TasksExtension` implementira žični ugovor za Tasks i pohranjuje zadatke u SQLite. |
| `client.py` | Modeli Tasks, `TaskClient`, `TasksClientExtension`i demo za stdio koji se ponovno pokreće usred zadatka. |
| `wire_trace.py` | Pokreće poslužitelj putem Streamable HTTP-a u memoriji s dva demo klijenta i bilježi žični promet. |
| `fixtures/wire-trace-2026-07-28.json` | Zapis žičnog prometa predan u repozitorij. |
| `test_tasks.py` | 21 test, po jedan za svako ponašanje u [lekciji](../../README.md#verify-the-behavior). |

## Pokretanje

```powershell
python -W error client.py
```

Klijent pokreće `server.py` tri puta putem stdio. Svaki proces poslužitelja
koristi istu SQLite datoteku, pa treći proces može nastaviti zadatak koji je drugi
stvorio. Klijent ispisuje JSON izvješće. Usporedite ga s
[očekivanim izlazom](../../README.md#run-the-lab).

Klijent briše svoj direktorij stanja (`.task-state`) pri izlasku. Da biste sačuvali
`tasks.db` i `handle.json` kako biste ih mogli pregledati, pokrenite
`python -W error client.py --keep-state`.

## Provjera žičnog traga

```powershell
python -W error wire_trace.py --check
```

Očekujte redak koji počinje s `Checked 8 exchanges` i završava s
`every request sent 2026-07-28.` Provjera također potvrđuje da je svaki
`tasks/*` zahtjev nosio svoj ID zadatka u `Mcp-Name` zaglavlju.

Fixture bilježi vlastiti naziv i verziju klijenta SDK-a. Nakon nadogradnje
SDK-a, ponovno ga generirajte pomoću `python -W error wire_trace.py` i pregledajte
razliku prije nego što je predate u repozitorij.

## Provjera

```powershell
python -W error -m unittest -v test_tasks
```

Očekujte 21 uspješan test. Većina se izvodi uz poslužitelj Streamable HTTP u memoriji
s lažnim satom, pa se ništa ne čeka i ništa ne osluškuje na priključku. Test
ponovnog pokretanja zatvara jedan poslužitelj i klijent, a zatim pokreće novi poslužitelj i klijent
na istoj SQLite datoteci. Test dokumentiranog klijenta pokreće `client.py` kao
podproces.

Iste testove možete pokrenuti i pomoću pytesta:

```powershell
python -m pytest -q -p no:cacheprovider
```

Očekujte `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->