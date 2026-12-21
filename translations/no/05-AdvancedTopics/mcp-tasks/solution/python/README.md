# Tasks i Python

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktiver `io.modelcontextprotocol/tasks` utvidelsen, lagre et oppgavehåndtak,
start på nytt, og spør etter resultatet med det samme håndtaket. Les
[leksjonsoversikten](../../README.md) først.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktiver med `source .venv/bin/activate` i stedet.
Den eneste versjonslåsen er MCP SDK 2.3.0. SQLite følger med Python.

## Filer

| Fil | Hva den gjør |
| --- | --- |
| `server.py` | Rapportserveren. `TasksExtension` betjener Tasks-wire-protokollen og lagrer oppgaver i SQLite. |
| `client.py` | Tasks-modellene, `TaskClient`, `TasksClientExtension`og en stdio-demo som starter på nytt midt i en oppgave. |
| `wire_trace.py` | Kjører serveren over Streamable HTTP i minnet med to demoklienter og registrerer protokollen. |
| `fixtures/wire-trace-2026-07-28.json` | Den innlagte wire-sporingen. |
| `test_tasks.py` | 21 tester, én for hver atferd i [leksjonen](../../README.md#verify-the-behavior). |

## Kjør

```powershell
python -W error client.py
```

Klienten starter `server.py` tre ganger over stdio. Hver serverprosess
deler én SQLite-fil, slik at den tredje prosessen kan gjenoppta en oppgave som den andre
opprettet. Klienten skriver ut en JSON-rapport. Sammenlign den med
[det forventede resultatet](../../README.md#run-the-lab).

Klienten sletter tilstandskatalogen sin (`.task-state`) når den avsluttes. Hvis du vil beholde
`tasks.db` og `handle.json` slik at du kan undersøke dem, kjør
`python -W error client.py --keep-state`.

## Kontroller wire-sporingen

```powershell
python -W error wire_trace.py --check
```

Forvent en linje som begynner med `Checked 8 exchanges` og slutter med
`every request sent 2026-07-28.` Kontrollen bekrefter også at hver
`tasks/*` forespørsel hadde oppgave-ID-en sin i `Mcp-Name` headeren.

Testdataene registrerer SDK-ens eget klientnavn og versjon. Når du har oppgradert
SDK-en, genererer du dem på nytt med `python -W error wire_trace.py` og går gjennom
diffen før du committer den.

## Verifiser

```powershell
python -W error -m unittest -v test_tasks
```

Forvent 21 beståtte tester. De fleste kjøres mot en Streamable HTTP-server i minnet
med en falsk klokke, så ingenting venter og ingenting lytter på en port. Omstarts-
testen lukker én server og klient, og starter deretter en ny server og klient
mot den samme SQLite-filen. Testen av den dokumenterte klienten kjøres `client.py` som en
underprosess.

Du kan også kjøre de samme testene med pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Forvent `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->