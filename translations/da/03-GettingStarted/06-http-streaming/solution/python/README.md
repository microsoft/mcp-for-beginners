# Stream MCP-fremdrift over HTTP

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal HTTP-server og -klient, der rapporterer fremdrift under et værktøjskald.

## Det lærer du

Modtag anmodningsafgrænsede meddelelser om fremdrift over Streamable HTTP.
Disse meddelelser hører til den værktøjsanmodning, der udløste dem.

## Forudsætninger

Brug CPython **3.13.17** og **mcp==2.3.0**.

## Opsætning og kørsel

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

På macOS eller Linux aktiveres miljøet med `source .venv/bin/activate`.
Kør i en anden terminal med det samme miljø `python client.py`.
Endpointet er `http://127.0.0.1:8000/mcp`.
Forvent stigende fremdriftsrapporter `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, efterfulgt
af de behandlede filnavne og meddelelsen `hello`.

## Det lærer du

`process_files` simulerer arbejde; den læser ikke filer fra disken.
`ctx.report_progress` sender meddelelser som Server-Sent Events (SSE) i
HTTP POST-svaret. En almindelig FastAPI `/stream` rute er ikke en MCP-implementering
og bruges ikke her. Den gamle `welcome.html` serveres ikke af
dette eksempel.

Serveren er tilstandsløs: Hver anmodning indeholder sin egen protokol-kontekst. Den
binder kun til loopback (den lokale maskine) og validerer Host- og Origin-
headere for at begrænse, hvilke adresser og browseroprindelser den accepterer.
Klienten bruger moderne discovery og metadata pr. anmodning. Den sender ikke
`initialize`, bruger en sessionsheader eller åbner en selvstændig GET-strøm.
Aktivér ikke `json_response=True` når du har brug for strømmet fremdrift.
Denne uautentificerede lokale lektion er ikke en internetinstallation; fortsæt til
lektionen om autorisation, før du gør et endpoint tilgængeligt for andre brugere.

Kør de [fælles Python-tests](../../../tests/python/README.md) fra
repository-roden. De kontrollerer reel HTTP-fremdrift, routingheadere, versions-
fejl samt afviste Host-/og Origin-værdier.

Kildemønstre: [SDK-fremdrift](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
og [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at serveren stadig kører i den
første terminal, og at port 8000 ikke allerede er i brug. Hvis import fejler, skal du
aktivere det miljø, hvor du installerede afhængighederne.

## Tjek din forståelse

Læser `process_files` filer fra disken? Nej. Den simulerer arbejde og rapporterer
fremdrift for de angivne navne.

## Opsummering

Klienten modtager anmodningsafgrænset fremdrift, mens den lokale HTTP-server kører.

## Hvad er det næste?

Fortsæt med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->