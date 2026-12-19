# Uitvoerbare geavanceerde MCP-voorbeelden

Deze voorbeelden zijn gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, en
`azure-ai-ml` **1.35.2**, met de volledige vastgezette versies in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Tests gebruiken `pytest` **9.2.0**.
Verzoeken met meerdere heen-en-terug-rondes (MRTR) maken het mogelijk dat een server om invoer vraagt voordat een client
een bewerking opnieuw probeert met het antwoord.

Volg de [installatie-instructies voor de module](../README.md#run-and-validate) om aan te maken en te activeren
een virtuele omgeving. Voer vanuit `05-AdvancedTopics`, uit:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Bron | Les | Externe service |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) en [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Contextafhandeling, routering, media, voortgang, resources, prompts, MRTR | Geen; openbare synthetische testgegevens |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Stateless Streamable HTTP, Host-/en Origin-controles | Geen; alleen rekenkundige bewerkingen, lokaal en niet-geverifieerd |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Begrensde streamadapter en opruiming | Geen; SDK-wachtrijen binnen hetzelfde proces |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Directe providervervanging voor Sampling | Geconfigureerde Foundry-modelimplementatie |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Beoordeelde Azure ML-taak en tool voor geregistreerde modellen | Geconfigureerde werkruimte, taak en model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Twee tegenovergestelde agents plus een beoordelaar op basis van gedeeld MCP-bewijs | Geïnjecteerde providerclient |
| [Zoekserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Vier SerpAPI-tools | SerpAPI-sleutel voor live uitvoering |
| [Foundry-bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Goedgekeurde functieaanroepen van agents via modern MCP | Geconfigureerd Foundry-project |

Tests simuleren betaalde/cloudproviders op hun grens, nooit als
terugvaloptie voor productie. De lokale tests testen geen live Azure/Foundry, SerpAPI of
gedistribueerde brokers; daarvoor zijn ingerichte resources en inloggegevens nodig. Geen
geslaagde lokale test is een claim over cloudautorisatie of capaciteit.

De identiteitsbinding van de contextserver is de OS-gebruiker die deze start, en is alleen geschikt
voor lokale stdio. Stel deze niet beschikbaar als gedeelde HTTP-service. Gebruik het
[OAuth-voorbeeld](../mcp-oauth2-demo/README.md) en
[de beveiligingsrichtlijnen](../mcp-security/README.md) voor beveiligde externe resources.

Raadpleeg de volgende documentatie voor de onderliggende SDK-API's: de
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-functieaanroepen](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
en de [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Ga terug naar de [module-index](../README.md) om een les en de bijbehorende oefening te kiezen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->