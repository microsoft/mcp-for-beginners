# Bezstavové jádro v Rustu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Objevování, metadata pro jednotlivá volání, explicitní handly a mezi-replikovou
autorizaci pomocí oficiálního Rust SDK (`rmcp`). Před spuštěním režimu HTTP si přečtěte
[lekci a upozornění k identitě pouze pro místní prostředí](../../README.md) před spuštěním
Tento port má stejné nástroje, chování protokolu a testy jako řešení v Pythonu,
TypeScriptu a C# řešení.

## Předpoklady a nastavení

Použijte Rust 1.100.1 (edici 2024, `rust-version = "1.100"`). Crate připíná
`rmcp = "=3.12.1"`; `Cargo.lock` je součástí repozitáře, proto vždy předejte `--locked`.
v tomto adresáři:

```powershell
cargo build --locked
```

Před spuštěním klienta proveďte sestavení: spustí sourozenecký `server` binární soubor z
téže `target` složky. Python 3.13.17 s `mcp==2.3.0` je potřeba pouze pro
sdílené testy protokolu v [Ověřte](#verify).

## Spusťte

```powershell
cargo run --locked --quiet --bin client
```

Očekávaný výstup:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Pro HTTP nechte tento server běžet. Vypíše
`{"url":"http://127.0.0.1:8017/mcp"}`; předejte `--port 0` pro dočasný port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

V jiném terminálu:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Očekávejte stejné řádky, kromě toho, že `Created on A; continued on B` (pořadí může být
obrácené). Server zastavte stisknutím Ctrl+C.

## Ověřte

Spusťte tyto příkazy z této složky po `cargo build --locked`. V systému macOS nebo Linux
použijte `target/debug/server`.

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

Očekávejte `4 passed` (jednotkové testy) a `2 passed` (`tests/wire.rs`) z Cargo, pět
úspěšných testů protokolu, jeden úspěšný test přepisu (devět kroků protokolu)a dva
uvedené nástroje. Výsledek `tools/call` obsahuje `basket_id` a
`"replica": "stdio"`.

Nasměrujte testovací skripty Pythonu na sestavený binární soubor, nikoli na `cargo run`. Každý testovací skript
čeká na každou odpověď 15 sekund a pomalá `cargo run` kompilace se započítává do
této doby čekání.

## Co rmcp zde dělá a nedělá

rmcp 3.12.1 poskytuje následující funkce, aniž by tento příklad potřeboval další kód:

- `server/discover` a metadata pro jednotlivé požadavky `_meta` ověřuje. Nepodporovaná verze
  vrací `-32022`; při chybějících metadatech vrací `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, pole s nápovědou pro cache a `Mcp-Method`/`Mcp-Name`
  ověřování hlaviček (`-32020`).
- Životní cyklus klienta, metadata pro jednotlivé požadavky, kola MRTR v
  `RunningService::call_tool`a standardní HTTP hlavičky.
- Smyčka na místním rozhraní `Host` a `Origin` ověřování; přijímány jsou pouze `localhost` a `127.0.0.1` původy
  používající HTTP.

Tento příklad implementuje:

- **Pořadí nástrojů.** `ToolRouter::list_all()` řadí nástroje podle názvu
  (`handler/server/router/tool.rs`), takže `list_tools` je napsáno ručně, aby bylo zachováno pořadí
  `create_basket` před `add_document`. Nastavuje `ttlMs: 0` a
  `cacheScope: "private"`.
- **Záměrná `1900-01-01` sonda.** Přes STDIO klient pro jeden požadavek přepisuje
  `_meta` na hodnotu `PeerRequestOptions::with_meta`. Přes HTTP
  odesílá surový POST: transport SDK přidává `Mcp-Method` pouze pro
  2026-07-28 nebo novější (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identita, repliky a brána.** Middleware axum vynucuje
  výukové tokeny a přijímá pouze místní Origins. rmcp kopíruje HTTP požadavek
  `Parts` do kontextu požadavku, odkud může handler zjistit, kdo volá.
  Dvě repliky a brána s cyklickým rozdělováním požadavků jsou implementovány v axum, nikoli v rmcp.
- **Handly.** Úložiště, náhodné 24bajtové handly, pětiminutová expirace a
  limit 100 košíků jsou v `Store`a sdílí se prostřednictvím `Arc`.

Tento příklad nezpřístupňuje zdroje, takže nekontroluje, zda `resources/read`
vrací `-32602` pro chybějící zdroj. Neověřuje ani výsledky MRTR
`input_required` , `subscriptions/listen`ani rozšíření Tasks. rmcp
má typy pro všechny tyto funkce, ale tato lekce je neověřuje.

### Poznámky k Windows GNU toolchainu

Ověřili jsme s použitím `x86_64-pc-windows-gnu`, protože toolchain MSVC vyžaduje
Visual Studio Build Tools. S GNU toolchainem:

- Závislost `windows-link` vyžaduje `dlltool`, která potřebuje assembler
  (`as.exe`) nedodávaný s GNU toolchainem Rustu. Toolchain
  `dlltool` spouští `as` z vlastní složky, nikoli z `PATH`, proto zkopírujte MinGW-w64
  binutils `as.exe` (a knihovny DLL vedle něj) do
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Opakované spuštění
  které umístilo `as.exe` pouze do `PATH` selhalo s chybou `CreateProcess`.
- MinGW `dlltool` selhává u cest delších než 260 znaků. Pokud sestavení
  ohlásí `Can't open def file`, nastavte krátké `CARGO_TARGET_DIR`, například
  `C:\t`. Binární soubory se pak uloží tam místo do `target\debug`.

Tyto kroky platí pouze pro Windows GNU toolchain. Sestavení pro Linux, macOS a MSVC
se v tomto příkladu neprováděla.

## Rozdíly při migraci

Toto jsou změny při přechodu ze serveru a klienta rmcp 2.x z období kolem 2025-11-25 na tento
příklad z 2026-07-28. rmcp 3.0.0 byla první verze s podporou 2026-07-28.

- **Spuštění klienta.** V rmcp 2.x `client_config.serve(transport)` spustí
  `initialize`a potom `notifications/initialized`. Tento klient volá
  `serve_with_lifecycle` s
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Odesílá `server/discover` a vybírá první preferovanou verzi, kterou
  server uvádí.
- **Handshake.** Relace z 2025-11-25 se vyjednává jednou. Verze 2026-07-28 handshake
  nepoužívá. Tento server uvádí pouze 2026-07-28, takže rmcp odmítne starší
  `initialize` verzi s chybou `-32022`.
- **Metadata požadavků.** V protokolu 2025-11-25 relace obsahuje verzi a
  schopnosti. Nyní každý požadavek obsahuje `_meta` s verzí protokolu,
  informacemi o klientovi a schopnostmi klienta. Server odmítá nepodporovanou
  verzi (`-32022`) nebo chybějící pole (`-32602`).
- **HTTP.** Servery 2025-11-25 používají `Mcp-Session-Id`, stream GET a
  `with_stateful_mode`. Tento server neposílá hlavičku relace. Používá
  `with_legacy_session_mode(false)` (přejmenované z `with_stateful_mode`) a
  `with_stateless_protocol_metadata_required(true)`.
- **Stav serveru.** Stav handleru dříve přetrvával po celou relaci. Při použití HTTP rmcp
  nyní vytváří nový handler pro každý požadavek, takže úložiště košíků je mimo
  něj.
- **Výsledky nástrojů.** `call_tool` dříve vracely `CallToolResult`. Nyní
  vrací výsledek podporující MRTR `CallToolResponse`; `.into()` převádí
  `CallToolResult`.
- **Zásady verzí.** Verze bývala implicitní. Nyní
  `supported_protocol_versions()` a `get_info().with_protocol_version(...)`
  označují verzi 2026-07-28. Klient používá `Discover`, nikoli `Auto`, takže starší protějšek
  znamená chybu, nikoli tiché přepnutí na starší verzi.

Jak `Discover` a `Auto` volí protokol, najdete v
[migrační kartě Rust](../../../20-migrate-legacy-peer/cards/rust.md). Chcete-li
si režimy porovnat, spusťte `lifecycle` příklad proti protějšku:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Očekávejte `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
Režimy jsou `initialize`, `discover`, `auto`a `auto-pinned`. U HTTP
protějšku předejte `http <url>` místo příkazu.

Zdroje:

- [poznámky k vydání rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  a [průvodce migrací RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [vydání rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  a jeho [seznam změn](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Seznam změn [seznam změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [životní cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  a [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->