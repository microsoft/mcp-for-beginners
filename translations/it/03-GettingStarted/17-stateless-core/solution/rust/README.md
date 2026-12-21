# Core senza stato in Rust

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Scopri il rilevamento, i metadati per chiamata, gli handle espliciti e l'autorizzazione inter-
replica con l'SDK ufficiale per Rust (`rmcp`). Leggi la
[lezione e l'avvertenza sull'identità solo locale](../../README.md) prima di eseguire la modalità HTTP
. Questa versione offre gli stessi strumenti, comportamento del protocollo e test delle versioni Python,
TypeScript e C# .

## Prerequisiti e configurazione

Usa Rust 1.100.1 (edizione 2024, `rust-version = "1.100"`). Il crate fissa la versione di
`rmcp = "=3.12.1"`; `Cargo.lock` è sottoposto a commit, quindi passa sempre `--locked`. In
questa directory:

```powershell
cargo build --locked
```

Compila prima di eseguire il client: avvia il `server` binario fratello da
la stessa `target` cartella. Python 3.13.17 con `mcp==2.3.0` serve solo per
i test condivisi del protocollo in [Verifica](#verify).

## Esegui

```powershell
cargo run --locked --quiet --bin client
```

Output previsto:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Per HTTP, lascia il server in esecuzione. Stampa
`{"url":"http://127.0.0.1:8017/mcp"}`; passa `--port 0` per una porta effimera.

```powershell
cargo run --locked --quiet --bin server -- --http
```

In un altro terminale:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Aspettati le stesse righe, salvo che `Created on A; continued on B` (l'ordine può essere
invertito). Arresta il server con Ctrl+C.

## Verifica

Esegui questi comandi da questa cartella dopo `cargo build --locked`. Su macOS o Linux,
usa `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Aspettati `4 passed` (test unitari) e `2 passed` (`tests/wire.rs`) da Cargo, cinque
test del protocollo superati, un test della trascrizione superato (passaggi del protocollo)e due
strumenti elencati. Il `tools/call` risultato contiene un `basket_id` e un
`"replica": "stdio"`.

Indirizza gli harness Python al binario compilato, non a `cargo run`. Ogni harness
attende 15 secondi per risposta e una compilazione a freddo `cargo run` viene conteggiata nel
tempo di attesa.

## Cosa fa e cosa non fa rmcp in questo caso

rmcp 3.12.1 fornisce, senza codice aggiuntivo in questo esempio:

- `server/discover` e verifiche per richiesta `_meta` . Una versione non supportata
  restituisce `-32022`; metadati mancanti restituiscono `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, campi di suggerimento della cache e `Mcp-Method`/`Mcp-Name`
  convalida delle intestazioni (`-32020`).
- Il ciclo di vita del client, i metadati per richiesta, i round MRTR in
  `RunningService::call_tool`e le intestazioni HTTP standard.
- Loopback `Host` e `Origin` verifiche; sono accettate solo `localhost` e origini `127.0.0.1` che
  usano HTTP.

Questo esempio implementa:

- **Ordine degli strumenti.** `ToolRouter::list_all()` ordina gli strumenti per nome
  (`handler/server/router/tool.rs`), quindi `list_tools` è scritto manualmente per mantenere
  `create_basket` prima di `add_document`. Imposta `ttlMs: 0` e
  `cacheScope: "private"`.
- **La verifica `1900-01-01` intenzionale.** Su STDIO, il client sostituisce
  `_meta` per una richiesta con `PeerRequestOptions::with_meta`. Su HTTP,
  invia una POST grezza: il trasporto dell'SDK aggiunge `Mcp-Method` solo per
  2026-07-28 o versioni successive (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identità, repliche e gateway.** Il middleware axum applica i
  token didattici e accetta solo origini loopback. rmcp copia la richiesta HTTP
  `Parts` nel contesto della richiesta, che è il modo in cui il gestore legge il chiamante.
  Le due repliche e il gateway round-robin sono axum, non rmcp.
- **Handle.** L'archivio, gli handle casuali di 24 byte, la scadenza di cinque minuti e il
  limite di 100 panieri sono in `Store`, condiviso tramite un `Arc`.

Questo esempio non espone risorse, quindi non verifica che `resources/read`
restituisca `-32602` per una risorsa mancante. Inoltre, non esercita i risultati
`input_required` MRTR, `subscriptions/listen`o l'estensione Tasks. rmcp
ha tipi per tutti questi elementi, ma questa lezione non li verifica.

### Note sulla toolchain Windows GNU

Abbiamo convalidato con `x86_64-pc-windows-gnu`, perché la toolchain MSVC richiede
Visual Studio Build Tools. Con la toolchain GNU:

- La `windows-link` dipendenza richiede `dlltool`, che a sua volta richiede un assemblatore
  (`as.exe`) che la toolchain Rust GNU non include. La toolchain
  `dlltool` esegue `as` dalla propria cartella, non da `PATH`, quindi copia i binari
  binutils `as.exe` (MinGW-w64 e le DLL accanto a essi) in
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Un nuovo tentativo
  che collocava `as.exe` solo in `PATH` non è riuscito con `CreateProcess`.
- MinGW `dlltool` non funziona con percorsi più lunghi di 260 caratteri. Se la compilazione
  segnala `Can't open def file`, imposta un `CARGO_TARGET_DIR`breve, ad esempio
  `C:\t`. I binari si troveranno quindi lì anziché in `target\debug`.

Questi passaggi si applicano solo alla toolchain Windows GNU. Le compilazioni Linux, macOS e MSVC
non sono state eseguite per questo esempio.

## Differenze nella migrazione

Queste sono le modifiche da un server e client rmcp 2.x dell'epoca del 2025-11-25 a questo esempio
del 2026-07-28. rmcp 3.0.0 è stata la prima versione a supportare il 2026-07-28.

- **Avvio del client.** In rmcp 2.x, `client_config.serve(transport)` esegue
  `initialize`, quindi `notifications/initialized`. Questo client chiama
  `serve_with_lifecycle` con
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Invia `server/discover` e seleziona la prima versione preferita tra quelle elencate dal
  server.
- **Handshake.** Una sessione 2025-11-25 viene negoziata una sola volta. 2026-07-28 non prevede
  un handshake. Questo server elenca solo 2026-07-28, quindi rmcp rifiuta una
  `initialize` versione legacy con `-32022`.
- **Metadati della richiesta.** In 2025-11-25, la sessione include la versione e le
  capacità. Ora ogni richiesta include `_meta` la versione del protocollo,
  le informazioni sul client e le capacità del client. Il server rifiuta una
  versione (`-32022`) o campi mancanti (`-32602`).
- **HTTP.** I server 2025-11-25 usano `Mcp-Session-Id`, uno stream GET e
  `with_stateful_mode`. Questo server non invia alcuna intestazione di sessione. Usa
  `with_legacy_session_mode(false)` (rinominato da `with_stateful_mode`) e
  `with_stateless_protocol_metadata_required(true)`.
- **Stato del server.** Lo stato del gestore durava in precedenza per una sessione. Con HTTP, rmcp
  ora crea un gestore nuovo per ogni richiesta, quindi l'archivio dei panieri si trova al di fuori
  di esso.
- **Risultati degli strumenti.** `call_tool` in precedenza restituiva `CallToolResult`. Ora
  restituisce il risultato compatibile con MRTR `CallToolResponse`; `.into()` converte un
  `CallToolResult`.
- **Criteri per la versione.** La versione era implicita. Ora
  `supported_protocol_versions()` e `get_info().with_protocol_version(...)`
  indicano 2026-07-28. Il client usa `Discover`, non `Auto`, quindi un peer legacy
  è un errore, non un downgrade silenzioso.

Per sapere come `Discover` e `Auto` scegliere un protocollo, consulta la
[scheda di migrazione Rust](../../../20-migrate-legacy-peer/cards/rust.md). Per
confrontare personalmente le modalità, esegui l' `lifecycle` esempio con un peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Aspettati `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Le
modalità sono `initialize`, `discover`, `auto`e `auto-pinned`. Per un peer HTTP,
passa `http <url>` anziché un comando.

Fonti:

- [note di rilascio di rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  e la [guida alla migrazione RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [release rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  e il relativo [changelog](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Il [changelog delle specifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ciclo di vita](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  e il [trasporto Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->