# Jedro brez stanja v Rustu

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite se odkrivanja, metapodatkov za posamezne klice, eksplicitnih ročajev in navzkrižnoreplikacijske
avtorizacije z uradnim SDK-jem za Rust (`rmcp`). Preberite
[lekcijo in opozorilo o identiteti samo za lokalno uporabo](../../README.md) pred zagonom HTTP
načina. Ta različica ima enaka orodja, vedenje protokola in teste kot različice za Python,
TypeScript in C# rešitve.

## Predpogoji in namestitev

Uporabite Rust 1.100.1 (izdajo 2024, `rust-version = "1.100"`). Paket zaklene
`rmcp = "=3.12.1"`; `Cargo.lock` je shranjen v repozitoriju, zato vedno podajte `--locked`. V
tem imeniku:

```powershell
cargo build --locked
```

Pred zagonom odjemalca izvedite gradnjo: zažene sorodno `server` izvršno datoteko iz
iste `target` Potreben je Python 3.13.17 z `mcp==2.3.0` samo za
skupne teste protokola v [Preverjanje](#verify).

## Zaženite

```powershell
cargo run --locked --quiet --bin client
```

Pričakovani izpis:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Pri HTTP pustite ta strežnik zagnan. Izpiše
`{"url":"http://127.0.0.1:8017/mcp"}`; podajte `--port 0` za začasna vrata.

```powershell
cargo run --locked --quiet --bin server -- --http
```

V drugem terminalu:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Pričakujte iste vrstice, le da je `Created on A; continued on B` (vrstni red lahko
obrnjen). Strežnik ustavite s Ctrl+C.

## Preverjanje

Zaženite jih v tej mapi po `cargo build --locked`. V sistemu macOS ali Linux
uporabite `target/debug/server`.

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

Pričakujte `4 passed` (enotske teste) in `2 passed` (`tests/wire.rs`) iz Cargo, pet
uspešnih testov protokola in en uspešen test prepisa (korakov protokola)ter dve
navedeni orodji. Rezultat `tools/call` vsebuje `basket_id` in
`"replica": "stdio"`.

Usmerite testne skripte za Python na zgrajeno izvršno datoteko, ne na `cargo run`. Vsak testni skript
čaka 15 sekund na vsak odgovor, hladna `cargo run` kompilacija pa se šteje v
ta čas.

## Kaj rmcp tukaj počne in česa ne

rmcp 3.12.1 v tem vzorcu zagotavlja naslednje, brez dodatne kode:

- `server/discover` in preverjanja za vsako zahtevo. `_meta` Nepodprta različica
  vrne `-32022`; manjkajoči metapodatki vrnejo `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, polja namigov za predpomnilnik in `Mcp-Method`/`Mcp-Name`
  preverjanje glav (`-32020`).
- Življenjski cikel odjemalca, metapodatke za posamezno zahtevo, kroge MRTR v
  `RunningService::call_tool`in standardne glave HTTP.
- Povratna zanka `Host` in `Origin` preverjanja; sprejemata se samo `localhost` in `127.0.0.1` izvori
  z uporabo HTTP.

Ta vzorec implementira:

- **Vrstni red orodij.** `ToolRouter::list_all()` razvrsti orodja po imenu
  (`handler/server/router/tool.rs`), zato je `list_tools` ročno zapisano, da se ohrani
  `create_basket` pred `add_document`. Nastavi `ttlMs: 0` in
  `cacheScope: "private"`.
- **Namerni `1900-01-01` preizkus.** Pri STDIO odjemalec za eno zahtevo prepiše
  `_meta` z `PeerRequestOptions::with_meta`. Pri HTTP
  pošlje surovo zahtevo POST: prenos SDK-ja doda `Mcp-Method` samo za
  2026-07-28 ali novejšo različico (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identiteta, replike in prehod.** Vmesna programska oprema axum uveljavlja
  učne žetone in sprejema samo izvore povratne zanke. rmcp kopira zahtevo HTTP
  `Parts` v kontekst zahteve, iz katerega obravnavalnik prebere klicatelja.
  Dve repliki in prehod z izmeničnim usmerjanjem sta implementirana z axum, ne z rmcp.
- **Ročaji.** Shramba, 24-bajtni naključni ročaji, petminutni rok veljavnosti in
  omejitev 100 košaric so v `Store`, v skupni rabi prek `Arc`.

Ta vzorec ne izpostavlja virov, zato ne preverja, ali `resources/read`
vrne `-32602` za manjkajoči vir. Prav tako ne preizkuša rezultatov MRTR
`input_required` , `subscriptions/listen`ali razširitve Tasks. rmcp
ima tipe za vse to, vendar jih ta lekcija ne preverja.

### Opombe o orodni verigi Windows GNU

Preverili smo z `x86_64-pc-windows-gnu`, ker orodna veriga MSVC zahteva
Visual Studio Build Tools. Z orodno verigo GNU:

- Odvisnost `windows-link` zahteva `dlltool`, za kar je potreben zbirnik
  (`as.exe`) ki ga orodna veriga Rust GNU ne vključuje. Orodje
  `dlltool` se zažene `as` iz lastne mape, ne iz `PATH`, zato kopirajte MinGW-w64
  orodja binutils `as.exe` (in DLL-je poleg njega) v
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Ponovni zagon
  ki je namestil `as.exe` samo v `PATH` ni uspel z `CreateProcess`.
- MinGW `dlltool` odpove pri poteh, daljših od 260 znakov. Če gradnja
  sporoči `Can't open def file`, nastavite kratko `CARGO_TARGET_DIR`, na primer
  `C:\t`. Binarne datoteke bodo nato shranjene tam namesto v `target\debug`.

Ti koraki veljajo samo za orodno verigo Windows GNU. Gradnje za Linux, macOS in MSVC
za ta vzorec niso bile izvedene.

## Razlike pri migraciji

To so spremembe strežnika in odjemalca rmcp 2.x iz obdobja 2025-11-25 v tem
vzorcu za 2026-07-28. rmcp 3.0.0 je bila prva izdaja s podporo za 2026-07-28.

- **Zagon odjemalca.** V rmcp 2.x `client_config.serve(transport)` se zažene
  `initialize`, nato `notifications/initialized`. Ta odjemalec pokliče
  `serve_with_lifecycle` z
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Pošlje `server/discover` in izbere prvo prednostno različico, ki jo
  navede strežnik.
- **Rokovanje.** Seja 2025-11-25 se dogovori enkrat. Različica 2026-07-28 nima
  rokovanja. Ta strežnik navaja samo 2026-07-28, zato rmcp zavrne zastarelo
  `initialize` različico z `-32022`.
- **Metapodatki zahteve.** V različici 2025-11-25 seja prenaša različico in
  zmožnosti. Zdaj vsaka zahteva vsebuje `_meta` različico protokola,
  informacije o odjemalcu in zmožnosti odjemalca. Strežnik zavrne nepodprto
  različico (`-32022`) ali manjkajoča polja (`-32602`).
- **HTTP.** Strežniki 2025-11-25 uporabljajo `Mcp-Session-Id`, tok GET in
  `with_stateful_mode`. Ta strežnik ne pošilja glave seje. Uporablja
  `with_legacy_session_mode(false)` (preimenovano iz `with_stateful_mode`) in
  `with_stateless_protocol_metadata_required(true)`.
- **Stanje strežnika.** Stanje obravnavalnika je prej trajalo eno sejo. Pri HTTP rmcp
  zdaj za vsako zahtevo ustvari nov obravnavalnik, zato je shramba košaric zunaj
  njega.
- **Rezultati orodij.** `call_tool` je prej vračal `CallToolResult`. Zdaj
  vrne rezultat, ki upošteva MRTR `CallToolResponse`; `.into()` pretvori
  `CallToolResult`.
- **Pravilnik o različicah.** Različica je bila prej implicitna. Zdaj
  `supported_protocol_versions()` in `get_info().with_protocol_version(...)`
  določata različico 2026-07-28. Odjemalec uporablja `Discover`, ne `Auto`, zato je zastareli vrstnik
  napaka, ne pa tiha vrnitev na starejšo različico.

Kako `Discover` in `Auto` izbirata protokol, preberite na
[kartici za migracijo v Rustu](../../../20-migrate-legacy-peer/cards/rust.md). Če želite
sami primerjati načine, zaženite `lifecycle` primer proti vrstniku:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Pričakujte `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
načini so `initialize`, `discover`, `auto`in `auto-pinned`. Za vrstnika HTTP
podajte `http <url>` namesto ukaza.

Viri:

- [opombe ob izdaji rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  in [vodnik za migracijo RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [izdaja rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  in njen [dnevnik sprememb](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Dnevnik sprememb specifikacije [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [življenjski cikel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  in [prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->