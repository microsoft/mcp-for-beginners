# Nucleu fără stare în Rust

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre descoperire, metadate per apel, handle-uri explicite și autorizare între replici
cu SDK-ul oficial Rust (`rmcp`). Citiți
[lecția și avertismentul privind identitatea disponibilă doar local](../../README.md) înainte de a rula modul HTTP
. Această portare are aceleași instrumente, același comportament pe fir și aceleași teste ca versiunile Python,
TypeScript și C# .

## Cerințe preliminare și configurare

Folosiți Rust 1.100.1 (ediția 2024, `rust-version = "1.100"`). Crate-ul fixează versiunea pentru
`rmcp = "=3.12.1"`; `Cargo.lock` este inclus în repository, așa că transmiteți întotdeauna `--locked`. În
acest director:

```powershell
cargo build --locked
```

Compilați înainte de a rula clientul: acesta pornește executabilul frate `server` din
același `target` dosar. Python 3.13.17 cu `mcp==2.3.0` este necesar doar pentru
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
`{"url":"http://127.0.0.1:8017/mcp"}`; transmiteți `--port 0` pentru un port temporar.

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

Rulați aceste comenzi din acest dosar după `cargo build --locked`. Pe macOS sau Linux,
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

Așteptați-vă la `4 passed` (teste unitare) și `2 passed` (`tests/wire.rs`) de la Cargo, cinci
teste de protocol reușite și un test de transcript reușit (nouă pași pe fir)și două
instrumente listate. Rezultatul `tools/call` conține un `basket_id` și
`"replica": "stdio"`.

Indicați scripturilor de testare Python executabilul compilat, nu `cargo run`. Fiecare script de testare
așteaptă 15 secunde pentru fiecare răspuns, iar o `cargo run` compilare la rece se pune la socoteală pentru
acest timp de așteptare.

## Ce face și ce nu face rmcp aici

rmcp 3.12.1 oferă, fără cod suplimentar în acest exemplu:

- `server/discover` și verificări `_meta` per cerere. O versiune nesuportată
  returnează `-32022`; metadatele lipsă returnează `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, câmpuri pentru indicii de cache și `Mcp-Method`/`Mcp-Name`
  validarea antetelor (`-32020`).
- Ciclul de viață al clientului, metadatele per cerere, rundele MRTR în
  `RunningService::call_tool`și antetele HTTP standard.
- Verificările de loopback `Host` și `Origin` ; sunt acceptate doar `localhost` și `127.0.0.1` originile
  care folosesc HTTP.

Acest exemplu implementează:

- **Ordinea instrumentelor.** `ToolRouter::list_all()` ordonează instrumentele după nume
  (`handler/server/router/tool.rs`), așa că `list_tools` este scris manual pentru a păstra
  `create_basket` înainte de `add_document`. Setează `ttlMs: 0` și
  `cacheScope: "private"`.
- **Verificarea intenționată `1900-01-01` de testare.** Prin STDIO, clientul suprascrie
  `_meta` pentru o cerere cu `PeerRequestOptions::with_meta`. Prin HTTP, acesta
  trimite o cerere POST brută: transportul SDK adaugă `Mcp-Method` doar pentru
  2026-07-28 sau versiuni ulterioare (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitate, replici și gateway-ul.** Middleware-ul axum impune
  tokenurile demonstrative și acceptă doar originile loopback. rmcp copiază cererea HTTP
  `Parts` în contextul cererii, de unde handlerul citește apelantul.
  Cele două replici și gateway-ul cu round-robin sunt implementate cu axum, nu cu rmcp.
- **Handle-uri.** Stocarea, handle-urile aleatorii de 24 de octeți, expirarea după cinci minute și
  limita de 100 de coșuri sunt definite în `Store`, partajată printr-un `Arc`.

Acest exemplu nu expune resurse, așa că nu verifică dacă `resources/read`
returnează `-32602` pentru o resursă lipsă. De asemenea, nu testează rezultatele MRTR
`input_required` , `subscriptions/listen`sau extensia Tasks. rmcp
are tipuri pentru toate acestea, dar această lecție nu le verifică.

### Note despre toolchain-ul Windows GNU

Am validat folosind `x86_64-pc-windows-gnu`, deoarece toolchain-ul MSVC necesită
Visual Studio Build Tools. Cu toolchain-ul GNU:

- Dependența `windows-link` necesită `dlltool`, care necesită un asamblor
  (`as.exe`) pe care toolchain-ul Rust GNU nu îl include. Executabilul din toolchain
  `dlltool` rulează `as` din propriul dosar, nu din `PATH`, așa că copiați un set de
  binutils `as.exe` (MinGW-w64 și fișierele DLL aferente lângă acesta) în
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. O nouă încercare
  care a plasat `as.exe` doar în `PATH` a eșuat cu `CreateProcess`.
- MinGW `dlltool` nu funcționează cu căi mai lungi de 260 de caractere. Dacă compilarea
  raportează `Can't open def file`, setați o `CARGO_TARGET_DIR`scurtă, precum
  `C:\t`. Fișierele binare vor fi apoi plasate acolo, nu în `target\debug`.

Acești pași se aplică doar toolchain-ului Windows GNU. Compilările pentru Linux, macOS și MSVC
nu au fost rulate pentru acest exemplu.

## Diferențe la migrare

Acestea sunt modificările de la un server și client rmcp 2.x din perioada 2025-11-25 la acest exemplu
din 2026-07-28. rmcp 3.0.0 a fost prima versiune care a oferit suport pentru 2026-07-28.

- **Pornirea clientului.** În rmcp 2.x, `client_config.serve(transport)` rulează
  `initialize`, apoi `notifications/initialized`. Acest client apelează
  `serve_with_lifecycle` cu
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Trimite `server/discover` și selectează prima versiune preferată pe care o
  listează serverul.
- **Negocierea.** O sesiune 2025-11-25 este negociată o singură dată. 2026-07-28 nu are
  handshake. Acest server listează doar 2026-07-28, așa că rmcp respinge un
  `initialize` vechi cu `-32022`.
- **Metadatele cererii.** În 2025-11-25, sesiunea conține versiunea și
  capabilitățile. Acum fiecare cerere conține `_meta` împreună cu versiunea protocolului,
  informațiile clientului și capabilitățile clientului. Serverul respinge o versiune
  nesuportată (`-32022`) sau câmpurile lipsă (`-32602`).
- **HTTP.** Serverele 2025-11-25 folosesc `Mcp-Session-Id`, un flux GET și
  `with_stateful_mode`. Acest server nu trimite niciun antet de sesiune. Folosește
  `with_legacy_session_mode(false)` (redenumit din `with_stateful_mode`) și
  `with_stateless_protocol_metadata_required(true)`.
- **Starea serverului.** Starea handlerului dura înainte cât o sesiune. Prin HTTP, rmcp
  creează acum un handler nou pentru fiecare cerere, așa că stocarea coșurilor se află în afara
  acestuia.
- **Rezultatele instrumentelor.** `call_tool` returnau înainte `CallToolResult`. Acum
  returnează varianta compatibilă cu MRTR `CallToolResponse`; `.into()` convertește un/o
  `CallToolResult`.
- **Politica versiunilor.** Versiunea era înainte implicită. Acum
  `supported_protocol_versions()` și `get_info().with_protocol_version(...)`
  indică 2026-07-28. Clientul folosește `Discover`, nu `Auto`, așa că un partener vechi
  este o eroare, nu o retrogradare silențioasă.

Pentru a afla cum `Discover` și `Auto` aleg un protocol, consultați
[fișa de migrare Rust](../../../20-migrate-legacy-peer/cards/rust.md). Pentru a
compara pe cont propriu modurile, rulați `lifecycle` exemplul împotriva unui partener:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Așteptați-vă la `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Modurile
sunt `initialize`, `discover`, `auto`, iar `auto-pinned`. Pentru un partener HTTP,
transmiteți `http <url>` în locul unei comenzi.

Surse:

- [Note de lansare rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  și [ghidul de migrare RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [lansarea rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  și [jurnalul modificărilor](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Jurnalul modificărilor [specificației](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [Ciclul de viață](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  și [transportul HTTP cu flux continuu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->