# Matrice delle funzionalità: cosa dimostra ciascun linguaggio

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa pagina mostra quali `2026-07-28` comportamenti MCP dimostra questo corso in ciascun
linguaggio e in che modo. Ogni cella corrisponde a uno dei seguenti casi:

- **Testato**: un test nella CI di esempio esercita il comportamento e fallisce per il
  motivo corretto. La cella indica il test.
- **Non supportato come previsto**: l'SDK fissato non offre la funzionalità. Si tratta di un
  limite noto, non di un errore.
- **Non implementato**: il corso non ha un esempio per questa combinazione. La cella indica il
  motivo.
- **NON VERIFICATO**: esiste un esempio o uno snippet, ma nessun test in questo repository
  esegue il comportamento. La cella indica il motivo.

Go è solo una colonna di riferimento. Il corso non prevede un percorso Go, quindi nessuna cella Go è
valutata. Consulta le [note di riferimento per Go e Ruby](cards/reference-go-ruby.md).

Ultima verifica: 2026-12-05, in base alle versioni fissate in [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 con adattatore Node 2.1.2, C# 2.4.1, Java
2.2.0 e Rust `rmcp` 3.12.1. Tutte le celle «Testato» hanno superato una
esecuzione CI locale di esempio il 2026-12-04 e il 2026-12-05.

> [!IMPORTANT]
> Questa matrice non garantisce tutte le celle. L'API moderna di Java 2.2.0 non supporta Tasks
> e due endpoint Foundry ospitati non attestano una revisione del protocollo; inoltre, il
> corso non ha un modulo Go. Ricalibrare questa pagina solo su una revisione MCP stabile
> con tag.

## Protocollo di base

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (riferimento) |
| --- | --- | --- | --- | --- | --- | --- |
| Trascrizione condivisa del protocollo in nove passaggi: rilevamento, `_meta`, `-32022`, `tools/list` come prima richiesta moderna, identità facoltativa | Testato: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) con `solution/python` | Testato: `npm test` esegue `test_transcript.py` con `solution/typescript` | Testato: `test_transcript.py` con `solution/dotnet` | Testato: `test_transcript.py` con `solution/java` | Testato: `test_transcript.py` con `solution/rust` | Solo riferimento |
| Handle senza stato associati al chiamante tra repliche (M1) | Testato: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testato: stesso script attraverso `npm test` | Testato: stesso script con `solution/dotnet` | Testato: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testato: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Solo riferimento |
| Verifica della versione a ogni richiesta su stdio (M2) | Testato: `17 test_protocol.py` | Testato, con soluzione alternativa contrassegnata: SDK 2.4.0 `serveStdio` verifica solo la prima richiesta. Consulta la [scheda TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testato: `17 test_protocol.py` | Testato: `17 test_protocol.py` | Testato: `17 test_protocol.py` | Solo riferimento |
| Il client SDK fissa la revisione (`ProtocolVersion`, output strutturato nullable, contenuto annotato) | Testato: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testato: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testato: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NON VERIFICATO: la scheda Java mostra il client moderno, ma solo il server e il client URL hanno test | Testato: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Solo riferimento |
| Fallback per peer obsoleti, protezione contro il downgrade silenzioso, non supportato rispetto a non riuscito (lezione 3.20) | Testato: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 test, inclusi controlli datati delle prove remote | Testato: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` casi, incluso un errore di autorizzazione che non attiva mai il downgrade e una risposta non valida `structuredContent` | Testato: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 controlli; l'SDK effettua il fallback in caso di errore della sonda `-32010` stdio, quindi il wrapper del laboratorio lo rifiuta | Testato: [`solution/java`](solution/java/README.md), 19 test JUnit sull'API moderna di SDK 2.2.0; nessun fallback automatico, quindi il downgrade richiede un consenso esplicito e un client rigoroso segnala l'errore | Testato: [`solution/rust`](solution/rust/README.md), 13 `cargo test` casi; `Discover` rifiuta `-32010`, `Auto` effettua il fallback | Solo riferimento |
| Conformità upstream, `0.2.0-alpha.12` a `c37eec8` | Testato: 32 scenari client SDK obbligatori e controlli negativi per entrambi i ruoli in [`conformance.yml`](../../../../.github/workflows/conformance.yml). Il fixture di riferimento supera 37/37 scenari server obbligatori senza baseline; ciò non certifica il server canonico del set, che mantiene 29 controlli etichettati `not implemented in lesson scope`. [Un mock dell'har ness client è esplicitamente obsoleto](../../.github/conformance/README.md#sdk-client-and-negative-client) | Non implementato: per scelta, un solo linguaggio canonico | Non implementato: per scelta, un solo linguaggio canonico | Non implementato: per scelta, un solo linguaggio canonico | Non implementato: per scelta, un solo linguaggio canonico | Solo riferimento |

## Schemi di interazione

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (riferimento) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID richiesta nuovo, stato opaco associato (M7) | Testato: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testato: `npm test` esegue `18 test_protocol.py` | Testato: `18 test_protocol.py` con `solution/dotnet` | Non implementato: l'esempio Java 3.18 è solo un client in modalità URL | Non implementato: nessun esempio Rust 3.18; la [scheda Rust](cards/rust.md) indica i tipi di risposta compatibili con MRTR | Solo riferimento |
| Sconosciuto `resultType` rifiutato; se assente, significa completo solo per i peer precedenti (M8) | Testato: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Non implementato | Non implementato | Testato: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) riscrive una `resultType` | Non implementato | Solo riferimento |
| Elicitazione in modalità URL: destinazione esatta, consenso, nessun prefetch, nuovo tentativo per l'esito (m11) | Testato: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Non implementato | Non implementato | Testato (parità del client): `UrlClientTest` e `parity_check.py` | Non implementato | Solo riferimento |
| `subscriptions/listen`: ack, filtro, nuova sottoscrizione, nessuna riproduzione; avanzamento sul flusso della chiamata (M4, M9) | Testato: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Non implementato: la traccia richiede TS o Python | Non implementato | Non implementato | Non implementato | Solo riferimento |
| Cache privata tra contesti di autorizzazione; `listChanged` invalida una volta (m5) | Testato: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testato: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Non implementato | Non implementato | Non implementato | Solo riferimento |

## Estensioni

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (riferimento) |
| --- | --- | --- | --- | --- | --- | --- |
| App MCP (Stabile) con fallback testuale | Non implementato | Testato: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Non implementato | Non implementato | Non implementato | Solo riferimento |
| Tasks (Beta): attivazione facoltativa, polling, `tasks/update`, annullamento, associazione al chiamante, riavvio (M6) | Testato: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Non implementato | Testato: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) con `ModelContextProtocol.Extensions.Tasks` | Non supportato come previsto: l'API moderna dell'SDK Java 2.2.0 non supporta Tasks | Non implementato | Solo riferimento |
| Negoziazione dell'estensione con e senza l'estensione (m1) | Testato: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Non implementato | Testato: `SelfTest.cs` | Non supportato come previsto: nessun esempio Java esercita l'estensione | Non implementato | Solo riferimento |
| Eventi (Beta) facoltativo | Testato: `test_events.py` | Non implementato | Non implementato | Non implementato | Non implementato | Solo riferimento |
| Autorizzazione gestita dall'azienda e credenziali client (Stabile) | Testato: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testato: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), solo contratto di base | Non implementato | Non implementato | Non implementato | Solo riferimento |

## Trasporto, gateway e autorizzazione

| Comportamento | Python | TypeScript | C# | Java | Rust | Go (riferimento) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` corrispondere al corpo; `400` con `-32020` (m4) | Testato: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testato: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Non implementato | Non implementato | Non implementato | Solo riferimento |
| Le intestazioni proiettate non autorizzano mai; negazione dell'ambito e step-up | Testato: `test_gateway.py` | Testato: `gateway.test.ts` | Non implementato | Non implementato | Non implementato | Solo riferimento |
| Contesto di tracciamento W3C attraverso il passaggio (m2) | Testato: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testato: `gateway.test.ts` | Non implementato | Non implementato | Non implementato | Solo riferimento |
| RFC 9207 `iss` verifica prima della richiesta del token (m7) | Testato: `test_gateway.py` test di step-up; `test_enterprise_auth.py` | Testato: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Non implementato | Non implementato | Non implementato | Solo riferimento |
| CIMD per primo, DCR come fallback di compatibilità (D4, m8) | Testato: `test_enterprise_auth.py` test di registrazione | Testato: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Non implementato | Non implementato | Non implementato | Solo riferimento |

## Osservazioni remote

Il **2026-12-05 alle 01:47 UTC**, Python `mcp==2.3.0` ha osservato l'endpoint pubblico Microsoft
Learn. Le [acquisizioni datate e la riproduzione](remote-observations/README.md)
distinguono una sonda moderna non riuscita da una connessione legacy selezionata esplicitamente.

| Comportamento remoto | Prove e stato |
| --- | --- |
| Luglio `server/discover` | Supporto non disponibile osservato: HTTP 200 conteneva `-32601`. Il client rigoroso ha rifiutato il downgrade; il supporto di luglio non è stato accertato. |
| Inizializzazione legacy ed elenco del catalogo | Osservato: una connessione separata ha negoziato **2025-06-18** e ha elencato tre strumenti pubblici. Non è stato chiamato alcuno strumento. |
| Autorizzazione, sottoscrizioni, estensioni ed esecuzione degli strumenti | NON VERIFICATO: solo metadati; le funzionalità dichiarate non sono state esercitate. |
| Endpoint ospitati di Foundry Toolbox | NON VERIFICATO: non sono stati usati endpoint di progetto né credenziali. [3.16](../16-foundry-toolbox/README.md) e [Foundry Toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) mantengono le relative avvertenze; i client usano fixture locali nella CI. |
| Inspector, VS Code e altri host interattivi | NON VERIFICATO da questa osservazione: usa il client SDK Python, non quegli host. |

I controlli locali `RemoteObservationTests` verificano queste acquisizioni senza contattare
Microsoft Learn, inclusa un’asserzione negativa che non dimostra né luglio
né il supporto. Un endpoint ospitato può cambiare indipendentemente dal suo SDK o da queste
istantanee; non trasformare un’osservazione in una garanzia di protocollo.

## Come aggiornare questa pagina

1. Aggiungi o modifica una cella solo con un test eseguito dalla CI degli esempi, oppure indicando un motivo
   NON VERIFICATO.
2. Registra la data e le versioni bloccate degli SDK che hai controllato.
3. Se un SDK aggiunge una funzionalità che era **prevista come non supportata**, modifica la cella
   solo dopo il superamento di un test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->