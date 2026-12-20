# Tasks i Python

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktivera `io.modelcontextprotocol/tasks` tillägget, spara ett task-handtag,
starta om och fråga efter resultatet med samma handtag. Läs
[lektionsöversikten](../../README.md) först.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktivera med `source .venv/bin/activate` i stället.
Den enda låsta versionen är MCP SDK 2.3.0. SQLite ingår i Python.

## Filer

| Fil | Vad den gör |
| --- | --- |
| `server.py` | Rapportservern. `TasksExtension` implementerar Tasks-protokollkontraktet och lagrar uppgifter i SQLite. |
| `client.py` | Tasks-modellerna, `TaskClient`, `TasksClientExtension`, och en stdio-demo som startar om mitt under en uppgift. |
| `wire_trace.py` | Kör servern via Streamable HTTP i minnet med två demoklienter och registrerar protokolltrafiken. |
| `fixtures/wire-trace-2026-07-28.json` | Den incheckade protokollspårningen. |
| `test_tasks.py` | 21 tester, ett för varje beteende i [lektionen](../../README.md#verify-the-behavior). |

## Kör

```powershell
python -W error client.py
```

Klienten startar `server.py` tre gånger via stdio. Varje serverprocess
använder samma SQLite-fil, så den tredje processen kan återuppta en uppgift som den andra
skapade. Klienten skriver ut en JSON-rapport. Jämför den med
[det förväntade resultatet](../../README.md#run-the-lab).

Klienten tar bort sin tillståndskatalog (`.task-state`) när den avslutas. Om du vill behålla
`tasks.db` och `handle.json` så att du kan granska dem kör du
`python -W error client.py --keep-state`.

## Kontrollera protokollspårningen

```powershell
python -W error wire_trace.py --check
```

Räkna med en rad som börjar med `Checked 8 exchanges` och slutar med
`every request sent 2026-07-28.` Kontrollen bekräftar också att varje
`tasks/*` begäran innehöll sitt task-ID i `Mcp-Name` headern.

Testfixturen registrerar SDK:ts eget klientnamn och sin version. När du har uppgraderat
SDK:t genererar du det på nytt med `python -W error wire_trace.py` och granskar
diffen innan du checkar in den.

## Verifiera

```powershell
python -W error -m unittest -v test_tasks
```

Räkna med 21 godkända tester. De flesta körs mot en Streamable HTTP-server i minnet
med en fejkad klocka, så inget väntar och ingen port öppnas. Testet av
omstart stänger en server och klient och startar sedan en ny server och klient
med samma SQLite-fil. Testet av den dokumenterade klienten kör `client.py` som en
underprocess.

Du kan också köra samma tester med pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Räkna med `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->