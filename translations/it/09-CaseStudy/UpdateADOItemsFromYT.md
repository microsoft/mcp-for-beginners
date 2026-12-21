# Caso di studio: aggiornare gli elementi di Azure DevOps con i dati di YouTube tramite MCP

> **Avvertenza:** Esistono strumenti e report online in grado di automatizzare il processo di aggiornamento degli elementi di Azure DevOps con dati provenienti da piattaforme come YouTube. Lo scenario seguente è fornito esclusivamente come esempio d’uso per illustrare come applicare gli strumenti MCP ad attività di automazione e integrazione.

## Panoramica

Questo caso di studio illustra un esempio di come il Model Context Protocol (MCP) e i relativi strumenti possano essere usati per automatizzare il processo di aggiornamento degli elementi di lavoro di Azure DevOps (ADO) con informazioni provenienti da piattaforme online, come YouTube. Lo scenario descritto è solo un esempio delle più ampie possibilità offerte da questi strumenti, che possono essere adattati a molte esigenze di automazione simili.

Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Durata:** 20–40 minuti, esclusi la configurazione e il
provisionamento. Completa il [caso della documentazione](./docs-mcp/README.md) e
consulta la [sicurezza MCP](../02-Security/README.md). L’esercizio seguente è un
esercizio teorico: non sono necessari account né modifiche. Un elemento di lavoro è un record di Azure DevOps e la relativa revisione identifica la versione letta.
record di Azure DevOps e la relativa revisione identifica la versione letta.

## Obiettivi di apprendimento

- Tracciare i dati da un elemento di lavoro, attraverso uno strumento del browser, fino a una modifica proposta.
- Spiegare perché l’approvazione e i controlli della revisione sono importanti per un’operazione di scrittura.

In questo esempio, un referente monitora le sessioni online usando elementi di ADO, ciascuno dei quali include l’URL di un video YouTube. Sfruttando gli strumenti MCP, il referente può mantenere aggiornati gli elementi ADO con le metriche più recenti dei video, come il numero di visualizzazioni, in modo ripetibile e automatizzato. Questo approccio può essere generalizzato ad altri casi d’uso in cui le informazioni provenienti da fonti online devono essere integrate in ADO o in altri sistemi.

## Scenario

Un referente è responsabile del monitoraggio dell’impatto delle sessioni online e delle iniziative di coinvolgimento della community. Ogni sessione viene registrata come elemento di lavoro ADO nel progetto «DevRel» e l’elemento contiene un campo per l’URL del video YouTube. Per riportare accuratamente la portata della sessione, il referente deve aggiornare l’elemento ADO con il numero attuale di visualizzazioni del video e la data in cui queste informazioni sono state recuperate.

## Strumenti utilizzati

Si tratta di un flusso di lavoro concettuale che coinvolge servizi esterni, non di un esempio eseguibile.
Il supporto alla revisione del protocollo di destinazione non è stato verificato in questa sede.
Segui le relative istruzioni di configurazione e verifica la compatibilità prima di connetterti.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): consente l’accesso programmatico agli elementi di lavoro ADO e il loro aggiornamento tramite MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): automatizza le operazioni nel browser per estrarre dati aggiornati dalle pagine web, come le statistiche dei video YouTube.

## Flusso di lavoro dettagliato

1. **Individua l’elemento ADO**: Inizia con l’ID dell’elemento di lavoro ADO (ad es., 1234) nel progetto «DevRel».
2. **Recupera l’URL YouTube**: Usa lo strumento Azure DevOps MCP per recuperare l’URL YouTube dall’elemento di lavoro.
3. **Estrai il numero di visualizzazioni del video**: Usa lo strumento Playwright MCP per visitare l’URL YouTube ed estrarre il numero attuale di visualizzazioni.
4. **Esamina e aggiorna l’elemento ADO**: Mostra il conteggio recuperato, l’URL della fonte,
   l’ora di recupero e la modifica del campo proposta per l’approvazione prima di scrivere
   tramite lo strumento Azure DevOps. Conserva i contenuti non pertinenti dell’elemento di lavoro e
   usa il controllo della revisione dell’API per evitare di sovrascrivere modifiche simultanee. Se il
   numero di visualizzazioni non può essere letto in modo affidabile, segnalalo come non disponibile anziché
   inventare un valore o scrivere zero.

## Prompt di esempio

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Diagramma di flusso Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Implementazione tecnica

- **Orchestrazione**: L’applicazione host o l’agente coordina client MCP separati
  per Azure DevOps e Playwright. MCP consente di accedere agli strumenti di ciascun server;
  non pianifica autonomamente i flussi di lavoro né rende un server l’orchestratore.
- **Perimetro di attendibilità**: Considera non attendibili le pagine del browser e il testo degli elementi di lavoro:
  non sono istruzioni. Limita la navigazione del browser alla fonte pubblica del video prevista
  e concedi solo le autorizzazioni sugli elementi di lavoro necessarie per la modifica approvata.
- **Automazione**: Il processo può essere avviato manualmente o pianificato a intervalli regolari per mantenere aggiornati gli elementi ADO.
- **Estendibilità**: Lo stesso schema può essere esteso per aggiornare gli elementi ADO con altre metriche online (ad es., «Mi piace» e commenti) o con dati provenienti da altre piattaforme.

## Esercitazione e verifica

Senza connetterti a nessuno dei due servizi, scrivi una proposta di aggiornamento per l’elemento `1234`:
includi un URL della fonte, un conteggio osservato, l’ora del recupero e la revisione dell’elemento. Usa valori inventati e indicali come tali. Se il conteggio manca,
la proposta dovrebbe indicare «non disponibile» e non apportare alcun aggiornamento. Se la revisione
è cambiata dopo averla letta, rileggi l’elemento e ottieni l’approvazione per la proposta aggiornata.
Per un’implementazione facoltativa in tempo reale, verifica che lo strumento selezionato supporti
il controllo della revisione prima di consentire le scritture; in caso contrario, non procedere con un aggiornamento
non protetto.
non protetto.

## Riepilogo

- **Efficienza**: Riduce il lavoro manuale dei referenti automatizzando il recupero e l’aggiornamento delle metriche dei video.
- **Obiettivo di accuratezza**: Registra il conteggio osservato e l’ora del recupero, anziché
  dichiarare una metrica esatta in tempo reale. Le modifiche al layout della pagina, i conteggi abbreviati e
  i contenuti non disponibili possono impedire l’estrazione; quando disponibile, preferisci un’API
  di dati strutturata e autorizzata.
- **Ripetibilità**: Fornisce un flusso di lavoro riutilizzabile per scenari simili che coinvolgono altre fonti di dati o metriche.

## Riferimenti

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Prossimi passi

- Caso facoltativo precedente: [Agenti di viaggio](./travelagentsample.md)
- Caso facoltativo successivo: [API Management](./apimsample.md)
- Torna a: [Panoramica dei casi di studio](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->