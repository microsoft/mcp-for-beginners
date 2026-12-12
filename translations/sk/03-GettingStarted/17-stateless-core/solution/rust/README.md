# Bezstavové jadro v Rust

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa discovery, metadáta pre jednotlivé volania, explicitné handles a autorizáciu naprieč replikami
pomocou oficiálneho SDK pre Rust (`rmcp`). Pred spustením v režime HTTP si prečítajte
[lekciu a upozornenie, že identita je dostupná iba lokálne](../../README.md) pred spustením režimu HTTP
. Tento port má rovnaké nástroje, správanie na úrovni protokolu a testy ako porty v jazykoch Python, TypeScript a C
TypeScript a C# riešenia.

## Predpoklady a nastavenie

Použite Rust 1.100.1 (vydanie 2024, `rust-version = "1.100"`). Crate uzamyká verzie závislostí
`rmcp = "=3.12.1"`; `Cargo.lock` je commitnutý, preto vždy zadajte `--locked`. V
tomto adresári:

```powershell
cargo build --locked
```

Pred spustením klienta vykonajte zostavenie: spustí sa pritom súrodenecký `server` binárny súbor z
rovnakého `target` Python 3.13.17 s `mcp==2.3.0` je potrebný iba pre
zdieľané testy protokolu v [Overenie](#verify).

## Spustenie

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
`{"url":"http://127.0.0.1:8017/mcp"}`; zadajte `--port 0` pre dočasný port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

V inom termináli:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Očakávajte rovnaké riadky, ibaže `Created on A; continued on B` (poradie môže byť
opačné). Server zastavíte stlačením Ctrl+C.

## Overenie

Spustite tieto príkazy z tohto priečinka po `cargo build --locked`. V systéme macOS alebo Linux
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

Očakávajte `4 passed` (jednotkové testy) a `2 passed` (`tests/wire.rs`) z Cargo, päť úspešných testov protokolu, jeden úspešný test prepisu
úspešných testov protokolu, jeden úspešný test prepisu (deväť krokov na úrovni protokolu)a dva
uvedené nástroje. Výsledok `tools/call` výsledok obsahuje `basket_id` a
`"replica": "stdio"`.

Nasmerujte testovacie skripty Pythonu na zostavený binárny súbor, nie na `cargo run`. Každý testovací skript
čaká na každú odpoveď 15 sekúnd a studené `cargo run` zostavenie sa započítava do
tohto času čakania.

## Čo rmcp v tomto prípade robí a čo nie

rmcp 3.12.1 poskytuje bez dodatočného kódu v tejto ukážke:

- `server/discover` a kontroly pre každú požiadavku `_meta` Kontrola nepodporovanej verzie
  vracia `-32022`; pri chýbajúcich metadátach sa vracia `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`polia s cache hintmi a `Mcp-Method`/`Mcp-Name`
  overovanie hlavičiek (`-32020`).
- Životný cyklus klienta, metadáta pre každú požiadavku, kolá MRTR v
  `RunningService::call_tool`a štandardné hlavičky HTTP.
- Kontroly `Host` loopback adries `Origin` ; akceptujú sa iba `localhost` a `127.0.0.1` origins
  používajúce HTTP.

Táto ukážka implementuje:

- **Poradie nástrojov.** `ToolRouter::list_all()` zoraďuje nástroje podľa názvu
  (`handler/server/router/tool.rs`), preto sa `list_tools` zapisuje ručne, aby sa zachovalo poradie
  `create_basket` pred `add_document`. Nastavuje `ttlMs: 0` a
  `cacheScope: "private"`.
- **Zámerná `1900-01-01` sonda.** Pri použití STDIO klient prepíše
  `_meta` pre jednu požiadavku hodnotou `PeerRequestOptions::with_meta`. Pri použití HTTP
  odošle surovú požiadavku POST: transportná vrstva SDK pridáva `Mcp-Method` iba pre
  2026-07-28 alebo novšiu verziu (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identita, repliky a brána.** Middleware axum vynucuje
  výukové tokeny a akceptuje iba loopback Origins. rmcp skopíruje požiadavku HTTP
  `Parts` do kontextu požiadavky, z ktorého obslužná rutina načíta volajúceho.
  Dve repliky a brána s round-robin smerovaním používajú axum, nie rmcp.
- **Handles.** Úložisko, náhodné handles s dĺžkou 24 bajtov, päťminútová expirácia a
  limit 100 košíkov sa nachádzajú v `Store`a zdieľajú sa prostredníctvom `Arc`.

Táto ukážka nesprístupňuje zdroje, preto nekontroluje, či `resources/read`
vracia `-32602` pri chýbajúcom zdroji. Netestuje ani výsledky
`input_required` MRTR, `subscriptions/listen`ani rozšírenie Tasks. rmcp
má typy pre všetky z nich, ale táto lekcia ich neoveruje.

### Poznámky k reťazcu nástrojov Windows GNU

Overenie sme vykonali pomocou `x86_64-pc-windows-gnu`, pretože reťazec nástrojov MSVC vyžaduje
Visual Studio Build Tools. Pri použití reťazca nástrojov GNU:

- Závislosť `windows-link` vyžaduje `dlltool`, ktorý potrebuje assembler
  (`as.exe`) ktorý sa nedodáva s reťazcom nástrojov Rust GNU. Spustiteľný súbor reťazca nástrojov
  `dlltool` spúšťa `as` z vlastného priečinka, nie z `PATH`, preto skopírujte MinGW-w64
  binutils `as.exe` (a knižnice DLL vedľa neho) do
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Opätovné spustenie
  pri ktorom sa umiestnilo `as.exe` iba do `PATH` zlyhalo s chybou `CreateProcess`.
- MinGW `dlltool` zlyháva pri cestách dlhších než 260 znakov. Ak zostavenie
  hlási `Can't open def file`, nastavte krátky `CARGO_TARGET_DIR`, napríklad
  `C:\t`. Binárne súbory sa potom namiesto toho nachádzajú tam `target\debug`.

Tieto kroky sa týkajú iba reťazca nástrojov Windows GNU. Zostavenia pre Linux, macOS a MSVC
sa pre túto ukážku nespúšťali.

## Rozdiely pri migrácii

Toto sú zmeny pri prechode zo servera a klienta rmcp 2.x z obdobia okolo 2025-11-25 na túto
ukážku z 2026-07-28. rmcp 3.0.0 bolo prvé vydanie s podporou 2026-07-28.

- **Spustenie klienta.** V rmcp 2.x `client_config.serve(transport)` spustí
  `initialize`, a potom `notifications/initialized`. Tento klient zavolá
  `serve_with_lifecycle` pomocou
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Odošle `server/discover` a vyberie prvú uprednostňovanú verziu, ktorú
  server uvádza.
- **Handshake.** Relácia 2025-11-25 sa dohodne raz. Verzia 2026-07-28 nemá
  handshake. Tento server uvádza iba 2026-07-28, preto rmcp odmieta staršiu
  `initialize` verziu s `-32022`.
- **Metadáta požiadavky.** Pri verzii 2025-11-25 relácia prenáša verziu a
  možnosti. Teraz každá požiadavka obsahuje `_meta` spolu s verziou protokolu,
  informáciami o klientovi a jeho možnosťami. Server odmieta nepodporovanú
  verziu (`-32022`) alebo chýbajúce polia (`-32602`).
- **HTTP.** Servery 2025-11-25 používajú `Mcp-Session-Id`, stream GET a
  `with_stateful_mode`. Tento server neposiela hlavičku relácie. Používa
  `with_legacy_session_mode(false)` (premenované z `with_stateful_mode`) a
  `with_stateless_protocol_metadata_required(true)`.
- **Stav servera.** Stav obslužnej rutiny platil počas celej relácie. Pri HTTP teraz rmcp
  vytvára novú obslužnú rutinu pre každú požiadavku, takže úložisko košíkov sa nachádza mimo
  nej.
- **Výsledky nástrojov.** `call_tool` kedysi vracali `CallToolResult`. Teraz
  vracajú výsledky s podporou MRTR `CallToolResponse`; `.into()` konvertuje objekt
  `CallToolResult`.
- **Politika verzií.** Verzia bývala implicitná. Teraz
  `supported_protocol_versions()` a `get_info().with_protocol_version(...)`
  označujú verziu 2026-07-28. Klient používa `Discover`, nie `Auto`, takže komunikácia so starším partnerom
  je chybou, nie tichým prechodom na nižšiu verziu.

Informácie o tom, ako `Discover` a `Auto` vyberajú protokol, nájdete v
[karte migrácie pre Rust](../../../20-migrate-legacy-peer/cards/rust.md). Ak chcete
sami porovnať režimy, spustite `lifecycle` príklad voči partnerovi:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Očakávajte `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Režimy
sú `initialize`, `discover`, `auto`, a `auto-pinned`. Pre partnera HTTP
zadajte `http <url>` namiesto príkazu.

Zdroje:

- [poznámky k vydaniu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  a [príručka migrácie RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [vydanie rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  a jeho [zoznam zmien](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Zoznam zmien špecifikácie [zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [životný cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  a [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->