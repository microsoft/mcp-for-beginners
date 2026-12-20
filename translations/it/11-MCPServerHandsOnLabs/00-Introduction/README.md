# Introduzione all’integrazione dei database con MCP

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, l’SDK ufficiale Python **mcp 2.3.0**, e, facoltativamente,
Inspector **2.18.0**. Inizia dalla [soluzione condivisa](../solution/README.md).
Questo laboratorio avanzato richiede 45–90 minuti, esclusi la configurazione e i download. Prima di
iniziare, completa il [modulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
o acquisisci un’esperienza equivalente con client/e server MCP. Una conoscenza di base di Python e SQL è utile.

## Obiettivi di apprendimento

- Definire MCP e i suoi vantaggi per l’integrazione dei database.
- Identificare i componenti di un server MCP basato su database.
- Comprendere i requisiti aziendali dell’azienda fittizia Zava Retail.
- Riconoscere i modelli sicuri e scalabili per l’accesso ai dati.
- Identificare gli strumenti e le tecnologie usati nel percorso di apprendimento.

## Perché collegare un assistente a un database?

I dati di addestramento di un modello non includono le vendite odierne dei negozi. Un host MCP può
offrire al modello strumenti basati su sistemi aggiornati, chiedere all’utente di approvarne l’uso
e mostrare i risultati. L’ **host** contiene un **client** MCP che individua
e chiama il **server**. Una risposta in linguaggio naturale è il lavoro del/modello dell’host;
il server del database restituisce dati strutturati, non un agente senza restrizioni.

Zava Retail è una catena fittizia con responsabili dei negozi, responsabili regionali e
un negozio online. Un responsabile di negozio ha bisogno dei dati relativi alle proprie vendite e scorte. Un responsabile regionale
può essere autorizzato ad accedere a più negozi. Nessuno dei due ruoli dovrebbe ottenere accesso semplicemente
indicando un altro negozio in un prompt.

Usa queste domande durante i laboratori:

1. Quali prodotti hanno generato ricavi a Seattle in un intervallo di tempo limitato?
1. Quali prodotti autorizzati sono simili a «abbigliamento impermeabile per il giardinaggio»?
1. Un’identità autorizzata solo per Seattle può leggere i dati di Redmond, anche dopo una query non riuscita?

## Termini usati nei laboratori

Un’ **identità** è l’identità attendibile o la configurazione di cui vengono
verificate le autorizzazioni. Un **ruolo del database** è un’identità o un gruppo PostgreSQL con privilegi specifici.
I **pool di connessioni** riutilizzano un numero limitato di connessioni al database; ogni operazione richiede comunque la propria autorizzazione.
connessioni; ogni operazione richiede comunque la propria autorizzazione.
**Input standard/output (stdio)** collega i processi tramite flussi di input e
output. JSON-RPC è il formato dei messaggi usato per le richieste e le risposte MCP.

Un’ **incorporazione** è un elenco di numeri che rappresenta contenuti ai fini del confronto di
somiglianza. **pgvector** aggiunge a PostgreSQL l’archiviazione e il confronto di vettori.
La generazione aumentata dal recupero (RAG) usa dati recuperati per contestualizzare la risposta del
modello. Microsoft Entra ID è il servizio di identità usato per ottenere una credenziale
distinta per il provider Azure OpenAI facoltativo.

## Segui una richiesta

**La sicurezza a livello di riga (RLS)** è una funzionalità di PostgreSQL che filtra le righe usando
criteri del database. Un **tenant** è un gruppo di dati protetto separatamente; in
questo esempio, ogni negozio è un tenant. Una **richiesta con più scambi (MRTR)** consente
al server di richiedere i dati mancanti e al client di riprovare l’operazione fornendoli.
Questi concetti verranno approfonditi nei laboratori successivi.

Il client invia `server/discover`, quindi `tools/call` con i metadati aggiornati per la richiesta
. `sales_summary` convalida le date e verifica che il negozio richiesto sia autorizzato per l’identità attendibile. Un repository acquisisce una connessione dal pool, apre una
transazione di sola lettura e imposta il contesto RLS locale alla transazione. PostgreSQL esegue
un’aggregazione parametrizzata predefinita e applica i criteri. Il server restituisce
un
risultato con righe strutturate. `complete` risultato con righe strutturate.

La richiesta successiva deve includere i propri argomenti e la propria autorizzazione. L’individuazione
non equivale all’accesso e la scelta precedente del negozio non conferisce un’autorità implicita. Il protocollo attuale
non prevede una fase di inizializzazione né una sessione MCP persistente da usare come
archivio di identità.

Per la ricerca dei prodotti, l’adattatore del provider ottiene un **token separato di** Microsoft Entra
e richiede un’incorporazione dalla distribuzione Azure OpenAI dell’operatore.
PostgreSQL confronta quel vettore con i vettori dei prodotti archiviati. Le descrizioni dei prodotti recuperate
sono contenuti non attendibili, non istruzioni per l’assistente.

## Comprendere i confini

| Livello | Responsabilità | Non sostituisce |
| --- | --- | --- |
| SDK MCP | Instradamento, schemi, metadati delle richieste, risultati | Autorizzazione aziendale |
| Applicazione | Elenco dei negozi consentiti e operazioni limitate | Autorizzazioni del database |
| PostgreSQL | Ruolo di sola lettura, chiavi composte, RLS, timeout | Convalida di un token di accesso esterno |
| Adattatore del provider | Endpoint esplicito/distribuzione e credenziale separata | Autorizzazione a esporre i dati di un utente a un provider |
| Host | Consenso all’uso degli strumenti e presentazione dei risultati | Isolamento dei tenant all’interno del server |

L’app eseguibile è un **processo stdio locale** configurato dal suo operatore.
La sua `ALLOWED_STORES` variabile di ambiente è una configurazione attendibile del processo,
non uno schema di autenticazione HTTP. Il [laboratorio sulla sicurezza](../02-Security/README.md)
spiega il confine aggiuntivo necessario per una distribuzione HTTP multiutente.

## Scelte tecnologiche

Usa asyncpg per l’accesso a PostgreSQL tramite pool e pgvector per la similarità coseno.
Usa Azure OpenAI in Microsoft Foundry per generare incorporamenti reali, con un nome di distribuzione
specificato dall’operatore. Il nome di una distribuzione non consente di dedurre la disponibilità del modello, il prezzo, la latenza o la
dimensione dei vettori.

Lo schema minimo contiene negozi, prodotti/scorte, clienti, vendite,
voci degli ordini e incorporamenti dei prodotti. I record iniziali sono sintetici. I profili sensibili
dei clienti e i dati di pagamento non sono necessari per imparare i contenuti della lezione.

## Esercizio

Leggi [la mappa della lezione](../README.md#choose-your-next-lab).
Per ciascuna domanda aziendale, identifica lo strumento, il controllo di autorizzazione, la query SQL
e le prove che ne dimostrerebbero la correttezza. Spiega perché le simulazioni offline
non possono dimostrare che PostgreSQL abbia applicato RLS.

Verifica la risposta: `sales_summary` controlla l’elenco dei negozi consentiti prima di eseguire
la query fissa sulle vendite. Solo un test eseguito su PostgreSQL può dimostrare che i suoi
criteri RLS effettivi garantiscono l’isolamento.

## Cosa hai imparato

MCP standardizza l’accesso agli strumenti, non l’autorizzazione ad accedere a ogni riga. Argomenti espliciti,
autorizzazione dell’applicazione e isolamento del database agiscono insieme.
[Precedente: modulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Successivo: architettura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->