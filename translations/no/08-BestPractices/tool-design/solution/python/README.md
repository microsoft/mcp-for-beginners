# Verktøyutforming i Python

> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bygg en ordrebehandling med verktøy som en modell kan velge mellom, og som en klient kan
kontrollere før den stoler på dem. Les [leksjonsoversikten](../../README.md) først.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverer du med `source .venv/bin/activate` i stedet.
`requirements.txt` låser MCP SDK 2.3.0, samt Pydantic og `jsonschema`
versjonene den løser avhengigheter til, slik at genererte skjemaer og hashene i
`tool_pins.json` forblir stabile.

## Kjør

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demoen kobler til `server.py` og `untrusted_server.py` i prosessen og skriver ut
en JSON-rapport. Sammenlign den med [forventet utdata](../../README.md#run-the-lab).
Kontrollen av versjonslåsen skriver ut `All 4 tool definitions match their pins.` og avsluttes med
statuskode 0. Den avsluttes med statuskode 1 hvis en verktøydefinisjon eller verktøyrekkefølgen er endret.

For å kjøre ordrebehandlingen over stdio, for eksempel med MCP Inspector, bruk:

```powershell
python server.py
```

Hvis du med vilje endrer navnet, tittelen, beskrivelsen, skjemaene eller merknadene til et verktøy,
gjennomgå den nye definisjonen, og kjør `python pin_tools.py` for å skrive om
`tool_pins.json`.

## Verifiser

```powershell
python -W error -m unittest -v test_tool_design
```

Forvent 37 tester som består. De fleste kobler seg direkte til en server i prosessen. Én
starter `server.py` to ganger som en stdio-underprosess for å kontrollere at verktøylisten er
den samme etter en omstart. Nettverkstesten blokkerer DNS-oppslag, sockettilkoblinger som ikke går via loopback,
og URL-hentinger mens den kontrollerer eksterne `$ref` verdier.

Hvis du har `pytest` installert, kjører den den samme testpakken:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->