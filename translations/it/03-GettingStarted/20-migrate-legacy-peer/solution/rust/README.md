# Esercizio Rust con peer legacy

> Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo progetto Cargo esegue l'esercizio della lezione con peer legacy/e peer moderni usando l'
SDK ufficiale Rust, `rmcp` 3.12.1. I test avviano i peer Python congelati in
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), si connettono usando ciascuna modalità del ciclo di vita rmcp e registrano
ogni messaggio JSON-RPC. Dimostrano quale revisione è stata eseguita, falliscono in caso di
downgrade silenzioso e segnalano una funzionalità non supportata diversamente da una chiamata non riuscita.
Leggi prima la [lezione](../../README.md) e la
[scheda sulla migrazione a Rust](../../cards/rust.md) .

## Prerequisiti

- Rust 1.100.1 (edizione 2024, `rust-version = "1.100"`). Il crate blocca la versione di
  `rmcp = "=3.12.1"`, ed è `Cargo.lock` incluso nel repository, quindi passalo sempre
  `--locked`.
- Python 3.13 su `PATH` come `python`. I peer usano solo la libreria standard,
  quindi non c'è nulla da installare. Per usare un altro interprete, imposta la variabile d' `PYTHON`
  ambiente sul relativo percorso.

I test HTTP usano il trasporto reqwest di rmcp senza TLS, quindi la compilazione non
richiede un compilatore C. Con la toolchain Windows GNU, segui le
[note sulla toolchain Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
della lezione 17.

## Eseguire i test

Da questa cartella:

```powershell
cargo test --locked
```

Dovresti vedere quattro righe di risultato, una per ciascun binario di test:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` richiede circa 13 secondi, perché `Auto` attende 10 secondi
un peer silenzioso prima di effettuare il fallback. Ogni avvio è soggetto a un limite di tempo,
quindi un peer difettoso fa fallire un test anziché bloccarlo.

## Contenuto del progetto

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contiene gli helper. Rispecchiano
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` avvolge qualsiasi trasporto client rmcp e scrive ogni messaggio in un
    `Trace`, nello stesso `{"dir", "message"}` formato delle tracce Python.
  - `connect` invoca `serve_with_lifecycle` all'interno di `tokio::time::timeout`.
  - `refuse_downgrade` fallisce a meno che rmcp non abbia selezionato 2026-07-28.
  - `prove_revision` e `require_modern` determinano dalla sola traccia quale
    revisione è stata eseguita.
  - `try_tool` e `try_resources` restituiscono `ok`, `unsupported`, oppure `failed`.
  - `check_output` verifica `structuredContent` rispetto allo
    `outputSchema`. Copre `type`, `properties`, `required`e `items`,
    che è sufficiente per lo strumento usato in questa lezione. In produzione, usa un validatore completo di JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) spiega come `Discover` e `Auto`
  selezionano una revisione.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) copre le risposte HTTP Streamable.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) copre gli esiti non supportati e non riusciti
  e lo schema dell'output.

I peer sono:

| Peer | Comportamento |
| --- | --- |
| `auth_error_peer.py` con `WEATHER_TOKEN=let-me-in` | Server rigoroso 2026-07-28. Rifiuta `initialize` con `-32022`. Senza il token, `get_forecast` restituisce `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Server congelato 2025-11-25 con la sola `tools` funzionalità. `<reply>` determina come risponde `server/discover`. |
| `broken_peer.py --mode silent` | Legge le richieste e non risponde mai. |
| `http_peer.py --discover-status <status>` | Server HTTP Streamable congelato 2025-11-25 che risponde `server/discover` con `<status>`. |

## Cosa dimostra ciascun test

| Test | Cosa dimostra | Regola della specifica |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` seleziona 2026-07-28. Sul wire si vede `server/discover`, `tools/list`, `tools/call`, senza `initialize`. `get_forecast` restituisce `structuredContent` che corrisponde alla sua `outputSchema`, e `require_modern` accetta la traccia. | Un client compatibile con entrambe le epoche "**DOVREBBE** sondare con `server/discover` prima di inviare qualsiasi altra richiesta" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Con `-32601`, `-32602`, e `-32000`, `Discover` restituisce l'errore del peer dopo aver inviato solo `server/discover`. `Auto` invia `initialize` nel caso 2025-11-25 e seleziona 2025-11-25, e `refuse_downgrade` lo intercetta. Un risultato `{}` arresta entrambe le modalità con `ExpectedInitResult`. Con il peer moderno, `Auto` seleziona anche 2026-07-28. | "Il fallback **NON DEVE** dipendere da uno specifico codice di errore" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un client solo moderno con un server legacy fallisce: "Con stdio, i client **DOVREBBERO** inviare `server/discover` per primi, per fallire in modo deterministico; il client mostra quindi all'utente un errore che gli consente di agire" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Senza `legacy_version`, il fallback `initialize` richiede 2026-07-28, la `ClientConfig` versione. Il peer legacy risponde comunque con 2025-11-25. | Comportamento dell'SDK. Vedi [la scheda](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Il controllo della traccia rifiuta una traccia 2025-11-25 anche se la chiamata allo strumento è riuscita. Una chiamata non riuscita `Discover` lascia una traccia non dimostrata, che il controllo rifiuta a sua volta. | Stessa regola di versioning: mostra un errore su cui si possa agire, non procedere in modo silenzioso. |
| `silent_peers_are_bounded` | `Auto` esegue il fallback dopo 10 secondi di silenzio. `Discover` non restituisce mai da solo, quindi il limite del chiamante (qui 3 secondi) la interrompe. Dopo il fallback di `Auto` , attende su `initialize` senza un limite proprio, quindi un peer bloccato viene fermato solo dal limite del chiamante (qui 13 secondi). | Un peer che "non risponde entro un timeout ragionevole" è legacy ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Un 401 o 403 su `server/discover` interrompe entrambe le modalità, con la `WWW-Authenticate` richiesta di autenticazione proveniente da `auth_challenge()`. Nessuna delle due invia `initialize`. | I 401 e 403 derivano dall' [autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), non dal versioning, quindi non dimostrano l'epoca (politica della lezione). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp trasforma un 400 vuoto in `-32600`. `Discover` lo restituisce; `Auto` esegue il fallback su 2025-11-25. | Un client compatibile con entrambe le epoche "**PUÒ** rilevare quale epoca implementa il server provando prima una richiesta moderna. Con `400 Bad Request`, il client **DOVREBBE** esaminare il corpo della risposta prima di eseguire il fallback" ([HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Il peer legacy non ha la `resources` funzionalità né lo `get_alerts` strumento. Entrambi sono `unsupported`, e sul wire non ci sono `resources/list` e c'è una sola `tools/call`, per `get_forecast`. | Entrambe le parti **DEVONO** "Usare solo le funzionalità negoziate con successo" ([ciclo di vita 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Senza il token, `get_forecast` restituisce `-32010`. L'esito è `failed`, il client resta su 2026-07-28 e nessuno invia `initialize`, in entrambe le modalità. | Solo la sonda determina l'epoca. Una chiamata non riuscita è un'indagine non riuscita (politica della lezione). |
| `a_guarded_discover_fails_both_modes` | Quando il peer rifiuta `server/discover` con `-32010`, `Discover` restituisce `-32010`. `Auto` lo interpreta come legacy, invia `initialize`e restituisce `LegacyFallbackFailed` con `-32010` e il peer rigoroso restituisce `-32022`. | Qualsiasi cosa diversa da un errore moderno riconosciuto "identifica un server legacy" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). La politica della lezione non esegue il fallback in caso di errore di autorizzazione; in Rust, usa `Discover` a tale scopo. |
| `output_that_breaks_the_schema_is_a_failure` | Con `--bad-output`, il `call_tool` restituisce il valore `structuredContent` errato come se fosse un successo. `try_tool` segnala `failed`, in entrambe le epoche. | "I server **DEVONO** fornire risultati strutturati conformi a questo schema. I client **DOVREBBERO** convalidare i risultati strutturati rispetto a questo schema" ([strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

I due test unitari in `src/lib.rs` verificano `check_output` e che
`prove_revision` segnala una richiesta priva della versione 2026-07-28 `_meta` .

## Cosa fa e cosa non fa rmcp

Abbiamo osservato questi comportamenti in rmcp 3.12.1. Le righe del codice sorgente sono nella
[scheda sulla migrazione a Rust](../../cards/rust.md).

- `Discover` non esegue mai il fallback. Restituisce l'errore del peer e non ha un
  timeout proprio.
- `Auto` esegue il fallback su qualsiasi errore JSON-RPC della sonda, tranne gli errori moderni
  e `-32022`, `-32021`, e `-32020`. I test lo dimostrano per `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)e `-32010`. Esegue anche il fallback dopo
  10 secondi di silenzio. Questo timeout non è configurabile.
- Dopo che `Auto` esegue il fallback, la `initialize` richiesta non ha un timeout. Racchiudi
  l'avvio in `tokio::time::timeout` in entrambe le modalità.
- Un successo che non è un `DiscoverResult`, come `{}`, interrompe entrambe le modalità
  con `ExpectedInitResult`. La tabella stdio della lezione considera quella risposta
  legacy, quindi `Auto` non esegue il fallback nei casi in cui la lezione dice che potrebbe farlo.
- Su HTTP, un 401 o 403 resta un errore di trasporto, quindi `Auto` non
  effettua il downgrade. `auth_challenge()` restituisce lo stesso `WWW-Authenticate` valore in entrambi i casi,
  ma `is_authorization_required()` è `true` solo per 401.
- rmcp non convalida `structuredContent` rispetto a `outputSchema` sul
  client. Convalidalo autonomamente, come `try_tool` fa.

## NON VERIFICATO

- **Altre piattaforme.** Abbiamo eseguito i test solo su Windows con la toolchain
  `x86_64-pc-windows-gnu` . Le compilazioni per Linux, macOS e MSVC non sono state
  eseguite.
- **Formattazione e controlli statici.** `rustfmt` e `clippy` non erano installati nella toolchain di
  convalida, quindi `cargo fmt --check` e `cargo clippy` non sono stati
  eseguiti.
- **Non coperto.** I test non verificano un `-32022` nuovo tentativo,
  `-32020` né `-32021` nei tentativi della sonda, nei round MRTR `input_required` o nell'estensione
  Tasks. In questa lezione, nessun peer congelato genera quelle risposte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->