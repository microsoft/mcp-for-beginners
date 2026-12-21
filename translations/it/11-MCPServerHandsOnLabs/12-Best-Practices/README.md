# Procedure consigliate e ottimizzazione

Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector facoltativo **2.18.0**.
Completa la [soluzione condivisa](../solution/README.md) prima del progetto finale.
Dedica 45–90 minuti, esclusi configurazione e provisioning. Prima, ripassa i
laboratori precedenti. Le attività live di retrieval, database, packaging e cloud richiedono
le rispettive dipendenze facoltative.

## Obiettivi di apprendimento

- Applicare ottimizzazioni delle prestazioni basate su misurazioni.
- Rafforzare i confini dell'applicazione, dell'identità, della rete e del database.
- Progettare modelli di deployment scalabili.
- Definire procedure di monitoraggio, manutenzione e ripristino.
- Controllare i costi senza nascondere gli errori.
- Contribuire alla community MCP con miglioramenti riproducibili.

## Ottimizzare sulla base di evidenze

Mantieni intatti i confini delle query denominate e dei tenant durante la messa a punto. Inizia con
i piani delle query, l'attesa sul pool e la latenza del provider, usando un dataset noto. Mantieni esattamente gli stessi
risultati e l'isolamento dei tenant quando confronti una modifica a un indice, a una cache o al ranking.

Non disabilitare globalmente le scansioni sequenziali, impostare opzioni privilegiate del server durante i normali
prelievi dal pool né aumentare i limiti del pool basandoti solo sul numero di CPU. Considera
ogni replica, processo di acquisizione, attività di manutenzione e quota downstream.
Timeout e annullamenti devono eseguire il rollback e rilasciare le connessioni.

La cache introduce un nuovo confine dei dati. Definisci la chiave dei risultati in base a tenant, identità rilevante per l'autorizzazione,
versione della policy, argomenti della query e versione del modello/e del/corpus, se applicabile.
Limita le dimensioni e la durata della cache. Le revoche e gli aggiornamenti dei dati richiedono l'invalidazione.
L'app didattica evita intenzionalmente una cache dei risultati a livello globale del/processo per gli embedding,
così nessuna cache nascosta può esporre i risultati di un archivio a un altro.

## Mantieni integro il modello di sicurezza

Consulta il [laboratorio sulla sicurezza](../02-Security/README.md) prima di esporre qualsiasi endpoint di rete. Una checklist per la produzione include metadati OAuth aggiornati
e la convalida delle risposte dell'issuer/PKCE/indicatori della risorsa
esatti, controlli dell'audience, nessun inoltro dei token, protezione Host
e Origin/e protezione DNS/, SQL parametrizzato,
chiavi sicure per i tenant e test negativi RLS reali.

Nessun argomento di uno strumento del modello/autorizza l'accesso a un archivio. Un handle di continuazione deve essere
esplicito, associato al chiamante, circoscritto, con scadenza e revocabile; l'autorizzazione va
ricontrollata a ogni uso. Non trasformare mai requestState, il discovery, un'impostazione del database
o una connessione persistente in una credenziale d'identità.

Mantieni separate le identità di runtime, acquisizione, migrazione, backup e deployment.
Ruota le credenziali seguendo il flusso di lavoro approvato dagli operatori e verifica che le vecchie
credenziali e i vecchi/handle non funzionino più. Non ruotare credenziali reali né indebolire
le impostazioni di sicurezza nel comando di test predefinito di un tutorial.

## Pianifica operazioni affidabili

Distribuisci artefatti immutabili insieme alla revisione del codice sorgente, alla risoluzione delle dipendenze,
alle evidenze dei test eseguiti e alle lacune note. Dopo gli aggiornamenti dell'SDK, verifica di nuovo il comportamento del protocollo:
discovery, tipi di risultato obbligatori, errori di versione, MRTR e metadati delle richieste
sono comportamenti osservabili, non semplici caselle da spuntare per la versione del pacchetto.

Mantieni un backup verificato e una/procedura documentata per il ripristino, un piano di failover e un artefatto di rollback,
un responsabile reperibile, una policy di conservazione e una policy di retry con limiti definiti. Prevedi i costi di log,
storage del database,/indici, embedding, rete e capacità inattiva. Un errore del provider
non autorizza a restituire embedding inventati né a dichiarare che il risultato è vuoto ma
riuscito.

Il deployment cloud, l'interoperabilità con gli host e gli obiettivi a livello di servizio richiedono
verifiche nell'ambiente corrispondente.

## Valutazione finale

| Attività | Evidenze di accettazione |
| --- | --- |
| Avviare il client ufficiale | Discovery attuale e report strutturato con i totali previsti dei dati seed |
| Dimostrare MRTR | Round di domande senza operazioni sul DB; esiti di accettazione e annullamento |
| Rifiutare l'accesso a un archivio non autorizzato | Nessuna chiamata al provider del/repository e un errore esplicito |
| Verificare il binding SQL e il/contesto | Test offline del contratto e test RLS reale con pool a una connessione |
| Confrontare il retrieval | Risultati semantici/e ibridi autorizzati e un insieme di pertinenza misurato usando embedding reali |
| Ottimizzare una query | Piani prima e/dopo, stessa correttezza, dati di latenza realistici |
| Preparare il pacchetto dell'app | Contenuti dell'immagine verificati, runtime non-root, nessuna credenziale incorporata |
| Progettare il deployment remoto | Token testato, confini/dell'Origin e/del tenant verificati prima dell'esposizione all'ingress |
| Mettere in pratica le procedure operative | Esito del ripristino, criteri di rollback, responsabile degli alert e telemetria anonimizzata |

Completa ogni verifica applicabile prima di considerare concluso il progetto finale.
Il solo superamento della suite offline non dimostra il comportamento live del database/e del cloud
né la preparazione alla produzione.

## Contribuisci responsabilmente

Invia modifiche accompagnate da una riproduzione minima, dalla versione corrente dell'SDK, dalla revisione esplicita della/specifica e da
comandi di test e dalla fonte di ogni esempio. Usa la
[guida ai contributi](../../CONTRIBUTING.md) e la
[policy di sicurezza](../../SECURITY.md) del repository per scegliere il canale di segnalazione appropriato.

Per approfondire, aggiungi un report aziendale circoscritto oppure valuta una strategia di
retrieval diversa. Non ampliare il server per consentire SQL arbitrario solo per rendere
la demo più flessibile.

## Cosa hai imparato

Il percorso completo combina le funzionalità MCP attuali, un'autorità esplicita, un modello di database coerente,
adattatori di retrieval reali e operazioni basate su evidenze.
[Precedente: monitoraggio](../11-Monitoring/README.md) |
[Successivo: modulo 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->