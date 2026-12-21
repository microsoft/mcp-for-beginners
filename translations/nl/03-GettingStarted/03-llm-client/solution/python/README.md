# Een model verbinden met MCP-tools

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verbind een model via een Python-client met een lokale MCP-rekenmachine.

## Wat je leert

Laat het model een tool selecteren en het resultaat ervan retourneren voor een definitief antwoord.

## Vereisten

Gebruik CPython **3.13.17**, **mcp==2.3.0**, en **openai==3.44.0**.
Je hebt een OpenAI-compatibele provider en een geconfigureerd model nodig.
Bekijk het [Python-clientvoorbeeld](../../../02-client/solution/python/README.md)
voor ontdekking en stdio (standaardinvoer en -uitvoer).

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Gebruik op macOS of Linux `source .venv/bin/activate` en
`[ -e .env ] || cp .env.example .env`bestand. De kopieerstap behoudt een bestaand
`.env` -bestand.
Vul in `OPENAI_BASE_URL`, `OPENAI_API_KEY`en `OPENAI_MODEL` in `.env`.
Gebruik een OpenAI-compatibel eindpunt, zoals dat van je Azure OpenAI-resource
`https://<resource>.openai.azure.com/openai/v1/`, en de naam van je geïmplementeerde model.
Commit nooit `.env` of stuur de providerreferentie naar de MCP-server.
Houd het bestand privé; providerverzoeken kunnen kosten met zich meebrengen.
De provider ontvangt de prompt, toolbeschrijvingen en toolresultaten. Gebruik
niet-gevoelige voorbeelden en bekijk het beleid voor gegevensverwerking van je provider.

```powershell
python client.py
```

Bekijk de voorgestelde toolnaam en argumenten en voer vervolgens `y` in om de
aanroep goed te keuren. Bij weigering of niet-interactieve invoer wordt fail-closed gehandeld, zonder de
tool aan te roepen. De client toont het definitieve antwoord van het model op `Add 2 to 20`. Het juiste
rekenkundige resultaat is `22`, maar de formulering en het gedrag van het model kunnen variëren.

De client start `server.py` via stdio en ontdekt expliciet de moderne
server, biedt de toolschema's aan het model aan, vraagt toestemming voordat de geselecteerde MCP-
tool wordt uitgevoerd en retourneert het toolresultaat aan de provider voor een definitief antwoord.
Onbekende toolnamen en ongeldige JSON-argumenten leiden expliciet tot fouten.

## Problemen oplossen

Als een vereiste `OPENAI_` variabele ontbreekt, controleer dan of `.env` zich in deze
map bevindt en het eindpunt, de API-sleutel en de naam van het geïmplementeerde model bevat. Als
de provider een verzoek afwijst, controleer dan deze waarden en de
beschikbaarheid van de implementatie zonder je sleutel te delen.

## Wat je leert en controleert

Het model selecteert de tool; de MCP-client voert deze uit. Een toolschema beschrijft
de invoerparameters. Door de oorspronkelijke toolaanroep van de assistent en de
`tool_call_id` (de identificatie die een resultaat aan de aanroep koppelt) in de conversatie met de provider
kan het model het resultaat gebruiken in plaats van te gokken.

Voer de [gedeelde Python-tests](../../../tests/python/README.md) uit vanuit de
hoofdmap van de repository. De offline providermock voert verzoeken uit `add(2, 20)` via een
echte SDK-client en controleert of `22` naar de provider wordt teruggestuurd.
Voor live uitvoering in de cloud zijn providerreferenties en een geïmplementeerd model vereist.

Bronpatroon: [officiële SDK-client](https://py.sdk.modelcontextprotocol.io/client/).

## Controleer je begrip

Wie voert de tool uit die het model selecteert? De MCP-client roept de MCP-server aan,
en stuurt het resultaat vervolgens terug naar het model.

## Samenvatting

De client voert de door het model geselecteerde tool uit en stuurt het resultaat terug naar het model.

## Volgende stap

Ga verder met [een server gebruiken in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->