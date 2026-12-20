# Scheda di migrazione Rust

> Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa questa scheda per aggiornare un peer MCP Rust dalla revisione 2025-11-25 alla
2026-07-28 con l'SDK ufficiale, `rmcp` 3.12.1. Spiega come un client
seleziona una revisione, i tipi di risposta compatibili con MRTR e dove risiede
lo stato del server. Non include esercizi sulle estensioni.

I link alle fonti puntano al
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
I percorsi sono relativi a `crates/rmcp/src`.

## Scegliere il punto di ingresso

- **Client.** `ServiceExt::serve` usa ancora il vecchio `initialize`
  handshake (`service/client.rs`, riga 746). Per usare 2026-07-28, chiama
  `ClientServiceExt::serve_with_lifecycle` (riga 768) con un
  `ClientLifecycleMode` (righe 749–762). Le
  [note di rilascio di rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  dicono che i client "aderiscono a questo ciclo di vita con `serve_with_lifecycle` e
  `ClientLifecycleMode::Discover` oppure `Auto`".
- **Server.** Restituisci le versioni supportate da
  `ServerHandler::supported_protocol_versions`. Se l'elenco non contiene una versione
  insieme all'handshake, rmcp rifiuta `initialize` con `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, righe 478–505). Su
  HTTP, usa `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (rinominato da `with_stateful_mode` in
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Come Discover e Auto selezionano una revisione

Entrambe le modalità inviano prima `server/discover` , tramite `discover_startup`
(`service/client.rs`, righe 1070–1190):

- La `_meta` della richiesta indica ogni voce di `preferred_versions` a turno.
  La versione in `ClientConfig::with_protocol_version` non viene usata qui.
- Con un `DiscoverResult`, rmcp seleziona la prima versione preferita presente nell'elenco del
  server (`select_protocol_version`, riga 326). Se non ce ne sono di corrispondenti,
  restituisce `NoCompatibleProtocolVersion` (riga 1126). Un
  `preferred_versions` vuoto restituisce `NoPreferredProtocolVersion` (riga 1083).
- Su `-32022`, rmcp riprova con la versione preferita successiva indicata nell'errore oppure restituisce
  `data.supported` l'elenco, oppure restituisce `NoCompatibleProtocolVersion`
  (riga 1169).
- Una risposta di successo che non è un `DiscoverResult`, ad esempio `{}`, restituisce
  `ExpectedInitResult` (riga 1143). Nessuna delle due modalità esegue il fallback.
- Qualsiasi altro errore JSON-RPC correlato indica che il peer è legacy (riga 1187),
  tranne `-32021` e `-32020`, che sono rifiuti moderni
  (`is_modern_rejection_code`, riga 973). Gli errori di trasporto vengono restituiti, non
  considerati segnali di un peer legacy.
- Con Streamable HTTP, una risposta 4xx a `server/discover` diventa un errore JSON-RPC correlato. rmcp conserva l'errore specifico del server oppure genera
  per un corpo vuoto o in testo semplice. Le risposte 401 e 403 restano errori di trasporto `-32600`
  righe 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Le modalità differiscono solo per ciò che accade dopo).

righe 886–964 (`service/client.rs`,
non invia mai):

- **`Initialize`** . Esegue l' `server/discover`handshake con la `initialize`
  versione. `ClientConfig` restituisce l'errore di un peer legacy:
- **`Discover { preferred_versions }`** "La modalità Discover non esegue il fallback"
  riga 902 (. Non ha un timeout integrato,)quindi continua ad attendere un peer che non risponde.
  esegue
- **`Auto { preferred_versions, legacy_version }`** dopo una `initialize` risposta legacy. Se fallisce, restituisce
  con entrambi gli `LegacyFallbackFailed` errori
  righe 924–937 (. Esegue il fallback anche se il peer non risponde entro)10 secondi
  , riga 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, e poi ignora una)risposta Discover tardiva
  righe 939–951 (. Il fallback)usa `initialize` se è
  `legacy_version` , altrimenti la `Some`versione `ClientConfig` righe 926–928 e 941–943
  (La).

versione predefinita è `ClientConfig` , cioè `ProtocolVersion::LATEST`, righe 156–159 e 176
2026-07-28 (`model.rs`. Questa revisione non ha un)handshake, quindi un
fallback senza versione fissata invia `Auto` con `initialize` . Fissala con
`"protocolVersion": "2026-07-28"`, riga 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Il timeout di 10 secondi non è configurabile tramite)riga 862
`serve_with_lifecycle` (Selezione misurata).

### Abbiamo eseguito tutte le modalità con i peer congelati della lezione, usando l'

esempio nella `lifecycle`
soluzione core Rust senza stato
[Le prime cinque righe usano](../../17-stateless-core/solution/rust/README.md).
. Le righe HTTP `legacy_peer.py --discover-error <reply>`usano
. Una data indica la revisione `http_peer.py --discover-status <status>`segnalata; qualsiasi altro risultato è l'errore di avvio.
ha dato lo stesso risultato con e senza una versione fissata `peer_info().protocol_version` Risposta del peer
Nessun risultato dopo 20 s `Auto` 2025-11-25 dopo 10 s
`legacy_version`.

| HTTP 400, corpo vuoto | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 401 | HTTP 403 |
| server Rust 17 | 2025-11-25 | `-32600` | 2025-11-25 |
| Fissare la versione è importante sul filo, ma non in questa tabella. Durante il fallback, senza versione fissata | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| invia | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| con | `-32022` | 2026-07-28 | 2026-07-28 |

, mentre con la versione fissata `Auto`
invia 2025-11-25. `initialize` Cosa comporta per il tuo client: `"protocolVersion": "2026-07-28"`esegue il downgrade per qualsiasi errore che sembri indicare un peer legacy, inclusi `Auto`
e

, e in caso di peer lento. Dopo l'avvio, controlla

- `Auto` e registra o rifiuta un downgrade. `-32602` non esegue il downgrade in caso di HTTP 401 o 403, quindi un front-end di autenticazione non può forzarlo
  `-32000`a usare il vecchio handshake.
  `peer_info().protocol_version` non esegue mai il downgrade, ma non va in timeout se il peer non risponde.
- `Auto` Avvolgi
  in
- `Discover` Un client
  non può raggiungere un server che supporta solo 2026-07-28. `serve_with_lifecycle` Il client HTTP Rust esistente usa Discover `tokio::time::timeout`.
- nella lezione 06 chiama `Initialize` con

## tramite

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
righe 20–27 `serve_with_lifecycle` . Stampa la
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
revisione selezionata da `StreamableHttpClientTransport` (righe 32 e 40). La sua
chiamata `peer_info()` (righe 14–18)non influisce sulla selezione Discover.
`with_protocol_version(V_2026_07_28)` Poiché non ha un fallback, fallisce con tutti i peer legacy. Con (, termina con) in caso di 400 con corpo vuoto,
in caso di

401 e
`http_peer.py`in caso di 403. Il test smoke verifica che le richieste `-32600` siano `AuthRequired` , poi
, con `InsufficientScope` , una per richiesta
e nessun `server/discover`, `tools/list`Tipi di risposta compatibili con MRTR `tools/call`Server
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`restituisce `_meta`, non
`Mcp-Session-Id`.

## , riga 639

- **e.** `ServerHandler::call_tool` restituiscono `CallToolResponse`e
  `CallToolResult` (`handler/server.rs`righe 511 e 553). `get_prompt` è
  `read_resource` , oppure `GetPromptResponse` , righe 105–113 `ReadResourceResponse`
  (, e li converte con). `CallToolResponse` riga 115 `Complete`, `InputRequired`. rmcp invia
  `Task` (`model/mrtr.rs`solo ai peer 2026-07-28), righe 86–113 `CallToolResult` Client
  `.into()` (risponde)turni `input_required` attraverso il tuo
  (`handler/server.rs`, fino a).
- **, e.** `RunningService::call_tool` restituisce un `input_required` finale
  , riga 2417; `ClientHandler`, riga 53 `DEFAULT_MRTR_MAX_ROUNDS` (10)invia un solo turno e tratta una risposta
  MRTR o task come imprevista `CallToolResult` (`service/client.rs`riga 1832
  `model/mrtr.rs`. Per esaminare la risposta grezza, usa). `Peer::call_tool` riga 1583
  Il server della lezione 17 restituisce (solo risultati. Non esercita)né
  `call_tool_once` (Mantieni lo stato fuori dal gestore per richiesta).

Le note di rilascio di rmcp-v3.0.0 dicono: "RMCP crea un nuovo gestore per ogni `Complete` richiesta, quindi lo stato persistente deve risiedere fuori dal gestore." La
`InputRequired` documentazione aggiunge che le richieste 2026-07-28 "vengono sempre `Task`.

## gestite senza stato", indipendentemente dall'impostazione della sessione legacy

, righe 227–230
Il server della lezione 17 conserva i suoi cestini in un
`StreamableHttpServerConfig` un
e lo clona in ogni gestore nella factory del servizio
(`transport/streamable_http_server/tower.rs`in).

Ogni handle è associato al chiamante che lo ha creato, quindi un client che si sposta `Store` (tra repliche mantiene il proprio cestino e gli altri chiamanti non possono usarlo.
`Arc<Mutex<HashMap>>`) Livelli e estensioni
(`replica_app` Rust è Tier 1 nell'
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

elenco degli SDK
La

## pagina dei livelli degli SDK

dice che gli SDK Tier 1 "implementano ogni funzionalità non sperimentale" e che ["le estensioni del protocollo](https://modelcontextprotocol.io/docs/sdk).
come Tasks e MCP Apps [non sono richieste per alcun](https://modelcontextprotocol.io/community/sdk-tiers)
livello". rmcp 3.12.1 include tipi per l'
estensione, ma questa lezione non la verifica. Non dichiarare che Rust supporta le estensioni (sulla base di questa scheda.) Eseguire l'esercizio con peer legacy
L' `io.modelcontextprotocol/tasks`
esercizio Rust con peer legacy
esegue i test della lezione con peer legacy e moderni usando i peer Python congelati. Da

## , esegui

e aspettati 13 test superati in quattro binari. [I test confermano la tabella di selezione misurata e aggiungono che:](../solution/rust/README.md) restituisce l'errore del peer legacy dopo aver inviato solo
, quindi non esegue mai un downgrade silenzioso./un errore di peer legacy
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`HTTP 401 o 403
`cargo test --locked` legacy

HTTP

- **`Discover`** Discover
  `server/discover`2026-07-28
- **`Auto`** invia `initialize` e seleziona 2025-11-25 per `-32601`,
  `-32602`, `-32000`, un HTTP 400 vuoto e 10 secondi di silenzio. Inoltre
  ripiega su `-32010` dal probe. Con un peer moderno rigoroso, ciò
  termina con `LegacyFallbackFailed` con entrambi gli errori.
- Dopo `Auto` ripiega, `initialize` non ha timeout, quindi racchiudi l'avvio in
  `tokio::time::timeout` in entrambe le modalità.
- rmcp non convalida `structuredContent` rispetto a `outputSchema` sul
  client, quindi quello dell'esercitazione `try_tool` lo fa.

## Esegui il controllo di parità

Usa Rust 1.100.1 e Python 3.13.17 con `mcp==2.3.0`. Da
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Risultato atteso:

- **Cargo:** `4 passed` (test unitari) e `2 passed` (`tests/wire.rs`).
- **Test del protocollo:** `Ran 5 tests` e `OK`.
- **Test della trascrizione:** `Ran 1 test` e `OK`. Il test riproduce tutti e nove i passaggi
  della trascrizione wire condivisa.

Per riprodurre una riga della tabella di selezione, esegui l'esempio `lifecycle` con una
modalità (`initialize`, `discover`, `auto`, oppure `auto-pinned`) e un peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Risultato atteso `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Con
`discover`, aspettati `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` e codice di uscita 1. I tempi possono variare.

Per un peer HTTP, avvia `http_peer.py` in un terminale. Stampa
`Serving http://127.0.0.1:<port>/mcp`. In un secondo terminale, passa quell'URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Per eseguire il test smoke del client della lezione 06, da
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Risultato atteso `1 passed` da `tests/smoke.rs`.

Questi controlli coprono la discovery, l'envelope per richiesta e gli errori di versione,
suggerimenti per la cache con un ordine fisso degli strumenti, un handle associato al chiamante attraverso due
repliche e la selezione del ciclo di vita rispetto a peer congelati. Non coprono
MRTR `input_required` round `subscriptions/listen`, risorse o qualsiasi
estensione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->