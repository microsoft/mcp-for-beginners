# Proteggere un'applicazione MCP avanzata

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gli esempi Python usano **3.13.17** e `mcp` **2.3.0**. L'esempio Java protetto
usa Java **25.0.5.1+2**, Spring AI **2.1.0**, e MCP Java SDK **2.2.0**.
Vedi [versioni bloccate di Python](../../../../05-AdvancedTopics/requirements.txt) e
[esempio OAuth](../mcp-oauth2-demo/README.md) per la configurazione completa.

**Fase 5 · Avanzato · Tempo stimato: 60–120 minuti**, esclusi configurazione, download
e provisioning del cloud. Completa prima [sicurezza del Modulo 02](../../02-Security/README.md),
[autenticazione semplice](../../03-GettingStarted/11-simple-auth/README.md),
e le [lezioni su OAuth](../mcp-oauth2-demo/README.md) e
[Entra ID](../mcp-security-entra/README.md) della Fase 3.

Una decisione di autorizzazione stabilisce se un chiamante autenticato può eseguire
un'operazione. Il consenso registra il permesso di una persona; non sostituisce
il controllo di autorizzazione lato server. La falsificazione di richieste lato server (SSRF) si verifica
quando un aggressore induce un server a recuperare una destinazione di rete non prevista.
La falsificazione di richieste tra siti (CSRF) induce un browser a inviare una
richiesta indesiderata usando le credenziali già presenti di un utente.
Una richiesta con più round trip (MRTR) consente a un server di richiedere input prima che il client
ripeta l'operazione con una risposta.

## Obiettivi di apprendimento

- Distinguere autenticazione, autorizzazione, consenso e sicurezza del modello.
- Applicare i requisiti attuali di individuazione OAuth e di token vincolati alla risorsa.
- Prevenire comportamenti da confused deputy, il passthrough dei token, SSRF e l'uso improprio degli handle.
- Limitare l'esecuzione degli strumenti e trattare le istruzioni recuperate come dati non attendibili.
- Pianificare il monitoraggio operativo e i controlli della catena di approvvigionamento senza esagerarne la copertura.

## Individuare i confini di fiducia

Un host MCP contiene componenti client che comunicano con i server. Un modello può
suggerire una chiamata a uno strumento, ma l'host e il server restano responsabili delle policy.
Le descrizioni degli strumenti, i prompt e le annotazioni dell'output non costituiscono autorizzazione.
Autentica il chiamante, verifica i permessi per l'operazione, convalida gli
argomenti, ottieni il consenso necessario e solo allora esegui l'operazione.

Con stdio, l'host avvia un processo locale e fornisce le credenziali tramite
l'ambiente o un meccanismo per i segreti. I flussi OAuth HTTP non sono il meccanismo di
autenticazione stdio. Anche un processo locale richiede isolamento del file system,
privilegi minimi e una configurazione di avvio verificata.

## Lista di controllo per l'autorizzazione HTTP

Usa la
[specifica di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
insieme alle
[best practice di sicurezza](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Confine | Comportamento richiesto nell'implementazione |
| --- | --- |
| Individuazione della risorsa | Metadati RFC 9728 e una challenge 401 pubblica |
| Individuazione dell'issuer | Convalida RFC 8414/metadati dell'issuer OpenID Connect |
| Flusso del browser | PKCE S256, state e URI di reindirizzamento registrati esatti |
| Destinazione del token | RFC 8707 `resource` per la risorsa MCP canonica |
| Risposta di autorizzazione | Associa l'issuer atteso; convalida gli eventuali `iss` |
| Supporto `iss` dichiarato | Rifiuta se manca `iss` quando il supporto è dichiarato |
| Convalida del token | Firma, issuer, audience, scadenza, ambiti o ruoli |
| Archiviazione delle credenziali | Isola le credenziali in base all'issuer del server di autorizzazione |
| Registrazione del client | CIMD o preregistrazione; DCR è deprecato |

Per i client interattivi, usa il flusso del codice di autorizzazione con PKCE S256. Invia
RFC 8707 `resource` sia nelle richieste di autorizzazione che in quelle del token. Registra l'
issuer atteso con la transazione PKCE e confronta ogni eventuale issuer nella risposta
`iss` mediante confronto esatto delle stringhe prima di riscattare il codice. Se i metadati impostano
`authorization_response_iss_parameter_supported: true`, rifiuta anche se manca un
`iss` . Convalida il token e i permessi specifici dell'operazione a ogni richiesta di
risorsa, non solo durante l'individuazione.

Preferisci i Documenti di metadati dell'ID client (CIMD) se supportati, oppure la
preregistrazione. Non riutilizzare le credenziali client dopo un cambio di issuer.

CIMD non rende sicuri metadati HTTPS arbitrari. Limita dimensioni e durata del recupero,
convalida i reindirizzamenti, risolvi e convalida nuovamente gli indirizzi di destinazione e blocca
le destinazioni private, loopback, link-local e dei metadati cloud, a meno che non siano esplicitamente
autorizzate da una policy separata per lo sviluppo locale. Applica gli stessi controlli SSRF
ai metadati delle risorse, ai metadati dell'issuer e ai recuperi di URL avviati dagli strumenti.

I client pubblici non possono conservare un segreto client. I client riservati devono proteggere
le proprie credenziali, preferibilmente tramite identità gestita o un archivio
sicuro di credenziali. Non considerare la capacità di un modello di ripetere un segreto come autenticazione.

## Nessun passthrough dei token

Il server MCP deve rifiutare i token non emessi per l'audience della propria risorsa.
Non accettare un token destinato a Microsoft Graph o Foundry per poi inoltrarlo
inalterato. Ottieni credenziali downstream separate tramite uno scambio esplicitamente
autorizzato, un flusso delegato o un'identità del workload. Applica sia l'
autorizzazione dell'operazione MCP sia quella dell'API downstream.

Quando agisci da proxy OAuth, ottieni il **consenso per client prima** di avviare
il flusso upstream. Associa il consenso all'utente, all'ID client, agli ambiti e all'URI di
reindirizzamento esatto. Un cookie di consenso esistente del provider upstream non autorizza
un nuovo client MCP registrato. Usa protezione CSRF, state monouso, cookie sicuri
e protezioni contro l'inclusione in frame per il consenso nel browser.

## Senza stato non significa senza autorizzazione

Nel core attuale non esistono sessioni di protocollo né handshake di inizializzazione.
Ogni richiesta include versione e funzionalità in `_meta`; il routing HTTP usa
`Mcp-Method` e `Mcp-Name` quando richiesto. Questi campi sono metadati non attendibili,
non un'identità. Non autorizzare mai in base al nome del client, a un ID di connessione o a una
sessione memorizzata.

L' [esempio del contesto](../../../../05-AdvancedTopics/samples/advanced_server.py) mostra esplicitamente
handle creati dal server con scadenza, revoca e verifica del proprietario. L'associazione all'utente del sistema operativo
vale solo per stdio locale. Un server remoto deve associare gli handle al
principal convalidato e riautorizzare ogni utilizzo consultando un archivio condiviso. La difficoltà di
indovinare un handle da sola non costituisce autorizzazione.

MRTR `requestState` è controllato dall'aggressore quando viene restituito dal client.
Proteggi lo stato che influisce sulla logica aziendale associandolo a integrità, principal, operazione,
parametri e scadenza. Per le azioni monouso, aggiungi controlli lato server che ne impongano l'uso singolo.
Non considerare la richiesta di compilazione di moduli un sostituto dell'
autenticazione o dell'approvazione di un effetto collaterale.

## Controlli del trasporto locale

Il [server fixture HTTP](../../../../05-AdvancedTopics/samples/http_server.py) si associa a `127.0.0.1`
e abilita allowlist esplicite per Host e Origin. Espone solo operazioni aritmetiche
e non è **un endpoint** di produzione protetto. I controlli loopback e Origin
mitigano il DNS rebinding; non sostituiscono l'autenticazione.

Usa il [saluto OAuth](../mcp-oauth2-demo/README.md) per il flusso locale protetto
da macchina a macchina. I test verificano l'emissione effettiva dei token, il rifiuto delle risorse errate, i controlli di issuer e audience e le chiamate agli strumenti con l'SDK ufficiale.
Non è un server di autorizzazione di produzione né un'implementazione di accesso tramite browser.
Non è un server di autorizzazione di produzione né un'implementazione di accesso tramite browser.

## Sicurezza del modello e degli strumenti

Tratta gli estratti di ricerca, i documenti, l'output degli strumenti e gli argomenti degli agenti come
dati non attendibili. Tieni separate le istruzioni, preserva la provenienza, consenti solo
strumenti e destinazioni approvati e richiedi un'approvazione esplicita per le azioni sensibili.
Limita le dimensioni dell'input e dell'output, la concorrenza, la durata dell'esecuzione e i costi del provider.
Usa l'isolamento di/processi e contenitori per i carichi di lavoro eseguibili; non esporre una
shell senza restrizioni né uno strumento di scrittura di file come esempio per principianti.

Microsoft Prompt Shields e Azure AI Content Safety possono aggiungere segnali
di rilevamento; non dimostrano l'immunità alla prompt injection né costituiscono un
confine di autorizzazione. Prima di abilitarli, verifica falsi positivi, falsi negativi, interruzioni del servizio e requisiti di conservazione
dei dati. Qui non si dichiara alcuna integrazione attiva con Content Safety.
Qui non si dichiara alcuna integrazione attiva con Content Safety.

## Monitoraggio e catena di approvvigionamento

Scrivi i log stdio su stderr e usa OpenTelemetry o la pipeline di telemetria approvata
per le distribuzioni. Oscura token, chiavi API nelle stringhe di query, contenuti personali
ed eccezioni grezze dei provider. Registra nomi delle operazioni, codici di stato sicuri,
durate, identificatori di correlazione e decisioni delle policy. Limita l'accesso alla
telemetria e definisci con attenzione la conservazione.

Fissa le versioni delle dipendenze, verifica le release upstream, esegui scansioni native delle dipendenze
e conserva i file di lock testati, quando l'ecosistema li usa. Un test unitario superato
non dimostra la copertura di una scansione delle dipendenze. Esamina le
vulnerabilità di sicurezza segnalate tramite la procedura privata di sicurezza del repository.

## Verifiche e prove

Da `05-AdvancedTopics`esegui:

```powershell
python -m pytest tests -q
```

Esamina i test specifici per verificare proprietari errati,/handle scaduti, Host non valido e
Origin, errori di versione del protocollo, errori del provider e approvazione esplicita di Foundry.
Esegui i test separati dell'esempio Java dalla relativa directory, come documentato.
Sono verifiche del comportamento, non un test di penetrazione né un nulla osta di sicurezza.
Queste verifiche non riguardano Entra attivo, OAuth esterno, distribuzioni Azure o
chiamate ai servizi di sicurezza; per queste servono risorse configurate e credenziali.

## Verifica e riepilogo

Un token OAuth per un'altra API basta per chiamare questa risorsa MCP? No.
Convalida l'audience prevista del token e il permesso per ogni operazione.
I metadati di individuazione e un handle fornito dal client non dimostrano l'identità.

## Prossimo argomento

**Precedente:** [scalabilità](../mcp-scaling/README.md) ·
**Successivo:** [ricerca web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->