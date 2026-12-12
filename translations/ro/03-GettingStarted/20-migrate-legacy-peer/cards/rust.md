# Fișă de migrare Rust

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un peer MCP Rust de la revizia 2025-11-25 la
2026-07-28 cu SDK-ul oficial, `rmcp` 3.12.1. Aceasta explică modul în care un client
selectează o revizie, tipurile de răspuns compatibile cu MRTR și unde se află starea serverului.
Nu include exerciții despre extensii.

Linkurile către surse indică
[`rmcp-v3.12.1` eticheta](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Căile sunt relative la `crates/rmcp/src`.

## Alegeți punctul de intrare

- **Clientul.** `ServiceExt::serve` folosește în continuare vechiul `initialize`
  handshake (`service/client.rs`, linia 746). Pentru a comunica folosind 2026-07-28, apelați
  `ClientServiceExt::serve_with_lifecycle` (linia 768) cu un
  `ClientLifecycleMode` (liniile 749–762). Notele
  [versiunii rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  spun că clienții „optează pentru acest ciclu de viață cu `serve_with_lifecycle` și
  `ClientLifecycleMode::Discover` sau `Auto`".
- **Serverul.** Returnați versiunile acceptate din
  `ServerHandler::supported_protocol_versions`. Dacă lista nu conține nicio versiune
  în handshake, rmcp respinge `initialize` cu `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, liniile 478–505). Pentru
  HTTP, folosiți `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (redenumit din `with_stateful_mode` în
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cum selectează Discover și Auto o revizie

Ambele moduri trimit mai întâi `server/discover` prin `discover_startup`
(`service/client.rs`, liniile 1070–1190):

- Câmpul `_meta` al cererii denumește fiecare intrare din `preferred_versions` pe rând.
  Versiunea din `ClientConfig::with_protocol_version` nu este folosită aici.
- În modul `DiscoverResult`, rmcp alege prima versiune preferată pe care
  serverul o enumeră (`select_protocol_version`, linia 326). Dacă nu există nicio potrivire,
  returnează `NoCompatibleProtocolVersion` (linia 1126). Un răspuns
  `preferred_versions` returnează `NoPreferredProtocolVersion` (linia 1083).
- În modul `-32022`, rmcp reîncearcă folosind următoarea versiune preferată pe care o
  `data.supported` enumeră eroarea sau returnează `NoCompatibleProtocolVersion`
  (linia 1169).
- Un răspuns reușit care nu este un `DiscoverResult`, de exemplu `{}`, returnează
  `ExpectedInitResult` (linia 1143). Niciunul dintre moduri nu revine la versiunea anterioară.
- Orice altă eroare JSON-RPC corelată marchează peer-ul ca fiind de tip legacy (linia 1187),
  cu excepția `-32021` și `-32020`, care sunt respingeri moderne
  (`is_modern_rejection_code`, linia 973). Erorile de transport sunt returnate, nu
  tratate ca legacy.
- Pentru Streamable HTTP, un răspuns 4xx la `server/discover` devine o eroare JSON-RPC corelată. rmcp păstrează eroarea serverului sau sintetizează
  pentru un corp gol sau text simplu. Răspunsurile 401 și 403 rămân erori de transport `-32600`
  liniile 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Modurile diferă doar prin ceea ce se întâmplă în continuare).

liniile 886–964 (`service/client.rs`,
nu trimite niciodată):

- **`Initialize`** . Execută `server/discover`handshake-ul cu versiunea `initialize`
  versiune. `ClientConfig` returnează eroarea unui peer legacy:
- **`Discover { preferred_versions }`** „Modul Discover nu revine la versiunea anterioară”
  linia 902 (. Nu are un timeout încorporat,)așa că continuă să aștepte dacă peer-ul nu răspunde.
  execută
- **`Auto { preferred_versions, legacy_version }`** după un răspuns legacy. Dacă eșuează, returnează `initialize` cu ambele
  erori `LegacyFallbackFailed` liniile 924–937
  . De asemenea, revine la versiunea anterioară dacă peer-ul nu răspunde în (10 secunde), linia 764
  , apoi ignoră un (`DEFAULT_AUTO_DISCOVER_TIMEOUT`răspuns Discover întârziat)liniile 939–951
  . Revenirea la versiunea anterioară (folosește)dacă este `initialize` , altfel
  `legacy_version` versiunea `Some`liniile 926–928 și 941–943 `ClientConfig` Versiunea
  (este implicit).

, adică `ClientConfig` , liniile 156–159 și 176 `ProtocolVersion::LATEST`. Această revizie nu are
2026-07-28 (`model.rs`handshake, așadar o revenire la versiunea anterioară fără versiune fixată)trimite
cu `Auto` . Fixați-o cu `initialize` , linia 201
`"protocolVersion": "2026-07-28"`. Timeoutul de 10 secunde nu poate fi configurat prin
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`linia 862)Selecția măsurată
`serve_with_lifecycle` (Am rulat fiecare mod cu peer-urile înghețate ale lecției, folosind).

### exemplul din

soluția Rust pentru nucleul fără stare `lifecycle`
Primele cinci rânduri folosesc
[. Rândurile HTTP folosesc](../../17-stateless-core/solution/rust/README.md).
. O dată reprezintă revizia `legacy_peer.py --discover-error <reply>`raportată de
; orice altceva reprezintă eroarea de pornire. `http_peer.py --discover-status <status>`a dat același rezultat cu și fără o versiune fixată
Răspunsul peer-ului `peer_info().protocol_version` Niciun rezultat după 20 s
2025-11-25 după 10 s `Auto` HTTP 400, corp gol
`legacy_version`.

| HTTP 401 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 403 | Server Rust 17 |
| Fixarea versiunii contează pe fir, nu în acest tabel. La revenirea la versiunea anterioară, fără versiune fixată, | 2025-11-25 | `-32600` | 2025-11-25 |
| trimite | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| cu | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| , iar cu versiunea fixată | `-32022` | 2026-07-28 | 2026-07-28 |

trimite 2025-11-25. `Auto`
Ce înseamnă asta pentru clientul dvs.: `initialize` revine la o versiune inferioară la orice eroare care pare legacy, inclusiv `"protocolVersion": "2026-07-28"`și `Auto`
, precum și în cazul unui peer lent. După pornire, verificați

și înregistrați sau refuzați revenirea la o versiune inferioară.

- `Auto` nu revine la o versiune inferioară la HTTP 401 sau 403, astfel încât un front-end de autentificare nu îl poate forța `-32602` să folosească handshake-ul legacy.
  `-32000`nu revine niciodată la o versiune inferioară, dar nu expiră timpul de așteptare pentru un peer care nu răspunde.
  `peer_info().protocol_version` Încadrați
- `Auto` în
  Un
- `Discover` client nu poate ajunge la un server care acceptă numai 2026-07-28.
  Clientul HTTP Rust existent folosește Discover `serve_with_lifecycle` în lecția 06 apelează `tokio::time::timeout`.
- cu `Initialize` peste

## liniile 20–27

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
. Afișează revizia selectată `serve_with_lifecycle` din
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
liniile 32 și 40 `StreamableHttpClientTransport` (. Apelul său)apel
liniile 14–18 `peer_info()` (nu afectează selecția)Discover.
`with_protocol_version(V_2026_07_28)` Deoarece nu are mecanism de revenire la versiunea anterioară, eșuează cu fiecare peer legacy. În cazul (unui) , se închide cu
pentru un 400 cu corp gol,

pentru
`http_peer.py`401 și `-32600` pentru 403. Testul smoke verifică dacă cererile `AuthRequired` sunt
, apoi `InsufficientScope` , cu
, pentru fiecare cerere `server/discover`, `tools/list`și fără `tools/call`Tipuri de răspuns compatibile cu MRTR
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`Serverul `_meta`returnează
`Mcp-Session-Id`.

## , nu

- **, linia 639.** `ServerHandler::call_tool` și `CallToolResponse`returnează
  `CallToolResult` (`handler/server.rs`și). `get_prompt` liniile 511 și 553
  `read_resource` este `GetPromptResponse` , sau `ReadResourceResponse`
  (, liniile 105–113). `CallToolResponse` , iar `Complete`, `InputRequired`convertește folosind
  `Task` (`model/mrtr.rs`linia 115). rmcp trimite `CallToolResult` numai către peer-uri 2026-07-28
  `.into()` (, liniile 86–113)Clientul `input_required` răspunde în
  (`handler/server.rs`runde).
- **prin intermediul propriului.** `RunningService::call_tool` , până la `input_required` , și
  returnează un `ClientHandler`final `DEFAULT_MRTR_MAX_ROUNDS` (10), linia 2417;
  , linia 53 `CallToolResult` (`service/client.rs`trimite o singură rundă și tratează un răspuns
  `model/mrtr.rs`MRTR sau de tip task ca fiind neașteptat). `Peer::call_tool` linia 1832
  . Pentru a inspecta răspunsul brut, folosiți (linia 1583)Serverul din lecția 17 returnează
  `call_tool_once` (numai rezultate. Nu testează).

sau `Complete` Păstrați starea în afara handlerului care procesează fiecare cerere
`InputRequired` Notele versiunii rmcp-v3.0.0 spun: „RMCP creează un handler nou pentru fiecare `Task`.

## cerere, așadar starea persistentă trebuie să se afle în afara handlerului.” Documentația

mai precizează că cererile 2026-07-28 „sunt întotdeauna
procesate fără stare”, indiferent de setarea sesiunii legacy
`StreamableHttpServerConfig` , liniile 227–230
Serverul din lecția 17 își păstrează coșurile într-un
(`transport/streamable_http_server/tower.rs`un).

și îl clonează în fiecare handler din fabrica de servicii `Store` (în
`Arc<Mutex<HashMap>>`) Fiecare handle este asociat apelantului care l-a creat, așa că un client care se mută
(`replica_app` între replici își păstrează coșul, iar ceilalți apelanți nu îl pot folosi.
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Nivel și extensii
Rust este de nivelul 1 în

## lista SDK-urilor

Pagina [cu nivelurile SDK-urilor](https://modelcontextprotocol.io/docs/sdk).
spune că SDK-urile de nivelul 1 „implementează toate funcționalitățile non-experimentale” și că [„extensiile de protocol](https://modelcontextprotocol.io/community/sdk-tiers)
precum Tasks și MCP Apps
nu sunt obligatorii pentru niciun (nivel”. rmcp 3.12.1 include tipuri pentru extensia) , dar această lecție nu le testează. Nu afirmați că Rust acceptă extensii
pe baza acestei fișe. `io.modelcontextprotocol/tasks`
Rulați exercițiul cu peer-ul vechi
Exercițiul Rust cu peer-ul vechi

## rulează testele pentru peer-ul vechi și cel modern din lecție, folosind peer-urile Python înghețate. Din

, rulați [și așteptați-vă la 13 teste reușite în patru binare.](../solution/rust/README.md) Testele confirmă tabelul de selecție măsurată și mai arată că:
returnează eroarea peer-ului legacy după ce trimite doar/, așadar nu revine niciodată în mod silențios la o versiune inferioară.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`„cereri sunt
`cargo test --locked` apoi

fără

- **`Discover`** să revii în tăcere.
  `server/discover`și nu revine niciodată în tăcere la o versiune inferioară.
- **`Auto`** trimite `initialize` și selectează 2025-11-25 pentru `-32601`,
  `-32602`, `-32000`, un HTTP 400 gol și 10 secunde de tăcere. De asemenea,
  revine la `-32010` din sondă. În cazul unui peer modern strict, acest lucru
  se termină cu `LegacyFallbackFailed` cu ambele erori.
- După ce `Auto` revine la, `initialize` nu are timeout, așa că încadrați pornirea în
  `tokio::time::timeout` în ambele moduri.
- rmcp nu validează `structuredContent` față de `outputSchema` la nivelul
  clientului, așa că în exercițiu `try_tool` face acest lucru.

## Rulați verificarea de paritate

Folosiți Rust 1.100.1 și Python 3.13.17 cu `mcp==2.3.0`. Din
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Așteptați-vă la:

- **Cargo:** `4 passed` (teste unitare) și `2 passed` (`tests/wire.rs`).
- **Testul de protocol:** `Ran 5 tests` și `OK`.
- **Testul de transcript:** `Ran 1 test` și `OK`. Testul redă toți cei nouă pași
  ai transcriptului de protocol partajat.

Pentru a reproduce un rând din tabelul de selecție, rulați `lifecycle` exemplul cu un
mod (`initialize`, `discover`, `auto`, sau `auto-pinned`) și un peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Așteptați-vă la `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Cu
`discover`, așteptați-vă la `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` și codul de ieșire 1. Duratele pot varia.

Pentru un peer HTTP, porniți `http_peer.py` într-un terminal. Acesta afișează
`Serving http://127.0.0.1:<port>/mcp`. Într-un al doilea terminal, transmiteți acel URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Pentru a rula testul rapid al clientului din lecția 06, din
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Așteptați-vă la `1 passed` din `tests/smoke.rs`.

Aceste verificări acoperă descoperirea, anvelopa per solicitare și erorile de versiune,
indiciile de cache cu o ordine fixă a instrumentelor, un handle asociat apelantului de-a lungul a două
replici și selectarea ciclului de viață în raport cu peer-uri înghețate. Nu acoperă
MRTR `input_required` runde, `subscriptions/listen`, resursele sau orice
extensie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->