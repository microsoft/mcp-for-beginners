# Bezstavové jadro v Rust

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa zisťovanie, metadáta pre jednotlivé volania, explicitné handly a autorizáciu naprieč replikami
pomocou oficiálneho Rust SDK (`rmcp`). Prečítajte si
[lekciu a upozornenie týkajúce sa identity iba v lokálnom prostredí](../../README.md) pred spustením režimu HTTP
Tento port má rovnaké nástroje, správanie na úrovni protokolu a testy ako implementácie v jazykoch Python,
TypeScript a C# a ich riešenia.

## Predpoklady a nastavenie

Použite Rust 1.100.1 (edíciu 2024, `rust-version = "1.100"`). Crate uzamyká závislosti pomocou
`rmcp = "=3.12.1"`; `Cargo.lock` je commitnutý, preto vždy použite `--locked`. V
tomto adresári:

```powershell
cargo build --locked
```

Pred spustením klienta zostavte projekt: spúšťa sprievodný `server` binárny súbor z
rovnakého `target` priečinka. Python 3.13.17 s `mcp==2.3.0` je potrebný iba pre
zdieľané testy protokolu v [Overenie](#verify).

## Spustite

```powershell
cargo run --locked --quiet --bin client
```

Očakávaný výstup:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Pri použití HTTP nechajte tento server spustený. Vypíše
`{"url":"http://127.0.0.1:8017/mcp"}`; zadajte `--port 0` pre pridelenie dočasného portu.

```powershell
cargo run --locked --quiet --bin server -- --http
```

V ďalšom termináli:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Očakávajte rovnaké riadky, okrem toho, že `Created on A; continued on B` (poradie môže byť
obrátené). Server zastavte pomocou Ctrl+C.

## Overenie

Spustite ich z tohto priečinka po `cargo build --locked`. V systémoch macOS alebo Linux
použite `target/debug/server`.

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

Očakávajte `4 passed` (jednotkové testy) a `2 passed` (`tests/wire.rs`) z Cargo, päť
úspešných testov protokolu, jeden úspešný test výpisu komunikácie (deväť krokov protokolu)a dva
uvedené nástroje. Výsledok `tools/call` obsahuje `basket_id` a
`"replica": "stdio"`.

Nastavte testovacie skripty Pythonu tak, aby používali zostavený binárny súbor, nie `cargo run`. Každý testovací skript
čaká na každú odpoveď 15 sekúnd a čistá `cargo run` kompilácia sa započítava do
tohto času.

## Čo rmcp v tomto prípade robí a čo nie

rmcp 3.12.1 poskytuje bez dodatočného kódu v tejto ukážke:

- `server/discover` a kontroly `_meta` pre každú požiadavku. Nepodporovaná verzia
  vráti `-32022`; pri chýbajúcich metadátach vráti `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, polia s nápovedami pre cache a `Mcp-Method`/`Mcp-Name`
  overovanie hlavičiek (`-32020`).
- Životný cyklus klienta, metadáta pre jednotlivé požiadavky, kolá MRTR v
  `RunningService::call_tool`a štandardné hlavičky HTTP.
- Kontroly `Host` loopback adries a `Origin` ; akceptujú sa iba `localhost` pôvody `127.0.0.1` a
  používajúce HTTP.

Táto ukážka implementuje:

- **Poradie nástrojov.** `ToolRouter::list_all()` zoraďuje nástroje podľa názvu
  (`handler/server/router/tool.rs`), preto je `list_tools` napísané ručne, aby sa zachovalo poradie
  `create_basket` pred `add_document`. Nastavuje `ttlMs: 0` a
  `cacheScope: "private"`.
- **Zámerný `1900-01-01` test.** Pri použití STDIO klient prepíše
  `_meta` pre jednu požiadavku hodnotou `PeerRequestOptions::with_meta`. Pri použití HTTP
  odošle surovú požiadavku POST: prenosová vrstva SDK pridá `Mcp-Method` iba pre
  2026-07-28 alebo novšie verzie (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identita, repliky a brána.** Middleware axum vynucuje
  výučbové tokeny a akceptuje iba loopback Origins. rmcp skopíruje požiadavku HTTP
  `Parts` do kontextu požiadavky, odkiaľ ju obslužná rutina načíta.
  Dve repliky a brána s cyklickým prideľovaním požiadaviek sú implementované pomocou axum, nie rmcp.
- **Handly.** Úložisko, náhodné 24-bajtové handly, päťminútové vypršanie platnosti a
  limit 100 košíkov sa nachádzajú v `Store`, zdieľanom prostredníctvom `Arc`.

Táto ukážka nesprístupňuje zdroje, preto nekontroluje, či `resources/read`
vráti `-32602` pri chýbajúcom zdroji. Netestuje ani výsledky MRTR
`input_required` , `subscriptions/listen`ani rozšírenie Tasks. rmcp
má typy pre všetky tieto prvky, táto lekcia ich však neoveruje.

### Poznámky k nástrojovému reťazcu Windows GNU

Overovali sme pomocou `x86_64-pc-windows-gnu`, pretože nástrojový reťazec MSVC vyžaduje
Visual Studio Build Tools. Pri nástrojovom reťazci GNU:

- Závislosť `windows-link` vyžaduje `dlltool`, ktorá potrebuje assembler
  (`as.exe`) ktorý sa nedodáva s nástrojovým reťazcom Rust GNU. Jeho
  `dlltool` sa spúšťa `as` z vlastného priečinka, nie z `PATH`, preto skopírujte binárne súbory MinGW-w64
  binutils `as.exe` (a knižnice DLL do jeho priečinka) . Opakované spustenie
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`ktoré
  umiestnilo `as.exe` iba do `PATH` skončilo chybou `CreateProcess`.
- MinGW `dlltool` zlyhá pri cestách dlhších ako 260 znakov. Ak zostavenie
  hlási `Can't open def file`, nastavte krátky `CARGO_TARGET_DIR`napríklad
  `C:\t`. Binárne súbory sa potom namiesto `target\debug`.

Tieto kroky platia iba pre nástrojový reťazec Windows GNU. Zostavenia pre Linux, macOS a MSVC
sa pre túto ukážku nespúšťali.

## Rozdiely pri migrácii

Toto sú zmeny pri prechode zo servera a klienta rmcp 2.x z obdobia 2025-11-25 na túto
ukážku z 2026-07-28. rmcp 3.0.0 bola prvá verzia s podporou 2026-07-28.

- **Spustenie klienta.** V rmcp 2.x `client_config.serve(transport)` spúšťa
  `initialize`, potom `notifications/initialized`. Tento klient volá
  `serve_with_lifecycle` s
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Odošle `server/discover` a vyberie prvú preferovanú verziu, ktorú
  server uvádza.
- **Handshake.** Relácia z 2025-11-25 sa dohodne raz. Verzia 2026-07-28 nemá
  handshake. Tento server uvádza iba 2026-07-28, preto rmcp odmietne staršiu
  `initialize` s `-32022`.
- **Metadáta požiadavky.** Vo verzii 2025-11-25 relácia obsahuje verziu a
  možnosti. Teraz každá požiadavka obsahuje `_meta` s verziou protokolu,
  informáciami o klientovi a jeho možnosťami. Server odmietne nepodporovanú
  verziu (`-32022`) alebo chýbajúce polia (`-32602`).
- **HTTP.** Servery z 2025-11-25 používajú `Mcp-Session-Id`, prúd GET a
  `with_stateful_mode`. Tento server neposiela hlavičku relácie. Používa
  `with_legacy_session_mode(false)` (premenované z `with_stateful_mode`) a
  `with_stateless_protocol_metadata_required(true)`.
- **Stav servera.** Stav obslužnej rutiny predtým pretrvával počas celej relácie. Pri HTTP rmcp
  teraz vytvára novú obslužnú rutinu pre každú požiadavku, preto sa úložisko košíkov nachádza mimo
  nej.
- **Výsledky nástrojov.** `call_tool` predtým vracali `CallToolResult`. Teraz
  vracia výsledok zohľadňujúci MRTR `CallToolResponse`; `.into()` prevádza
  `CallToolResult`.
- **Zásady verzií.** Verzia sa predtým určovala implicitne. Teraz
  `supported_protocol_versions()` a `get_info().with_protocol_version(...)`
  uvádzajú 2026-07-28. Klient používa `Discover`, nie `Auto`, takže staršia strana komunikácie
  znamená chybu, nie tichý prechod na nižšiu verziu.

Informácie o tom, ako `Discover` a `Auto` vyberajú protokol, nájdete v
[migračnej karte pre Rust](../../../20-migrate-legacy-peer/cards/rust.md). Ak chcete
porovnať režimy sami, spustite `lifecycle` príklad voči druhej strane komunikácie:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Očakávajte `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Režimy
sú `initialize`, `discover`, `auto`, a `auto-pinned`. Ak ide o druhú stranu HTTP
zadajte `http <url>` namiesto príkazu.

Zdroje:

- [poznámky k vydaniu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  a [migračná príručka RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [vydanie rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  a jeho [záznam zmien](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Záznam zmien špecifikácie [záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [životný cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  a [prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->