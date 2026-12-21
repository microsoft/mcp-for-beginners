# Kørbare avancerede MCP-eksempler

Disse eksempler er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, og
`azure-ai-ml` **1.35.2**, med de komplette versionsbindinger i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testene bruger `pytest` **9.2.0**.
Forespørgsler med flere round trips (MRTR) lader en server anmode om input, før en klient
gentager en handling med svaret.

Følg [modulopsætningen](../README.md#run-and-validate) for at oprette og aktivere
et virtuelt miljø. Fra `05-AdvancedTopics`, kør:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Kilde | Lektion | Ekstern tjeneste |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) og [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Konteksthåndtering, routing, medier, status, ressourcer, prompts, MRTR | Ingen; offentlige syntetiske fixtures |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Tilstandsløs Streamable HTTP, Host/Origin-kontroller | Ingen; kun aritmetik, lokal og uden autentificering |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Begrænset streamadapter og oprydning | Ingen; SDK-køer i samme proces |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direkte udskiftning af udbyder til Sampling | Konfigureret Foundry-modelimplementering |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Gennemgået Azure ML-job og værktøj til registrerede modeller | Konfigureret arbejdsområde, job og model |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | To modstående agenter plus en dommer, der bruger fælles MCP-evidens | Injiceret provid erklient |
| [Søgeserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Fire SerpAPI-værktøjer | SerpAPI-nøgle til livekørsel |
| [Foundry-bro](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Godkendte agentfunktionskald via moderne MCP | Konfigureret Foundry-projekt |

Testene mocker betalte/cloududbydere ved deres grænseflade, aldrig som en produktions-
fallback. De lokale tests afprøver ikke live Azure/Foundry, SerpAPI eller
distribuerede brokers; de kræver klargjorte ressourcer og legitimationsoplysninger. Ingen
bestået lokal test er en påstand om cloudgodkendelse eller -kapacitet.

Kontekstserverens identitetsbinding er den OS-bruger, der starter den, og egner sig
kun til lokal stdio. Eksponér den ikke som en delt HTTP-tjeneste. Brug
[OAuth-eksemplet](../mcp-oauth2-demo/README.md) og
[sikkerhedsvejledningen](../mcp-security/README.md) til beskyttede fjernressourcer.

Se
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-funktionskald](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
og [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Gå tilbage til [moduloversigten](../README.md) for at vælge en lektion og dens øvelse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->