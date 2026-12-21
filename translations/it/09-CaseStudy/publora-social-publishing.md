# Caso di studio: pubblicare sui social network da un agente con un server MCP remoto

> **Dichiarazione di non responsabilità:** Diversi servizi e progetti open source possono pubblicare sui social network; un team potrebbe anche integrare direttamente l'API di ciascun network. Lo scenario seguente è un esempio pratico di come un **server MCP remoto con funzionalità di scrittura** può essere progettato e utilizzato. Publora è un servizio commerciale con un piano gratuito; i modelli qui descritti si applicano a qualsiasi server MCP che esegua azioni irreversibili per conto di un utente.

## Panoramica

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Durata:** 20–40 minuti, esclusa la configurazione degli account.
Completa il [caso di studio nella documentazione](./docs-mcp/README.md) e consulta la sezione sulla
[sicurezza](../02-Security/README.md). È un esercizio teorico;
non richiede un account Publora né l'accesso a un social network.

Uno strumento con funzionalità di *scrittura* modifica i dati o esegue un'azione esterna. Una bozza
non equivale a un controllo di approvazione imposto dal server. *L'idempotenza* significa che la ripetizione della
stessa richiesta produce l'effetto previsto una sola volta, secondo un contratto documentato.
OAuth consente a un utente di concedere a un'applicazione un accesso limitato senza
condividere una password. PKCE (Proof Key for Code Exchange) contribuisce a proteggere un codice di
autorizzazione OAuth dall'intercettazione.

## Obiettivi di apprendimento

- Distinguere una bozza da un confine di approvazione imposto dal server.
- Individuare il comportamento sicuro quando l'esito di una richiesta di pubblicazione è incerto.

Le funzionalità del prodotto descritte di seguito sono attribuite al
[README del fornitore alla revisione baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
La versione sorgente e il servizio ospitato differiscono. Il comportamento del protocollo, della pubblicazione,
dei nuovi tentativi e dei test non è stato verificato qui; inoltre, non è stato confermato che
nessuna delle due versioni sia un'implementazione MCP 2026-07-28.

Un agente potrebbe preparare un post per diversi network, ciascuno con la propria API e le proprie
regole sui media. Uno strumento di pubblicazione può eseguire il passaggio successivo, ma una chiamata errata
può rendere pubblico il contenuto. Questo caso di studio si concentra sulle misure di sicurezza per tale operazione di scrittura.

## Scenario

Un piccolo team di relazioni con gli sviluppatori prepara post all'interno di un agente (Claude, VS Code, Cursor: il client non è importante). Il team vuole che l'agente possa:

- vedere quali account social il team ha collegato,
- preparare un post e conservarlo come bozza affinché una persona lo approvi,
- allegare un'immagine,
- programmarne la pubblicazione su diversi network all'ora prescelta
- e in seguito riferire i risultati ottenuti.

È fondamentale che l'agente sia *impossibilitato* a pubblicare per errore mentre il team sta ancora sperimentando.

## Strumenti utilizzati

- [Server MCP Publora](https://github.com/publora/mcp-server) — il fornitore
  documenta un servizio Streamable HTTP ospitato con strumenti per pubblicazione, programmazione,
  media e account. Il README attuale afferma che le statistiche di LinkedIn
  sono disponibili tramite la sua API REST, **non** tramite l'MCP ospitato. Le voci nei registri e i
  nomi degli strumenti non dimostrano la conformità al protocollo né la sicurezza dell'autorizzazione.

## Flusso di lavoro concettuale

La sequenza seguente descrive un flusso di lavoro previsto, non un'esecuzione
ospitata verificata. Controlla gli schemi e le autorizzazioni attuali degli strumenti prima di fare affidamento su
qualsiasi operazione. Per questa lezione, non collegare account né pubblicare post.

1. **Collega il server.** Il fornitore documenta l'accesso tramite browser per i client
   OAuth supportati e l'uso di chiavi API per altri ambienti. L'esecuzione senza interfaccia grafica non
   implica necessariamente che OAuth non sia supportato. Verifica le funzionalità effettive del client e del
   server; non inserire credenziali in configurazioni sottoposte a commit.
2. **Elenca le connessioni.** L'agente chiama `list_connections` e riceve gli account collegati con i relativi identificatori.
3. **Crea una bozza.** L'agente chiama `create_post` *senza* un orario programmato. Il post viene salvato come bozza: non viene pubblicato nulla.
4. **Allega contenuti multimediali.** Gli URL pubblici delle immagini vengono passati nella stessa chiamata; il server li scarica e li convalida.
5. **Programma.** Dopo l'approvazione di una persona, `update_post` imposta lo stato su programmato con un orario ISO 8601.
6. **Misura.** Individua gli strumenti statistici disponibili per il tuo network.
   Il fornitore documenta `post_stats` per gli account Mastodon e Bluesky supportati;
   per le statistiche di LinkedIn, consulta la documentazione della sua API REST invece di presumere
   che il precedente strumento `linkedin_post_stats` MCP sia ancora disponibile sul servizio ospitato.

## Esempio di prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Diagramma di flusso Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Implementazione tecnica

Le lezioni seguenti sono requisiti di progettazione da valutare in un'integrazione
con funzionalità di scrittura, non affermazioni secondo cui il comportamento del fornitore non eseguito sia stato verificato.

### Individuazione pubblica, esecuzione autenticata

Un'implementazione può rendere pubblici gli schemi degli strumenti richiedendo l'autorizzazione
per l'esecuzione, oppure proteggere entrambi. Non presumere che Publora consenta l'accesso
anonimo `tools/list`: la versione sorgente pubblicata controlla la chiave API prima di gestire le
richieste MCP
([fonte](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Per un'implementazione conforme al protocollo attuale, usa metadati per ogni richiesta e
`server/discover`, non un `initialize` handshake. Per le operazioni protette da OAuth,
segui i requisiti della specifica attuale relativi a `401` challenge, metadati delle risorse protette
e individuazione del server di autorizzazione. L'individuazione pubblica è una scelta di
distribuzione, non un'autorizzazione a invocare uno strumento.

### Registrazione: registrazione dinamica del client e cosa la sostituisce

Il fornitore documenta l'accesso OAuth tramite browser, ma i metadati del servizio ospitato, PKCE,
il comportamento dei token di aggiornamento e i meccanismi di registrazione non sono stati verificati qui.
Esamina i metadati effettivi delle risorse protette e il relativo server
di autorizzazione prima di scegliere un flusso di registrazione.

La registrazione dinamica del client (DCR) consente a un client di registrarsi presso un server di
autorizzazione. In MCP 2026-07-28, considerala una funzionalità di compatibilità deprecata.
L'alternativa consigliata è un documento di metadati dell'ID client (CIMD): il client
ospita i propri metadati a un URL HTTPS utilizzato come `client_id`identificatore. È supportata
anche la preregistrazione. I client convalidano l'emittente della risposta di autorizzazione, usano PKCE
e richiedono token per la risorsa prevista. Controlla il server effettivo prima di
presumere che supporti CIMD.

### Le annotazioni degli strumenti non sono decorative

Nella tua implementazione, assegna agli strumenti titoli utili e suggerimenti appropriati:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, e `openWorldHint`.

I client possono usare questi suggerimenti per presentare le opzioni di conferma. Sono
indicazioni non attendibili, non meccanismi di autorizzazione o di imposizione dell'approvazione; un server deve far rispettare
le proprie regole. Controlla i requisiti di revisione attuali delle directory di ciascun connettore
invece di presumere che esista una regola universale.

### Rendi impossibile inventare gli identificatori

Copia gli identificatori della piattaforma da `list_connections` invece di indovinarli.
Nel tuo server, convalida questi identificatori e la loro titolarità prima di modificare
o pubblicare un post. Il comportamento di rifiuto lato fornitore non è stato verificato qui.

Rifiuta gli identificatori sconosciuti o non autorizzati invece di agire sulla base di un valore ipotizzato.

### Interrompi l'operazione prima della pubblicazione con un messaggio utile

Alcuni network richiedono contenuti multimediali. Convalida i requisiti specifici della piattaforma prima
di programmare la pubblicazione e restituisci un errore che indichi il requisito mancante.

Per esempio, «Instagram richiede contenuti multimediali: allega un'immagine o un video» è più
utile di un `400` errore generico.

### Rendi sicuri i nuovi tentativi

Non presumere che `create_post` o `update_post` accetti o applichi una chiave di
idempotenza: il loro comportamento sul servizio ospitato non è stato verificato. Individua gli schemi attuali
e leggi il contratto del fornitore sui nuovi tentativi. Se un timeout rende incerto l'esito della pubblicazione,
esamina il post esistente prima di riprovare, invece di crearne
un altro.

Per un server sotto il tuo controllo, accetta una chiave di idempotenza, vincolala al chiamante e alla
richiesta, rifiutane l'uso ripetuto in conflitto e restituisci l'esito registrato per i tentativi identici.
Verifica le richieste duplicate e concorrenti con un fornitore di pubblicazione simulato
prima di fare affidamento su questa garanzia.

### Offri un modo per verificare che non venga pubblicato nulla

Quando testi i percorsi di scrittura, usa una sandbox documentata dal fornitore o un componente di pubblicazione
simulato. Una stringa di destinazione inventata non è un confine di sicurezza; non presumere che
impedisca la pubblicazione.

Per un server sotto il tuo controllo, separa le credenziali e le destinazioni di test da quelle
di produzione, verifica l'approvazione e la gestione delle richieste duplicate e accertati che il componente
di pubblicazione non abbia ricevuto richieste dirette a un account reale. Non eseguire test di modifica solo
per scoprire se esiste una funzione no-op non documentata.

## Esercitati e verifica

Usando lo scenario precedente, scrivi una proposta in tre passaggi: mostra la bozza e la
destinazione a una persona, registra l'approvazione e poi programma il contenuto approvato.
Ora supponi che la chiamata di programmazione vada in timeout. Non inviare alla cieca una seconda richiesta di scrittura:
prima esamina il post esistente e il contratto del fornitore sui nuovi tentativi. Un prompt
da solo non impone l'approvazione; deve farlo rispettare un livello di policy o l'uso di credenziali separate.
account.

Se una richiesta di individuazione in sola lettura non riesce, consulta la documentazione del fornitore relativa
all'autenticazione e al protocollo. Non verificare le autorizzazioni pubblicando su un account
reale. Se non esiste una sandbox documentata, svolgi questo esercizio solo in teoria.

## Riepilogo

- Il passaggio di pubblicazione è stato spostato dal browser alla stessa conversazione in cui viene scritto il contenuto, e l'abitudine di partire da una bozza mantiene una persona coinvolta. È importante essere precisi su cosa significhi: una bozza è una convenzione, non un confine. Le stesse credenziali possono programmare o pubblicare, quindi chi ha bisogno di un vero controllo di approvazione deve imporlo al di fuori della superficie dello strumento, usando credenziali separate o un livello di policy davanti al server.
- Le differenze tra i network — requisiti dei contenuti multimediali, thread, controlli delle risposte — vengono gestite una sola volta nel server invece che in ogni agente che vi comunica.
- Il fornitore documenta integrazioni con diversi client. Occorre verificare
  se una determinata integrazione supporta l'individuazione conforme al protocollo attuale o CIMD
  in modo indipendente; nessuna delle due è stata verificata qui.

## Riferimenti

- [Server MCP Publora (fonte)](https://github.com/publora/mcp-server)
- [Documentazione API e MCP di Publora](https://docs.publora.com)
- [Voce nel registro MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Specifica MCP — Autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Specifica MCP — Strumenti e annotazioni](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Prossimi passi

- Caso di studio facoltativo precedente: [Gestione delle API](./apimsample.md)
- Torna a: [Panoramica dei casi di studio](./README.md)
- Dopo i casi di studio: [Argomenti avanzati](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->