# Python-stdio-server på lavt niveau

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Udforsk en server, der håndterer MCP-værktøjsanmodninger via standardinput og -output.
Værten starter serveren som en underproces og udveksler JSON-RPC-meddelelser
(strukturerede anmodninger og svar) via disse strømme.

## Det lærer du

Brug lavniveauhåndteringer til at vise værktøjer og validere kald.

## Forudsætninger

Brug CPython **3.13.17** og **mcp==2.3.0**.

## Konfigurer og kør

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux skal du aktivere med `source .venv/bin/activate`.
Serveren venter på stdin. Tilslut en moderne MCP-vært ved hjælp af dette miljøs
Python-eksekverbare fil og den absolutte sti til `server.py`.
Hold diagnostisk output på stderr: stdout indeholder kun JSON-RPC.
Serveren logger de angivne navne og tal på stderr. Brug ikke-følsomme
eksempelværdier, og gennemgå loggene, før du deler dem.

## Det lærer du

Lavniveau- `Server` modtager `on_list_tools` og `on_call_tool` håndteringer,
ikke forældede dekoratorer. Den viser `add`, `multiply`, `get_greeting`, og
`get_server_info`. `MCPServer`, skal lavniveauhåndteringen validere
argumenterne; dette eksempel validerer hvert kald i forhold til det annoncerede JSON Schema.
Skemaet beskriver de forventede argumentnavne og -typer.
Ugyldige argumenter og ukendte værktøjer giver eksplicitte fejlresultater.
Hvis du for eksempel kalder `add` med `{"a": 5, "b": 3}` returneres teksten `8`.

Kør de [fælles Python-tests](../../../tests/python/README.md) fra
roden af repository'et. De finder den faktiske underproces, kalder hvert værktøj og
kontrollerer moderne resultatmetadata og fejl for ikke-understøttede versioner.

Kildemønster: [den officielle vejledning til lavniveau-servere](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Afprøv serveren

Når du har installeret de fælles testkrav, skal du køre dette fra
roden af repository'et i det samme Python-miljø:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

De valgte tests burde bestå. De starter deres egen underproces for serveren, så
stop serveren i den første terminal, når du er færdig.

## Fejlfinding

Hvis import fejler, skal du aktivere det miljø, der indeholder eksemplet og de fælles
testkrav. Hvis registreringen får timeout på Windows, kan du prøve at angive
`PYTHONUNBUFFERED=1` i testterminalen, før du kører kommandoen igen.
Angiv den i PowerShell med `$env:PYTHONUNBUFFERED = "1"`.

## Kontrollér din forståelse

Hvad skal denne lavniveauhåndtering gøre med værktøjsargumenter? Validere dem i forhold til
det annoncerede skema, før værktøjet køres.

## Opsummering

Serveren validerer værktøjsinput og udveksler MCP-meddelelser via stdio.

## Næste trin

Fortsæt med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->