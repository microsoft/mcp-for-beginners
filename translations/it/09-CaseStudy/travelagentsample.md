# Caso di studio: Azure AI Travel Agents

## Panoramica

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
è un'applicazione di riferimento multi-agente. Il suo orchestratore interpreta una
richiesta di viaggio e richiama strumenti specializzati tramite client MCP. MCP standardizza queste
interazioni con gli strumenti; non orchestra di per sé gli agenti né archivia le conversazioni.

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Durata:** 20–40 minuti, esclusi la configurazione, i download
e il provisioning del cloud. Completa prima il [caso di studio sulla documentazione](./docs-mcp/README.md)
Questa analisi richiede un browser e il codice sorgente collegato; l'esecuzione
dell'applicazione è facoltativa.

Un *orchestratore* è codice applicativo che coordina le fasi. Un client MCP
connette l'applicazione a un server, che espone operazioni chiamate strumenti.

Questa descrizione segue il
[README upstream alla revisione c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
esaminato il 3 dicembre 2026. La compatibilità dell'applicazione esterna con
MCP 2026-07-28 non è stata verificata in questa sede. Una descrizione dell'architettura non dimostra il
supporto del protocollo né la prontezza per la produzione.

## Obiettivi di apprendimento

- Distinguere l'orchestrazione dell'applicazione dall'accesso agli strumenti MCP.
- Seguire una richiesta dell'utente attraverso servizi specializzati e fino all'interfaccia utente.
- Confrontare i framework di orchestrazione mantenendo coerente il confine degli strumenti.
- Individuare dove rientrano distribuzione, identità, inferenza del modello e osservabilità.

## Architettura

![Interfaccia utente dell'applicazione di viaggio, orchestratori e server degli strumenti MCP ospitati in modo indipendente](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

L'applicazione upstream documenta tre opzioni autonome di orchestrazione:
**LangChain.js**, **LlamaIndex.TS**, e **Microsoft Agent Framework**. Ciascun
orchestratore coordina agenti e client MCP. I server MCP sono implementati
indipendentemente in Python, Node.js, Java e .NET.

Le responsabilità documentate degli agenti sono:

| Componente | Responsabilità |
|---|---|
| Comprensione della richiesta del cliente | Estrarre le preferenze di viaggio dalla richiesta dell'utente. |
| Consigli sulla destinazione | Suggerire destinazioni in base a tali preferenze. |
| Pianificazione dell'itinerario | Comporre un itinerario e un piano di viaggio. |
| Echo Ping | Fornire un piccolo esempio di server MCP per i controlli di connettività. |

I container supportano la distribuzione in Azure Container Apps. Il README upstream
descrive anche la strumentazione OpenTelemetry e Aspire Dashboard. L'orchestratore,
il provider del modello e i server MCP sono elementi distinti: modificare un
endpoint del modello non richiede necessariamente di modificare lo schema di input di uno strumento.

Non dare per scontato che ogni distribuzione includa Azure AI Search, che un server MCP
gestisca la conversazione o che i controlli di identità siano abilitati solo
perché l'applicazione viene eseguita in Azure. Esamina la variante upstream scelta
e la configurazione di distribuzione per verificare queste proprietà.

## Segui una richiesta di viaggio

Considera la richiesta: «Pianifica una visita di tre giorni a Parigi con musei e trasporti pubblici
».

1. L'interfaccia utente invia la richiesta all'orchestratore applicativo selezionato.
2. Il componente di comprensione della richiesta estrae la destinazione, la durata e le
   preferenze. L'host conserva l'eventuale stato della conversazione di cui ha bisogno.
3. L'orchestratore usa i client MCP per richiamare gli strumenti appropriati per la destinazione e
   l'itinerario. Ogni server convalida autonomamente gli argomenti dei propri strumenti.
4. L'orchestratore combina i risultati degli strumenti con l'output del modello e restituisce un piano
   all'interfaccia utente.
5. L'osservabilità registra le singole chiamate, in modo che gli errori possano essere
   distinti da una raccomandazione incompleta o non supportata.

Questa è una traccia concettuale dei componenti documentati, non un'esecuzione
registrata. Le raccomandazioni di viaggio non sono prenotazioni confermate. Qualsiasi estensione
che effettui prenotazioni o pagamenti richiede un'approvazione esplicita e un'autorizzazione lato server;
le annotazioni degli strumenti sono indicazioni, non meccanismi di applicazione dei permessi.

## Analisi pratica

Segui le istruzioni upstream per la
[configurazione e l'architettura](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
della revisione scelta, invece di copiare un vecchio script di distribuzione.

1. Nel README collegato, trova il diagramma dell'architettura e seleziona un
   orchestratore. Individua nel diagramma l'interfaccia utente, l'orchestratore e i server degli strumenti.
2. Registra il percorso della richiesta su Parigi dall'utente al servizio di itinerari
   e ritorno. Confrontalo con [la traccia concettuale precedente](#follow-a-travel-request).
3. Facoltativo: esamina l'implementazione scelta per seguire lo schema e l'implementazione di uno strumento.
   Registra input, output, origini dei dati e condizioni di errore.
4. Se lo esegui nel tuo ambiente, verifica la revisione effettiva del protocollo.
   Per MCP 2026-07-28, invia una richiesta con la `2026-07-28` versione in
   `_meta` (ad esempio `server/discover`, quindi controlla `supportedVersions`),
   poi elenca e richiama uno strumento di sola lettura. Un `initialize` handshake funzionante dimostra
   solo l'interoperabilità legacy, non il supporto al protocollo attuale.
5. Confronta lo stesso confine degli strumenti in un'altra variante di orchestrazione. Separa
   lo stato specifico del framework dai messaggi del protocollo e dalla logica aziendale.

L'anteprima locale upstream usa Docker Model Runner e un modello di grandi dimensioni; non
fa parte della suite di test Python offline di questo modulo. La distribuzione Azure può creare
risorse a pagamento. Esamina i prerequisiti, le stime dei costi, le impostazioni di identità
e le istruzioni di pulizia prima di eseguirla.

Se il percorso di origine è cambiato, usa il README fissato sopra invece di supporre
che il ramo più recente sia identico. Se un modello locale o un container non si avvia,
controlla i prerequisiti e i log upstream; l'esercizio sul diagramma non
richiede una distribuzione.

## Verifica la tua comprensione

Quale componente coordina gli agenti? L'orchestratore; MCP trasporta
le richieste degli strumenti tra client e server. Una raccomandazione non è una prenotazione confermata.
Per uno strumento di prenotazione, richiedi un'approvazione esplicita e applica l'autorizzazione sul
server, non soltanto nel prompt.

## Modelli riutilizzabili

Mantieni l'orchestrazione nell'applicazione, esponi interfacce degli strumenti circoscritte e
convalida i dati al confine del server. Usa identità e autorizzazione per ogni richiesta
per gli strumenti HTTP protetti, invece di affidarti a una connessione precedente o a un
identificatore di sessione. Preferisci il
[flusso di autorizzazione MCP attuale](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
per i server remoti protetti; recupera le credenziali stdio dall'ambiente.

Queste sono raccomandazioni di progettazione per la tua implementazione, non affermazioni secondo cui
ogni variante upstream le implementi già.

## Riferimenti

- [Codice sorgente di Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionamento di MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Client della documentazione MCP moderna locale](./docs-mcp/solution/python/README.md)

## Prossimi passi

- Precedente: [Recupero della documentazione](./docs-mcp/README.md)
- Caso facoltativo successivo: [Aggiornamento degli elementi di Azure DevOps da YouTube](./UpdateADOItemsFromYT.md)
- Torna a: [Panoramica dei casi di studio](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->