# Strøm MCP-fremdrift over HTTP

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal HTTP-server og -klient som rapporterer fremdrift under et verktøykall.

## Dette lærer du

Motta forespørselsspesifikke fremdriftsvarsler over Streamable HTTP.
Disse varslene hører til verktøyforespørselen som utløste dem.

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
Kjør dette i en ny terminal med det samme miljøet `python client.py`.
Endepunktet er `http://127.0.0.1:8000/mcp`.
Forvent stadig høyere fremdriftsrapporter `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, etterfulgt
av de behandlede filnavnene og meldingen `hello`.

## Hva du lærer

`process_files` simulerer arbeid; den leser ikke filer fra disken.
`ctx.report_progress` sender varsler som Server-Sent Events (SSE) i
HTTP POST-svaret. En vanlig FastAPI `/stream` rute er ikke en MCP-
implementasjon og brukes ikke her. Den gamle `welcome.html` betjenes ikke av
dette eksemplet.

Serveren er tilstandsløs: hver forespørsel har med sin egen protokollkontekst. Den
binder bare til loopback (den lokale maskinen) og validerer Host- og Origin-
headere for å begrense hvilke adresser og nettleseropphav den godtar.
Klienten bruker moderne oppdagelse og metadata per forespørsel. Den sender ikke
`initialize`, bruker en sesjonsheader eller åpner en frittstående GET-strøm.
Ikke aktiver `json_response=True` når du trenger strømmet fremdrift.
Denne uautentiserte lokale leksjonen er ikke ment for distribusjon på internett; gå videre til
autorisasjonsleksjonen før du eksponerer et endepunkt for andre brukere.

Kjør [de delte Python-testene](../../../tests/python/README.md) fra
roten av repositoriet. De verifiserer reell HTTP-fremdrift, rutingsheadere, versjons-
feil og avviste Host-/Origin-verdier.

Kildemønstre: [SDK-fremdrift](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
og [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Feilsøking

Hvis klienten ikke får kontakt, må du kontrollere at serveren fortsatt kjører i
den første terminalen, og at port 8000 ikke allerede er i bruk. Hvis importene feiler,
aktiverer du miljøet der du installerte avhengighetene.

## Sjekk hva du har lært

Leser `process_files` filer fra disken? Nei. Den simulerer arbeid og rapporterer
fremdrift for de oppgitte navnene.

## Oppsummering

Klienten mottar forespørselsspesifikk fremdrift mens den lokale HTTP-serveren kjører.

## Hva nå?

Fortsett med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->