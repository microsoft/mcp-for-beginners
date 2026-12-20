# Glossario MCP

Usa questo glossario quando un termine non ti è familiare, poi torna alla
[guida allo studio](../study_guide.md) o all' [introduzione](./README.md).
Le definizioni descrivono MCP, non l'interfaccia di una specifica applicazione host.
Le ultime tre voci indicano prodotti Microsoft Foundry e uno schema di corso.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
I riferimenti al protocollo riportati di seguito sono stati verificati il 3 dicembre 2026.

## Trova un termine

[MCP](#model-context-protocol-mcp), [Host](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agente](#agent),
[Strumento](#tool), [Risorsa](#resource), [Prompt](#prompt),
[Contesto](#context), [Trasporto](#transport), [stdio](#stdio),
[HTTP streamable](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Rilevamento](#discovery), [Funzionalità](#capability),
[Metadati della richiesta](#request-metadata), [Tipo di risultato](#result-type),
[Senza stato](#stateless), [Richiesta di input](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Estensione](#extension),
[Attività](#task), [Autenticazione](#authentication),
[Autorizzazione](#authorization), [OAuth](#oauth), [Token](#access-token),
[Ambito](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Prompt injection](#prompt-injection), [Annotazione dello strumento](#tool-annotation),
[Paginazione](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Radici](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Bridge MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Un protocollo aperto per scambiare contesto e invocare funzionalità tra
applicazioni e server. MCP standardizza il confine tra client e/server, non l'
API usata per chiamare un modello. Inizia dall' [introduzione](./README.md).

## Host

L'applicazione che coordina l'interfaccia utente, l'accesso ai modelli, le autorizzazioni
e i client MCP. Per esempio, un editor può essere un host. L'host decide se
inviare una chiamata a uno strumento proposta dal modello; il modello non è il client MCP.

## Client

Componente del protocollo creato da un host per comunicare con un server MCP.
Un host può gestire più client, ciascuno associato a un server diverso.
Scopri la differenza nei [concetti fondamentali](../01-CoreConcepts/README.md).

## Server

Processo locale o servizio remoto che espone funzionalità MCP, come strumenti,
risorse e prompt. Un server calcolatrice può offrire uno `add` strumento senza
eseguire un LLM. Prova il [primo server](../03-GettingStarted/01-first-server/README.md).

## Modello linguistico di grandi dimensioni (LLM)

Modello che elabora e genera linguaggio. Un'applicazione può fornire a un LLM
descrizioni degli strumenti e chiedergli di proporre chiamate. L'applicazione mantiene comunque il controllo
dell'esecuzione e dei risultati condivisi con il modello.

## Agente

Flusso di lavoro di un'applicazione che usa un modello per contribuire a scegliere le azioni necessarie per un obiettivo.
Un agente può usare strumenti MCP, ma MCP non definisce il suo ciclo di pianificazione né
gli concede automaticamente il permesso di agire.

## Strumento

Operazione denominata che un client può invocare con argomenti strutturati, come
`add(a, b)` o una ricerca di documenti. Gli strumenti possono avere effetti collaterali. Uno schema di input
descrive gli argomenti validi, ma non autorizza a eseguirli.

## Risorsa

Dati esposti da un server tramite un URI, come un documento o uno schema di database.
Un modello di risorsa descrive una famiglia di URI con parametri. Conoscere un
URI di una risorsa non dà accesso ai suoi contenuti.

## Prompt

Nell'uso comune dell'IA, input o istruzioni forniti a un modello. Un prompt **MCP**
è un modello di messaggio riutilizzabile fornito da un server, che un client può recuperare,
eventualmente con argomenti. Recuperare un prompt non comporta di per sé una chiamata a un modello.
Confronta [strumenti, risorse e prompt](../04-PracticalImplementation/README.md).

## Contesto

Informazioni fornite per aiutare un modello o un'applicazione a svolgere un'attività, come un
estratto di un documento o il risultato di uno strumento. Il contesto non è automaticamente attendibile e
non prevale sulle autorizzazioni. Esplora il
[contesto esplicito](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Trasporto

Meccanismo che trasporta i messaggi del protocollo. MCP definisce i binding stdio e HTTP
streamable; entrambi trasportano la stessa semantica dei messaggi fondamentali. Consulta la
[panoramica ufficiale sui trasporti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Input standard e output standard, usati per scambiare messaggi con un
sottoprocesso avviato dal client. Invia i log diagnostici sullo standard error, (`stderr`),
non sullo standard output del protocollo (`stdout`). Prova la
[lezione su stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP streamable

Trasporto HTTP standard per MCP. Ogni messaggio è una richiesta POST HTTP a un
endpoint MCP; la risposta può essere JSON o un flusso SSE limitato alla richiesta. Non
richiede una sessione del protocollo MCP. Prova
[lo streaming HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Eventi inviati dal server (SSE)

Formato di risposta HTTP per trasmettere eventi in streaming da un server. HTTP streamable
può usare l'inquadramento SSE; non è lo stesso del trasporto HTTP+SSE deprecato.
Una risposta SSE non dimostra che un modello stia trasmettendo testo generato in streaming.

## JSON-RPC

Formato strutturato per messaggi di richiesta, risposta, errore e notifica.
MCP usa JSON-RPC 2.0. Una richiesta ha un ID per associare la relativa risposta; una
notifica non richiede una risposta.

## Schema

Descrizione leggibile da una macchina di una struttura dati. Gli schemi di input degli strumenti usano
JSON Schema per descrivere argomenti, come proprietà obbligatorie e tipi numerici.
La convalida controlla la struttura, non l'autorizzazione a eseguire un'operazione.

## Kit di sviluppo software (SDK)

Libreria e strumenti di supporto per implementare un client o un server in un
linguaggio di programmazione. Le versioni dei pacchetti SDK e le revisioni della specifica MCP
sono identificatori diversi. Controlla separatamente le dipendenze dell'esempio e la revisione
del protocollo supportata nella sezione [Guida introduttiva](../03-GettingStarted/README.md).

## Rilevamento

Individuazione delle versioni e delle funzionalità dichiarate da un server tramite
`server/discover`. Il rilevamento non è autenticazione e il supporto dichiarato non equivale al
permesso di invocare uno strumento. Consulta
[il rilevamento del server](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Funzionalità

Dichiarazione che un client o un server supporta una funzionalità. I client includono le proprie
funzionalità in ogni richiesta; i server le dichiarano tramite il rilevamento.
Una funzionalità facoltativa richiede il supporto corrispondente da entrambe le parti.
Consulta l' [architettura ufficiale](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadati della richiesta

Informazioni sul protocollo contenute nei `_meta` campi della richiesta, tra cui la
versione e le funzionalità del client. HTTP streamable riporta alcuni campi anche
negli header. I metadati non dimostrano l'identità del chiamante.

## Tipo di risultato

Il `resultType` campo che identifica il tipo di risultato positivo del protocollo,
come `complete` o `input_required`. Un errore JSON-RPC è una risposta di errore
separata, non un risultato positivo. Scopri di più nella
[lezione sulle funzionalità del protocollo](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Senza stato

Ogni richiesta del protocollo è autonoma, anziché dipendere da una precedente
procedura di inizializzazione o da una sessione del protocollo. Le applicazioni possono comunque gestire
esplicitamente lo stato, per esempio tramite handle autorizzati. Senza stato non
significa che ogni operazione sia ripetibile o sicura da ritentare.

## Richiesta di input

Modalità con cui un server può richiedere ulteriori input dell'utente nell'ambito di una risposta.
L'host presenta la richiesta e raccoglie gli input approvati. Nel protocollo
attuale, si usa lo schema MRTR, non una callback non sollecitata del server.

## Richieste con più round trip (MRTR)

Schema in cui un server restituisce `input_required`, il client ottiene l'
input richiesto e il client ripete l'operazione con le risposte agli input
e uno stato opaco della richiesta. La nuova richiesta deve comunque essere autorizzata.
Consulta la [definizione ufficiale di MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Estensione

Aggiunta facoltativa a MCP che richiede un supporto esplicito delle funzionalità.
Le estensioni non sono automaticamente disponibili in tutti gli host o server.
Tra gli esempi figurano Tasks e MCP Apps; consulta la
[panoramica della specifica](https://modelcontextprotocol.io/specification/2026-07-28).

## Attività

Nell'estensione facoltativa Tasks, operazione di lunga durata rappresentata da un
handle che un client può usare per controllarne l'avanzamento e recuperare l'esito.
Non coincide con una normale chiamata a uno strumento o con un esercizio del corso.
Leggi i [concetti fondamentali](../01-CoreConcepts/README.md) prima di usare l'estensione.

## Autenticazione

Verifica di chi o che cosa sta effettuando una richiesta. Per esempio, la convalida di una credenziale
può accertare l'identità del chiamante. È diverso dal decidere quale
operazione specifica tale identità possa eseguire.

## Autorizzazione

Decisione su ciò a cui un chiamante autenticato può accedere o su ciò che può fare. Applicala a ogni
operazione e risorsa richiesta, non soltanto al momento della connessione.
Inizia con la [sicurezza di MCP](../02-Security/README.md).

## OAuth

Framework per l'accesso delegato tramite token di accesso. Nel flusso di
autorizzazione HTTP di MCP, il server MCP è un server di risorse protette e il client MCP
ottiene token da un server di autorizzazione. OAuth da solo non è un protocollo di
accesso degli utenti; OpenID Connect aggiunge un livello di identità.
Consulta [l'autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e l' [esercizio su OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token di accesso

Credenziale presentata a un servizio protetto. Un server deve convalidare il
token, verificandone l'emittente, il destinatario previsto, la scadenza e le
autorizzazioni applicabili. Non registrare mai i token nei log né inoltrare come scorciatoia
a un altro servizio un token destinato a un servizio specifico.

## Ambito

Autorizzazione denominata richiesta o concessa tramite un flusso di autorizzazione.
Un ambito limita l'accesso, ma non sostituisce i controlli sui dati o sulle
operazioni specifiche. Richiedi solo le autorizzazioni necessarie.

## Chiave di prova per lo scambio del codice (PKCE)

Protezione OAuth che vincola lo scambio del codice di autorizzazione a un segreto
generato dal client, detto verificatore del codice. La richiesta di autorizzazione invia
una sfida derivata; la richiesta del token dimostra la conoscenza del verificatore.
L'autorizzazione MCP usa il metodo di sfida S256.

## JSON Web Token (JWT)

Formato per rappresentare attestazioni, spesso usato per i token di accesso. Un JWT firmato
non è attendibile solo perché può essere decodificato: prima di accettarlo, verifica la firma, l'emittente,
il destinatario, la scadenza e le autorizzazioni applicabili.
Consulta [l'autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md).

## Documento di metadati dell'ID client (CIMD)

Documento di metadati OAuth del client recuperato tramite un URL HTTPS usato come ID client.
Il server di autorizzazione convalida il documento e i relativi URI di reindirizzamento
registrati. Il documento descrive un client, ma non concede l'accesso ai dati.
Consulta [l'autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Registrazione dinamica del client (DCR)

Meccanismo OAuth per registrare un client in modo programmatico. DCR è deprecato
in MCP 2026-07-28; le nuove integrazioni dovrebbero usare i documenti di metadati dell'ID client
oppure la preregistrazione, a seconda dei casi. L'
[esempio di confronto](../02-Security/samples/cimd-dcr-auth/README.md)
mantiene un percorso legacy a scopo didattico, non come impostazione predefinita per i nuovi progetti.

## Prompt injection

Contenuto non attendibile che tenta di distogliere un modello o un'applicazione
dalle istruzioni previste. Una pagina recuperata o il risultato di uno strumento possono contenere tale
contenuto. Tratta il testo esterno come dati e applica le autorizzazioni al di fuori del modello.
Esplora i [controlli di sicurezza](../02-Security/mcp-security-controls.md).

## Annotazione dello strumento

Suggerimenti nei metadati di uno strumento, come `readOnlyHint`, `destructiveHint`, oppure
`idempotentHint`. I suggerimenti aiutano un client a spiegare o gestire le chiamate; non sono
misure di sicurezza né prove che uno strumento sia sicuro.

## Paginazione

Restituzione di una porzione limitata di un elenco con un cursore per la pagina successiva.
Limita le dimensioni della risposta e consente ai client di recuperare il resto in modo controllato.
Prova la [paginazione](../04-PracticalImplementation/pagination/README.md).

## Generazione aumentata dal recupero (RAG)

Un modello applicativo che recupera informazioni pertinenti e le fornisce a
un modello prima di generare una risposta. MCP può esporre strumenti o dati per il recupero,
ma non definisce né garantisce la qualità di una pipeline RAG.
Esplora i [laboratori su database e RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Una rappresentazione numerica dei contenuti, usata per operazioni come la ricerca
per similarità. La similarità non prova che un risultato sia corretto o che sia consentito accedervi.
Prova la [ricerca semantica](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Una funzionalità MCP deprecata per descrivere posizioni pertinenti nel filesystem.
Roots forniva informazioni, ma non costituiva un limite di controllo degli accessi. Per i nuovi progetti, passa
i percorsi approvati tramite argomenti degli strumenti, URI delle risorse o configurazione del server,
e applica i controlli di accesso in modo indipendente.

## Sampling

Una funzionalità MCP deprecata tramite la quale un server poteva richiedere al client di generare
contenuti con un modello. Ciò non significa che la normale generazione con modelli sia deprecata.
Per le nuove integrazioni lato server, usa un'API del provider di modelli esplicitamente autorizzata;
vedi [generazione diretta tramite provider](../05-AdvancedTopics/mcp-sampling/README.md).
Il registro ufficiale delle [deprecazioni](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
distingue le funzionalità deprecate da quelle rimosse.

## Foundry Toolkit

Microsoft Foundry Toolkit per Visual Studio Code: un'estensione per creare
e testare agenti, modelli e server MCP nell'editor. È uno strumento di
sviluppo, non un endpoint MCP, anche se può generare codice iniziale
per un [Foundry Toolbox](#foundry-toolbox). Non è un [MCP bridge](#mcp-bridge).
Prova la [lezione su Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
oppure leggi la [panoramica Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Un endpoint MCP gestito in un progetto Microsoft Foundry. Fornisce agli agenti un unico
endpoint per numerosi strumenti, come server MCP, OpenAPI, A2A e ricerca sul Web,
e richiede risorse Azure (a pagamento). Uno strumento contrassegnato come `require_approval=always`
non impedisce `tools/call`; il codice dell'agente deve prima chiedere all'utente.
La compatibilità con MCP 2026-07-28 non è stata testata
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Confronta [Foundry Toolkit](#foundry-toolkit) e [MCP bridge](#mcp-bridge), oppure
leggi la [panoramica di Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

In questo corso, il codice host offre gli strumenti di un server MCP a un agente Foundry
come strumenti funzione. L'host verifica una lista di elementi consentiti, ti chiede di approvare ogni
chiamata, la esegue con un client MCP e restituisce il risultato. È un modello
didattico, non un prodotto Microsoft, e differisce da
[Foundry Toolbox](#foundry-toolbox) e [Foundry Toolkit](#foundry-toolkit).
Vedi [la lezione 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
e [le chiamate di funzione di Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Continua ad approfondire

Torna al [percorso di apprendimento in cinque fasi](../study_guide.md#five-stage-learning-path)
oppure [i concetti fondamentali](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->