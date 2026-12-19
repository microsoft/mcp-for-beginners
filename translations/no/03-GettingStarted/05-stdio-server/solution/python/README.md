# Lavnivå Python-stdio-server

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utforsk en server som håndterer MCP-verktøyforespørsler via standard inn- og utdata.
Verten starter serveren som en underprosess og utveksler JSON-RPC-meldinger
(strukturerte forespørsler og svar) gjennom disse strømmene.

## Dette lærer du

Bruk lavnivåbehandlere til å vise verktøy og validere kall.

## Forutsetninger

Bruk CPython **3.13.17** og **mcp==2.3.0**.

## Konfigurer og kjør

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate`.
Serveren venter på stdin. Koble til en moderne MCP-vert ved hjelp av
Python-kjørbarfilen for dette miljøet og den absolutte banen til `server.py`.
Hold diagnostikkutdata på stderr: stdout inneholder bare JSON-RPC.
Serveren logger oppgitte navn og tall til stderr. Bruk ikke-sensitive
eksempelverdier, og gjennomgå loggene før du deler dem.

## Hva du lærer

Lavnivå- `Server` mottar `on_list_tools` og `on_call_tool` behandlere,
ikke eldre dekoratorer. Den eksponerer `add`, `multiply`, `get_greeting`, og
`get_server_info`I motsetning til `MCPServer`, må lavnivåbehandleren validere
argumenter; dette eksemplet validerer hvert kall mot det annonserte JSON-skjemaet.
Skjemaet beskriver de forventede argumentnavnene og -typene.
Ugyldige argumenter og ukjente verktøy gir eksplisitte feilresultater.
Hvis du for eksempel kaller `add` med `{"a": 5, "b": 3}` returneres teksten `8`.

Kjør de [delte Python-testene](../../../tests/python/README.md) fra
rotkatalogen i repositoriet. De finner den faktiske underprosessen, kaller hvert verktøy og
kontrollerer moderne resultatmetadata og feil for versjoner som ikke støttes.

Kildemønster: [den offisielle veiledningen for lavnivåservere](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Prøv serveren

Når du har installert de delte testkravene, kjører du dette fra
rotkatalogen i det samme Python-miljøet:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

De valgte testene skal bestå. De starter sin egen serverunderprosess, så
stopp serveren i den første terminalen når du er ferdig.

## Feilsøking

Hvis importering mislykkes, aktiverer du miljøet som inneholder eksemplet og de delte
testkravene. Hvis oppdagelsen får tidsavbrudd på Windows, kan du prøve å angi
`PYTHONUNBUFFERED=1` i testterminalen før du kjører kommandoen på nytt.
I PowerShell angir du den med `$env:PYTHONUNBUFFERED = "1"`.

## Test forståelsen din

Hva må denne lavnivåbehandleren gjøre med verktøyargumenter? Validere dem mot
det annonserte skjemaet før verktøyet kjøres.

## Sammendrag

Serveren validerer verktøyinndata og utveksler MCP-meldinger over stdio.

## Neste steg

Fortsett med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->