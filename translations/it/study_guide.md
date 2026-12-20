# Guida di studio MCP per principianti

Segui cinque fasi: comprendi MCP, poi crealo, proteggilo e applicalo
la tua integrazione. Inizia dal [README principale](./README.md), usa la
mappa delle lezioni qui sotto per pianificare lo studio e tieni
[il glossario](./00-Introduction/glossary.md) a portata di mano per i termini che non conosci.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
La specifica e i punti di accesso al programma collegati sono stati verificati il
3 dicembre 2026. La revisione a cui fa riferimento una lezione non garantisce che ogni
host o servizio esterno la supporti; segui le note di compatibilità della lezione.

## Scegli il tuo percorso

- **Se non conosci MCP:** Inizia da [Comprendere](#stage-1-understand), poi completa
  [Creare](#stage-2-build), [Proteggere](#stage-3-secure)e
  [Applicare](#stage-4-apply) prima di scegliere un argomento [di approfondimento](#stage-5-go-further) .
- **Percorso rapido facoltativo:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Stima: 180-345 minuti (circa 3-6 ore), esclusa la configurazione.** Questo percorso
  salta le lezioni di Creazione; riprendile dalla [Fase 2](#stage-2-build) prima di
  affidarti a client LLM, integrazioni con host o trasporti remoti.
- **Hai già creato un server locale:** Verifica i traguardi di Comprensione e Creazione,
  poi passa a Protezione. Scegli un solo linguaggio, non tutte le implementazioni.
- **Esplori senza accesso al cloud:** Segui Comprensione e gli esercizi locali su
  server/e client in Creazione. Gli esercizi su provider di modelli, provider di identità e
  distribuzione hanno prerequisiti distinti; non configurare servizi
  solo per leggere il programma.

## Prima di iniziare

Per Comprendere non servono esperienza con MCP né un account cloud. Per Creare, è utile saper
modificare un file ed eseguire un comando nel terminale usando uno dei linguaggi supportati.
Usa [Guida introduttiva](./03-GettingStarted/README.md) per preparare il
runtime, il gestore di pacchetti e l'editor di quel linguaggio. Ogni README di esempio fornisce le proprie
dipendenze e i relativi comandi.

Un [host](./00-Introduction/glossary.md#host) gestisce l'accesso ai modelli e le autorizzazioni;
i suoi [client](./00-Introduction/glossary.md#client) comunicano con i
[server](./00-Introduction/glossary.md#server). Il modello può proporre una chiamata a
[uno strumento](./00-Introduction/glossary.md#tool) , ma non è il client MCP.
Inizia con una calcolatrice locale prima di connettere dati reali o strumenti in grado di scrivere.

**I livelli descrivono le competenze iniziali:** Principiante significa nessuna esperienza precedente con MCP;
intermedio significa che sai creare e ispezionare uno strumento locale; avanzato significa che sai
anche testarlo e spiegare i limiti delle sue autorizzazioni.

**Tutti i tempi sono stime di pianificazione, non durate di completamento misurate.** Prevedi
20-40 minuti per leggere un concetto o un caso di studio, 45-90 minuti per una normale
lezione pratica e 60-120 minuti per un'integrazione avanzata. Le eccezioni sono
indicate qui sotto. I tempi escludono l'installazione del runtime, i download, la configurazione del cloud
e la risoluzione dei problemi. Gli indici di navigazione e le soluzioni alternative per i linguaggi
non sono lezioni aggiuntive a tempo.

## Percorso di apprendimento in cinque fasi

| Fase | Obiettivo | Puoi passare alla fase successiva quando sai... |
| --- | --- | --- |
| [1. Comprendere](#stage-1-understand) | Spiegare il protocollo e i suoi limiti | Distinguere host, client, server, strumento, risorsa e prompt. |
| [2. Creare](#stage-2-build) | Eseguire e ispezionare un server e un client locali | Invocare uno strumento, esaminarne gli argomenti e il risultato e spiegare il trasporto. |
| [3. Proteggere](#stage-3-secure) | Proteggere l'accesso prima di condividere un'integrazione | Distinguere autenticazione e autorizzazione e rifiutare un'operazione non autorizzata. |
| [4. Applicare](#stage-4-apply) | Testare e usare l'integrazione in uno scenario reale | Dimostrare il superamento di un test, spiegare un errore e motivare i controlli di distribuzione. |
| [5. Approfondire](#stage-5-go-further) | Scegliere una specializzazione o contribuire | Completare un ramo a scelta e documentarne ipotesi e limiti. |

Ogni lezione ha una **fase principale** indicata qui sotto. I numeri delle cartelle restano invariati:
l'ordine di apprendimento non coincide semplicemente con quello delle directory. I README di supporto degli esempi e delle soluzioni
appartengono alla stessa fase della lezione principale. Puoi consultare riferimenti e
glossario in qualsiasi fase.

## Fase 1: Comprendere

**Prerequisiti:** Nessuna esperienza con MCP. **Livello:** Principiante.
Leggi nell'ordine indicato; usa il glossario come riferimento, senza cercare di memorizzarlo.

| Ordine | Lezione | Tempo stimato |
| --- | --- | --- |
| 1 | [00 Introduzione](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Concetti fondamentali](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [La specifica 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Verifica:** Descrivi come un host usa un client per chiamare un server e fornisci
un esempio di [risorsa](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), e strumento. Spiega perché la
descrizione di uno strumento non autorizza a eseguirlo. Prosegui con Creazione.

## Fase 2: Creare

**Prerequisiti:** Verifica di Comprensione e un ambiente di programmazione configurato.
**Livello:** Principiante. Inizia dalla
[configurazione dell'ambiente](./03-GettingStarted/README.md), poi segui l'ordine principale.
Il client LLM richiede la configurazione del provider descritta nella lezione;
non inserire le credenziali nei file sorgente.

| Ordine | Lezione | Tempo stimato |
| --- | --- | --- |
| 1 | [03.01 Il tuo primo server](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Client con un LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 Integrazione con VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 Trasporto stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Facoltativo | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Facoltativo | [03.12 Configurare gli host MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Facoltativo – richiede il cloud | [03.16 Che cos'è Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, risorse a pagamento) | 30-45 min |

Per 03.02, gli [esempi completi di client](./03-GettingStarted/02-client/complete_examples.md)
sono materiale di supporto facoltativo, non un altro passaggio principale a tempo.

Le lezioni facoltative sono esercitazioni alternative sugli/strumenti degli host, non prerequisiti
per tutte le lezioni successive. Rispetta i requisiti indicati per editor e account.
Se non hai un account presso un provider di modelli, completa prima il lavoro locale su server,/client
e trasporti, poi torna all'esercizio LLM.

Per Inspector, usa la versione corretta 2.18.0 e seleziona il protocollo moderno.
Se il tuo registro non contiene questa versione, la
[guida di Inspector](./03-GettingStarted/13-mcp-inspector/README.md) rimanda a un'alternativa CLI
compilata dai sorgenti. Non sostituirla con la versione interessata 2.17.0.

**Verifica:** Esegui una chiamata alla calcolatrice tramite il client, esamina il risultato
e spiega la differenza tra [stdio](./00-Introduction/glossary.md#stdio) e
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Se ti è utile, prova subito i controlli locali di [03.08 Test](./03-GettingStarted/08-testing/README.md)
; la sua fase principale è Applicare. Mantieni locali gli esempi senza autenticazione,
poi passa a Protezione prima di usare dati sensibili o condividere un server.

## Fase 3: Proteggere

**Prerequisiti:** Verifica di Creazione. **Livello:** Intermedio per le esercitazioni pratiche;
la panoramica sulla sicurezza è accessibile anche ai principianti. Le letture di supporto hanno
livelli indicati separatamente qui sotto.
Leggi la panoramica prima di aggiungere credenziali alla tua applicazione.

| Ordine | Lezione | Tempo stimato |
| --- | --- | --- |
| 1 | [02 Panoramica sulla sicurezza](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Autenticazione semplice](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 Autorizzazione OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

L'esercizio su Entra richiede la configurazione dell'applicazione/nel tenant, descritta nel suo
README. Se non hai accesso, leggi il progetto senza configurare risorse.
L'autenticazione di base o una dimostrazione autonoma con
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) non sostituiscono il
flusso di autorizzazione HTTP di MCP.

Consulta queste letture di supporto secondo necessità: appartengono tutte alla fase Proteggere. Gli
elenchi di controllo aziendali sono riferimenti facoltativi, non prerequisiti per un primo server locale.

| Lettura o esercizio | Livello | Tempo stimato |
| --- | --- | --- |
| [Migliori pratiche di sicurezza](./02-Security/mcp-security-best-practices.md) | Da intermedio ad avanzato | 30 min |
| [Controlli di sicurezza](./02-Security/mcp-security-controls.md) | Avanzato | 40 min |
| [Riferimento rapido sulle migliori pratiche](./02-Security/mcp-best-practices.md) | Intermedio | 30 min |
| [Concetti di Azure Content Safety](./02-Security/azure-content-safety.md) | Da principiante a intermedio | 20 min |
| [Implementazione di Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (riferimento di progettazione) | Intermedio | 20 min |
| [Confronto tra CIMD e DCR legacy](./02-Security/samples/cimd-dcr-auth/README.md) | Avanzato | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) descrive
i metadati del client; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
è l'alternativa di registrazione deprecata.

**Verifica:** Spiega la differenza tra [autenticazione](./00-Introduction/glossary.md#authentication)
e [autorizzazione](./00-Introduction/glossary.md#authorization); identifica
a quale servizio è destinato un token di accesso e dimostra il rifiuto di una
richiesta non autorizzata nell'esercizio locale. Le lezioni su OAuth ed Entra si trovano
qui anche se sono archiviate nel modulo 05. Ripassale prima della lezione sulla
distribuzione e di qualsiasi integrazione Approfondire che dipenda dall'identità.

## Fase 4: Applicare

**Prerequisiti:** Verifica di Protezione. **Livello:** Intermedio.
Torna al modulo 03 per test e distribuzione, poi applica queste competenze nel
modulo 04, esamina l'affidabilità nel modulo 08 e scegli un caso di studio dal modulo 09.
La distribuzione richiede i prerequisiti specifici della piattaforma indicati nella lezione e può
comportare costi; un progetto di distribuzione non dimostra che un ambiente sia pronto.

| Ordine | Lezione | Tempo stimato |
| --- | --- | --- |
| 1 | [03.08 Test](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Distribuzione](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Implementazione pratica](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Paginazione](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Esercizio facoltativo | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Migliori pratiche](./08-BestPractices/README.md) | 20-40 min |
| Esercizio facoltativo | [08 Sidecar per l'affidabilità](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Esercizio facoltativo | [08 Progettazione degli strumenti](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Panoramica dei casi di studio](./09-CaseStudy/README.md) | 20-40 min |

Scegli un caso di studio dopo le esercitazioni principali. Sono alternative, non
un obbligo di distribuire ogni servizio menzionato:

| Caso di studio | Tempo stimato |
| --- | --- |
| [Agenti di viaggio](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps e YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Recupero della documentazione, piani di studio e integrazione con l'editor](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Pubblicazione sui social](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Verifica intermedia:** Esegui i controlli per l'esempio scelto, spiega un
errore previsto e individua i requisiti relativi ai servizi esterni e alle autorizzazioni.
Prima di condividerlo, torna a Sicurezza e ripeti i test dopo eventuali modifiche
alla configurazione. Prosegui con un percorso di approfondimento; non è necessario completare tutti i percorsi.

## Fase 5: approfondimenti

**Livello iniziale:** Applica la verifica intermedia e i prerequisiti del percorso indicati di seguito.
Scegli gli argomenti che supportano il tuo obiettivo, invece di leggere tutte le lezioni avanzate
nell'ordine della directory. L' [indice degli argomenti avanzati](./05-AdvancedTopics/README.md)
e l' [indice degli esempi](./05-AdvancedTopics/samples/README.md) collegano le letture alle rispettive
implementazioni. OAuth ed Entra restano assegnati alla sezione Sicurezza.

### Estendi la tua implementazione

**Livello:** Avanzato. Usa come punto di partenza il server locale che hai testato.
Gli argomenti che richiedono un provider necessitano delle credenziali e delle risorse indicate in ciascuna
lezione; la generazione diretta da un provider non è la funzionalità MCP Sampling deprecata.
Per l'esercizio di generazione diretta, scegli una distribuzione supportata e compatibile
con l'API Responses e le impostazioni di ragionamento. Verifica i prerequisiti e i costi della lezione;
i test locali non richiedono un account cloud.

| Lezione | Prerequisito aggiuntivo o argomento | Tempo stimato |
| --- | --- | --- |
| [03.10 Uso avanzato del server](./03-GettingStarted/10-advanced/README.md) | Strumenti, risorse e prompt | 60-120 min |
| [03.14 Chiedere a un utente o a un modello (spostato)](./03-GettingStarted/14-sampling/README.md) | Mantenuto per i vecchi segnalibri; rimanda a 3.18 (chiedere a un utente) e a 5.6 o 3.3 (chiedere a un modello) | 5 min |
| [03.15 App MCP](./03-GettingStarted/15-mcp-apps/README.md) | Host compatibile con il supporto per le App | 60-120 min |
| [03.16 Che cos'è Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (facoltativo – è richiesto il cloud) | Sottoscrizione Azure e progetto Foundry con un toolbox (risorse a pagamento) | 30-45 min |
| [03.17 Richieste senza stato e handle espliciti](./03-GettingStarted/17-stateless-core/README.md) | Lezioni sul/server e sul client; Python, TypeScript o C# (Le porte Java e Rust coprono solo lo scambio fondamentale); nessuna dipendenza dal cloud | 45-60 min |
| [03.18 Input utente su più round-trip](./03-GettingStarted/18-multi-round-trip/README.md) | Richieste senza stato; Python, TypeScript o C#; input locale non sensibile; modalità URL in Python, con un client Java compatibile con la modalità URL | 45-60 min |
| [03.19 Sottoscrizioni ed eventi di modifica](./03-GettingStarted/19-subscriptions/README.md) | Richieste senza stato e laboratorio sulla cache; solo Python; nessuna dipendenza dal cloud | 30-45 min |
| [03.20 Migrare un peer di novembre e dimostrare quale protocollo è stato eseguito](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Richieste senza stato; laboratorio Python, con schede di migrazione per Python, TypeScript, C#, Java e Rust; nessuna dipendenza dal cloud | 60-75 min |
| [05 Integrazione con Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configurazione Azure per il lavoro in produzione | 60-120 min |
| [05 Multimodalità](./05-AdvancedTopics/mcp-multi-modality/README.md) | Supporto del provider di modelli/per i contenuti multimediali selezionati | 60-120 min |
| [05 Appendice sulla progettazione della distribuzione OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (facoltativo) | [Lezione su OAuth locale](./05-AdvancedTopics/mcp-oauth2-demo/README.md) e [casi di studio](./09-CaseStudy/README.md) | 60-120 min |
| [05 Contesto esplicito](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI delle risorse e autorizzazione | 60-120 min |
| [05 Instradamento](./05-AdvancedTopics/mcp-routing/README.md) | Gestione delle richieste e schemi degli strumenti | 60-120 min |
| [05 Chiamare direttamente un modello](./05-AdvancedTopics/mcp-sampling/README.md) | Configurazione esplicita del provider del modello, limiti di costo e consenso | 60-120 min |
| [05 Scalabilità](./05-AdvancedTopics/mcp-scaling/README.md) | Applica le lezioni su affidabilità e distribuzione | 60-120 min |
| [05 Rafforzamento della sicurezza](./05-AdvancedTopics/mcp-security/README.md) | Ripassa prima la sezione Sicurezza | 60-120 min |
| [05 Esempio di strumento per la ricerca web](./05-AdvancedTopics/web-search-mcp/README.md) | Credenziali SerpAPI per la ricerca in tempo reale | 60-120 min |
| [05 Streaming in tempo reale](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP trasmissibile e annullamento | 60-120 min |
| [05 Ricerca in tempo reale](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Flusso di lavoro di ricerca e gestione dei risultati | 60-120 min |
| [05 Integrazione con gli agenti Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configurazione Foundry per l'integrazione in produzione | 60-120 min |
| [05 Progettazione del contesto](./05-AdvancedTopics/mcp-contextengineering/README.md) | Contesto esplicito e risultati degli strumenti | 60-120 min |
| [05 Trasporti personalizzati](./05-AdvancedTopics/mcp-transport/README.md) | Trasporti standard e JSON-RPC | 60-120 min |
| [05 Funzionalità del protocollo](./05-AdvancedTopics/mcp-protocol-features/README.md) | Individuazione, metadati ed errori | 60-120 min |
| [05 Ragionamento multi-agente avversariale](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orchestrazione degli agenti e accesso agli strumenti con limiti | 60-120 min |
| [05.18 Agente ospitato con Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (facoltativo – è richiesto il cloud) | Lezione 03.16; sottoscrizione Azure, progetto Foundry con un toolbox e un modello distribuito (risorse a pagamento); solo Python o .NET | 60-90 min |
| [05.19 Estensioni beta: Skills, Server Cards ed Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (a scelta) | Funzionalità del protocollo; solo Python; fixture locale di Events in modalità poll | 45-60 min |
| [05.20 Estensione Tasks: restituisci un'attività, non una promessa](./05-AdvancedTopics/mcp-tasks/README.md) | Funzionalità del protocollo; Python o C#; archivio locale delle attività | 60-75 min |
| [05.21 Criteri del gateway: autorizzare la richiesta effettivamente inoltrata da un gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Richieste senza stato e nozioni di base su OAuth; Python o TypeScript; issuer locale; i criteri APIM facoltativi non vengono applicati | 75-90 min |
| [05.22 Autenticazione aziendale: chi ha emesso questo token e per chi?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Nozioni di base su OAuth e la [lezione sulla sicurezza](./02-Security/README.md); Python o TypeScript; solo issuer locali, nessun tenant Entra o Okta | 60-90 min |

### Impara dalla community

**Livello:** Intermedio. Porta una domanda concreta o una piccola modifica da discutere.
Leggi 06, poi 07; usa la guida del server come riferimento, non come approvazione
di ogni integrazione elencata.

| Lezione | Tempo stimato |
| --- | --- |
| [06 Contributi alla community](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Scoprire non significa fidarsi](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Lezioni dalle prime adozioni](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Guida ai server MCP di Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Crea un flusso di lavoro completo

**Livello:** Intermedio. Segui i
[prerequisiti del modulo 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
per Python, Git, l'editor e gli esercizi con il/modello del browser selezionato.
Completa questi laboratori nell'ordine indicato:

| Laboratorio | Tempo stimato |
| --- | --- |
| [10.1 Esplorare modelli e agenti](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Connettere un agente browser](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Creare un server meteo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automatizzare un flusso di lavoro di sviluppo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Aggiungi il recupero dei dati dal database

**Livello:** Avanzato. Usa la
[panoramica del laboratorio su database e RAG](./11-MCPServerHandsOnLabs/README.md)
per scegliere gli esercizi offline o il lavoro con PostgreSQL/su Azure configurato.
Scopri [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
e [gli embedding](./00-Introduction/glossary.md#embedding) come concetti applicativi,
non come primitive MCP aggiuntive. Segui i laboratori nell'ordine indicato: realizzano una singola applicazione.

| Laboratorio | Tempo stimato |
| --- | --- |
| [11.00 Introduzione](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 min |
| [11.01 Architettura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 min |
| [11.02 Sicurezza](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 min |
| [11.03 Configurazione](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 min |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 min |
| [11.05 Server MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 min |
| [11.06 Strumenti](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 min |
| [11.07 Ricerca semantica](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 min |
| [11.08 Test](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 min |
| [11.10 Distribuzione](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 min |
| [11.10 Facoltativo: due repliche reali](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 min |
| [11.11 Monitoraggio](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 min |
| [11.12 Procedure consigliate](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 min |

### Esplora un altro host

**Livello:** Intermedio. Usa la
[panoramica degli strumenti](./12-tooling/README.md) e verifica quali revisioni del protocollo e modelli di autorizzazione supporta l'host
prima di connettere un server.

| Lezione | Tempo stimato |
| --- | --- |
| [12.01 MCP nell'app GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Verifica intermedia:** Spiega cosa aggiunge il percorso scelto, riproduci l'esercizio locale
se disponibile e distingui le fixture locali dal comportamento del provider
in produzione. Torna a Test e Sicurezza ogni volta che modifichi trasporti,
credenziali, accesso ai dati o effetti collaterali.

## Continua a imparare

Usa il [glossario](./00-Introduction/glossary.md) per le definizioni, la
[documentazione ufficiale di MCP](https://modelcontextprotocol.io/) per le indicazioni sul protocollo
e l' [organizzazione GitHub di MCP](https://github.com/modelcontextprotocol)
per lo sviluppo degli SDK e delle specifiche.

Per contribuire con un piccolo miglioramento, segui le
[indicazioni sui contributi alla community](./06-CommunityContributions/README.md).
Il programma include esempi specifici per linguaggio, illustrazioni del codice sorgente e
traduzioni generate automaticamente; usa la lezione in inglese e il relativo
README dell'esempio come punto di partenza per una modifica al codice sorgente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->