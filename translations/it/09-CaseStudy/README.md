# MCP in azione: casi di studio reali

[![MCP in azione: casi di studio reali](../../../translated_images/it/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

Il Model Context Protocol (MCP) sta trasformando il modo in cui le applicazioni di IA interagiscono con dati, strumenti e servizi. Questa sezione presenta casi di studio reali che illustrano applicazioni pratiche di MCP in diversi scenari aziendali.

## Panoramica

Questa sezione presenta esempi concreti di implementazioni MCP e mostra come le organizzazioni sfruttano questo protocollo per risolvere sfide aziendali complesse. Esaminando questi casi di studio, scoprirai la versatilità, la scalabilità e i vantaggi pratici di MCP in scenari reali.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
I server esterni potrebbero supportare una revisione diversa; verifica la compatibilità
prima di connetterti. L’esempio della documentazione locale supporta la revisione prevista.

## Il tuo percorso tra i casi

Dopo il [modulo 8](../08-BestPractices/README.md), inizia dal caso della
[documentazione](./docs-mcp/README.md): l’esercitazione offline richiede Python
ma non un account cloud. Poi scegli un caso che ti interessa. Gli altri casi
sono principalmente analisi progettuali; i relativi flussi di lavoro dal vivo, facoltativi, richiedono
servizi esterni e potrebbero comportare costi.

| Caso | Cosa imparerai a fare | Livello e durata |
|---|---|---|
| [Recupero della documentazione](./docs-mcp/README.md) | Esegui un client locale e confronta i risultati offline con la documentazione online. | Intermedio, 45–90 minuti |
| [Agenti di viaggio](./travelagentsample.md) | Segui una richiesta attraverso un’applicazione e gli strumenti MCP. | Intermedio, 20–40 minuti |
| [Azure DevOps e YouTube](./UpdateADOItemsFromYT.md) | Progetta un aggiornamento approvato e verificato rispetto alla revisione. | Intermedio, 20–40 minuti |
| [API Management](./apimsample.md) | Esponi un’operazione REST come strumento e valuta i controlli di accesso. | Intermedio, 20–40 minuti |
| [Pubblicazione sui social](./publora-social-publishing.md) | Progetta misure di sicurezza per uno strumento che modifica dati esterni. | Intermedio, 20–40 minuti |
| [Directory MCP di GitHub](#7-github-mcp-registry--accelerating-agentic-integration) | Valuta un’integrazione prima di fidarti. | Intermedio, 20–40 minuti |

Le stime non includono installazione, download, configurazione dell’account e
provisioning del cloud. L’indice serve per orientarsi, non è un’ulteriore lezione a tempo.
Prima di iniziare, completa le esercitazioni fondamentali su server e client nel
[modulo 3](../03-GettingStarted/README.md) e consulta la sezione
[sicurezza](../02-Security/README.md). Un *host MCP* è l’applicazione che
usa un client MCP per comunicare con un server; uno *strumento* è un’operazione che il
server espone. Consulta i [concetti fondamentali](../01-CoreConcepts/README.md) per ripassare.

## Obiettivi di apprendimento principali

Esaminando questi casi di studio, potrai:

- Capire come applicare MCP per risolvere problemi aziendali specifici
- Conoscere diversi modelli di integrazione e approcci architetturali
- Riconoscere le migliori pratiche per implementare MCP negli ambienti aziendali
- Comprendere le sfide e le soluzioni incontrate nelle implementazioni reali
- Individuare opportunità per applicare modelli analoghi ai tuoi progetti

## Casi di studio in evidenza

### 1. [Agenti di viaggio Azure AI – Implementazione di riferimento](./travelagentsample.md)

Segui una richiesta di viaggio attraverso un orchestratore applicativo e strumenti MCP
ospitati in modo indipendente. L’orchestratore coordina gli agenti; MCP definisce il
confine client-server degli strumenti.

### 2. [Aggiornamento di elementi di Azure DevOps usando dati di YouTube](./UpdateADOItemsFromYT.md)

Pianifica un aggiornamento approvato di un elemento di lavoro di Azure DevOps usando il numero di visualizzazioni di un video YouTube
Prima di qualsiasi scrittura, verifica la fonte, il conteggio, il timestamp e la revisione dell’elemento.

### 3. [Recupero della documentazione in tempo reale con MCP](./docs-mcp/README.md)

Esegui un client Python con un server locale di documentazione selezionata. Facoltativamente,
confronta il risultato con una ricerca live su Microsoft Learn usando una modalità esplicita di
compatibilità legacy.

### 4. [Generatore interattivo di piani di studio con MCP](./docs-mcp/README.md)

Nello stesso caso sulla documentazione, inserisci un argomento e una durata per creare sezioni settimanali a partire dai risultati della ricerca.
L’output non è una risposta generata da un LLM né un programma di certificazione
verificato.

### 5. [Documentazione nell’editor con un server MCP in VS Code](./docs-mcp/README.md)

Lo stesso caso sulla documentazione include una procedura facoltativa per VS Code. Configura
il server remoto, richiedi una ricerca in sola lettura e controlla le fonti.

### 6. [Creazione di un server MCP APIM](./apimsample.md)

Scegli un’operazione API da esporre come strumento e valuta i controlli di accesso.
Una procedura facoltativa utilizza Azure API Management (APIM), che potrebbe comportare dei costi.

### 7. [Registro MCP di GitHub — accelerare l’integrazione agentica](https://github.com/mcp)

La directory MCP di GitHub ti aiuta a trovare integrazioni di server.

#### Panoramica
I server connettono le applicazioni a strumenti e dati esterni. Una directory può aiutarti
a trovare possibili opzioni, ma non ne garantisce la sicurezza né la compatibilità.

#### Descrizione del problema
I server differiscono per editore, autorizzazioni, qualità e versione del protocollo supportata.
Prima di connetterti a un’integrazione sconosciuta, devi esaminarla.

#### Architettura della soluzione
Esamina la scheda e le istruzioni di configurazione e le fonti dell’editore. Verifica
le autorizzazioni richieste e la compatibilità con il tuo client prima di connetterti.

#### Vantaggi potenziali
Le schede possono facilitare la consultazione dei dettagli di configurazione. Sono punti
di partenza per una valutazione, non attestazioni di affidabilità.

#### Valore strategico
Registra la versione e le autorizzazioni che hai esaminato, in modo che un’altra persona possa
ripetere la valutazione.

#### Prova: valuta una scheda

Apri la [directory MCP di GitHub](https://github.com/mcp), scegli una scheda
e annota l’editore, il repository sorgente, le autorizzazioni richieste e la
versione del protocollo indicata nella documentazione. Per questa esercitazione, non installarla. Se una di queste
informazioni manca, contrassegnala come sconosciuta ed esamina la documentazione dell’editore
prima di connetterti. Una scheda nella directory aiuta a individuare le opzioni, ma non
dimostra che un server sia sicuro o supporti una specifica revisione del protocollo.

### 8. [Pubblicare sui social network da un agente](./publora-social-publishing.md)

Questo caso di studio esamina un **server MCP remoto con capacità di scrittura** — ovvero uno i cui strumenti
possono eseguire azioni esterne — usando la pubblicazione sui social come esempio pratico. Esamina
una bozza, l’approvazione umana e la programmazione senza richiedere la pubblicazione di un post reale.

Valuta l’autorizzazione, l’approvazione umana, i tentativi ripetuti sicuri e i test isolati.
Le annotazioni degli strumenti sono indicazioni, non meccanismi di applicazione delle autorizzazioni.

## Conclusione

Questi casi mostrano diversi usi di MCP: leggere la documentazione, collegare
API esistenti e coordinare attività che potrebbero modificare dati esterni. Usa i
modelli come punti di partenza, non come certificazioni di idoneità alla produzione.
Verifica la revisione del protocollo selezionata, l’SDK, il comportamento del provider e le autorizzazioni
nell’ambiente in cui intendi eseguire ogni integrazione.

## Risorse aggiuntive

- [Repository GitHub di Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Strumento MCP di Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Strumento MCP di Playwright](https://github.com/microsoft/playwright-mcp)
- [Server MCP di Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Registro MCP di GitHub — accelerare l’integrazione agentica](https://github.com/mcp)
- [Esempi della community MCP](https://github.com/microsoft/mcp)

## Verifica la tua comprensione

Scegli un caso e spiega quale applicazione coordina il lavoro, quale
operazione è uno strumento MCP e di quale autorizzazione ha bisogno. Per esempio, nel caso della
documentazione, il client Python chiama uno strumento di ricerca in sola lettura; il
server non coordina il piano di studio.

## Prossimi passi

- Precedente: [Modulo 8: Migliori pratiche](../08-BestPractices/README.md)
- Inizia: [Recupero della documentazione](./docs-mcp/README.md)
- Dopo i casi: [Modulo 5: Argomenti avanzati](../05-AdvancedTopics/README.md)
- Laboratorio facoltativo successivo: [Modulo 10: Flussi di lavoro di IA](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->