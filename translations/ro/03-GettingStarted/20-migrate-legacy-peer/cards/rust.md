# Cartelă de migrare Rust

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această cartelă pentru a migra un peer MCP Rust de la revizia 2025-11-25 la
2026-07-28 cu SDK-ul oficial, `rmcp` 3.12.1. Explică modul în care un client
selectează o revizie, tipurile de răspuns compatibile cu MRTR și locul în care se află starea serverului. Lecția nu conține exerciții despre extensii.
Lecția nu conține exerciții despre extensii.

Linkurile către surse indică
[`rmcp-v3.12.1` eticheta](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Căile sunt relative la `crates/rmcp/src`.

## Alegeți punctul de intrare

- **Clientul.** `ServiceExt::serve` folosește în continuare vechiul `initialize`
  handshake (`service/client.rs`, linia 746). Pentru a comunica folosind 2026-07-28, apelați
  `ClientServiceExt::serve_with_lifecycle` (linia 768) cu o
  `ClientLifecycleMode` (liniile 749–762). Notele de lansare
  [rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  spun că clienții „optează pentru acest ciclu de viață folosind `serve_with_lifecycle` și
  `ClientLifecycleMode::Discover` sau `Auto`".
- **Serverul.** Returnați versiunile acceptate din
  `ServerHandler::supported_protocol_versions`. Dacă lista nu conține nicio versiune
  cu handshake, rmcp respinge `initialize` cu `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, liniile 478–505). Pentru
  HTTP, folosiți `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (redenumit din `with_stateful_mode` în
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cum selectează Discover și Auto o revizie

Ambele moduri trimit mai întâi `server/discover` prin `discover_startup`
(`service/client.rs`, liniile 1070–1190):

- Câmpul `_meta` al cererii denumește fiecare intrare din `preferred_versions` pe rând.
  Versiunea din `ClientConfig::with_protocol_version` nu este folosită aici.
- În cazul unui `DiscoverResult`, rmcp alege prima versiune preferată pe care o
  listează serverul (`select_protocol_version`, linia 326). Dacă niciuna nu corespunde,
  returnează `NoCompatibleProtocolVersion` (linia 1126). Un
  `preferred_versions` gol returnează `NoPreferredProtocolVersion` (linia 1083).
- În cazul `-32022`, rmcp reîncearcă folosind următoarea versiune preferată din
  `data.supported` lista erorii sau returnează `NoCompatibleProtocolVersion`
  (linia 1169).
- Un răspuns de succes care nu este un `DiscoverResult`, precum `{}`, returnează
  `ExpectedInitResult` (linia 1143). Niciunul dintre moduri nu revine la versiunea anterioară.
- Orice altă eroare JSON-RPC corelată indică faptul că peerul folosește versiunea veche (linia 1187),
  cu excepția `-32021` și `-32020`, care sunt respingeri ale versiunii moderne
  (`is_modern_rejection_code`, linia 973). Erorile de transport sunt returnate, nu
  tratate ca indicând o versiune veche.
- Cu Streamable HTTP, un răspuns 4xx la `server/discover` devine o eroare JSON-RPC corelată.
  rmcp păstrează propria eroare a serverului sau generează `-32600`
  pentru un corp gol sau text simplu. Erorile 401 și 403 rămân erori de transport
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  liniile 412–454).

Modurile diferă doar prin ce se întâmplă în continuare (`service/client.rs`,
liniile 886–964):

- **`Initialize`** nu trimite niciodată `server/discover`. Rulează `initialize`
  handshake-ul cu `ClientConfig` versiunea.
- **`Discover { preferred_versions }`** returnează eroarea unui peer cu versiunea veche:
  „Modul Discover nu revine la versiunea anterioară” (linia 902). Nu are un timeout integrat,
  așa că așteaptă în continuare dacă peerul nu răspunde.
- **`Auto { preferred_versions, legacy_version }`** rulează `initialize` după un răspuns de la un peer cu versiunea veche. Dacă eșuează, returnează
  cu ambele `LegacyFallbackFailed` erori
  liniile 924–937 (. Revine, de asemenea, la versiunea anterioară dacă peerul nu răspunde în)10 secunde
  , linia 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, apoi ignoră un)răspuns Discover întârziat
  liniile 939–951 (. Revenirea la versiunea anterioară)folosește `initialize` dacă acesta este
  `legacy_version` , altfel folosește `Some`versiunea `ClientConfig` liniile 926–928 și 941–943
  (Valoarea implicită a versiunii).

este `ClientConfig` , adică `ProtocolVersion::LATEST`, liniile 156–159 și 176
2026-07-28 (`model.rs`. Această revizie nu are)handshake, așa că o
revenire fără versiune fixată trimite `Auto` cu `initialize` . Fixați versiunea cu
`"protocolVersion": "2026-07-28"`, linia 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Timeoutul de 10 secunde nu poate fi configurat prin)linia 862
`serve_with_lifecycle` (Selecția măsurată).

### Am rulat fiecare mod împotriva peerurilor înghețate ale lecției, folosind exemplul din

soluția de bază Rust fără stare `lifecycle`
Primele cinci rânduri folosesc
[. Rândurile HTTP](../../17-stateless-core/solution/rust/README.md).
folosesc `legacy_peer.py --discover-error <reply>`. O dată reprezintă revizia pe care a
raportat-o; orice alt rezultat este o `http_peer.py --discover-status <status>`eroare de pornire.
a dat același rezultat cu și fără o versiune fixată `peer_info().protocol_version` Răspunsul peerului
Niciun rezultat după 20 s `Auto` 2025-11-25 după 10 s
`legacy_version`.

| HTTP 400, corp gol | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 401 | HTTP 403 |
| Server Rust 17 | 2025-11-25 | `-32600` | 2025-11-25 |
| Fixarea contează pe fir, nu în acest tabel. La revenire, fără versiune fixată, | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| trimite | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| cu | `-32022` | 2026-07-28 | 2026-07-28 |

, iar cu versiune fixată `Auto`
trimite 2025-11-25. `initialize` Ce înseamnă asta pentru clientul dvs.: `"protocolVersion": "2026-07-28"`revine la o versiune anterioară la orice eroare care pare să indice o versiune veche, inclusiv `Auto`
și

, precum și dacă peerul răspunde lent. După pornire, verificați

- `Auto` și înregistrați în jurnal sau refuzați revenirea la o versiune anterioară. `-32602` nu revine la o versiune anterioară pentru HTTP 401 sau 403, astfel încât un intermediar de autentificare nu îl poate forța
  `-32000`să folosească handshake-ul versiunii vechi.
  `peer_info().protocol_version` nu revine niciodată la o versiune anterioară, dar nu expiră timpul de așteptare dacă peerul nu răspunde.
- `Auto` Încapsulați
  în
- `Discover` Un
  client nu poate ajunge la un server care acceptă doar 2026-07-28. `serve_with_lifecycle` Clientul HTTP Rust existent folosește Discover `tokio::time::timeout`.
- în lecția 06 apelează `Initialize` cu

## prin

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
liniile 20–27 `serve_with_lifecycle` . Afișează revizia
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
selectată din `StreamableHttpClientTransport` (liniile 32 și 40). Apelul său
din `peer_info()` (liniile 14–18)nu afectează selecția Discover.
`with_protocol_version(V_2026_07_28)` Deoarece nu are mecanism de revenire, eșuează cu fiecare peer care folosește o versiune veche. În cazul (, se închide cu) pentru un răspuns 400 gol,
pentru

401 și
`http_peer.py`pentru 403. Testul său de verificare confirmă că cererile `-32600` sunt `AuthRequired` , apoi
, cu `InsufficientScope` , pentru fiecare cerere
, și fără `server/discover`, `tools/list`Tipuri de răspuns compatibile cu MRTR `tools/call`Serverul
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`returnează `_meta`, nu
`Mcp-Session-Id`.

## , linia 639

- **și.** `ServerHandler::call_tool` returnează `CallToolResponse`și
  `CallToolResult` (`handler/server.rs`liniile 511 și 553). `get_prompt` este
  `read_resource` , sau `GetPromptResponse` , liniile 105–113 `ReadResourceResponse`
  (, și). `CallToolResponse` convertește folosind `Complete`, `InputRequired`linia 115
  `Task` (`model/mrtr.rs`. rmcp trimite)doar către peeruri 2026-07-28 `CallToolResult` , liniile 86–113
  `.into()` (Clientul)răspunde în `input_required` runde
  (`handler/server.rs`prin propriul).
- **, până la.** `RunningService::call_tool` , apoi `input_required` returnează un rezultat final
  , linia 2417; `ClientHandler`, linia 53 `DEFAULT_MRTR_MAX_ROUNDS` (10)trimite o singură rundă și tratează un răspuns MRTR sau de tip task ca neașteptat
  linia 1832 `CallToolResult` (`service/client.rs`. Pentru a inspecta răspunsul brut, folosiți
  `model/mrtr.rs`linia 1583). `Peer::call_tool` Serverul din lecția 17 returnează
  doar rezultate. Nu testează (sau)Păstrați starea în afara handlerului pentru fiecare cerere
  `call_tool_once` (Notele de lansare rmcp-v3.0.0 spun: „RMCP creează un handler nou pentru fiecare).

cerere, așa că starea persistentă trebuie păstrată în afara handlerului.” `Complete` Documentația
`InputRequired` adaugă că cererile 2026-07-28 „sunt întotdeauna `Task`.

## deservite fără stare”, indiferent de setarea sesiunii versiunii vechi

, liniile 227–230
Serverul din lecția 17 păstrează coșurile într-un
`StreamableHttpServerConfig` un
și îl clonează în fiecare handler, în fabrica de servicii
(`transport/streamable_http_server/tower.rs`din).

Fiecare handle este asociat apelantului care l-a creat, așa că un client care se mută `Store` (între replici își păstrează coșul, iar ceilalți apelanți nu îl pot folosi.
`Arc<Mutex<HashMap>>`) Nivelul și extensiile
(`replica_app` Rust este de nivelul 1 în lista
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

SDK-urilor
Pagina

## nivelurilor SDK

spune că SDK-urile de nivelul 1 „implementează toate funcționalitățile care nu sunt experimentale” și că [„extensiile de protocol](https://modelcontextprotocol.io/docs/sdk).
precum Tasks și MCP Apps [nu sunt obligatorii pentru niciun](https://modelcontextprotocol.io/community/sdk-tiers)
nivel”. rmcp 3.12.1 include tipuri pentru extensia
, dar această lecție nu le testează. Nu afirmați că Rust acceptă extensia (pe baza acestei cartele.) Rulați exercițiul cu peeruri vechi
Exercițiul `io.modelcontextprotocol/tasks`
Rust cu peeruri vechi
rulează testele lecției cu peeruri vechi

## și moderne împotriva peerurilor Python înghețate. Din

, rulați [și așteptați-vă la 13 teste reușite în patru binare.](../solution/rust/README.md) Testele confirmă tabelul de selecție măsurat și adaugă că:
returnează eroarea peerului cu versiunea veche după ce trimite doar/, deci nu revine niciodată în mod silențios la o versiune anterioară.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`Returnează
`cargo test --locked` rezultate

Task-uri

- **`Discover`** extensiei
  `server/discover`vechi
- **`Auto`** trimite `initialize` și selectează 2025-11-25 pentru `-32601`,
  `-32602`, `-32000`, un HTTP 400 gol și 10 secunde de tăcere. De asemenea
  revine la `-32010` din sondă. În cazul unui peer modern strict, acest lucru
  se încheie cu `LegacyFallbackFailed` cu ambele erori.
- După ce `Auto` revine, `initialize` nu are timeout, așa că încadrați pornirea în
  `tokio::time::timeout` în ambele moduri.
- rmcp nu validează `structuredContent` în raport cu `outputSchema` pe
  client, așadar funcția din exercițiu `try_tool` o face.

## Rulați verificarea parității

Folosiți Rust 1.100.1 și Python 3.13.17 cu `mcp==2.3.0`.
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Rezultatul așteptat:

- **Cargo:** `4 passed` (teste unitare) și `2 passed` (`tests/wire.rs`).
- **testul de protocol:** `Ran 5 tests` și `OK`.
- **testul transcrierii:** `Ran 1 test` și `OK`. Testul reproduce toți cei nouă pași
  din transcrierea comună a protocolului.

Pentru a reproduce un rând din tabelul de selecție, rulați exemplul `lifecycle` cu un
mod (`initialize`, `discover`, `auto`, sau `auto-pinned`) și un peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Rezultatul așteptat `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Cu
`discover`, așteptați-vă la `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` și codul de ieșire 1. Duratele variază.

Pentru un peer HTTP, porniți `http_peer.py` într-un terminal. Afișează
`Serving http://127.0.0.1:<port>/mcp`. Într-un al doilea terminal, transmiteți acel URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Pentru a rula testul de verificare rapidă al clientului lecției 06, din
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Rezultatul așteptat `1 passed` din `tests/smoke.rs`.

Aceste verificări acoperă descoperirea, anvelopa fiecărei cereri și erorile de versiune,
indicii de cache cu o ordine fixă a instrumentelor, un handle legat de apelant în două
replici și selecția ciclului de viață în raport cu peer-uri înghețate. Ele nu acoperă
MRTR `input_required` runde, `subscriptions/listen`, resurse sau nicio
extensie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->