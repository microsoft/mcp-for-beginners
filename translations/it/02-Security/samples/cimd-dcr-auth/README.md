# Esempio di autorizzazione CIMD

Questa lezione si basa sulla [specifica MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Laboratorio avanzato facoltativo. Durata stimata:** 60–120 minuti, escluso il tempo per la configurazione,
i download, la configurazione del provider e il provisioning del cloud. Completa prima la
[lezione sulla sicurezza](../../README.md), [lezione sull'autenticazione semplice](../../../03-GettingStarted/11-simple-auth/README.md),
e la [lezione su OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Questo laboratorio richiede un provider di autorizzazione esterno compatibile e un endpoint
HTTPS pubblico; i test locali no.
I [termini avanzati](../../README.md#terms-for-the-advanced-references)
definiscono JWT, PKCE e i concetti di autorizzazione correlati.

Questo esempio in TypeScript confronta due modi in cui un client OAuth può ottenere un'identità
prima di accedere a un server MCP protetto:

- **Documenti di metadati dell'ID client (CIMD)** usano un URL HTTPS stabile come
  `client_id`. È il meccanismo preferito per i client e i server di autorizzazione
  che non hanno una relazione preesistente.
- **Registrazione dinamica del client (DCR)** chiede al server di autorizzazione di generare
  un ID client opaco in fase di esecuzione. MCP `2026-07-28` mantiene DCR solo per la compatibilità
  con le versioni precedenti.

L'esempio usa l'SDK TypeScript MCP v2 stabile e il modello di richieste
MCP `2026-07-28` senza stato. È progettato per un server di autorizzazione esterno OAuth 2.1/OpenID
Connect, come Auth0. Il server MCP è un server di risorse: convalida i token di accesso, ma non autentica gli utenti né emette
token.
.

**Obiettivo:** [Server MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript/client/core **2.4.0**, adattatore Node **2.1.2**, e adattatore
Express **2.0.2**. Il server rifiuta il traffico legacy; i client di test fissano la
revisione anziché abilitare il fallback legacy automatico. Segui i
[requisiti di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e le [best practice di sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Obiettivi di apprendimento

Completando questo esempio, sarai in grado di:

- Spiegare perché CIMD è preferibile a DCR per i nuovi client MCP.
- Pubblicare un documento CIMD valido per un client nativo pubblico.
- Configurare un server di risorse MCP per il rilevamento OAuth e la convalida JWT.
- Provare CIMD e DCR con lo stesso server MCP e server di autorizzazione.
- Applicare un ambito OAuth all'interno di uno strumento MCP.
- Individuare quali responsabilità appartengono al client, al server di risorse e al
  server di autorizzazione.

## Architettura

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Il server di autorizzazione sceglie e convalida il meccanismo di registrazione.
Il server MCP vede solo l'attestazione verificata risultante `client_id` . Un URL HTTPS
con un percorso ha la forma di un identificatore CIMD; non dimostra che il provider abbia
convalidato un documento di metadati. Un ID opaco non basta a dimostrare l'uso di DCR, perché anche un client
preregistrato può usare un ID opaco; l'impostazione facoltativa
`DCR_CLIENT_ID_PREFIX` fornisce un suggerimento dimostrativo specifico del provider.

## Priorità di registrazione

I client MCP che supportano tutti i meccanismi dovrebbero seguire questo ordine:

1. Usare le informazioni del client preregistrato, se già disponibili.
2. Usare CIMD quando il server di autorizzazione lo pubblicizza
   `client_id_metadata_document_supported: true`.
3. Usare DCR solo come fallback quando il server pubblicizza un
   `registration_endpoint`.
4. Chiedere all'utente le informazioni del client preregistrato se nessuna delle opzioni precedenti è
   disponibile.

## Struttura del progetto

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Prerequisiti

- Node.js **26.14.0 LTS** o versione successiva. Gli script usano `--env-file` e `--import`.
- un server di autorizzazione OAuth 2.1/OpenID Connect che supporti:
  - Il flusso del codice di autorizzazione con PKCE S256.
  - I metadati delle risorse protette OAuth e gli indicatori di risorsa.
  - Token di accesso JWT e un endpoint JWKS.
  - CIMD, oltre a DCR se vuoi confrontare il fallback legacy.
- MCP Inspector **2.18.0** o un altro client MCP esplicitamente moderno `2026-07-28` .
- Un URL HTTPS pubblico per il documento CIMD. Per il laboratorio è adatto
  un tunnel di sviluppo; in produzione usa un dominio stabile.

## Installazione e test

Dalla radice del repository, entra nella directory dell'esempio:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

In PowerShell, usa `cd 02-Security\samples\cimd-dcr-auth` invece. Poi esegui:

```bash
npm ci
npm run build
npm test
```

I test usano chiavi di firma locali effimere, un emittente di test loopback e la
stessa applicazione HTTP e lo stesso verificatore JWT usati da `npm start`. Non serve un account del
server di autorizzazione. Se l'esecuzione termina senza test falliti, è riuscita.
I test verificano:

- La struttura del documento CIMD e i vincoli URL.
- La classificazione corretta degli ID client URL e opachi.
- La gestione delle richieste e delle risposte DCR.
- Il rifiuto di endpoint DCR non sicuri e non loopback.
- La convalida della firma JWT, dell'emittente, del pubblico, della scadenza, dell'ID client e dell'ambito.
- Il rilevamento e l'uso di entrambi gli strumenti tramite HTTP reale, senza intestazioni di handshake o di sessione.
- `resultType`, suggerimenti per la cache privata, intestazioni HTTP obbligatorie ed `-32022` errori.
- I controlli/Host/Origin, l'analisi del Bearer, il rifiuto dei token e il potenziamento dell'ambito HTTP. `403` .
- Lo scambio del codice di autorizzazione S256 con `resource` e credenziali associate all'emittente
  usando il client SDK ufficiale. Il fixture simula il consenso dell'utente;
  non è un test di accesso interattivo tramite browser né di autenticazione presso un provider reale.
- I controlli RFC 9207 prima dello scambio del codice, compresi un `iss` presente senza
  annuncio e un `iss` mancante quando il supporto è annunciato.
- Una nuova registrazione dopo aver selezionato un server di autorizzazione diverso.

Il fixture non recupera un URL CIMD pubblico né implementa un server di autorizzazione
di produzione. L'hosting pubblico del documento HTTPS e le impostazioni di consenso del provider,
la convalida CIMD, i criteri per i token di aggiornamento e la configurazione della dashboard richiedono ancora
una verifica manuale.

### Integrazione con Inspector

Imposta `INSPECTOR_CLI` sul percorso assoluto del punto d'ingresso CLI di Inspector installato o compilato dal sorgente
2.18.0, quindi esegui:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Questo avvia servizi loopback isolati, esegue Inspector vero con
`--transport http --protocol-era modern --connect-timeout 15000`, elenca gli
strumenti, li invoca entrambi con un JWT di test verificato e arresta tutto.
Non usa lo stato OAuth salvato.

## Configurare il server di autorizzazione

I nomi esatti dei controlli variano da un provider all'altro. Configura queste funzionalità:

1. Crea un server API o di risorse il cui identificatore corrisponda esattamente all'URL MCP
   incluso `/mcp`, ad esempio `http://127.0.0.1:3001/mcp`.
2. Usa token di accesso RS256 e includi un'attestazione `client_id` o `azp` .
3. Aggiungi l'autorizzazione `tool:greet` o l'ambito.
4. Abilita il flusso del codice di autorizzazione con PKCE S256 per i client nativi pubblici.
5. Abilita i documenti di metadati dell'ID client.
6. Abilita la registrazione dinamica del client solo per il confronto.
7. Assicurati che i metadati del server di autorizzazione annuncino:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` quando DCR è abilitato
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` quando le risposte
     includono RFC 9207 `iss`

### Esempio Auth0

Per Auth0, abilita la registrazione dei documenti di metadati dell'ID client, la registrazione dinamica
delle applicazioni OIDC e la compatibilità con il parametro Resource. Crea un'API
il cui identificatore sia l'URL MCP esatto e aggiungi l'autorizzazione `tool:greet` .
Consenti all'utente di test e ai client di terze parti di richiedere tale autorizzazione.

Le dashboard dei provider e la disponibilità delle funzionalità cambiano nel tempo. Consulta la
documentazione del provider prima di usare queste impostazioni al di fuori di questo laboratorio.

## Configurare l'esempio

Crea `.env` a partire dall'esempio:

```powershell
Copy-Item .env.example .env
```

Negli shell compatibili con bash:

```bash
cp .env.example .env
```

Imposta questi valori:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Dettagli importanti:

- `AUTHORIZATION_SERVER_ISSUER` deve corrispondere esattamente a `issuer` nei metadati del server di autorizzazione individuato,
  comprese eventuali barre finali.
- `MCP_SERVER_URL` deve corrispondere al pubblico del token di accesso.
- `CLIENT_METADATA_URL` deve usare HTTPS, contenere un percorso diverso dalla radice ed essere l'
  URL pubblico che serve la route dei metadati. Le stringhe di query e i frammenti vengono
  rifiutati affinché la route e `client_id` rimangano identici.
- `OAUTH_REDIRECT_URIS` è una lista consentita separata da virgole. Il valore predefinito è il callback loopback di
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` è facoltativo e specifico del provider. Lascialo vuoto se
  il tuo provider non ha un prefisso DCR affidabile.

## Pubblicare il documento CIMD

Avvia un tunnel che inoltri la sua origine HTTPS pubblica a `127.0.0.1:3001`.
Imposta `CLIENT_METADATA_URL` sull'origine seguita da `/client-metadata.json`, quindi esegui:

```bash
npm run build
npm start
```

Verifica entrambi i documenti di rilevamento:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

L'endpoint di stato restituisce `{"status":"ok"}`; gli endpoint dei metadati restituiscono JSON
. Controlla che il `client_id` nei metadati del client e l'identificatore della risorsa
nei metadati della risorsa protetta corrispondano agli URL configurati.

Il valore `client_id` restituito dall'URL pubblico HTTPS dei metadati deve essere identico byte per byte
a quell'URL. Il server di autorizzazione deve convalidare il documento e il suo URI di reindirizzamento prima di emettere un token.
.

> [!NOTE]
> L'esempio ospita il documento del client e il server di risorse MCP in un unico processo
> per mantenere semplice il laboratorio. In produzione, il client MCP possiede e ospita il proprio documento CIMD
> indipendentemente dal server di risorse.

## Confrontare CIMD e DCR

Avvia MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Usa Streamable HTTP e connettiti a `http://127.0.0.1:3001/mcp`.
Usa Inspector 2.18.0 in modalità di protocollo **moderna** ; non selezionare il fallback
legacy automatico. Se il registro non ha pubblicato la versione 2.18.0, usa la
[fonte ufficiale della release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
invece di sostituirla con una versione precedente di Inspector.

### CIMD (Preferito)

1. Inserisci il valore pubblico `CLIENT_METADATA_URL` come ID client OAuth.
2. Richiedi `tool:greet` oltre agli eventuali ambiti di identità richiesti dal tuo provider.
3. Completa l'accesso e il consenso.
4. Invoca `registration-info`. Restituisce `mechanism: "cimd"`.
5. Invoca `greet` con `{"name":"Ada"}`. Con `tool:greet`, il risultato testuale è
   `Hello, Ada.` Senza questo ambito, il server invia una richiesta di autorizzazione invece.

### DCR (Fallback di compatibilità)

1. Cancella lo stato OAuth salvato di Inspector.
2. Lascia vuoto l'ID client OAuth affinché Inspector possa usare il
   `registration_endpoint`.
3. pubblicizzato. Completa l'accesso e il consenso.
4. Invoca `registration-info`.
5. Se `DCR_CLIENT_ID_PREFIX` corrisponde agli ID generati dal provider, lo strumento
   restituisce `mechanism: "dcr"`; altrimenti restituisce correttamente
   `opaque-client-id`.

Puoi anche mostrare direttamente la richiesta di registrazione:

```bash
npm run build
npm run register:dcr
```

L'helper stampa l'ID client restituito, ma non stampa mai un segreto client.
Considera sensibile qualsiasi segreto restituito e conservalo in un archivio di segreti adeguato.

## Risoluzione dei problemi

- **Variabile d'ambiente mancante:** Controlla `.env` rispetto a `.env.example` e riavvia il server.
  Non condividere token o segreti quando chiedi aiuto.
- **Emittente o pubblico non corrispondente:** Confronta l'emittente configurato esattamente,
  compresa la barra finale, con i metadati del provider. Il pubblico del token
  deve corrispondere a `MCP_SERVER_URL`, incluso `/mcp`.
- **Ambito insufficiente:** Richiedi `tool:greet` al provider e ottieni un
  nuovo token prima di invocare `greet`.
- **CIMD non viene recuperato:** Verifica che l'URL pubblico HTTPS dei metadati sia
  raggiungibile dal provider e corrisponda esattamente al valore restituito `client_id`.
  dal provider. Il supporto e le impostazioni di consenso variano.
- **Pacchetto Inspector non disponibile:** Usa la release ufficiale del sorgente indicata
  sopra; la suite di test locale non richiede Inspector.

Arresta il server con Ctrl+C e interrompi il tunnel di sviluppo al termine.

## Strumenti

| Strumento | Ambito richiesto | Scopo |
| --- | --- | --- |
| `registration-info` | Client verificato | Segnala il tipo di ID client |
| `greet` | `tool:greet` | Dimostra l'autorizzazione per singolo strumento |

## Note sulla sicurezza

- Convalida le firme JWT tramite l'endpoint JWKS del server di autorizzazione.
- Richiedi la corrispondenza esatta dell'emittente e del pubblico.
- Richiedi le attestazioni di scadenza e di ID client.
- Non accettare mai un token emesso per una risorsa diversa.
- Non inoltrare mai il token MCP a un'API downstream.
- Associa le credenziali DCR all'emittente che le ha create.
- Associa token e registrazioni all'emittente; registra di nuovo quando cambi
  server di autorizzazione. Prima di scambiare un codice, confronta qualsiasi valore presente di
  `iss` esattamente con l'emittente registrato prima del reindirizzamento, anche se non era
  annunciato. Rifiuta un valore `iss` mancante quando i metadati annunciano il supporto.
- Convalida gli URI di reindirizzamento CIMD con corrispondenza esatta.
- Applica controlli SSRF quando un server di autorizzazione recupera URL CIMD.
- Applica la policy sugli indirizzi risolti e sui reindirizzamenti per OAuth/recuperi CIMD, con limiti alle
  dimensioni delle risposte/timeout e uscita di rete limitata. Questo laboratorio locale verifica
  gli schemi degli endpoint configurati e l'identità dell'issuer, non una policy SSRF
  generica per metadati pubblici arbitrari.
- Usa HTTPS per gli endpoint di autorizzazione e metadati al di fuori dell'interfaccia di loopback
  in fase di sviluppo.
- Non dedurre il DCR da un client ID opaco, a meno che il provider non documenti una
  convenzione affidabile per gli identificatori.

## Comportamento attuale sul wire

Ogni richiesta include la versione di protocollo riservata, le informazioni sul client e le capacità
in `_meta`. HTTP richiede inoltre `MCP-Protocol-Version`, `Mcp-Method`,
e `Mcp-Name` per `tools/call`. L'SDK fornisce e convalida questi campi.
Usa `server/discover`, non `initialize`; GET e DELETE restituiscono `405`.
Il server convalida `Host` e, se presente, `Origin`, verifica ogni JWT e
richiede `greet` con `403 insufficient_scope` prima dell'invocazione, quando necessario.
`registration-info` funziona comunque con un token verificato privo di `tool:greet`.

L'SDK emette `resultType: "complete"` e imposta per impostazione predefinita la memorizzazione nella cache dei risultati dell'elenco/di
discovery a `ttlMs: 0`, `cacheScope: "private"`. Questo esempio espone solo gli strumenti
: non sono implementati risorse, prompt, sottoscrizioni o interazioni MRTR.
Per indicazioni su MRTR, handle di stato espliciti, isolamento del file system e registrazione per richiesta,
consulta la [checklist del modulo](../../README.md#secure-the-current-request-model).

### Note legacy

[Roots, Sampling, Logging e DCR sono deprecati, non rimossi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
L'helper DCR facoltativo confronta i meccanismi di registrazione; non abilita
il servizio del protocollo MCP legacy. Per i nuovi client, preferisci CIMD o la preregistrazione.

## Riferimenti

- [Specifiche di autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Registrazione dei client MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Best practice di sicurezza MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Guida all'autorizzazione dell'SDK TypeScript MCP v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Registrazione dinamica dei client OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Bozza OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Ringraziamenti

L'approccio didattico affiancato si ispira a
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Questo
esempio è un'implementazione originale e indipendente dal provider, realizzata con l'SDK ufficiale
TypeScript MCP v2 per questo programma didattico.

## Cosa hai imparato

Il server locale convalida i token a ogni richiesta e richiede `tool:greet`
per `greet`. CIMD e DCR sono metodi per identificare o registrare un client; nessuno dei due
sostituisce la convalida dei token o l'autorizzazione da parte del server delle risorse.

## Prosegui nel tuo percorso

**Precedente:** [Lezione sulla sicurezza](../../README.md) e
[Lezione su OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Successivo:** [Sicurezza di Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->