# Nucleu fără stare în Rust

> Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre descoperire, metadatele per apel, handle-uri explicite și
autorizarea între replici cu SDK-ul oficial Rust (`rmcp`). Citiți
[lecția și avertismentul privind identitatea exclusiv locală](../../README.md) înainte de a rula în modul HTTP
Acest port are aceleași instrumente, același comportament pe fir și aceleași teste ca versiunile Python,
TypeScript și C# soluții.

## Cerințe preliminare și configurare

Folosiți Rust 1.100.1 (ediția 2024, `rust-version = "1.100"`). Crate-ul fixează versiunea
`rmcp = "=3.12.1"`; `Cargo.lock` este inclus în repository, așadar transmiteți întotdeauna `--locked`. În
acest director:

```powershell
cargo build --locked
```

Compilați înainte de a rula clientul: acesta pornește binarul frate `server` din
același `target` director. Python 3.13.17 cu `mcp==2.3.0` este necesar doar pentru
testele de protocol comune din [Verificați](#verify).

## Rulați

```powershell
cargo run --locked --quiet --bin client
```

Rezultatul așteptat:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Pentru HTTP, lăsați acest server să ruleze. Acesta afișează
`{"url":"http://127.0.0.1:8017/mcp"}`; transmiteți `--port 0` pentru un port efemer.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Într-un alt terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Așteptați-vă la aceleași linii, cu excepția faptului că `Created on A; continued on B` (ordinea poate fi
inversată). Opriți serverul cu Ctrl+C.

## Verificați

Rulați aceste comenzi din acest director după `cargo build --locked`. Pe macOS sau Linux,
folosiți `target/debug/server`.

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

Așteptați-vă la `4 passed` (teste unitare) și `2 passed` (`tests/wire.rs`) de la Cargo, cinci teste de protocol
reușite, un test de transcript reușit (nouă pași pe fir)și două
instrumente listate. Rezultatul `tools/call` conține un `basket_id` și
`"replica": "stdio"`.

Indicați harness-urilor Python binarul compilat, nu `cargo run`. Fiecare harness
așteaptă 15 secunde pentru fiecare răspuns, iar o compilare la rece `cargo run` se scade din
acest timp de așteptare.

## Ce face și ce nu face rmcp aici

rmcp 3.12.1 oferă, fără cod suplimentar în acest exemplu:

- `server/discover` și verificări `_meta` per cerere. O versiune nesuportată
  returnează `-32022`; metadatele lipsă returnează `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, câmpurile de indiciu pentru cache și `Mcp-Method`/`Mcp-Name`
  validarea antetelor (`-32020`).
- Ciclul de viață al clientului, metadatele per cerere, rundele MRTR din
  `RunningService::call_tool`și antetele HTTP standard.
- Verificările `Host` de tip loopback `Origin` și `localhost` de origine `127.0.0.1` sunt acceptate; sunt acceptate numai originile
  care folosesc HTTP.

Acest exemplu implementează:

- **Ordinea instrumentelor.** `ToolRouter::list_all()` sortează instrumentele după nume
  (`handler/server/router/tool.rs`), așa că `list_tools` este scris manual pentru a păstra
  `create_basket` înainte de `add_document`. Setează `ttlMs: 0` și
  `cacheScope: "private"`.
- **Sonda `1900-01-01` deliberată.** În STDIO, clientul suprascrie
  `_meta` pentru o cerere cu `PeerRequestOptions::with_meta`. În HTTP, acesta
  trimite un POST brut: transportul SDK-ului adaugă `Mcp-Method` doar pentru
  2026-07-28 sau versiuni ulterioare (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitate, replici și gateway-ul.** Middleware-ul axum impune
  tokenurile didactice și acceptă numai originile loopback. rmcp copiază cererea HTTP
  `Parts` în contextul cererii, de unde handler-ul citește apelantul.
  Cele două replici și gateway-ul round-robin sunt implementate cu axum, nu cu rmcp.
- **Handle-uri.** Magazinul, handle-urile aleatorii de 24 de octeți, expirarea după cinci minute și
  limita de 100 de coșuri sunt definite în `Store`, partajat printr-un `Arc`.

Acest exemplu nu expune resurse, așa că nu verifică dacă `resources/read`
returnează `-32602` pentru o resursă lipsă. De asemenea, nu testează rezultatele
`input_required` MRTR, `subscriptions/listen`sau extensia Tasks. rmcp
are tipuri pentru toate acestea, dar lecția nu le verifică.

### Note despre lanțul de instrumente GNU pentru Windows

Am validat cu `x86_64-pc-windows-gnu`, deoarece lanțul de instrumente MSVC necesită
Visual Studio Build Tools. Cu lanțul de instrumente GNU:

- Dependența `windows-link` necesită `dlltool`, care la rândul său necesită un asamblor
  (`as.exe`) pe care lanțul de instrumente GNU pentru Rust nu îl include. Executabilul lanțului de instrumente
  `dlltool` rulează `as` din propriul director, nu din `PATH`, așadar copiați binutils MinGW-w64
  și fișierele DLL `as.exe` (alături de acesta) în
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. O nouă rulare
  care a plasat `as.exe` doar în `PATH` a eșuat cu `CreateProcess`.
- MinGW `dlltool` eșuează pentru căile cu peste 260 de caractere. Dacă procesul de compilare
  raportează `Can't open def file`, setați o `CARGO_TARGET_DIR`scurtă, de exemplu
  `C:\t`. Binarele vor fi plasate acolo, în loc de `target\debug`.

Acești pași se aplică numai lanțului de instrumente GNU pentru Windows. Compilările pentru Linux, macOS și MSVC
nu au fost rulate pentru acest exemplu.

## Diferențe la migrare

Acestea sunt modificările de la un server și client rmcp 2.x din perioada 2025-11-25 la acest exemplu
din 2026-07-28. rmcp 3.0.0 a fost prima versiune cu suport pentru 2026-07-28.

- **Pornirea clientului.** În rmcp 2.x, `client_config.serve(transport)` rulează
  `initialize`, apoi `notifications/initialized`. Acest client apelează
  `serve_with_lifecycle` cu
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Trimite `server/discover` și selectează prima versiune preferată enumerată de
  server.
- **Handshake.** O sesiune 2025-11-25 este negociată o singură dată. 2026-07-28 nu are
  handshake. Acest server enumeră numai 2026-07-28, așa că rmcp respinge o versiune
  `initialize` moștenită cu `-32022`.
- **Metadatele cererii.** În 2025-11-25, sesiunea transportă versiunea și
  capabilitățile. Acum fiecare cerere transportă `_meta` împreună cu versiunea protocolului,
  informațiile clientului și capabilitățile clientului. Serverul respinge o versiune
  nesuportată (`-32022`) sau câmpurile lipsă (`-32602`).
- **HTTP.** Serverele 2025-11-25 folosesc `Mcp-Session-Id`, un flux GET și
  `with_stateful_mode`. Acest server nu trimite niciun antet de sesiune. Folosește
  `with_legacy_session_mode(false)` (redenumit din `with_stateful_mode`) și
  `with_stateless_protocol_metadata_required(true)`.
- **Starea serverului.** Starea handler-ului persista înainte pe durata unei sesiuni. În HTTP, rmcp
  creează acum un handler nou pentru fiecare cerere, așa că magazinul coșurilor se află în afara
  acestuia.
- **Rezultatele instrumentelor.** `call_tool` returnau înainte `CallToolResult`. Acum
  returnează rezultatul compatibil cu MRTR `CallToolResponse`; `.into()` convertește un
  `CallToolResult`.
- **Politica versiunilor.** Versiunea era înainte implicită. Acum
  `supported_protocol_versions()` și `get_info().with_protocol_version(...)`
  indică 2026-07-28. Clientul folosește `Discover`, nu `Auto`, așadar un peer moștenit
  este tratat ca eroare, nu ca o retrogradare silențioasă.

Pentru a afla cum `Discover` și `Auto` aleg un protocol, consultați
[fișa de migrare Rust](../../../20-migrate-legacy-peer/cards/rust.md). Pentru a
compara modurile pe cont propriu, rulați `lifecycle` exemplul cu un peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Așteptați-vă la `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Modurile
sunt `initialize`, `discover`, `auto`, iar `auto-pinned`pentru un peer HTTP,
transmiteți `http <url>` în locul unei comenzi.

Surse:

- [notele versiunii rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  și [ghidul de migrare RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [versiunea rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  și [jurnalul de modificări](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Jurnalul de modificări al specificației [jurnalul de modificări](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ciclul de viață](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  și [transportul HTTP cu fluxuri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->