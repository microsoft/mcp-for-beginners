# Kjørbare avanserte MCP-eksempler

Disse eksemplene er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, og
`azure-ai-ml` **1.35.2**, med de fullstendige versjonsbindingene i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testene bruker `pytest` **9.2.0**.
Flertrundersforespørsler (MRTR) lar en server be om inndata før en klient
prøver en operasjon på nytt med svaret.

Følg [moduloppsettet](../README.md#run-and-validate) for å opprette og aktivere
et virtuelt miljø. Fra `05-AdvancedTopics`, kjør:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Kilde | Leksjon | Ekstern tjeneste |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) og [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Konteksthåndtak, ruting, medier, fremdrift, ressurser, instruksjoner, MRTR | Ingen; offentlige syntetiske testdata |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Tilstandsløs Streamable HTTP, Host/Origin-kontroller | Ingen; bare aritmetikk, lokalt og uten autentisering |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Begrenset strømadapter og opprydding | Ingen; SDK-køer i samme prosess |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direkte leverandørerstatning for Sampling | Konfigurert Foundry-modellutrulling |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Gjennomgått Azure ML-jobb og verktøy for registrert modell | Konfigurert arbeidsområde, jobb og modell |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | To motstridende agenter pluss en dommer som bruker delt MCP-evidens | Injisert leverandørklient |
| [Søkeserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Fire SerpAPI-verktøy | SerpAPI-nøkkel for live-kjøring |
| [Foundry-bro](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Godkjente agentfunksjonskall via moderne MCP | Konfigurert Foundry-prosjekt |

Testene mocker betalte/skyleverandører ved grenseflaten, aldri som en produksjons-
reserve. De lokale testene tester ikke live Azure/Foundry, SerpAPI eller
distribuerte meldingsmeglere; disse krever klargjorte ressurser og legitimasjon. Ingen
bestått lokal test er en påstand om skyautorisasjon eller kapasitet.

Identitetskoblingen for kontekstserveren er OS-brukeren som starter den, og den egner seg
bare for lokal stdio. Ikke eksponer den som en delt HTTP-tjeneste. Bruk
[OAuth-eksempelet](../mcp-oauth2-demo/README.md) og
[sikkerhetsveiledningen](../mcp-security/README.md) for beskyttede eksterne ressurser.

Se
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-funksjonskall](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
og [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Gå tilbake til [moduloversikten](../README.md) for å velge en leksjon og tilhørende øvelse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->