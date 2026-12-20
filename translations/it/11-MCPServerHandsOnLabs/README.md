# Laboratori MCP su database e recupero

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo percorso facoltativo e avanzato segue il modulo 10 e applica i concetti MCP precedenti
a uno scenario di vendita al dettaglio. Crea un server di analisi retail in sola lettura con PostgreSQL,
sicurezza a livello di riga (RLS)e recupero dei prodotti usando Azure OpenAI in Microsoft
Foundry. Usa **CPython 3.13.17**, **mcp 2.3.0**, e, facoltativamente,
**MCP Inspector 2.18.0**.
Le [dipendenze bloccate](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) e la
[soluzione eseguibile](./solution/README.md) fanno parte di questo programma.
Generazione aumentata dal recupero (RAG) usa i dati recuperati per fondare la
risposta. Una richiesta con più round trip (MRTR) consente a un server di chiedere a un client
l'input mancante prima di completare un'operazione.

## Scegli il prossimo laboratorio

Questi 13 laboratori usano un'unica applicazione condivisa; non sono server separati. Prevedi
45–90 minuti per laboratorio, esclusi configurazione, download e provisioning cloud.
I primi laboratori spiegano la progettazione; quelli successivi si basano sulla configurazione e sul lavoro
sul database. Gli esercizi sul cloud e sull'host sono facoltativi e richiedono servizi aggiuntivi.
Questo esempio didattico non è una certificazione per la produzione.

| Lezione | Argomento | Fonte o esercizio |
| --- | --- | --- |
| [00 Introduzione](./00-Introduction/README.md) | Vantaggi di MCP, requisiti retail, architettura, modelli aziendali, tecnologie | Caso aziendale e confini di fiducia |
| [01 Architettura](./01-Architecture/README.md) | Livelli, multi-tenancy, pooling, durata delle risorse, errori e compromessi | `server.py`, `retail.py`, `schema.sql` |
| [02 Sicurezza](./02-Security/README.md) | RLS, identità Azure, autorizzazione, audit, test e risposta alle minacce | Verifiche del principal, contesto locale alla transazione, progettazione attuale dell'autorizzazione HTTP |
| [03 Configurazione](./03-Setup/README.md) | Strumenti, provisioning Azure, container, connettività, risoluzione dei problemi, flusso di lavoro | Prima la configurazione offline; servizi facoltativi controllati dall'operatore |
| [04 Database](./04-Database/README.md) | Schema retail, pgvector, RLS, dati sintetici, prestazioni, backup e ripristino | `schema.sql`, `seed.sql`, verifica su database reale |
| [05 Server](./05-MCP-Server/README.md) | Server SDK, pooling, introspezione, esecuzione delle query, contesto, stato, test locali | Ufficiale `MCPServer`, individuazione, composizione stdio |
| [06 Strumenti](./06-Tools/README.md) | Convalida, query sicure, introspezione, analisi, errori, ottimizzazione | Cinque strumenti instradati e selezione del negozio con MRTR |
| [07 Ricerca](./07-Semantic-Search/README.md) | Embedding, pgvector, ricerca semantica/ibrida, ottimizzazione, consigli | Adattatore del provider, acquisizione, ranking e strumenti di raccomandazione |
| [08 Test](./08-Testing/README.md) | Test unitari/e di integrazione, debug, carico realistico, monitoraggio, CI | Test wire offline dell'SDK/più test RLS live facoltativo |
| [09 VS Code](./09-VS-Code/README.md) | Impostazioni host, chat, debug, prompt, workspace e più server | Configurazione stdio attuale e argomenti espliciti delle richieste |
| [10 Distribuzione](./10-Deployment/README.md) | Container multi-stage, Container Apps, rete, PostgreSQL HA, CI/CD, scalabilità, monitoraggio | Container stdio ed esercizio facoltativo di distribuzione remota con accesso controllato; facoltativo [laboratorio con due repliche](./10-Deployment/two-replicas/README.md) |
| [11 Monitoraggio](./11-Monitoring/README.md) | Application Insights, log, metriche, avvisi, dashboard, runbook | Telemetria locale ed esercizi facoltativi di osservabilità cloud |
| [12 Best practice](./12-Best-Practices/README.md) | Prestazioni, rafforzamento della sicurezza, scalabilità, operazioni, costi, community | Progetto finale misurabile e criteri di accettazione per la produzione |

## Inizia qui

**Percorso precedente:** [modulo 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Se hai già esperienza equivalente nell'esecuzione di un server e client MCP,
prosegui con questa fase facoltativa. È utile conoscere Python, un terminale, le basi di
SQL e le variabili d'ambiente.
Leggi [l'introduzione](./00-Introduction/README.md), quindi segui i laboratori
in ordine. Inizia con [i test offline](./solution/README.md#run-without-external-services)
prima di effettuare qualsiasi provisioning. Sono necessari Python e il download delle dipendenze;
Azure, PostgreSQL, Docker e VS Code non sono necessari per i test offline.

L'app espone operazioni di lettura denominate e parametrizzate, anziché consentire query SQL arbitrarie
scritte dal modello. La lezione sulle query sicure tratta comunque l'introspezione e
l'analisi, senza suggerire che un filtro per parole chiave SQL costituisca un confine di sicurezza.
La selezione del negozio è esplicita per ogni chiamata; se manca, si usa una
richiesta con più round trip (MRTR), non lo stato della connessione.

## Scegli le verifiche giuste

I test offline verificano l' **SDK ufficiale effettivo**, individuazione, JSON-RPC stdio,
obbligatori `resultType`, rifiuto della versione, tutti e cinque gli strumenti, MRTR, convalida degli argomenti,
registrazione operativa su stderr e confini del provider di database/iniettato.
Non **dimostrano** RLS di PostgreSQL, la qualità del ranking di pgvector, l'identità Azure,
la disponibilità della distribuzione Foundry, l'interoperabilità con VS Code, le build dei container
o l'infrastruttura Azure.

Il test del database live viene eseguito solo quando `TEST_DATABASE_URL` indica un database di laboratorio già
predisposto, popolato con dati iniziali e usa-e-getta. Senza questa impostazione, pytest
salta il test live; usa un database reale per verificare RLS. Il comando di test predefinito
non distribuisce risorse cloud, non avvia Docker e non comporta costi cloud.

## Riferimenti ufficiali

- [Registro delle modifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Best practice di sicurezza](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Community MCP](https://modelcontextprotocol.io/community/communication)

Dopo il progetto finale, prosegui con il [modulo 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->