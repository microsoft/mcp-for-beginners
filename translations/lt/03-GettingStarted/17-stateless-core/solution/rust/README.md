# Būsenos neturinti pagrindinė dalis Rust kalba

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite apie aptikimą, kiekvieno iškvietimo metaduomenis, aiškius identifikatorius ir tarp replikų
autorizavimą naudojant oficialų Rust SDK (`rmcp`). Prieš paleisdami HTTP
[pamoką ir įspėjimą apie tik vietinę tapatybę](../../README.md) režimu, perskaitykite
Šis perkėlimas turi tuos pačius įrankius, perdavimo elgseną ir testus kaip Python,
TypeScript ir C# sprendimai.

## Būtinos sąlygos ir paruošimas

Naudokite Rust 1.100.1 (2024 m. leidimą, `rust-version = "1.100"`). Crate versija užfiksuota
`rmcp = "=3.12.1"`; `Cargo.lock` yra įtrauktas į versijų valdymą, todėl visada nurodykite `--locked`. Šiame
kataloge:

```powershell
cargo build --locked
```

Prieš paleisdami klientą, sukompiliuokite: jis paleidžia gretimą `server` dvejetainį failą iš
to paties `target` aplanko. Python 3.13.17 su `mcp==2.3.0` reikalingas tik
bendriesiems protokolo testams, esantiems [Patikrinkite](#verify).

## Paleiskite

```powershell
cargo run --locked --quiet --bin client
```

Numatoma išvestis:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Naudodami HTTP, palikite šį serverį veikti. Jis išveda
`{"url":"http://127.0.0.1:8017/mcp"}`; nurodykite `--port 0` dinaminiam prievadui.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Kitame terminale:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Tikėkitės tų pačių eilučių, išskyrus tai, kad `Created on A; continued on B` (tvarka gali būti
atvirkštinė). Sustabdykite serverį paspausdami Ctrl+C.

## Patikrinkite

Šiame aplanke paleiskite šias komandas po `cargo build --locked`. Jei naudojate macOS arba Linux,
naudokite `target/debug/server`.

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

Tikėkitės `4 passed` (vienetinių) ir `2 passed` (`tests/wire.rs`) iš Cargo, penkių
sėkmingų protokolo testų, vieno sėkmingo transkripto testo (devynių perdavimo etapų)ir dviejų
išvardytų įrankių. Rezultate `tools/call` yra `basket_id` ir
`"replica": "stdio"`.

Nukreipkite Python testavimo scenarijus į sukompiliuotą dvejetainį failą, o ne į `cargo run`. Kiekvienas testavimo scenarijus
kiekvieno atsakymo laukia 15 sekundžių, o šaltas `cargo run` kompiliavimas įskaičiuojamas į
šį laukimo laiką.

## Ką rmcp čia daro ir ko nedaro

rmcp 3.12.1 suteikia šias galimybes, kurioms šiame pavyzdyje nereikia jokio papildomo kodo:

- `server/discover` ir kiekvienos užklausos `_meta` patikras. Nepalaikoma versija
  grąžina `-32022`; trūkstant metaduomenų grąžinama `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, talpyklos užuominos laukai ir `Mcp-Method`/`Mcp-Name`
  antraštės patvirtinimas (`-32020`).
- Kliento gyvavimo ciklą, kiekvienos užklausos metaduomenis, MRTR etapus
  `RunningService::call_tool`ir standartines HTTP antraštes.
- Loopback adresai `Host` ir `Origin` patikros; priimami tik `localhost` ir `127.0.0.1` kilmės adresai
  naudojant HTTP.

Šiame pavyzdyje įgyvendinta:

- **Įrankių tvarka.** `ToolRouter::list_all()` rikiuoja įrankius pagal pavadinimą
  (`handler/server/router/tool.rs`), todėl `list_tools` parašytas ranka, kad būtų išlaikyta
  `create_basket` prieš `add_document`. Jis nustato `ttlMs: 0` ir
  `cacheScope: "private"`.
- **Sąmoningas `1900-01-01` zondo bandymas.** Naudojant STDIO, klientas vienai užklausai pakeičia
  `_meta` į `PeerRequestOptions::with_meta`Naudojant HTTP, jis
  siunčia neapdorotą POST užklausą: SDK transportas prideda `Mcp-Method` tik nuo
  2026-07-28 versijos arba naujesnės (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Tapatybė, replikos ir šliuzas.** axum tarpinė programinė įranga užtikrina, kad būtų naudojami
  mokomieji žetonai, ir priima tik loopback kilmės adresus. rmcp nukopijuoja HTTP užklausą
  `Parts` į užklausos kontekstą, todėl tvarkyklė gali nuskaityti skambinantįjį.
  Dvi replikos ir apkrovą paskirstantis šliuzas naudoja axum, o ne rmcp.
- **Identifikatoriai.** Saugykla, 24 baitų atsitiktiniai identifikatoriai, penkių minučių galiojimo laikas ir
  100 krepšelių riba yra nustatyti `Store`ir bendrai naudojami per `Arc`.

Šiame pavyzdyje ištekliai neteikiami, todėl netikrinama, ar `resources/read`
grąžina `-32602` kai trūksta ištekliaus. Taip pat neišbandomi MRTR
`input_required` rezultatai, `subscriptions/listen`arba Tasks plėtinys. rmcp
turi visų jų tipus, bet šioje pamokoje jie netikrinami.

### Windows GNU įrankių grandinės pastabos

Patvirtinome naudodami `x86_64-pc-windows-gnu`, nes MSVC įrankių grandinei reikia
Visual Studio Build Tools. Naudojant GNU įrankių grandinę:

- priklausomybei `windows-link` reikia `dlltool`, kuriai reikalingas asembleris,
  (`as.exe`) kurio Rust GNU įrankių grandinėje nėra. Įrankių grandinės
  `dlltool` vykdomas `as` iš savo aplanko, o ne iš `PATH`, todėl nukopijuokite MinGW-w64
  binutils `as.exe` (ir šalia esančius DLL failus) į
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Pakartotinis paleidimas,
  kurio metu buvo įdėtas `as.exe` tik į `PATH` nepavyko su klaida `CreateProcess`.
- MinGW `dlltool` neveikia, kai kelių ilgis viršija 260 simbolių. Jei kompiliuojant
  pranešama apie `Can't open def file`, nustatykite trumpą `CARGO_TARGET_DIR`, pavyzdžiui,
  `C:\t`. Dvejetainiai failai bus saugomi ten, o ne `target\debug`.

Šie veiksmai taikomi tik Windows GNU įrankių grandinei. Šio pavyzdžio Linux, macOS ir MSVC
kompiliavimo scenarijai nebuvo vykdomi.

## Perėjimo pakeitimai

Tai pakeitimai, atlikti pereinant nuo maždaug 2025-11-25 m. rmcp 2.x serverio ir kliento prie šio
2026-07-28 pavyzdžio. rmcp 3.0.0 buvo pirmasis leidimas, palaikantis 2026-07-28.

- **Kliento paleidimas.** rmcp 2.x versijoje `client_config.serve(transport)` vykdo
  `initialize`, tada `notifications/initialized`Šis klientas iškviečia
  `serve_with_lifecycle` naudodamas
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Jis siunčia `server/discover` ir pasirenka pirmą pageidaujamą versiją, kurią
  nurodo serveris.
- **Rankos paspaudimas.** 2025-11-25 sesija suderinama vieną kartą. 2026-07-28 versijoje nėra
  rankos paspaudimo. Šis serveris nurodo tik 2026-07-28, todėl rmcp atmeta seną
  `initialize` su `-32022`.
- **Užklausos metaduomenys.** 2025-11-25 versijoje sesija perduoda versiją ir
  galimybes. Dabar kiekviena užklausa perduoda `_meta` su protokolo versija,
  kliento informacija ir kliento galimybėmis. Serveris atmeta nepalaikomą
  versiją (`-32022`) arba trūkstamus laukus (`-32602`).
- **HTTP.** 2025-11-25 serveriai naudoja `Mcp-Session-Id`, GET srautą ir
  `with_stateful_mode`. Šis serveris nesiunčia sesijos antraštės. Jis naudoja
  `with_legacy_session_mode(false)` (pervadintą iš `with_stateful_mode`) ir
  `with_stateless_protocol_metadata_required(true)`.
- **Serverio būsena.** Anksčiau tvarkyklės būsena išlikdavo visą sesiją. Per HTTP rmcp
  dabar kiekvienai užklausai sukuria naują tvarkyklę, todėl krepšelio saugykla yra už jos ribų
  .
- **Įrankių rezultatai.** `call_tool` anksčiau grąžindavo `CallToolResult`. Dabar jis
  grąžina MRTR palaikantį `CallToolResponse`; `.into()` konvertuoja
  `CallToolResult`.
- **Versijų politika.** Anksčiau versija buvo numanoma. Dabar
  `supported_protocol_versions()` ir `get_info().with_protocol_version(...)`
  nurodo 2026-07-28. Klientas naudoja `Discover`, o ne `Auto`, todėl senasis lygiavertis mazgas
  sukelia klaidą, o ne tylų perėjimą prie ankstesnės versijos.

Kaip `Discover` ir `Auto` pasirinkti protokolą, žr.
[Rust migravimo atmintinę](../../../20-migrate-legacy-peer/cards/rust.md). Norėdami
patys palyginti režimus, paleiskite `lifecycle` pavyzdį su lygiaverčiu mazgu:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Tikėkitės `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Režimai
yra `initialize`, `discover`, `auto`, ir `auto-pinned`. HTTP
lygiaverčiam mazgui perduokite `http <url>` vietoj komandos.

Šaltiniai:

- [rmcp-v3.0.0 leidimo pastabos](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ir [RMCP 3.0 migravimo vadovas](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 leidimas](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ir jo [pakeitimų žurnalas](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Specifikacijos [pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [gyvavimo ciklas](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ir [Streamable HTTP transportas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->