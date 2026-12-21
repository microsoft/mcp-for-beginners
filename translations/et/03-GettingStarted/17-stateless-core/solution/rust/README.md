# Olekuta tuum Rustis

> See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi avastamist, päringupõhiseid metaandmeid, selgesõnalisi käepidemeid ja replikatevahelist
autoriseerimist ametliku Rusti SDK-ga (`rmcp`). Loe
[õppetundi ja ainult kohalikku identiteeti käsitlevat hoiatust](../../README.md) enne HTTP
režiimi käivitamist. Sellel pordil on samad tööriistad, protokollikäitumine ja testid nagu Pythoni,
TypeScripti ja C# lahendustel.

## Eeltingimused ja seadistamine

Kasuta Rusti versiooni 1.100.1 (2024. aasta väljalase, `rust-version = "1.100"`). Crate'is on fikseeritud
`rmcp = "=3.12.1"`; `Cargo.lock` on sisse kommitud, seega edasta alati `--locked`. Selles
kataloogis:

```powershell
cargo build --locked
```

Koosta enne kliendi käivitamist: see käivitab kõrvalasuva `server` binaari kaustast
samast `target` . Ka Python 3.13.17 koos `mcp==2.3.0` on vajalik ainult
ühiste protokollitestide jaoks kaustas [Kontrolli](#verify).

## Käivita

```powershell
cargo run --locked --quiet --bin client
```

Oodatav väljund:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP jaoks jäta see server tööle. See väljastab
`{"url":"http://127.0.0.1:8017/mcp"}`; anna ette `--port 0` ajutise pordi jaoks.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Teises terminalis:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Oota samu ridu, välja arvatud et `Created on A; continued on B` (järjekord võib olla
vastupidine). Peata server klahvikombinatsiooniga Ctrl+C.

## Kontrolli

Käivita need sellest kaustast pärast `cargo build --locked`. macOS-is või Linuxis
kasuta `target/debug/server`.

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

Oota `4 passed` (unit) ja `2 passed` (`tests/wire.rs`) Cargo-st, viit
edukalt läbitud protokollitesti, üht edukalt läbitud transkripti testi, (üheksat protokollisammu)ja kaht
loetletud tööriista. Tulemuses `tools/call` on `basket_id` ja
`"replica": "stdio"`.

Suuna Pythoni testiraamistikud kompileeritud binaarile, mitte failile `cargo run`. Iga testiraamistik
ootab iga vastust 15 sekundit ning külm `cargo run` kompileerimine arvestatakse
selle ooteaja sisse.

## Mida rmcp siin teeb ja mida mitte

rmcp 3.12.1 pakub selles näites ilma lisakoodita järgmist:

- `server/discover` ja päringupõhiseid `_meta` kontrolle. Toetamata versioon
  tagastab `-32022`; puuduvate metaandmete korral tagastatakse `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`vahemäluvihje väljad ja `Mcp-Method`/`Mcp-Name`
  päise valideerimine (`-32020`).
- Kliendi elutsükkel, päringupõhised metaandmed, MRTR-i voorud kaustas
  `RunningService::call_tool`ja standardsed HTTP-päised.
- Loopbacki `Host` ja `Origin` kontrolle; vastu võetakse ainult `localhost` ja `127.0.0.1` lähteid
  mis kasutavad HTTP-d.

See näide rakendab järgmist:

- **Tööriistade järjestus.** `ToolRouter::list_all()` järjestab tööriistad nime järgi
  (`handler/server/router/tool.rs`), seega `list_tools` kirjutatakse käsitsi, et hoida
  `create_basket` enne `add_document`. See määrab `ttlMs: 0` ja
  `cacheScope: "private"`.
- **Tahtlik `1900-01-01` sond.** STDIO kaudu kirjutab klient ühe päringu jaoks üle
  `_meta` väärtuseks `PeerRequestOptions::with_meta`. HTTP kaudu
  saadab see toore POST-päringu: SDK edastuskiht lisab `Mcp-Method` ainult
  2026-07-28 või uuema versiooni korral (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identiteet, replikad ja lüüs.** axum-i vahevara jõustab
  näidistokenid ja lubab ainult loopbacki lähteid. rmcp kopeerib HTTP-päringu
  `Parts` päringu konteksti, kust käsitleja loeb helistaja andmeid.
  Kaks replika ja ümarlülitusega lüüs on tehtud axum-iga, mitte rmcp-iga.
- **Käepidemed.** Salvesti, 24-baidised juhuslikud käepidemed, viieminutiline aegumine ja
  100 korvi limiit asuvad failis `Store`ja on jagatud `Arc`.

See näide ei paku ressursse, seega ei kontrolli see, et `resources/read`
tagastaks `-32602` puuduva ressursi korral. Samuti ei testi see MRTR-i
`input_required` tulemusi, `subscriptions/listen`ega Tasksi laiendust. rmcp
sisaldab nende kõigi tüüpe, kuid see õppetund neid ei kontrolli.

### Windowsi GNU tööriistaahela märkused

Valideerisime versiooniga `x86_64-pc-windows-gnu`, sest MSVC tööriistaahel vajab
Visual Studio Build Toolsit. GNU tööriistaahela puhul:

- Sõltuvus `windows-link` vajab `dlltool`, mis omakorda vajab assemblerit
  (`as.exe`) mida Rusti GNU tööriistaahelaga kaasas pole. Tööriistaahela
  `dlltool` käivitub `as` oma kaustast, mitte kaustast `PATH`, seega kopeeri MinGW-w64
  binutilid `as.exe` (ja DLL-id selle kõrvale) kausta
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Uus katse
  mis paigutas `as.exe` ainult kausta `PATH` nurjus veaga `CreateProcess`.
- MinGW `dlltool` ei tööta üle 260 märgi pikkuste radade korral. Kui koostamine
  teatab `Can't open def file`, määra lühike `CARGO_TARGET_DIR`, näiteks
  `C:\t`. Binaarfailid asuvad siis seal, mitte kaustas `target\debug`.

Need toimingud kehtivad ainult Windowsi GNU tööriistaahela kohta. Linuxi, macOS-i ega MSVC
järke selle näite jaoks ei käivitatud.

## Migratsiooni erinevused

Need on muudatused 2025-11-25 ajastu rmcp 2.x serverist ja kliendist selle
2026-07-28 näiteni. rmcp 3.0.0 oli esimene versioon, mis toetas 2026-07-28.

- **Kliendi käivitamine.** rmcp 2.x-is `client_config.serve(transport)` käivitab
  `initialize`, seejärel `notifications/initialized`. See klient kutsub
  `serve_with_lifecycle` koos
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  . See saadab `server/discover` ja valib esimese eelistatud versiooni, mille
  server loetleb.
- **Käepigistus.** 2025-11-25 seanss lepitakse kokku üks kord. 2026-07-28-l puudub
  käepigistus. See server loetleb ainult versiooni 2026-07-28, seega rmcp lükkab tagasi pärandversiooni
  `initialize` kasutades `-32022`.
- **Päringu metaandmed.** 2025-11-25 korral kannab seanss versiooni ja
  võimalusi. Nüüd kannab iga päring `_meta` koos protokolliversiooni,
  klienditeabe ja kliendi võimalustega. Server lükkab tagasi toetamata
  versiooni (`-32022`) või puuduvad väljad (`-32602`).
- **HTTP.** 2025-11-25 serverid kasutavad `Mcp-Session-Id`, GET-voogu ja
  `with_stateful_mode`. See server ei saada seansipäist. See kasutab
  `with_legacy_session_mode(false)` (ümber nimetatud `with_stateful_mode`) ja
  `with_stateless_protocol_metadata_required(true)`.
- **Serveri olek.** Käsitleja olek kestis varem seansi lõpuni. HTTP kaudu
  loob rmcp nüüd iga päringu jaoks uue käsitleja, seega korvi salvesti asub sellest väljaspool
  .
- **Tööriistade tulemused.** `call_tool` tagastasid varem `CallToolResult`. Nüüd
  tagastab MRTR-i arvestava `CallToolResponse`; `.into()` teisendab
  `CallToolResult`.
- **Versioonipoliitika.** Versioon oli varem kaudne. Nüüd
  `supported_protocol_versions()` ja `get_info().with_protocol_version(...)`
  näitavad versiooni 2026-07-28. Klient kasutab `Discover`, mitte `Auto`, seega pärandpartner
  põhjustab vea, mitte vaikse versioonile ülemineku.

Selle kohta, kuidas `Discover` ja `Auto` protokolli valivad, vaata
[Rusti migratsioonikaarti](../../../20-migrate-legacy-peer/cards/rust.md). Et
režiime ise võrrelda, käivita `lifecycle` näide partneri vastu:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Oota `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
režiimid on `initialize`, `discover`, `auto`, ja `auto-pinned`. HTTP
partneri puhul anna ette `http <url>` käsu asemel.

Allikad:

- [rmcp-v3.0.0 väljalaskemärkmed](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ja [RMCP 3.0 migratsioonijuhend](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 väljalase](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ja selle [muudatuste logi](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Spetsifikatsiooni [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [elutsükkel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ja [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->