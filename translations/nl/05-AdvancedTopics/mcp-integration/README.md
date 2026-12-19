# Integreer MCP met zakelijke AI-services

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, en
`azure-ai-ml` **1.35.2**, vastgelegd in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur 60–120 minuten**, exclusief installatie, downloads,
en cloudinrichting. Voltooi [Module 09](../../09-CaseStudy/README.md)
voordat je terugkeert naar deze les. Volg voor de lokale testomgeving de
[instelling van de module](../README.md#run-and-validate).
Rolgebaseerd toegangsbeheer (RBAC) verleent machtigingen via toegewezen rollen.
Microsoft Foundry biedt services voor het bouwen van AI-toepassingen. Azure
Machine Learning (Azure ML) biedt services voor het beheren van ML-taken en -modellen.

## Leerdoelen

- Roep een geconfigureerd Azure OpenAI-/Foundry-model aan vanuit een MCP-tool.
- Verbind een Microsoft Foundry-agent via de officiële MCP-client met tools.
- Verzend een door een operator geconfigureerde Azure ML-pipeline en maak metagegevens van het model beschikbaar.
- Houd cloudreferenties en resourceselectie buiten de invoer die door het model wordt beheerd.

## Kies een voorbeeld

Deze bronbestanden gebruiken actuele SDK's. De tests gebruiken gesimuleerde providers en
officiële MCP-clients:

| Integratie | Bron | Grens |
| --- | --- | --- |
| Directe modelgeneratie | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | De MCP-tool roept een geconfigureerde Responses API-implementatie aan |
| Orkestratie van Foundry-agents | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | De host koppelt goedgekeurde functieaanroepen aan moderne MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | De lokale server stelt een beoordeelde taak en de exacte geregistreerde modelversie beschikbaar |

MCP transporteert aanvragen, schema's en resultaten. Modelinferentie, de status van agentgesprekken en ML-rekenkracht blijven services buiten het protocol.
Noch ontdekking, noch een toolannotatie verleent toestemming om ze te gebruiken.
Geen van beide verleent toestemming om deze services te gebruiken.

## Rechtstreekse model- en agentconfiguratie

Volg [generatie via de directe provider](../mcp-sampling/README.md) voor het
OpenAI-compatibele eindpunt en de [Foundry-integratie](../mcp-foundry-agent-integration/README.md)
voor het projecteindpunt. Gebruik de werkelijke implementatienaam van je resource,
niet een modelnaam uit een zelfstudie. Eindpunttypen zijn niet onderling uitwisselbaar.

`DefaultAzureCredential` gebruikt je geautoriseerde ontwikkelidentiteit of de beheerde identiteit van een
implementatie. Ken alleen de rollen toe die elke service nodig heeft.
Het bearer-token van de modelservice is geen MCP-toegangstoken; geef het niet
door aan een andere resource.

## Azure ML-configuratie

Het ML-voorbeeld accepteert geen willekeurige subscription, model, bestandssysteempad
of uitvoerbare taak in de toolargumenten. De operator stelt het volgende in:

| Variabele | Waarde |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscription met de werkruimte |
| `AZURE_RESOURCE_GROUP` | Resourcegroep van de werkruimte |
| `AZURE_ML_WORKSPACE` | Bestaande werkruimte |
| `AZURE_ML_JOB_FILE` | Absoluut pad naar de beoordeelde taak-/pipeline-YAML |
| `AZURE_ML_MODEL_NAME` | Naam van het bestaande geregistreerde model |
| `AZURE_ML_MODEL_VERSION` | Exacte versie van het geregistreerde model |

Van `05-AdvancedTopics`, met de vastgepinde vereisten geïnstalleerd en een
geautoriseerde identiteit:

```powershell
python samples\ml_server.py
```

Configureer je MCP-host om die stdio-opdracht te starten. `model_metadata` leest
de identiteit en versie van het geconfigureerde model. `submit_pipeline` roept
`MLClient.jobs.create_or_update` aan met de taak die is geladen door `load_job`; de tool
geeft de naam, ID en status van de indiening terug, zonder te beweren dat de taak is voltooid.
De beoordeelde YAML moet verwijzen naar geautoriseerde rekenkracht, omgevingen en invoer.

**Het indienen van een pipeline heeft neveneffecten en kan kosten met zich meebrengen.** Vereis goedkeuring door de host
en Azure RBAC voordat de uitvoering plaatsvindt. De destructieve/niet-idempotente
annotaties zijn aanwijzingen, geen handhavingsmechanisme. Stel dit lokale
proces niet beschikbaar als een externe service zonder authenticatie en probeer een
onzekere indiening niet automatisch opnieuw. Het implementeren van een nieuw online modeleindpunt is nadrukkelijk
een taak voor een operator, geen neveneffect dat verborgen zit in modelontdekking.

## Validatie en oefening

```powershell
python -m pytest tests\test_providers.py -q
```

De tests gebruiken actuele SDK-modeltypen en mocks voor betaalde/cloudbewerkingen.
Ze testen geen live Foundry-generatie, agentaanmaak, Azure ML-indiening,
modeltoegang of implementatie. Test deze met referenties en ingerichte
resources; mockgedrag bewijst niet dat live machtigingen of modellen
beschikbaar zijn.

Kies één integratie en breng de grenzen voor identiteit, toestemming, gegevensbewaring en
kosten in kaart. Test een providerfout en een geweigerde bewerking voordat je
de live oefening uitvoert. Bewaar geretourneerde taak-ID's zodat een operator het werk kan inspecteren of
annuleren zonder het opnieuw in te dienen.

## Controleren en samenvatten

Als `submit_pipeline` een taak-ID retourneert, is de training dan voltooid? Nee. De ID
bevestigt de indiening, niet de voltooiing; controleer de taakstatus afzonderlijk. De
host moet het neveneffect goedkeuren en cloudreferenties blijven gescheiden van
MCP-autorisatie.

## Referenties

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Functieaanroepen in Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Ondersteuning voor Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Hierna

**Vorige:** [Casestudy van Module 09](../../09-CaseStudy/README.md) ·
**Volgende:** [multimodale inhoud](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->