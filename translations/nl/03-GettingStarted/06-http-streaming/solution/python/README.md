# Stream MCP-voortgang via HTTP

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Start een lokale HTTP-server en -client die voortgang rapporteren tijdens een toolaanroep.

## Wat je leert

Ontvang verzoekgebonden voortgangsmeldingen via Streamable HTTP.
Deze meldingen horen bij het toolverzoek dat ze heeft geactiveerd.

## Vereisten

Gebruik CPython **3.13.17** en **mcp==2.3.0**.

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Activeer op macOS of Linux met `source .venv/bin/activate`.
Voer in een tweede terminal met dezelfde omgeving uit `python client.py`.
Het eindpunt is `http://127.0.0.1:8000/mcp`.
Verwacht oplopende voortgangsrapportages `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, gevolgd
door de verwerkte bestandsnamen en het bericht `hello`.

## Wat je leert

`process_files` simuleert werk; het leest geen bestanden van schijf.
`ctx.report_progress` verstuurt meldingen als Server-Sent Events (SSE) in de
HTTP POST-respons. Een gewone FastAPI `/stream` route is geen MCP-
implementatie en wordt hier niet gebruikt. De oude `welcome.html` wordt niet aangeboden door
dit voorbeeld.

De server is stateless: elk verzoek bevat zijn eigen protocolcontext. Hij
bindt alleen aan loopback (de lokale machine) en valideert Host- en Origin-
headers om te beperken welke adressen en browseroorsprongen worden geaccepteerd.
De client gebruikt moderne ontdekking en metadata per verzoek. Hij verzendt geen
`initialize`, gebruikt geen sessiekoptekst en opent geen zelfstandige GET-stream.
Schakel `json_response=True` niet in wanneer je gestreamde voortgang nodig hebt.
Deze lokale les zonder authenticatie is geen internetimplementatie; ga verder naar
de les over autorisatie voordat je een eindpunt beschikbaar maakt voor andere gebruikers.

Voer de [gedeelde Python-tests](../../../tests/python/README.md) uit vanuit de
hoofdmap van de repository. Ze controleren echte HTTP-voortgang, routeringsheaders, versie-
fouten en afgewezen Host- en/Origin-waarden.

Bronpatronen: [SDK-voortgang](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
en [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Problemen oplossen

Als de client geen verbinding kan maken, controleer dan of de server nog actief is in de
eerste terminal en of poort 8000 niet al in gebruik is. Als imports mislukken,
activeer dan de omgeving waarin je de vereisten hebt geïnstalleerd.

## Test je begrip

Leest `process_files` bestanden van schijf? Nee. Het simuleert werk en rapporteert
voortgang voor de opgegeven namen.

## Samenvatting

De client ontvangt verzoekgebonden voortgang terwijl de lokale HTTP-server actief is.

## Wat nu

Ga verder met [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->