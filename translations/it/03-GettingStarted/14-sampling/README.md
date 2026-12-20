# Dove è finita la lezione 3.14: chiedi a un utente o a un modello

Questa lezione si rivolge alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gli esempi autonomi di abstract per blog e descrizioni di prodotto sono stati
rimossi. Il campionamento è deprecato secondo SEP-2577, anche quando il relativo payload viene trasmesso
attraverso una richiesta con più round trip (MRTR). Le nuove implementazioni dovrebbero usare
le API dirette dei provider di modelli. Consulta il [registro delle funzionalità deprecate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
e il [registro delle modifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Che cosa le ha sostituite

Scegli la riga corrispondente a ciò che vuoi fare:

| Vuoi… | Vai a | Perché |
| --- | --- | --- |
| **Chiedere a un utente** un valore mancante e non sensibile | [3.18 richieste con più round trip](../18-multi-round-trip/README.md) | Il server restituisce un risultato `input_required` con una richiesta di elicitation e il client riprova con la risposta dell'utente. Gli esempi in Python, TypeScript e C# sono eseguibili. |
| **Chiedere a un modello** di generare testo dal tuo server | [5.6 Chiamare direttamente un modello](../../05-AdvancedTopics/mcp-sampling/README.md) | Il server gestisce la configurazione del provider, i limiti di costo e le credenziali. Questo sostituisce anche il confronto diretto con gli LLM che è stato rimosso. |
| **Chiedere a un modello** dal tuo client o host | [3.3 Client LLM](../03-llm-client/README.md) | Il client gestisce le credenziali del provider, la selezione del modello e l'approvazione degli strumenti. Gli esempi riguardano Python, TypeScript, C#, Java e Rust. |
| **Fornire al server il contesto**, ad esempio quale documento usare | [3.17 Core senza stato](../17-stateless-core/README.md) e [5.4 Contesto esplicito](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Usa argomenti consentiti, URI di risorse e handle associati al chiamante invece di una capability Roots. |

Mantieni opaco lo stato di continuazione e restituiscilo senza modificarlo. L'integrità dello stato e
la scadenza non sostituiscono l'autorizzazione del chiamante né impediscono scritture duplicate:
autorizza ogni nuovo tentativo e usa un meccanismo durevole di idempotenza associato al chiamante per le mutazioni.
I [controlli condivisi in Python](../tests/python/README.md#protocol-and-security-checks)
mantengono la copertura per manomissioni, scadenza, associazione della richiesta/al chiamante e replay, con un
fixture di test dedicato esclusivamente all'elicitation.

Questo percorso rimane come nota di sostituzione per i segnalibri esistenti. Qui non rimangono assegnazioni di Sampling
né esempi di Sampling eseguibili.

## Qual è il prossimo passo

Continua con [MCP Apps](../15-mcp-apps/README.md) oppure torna al
[percorso di apprendimento](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->