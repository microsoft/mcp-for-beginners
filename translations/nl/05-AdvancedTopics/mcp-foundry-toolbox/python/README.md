# Python-voorbeeld: gehoste agent met Foundry Toolbox

**Optioneel – cloud vereist.** Dit voorbeeld maakt deel uit van
[les 5.18](../README.md), die buiten het gratis beginnerstraject valt.

> [!WARNING]
> **Azure vereist (betaalde resources).** Je hebt een Azure-abonnement, een
> Microsoft Foundry-project met een toolbox en een geïmplementeerd model nodig. Deze
> resources kunnen geld kosten zolang ze bestaan. Volg
> [Opruimen](#clean-up) wanneer je klaar bent.

<!-- Separate callouts. -->

> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Voorbehoud bij het gehoste eindpunt:** Deze doelstelling geldt voor de lokale code
en tooling van deze cursus, niet voor het gehoste Foundry Toolbox-eindpunt. Dit voorbeeld
bevestigt niet welke MCP-revisie dat eindpunt gebruikt. Lees het voorbehoud in
[les 5.18](../README.md) voordat je op enig `2026-07-28` gedrag vertrouwt, en
volg de voortgang in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Wat staat hier

| Bestand | Doel |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Gehoste agent op `http://localhost:8088`. Haalt zijn tools op uit een toolbox met `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Stuurt een vraag naar de agent en vraagt je om toestemming voordat een tool wordt uitgevoerd waarvoor goedkeuring nodig is. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | De goedkeuringscontrole: alleen de standaardbibliotheek, dus eenvoudig te testen. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offlinetests van de goedkeuringscontrole. Azure is niet nodig. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Sjabloon voor je instellingen. Kopieer het naar `.env`; commit het nooit `.env`. |

## Vereisten

- Python 3.13 of hoger.
- Een Azure-abonnement, een Foundry-project, een geïmplementeerd chatmodel en een
  toolbox. Markeer voor de goedkeuringsdemo één tool van de toolbox als
  `require_approval=always`. Zie
  [Het toolbox-eindpunt ophalen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- De [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  aangemeld met `az login`, met toegang tot het project.

## Installatie

Voer deze opdrachten uit vanuit deze `python` map:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Bewerk `.env` en stel in:

- `FOUNDRY_PROJECT_ENDPOINT`: het eindpunt van je project,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: de naam van je modelimplementatie.
- `TOOLBOX_NAME`: de naam van je toolbox. De agent gebruikt de standaard
  versie.
- Optioneel `TOOLBOX_ENDPOINT`: stel dit in op een versiegebonden eindpunt
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) om één
  versie vast te leggen. Dit heeft voorrang op `TOOLBOX_NAME`.

## De offlinetests uitvoeren

Deze tests controleren de goedkeuringsregels zonder Azure:

```bash
python -m pytest -q
```

## De agent en de aanroeper uitvoeren

1. Start de gehoste agent in één terminal:

   ```bash
   python main.py
   ```

2. Open in een tweede terminal (met dezelfde virtuele omgeving actief), stel een
   vraag waarop je goedkeuringshulpmiddel nodig is:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wanneer de agent een tool wil gebruiken waarvoor goedkeuring nodig is, toont de aanroeper de tool
   naam en argumenten en vraagt `Approve this MCP tool call? (y/N):`. Typ `n`
   (of druk op Enter) en bevestig dat de tool niet wordt uitgevoerd. Voer de aanroeper
   opnieuw uit en typ `y` om de tool uit te voeren.

Als je invoer naar de aanroeper pipet of deze zonder terminal uitvoert, weigert deze elk
goedkeuringsverzoek zonder het te vragen. De aanroeper verzendt nooit `"store": false`,
omdat de host opgeslagen status nodig heeft om je antwoord aan het verzoek te koppelen. Zie
[Goedkeuring is jouw verantwoordelijkheid in de code](../README.md#approval-is-your-codes-job).

## Opruimen

1. Stop de agent met Ctrl+C, verwijder `.env`, en
   deactiveer en verwijder `.venv` als je deze niet nodig hebt.
2. Verwijder de toolbox en alle andere resources die je hebt aangemaakt. Volg
   [Opruimen wanneer je klaar bent](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->