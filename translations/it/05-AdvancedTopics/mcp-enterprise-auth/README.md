# Chi ha emesso questo token e per chi?

> Questa lezione è dedicata a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ogni token di accesso risponde a due domande: chi lo ha emesso e a chi è destinato. In
questo laboratorio esegui affiancati tre metodi per ottenere un token per un server MCP,
usando fixture locali. Poi leggi issuer (`iss`), subject
(`sub`)e audience (`aud`), e osservi i server rifiutare i token che
rispondono in modo errato a una delle due domande.

Immagina un edificio per uffici. Un **badge per visitatori** è una delega utente: la reception
lo stampa per un ospite, per un piano, dopo che l'ospite ha effettuato l'accesso. Un **permesso
di accesso per i furgoni** è un client credentials: consente l'ingresso a un veicolo, ma non c'è nessuna persona dietro
di esso, quindi non può aprire l'ufficio di nessuno. Un **badge per dipendenti** rilasciato dalla sede
centrale è l'Enterprise-Managed Authorization (EMA): la sede centrale garantisce per il
dipendente e la reception locale scambia quella lettera con un badge per un piano. Nessuno
usa direttamente la lettera della sede centrale per aprire una porta.

Il laboratorio tratta due estensioni di autorizzazione Stable, una modifica al modo in cui i client
individuano i metadati e i controlli che impediscono l'uso improprio dei token:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [rilevamento del server di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  per issuer con un percorso (SEP-2351)
- [token di aggiornamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  che un server di autorizzazione può rifiutarsi di rilasciare (SEP-2207)
- controlli dell'issuer nella risposta di autorizzazione
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), e credenziali client
  memorizzate per issuer

> [!IMPORTANT]
> Tutto ciò che trovi qui è una fixture didattica. Il provider di identità, i server
> di autorizzazione e i server MCP sono oggetti Python che firmano token con chiavi
> ES256 usa e getta e un orologio fisso. Le richieste non escono mai dal processo. Non copiare le
> fixture in produzione. Usa invece il tuo provider di identità e l'SDK MCP.

## Obiettivi di apprendimento

- Disegnare i tre flussi: delega utente con authorization code e PKCE,
  da macchina a macchina (M2M) con l'estensione client credentials e lo
  scambio di un'asserzione di identità con un token di accesso.
- Individuare issuer, subject e audience di ogni token in ciascun flusso e
  spiegare perché l'ID token, l'ID-JAG e il token di accesso hanno tre
  audience diverse.
- Distinguere un'identità di servizio da un utente delegato tramite il provider di identità
  aziendale (IdP).
- Rilevare quando un server di autorizzazione non pubblicizza un'estensione e ripiegare
  sul flusso di base oppure interrompere correttamente l'operazione.
- Comporre gli URL dei metadati per un issuer con un percorso, nell'ordine richiesto da MCP.
- Gestire un server di autorizzazione che rifiuta di rilasciare un token di aggiornamento,
  senza richiedere più accesso.
- Distinguere i tre controlli dell'issuer: issuer dei metadati, issuer della risposta di autorizzazione
  e issuer del token di accesso.
- Associare le credenziali client all'issuer del server di autorizzazione e registrarle
  nell'ordine consigliato.

## Prerequisiti

Leggi le sezioni OAuth di [sicurezza MCP](../../02-Security/README.md). La
[lezione su Entra ID](../mcp-security-entra/README.md) e la
[demo OAuth 2.0](../mcp-oauth2-demo/README.md) mostrano un tenant reale e un server di autorizzazione Spring.
Questo laboratorio non richiede né l'uno né l'altro.

| Linguaggio | Runtime | SDK bloccato a una versione specifica | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [soluzione Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Nessuno; TypeScript `6.0.3` per la compilazione | [soluzione TypeScript](solution/typescript/README.md) |
| HTTP | Qualsiasi visualizzatore Markdown | Nessuno | [Trascrizioni](#run-the-lab) |

Non servono risorse cloud, account o accesso alla rete. La versione TypeScript
esegue il contratto di base con gli stessi issuer locali. Non ripete
tutti i test Python; consulta il README.

Prevedi da 60 a 90 minuti.

## Conosci i partecipanti

| Partecipante | Identificatore | Ruolo |
| --- | --- | --- |
| IdP aziendale | `https://idp.example.com` | Fa accedere gli utenti e rilascia ID token e ID-JAG |
| Server di autorizzazione MCP, tenant 1 | `https://auth.example.com/tenant1` | Rilascia token di accesso per entrambi i server MCP. Il suo issuer ha un percorso. |
| Server di autorizzazione MCP, tenant 2 | `https://auth.example.com/tenant2` | Usato solo quando il server delle note viene spostato |
| Server MCP A | `https://mcp.example.com/notes` | Strumenti per le note: `list_my_notes`, `create_note`, `index_stats` |
| Server MCP B | `https://mcp.example.com/reports` | Strumento per i report: `nightly_summary` |
| Utenti | `00u-alice` (finanza), `00u-bob` (vendite) | La policy aziendale consente alla finanza di leggere e scrivere e alle vendite di sola lettura |

I client sono `notes-desktop` (un'app desktop a cui accede un utente),
`notes-agent` (un agente IA per cui garantisce l'IdP aziendale), e due servizi
senza utenti: `notes-indexer` e `nightly-report-bot`.

## Tre modi per ottenere un token di accesso

### Delega utente con authorization code e PKCE

Questo è il flusso MCP di base. Alice usa un'app desktop. L'app invia il suo browser
al server di autorizzazione MCP con una challenge PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) e un `resource`
parametro ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) che indica il
server MCP. Il token di accesso restituito riguarda Alice ed è destinato a quel singolo
server.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Quando `create_note` restituisce `403 insufficient_scope`, l'app esegue il
[flusso di step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
e richiede l'unione di ciò che aveva richiesto in precedenza e di ciò che la challenge
indica (SEP-2350). Vedi la [trascrizione 01](transcripts/01-user-delegation.md).

### Da macchina a macchina con l'estensione client credentials

Un processo notturno non ha un utente. Dimostra la propria identità con un'asserzione client
firmata ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) e usa la
concessione `client_credentials` . Non c'è browser né schermata di consenso.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Vedi la [trascrizione 02](transcripts/02-client-credentials.md). Mostra anche
`notes-indexer`, un secondo servizio che si autentica con un segreto client.

### Autorizzazione gestita dall'azienda

Alice ha già effettuato l'accesso a un agente IA tramite l'IdP aziendale, quindi l'agente
ha il suo ID token. L'agente chiede all'IdP di scambiare quell'ID token con una
concessione di autorizzazione JWT con asserzione di identità (ID-JAG) usando lo scambio di token
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Poi presenta
l'ID-JAG al server di autorizzazione MCP con la concessione JWT bearer. Alice non vede
alcuna schermata di consenso; è la policy dell'IdP a decidere cosa può fare l'agente.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Vedi la [trascrizione 03](transcripts/03-enterprise-managed-authorization.md). La sua
ultima richiesta invia l'ID-JAG direttamente al server MCP, che lo rifiuta.

## Leggere issuer e audience di ogni token

### Issuer e audience nello scambio ID-JAG

Tre token, due issuer, tre audience. Ogni token è valido solo per il
passaggio successivo. Le etichette sono i valori reali dei claim della fixture e un test
li confronta con i token trasmessi.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- L' **ID token**''s audience è il client SSO. Dimostra che (`notes-agent-sso`). Prova che
  Alice ha effettuato l'accesso all'agente. Non è valido altrove.
- L' **ID-JAG**''s audience è l'issuer del server di autorizzazione MCP. La specifica EMA
  stabilisce che lo scambio di token `audience` "**DEVE** essere l'identificatore issuer del Resource Authorization Server", e che l'
  claim `resource`, se presente,
  "**DEVE** essere il Resource Identifier del MCP Server"
  ([sezione 4 di EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Il **token di accesso**''s audience è il server MCP. Il server di autorizzazione
  "**DEVE**" limitarlo "al MCP Server identificato dal claim `resource` audience
  nell'ID-JAG" (sezione 5.1 di EMA).

Il server MCP accetta solo `at+jwt` token
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) provenienti dal proprio
server di autorizzazione, con se stesso come audience. Ecco perché non accetta mai
un ID-JAG, anche se Alice è il subject di entrambi.

### Issuer e audience nel contratto client credentials

In M2M, il client rilascia la propria asserzione e non c'è alcun utente.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

L'estensione client credentials stabilisce che i claim `iss` e `sub` dell'asserzione siano l'
ID client e che il suo claim `aud` sia l'identificatore issuer del server di autorizzazione "come
unico valore", non l'URL dell'endpoint del token
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
La fixture rifiuta un'asserzione destinata all'endpoint del token e
rifiuta un'asserzione riprodotta.

### Tutti i token del laboratorio

| Token | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | Agisce per | Verificato da |
| --- | --- | --- | --- | --- | --- |
| Token di accesso per delega utente | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, tramite `notes-desktop` | server MCP A |
| Asserzione client | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nessuno. Dimostra l'identità del client. | Server di autorizzazione MCP |
| Token di accesso client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Il servizio stesso | server MCP B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, che accede all'agente | L'agente |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, tramite `notes-agent` | server di autorizzazione MCP |
| Token di accesso EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, tramite `notes-agent` | server MCP A |

Un token per il server B viene rifiutato dal server A, così come un token con entrambi i
server nella sua audience, un token del tenant 2, un token che indica l'issuer radice
`https://auth.example.com`e un token scaduto. Tutti vengono rifiutati.
`401 invalid_token`.

## Identità di servizio e delega utente

Entrambe le estensioni evitano il browser, quindi è facile confonderle. La differenza riguarda
il soggetto del token. Qui, `notes-indexer` usa client credentials e
`notes-agent` usa EMA sullo stesso server delle note.

| Domanda | Client credentials (identità di servizio) | Autorizzazione gestita dall'azienda (delega utente) |
| --- | --- | --- |
| Estensione | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Chi avvia | Un processo pianificato, senza utenti presenti | Alice, tramite un agente IA a cui ha effettuato l'accesso |
| Chi garantisce per il chiamante | Il client stesso, con un segreto o un'asserzione firmata | L'IdP aziendale, con un ID-JAG relativo ad Alice |
| Concessione presso il server di autorizzazione MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Reindirizzamento del browser | Nessuno | Nessuno. L'agente non visita mai l'endpoint di autorizzazione del server MCP. |
| Token di accesso `sub` | `notes-indexer`, il client | `00u-alice`, l'utente |
| Token di accesso `client_id` | `notes-indexer` | `notes-agent` |
| Token di accesso `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Chi limita gli scope | L'autorizzazione concessa dal server di autorizzazione a quel client (`notes:read`) | La policy IdP per il gruppo dell'utente, poi il server di autorizzazione |
| `list_my_notes` (agisce per un utente) | 403 `user_delegation_required` | 200, agisce per `00u-alice` |
| `index_stats` (strumento del servizio) | 200, nessun utente: il servizio agisce in quanto tale | 200, agendo per conto di `00u-alice` |
| Token di aggiornamento | Nessuno. Richiedi un nuovo token con le stesse credenziali. | Nessuno. Ottieni un nuovo ID-JAG dall'IdP. |

Un token con credenziali client ha `sub` uguale a `client_id`. Il server delle note
lo interpreta come «nessun utente» e rifiuta gli strumenti che agiscono per conto di un utente. È una
politica del server in questo laboratorio, non una regola dell'estensione. Il server decide quali
strumenti può chiamare un servizio. Non consentire mai a un client ID che per caso coincide con il
subject di un utente di agire come quell'utente; il server di autorizzazione di questo laboratorio rifiuta di
registrare un client di questo tipo.

La politica funziona allo stesso modo tramite EMA. Bob lavora nelle vendite, quindi l'IdP gli concede
`notes:read` solo. Quando `create_note` richiede `notes:write`, l'agente aumenta i privilegi,
ma l'IdP continua a consentire solo la lettura e l'agente si ferma con
`403 insufficient_scope` anziché riprovare.

## Negoziare l'estensione e ricorrere a un ripiego se manca

Le estensioni sono facoltative: «Le estensioni sono facoltative e non sono mai attive per impostazione predefinita»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Ciascuna parte dichiara ciò che supporta:

- Il client elenca l'estensione in ogni
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Le
  trascrizioni la mostrano in ogni `tools/call`.
- Per EMA, il client controlla nei metadati del server di autorizzazione MCP la presenza di
  `urn:ietf:params:oauth:grant-profile:id-jag` nella
  `authorization_grant_profiles_supported` (sezione 6 di EMA), e nei metadati dell'IdP la presenza di
  nei metadati `urn:ietf:params:oauth:token-type:id-jag` nella
  `identity_chaining_requested_token_types_supported`.
- Per le credenziali client, il server di autorizzazione elenca `client_credentials`
  nella `grant_types_supported`. Un server MCP può anche annunciare l'estensione nelle
  proprie `server/discover` capacità, che l'estensione definisce facoltative ma
  consigliate.

Quando una delle parti non supporta un'estensione, «la parte che la supporta deve
ricorrere al comportamento del protocollo di base oppure rifiutare la richiesta con un
errore appropriato, se l'estensione è obbligatoria»
([Degradazione controllata](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Il laboratorio verifica entrambi i casi:

| Situazione | Comportamento del client | Accesso concesso |
| --- | --- | --- |
| Il server di autorizzazione non annuncia il profilo ID-JAG e l'agente dispone di un ripiego | Usa il flusso di autorizzazione con codice di base. Non contatta mai l'IdP. | Lo stesso `notes:read` che avrebbe richiesto |
| Lo stesso, ma l'agente richiede EMA | Genera `ExtensionUnavailable` prima di inviare qualsiasi richiesta di token | Nessuno |
| Il server di autorizzazione non supporta `client_credentials` | Genera `ExtensionUnavailable`. Non vengono inviate credenziali. | Nessuno |
| Il server MCP non annuncia l'estensione per le credenziali client | Funziona comunque: sono i metadati del server di autorizzazione a determinare | `reports:read` solo |

Ricorrere a un ripiego non significa mai chiedere di più. Il client di ripiego richiede gli
scope indicati dal server MCP, non qualsiasi cosa avrebbe potuto consentire l'estensione. Vedi la
[trascrizione 04](transcripts/04-extension-not-advertised.md).

## Individuare i metadati di un issuer con percorso

L'issuer del tenant 1 include un percorso: `https://auth.example.com/tenant1`. Esistono due
modi per inserire un `/.well-known/` nome in un URL di questo tipo:

- **Inserimento nel percorso** colloca il nome well-known tra l'host e il percorso.
- **Aggiunta al percorso** aggiunge il nome well-known dopo il percorso.

Per gli URL dell'issuer con componenti di percorso, «i client **DEVONO** provare gli endpoint nel seguente
ordine di priorità»
([Individuazione del server di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadati del server di autorizzazione OAuth 2.0 con inserimento nel percorso:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Individuazione OpenID Connect con inserimento nel percorso:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Individuazione OpenID Connect con aggiunta al percorso:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Per un issuer senza percorso, come l'IdP, il client prova
`/.well-known/oauth-authorization-server` e poi
`/.well-known/openid-configuration` nella radice.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

La fixture può fornire i metadati del tenant 1 in tutti e tre gli URL. Fornisce anche
alla radice dell'host un elemento esca che dichiara l'issuer `https://auth.example.com`
e offre uno scope `notes:admin` . Il client si ferma al primo `200`, non
richiede mai l'URL radice e rifiuta qualsiasi documento il cui `issuer` non corrisponda esattamente a
l'issuer cercato. La specifica dice che, se gli issuer non corrispondono,
«il client **NON DEVE** usare i metadati». L'SDK Python MCP crea lo stesso
elenco e un test confronta i due. Vedi la
[trascrizione 05](transcripts/05-pathful-issuer-discovery.md), in cui i primi due
URL restituiscono `404`.

## Non fare affidamento su un token di aggiornamento

Le regole relative ai token di [aggiornamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) concedono ai client un permesso, non una garanzia. Un client "**PUÒ** aggiungere
`offline_access` al parametro `scope` « quando il server di autorizzazione lo elenca in
nei propri `scopes_supported`, e "**NON DEVE** presumere che i token di aggiornamento vengano
rilasciati; l'AS mantiene la propria discrezionalità». I server MCP "**NON DOVREBBERO**" elencare
`offline_access` nei metadati delle risorse protette.

Il tenant 1 elenca `offline_access` e la concessione `refresh_token` , ma in questo
scenario sceglie di non rilasciare un token. Concede `notes:read` e ignora
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Il client non riprova con scope aggiuntivi e non invia una richiesta di aggiornamento
per cui non dispone di un token. Quando il token di accesso scade, effettua nuovamente l'autorizzazione
esattamente con gli scope richiesti la prima volta. Vedi la
[trascrizione 06](transcripts/06-refresh-token-declined.md).

Nel laboratorio valgono ovunque due regole correlate:

- Un aggiornamento non amplia mai gli scope. Una richiesta di aggiornamento che chiede più di quanto concesso
  originariamente riceve `invalid_scope`
  ([la sezione 6 di RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  un token di aggiornamento non può essere usato per un'altra risorsa e ciascun token di aggiornamento ruotato
  è valido una sola volta. Per ottenere più scope occorre sempre chiederli di nuovo all'utente.
- I token di accesso EMA non sono accompagnati da un token di aggiornamento. Il server di autorizzazione
  «NON DOVREBBE restituire un Refresh Token» per un ID-JAG e il client ottiene un nuovo
  ID-JAG alla scadenza del token di accesso
  ([sezione 4.4.3 di ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Verificare tre issuer distinti

Il termine «issuer» ricorre in tre verifiche separate, ognuna delle quali blocca un attacco
diverso:

| Verifica | Confronto | Con | Regola | In caso di mancata corrispondenza |
| --- | --- | --- | --- | --- |
| Issuer dei metadati | `issuer` nei metadati | L'issuer usato per costruire l'URL | [sezione 3.3 di RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Non usare i metadati |
| Issuer della risposta di autorizzazione | `iss` nella risposta di reindirizzamento verso la tua app | L'issuer a cui hai inviato l'utente | [sezione 2.4 di RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Non riscattare il codice e non mostrare l'errore |
| Issuer del token di accesso | `iss` claim nel token | Il server di autorizzazione del server MCP | [sezione 4 di RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

La seconda verifica blocca un attacco di confusione, in cui un server di autorizzazione malevolo
induce l'app a inviargli il codice di un altro server. I client MCP "**DEVONO**
applicare la convalida descritta nella sezione 2.4 di RFC 9207 prima di trasmettere il
codice di autorizzazione a qualsiasi endpoint di token» e devono confrontare le stringhe in modo semplice,
senza conversione tra maiuscole e minuscole né normalizzazione della barra finale
([Convalida della risposta di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` nella risposta | Azione del client |
| --- | --- | --- |
| `true` | Presente | Confronta con l'issuer registrato |
| `true` | Assente | Rifiuta la risposta |
| `false` oppure assente | Presente | Confronta con l'issuer registrato |
| `false` oppure assente | Assente | Procedi |

I test del laboratorio verificano tutte le righe della tabella rispetto all'SDK Python MCP
`validate_authorization_response_iss`, e controllano che una mancata corrispondenza arresti il
client prima di qualsiasi richiesta di token. L'esempio TypeScript in
[sicurezza MCP](../../02-Security/samples/cimd-dcr-auth/README.md) esegue le stesse
verifiche in
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«una mancata corrispondenza dell'issuer deve interrompere l'esecuzione prima dello scambio del token».

> [!WARNING]
> Il subject di un token non indica chi lo ha emesso. Sia l'ID-JAG sia il token di accesso
> riguardano `00u-alice`. Verifica sempre `iss`, `aud`, e `typ`
> insieme, e considera attendibili solo gli issuer che hai configurato.

## Registrarsi una sola volta per ogni server di autorizzazione

I client che supportano tutte le opzioni "**DOVREBBERO**" registrarsi in quest'ordine
([Registrazione del client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Informazioni del client preregistrato per quel server di autorizzazione.
2. Un documento di metadati dell'ID client (CIMD), quando il server di autorizzazione lo imposta
   `client_id_metadata_document_supported`.
3. Registrazione dinamica del client (DCR), deprecata e mantenuta per
   compatibilità con le versioni precedenti.
4. Chiedi all'utente.

Le credenziali appartengono al server di autorizzazione che le ha rilasciate. I client
"**DEVONO** associare tali credenziali al server di autorizzazione specifico
che le ha rilasciate, usando come chiave l'«identificatore del server di autorizzazione», e `issuer` devono
"**NON** riutilizzare credenziali client provenienti da un altro server di autorizzazione»
(stessa pagina, Associazione al server di autorizzazione).

Nella [trascrizione 07](transcripts/07-client-registration.md), il server delle note
passa dal tenant 1 al tenant 2. Tre client desktop dispongono di `notes-desktop`,
credenziali rilasciate dal tenant 1, quindi nessuno le invia al tenant 2:

- Il client CIMD usa il proprio ID client HTTPS, valido per qualsiasi server di autorizzazione
  che supporti CIMD. Non contatta mai l'endpoint di registrazione.
- Un client DCR che omette `application_type` viene rifiutato, perché OIDC
  lo considera `web` e un'app `web` non può usare un URI di reindirizzamento loopback. I client DCR
  client "**DEVONO** specificare un `application_type`".
- Un client DCR che invia `application_type: "native"` ha esito positivo e memorizza il
  nuovo ID client sotto l'issuer del tenant 2.

Neanche DCR può creare un'identità di servizio. In questo laboratorio, il server di autorizzazione
registra solo client pubblici con le concessioni `authorization_code` e
`refresh_token` e un documento CIMD non può concedersi da solo
`client_credentials`.

## Inviare metadati della richiesta verificabili dal server

Ogni richiesta MCP nelle trascrizioni include `Mcp-Method` e `Mcp-Name`
intestazioni insieme al corpo JSON-RPC
([HTTP in streaming](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Il server MCP fixture verifica il token, poi rifiuta una richiesta le cui intestazioni
non corrispondono al corpo, con HTTP `400` e un errore JSON-RPC `-32020`, prima di
eseguire qualsiasi strumento. Il
client invia inoltre la versione del protocollo e le informazioni sul client in `_meta` a ogni
richiesta, perché nessuna sessione le memorizza.

## Eseguire il laboratorio

Segui la [soluzione Python](solution/python/README.md) per la configurazione, poi esegui la
demo da `solution/python`:

```powershell
python -W error demo.py
```

La demo esegue otto scenari e stampa un singolo report JSON. Le trascrizioni HTTP incluse nel repository
mostrano le stesse richieste sul filo:

| Trascrizione | Elementi da osservare |
| --- | --- |
| [01 Delega dell'utente](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` nella risposta di reindirizzamento, aumento dei privilegi a `notes:read notes:write` |
| [02 Credenziali client](transcripts/02-client-credentials.md) | Asserzione client, `sub` equivale a `client_id`, `403 user_delegation_required` |
| [03 Autorizzazione gestita dall'azienda](transcripts/03-enterprise-managed-authorization.md) | Scambio di token `audience`, concessione JWT bearer, ID-JAG rifiutato dal server MCP |
| [04 Estensione non annunciata](transcripts/04-extension-not-advertised.md) | Nessuna richiesta all'IdP, ripiego sul flusso di autorizzazione con codice |
| [05 Individuazione di un issuer con percorso](transcripts/05-pathful-issuer-discovery.md) | Due `404` risposte, poi metadati al terzo URL |
| [06 Token di aggiornamento rifiutato](transcripts/06-refresh-token-declined.md) | `offline_access` richiesto, `notes:read` concesso, nuova autorizzazione |
| [07 Registrazione del client](transcripts/07-client-registration.md) | CIMD, una richiesta DCR rifiutata, quindi `application_type` `native` |

### Output previsto

Il report è abbreviato qui: alcune chiavi sono omesse e ogni valore mostrato
corrisponde esattamente alla demo. Un test confronta questo blocco con `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Verificare il comportamento

Da `solution/python`, eseguire:

```powershell
python -W error -m pytest -q
```

Sono previsti 33 test superati. Ogni test termina con un controllo che legge il registro
delle richieste, verifica ogni token emesso o accettato e lo confronta con i
limiti definiti dalla configurazione: gli ambiti specificati da ciascun server MCP, le quote di ciascun
servizio e le policy IdP di ciascun gruppo. Anche un rinnovo viene verificato
rispetto alla concessione da cui proviene. Nessun test può quindi passare se un flusso
amplia silenziosamente l'accesso; inoltre, un meta-test dimostra che il controllo rileva ogni tipo di ampliamento.

| Criterio | Test |
| --- | --- |
| Gli emittenti e i destinatari nel diagramma dello scambio ID-JAG corrispondono a token reali | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Gli emittenti e i destinatari nel diagramma del contratto delle credenziali client corrispondono a token reali | `test_c1_client_credentials_contract_issuers_and_audiences` |
| La tabella sull'identità del servizio rispetto alla delega utente corrisponde ai dati di test | `test_c2_service_identity_versus_user_delegation_table` |
| Solo metadati locali, con i socket disabilitati | `test_c3_all_metadata_comes_from_local_fixtures` |
| Emittente con percorso: inserimento, poi aggiunta, nell'ordine SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Il server di autorizzazione rifiuta un token di aggiornamento e il client richiede una nuova autorizzazione con gli stessi ambiti | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delega utente con PKCE e `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tre destinatari distinti e il server MCP non accetta mai un ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Un token con destinatario errato viene rifiutato | `test_wrong_audience_token_rejected` |
| Ripiego quando EMA non è annunciato | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Credenziali client non supportate | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` la mancata corrispondenza viene rifiutata prima della richiesta del token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| I tre controlli dell'emittente sono distinti | `test_three_issuer_checks_are_distinct` |
| Un rinnovo non amplia mai l'ambito | `test_refresh_never_broadens_scope` |
| EMA rinnova con un nuovo ID-JAG, non con un token di aggiornamento | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Il server di autorizzazione rifiuta gli ID-JAG non validi: destinatario errato `aud`, `resource`, `client_id`, `typ`, oppure chiave di firma errata, scaduto, senza oggetto o con un ambito oltre i limiti dell'ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| L'IdP applica la policy di gruppo e le regole sui destinatari durante lo scambio del token | `test_idp_enforces_policy_on_token_exchange` |
| Le credenziali client rispettano le quote di ciascun servizio | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Entrambi gli endpoint dei token rifiutano più metodi di autenticazione del client con HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` e `Mcp-Name` deve corrispondere al corpo | `test_mcp_request_headers_must_match_body` |
| Credenziali associate all'emittente | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ordine di registrazione, CIMD e DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| I provider dell'SDK Python MCP funzionano con i dati di test | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Il controllo rileva gli ampliamenti | `test_audit_detects_each_kind_of_broadening` |
| Le trascrizioni e questo README corrispondono ai dati di test | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

La [versione TypeScript](solution/typescript/README.md) esegue i test con lo
stesso controllo. Da `solution/typescript`, eseguire `npm ci`, `npm run build`, e
`npm test`. Coprono i tre destinatari, il rifiuto del destinatario errato, il
ripiego e il relativo fallimento corretto, la mancata corrispondenza `iss` RFC 9207, il token di
aggiornamento rifiutato, la discovery con percorso e le credenziali associate all'emittente.

## Prova con un tenant reale

Per ripetere il laboratorio con un provider di identità reale, controlla prima i suoi
metadati pubblicati. Cerca `authorization_grant_profiles_supported` sul server di autorizzazione MCP e
sull'IdP. Se manca uno dei due, il provider non supporta EMA e il client `identity_chaining_requested_token_types_supported`
dovrebbe ricorrere al ripiego come nella trascrizione 04. Poi confronta i token decodificati
con la tabella in
Ogni token del laboratorio [Ogni token del laboratorio](#every-token-in-the-lab).

> [!NOTE]
> Questo laboratorio non è stato eseguito con Microsoft Entra ID, Okta o altri
> IdP ospitati. Non è stato
> **VERIFICATO** qui se un determinato provider emetta ID-JAG e con quali claim. La lezione [su Entra ID](../mcp-security-entra/README.md)
> mostra una configurazione funzionante di delega utente con un tenant reale.

## Cosa non verifica questo laboratorio

Questi aspetti non rientravano nei test eseguiti e ciascuno è contrassegnato come **NON VERIFICATO**:

- Il comportamento dei provider di identità reali, inclusi Microsoft Entra ID e Okta.
- Rete reale e TLS. Tutte le richieste sono chiamate di funzione in-process.
- Le parti del laboratorio Python non ripetute dalla versione TypeScript, come
  i test dei provider dell'SDK e la registrazione CIMD e DCR. Sono elencate nel relativo README.
- Il linting Markdown e il rendering Mermaid di questo README.
- La piena conformità del server MCP. Il server dei dati di test risponde `tools/call` solo.
  L'oggetto capabilities è quello che un risultato `server/discover` includerebbe,
  ma non serve il metodo `server/discover` .
- Asserzioni SAML o token di aggiornamento dell'IdP come soggetto dello scambio del token.
- Gestione delle chiavi in produzione. I dati di test generano chiavi usa e getta all'avvio.

## Relazione con le altre lezioni

- [Sicurezza MCP](../../02-Security/README.md) introduce OAuth per MCP e include l'esempio TypeScript per CIMD e DCR.
  l'esempio TypeScript per CIMD e DCR.
- [Entra ID](../mcp-security-entra/README.md) emette token di accesso Entra generici per la
  delega utente. Non mostra lo scambio ID-JAG.
- [Demo OAuth 2.0](../mcp-oauth2-demo/README.md) esegue un server di autorizzazione Spring
  con `client_credentials`. È precedente al contratto dell'estensione delle
  credenziali client, ad esempio per quanto riguarda il destinatario dell'asserzione client.

## Provenienza delle fonti

Verificato il 2026-12-03 rispetto alle pagine pubblicate qui sotto. Entrambe le estensioni
di autorizzazione sono indicate come **Stabili** nella
[panoramica delle estensioni](https://modelcontextprotocol.io/extensions/overview).

### Fonti normative

| Argomento | Fonte | Stato |
| --- | --- | --- |
| EMA: scambio del token `audience` e `resource` (MUST), destinatario del token di accesso (MUST), discovery tramite `authorization_grant_profiles_supported` | [Panoramica EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Specifiche EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) sezioni 4, 5.1, 6 | SEP-990, Stabile |
| Formato ID-JAG, `typ` `oauth-id-jag+jwt`, nessun token di aggiornamento (SHOULD NOT), metadati IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) sezioni 4.4.1, 4.4.3, 7 | Internet-Draft IETF |
| Credenziali client: asserzione `iss`, `sub`, e `aud` (solo emittente), capacità del client in `_meta`, annuncio facoltativo del server | [Credenziali client OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Specifiche 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stabile |
| Le estensioni sono facoltative; usare il ripiego o rifiutare se non supportate | [Panoramica delle estensioni](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Attuale |
| Ordine di discovery dell'emittente con percorso (MUST), emittente dei metadati esatto (MUST) | [Discovery del server di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), nessun token di aggiornamento presunto (MUST NOT), non nei metadati della risorsa (SHOULD NOT) | [Token di aggiornamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| La richiesta di step-up include l'unione degli ambiti | [Flusso di autorizzazione step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Risposta di autorizzazione `iss` convalida (MUST), nessuna normalizzazione (MUST NOT) | [Convalida della risposta di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ordine di registrazione (SHOULD), `application_type` (MUST), credenziali associate all'emittente (MUST) | [Registrazione del client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR deprecato |
| Il rinnovo non può ampliare l'ambito | [RFC 6749 sezione 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Gli URL dei metadati e l'emittente corrispondono | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) sezioni 3.1 e 3.3 | RFC |
| Token di accesso `typ` `at+jwt` e `iss` e `aud` controlli | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) sezione 4 | RFC |
| Scambio di token, concessione JWT bearer e asserzioni client, PKCE, indicatori di risorsa, metadati delle risorse protette | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Prassi del laboratorio, non specifiche

- L' `user_delegation_required` errore e la regola per cui i token di servizio non possono
  chiamare strumenti utente sono policy del server di questo laboratorio.
- La policy di gruppo dell'IdP, le quote di ambito per servizio e la scelta del
  server di autorizzazione di eliminare `offline_access` sono impostazioni dei dati di test.
- Richiedere una nuova autorizzazione con gli stessi ambiti dopo il rifiuto di un token di aggiornamento è una prassi sicura
  che deriva dal MUST NOT indicato sopra. Le specifiche non
  prescrivono cosa debba fare il client in seguito.
- Rifiutare un ID client che corrisponde a un soggetto utente, rifiutare asserzioni
  riprodotte e limitare la durata delle asserzioni a 300 secondi sono scelte di
  irrobustimento della sicurezza.
- `X-Fixture-User` simula una sessione del browser. I server di autorizzazione reali
  usano cookie e una pagina di accesso.

Torna a [Argomenti avanzati](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->