# Sicurezza e multi-tenancy

Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector opzionale **2.18.0**.
Leggi i [requisiti di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e [le best practice di sicurezza](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
insieme alla [app eseguibile](../solution/README.md).
Dedica 45–90 minuti, esclusi configurazione e download. Leggi prima il
[laboratorio sull'architettura](../01-Architecture/README.md) ; il controllo di isolamento dal vivo
richiede anche il database dedicato del [laboratorio 04](../04-Database/README.md).

## Obiettivi di apprendimento

- Implementare e verificare RLS per l'isolamento dei dati multi-tenant.
- Progettare l'autenticazione e l'autorizzazione con Microsoft Entra ID.
- Configurare la registrazione di controllo con un'adeguata protezione dei dati.
- Applicare la difesa in profondità nell'applicazione e nel database.
- Convalidare i controlli tramite test sistematici.
- Monitorare gli eventi di sicurezza e definire una procedura di risposta.

## Definire il confine di attendibilità

L'app fornita è **solo stdio**. L'operatore locale attendibile fornisce
`DATABASE_URL` e `ALLOWED_STORES`. Gli argomenti degli strumenti, le risposte alle richieste di informazioni,
i metadati del client e il testo dei prodotti recuperato non sono attendibili. Nessuno di questi può aggiungere un negozio all'elenco consentito del principal. Usa un processo separato e credenziali
del database con privilegi limitati per ogni confine di sicurezza locale.
Il controllo

`Principal.authorize` viene eseguito per ogni operazione dello strumento, prima dell'accesso al/provider
. MRTR ottiene soltanto la scelta di un negozio mancante; non concede mai l'accesso.
Il chiamante può inviare una risposta arbitraria alla richiesta di informazioni, quindi l'autorizzazione viene eseguita di nuovo dopo la selezione. Nessuna precedente chiamata allo strumento, risposta di individuazione, connessione
o stato di continuazione opaco costituisce una prova d'identità.
Layer di controllo del database

## Esamina

schema.sql [e](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) Usa un account di accesso per il runtime che non sia proprietario né superuser e che erediti
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Non deve avere `mcp_reader`,
   , né privilegi di scrittura o di creazione dello schema. `BYPASSRLS`Abilita e forza RLS su ogni tabella di proprietà dei tenant, incluse le tabelle degli embedding
1. e delle voci. Le chiavi esterne composite includono la chiave del tenant.
   Usa policy SELECT con un'impostazione mancante che neghi l'accesso per impostazione predefinita e uno store vuoto.
1. Apri una transazione di sola lettura prima di impostare il contesto con/Associa ogni valore della query. Esponi operazioni con nome, non SQL del chiamante o identificatori arbitrari di
1. tabella
   `set_config('app.store_id', $1, true)`.
1. o
   colonna./Limita l'intervallo di date, il numero di risultati, la dimensione del pool e il tempo di esecuzione.
1. Un'impostazione PostgreSQL personalizzata

non è un meccanismo di autenticazione **Chiunque disponga**. delle credenziali di accesso al database potrebbe riuscire a impostarla. L'applicazione deve mantenere private le proprie credenziali del database, rifiutare gli store non autorizzati e non esporre alcun endpoint SQL arbitrario. Per una protezione più robusta contro la compromissione dell'applicazione, usa
credenziali tenant separate
database o una mappatura dell'identità applicata dal database.
non limita i superuser né i
ruoli./Il provisioning e l'inserimento dei dati usano autorità operative separate. Non inserire mai queste credenziali nella configurazione dell'host MCP. L'esempio legge soltanto nomi sintetici di clienti; l'aggiunta di dati personali richiede una revisione della classificazione e della conservazione dei dati.

`FORCE ROW LEVEL SECURITY` non limita i superuser né i `BYPASSRLS` ruoli.
Il provisioning e l'inserimento dei dati usano autorità operative separate. Non inserire mai queste credenziali nella configurazione dell'host MCP. L'esempio legge soltanto nomi sintetici di clienti; l'aggiunta di dati personali richiede una revisione della classificazione e della conservazione dei dati.
Progettare un confine di autorizzazione HTTP remoto
Il principal locale non è sufficiente per Azure Container Apps o per un server HTTP condiviso. OAuth delega l'accesso tramite token; un

## issuer

crea un token e la sua
audience **identifica il destinatario previsto. Proof Key for Code** Exchange
PKCE **associa un codice di autorizzazione al client che lo ha richiesto.** La falsificazione di richieste cross-site
CSRF (induce un browser a effettuare una richiesta indesiderata; la) falsificazione di richieste lato server
SSRF (induce un server a recuperare una destinazione) indesiderata. Il DNS rebinding modifica i risultati della risoluzione dei nomi per reindirizzare una richiesta a un indirizzo non previsto. Transport Layer Security
TLS (protegge) il traffico di rete. Completa questi controlli prima di esporre un endpoint:
Area
Progettazione richiesta (Individuazione delle risorse protette) Pubblica metadati RFC 9728 e una
challenge utile; i client individuano i metadati attendibili del server di autorizzazione tramite RFC 8414 o l'individuazione OpenID Connect.

| Flusso del codice di autorizzazione | Usa OAuth 2.1, PKCE con S256, corrispondenza esatta dell'URI di reindirizzamento, protezione CSRF e uno state monouso di breve durata. |
| --- | --- |
| Indicatori di risorsa | Includi RFC 8707 `WWW-Authenticate` sia nelle richieste di autorizzazione sia in quelle del token, indicando l'URI canonico del server MCP. |
| Verifica del token | A ogni richiesta, convalida la firma, |
| l'algoritmo, l'issuer attendibile, l'audience del server MCP, la scadenza | e il not-before, nonché gli ambiti specifici dell'operazione; associa l'identità verificata agli store lato server. `resource` Convalida della risposta dell'issuer |
| Registra l'issuer atteso convalidato insieme alla richiesta PKCE. Confronta qualsiasi | presente esattamente, anche in caso di risposte di errore, prima di inviare il codice a un endpoint token. Rifiuta un/se i metadati indicano/; se non è indicato e non è presente, la specifica consente di procedere. Non normalizzare la stringa dell'issuer. |
| Registrazione del client | Preferisci Client ID Metadata Documents `iss` CIMD `iss` oppure la preregistrazione, se supportata. La registrazione dinamica dei client è deprecata, non è l'impostazione predefinita del nuovo esempio. Considera i metadati recuperati come non attendibili e proteggiti da SSRF e DNS rebinding. `authorization_response_iss_parameter_supported=true`Credenziali downstream |
| Non inoltrare mai il token di accesso MCP del client a PostgreSQL o Foundry. Acquisisci credenziali separate per il token downstream, con ambito appropriato. | Confine di rete (Usa TLS, convalida Host e Origin rispetto a elenchi consentiti espliciti, rifiuta le origini non valide, proteggi la risoluzione DNS e mantieni i listener locali sull'interfaccia loopback. L'assenza di Origin non è autenticazione.) Consenso e ambito |
| Richiedi i privilegi minimi e aumenta il livello di accesso solo per l'operazione corrente. Un proxy richiede il consenso dell'utente per client prima dell'autorizzazione di terze parti. | Usa il supporto stateless Streamable HTTP aggiornato dell'SDK e client del protocollo corrente./Le richieste HTTP grezze richiedono intestazioni di routing corrispondenti |
| e | per le operazioni con nome |
| , metadati della versione e Authorization | a ogni richiesta. Non reintrodurre un handshake, un ID di sessione, un endpoint SSE legacy |

o un'impostazione
persistente. (`Mcp-Method`,
Questa lezione descrive il confine remoto; l'app non include un verificatore di token `Mcp-Name` né un endpoint cloud. Verifica l'interoperabilità del server di autorizzazione, del gateway e di Entra in una distribuzione reale, includendo test negativi.)Verificare e registrare gli eventi
Mantieni eventi di audit operativi relativi ai rifiuti di autorizzazione, all'esito degli strumenti, alla durata
e a un identificatore di correlazione non sensibile. Limita l'accesso e la conservazione. `logging/setLevel` Non registrare token bearer, stringhe di connessione, argomenti completi, embedding di prodotti o dati dei clienti. Un messaggio di log è una prova utile per un'indagine,

non la prova che PostgreSQL abbia negato l'accesso.
Esegui i
test offline

## per gli store rifiutati e l'annullamento di MRTR. Esegui il

test del database reale
per verificare RLS effettivo, riutilizzo del pool, rollback e privilegi di sola lettura. I mock verificano solo il contratto dell'applicazione; i test di parsing SQL verificano solo la sintassi.
Esercitati
Crea una tabella delle minacce che includa un chiamante non attendibile dello strumento, un host compromesso, una descrizione di prodotto malevola, credenziali del database divulgate e un ruolo operatore assegnato per errore.
Per ciascuna minaccia, identifica prevenzione, rilevamento, rischio residuo e responsabile.

Per l'autorizzazione remota, aggiungi piani di test negativi per audience errata, token scaduto, issuer errato, [issuer presente ma non corrispondente](../solution/README.md#run-without-external-services)
, parametro
[annunciato ma mancante](../solution/README.md#verify-real-postgresql-isolation)
Origin non attendibile, accesso allo store revocato e riutilizzo di handle tra tenant. Registra l'esito negativo atteso del protocollo HTTP e verifica che non sia stata effettuata alcuna chiamata downstream.
Esamina la tabella delle minacce: la divulgazione delle credenziali del database di runtime è un rischio residuo, perché un'impostazione del database da sola non autentica uno store. Una

## chiamata allo strumento rifiutata non deve raggiungere il repository o il provider.

In caso di incidente, limita l'accesso, conserva prove depurate, revoca le credenziali interessate
e gli handle tramite la procedura approvata, verifica i confini tra tenant
e segui le

policy di sicurezza
del repository. Non pubblicare `iss`pubblicamente dettagli di vulnerabilità non divulgati. `iss`,
Cosa hai imparato
L'autenticazione stabilisce chi sta effettuando la chiamata; l'autorizzazione limita le operazioni;/RLS fornisce un ulteriore controllo del database.

Precedente: architettura
Successivo: configurazione dell'ambiente
Autenticazione, autorizzazione e RLS costituiscono controlli distinti; applicali tutti.

L'autenticazione stabilisce chi sta effettuando la chiamata; l'autorizzazione limita le operazioni;
RLS fornisce un ulteriore controllo del database./Precedente: architettura
Successivo: configurazione dell'ambiente [Autenticazione, autorizzazione e RLS costituiscono controlli distinti; applicali tutti.](../../SECURITY.md)Precedente: architettura
Successivo: configurazione dell'ambiente

## Cosa hai imparato

L'autenticazione stabilisce chi sta effettuando la chiamata; l'autorizzazione limita le operazioni;
RLS fornisce un ulteriore controllo del database.
[Precedente: architettura](../01-Architecture/README.md) |
[Successivo: configurazione dell'ambiente](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->