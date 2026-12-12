# Testarea compatibilității cu peer-uri vechi în Rust

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest proiect Cargo rulează exercițiul lecției cu peer-ul vechi/peer-ul modern, folosind
SDK-ul oficial Rust, `rmcp` 3.12.1. Testele pornesc peer-urile Python înghețate în
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se conectează folosind fiecare mod de ciclu de viață rmcp și înregistrează
fiecare mesaj JSON-RPC. Demonstrează ce revizie a fost folosită, eșuează la o
retrogradare silențioasă și raportează diferit o funcționalitate nesuportată față de una eșuată.
Citește mai întâi [lecția](../../README.md) și
[fișa de migrare Rust](../../cards/rust.md) .

## Cerințe preliminare

- Rust 1.100.1 (ediția 2024, `rust-version = "1.100"`). Crate-ul fixează versiunea
  `rmcp = "=3.12.1"`, iar `Cargo.lock` este inclus în proiect, așa că transmite întotdeauna
  `--locked`.
- Python 3.13 pe `PATH` ca `python`. Peer-urile folosesc doar biblioteca standard,
  deci nu este nimic de instalat. Pentru a folosi un alt interpretor, setează variabila de mediu `PYTHON`
  la calea către acesta.

Testele HTTP folosesc transportul reqwest din rmcp fără TLS, așa că versiunea nu
necesită un compilator C. Pentru setul de instrumente Windows GNU, urmează
[notele despre setul de instrumente Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
din lecția 17.

## Execută testele

Din acest director:

```powershell
cargo test --locked
```

Ar trebui să apară patru linii cu rezultate, câte una pentru fiecare binar de testare:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` durează aproximativ 13 secunde, deoarece `Auto` așteaptă 10 secunde
după un peer care nu răspunde, înainte de a reveni la versiunea anterioară. Fiecare pornire are o limită de timp,
așa că un peer defect face ca testul să eșueze în loc să se blocheze.

## Ce conține proiectul

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) conține funcțiile auxiliare. Acestea reproduc
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` încapsulează orice transport al unui client rmcp și scrie fiecare mesaj într-un
    `Trace`, în același `{"dir", "message"}` format ca jurnalele Python.
  - `connect` apelează `serve_with_lifecycle` în interiorul `tokio::time::timeout`.
  - `refuse_downgrade` eșuează dacă rmcp nu a selectat versiunea 2026-07-28.
  - `prove_revision` și `require_modern` stabilesc doar din urmărită ce
    revizie a fost folosită.
  - `try_tool` și `try_resources` returnează `ok`, `unsupported`, sau `failed`.
  - `check_output` verifică `structuredContent` în raport cu cel al instrumentului
    `outputSchema`. Acoperă `type`, `properties`, `required`, precum și `items`,
    ceea ce este suficient pentru instrumentul din această lecție. În producție, folosește un validator complet pentru JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) acoperă modul în care `Discover` selectează o revizie. `Auto`
  acoperă răspunsurile Streamable HTTP.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) acoperă răspunsurile Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) acoperă rezultatele nesuportate și eșuate
  și schema de ieșire.

Peer-urile sunt:

| Peer | Comportament |
| --- | --- |
| `auth_error_peer.py` cu `WEATHER_TOKEN=let-me-in` | Server strict 2026-07-28. Refuză `initialize` cu `-32022`. Fără token, `get_forecast` returnează `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Server 2025-11-25 înghețat, cu doar `tools` capabilitatea. `<reply>` stabilește cum răspunde `server/discover`. |
| `broken_peer.py --mode silent` | Citește cererile și nu răspunde niciodată. |
| `http_peer.py --discover-status <status>` | Server Streamable HTTP 2025-11-25 înghețat, care răspunde `server/discover` cu `<status>`. |

## Ce demonstrează fiecare test

| Test | Ce demonstrează | Regulă din specificație |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` selectează 2026-07-28. Pe fir, apare `server/discover`, `tools/list`, `tools/call`, fără `initialize`. `get_forecast` returnează `structuredContent` care corespunde `outputSchema`, iar `require_modern` acceptă jurnalul. | Un client compatibil cu ambele epoci "**AR TREBUI SĂ** sondeze cu `server/discover` înainte de a trimite orice altă cerere” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | În cazul `-32601`, `-32602`, iar `-32000`, `Discover` returnează eroarea peer-ului după ce trimite doar `server/discover`. `Auto` trimite `initialize` pentru 2025-11-25 și selectează 2025-11-25, iar `refuse_downgrade` o detectează. Un rezultat `{}` oprește ambele moduri cu `ExpectedInitResult`. În cazul peer-ului modern, `Auto` selectează și 2026-07-28. | „Revenirea la versiunea anterioară **NU TREBUIE** să fie declanșată de un singur cod de eroare specific” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un client compatibil doar cu versiunea modernă eșuează în cazul unui server vechi: „Pe stdio, clienții **AR TREBUI SĂ** trimită mai întâi `server/discover` pentru a eșua în mod determinist; clientul prezintă apoi utilizatorului o eroare care indică ce trebuie făcut” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Fără `legacy_version`, revenirea la versiunea anterioară `initialize` solicită 2026-07-28, `ClientConfig` versiunea. Peer-ul vechi răspunde totuși cu 2025-11-25. | comportamentul SDK-ului. Vezi [fișa](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Verificarea jurnalului respinge un jurnal 2025-11-25 chiar dacă apelul instrumentului a reușit. Un apel eșuat `Discover` lasă un jurnal neverificat, pe care verificarea îl respinge și ea. | Aceeași regulă privind versioning-ul: prezintă o eroare care indică ce trebuie făcut; nu continua în mod silențios. |
| `silent_peers_are_bounded` | `Auto` revine la versiunea anterioară după 10 secunde de tăcere. `Discover` nu se încheie de la sine, așa că limita de timp a apelantului (3 secunde aici) îl oprește. După ce `Auto` revine la versiunea anterioară, așteaptă pe `initialize` fără să aibă propria limită de timp, așa că un peer care nu răspunde este oprit doar de limita de timp a apelantului (13 secunde aici). | Un peer care „nu răspunde într-un interval de timp rezonabil” este vechi ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Un răspuns 401 sau 403 pe `server/discover` oprește ambele moduri, cu `WWW-Authenticate` provocarea de la `auth_challenge()`. Niciunul nu trimite `initialize`. | 401 și 403 provin din [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu din versioning, deci nu indică epoca (politica lecției). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp transformă un 400 gol în `-32600`. `Discover` îl returnează; `Auto` revine la versiunea 2025-11-25. | Un client compatibil cu ambele epoci "**POATE** detecta ce epocă implementează serverul încercând mai întâi o cerere modernă. Pentru `400 Bad Request`, clientul **AR TREBUI SĂ** inspecteze corpul răspunsului înainte de a reveni la versiunea anterioară” ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Peer-ul vechi nu are `resources` capabilitatea și nici `get_alerts` instrumentul. Ambele sunt `unsupported`, iar pe fir nu apare `resources/list` și există doar un singur `tools/call`, pentru `get_forecast`. | Ambele părți **TREBUIE SĂ** „Folosească doar capabilitățile negociate cu succes” ([ciclul de viață 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Fără token, `get_forecast` returnează `-32010`. Rezultatul este `failed`, clientul rămâne la 2026-07-28 și nu se trimite nimic `initialize`, în niciunul dintre moduri. | Doar sonda determină epoca. Un apel eșuat nu oferă dovezi (politica lecției). |
| `a_guarded_discover_fails_both_modes` | Când peer-ul refuză `server/discover` cu `-32010`, `Discover` returnează `-32010`. `Auto` îl tratează ca pe un peer vechi, trimite `initialize`și returnează `LegacyFallbackFailed` cu `-32010` și cu răspunsul peer-ului strict `-32022`. | Orice altceva decât o eroare modernă recunoscută „identifică un server vechi” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Politica lecției nu revine la versiunea anterioară în caz de eroare de permisiune; în Rust, folosește `Discover` pentru acest caz. |
| `output_that_breaks_the_schema_is_a_failure` | Cu `--bad-output`, metoda rmcp `call_tool` returnează valoarea `structuredContent` incorectă ca succes. `try_tool` raportează `failed`, în ambele epoci. | „Serverele **TREBUIE SĂ** furnizeze rezultate structurate conforme cu această schemă. Clienții **AR TREBUI SĂ** valideze rezultatele structurate în raport cu această schemă” ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Cele două teste unitare din `src/lib.rs` verifică `check_output` și faptul că
`prove_revision` semnalează o cerere fără versiunea 2026-07-28 `_meta` .

## Ce face și ce nu face rmcp

Am observat aceste comportamente în rmcp 3.12.1. Liniile din codul sursă sunt indicate în
[fișa de migrare Rust](../../cards/rust.md).

- `Discover` nu revine niciodată la versiunea anterioară. Returnează eroarea peer-ului și nu are
  propria limită de timp.
- `Auto` revine la versiunea anterioară pentru orice eroare JSON-RPC a sondei, cu excepția erorilor moderne
  erori `-32022`, `-32021`, și `-32020`. Testele demonstrează acest comportament pentru `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), precum și `-32010`. De asemenea, revine la versiunea anterioară după
  10 secunde de tăcere. Această limită de timp nu poate fi configurată.
- După ce `Auto` revine la versiunea anterioară, cererea `initialize` nu are limită de timp. Încadrează
  pornirea în `tokio::time::timeout` în ambele moduri.
- Un succes care nu este un `DiscoverResult`, de exemplu `{}`, oprește ambele moduri
  cu `ExpectedInitResult`. Tabelul stdio al lecției consideră acel răspuns drept
  vechi, așa că `Auto` nu revine la versiunea anterioară în situațiile în care lecția spune că poate.
- Prin HTTP, un 401 sau 403 rămâne o eroare de transport, așa că `Auto` nu
  face downgrade. `auth_challenge()` returnează valoarea `WWW-Authenticate` pentru ambele,
  dar `is_authorization_required()` este `true` doar pentru 401.
- rmcp nu verifică `structuredContent` în raport cu `outputSchema` pe
  client. Validează-l tu însuți, așa cum `try_tool` face.

## NEVERIFICAT

- **Alte platforme.** Am rulat testele doar pe Windows cu setul de instrumente
  `x86_64-pc-windows-gnu` . Versiunile pentru Linux, macOS și MSVC nu au fost
  rulate.
- **Formatare și lint-uri.** `rustfmt` și `clippy` nu erau instalate în setul de instrumente pentru
  validare, așa că `cargo fmt --check` și `cargo clippy` nu au fost
  rulate.
- **Neacoperit.** Testele nu exercită o `-32022` reîncercare,
  `-32020` sau `-32021` în sonda, rundele MRTR `input_required` , ori extensia
  Tasks. Niciun peer înghețat din această lecție nu produce astfel de răspunsuri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->