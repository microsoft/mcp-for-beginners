# Jezgra bez stanja u Rustu

> Ova lekcija prati [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite otkrivanje, metapodatke po pozivu, eksplicitne ručke i replikacijsku
autorizaciju uz službeni Rust SDK (`rmcp`). Pročitajte
[lekciju i upozorenje o identitetu dostupnom samo lokalno](../../README.md) prije pokretanja HTTP
načina rada. Ova inačica ima iste alate, ponašanje protokola i testove kao Python,
TypeScript i C# rješenja.

## Preduvjeti i postavljanje

Koristite Rust 1.100.1 (izdanje 2024. `rust-version = "1.100"`). Paket zaključava
`rmcp = "=3.12.1"`; `Cargo.lock` je predana u repozitorij, stoga uvijek proslijedite `--locked`. U
ovom direktoriju:

```powershell
cargo build --locked
```

Izgradite program prije pokretanja klijenta: pokreće susjedni `server` izvršni program iz
iste `target` mape. Python 3.13.17 s `mcp==2.3.0` potreban je samo za
zajedničke testove protokola u [Provjeri](#verify).

## Pokreni

```powershell
cargo run --locked --quiet --bin client
```

Očekivani izlaz:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Za HTTP ostavite ovaj poslužitelj pokrenut. Ispisat će
`{"url":"http://127.0.0.1:8017/mcp"}`; proslijedite `--port 0` za prolazni port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

U drugom terminalu:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Očekujte iste retke, osim što redoslijed može biti `Created on A; continued on B` (obrnut
obrnuti). Zaustavite poslužitelj pomoću Ctrl+C.

## Provjeri

Pokrenite ove naredbe iz ove mape nakon `cargo build --locked`. Na macOS-u ili Linuxu
upotrijebite `target/debug/server`.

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

Očekujte `4 passed` (jedinične testove) i `2 passed` (`tests/wire.rs`) iz Cargoa, pet
uspješnih testova protokola, jedan uspješan test transkripta (devet koraka protokola)i dva
navedena alata. Rezultat `tools/call` sadrži `basket_id` i
`"replica": "stdio"`.

Usmjerite Pythonove testne skripte na izgrađeni izvršni program, a ne na `cargo run`. Svaka testna skripta
čeka 15 sekundi na svaki odgovor, a hladna `cargo run` kompilacija uračunava se u
to vrijeme čekanja.

## Što rmcp ovdje radi, a što ne

rmcp 3.12.1 pruža sljedeće, bez dodatnog koda u ovom primjeru:

- `server/discover` i provjere po zahtjevu `_meta` . Nepodržana verzija
  vraća `-32022`, a nedostajući metapodaci vraćaju `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, polja s naznakama predmemoriranja i `Mcp-Method`/`Mcp-Name`
  provjeru zaglavlja (`-32020`).
- životni ciklus klijenta, metapodatke po zahtjevu, MRTR krugove u
  `RunningService::call_tool`, i standardna HTTP zaglavlja.
- Loopback `Host` i `Origin` provjere; prihvaćaju se samo `localhost` i `127.0.0.1` ishodišta
  koja koriste HTTP.

Ovaj primjer implementira:

- **Redoslijed alata.** `ToolRouter::list_all()` razvrstava alate po nazivu
  (`handler/server/router/tool.rs`), pa je `list_tools` ručno napisan kako bi se zadržao redoslijed
  `create_basket` prije `add_document`. Postavlja `ttlMs: 0` i
  `cacheScope: "private"`.
- **Namjerni `1900-01-01` probni poziv.** Preko STDIO-a klijent za jedan zahtjev nadjačava
  `_meta` s vrijednošću `PeerRequestOptions::with_meta`. Preko HTTP-a
  šalje sirovi POST: SDK-ov transport dodaje `Mcp-Method` samo za
  2026-07-28 ili noviju verziju (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitet, replike i pristupnik.** Axumov međuprogramski sloj provodi pravila za
  nastavne tokene i prihvaća samo loopback ishodišta. rmcp kopira HTTP zahtjev
  `Parts` u kontekst zahtjeva, iz kojeg rukovatelj čita pozivatelja.
  Dvije replike i pristupnik s kružnim raspoređivanjem izrađeni su axumom, a ne rmcp-om.
- **Ručke.** Pohrana, nasumične ručke od 24 bajta, istek nakon pet minuta i
  ograničenje od 100 košarica nalaze se u `Store`, a dijele se putem `Arc`.

Ovaj primjer ne izlaže resurse pa ne provjerava da `resources/read`
vraća `-32602` za resurs koji nedostaje. Također ne ispituje rezultate MRTR-a,
`input_required` rezultate, `subscriptions/listen`, ni proširenje Tasks. rmcp
ima tipove za sve to, ali ova lekcija ih ne provjerava.

### Napomene o Windows GNU alatnom lancu

Provjeru smo obavili pomoću `x86_64-pc-windows-gnu`, jer MSVC alatni lanac zahtijeva
Visual Studio Build Tools. S GNU alatnim lancem:

- Ovisnost `windows-link` zahtijeva `dlltool`, kojem je potreban asembler
  (`as.exe`) koji Rustov GNU alatni lanac ne isporučuje. Alatni lanac
  `dlltool` pokreće se `as` iz vlastite mape, a ne iz `PATH`, stoga kopirajte MinGW-w64
  binutils `as.exe` (i DLL-ove pokraj njega) u
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Ponovni pokušaj
  pri kojem je `as.exe` bio samo u `PATH` nije uspio s `CreateProcess`.
- MinGW-om `dlltool` ne uspijeva na putanjama duljima od 260 znakova. Ako izgradnja
  prijavi `Can't open def file`, postavite kratku `CARGO_TARGET_DIR`putanju, kao što je
  `C:\t`. Izvršne datoteke tada će biti smještene ondje umjesto u `target\debug`.

Ovi se koraci odnose samo na Windows GNU alatni lanac. Izgradnje za Linux, macOS i MSVC
nisu pokrenute za ovaj primjer.

## Razlike pri migraciji

Ovo su promjene pri prijelazu s poslužitelja i klijenta rmcp 2.x iz razdoblja 2025-11-25 na ovaj
primjer za 2026-07-28. rmcp 3.0.0 bilo je prvo izdanje s podrškom za 2026-07-28.

- **Pokretanje klijenta.** U rmcp-u 2.x, `client_config.serve(transport)` pokreće
  `initialize`, a zatim `notifications/initialized`. Ovaj klijent poziva
  `serve_with_lifecycle` s
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Šalje `server/discover` i odabire prvu preferiranu verziju koju
  poslužitelj navede.
- **Rukovanje uspostavom veze.** Sesija 2025-11-25 dogovara se jednom. Verzija 2026-07-28 nema
  rukovanje uspostavom veze. Ovaj poslužitelj navodi samo 2026-07-28, stoga rmcp odbacuje naslijeđeni
  `initialize` s `-32022`.
- **Metapodaci zahtjeva.** U verziji 2025-11-25 sesija sadrži verziju i
  mogućnosti. Sada svaki zahtjev sadrži `_meta` s verzijom protokola,
  informacijama o klijentu i mogućnostima klijenta. Poslužitelj odbacuje nepodržanu
  verziju (`-32022`) ili nedostajuća polja (`-32602`).
- **HTTP.** Poslužitelji za 2025-11-25 koriste `Mcp-Session-Id`, tok GET i
  `with_stateful_mode`. Ovaj poslužitelj ne šalje zaglavlje sesije. Koristi
  `with_legacy_session_mode(false)` (preimenovan iz `with_stateful_mode`) i
  `with_stateless_protocol_metadata_required(true)`.
- **Stanje poslužitelja.** Stanje rukovatelja prije je trajalo koliko i sesija. Preko HTTP-a rmcp
  sada stvara novi rukovatelj za svaki zahtjev, pa se pohrana košarica nalazi izvan
  njega.
- **Rezultati alata.** `call_tool` prije su vraćali `CallToolResult`. Sada
  vraća rezultat prilagođen MRTR-u `CallToolResponse`; `.into()` pretvara
  `CallToolResult`.
- **Pravila verzija.** Verzija je prije bila implicitna. Sada
  `supported_protocol_versions()` i `get_info().with_protocol_version(...)`
  označavaju verziju 2026-07-28. Klijent koristi `Discover`, a ne `Auto`, pa je naslijeđeni ravnopravni čvor
  pogreška, a ne tiho vraćanje na stariju verziju.

Informacije o tome kako `Discover` i `Auto` odabiru protokol potražite na kartici za migraciju
[za Rust](../../../20-migrate-legacy-peer/cards/rust.md). Da biste
sami usporedili načine rada, pokrenite `lifecycle` primjer s ravnopravnim čvorom:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Očekujte `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Načini rada
su `initialize`, `discover`, `auto`, a `auto-pinned`su
Za HTTP `http <url>` ravnopravni čvor proslijedite

Izvori:

- [napomene uz izdanje rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  i [vodič za migraciju na RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [izdanje rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  i njegov [zapis promjena](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Zapis promjena [zapis promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [životni ciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  i [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->