# Strategie di distribuzione

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector opzionale **2.18.0**.
Questa fase crea il pacchetto dell’ [app locale condivisa](../solution/README.md), quindi
definisce un esercizio separato di accettazione della distribuzione remota.
Dedica 45–90 minuti, esclusi configurazione e provisioning. Leggi prima
[i test](../08-Testing/README.md) . Per creare l’immagine opzionale serve
Docker; l’accesso a un database reale richiede il lab 04. La distribuzione remota è un
esercizio di progettazione che richiede implementazione aggiuntiva e risorse Azure approvate.

## Obiettivi di apprendimento

- Crea il pacchetto del server con una build di container multi-stage.
- Pianifica la distribuzione su Azure Container Apps con networking sicuro.
- Configura la disponibilità e il ripristino di PostgreSQL.
- Progetta pipeline di distribuzione e gate di promozione.
- Esegui lo scaling in base ai limiti delle risorse misurati.
- Monitora le distribuzioni e metti in pratica il rollback.

## Crea il pacchetto dell’app stdio

Leggi [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) e
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). La build usa CPython 3.13.17,
installa le dipendenze dirette bloccate in un ambiente virtuale nella fase di build
e copia solo il codice sorgente necessario in fase di esecuzione nell’immagine finale non-root. Esclude `.env`,
i file di test, le cache e l’ambiente virtuale locale.

Da `solution`, su una macchina in cui hai scelto di installare Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Il secondo comando avvia un processo stdio in attesa di un client MCP. Non
pubblica una porta né crea un servizio HTTP. Fai avviare il processo da un host compatibile
`docker run --rm --interactive` con l’inoltro delle variabili d’ambiente oppure inviagli richieste
tramite un client di test. Non usare uno pseudo-TTY, che può corrompere l’inquadramento stdio.

La route del database deve essere raggiungibile **dal container**; container
`localhost` non è il listener PostgreSQL dell’host. Usa una connessione privata approvata
e una configurazione TLS adeguata. Non esporre un database condiviso su
tutte le interfacce solo per far funzionare l’esempio.

vendite/schema/Gli strumenti di integrità non richiedono credenziali del provider. La ricerca nel container
richiede inoltre una credenziale Entra non interattiva approvata oppure un’identità gestita su un host idoneo. L’accesso
Azure CLI dell’host di uno sviluppatore non è automaticamente disponibile nell’immagine.
Non incorporare mai le credenziali nei layer.

Crea, esegui e analizza il container nel tuo ambiente. Un Dockerfile sintatticamente valido
non dimostra che l’immagine di base, le wheel binarie o la rete del container
funzionino su tutte le piattaforme.

## Progetta una distribuzione remota su Container Apps

Azure Container Apps si aspetta un carico di lavoro con un listener/in ingresso; un processo stdio
non è un server di rete. Non distribuire questa immagine dietro un ingresso pubblico e
definirla un endpoint MCP funzionante. **L’ingresso** è la route attraverso cui le richieste di rete
entrano in un servizio; un **listener** accetta tali richieste su una porta.

Per l’esercizio di estensione remota, implementa e testa prima il
[confine di autorizzazione HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Usa l’app Streamable HTTP stateless corrente dell’SDK ufficiale con un’identità associata all’ambito della richiesta. Mantieni pubblici i metadati di autorizzazione come richiesto, proteggi le route degli strumenti
e convalida Host
e Origin al livello appropriato. Non usare l’affinità di connessione,/un cookie di sessione o un tenant globale all’istanza per veicolare l’autorizzazione.
Usando strumenti Azure approvati e un modello di infrastruttura revisionato:

Seleziona la sottoscrizione

1. il gruppo di risorse, l’area, la rete privata,/il registro e il budget previsti. Esamina le modifiche proposte prima di creare le risorse.
   Crea
1. e analizza un’immagine per l’estensione HTTP autenticata; registra il suo/digest immutabile, la risoluzione delle dipendenze, la revisione del codice sorgente e le evidenze del protocollo.
   Esegui il provisioning di PostgreSQL Flexible Server usando connettività privata e TLS,
1. abilita una versione approvata dell’estensione pgvector e separa le identità di provisioning,
   acquisizione dei dati e runtime di sola lettura.
   Configura l’identità gestita per l’accesso ad Azure OpenAI e i riferimenti ai segreti per
1. le eventuali credenziali rimanenti. Non archiviare stringhe di connessione nel controllo del codice sorgente.
   Configura il listener di Container Apps
1. la porta di destinazione, i criteri di ingresso espliciti,/i timeout delle richieste, i limiti delle risorse e i metadati del server di autorizzazione.
   Distribuisci in un ambiente di staging con accesso limitato ed esegui test del protocollo, dei token,
1. di Origin
   e Host, dell’isolamento dei tenant, dell’annullamento e degli errori delle dipendenze./Promuovi solo dopo aver superato questi controlli; conserva la configurazione dell’immagine
1. precedente/per il rollback. Rimuovi le risorse dell’esercizio non utilizzate seguendo la procedura approvata.
   Si tratta di attività guidate da un operatore, non di comandi di provisioning eseguiti né di un

modello di infrastruttura pronto per la produzione. I test predefiniti del lab non creano
risorse Azure né distribuzioni a pagamento.
Definisci limiti di scaling e disponibilità

## Dimensiona le connessioni potenziali totali come

numero di repliche per il limite massimo del pool **lasciando margine per amministrazione, migrazioni e acquisizione dei dati. Esegui lo scaling in base**,
al lavoro concorrente misurato, all’attesa nel pool, alla latenza e alla quota del provider, non
solo al numero di CPU. Evita tempeste di nuovi tentativi dopo la limitazione del provider o il failover del database.
Abilita l’alta disponibilità PostgreSQL richiesta dall’organizzazione

HA (il ripristino a un momento specifico,),
la finestra di manutenzione e la conservazione dei backup. Verifica il ripristino e il failover in base
al livello di servizio effettivo; l’alta disponibilità non garantisce la correttezza dell’applicazione.
Anche le transazioni applicative di sola lettura richiedono criteri sicuri per i nuovi tentativi e
l’annullamento.
Definisci una pipeline di distribuzione

## Usa CI per installare

e testare l’app, analizzare la configurazione SQL,/creare e analizzare l’/immagine e pubblicare un artefatto immutabile. Mantieni la distribuzione in una fase protetta
con approvazione esplicita dell’ambiente, identità con ambito limitato e criteri di rollback.
Non passare segreti protetti a job che eseguono codice non attendibile.
Dopo la distribuzione, monitora il tasso di errori degli strumenti, la latenza p95, l’attesa nel pool del database,

la limitazione del provider e i rifiuti dovuti all’isolamento dello store. Verifica di nuovo la revisione del protocollo
all’ingresso effettivo: un test locale dell’SDK non dimostra il comportamento del gateway.
Esercitazione

## Redigi un verbale di accettazione per una distribuzione di staging: revisione del codice sorgente, digest

dell’immagine, impostazioni del servizio, issuer di autenticazione,
audience,/ambiti, ruolo del database, limiti delle repliche/e delle connessioni, test negativi eseguiti, evidenze del ripristino e responsabile del rollback. Non descrivere la distribuzione come pronta per la produzione finché non sono stati completati i controlli
richiesti.
Verifica la tua comprensione: l’immagine fornita comunica tramite stdio e non ha un
listener HTTP. Un ingresso pubblico da solo non può trasformarla in un server MCP autenticato.

Facoltativo: esegui la stessa chiamata su due repliche reali
Esegui la stessa chiamata su due repliche reali

## 45-60 min

[avvia due processi server separati dietro un proxy round-robin con uno](two-replicas/README.md) (store condiviso. Riavvii una replica nel mezzo della sequenza, riprovi in sicurezza usando una)
chiave operazione, segui una traccia W3C attraverso entrambe le repliche e trasformi i conteggi
misurati in dati per il calcolo dei costi. Il modello Azure Container Apps è facoltativo e
ha un budget massimo; i controlli di valutazione vengono eseguiti localmente.
Cosa hai imparato
La creazione del pacchetto, la gestione del traffico di rete, l’autenticazione e le operazioni cloud sono attività diverse.

## Precedente: integrazione con VS Code

Successivo: monitoraggio
Strategie di distribuzione [Precedente: integrazione con VS Code](../09-VS-Code/README.md) |
[Successivo: monitoraggio](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->