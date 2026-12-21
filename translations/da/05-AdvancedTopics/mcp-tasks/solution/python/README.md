# Opgaver i Python

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktivér `io.modelcontextprotocol/tasks` -udvidelsen, gem et opgavehåndtag,
genstart, og afvent resultatet med det samme håndtag. Læs
[lektionsoversigten](../../README.md) først.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux skal du aktivere med `source .venv/bin/activate` i stedet.
Den eneste fastlåste afhængighed er MCP SDK 2.3.0. SQLite følger med Python.

## Filer

| Fil | Hvad den gør |
| --- | --- |
| `server.py` | Rapportserveren. `TasksExtension` implementerer Tasks-wirekontrakten og gemmer opgaver i SQLite. |
| `client.py` | Tasks-modellerne, `TaskClient`, `TasksClientExtension`, og en stdio-demo, der genstarter midt i en opgave. |
| `wire_trace.py` | Kører serveren over Streamable HTTP i hukommelsen med to demoklienter og registrerer wiretrafikken. |
| `fixtures/wire-trace-2026-07-28.json` | Det versionsstyrede wire-spor. |
| `test_tasks.py` | 21 tests, én for hver adfærd i [lektionen](../../README.md#verify-the-behavior). |

## Kør

```powershell
python -W error client.py
```

Klienten starter `server.py` tre gange via stdio. Hver serverproces
bruger den samme SQLite-fil, så den tredje proces kan genoptage en opgave, som den anden
oprettede. Klienten udskriver en JSON-rapport. Sammenlign den med det
[forventede output](../../README.md#run-the-lab).

Klienten sletter sin tilstandsmappe (`.task-state`) når den afsluttes. Hvis du vil beholde
`tasks.db` og `handle.json` så du kan undersøge dem, skal du køre
`python -W error client.py --keep-state`.

## Kontrollér wire-sporet

```powershell
python -W error wire_trace.py --check
```

Forvent en linje, der begynder med `Checked 8 exchanges` og slutter med
`every request sent 2026-07-28.` Kontrollen bekræfter også, at hver
`tasks/*` anmodning medførte sit opgave-id i `Mcp-Name` headeren.

Testfixturet registrerer SDK'ets eget klientnavn og versionsnummer. Når du har opgraderet
SDK'et, skal du regenerere det med `python -W error wire_trace.py` og gennemgå
diffen, før du committer den.

## Verificér

```powershell
python -W error -m unittest -v test_tasks
```

Forvent 21 beståede tests. De fleste køres mod en Streamable HTTP-server i hukommelsen
med et simuleret ur, så der ikke er ventetid, og intet lytter på en port.
Genstartstesten lukker én server og klient og åbner derefter en ny server og klient
med den samme SQLite-fil. Testen af den dokumenterede klient kører `client.py` som en
underproces.

Du kan også køre de samme tests med pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Forvent `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->