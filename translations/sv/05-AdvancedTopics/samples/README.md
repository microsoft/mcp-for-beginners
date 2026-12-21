# Körbara avancerade MCP-exempel

Dessa exempel riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, och
`azure-ai-ml` **1.35.2**, med de fullständiga versionslåsningarna i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
Förfrågningar med flera rundor (MRTR) låter en server begära indata innan en klient
försöker igen med svaret.

Följ [modulkonfigurationen](../README.md#run-and-validate) för att skapa och aktivera
en virtuell miljö. Från `05-AdvancedTopics`, kör:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Källa | Lektion | Extern tjänst |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) och [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Kontexthantering, routning, media, förlopp, resurser, promptar, MRTR | Inga; offentliga syntetiska testfixturer |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Tillståndslös Streamable HTTP, Host/Origin-kontroller | Inga; endast aritmetik, lokalt och utan autentisering |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Begränsad strömadapter och rensning | Inga; SDK-köer i processen |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Direkt leverantörsersättning för Sampling | Konfigurerad Foundry-modelldistribution |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Granskat Azure ML-jobb och verktyg för registrerade modeller | Konfigurerad arbetsyta, jobb och modell |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Två motstående agenter plus en domare som använder delade MCP-belägg | Injicerad leverantörsklient |
| [Sökserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Fyra SerpAPI-verktyg | SerpAPI-nyckel för livekörning |
| [Foundry-brygga](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Godkända funktionsanrop från agenter via modern MCP | Konfigurerat Foundry-projekt |

Tester mockar betalda/molnleverantörer vid deras gränssnitt, aldrig som reservlösning i
produktion. De lokala testerna testar inte Azure/Foundry, SerpAPI eller
distribuerade meddelandeköer; dessa kräver provisionerade resurser och autentiseringsuppgifter. Inget
godkänt lokalt test är ett påstående om molnautorisering eller kapacitet.

Kontextserverns identitetskoppling är den OS-användare som startar den, vilket passar
endast för lokal stdio. Exponera den inte som en delad HTTP-tjänst. Använd
[OAuth-exemplet](../mcp-oauth2-demo/README.md) och
[säkerhetsvägledningen](../mcp-security/README.md) för skyddade fjärresurser.

Mer information om de underliggande SDK-API:erna finns i
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-funktionsanrop](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
och [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Gå tillbaka till [modulindexet](../README.md) för att välja en lektion och dess övning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->