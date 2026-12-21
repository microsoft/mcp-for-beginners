# Exemple MCP avansate care pot fi rulate

Aceste exemple vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, și
`azure-ai-ml` **1.35.2**, cu versiunile fixate integral în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testele folosesc `pytest` **9.2.0**.
solicitări cu mai multe schimburi (MRTR) permit unui server să solicite intrare înainte ca un client
să reîncerce o operațiune cu răspunsul.

Urmați instrucțiunile de [configurare a modulului](../README.md#run-and-validate) pentru a crea și activa
un mediu virtual. Din `05-AdvancedTopics`, executați:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Sursă | Lecție | Serviciu extern |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) și [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Gestionarea contextului, rutare, media, progres, resurse, prompturi, MRTR | Niciunul; date sintetice publice |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP Streamable fără stare, verificări pentru Host/verificări pentru Origin | Niciunul; doar operații aritmetice, local și fără autentificare |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptor de flux cu limite și curățare | Niciunul; cozi SDK în proces |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Înlocuitor direct al furnizorului pentru Sampling | Implementare configurată a modelului Foundry |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Instrument pentru joburi Azure ML verificate și modele înregistrate | Spațiu de lucru, job și model configurate |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Doi agenți cu opinii opuse și un arbitru, pe baza dovezilor MCP partajate | Client al furnizorului injectat |
| [Server de căutare](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Patru instrumente SerpAPI | Cheie SerpAPI pentru execuție live |
| [Punte Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Apeluri aprobate ale funcțiilor agentului prin MCP modern | Proiect Foundry configurat |

Testele simulează furnizori cloud cu plată/la limita lor, niciodată ca mediu de producție
de rezervă. Testele locale nu exercită Azure live/Foundry, SerpAPI sau
brokeri distribuiți; aceștia necesită resurse furnizate și acreditări. Niciun
test local care trece nu reprezintă o afirmație privind autorizarea sau capacitatea cloud.

Asocierea identității serverului de context este cu utilizatorul OS care îl lansează, fiind potrivită
doar pentru stdio local. Nu îl expuneți ca serviciu HTTP partajat. Folosiți
[exemplul OAuth](../mcp-oauth2-demo/README.md) și
[recomandările de securitate](../mcp-security/README.md) pentru resurse la distanță protejate.

Pentru API-urile SDK de bază, consultați
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[apelarea funcțiilor Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
și [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Reveniți la [indexul modulelor](../README.md) pentru a alege o lecție și exercițiul aferent.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->