# Exercițiu cu peer vechi în Rust

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest proiect Cargo rulează exercițiul lecției cu peer vechi/peer modern
SDK-ul oficial pentru Rust, `rmcp` 3.12.1. Testele pornesc peer-ii Python înghețați în
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se conectează cu fiecare mod de ciclu de viață rmcp și înregistrează
fiecare mesaj JSON-RPC. Demonstrează ce revizie a fost rulată, eșuează în cazul unei
retrogradări silențioase și raportează diferit o funcționalitate nesuportată față de una eșuată.
Citiți mai întâi [lecția](../../README.md) și
[fișa de migrare Rust](../../cards/rust.md) .

## Cerințe preliminare

- Rust 1.100.1 (ediția 2024, `rust-version = "1.100"`). Crate-ul fixează versiunea
  `rmcp = "=3.12.1"`, iar `Cargo.lock` este inclus în commit, așa că pasați întotdeauna
  `--locked`.
- Python 3.13 pe `PATH` drept `python`. Peer-ii folosesc numai biblioteca standard,
  deci nu este nimic de instalat. Pentru a folosi alt interpretor, setați variabila de `PYTHON`
  mediu la calea acestuia.

Testele HTTP folosesc transportul reqwest din rmcp fără TLS, așa că procesul de compilare nu
are nevoie de un compilator C. Pentru setul de instrumente Windows GNU, urmați
[notele despre setul de instrumente Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
din lecția 17.

## Rularea testelor

Din acest dosar:

```powershell
cargo test --locked
```

Așteptați-vă la patru rânduri de rezultate, câte unul pentru fiecare binar de test:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` durează aproximativ 13 secunde, deoarece `Auto` așteaptă 10 secunde
un peer silențios înainte de a reveni la alternativa anterioară. Fiecare pornire se execută cu o limită de timp,
așa că un peer defect face testul să eșueze în loc să-l blocheze.

## Conținutul proiectului

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) conține funcțiile auxiliare. Acestea reproduc
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` încapsulează orice transport client rmcp și scrie fiecare mesaj într-un
    `Trace`, în același `{"dir", "message"}` format ca urmele Python.
  - `connect` apelează `serve_with_lifecycle` în `tokio::time::timeout`.
  - `refuse_downgrade` eșuează dacă rmcp nu a selectat 2026-07-28.
  - `prove_revision` și `require_modern` stabilesc numai din urma înregistrată ce
    revizie a fost rulată.
  - `try_tool` și `try_resources` returnează `ok`, `unsupported`, sau `failed`.
  - `check_output` verifică `structuredContent` rezultatul în raport cu
    `outputSchema`instrumentului. Acoperă `type`, `properties`, `required`, și `items`,
    ceea ce este suficient pentru instrumentul acestei lecții. În producție, folosiți un validator complet pentru JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) tratează modul în care `Discover` selectează o revizie. `Auto`
  acoperă răspunsurile Streamable HTTP.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) acoperă răspunsurile Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) acoperă rezultatele nesuportate și eșuate
  și schema rezultatului.

Peer-ii sunt:

| Peer | Comportament |
| --- | --- |
| `auth_error_peer.py` cu `WEATHER_TOKEN=let-me-in` | Server strict 2026-07-28. Refuză `initialize` cu `-32022`. Fără token, `get_forecast` returnează `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Server înghețat 2025-11-25, cu numai funcționalitatea `tools` . `<reply>` stabilește modul în care răspunde `server/discover`. |
| `broken_peer.py --mode silent` | Citește cererile și nu răspunde niciodată. |
| `http_peer.py --discover-status <status>` | Server Streamable HTTP înghețat 2025-11-25, care răspunde `server/discover` cu `<status>`. |

## Ce demonstrează fiecare test

| Test | Ce demonstrează | Regula specificației |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` selectează 2026-07-28. Pe fir, mesajul este `server/discover`, `tools/list`, `tools/call`, fără `initialize`. `get_forecast` returnează `structuredContent` care corespunde `outputSchema`, iar `require_modern` acceptă urma înregistrată. | Un client compatibil cu ambele generații "**AR TREBUI** să sondeze cu `server/discover` înainte de a trimite orice altă cerere” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | În raport cu `-32601`, `-32602`, și `-32000`, `Discover` returnează eroarea peer-ului după ce trimite numai `server/discover`. `Auto` trimite `initialize` la 2025-11-25 și selectează 2025-11-25, iar `refuse_downgrade` o detectează. Un rezultat `{}` oprește ambele moduri cu `ExpectedInitResult`. În raport cu peer-ul modern, `Auto` selectează și 2026-07-28. | „Alternativa **NU TREBUIE** să depindă de un anumit cod de eroare” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un client care acceptă doar versiunea modernă eșuează în raport cu un server vechi: „Pe stdio, clienții **AR TREBUI** să trimită `server/discover` mai întâi, pentru a eșua în mod determinist; apoi clientul prezintă utilizatorului o eroare cu indicații utile” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Fără `legacy_version`, alternativa `initialize` solicită 2026-07-28, `ClientConfig` versiunea. Peer-ul vechi răspunde în continuare cu 2025-11-25. | comportamentul SDK-ului. Consultați [fișa](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Verificarea urmei respinge o urmă 2025-11-25, chiar dacă apelul instrumentului a funcționat. Un apel eșuat `Discover` lasă o urmă nedovedită, pe care verificarea o respinge și ea. | Aceeași regulă de versioning: prezentați o eroare cu indicații utile, nu continuați în mod silențios. |
| `silent_peers_are_bounded` | `Auto` revine la alternativa anterioară după 10 secunde de tăcere. `Discover` nu returnează niciodată de la sine, așa că limita apelantului, (3 secunde aici,) îl oprește. După ce `Auto` revine la alternativa anterioară, așteaptă `initialize` fără o limită proprie, așa că un peer care nu răspunde este oprit numai de limita apelantului, (13 secunde aici). | Un peer care „nu răspunde într-un interval de așteptare rezonabil” este vechi ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Un 401 sau 403 pe `server/discover` oprește ambele moduri, cu `WWW-Authenticate` provocarea de la `auth_challenge()`. Niciunul nu trimite `initialize`. | 401 și 403 provin din [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu din versioning, așa că nu sunt dovezi privind generația (politica lecției). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp transformă un 400 gol în `-32600`. `Discover` îl returnează; `Auto` revine la 2025-11-25. | Un client compatibil cu ambele generații "**POATE** detecta ce generație implementează serverul încercând mai întâi o cerere modernă. Pe `400 Bad Request`, clientul **AR TREBUI** să inspecteze corpul răspunsului înainte de a reveni la alternativa anterioară” ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Peer-ul vechi nu are funcționalitatea `resources` și nici instrumentul `get_alerts` . Ambele sunt `unsupported`, iar mesajul transmis nu conține `resources/list` și are doar un singur `tools/call`, pentru `get_forecast`. | Ambele părți **TREBUIE** să „folosească numai funcționalitățile negociate cu succes” ([ciclu de viață 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Fără token, `get_forecast` returnează `-32010`. Rezultatul este `failed`, clientul rămâne la 2026-07-28 și nimic nu trimite `initialize`, în niciunul dintre moduri. | Numai sondarea stabilește generația. Un apel eșuat nu oferă informații (politica lecției). |
| `a_guarded_discover_fails_both_modes` | Când peer-ul refuză `server/discover` cu `-32010`, `Discover` returnează `-32010`. `Auto` îl tratează ca pe un peer vechi, trimite `initialize`și returnează `LegacyFallbackFailed` cu `-32010` și cu peer-ul strict `-32022`. | Orice altceva decât o eroare modernă recunoscută „identifică un server vechi” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Politica lecției nu revine la alternativa anterioară în cazul unei erori de permisiune; în Rust, folosiți `Discover` în acest caz. |
| `output_that_breaks_the_schema_is_a_failure` | Cu `--bad-output`, funcția rmcp `call_tool` returnează rezultatul greșit `structuredContent` ca pe un succes. `try_tool` raportează `failed`, în ambele generații. | „Serverele **TREBUIE** să furnizeze rezultate structurate care respectă această schemă. Clienții **AR TREBUI** să valideze rezultatele structurate în raport cu această schemă” ([instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Cele două teste unitare din `src/lib.rs` verifică `check_output` și faptul că
`prove_revision` semnalează o cerere fără versiunea 2026-07-28 `_meta` .

## Ce face și ce nu face rmcp

Am observat aceste comportamente în rmcp 3.12.1. Liniile din codul sursă sunt în
[fișa de migrare Rust](../../cards/rust.md).

- `Discover` nu revine niciodată la alternativa anterioară. Returnează eroarea peer-ului și nu are
  proprie limită de timp.
- `Auto` revine la alternativa anterioară pentru orice eroare JSON-RPC de sondare, cu excepția erorilor moderne
  erori `-32022`, `-32021`, și `-32020`. Testele demonstrează acest lucru pentru `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), și `-32010`. De asemenea, revine la alternativa anterioară după
  10 secunde de tăcere. Această limită de timp nu poate fi configurată.
- După ce `Auto` revine la alternativa anterioară, cererea `initialize` nu are limită de timp. Încadrați
  pornirea într-o limită de timp `tokio::time::timeout` în ambele moduri.
- Un răspuns de succes care nu este un `DiscoverResult`, cum ar fi `{}`, oprește ambele moduri
  cu `ExpectedInitResult`. Tabelul lecției pentru stdio consideră acel răspuns
  vechi, așa că `Auto` nu revine la alternativa anterioară în situațiile în care lecția spune că poate.
- Prin HTTP, un 401 sau 403 rămâne o eroare de transport, așa că `Auto` nu
  retrogradează versiunea. `auth_challenge()` returnează valoarea `WWW-Authenticate` pentru ambele,
  dar `is_authorization_required()` este `true` numai pentru 401.
- rmcp nu verifică `structuredContent` în raport cu `outputSchema` pe
  client. Validați-l voi înșivă, așa cum `try_tool` face.

## NEVERIFICAT

- **Alte platforme.** Am rulat testele numai pe Windows cu setul de instrumente
  `x86_64-pc-windows-gnu` . Compilările pentru Linux, macOS și MSVC nu au fost
  rulate.
- **Formatare și verificări statice.** `rustfmt` și `clippy` nu erau instalate în setul de instrumente pentru
  validare, așa că `cargo fmt --check` și `cargo clippy` nu au fost
  rulate.
- **Neacoperit.** Testele nu exercită o `-32022` reîncercare,
  `-32020` nici `-32021` runde pe sondare, MRTR `input_required` sau extensia
  Tasks. Niciun peer înghețat din această lecție nu produce astfel de răspunsuri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->