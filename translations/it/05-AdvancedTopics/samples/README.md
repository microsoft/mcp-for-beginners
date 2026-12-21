# Esempi MCP avanzati eseguibili

Questi esempi sono destinati alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, e
`azure-ai-ml` **1.35.2**, con i pin completi in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). I test usano `pytest` **9.2.0**.
Richieste con più round trip (MRTR) consentono a un server di richiedere input prima che un client
ripeta un'operazione con la risposta.

Segui la [configurazione del modulo](../README.md#run-and-validate) per creare e attivare
un ambiente virtuale. Da `05-AdvancedTopics`, esegui:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Sorgente | Lezione | Servizio esterno |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) e [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Gestione del contesto, instradamento, contenuti multimediali, avanzamento, risorse, prompt, MRTR | Nessuno; fixture sintetiche pubbliche |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP Streamable senza stato, controlli di Host/Origin | Nessuno; solo aritmetica, locale e senza autenticazione |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adattatore di stream con limiti e pulizia | Nessuno; code SDK in-process |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sostituzione diretta del provider per Sampling | Deployment del modello Foundry configurato |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Job Azure ML revisionato e strumento per modelli registrati | Workspace, job e modello configurati |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Due agenti contrapposti e un giudice basati su evidenze MCP condivise | Client del provider iniettato |
| [Server di ricerca](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Quattro strumenti SerpAPI | Chiave SerpAPI per l'esecuzione live |
| [Bridge Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Chiamate approvate a funzioni degli agenti tramite MCP moderno | Progetto Foundry configurato |

I test simulano i/provider cloud a pagamento al confine delle loro interfacce, mai come
fallback di produzione. I test locali non esercitano Azure live/Foundry, SerpAPI o
broker distribuiti; richiedono risorse predisposte e credenziali. Nessun
test locale superato costituisce una dichiarazione di autorizzazione o capacità cloud.

Il binding dell'identità del server di contesto corrisponde all'utente del sistema operativo che lo avvia ed è adatto
solo per stdio locale. Non esporlo come servizio HTTP condiviso. Usa l'
[esempio OAuth](../mcp-oauth2-demo/README.md) e
[le indicazioni di sicurezza](../mcp-security/README.md) per le risorse remote protette.

Per le API SDK sottostanti, consulta il
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[chiamate di funzioni Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
e [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Torna all' [indice del modulo](../README.md) per scegliere una lezione e il relativo esercizio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->