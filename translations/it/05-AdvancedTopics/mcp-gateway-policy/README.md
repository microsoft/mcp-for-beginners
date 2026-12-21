# Policy del gateway: autorizzare la richiesta che il gateway inoltra effettivamente

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Molte distribuzioni MCP collocano un gateway davanti al server. Il gateway instrada,
limita la frequenza e autorizza il traffico, spesso senza analizzare JSON. Dal
2026-07-28, i client HTTP copiano il metodo JSON-RPC, il nome dello strumento o della risorsa,
e gli argomenti selezionati dello strumento nelle intestazioni HTTP, così i gateway possono svolgere queste operazioni
in modo efficiente. Queste intestazioni sono dichiarazioni del client, non fatti. In questo laboratorio
creerai un gateway che verifica che le intestazioni corrispondano al corpo, autentica il
token e poi autorizza in base al token e al corpo che inoltra, mai soltanto in base
a un'intestazione.

Pensa alla reception di un edificio per uffici. Il tuo badge visitatore dice «Piano 3,
riunione con Sam». La guardia verifica che il badge corrisponda alla prenotazione nel
registro visitatori, controlla il tuo documento d'identità e decide in base alla prenotazione e al documento
d'identità. Se il badge non corrisponde alla prenotazione, torni alla reception; un badge da solo non apre mai una porta.
e un badge da solo non apre mai una porta.

## Obiettivi di apprendimento

- Verificare `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, e `Mcp-Param-*`
  rispetto al corpo JSON-RPC e rifiutare una mancata corrispondenza con HTTP 400 e `-32020`.
- Annotare un argomento non segreto dello strumento con `x-mcp-header`, e riconoscere le
  annotazioni vietate dalla specifica.
- Mantenere l'autenticazione (firma, emittente, destinatario, scadenza) separata dall'
  autorizzazione (ambiti), e dimostrare che le intestazioni proiettate non concedono mai l'accesso.
- Restituire una `403 insufficient_scope` richiesta di autorizzazione aggiuntiva, quindi eseguire un passaggio limitato che
  richiede l'unione degli ambiti e gestisce il rifiuto dell'utente.
- Trasportare il contesto di traccia W3C `traceparent`, `tracestate`, e `baggage` attraverso il passaggio MCP verso un
  provider a valle, eliminando i dati sensibili durante il percorso.
- Riprovare una scrittura la cui risposta è andata persa usando un nuovo ID di richiesta e la stessa
  chiave operazione, in modo che la scrittura venga eseguita una sola volta.

## Prerequisiti

Completa [Saluto MCP protetto da OAuth](../mcp-oauth2-demo/README.md),
[Instradare le richieste agli strumenti MCP](../mcp-routing/README.md), e
[Richieste senza stato e handle espliciti](../../03-GettingStarted/17-stateless-core/README.md).
L'esempio [di autorizzazione CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
introduce le verifiche delle intestazioni e di RFC 9207 su cui si basa questo laboratorio.

| Linguaggio | Runtime | SDK con versione fissata | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluzione Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` e `@modelcontextprotocol/client` 2.4.0 | [Soluzione TypeScript](solution/typescript/README.md) |

Non servono un abbonamento cloud, un identity provider reale né credenziali di
produzione. Tutto viene eseguito su `127.0.0.1` con un emittente locale la cui chiave di firma
è pubblica di proposito, quindi non riutilizzarla mai. La policy di Azure API Management
alla fine di questa lezione è un esercizio facoltativo e non testato.

## Flusso della richiesta

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Ogni soluzione ha le stesse quattro parti:

| Parte | Python | TypeScript | Funzione |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Convalida, autentica, autorizza, registra uno span e inoltra gli esatti byte verificati. |
| Server MCP | `server.py` | `src/server.ts` | Espone `get_forecast(region)` e `book_slot(operation_key, region, slot)`, ricontrolla gli ambiti e chiama il provider. |
| Client host | `client.py` | `src/client.ts` | Replica le intestazioni, richiede ambiti aggiuntivi, propaga il contesto di traccia e riprova in sicurezza le risposte perse. |
| Emittente del laboratorio | `tokens.py` | `src/tokens.ts` | Emette e verifica token HS256 ed esegue una simulazione del consenso e dello scambio di codici. |

## Eseguire il laboratorio

Da [`solution/python`](solution/python/README.md), installa l'SDK con versione fissata ed
esegui il client host. Avvia il provider, il server MCP e il gateway
su porte loopback libere.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Output previsto:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Output | Cosa mostra |
| --- | --- |
| `tools/list` | Nessuno dei due strumenti è escluso, quindi entrambe le `x-mcp-header` annotazioni sono valide. |
| `same_trace` | Lo span del server condivide l'ID di traccia dell'host. |
| `provider hop` | L'host ha inviato `tenant=contoso,user.email=alice@example.com`. Solo il `tenant` membro consentito ha raggiunto il provider. |
| `step-up consent` | Il token aveva `forecast:read`. La `book_slot` richiesta di autorizzazione aggiuntiva chiedeva `slots:book`, e il client ha richiesto l'unione di entrambi. |
| `book_slot` | Il gateway ha eliminato la prima risposta dopo la conferma della prenotazione. Il nuovo tentativo ha usato un nuovo ID di richiesta e la stessa chiave operazione, così l'archivio ha riprodotto la prenotazione invece di crearne una seconda. |

La soluzione TypeScript contiene solo test. Da
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Verificare le intestazioni di instradamento rispetto al corpo

Un client Streamable HTTP invia queste intestazioni a ogni POST. Un gateway può
leggerle senza analizzare JSON, quindi deve prima verificarne la correttezza.

| Intestazione | Origine nel corpo | Obbligatoria per |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Ogni richiesta |
| `Mcp-Method` | `method` | Ogni richiesta |
| `Mcp-Name` | `params.name` | `tools/call` e `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Un metodo che non specifica nulla, ad esempio `tools/list` oppure `server/discover`, non ha alcun
`Mcp-Name`, e il gateway lo accetta:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Parti da una richiesta valida e modifica un elemento: il gateway la rifiuta
prima di inoltrare qualsiasi cosa. Sono gli stessi casi negativi che l'esempio di sicurezza
[della versione 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
invia al proprio server:

| Modifica a una richiesta valida | Risultato | Test Python |
| --- | --- | --- |
| Rimuovi `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Invia `Mcp-Method: tools/list` con un `tools/call` corpo | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Invia `tools/call` senza `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Invia `resources/read` con `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Rimuovi `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Invia `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` con `data.supported` | `test_older_protocol_version_rejected_400_32022` |

La richiesta valida `tools/list` qui sopra, senza `Mcp-Name`, è
`test_tools_list_without_mcp_name_passes`.

Per `resources/read`, `Mcp-Name` trasporta l'URI, ad esempio
`Mcp-Name: forecast://regions`. Un valore che non può essere trasmesso come ASCII semplice usa
il `=?base64?...?=` segnaposto, e il gateway lo decodifica prima del confronto.

Il gateway esegue i controlli in un ordine fisso e ogni errore interrompe la
richiesta prima che venga inoltrata qualsiasi cosa:

1. Rifiuta una richiesta proveniente da un browser `Origin` (403), un corpo non JSON (415)o un corpo che supera
   64 KB (413).
2. Autentica il token bearer (401).
3. Analizza una richiesta JSON-RPC (`-32700` oppure `-32600`).
4. Rifiuta un'intestazione di instradamento ripetuta, un `MCP-Protocol-Version`
   (`-32020`)mancante o una versione non supportata dal gateway (`-32022`).
5. Verifica `Mcp-Method` e `Mcp-Name` rispetto al corpo (`-32020`).
6. Cerca lo strumento o il metodo nella policy del gateway. Tutto ciò che non è elencato viene
   403 `access_denied`.
7. Verifica ogni intestazione `Mcp-Param-*` rispetto agli argomenti dello strumento (`-32020`).
8. Verifica gli ambiti (403 `insufficient_scope`).
9. Registra uno span del gateway e inoltra i byte convalidati.

Un'intestazione che non corrisponde al corpo causa HTTP 400 e un errore JSON-RPC,
ad esempio:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Replicare un argomento non segreto con `Mcp-Param-Region`

Un server può chiedere ai client di copiare un argomento dello strumento in un' `Mcp-Param-{Name}`
intestazione. La regione delle previsioni non è segreta, quindi il server Python la annota:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` quindi restituisce questo schema della proprietà e il client invia
`Mcp-Param-Region: north` a ogni chiamata:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

La specifica considera non valida un'annotazione se il suo valore è vuoto, non è
un token RFC 9110 o è una ripetizione di un'altra annotazione senza distinzione tra maiuscole e minuscole. È
inoltre non valida su un `number`, `object`o un `array` parametro, oppure su una proprietà
raggiunta tramite `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
o `$ref`. I client devono escludere dagli strumenti disponibili quelli con annotazioni non valide.
L'SDK Python va oltre e rifiuta di registrare lo strumento.

> [!IMPORTANT]
> Proxy, bilanciatori del carico e log possono vedere i valori delle intestazioni. Non annotare mai una
> password, una chiave API, un token o dati personali. La specifica afferma che i server
> **NON DOVREBBERO** farlo.

Il gateway inoltra anche un' `Mcp-Param-*` intestazione che non riconosce, come richiesto dalla
specifica, ma tale intestazione non modifica mai una decisione della policy.

## Autenticare, poi autorizzare in base al corpo

Il gateway esegue due controlli separati e un test copre ciascun errore per
conto proprio.

**L'autenticazione** risponde a «Chi sta chiamando?». Il gateway verifica la
firma, `iss`, `aud`e `exp`. Un token di un altro emittente non supera la verifica, nemmeno
se contiene tutti gli ambiti; anche un token emesso per un'altra risorsa non supera la verifica
perché il destinatario deve essere l'URL di questo gateway. Entrambi producono 401. `invalid_token`.
Una richiesta senza token restituisce 401 senza codice di errore, oltre a `scope` e
`resource_metadata` così il client sa da dove iniziare:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**L'autorizzazione** risponde a «Questo chiamante può fare ciò che chiede il corpo?». Il gateway
legge il nome dello strumento dal corpo (dopo aver confermato che le intestazioni corrispondono) e
cerca l'ambito richiesto. `slots:admin` implica `slots:book`, perché
i server devono tenere conto delle gerarchie degli ambiti. Se manca un ambito, viene restituita un'unica
richiesta di autorizzazione aggiuntiva che elenca tutti gli ambiti necessari per l'operazione:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Le intestazioni proiettate non autorizzano mai. Una richiesta le cui intestazioni indicano
`get_forecast` mentre il corpo chiama `book_slot` non supera il controllo delle intestazioni prima che
venga eseguita qualsiasi logica sugli ambiti. L'identità del chiamante deriva solo dal claim `sub`
del token. Il gateway ignora `clientInfo` e inoltra solo un elenco consentito di
intestazioni, quindi un'intestazione come `X-User: admin` non raggiunge mai il server.

Il server MCP convalida nuovamente lo stesso token e ricontrolla gli ambiti, così una richiesta
che aggira il gateway non può comunque fare più di quanto consenta il token. Quando il
server chiama il provider, usa le proprie credenziali, mai il token dell'utente.

## Richiedere ambiti aggiuntivi quando ne manca uno

Quando l'host riceve `403 insufficient_scope`, esegue queste operazioni:

1. Legge `scope` dalla richiesta di autorizzazione aggiuntiva.
2. Richiede l'unione degli ambiti richiesti in precedenza e di quelli indicati nella richiesta di
   autorizzazione aggiuntiva. In Python, `union_scopes()` da `mcp.client.auth.utils` esegue questa operazione.
3. Esegue il consenso. L'emittente del laboratorio richiama una funzione di callback per il consenso che un test può configurare
   per approvare, rifiutare o concedere solo alcuni ambiti.
4. Convalida `iss` nella risposta di autorizzazione rispetto all’issuer registrato
   prima di riscattare il codice (RFC 9207).
5. Riprova una volta la richiesta originale con il nuovo token e un nuovo ID richiesta.

Il client consente un solo passaggio di autorizzazione aggiuntiva per server e operazione. Se l’utente
rifiuta, il client genera `StepUpDeclined`, conserva il token esistente e
non richiede nuovamente l’autorizzazione per quell’operazione. Le chiamate già consentite dal vecchio token
continuano a funzionare. Se l’issuer concede solo alcuni degli ambiti, il nuovo tentativo
fallisce e il client si ferma, senza entrare in un ciclo.

> [!NOTE]
> L’issuer di laboratorio non prevede reindirizzamento del browser, PKCE, discovery o registrazione del client.
> Mostra soltanto il consenso, l’unione degli ambiti, `iss`e la logica di nuovo tentativo. Usa
> l’ [esempio di autorizzazione CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> oppure un provider di identità reale per il flusso completo del codice di autorizzazione.

## Mantieni una traccia attraverso il passaggio MCP

L’host inserisce il contesto di traccia W3C nella richiesta `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Ogni passaggio avvia uno span figlio con lo stesso ID di traccia e un nuovo ID span:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Gli span del gateway e del server sono fratelli perché il gateway inoltra il
corpo senza modificarlo, quindi `_meta.traceparent` continua a identificare lo span dell’host. Per fare in modo che il
gateway sia il genitore del server, dovrebbe riscrivere il corpo appena
convalidato.

Nel passaggio al provider, il server invia la traccia nelle intestazioni HTTP standard. Inoltra
il contesto di traccia `tracestate` solo quando `traceparent` è analizzato correttamente e conserva solo
le chiavi baggage consentite. Rimuove le proprietà dei membri delimitate da punto e virgola
perché la lista consentita delle chiavi non autorizza tali proprietà. Questo rimuove
`user.email` sia come membro separato sia come proprietà di `tenant`. Un
`traceparent` non valido non fa fallire la chiamata. Il server avvia una nuova traccia e rimuove
`tracestate`, come richiesto da W3C Trace Context.

## Riprova una risposta persa senza ripetere gli effetti collaterali

Il 2026-07-28, un flusso di risposta interrotto perde la richiesta in corso. Non c’è
alcuna `Last-Event-ID` riproduzione. Il client deve inviare di nuovo la richiesta con un nuovo
ID richiesta, quindi l’applicazione deve rendere sicuro il nuovo tentativo.

Il gateway di test inoltra una chiamata `book_slot` e lascia che la prenotazione venga registrata, ma
poi restituisce un flusso di eventi vuoto. Il client non riceve risposta e genera
`ResponseLost`. Quindi invia gli stessi argomenti, incluso lo stesso
`operation_key`, con un nuovo ID JSON-RPC. L’archivio delle prenotazioni è indicizzato per chiamante
e chiave operazione, quindi restituisce la prima prenotazione con `replayed: true`
anziché crearne un’altra. Un test corrispondente mostra che una chiave nuova crea
due prenotazioni; un altro mostra che riutilizzare una chiave con argomenti diversi causa un errore.

> [!TIP]
> Genera la chiave operazione una sola volta per ogni intento dell’utente, prima del primo
> tentativo, e riutilizzala per ogni nuovo tentativo relativo a quell’intento.

## Requisiti normativi e pratica di laboratorio

| Regola | Livello | Fonte | Evidenza di laboratorio |
| --- | --- | --- | --- |
| Invia `Mcp-Method` a ogni richiesta e `Mcp-Name` su `tools/call`, `resources/read`, e `prompts/get` | OBBLIGATORIO | [Intestazioni standard della richiesta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Test di instradamento |
| Rifiuta con 400 un’intestazione di instradamento mancante o non corrispondente e `-32020` | DEVE | [Convalida del server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Test di instradamento |
| Un intermediario che si basa sulle intestazioni rispecchiate rifiuta una versione assente o precedente | DOVREBBE | [Convalida del server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Test delle versioni |
| I server possono annotare i parametri; i client rispecchiano le annotazioni ed escludono gli strumenti con annotazioni non valide | PUÒ / DEVE | [Intestazioni personalizzate dai parametri degli strumenti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` di test |
| Non annotare i parametri sensibili | NON DOVREBBE | [Strumenti: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` è l’unico valore annotato |
| Convalida i valori delle intestazioni rispetto al corpo; inoltra le intestazioni `Mcp-Param-*` non riconosciute | DEVE | [Comportamento del server per le intestazioni personalizzate](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` di test |
| Convalida l’intestazione `Origin` e rifiuta con 403 un valore non valido | DEVE | [Sicurezza ed endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test dell’origine |
| Convalida il pubblico del token; restituisci 401 per un token non valido o scaduto | DEVE | [Gestione dei token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Test di autenticazione |
| Non inoltrare il token del client a un’API upstream | NON DEVE | [Considerazioni sulla sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test delle credenziali del provider |
| Restituisci 403 con `insufficient_scope`, `scope`e `resource_metadata`, elencando tutti gli ambiti necessari in un’unica challenge | DOVREBBE | [Errori di ambito insufficiente in fase di esecuzione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Test degli ambiti |
| Tieni conto delle gerarchie degli ambiti | DEVE | [Flusso di autorizzazione aggiuntiva](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` di test |
| Richiedi l’unione degli ambiti, limita a pochi i tentativi e tieni traccia dei tentativi | DOVREBBE | [Flusso di autorizzazione aggiuntiva](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Test di autorizzazione aggiuntiva |
| Convalida un `iss` presente prima di riscattare il codice | DEVE | [Convalida della risposta di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Test RFC 9207 |
| Quando presente, `traceparent`, `tracestate`e `baggage` rispetta i formati W3C | DEVE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Test di traccia |
| Invia nuovamente una richiesta da un flusso interrotto con un nuovo ID richiesta | DEVE | [Elemento 9 del changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Test delle risposte perse |
| Nega gli strumenti sconosciuti, consenti solo le intestazioni inoltrate, filtra il baggage e usa una chiave operazione | Pratica | Questo laboratorio | Tutti i gruppi di test |

## Mappa i controlli su Azure API Management (facoltativo)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) abbozza gli stessi controlli come criterio di Azure API
Management, seguendo
[Configura il perimetro APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Usa `validate-jwt` per l’autenticazione, analizza il corpo con
`preserveContent: true`, confronta `Mcp-Method`, `Mcp-Name`e
`Mcp-Param-Region` con il corpo, verifica gli ambiti dal token convalidato e
inoltra la richiesta con `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` è un’opzione facoltativa non testata. Non è stata distribuita né eseguita. Provala
> in un’istanza di API Management non di produzione prima di farvi affidamento. I test
> Python e TypeScript costituiscono il comportamento di riferimento.

## Differenze tra gli SDK che noterai

- **Annotazioni non valide:** Python genera `InvalidSignature` quando registri
  lo strumento. TypeScript 2.4.0 registra un avviso e lo registra comunque, quindi il
  test TypeScript controlla lo scanner di annotazioni del gateway.
- **Controlli di instradamento:** Il metodo `classify_inbound_request()` di Python esegue i controlli `Mcp-Name`.
  L’SDK TypeScript mantiene interni i controlli di presenza e del nome, quindi
  `src/gateway.ts` li esegue autonomamente.
- **Challenge per token mancante:** Entrambi i gateway di laboratorio non inviano alcun codice di errore quando il
  token è mancante, come raccomandato dalla sezione 3.1 di RFC 6750. Il metodo
  proprio dell’SDK TypeScript `requireBearerAuth` aggiunge `invalid_token`.
- **Topologia:** Python esegue il gateway, il server e il provider come tre listener
  di loopback. TypeScript esegue solo il gateway su loopback e chiama
  il server e il provider all’interno del processo.

## Verifica il comportamento

Python ha 44 test in `test_gateway.py`e TypeScript ha 27 test in
`test/gateway.test.ts`. Sono offline e usano porte di loopback effimere.

| Criterio | Test Python | Test TypeScript |
| --- | --- | --- |
| Una richiesta valida senza `Mcp-Name` ha esito positivo | `test_tools_list_without_mcp_name_passes` | «tools/l’elenco senza Mcp-Name ha esito positivo» |
| `Mcp-Name` è l’URI su `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Non portato |
| Un `Mcp-Method` mancante o non corrispondente dà 400 e `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «Mcp-Method mancante viene rifiutato con 400 e -32020», «Mcp-Method in disaccordo con il corpo viene rifiutato» |
| Un `Mcp-Name` mancante o non corrispondente viene rifiutato e non inoltrato | `test_missing_mcp_name_on_tools_call_rejected` | «Mcp-Name in disaccordo con il corpo viene rifiutato e non inoltrato», «una chiamata tools/senza Mcp-Name viene rifiutata e non inoltrata» |
| La versione del protocollo viene controllata | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «la versione del protocollo mancante dà -32020 e una versione precedente dà -32022» |
| Le intestazioni ripetute, `Origin`e GET vengono rifiutati | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «un’intestazione di instradamento ripetuta viene rifiutata» |
| Un’annotazione `Mcp-Param-Region` valida viene rispecchiata e convalidata | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «lo schema elencato contiene x-mcp-header e il client SDK la rispecchia» |
| Un’annotazione non valida viene rifiutata | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «annotazioni x-mcp-header valide e non valide» |
| Un’intestazione/non corrispondente al corpo o un’intestazione `Mcp-Param` mancante viene rifiutata | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «un’intestazione Region in disaccordo con il corpo viene rifiutata e non inoltrata», «un’intestazione Region mancante viene rifiutata» |
| Un’intestazione `Mcp-Param` non riconosciuta viene inoltrata e non concede alcuna autorizzazione | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Non portato |
| Autenticazione: token, issuer, pubblico, scadenza o firma mancanti | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «un token mancante riceve 401 con metadati della risorsa e senza codice di errore», «un token dell’issuer errato riceve 401 anche con tutti gli ambiti», «un token destinato a un’altra risorsa riceve 401», «un token scaduto riceve 401» |
| Autorizzazione: ambiti, distinti dall’issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «un ambito mancante riceve 403 insufficient_scope con l’ambito da richiedere» |
| Le intestazioni proiettate e `clientInfo` non autorizzano | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «le intestazioni proiettate non autorizzano: le intestazioni indicano uno strumento consentito, il corpo ne indica un altro», «l’identità deriva dal token, non da clientInfo o da un’intestazione» |
| Il server verifica nuovamente gli ambiti | `test_server_rechecks_scope_when_gateway_bypassed` | «il server verifica nuovamente gli ambiti quando si aggira il gateway» |
| Autorizzazione aggiuntiva: challenge, consenso, unione, un solo nuovo tentativo | `test_step_up_challenge_consent_union_and_single_retry` | «challenge, consenso, unione degli ambiti e un solo nuovo tentativo» |
| Il rifiuto dell’autorizzazione aggiuntiva conserva l’accesso esistente e non avvia un ciclo | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «un rifiuto conserva l’accesso esistente e non avvia un ciclo» |
| I nuovi tentativi di autorizzazione aggiuntiva sono limitati | `test_step_up_bounded_when_issuer_grants_subset` | «i tentativi sono limitati quando l’issuer concede solo un sottoinsieme» |
| RFC 9207 `iss` viene verificato prima dello scambio del codice | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: un iss errato o mancante interrompe il flusso prima dello scambio del token» |
| Lo stesso ID di traccia e collegamenti corretti al genitore verso il provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «stesso ID di traccia, nuovi ID span, tracestate conservato, baggage sensibile rimosso» |
| `tracestate` conservato, baggage sensibile rimosso, token utente non inoltrato | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «stesso ID di traccia, nuovi ID span, tracestate conservato, baggage sensibile rimosso» |
| Un `traceparent` non valido avvia una nuova traccia | `test_malformed_traceparent_starts_new_trace_not_rejected` | «un traceparent non valido avvia una nuova traccia invece di far fallire la chiamata» |
| Risposta persa: nuovo ID, stessa chiave, un solo effetto collaterale, nessun `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «nuovo ID richiesta, stessa chiave operazione, una prenotazione» |
| Una risposta persa senza tentativi di ripetizione rimanenti genera `ResponseLost` | `test_fresh_key_retry_would_double_book` | "una risposta persa viene segnalata come ResponseLost quando i tentativi di ripetizione sono esauriti" |
| Una chiave nuova esegue la prenotazione due volte, mentre riutilizzare una chiave con argomenti diversi genera un errore | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Non implementato |
| L'output dimostrativo documentato corrisponde | `test_documented_demo_output` | Non applicabile |

## Cosa non tratta questo laboratorio

- Un vero provider di identità, i reindirizzamenti del browser, PKCE, il server di autorizzazione
  l'individuazione, la registrazione dei client e i token di aggiornamento.
- Un SDK e un exporter OpenTelemetry. Il laboratorio registra gli span in memoria, così che i test
  possano verificarli.
- La memorizzazione nella cache delle risposte al gateway. Controlla il valore di ogni risultato `cacheScope` prima che
  un intermediario condiviso lo memorizzi nella cache.
- L'estensione Tasks, la limitazione della frequenza e la gestione delle chiavi in produzione.

## Provenienza delle fonti

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, e
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rifiuta un `x-mcp-header` durante la registrazione) e
  `src/mcp/client/auth/utils.py` (`union_scopes` e
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) e
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Gli schemi del laboratorio seguono `02-Security/samples/cimd-dcr-auth` in questo
  repository, senza modificarlo.
- [Trasporto HTTP trasmissibile](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  e il [changelog del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), e
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Torna alle [lezioni sugli argomenti avanzati](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->