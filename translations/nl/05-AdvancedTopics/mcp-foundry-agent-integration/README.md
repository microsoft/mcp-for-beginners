# Verbind Microsoft Foundry-agents met de huidige MCP

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, en `openai` **3.44.0**, vastgelegd in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur 60–120 minuten**, exclusief installatie, downloads,
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md)
en de [Stage 3 Entra-les](../mcp-security-entra/README.md). De offline
tests vereisen geen Foundry-project; de live bridge wel.
Toegangsbeheer op basis van rollen (RBAC) verleent machtigingen via toegewezen rollen.

## Leerdoelen

- Ontdek een echte MCP-server en maak de tools ervan beschikbaar voor een Foundry-agent.
- Configureer een projectendpoint en een bestaande modelimplementatie.
- Leid agentfunctieaanroepen door via een officiële, op een versie vastgezette MCP-client.
- Vereis goedkeuring, behoud brongegevens en maak toolfouten zichtbaar.
- Ruim gesprekken en agentversies op die door de toepassing zijn aangemaakt.

## Waarom een bridge aan de hostzijde gebruiken

Dit voorbeeld gebruikt **Foundry-functietools plus de officiële MCP-client**
om tools te orkestreren, goedkeuring te vragen en reacties af te handelen. Het
gaat er niet van uit dat een gehoste native-MCP-connector de doelrevisie ondersteunt.

De [bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) maakt een `PromptAgentDefinition` met
`FunctionTool` schema's die zijn ontdekt op de MCP-server. De lokale host voert
goedgekeurde functieaanroepen uit met `Client(..., mode="2026-07-28")`, en stuurt vervolgens
`function_call_output` items terug via de Foundry Responses API. De
toestemmingslijst bevat alleen de `route_query` tool die alleen-lezen is.

Microsoft Foundry is de productnaam; het Python-pakket blijft
`azure-ai-projects`. De geïnstalleerde SDK gebruikt `agents.create_version` en
`get_openai_client()`, geen threads/runs uit de oudere Persistent Agents API.
Elk Responses-verzoek bevat een `AgentReference` die is vastgezet op de aangemaakte
versie. De bridge gebruikt het preview-only agentendpoint niet en
schakelt niet stilzwijgend over op de nieuwste versie die door een ander proces is aangemaakt.

## Bridge versus Toolkit versus Toolbox

De bridge in deze les is een cursuspatroon, geen Microsoft-product: je host
biedt MCP-tools aan een Foundry-agent aan als functietools en keurt elke
aanroep goed. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
is iets anders: een beheerd MCP-endpoint in een Foundry-project. Een Toolbox-tool
met de markering `require_approval=always` blokkeert niet `tools/call`, dus agentcode
moet de gebruiker nog steeds eerst om goedkeuring vragen, zoals deze bridge doet. De compatibiliteit van Toolbox met
MCP 2026-07-28 **is niet getest**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) is de
VS Code-extensie. Vergelijk ze alle drie in
[Toolkit versus Toolbox versus bridge](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## De bridge uitvoeren

Het aanmaken van een agent en het aanroepen van een model kunnen kosten met zich meebrengen; gebruik een geautoriseerd
project met een budget.

Vanuit `05-AdvancedTopics`, installeer de vereisten met vastgezette versies, meld je aan met
`az login`, en gebruik het endpoint dat wordt weergegeven in **je** Foundry-project:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Verleen je identiteit de vereiste project- en modelmachtigingen. De beschikbaarheid van modellen,
tools en regio's verschilt; controleer dit in je project in plaats van
uit te gaan van een vaste lijst regio's of een hardgecodeerde modelnaam.

De bridge start [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) als een
lokaal stdio-subproces. Inspecteer voor elke aangevraagde tool de exacte argumenten
en het type `yes` om goed te keuren. Elke andere invoer weigert de bewerking. De agent
kan de toestemmingslijst niet uitbreiden. De lus stopt na maximaal zes responses.

Toolresultaten behouden een `source` veld voor herkomst. Een bronlabel is geen
externe bronvermelding; gebruik je in plaats daarvan webzoeken, behoud dan URL's en datums
en controleer beweringen onafhankelijk. Tooluitvoer is geen vertrouwde instructie.

## Notebooks

Gebruik het [Python-notebook](./mcp_support_python.ipynb) om dezelfde bridge uit te voeren.
Het [offline notebook](./mcp_support_local.ipynb) bevat oefeningen voor ontdekking, tools,
resources, prompts en MRTR zonder Azure-referenties.

Het lokale notebook leert je eerst de verbindings- en toolorkestratiegrens kennen
voordat je Foundry aanroept.

## Testgrenzen

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

De tests instantiëren actuele modeltypen van de Foundry-SDK, simuleren de cloudclient
en verbinden een echte moderne MCP-client met de lesserver. Ze behandelen
goedkeuring en weigering, het indienen van resultaten, afwijzing van onbekende tools en opruimen.
Het programma verwijdert alleen het gesprek en de agentversie die het heeft aangemaakt.
Fouten blijven zichtbaar, ook fouten bij het opruimen.

De offline tests testen niet het live aanmaken van Foundry-agents, het aanroepen van modellen,
facturering of Entra-autorisatie; daarvoor zijn geconfigureerde resources en
referenties nodig. De tests stellen ook geen compatibiliteit vast met native, gehoste MCP-adapters.
Vervang de bridge niet
door een gehoste MCP-tool voordat je de ontdekking, versieonderhandeling,
HTTP-routering, [verzoeken met meerdere rondreizen](../mcp-protocol-features/README.md#mrtr)
(MRTR), en het autorisatiegedrag hebt gecontroleerd. Met MRTR kan een server om invoer vragen
voordat de client een bewerking opnieuw probeert met het antwoord.

## Beveiliging van implementaties

Haal voor stdio de inloggegevens van de provider op uit de omgeving of via een beheerde
identiteit. Stuur het Foundry-token nooit als MCP-token. Een externe MCP-resource
heeft eigen, aan de doelgroep gebonden inloggegevens, metadata voor beveiligde resources en
autorisatiecontroles nodig; zie [Entra ID](../mcp-security-entra/README.md).
Gebruik geen onbeperkte aangepaste Authorization-headers of automatische goedkeuringen als
sluiproute.

## Oefening

Vervang de tool uit de toegestane testset door een van de geteste
[zoektools](../web-search-mcp/README.md). Behoud het schema en de bron-
URL's, vereis goedkeuring en voeg tests toe voor geweigerde aanroepen en fouten door snelheidslimieten.
Voer de cloudoefening alleen uit met een geautoriseerd project en budget.

## Controle en samenvatting

Wordt een toolverzoek van een model automatisch uitgevoerd? Nee. De bridge controleert
de toestemmingslijst en vraagt de gebruiker om de exacte argumenten goed te keuren. De bridge stuurt een
afzonderlijk resultaat terug naar Foundry en ruimt de resources op die het heeft aangemaakt.

## Referenties

- [Functieaanroepen in Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry-promptagents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wat nu?

**Vorige:** [realtime zoeken op internet](../mcp-realtimesearch/README.md) ·
**Volgende:** [contextengineering](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->