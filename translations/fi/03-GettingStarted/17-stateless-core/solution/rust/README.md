# Tilaton ydin Rustilla

> Tämä oppitunti kohdistuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi palveluiden löytämisestä, pyyntökohtaisista metatiedoista, eksplisiittisistä kahvoista ja replikoiden välisestä
valtuutuksesta virallisella Rust SDK:lla (`rmcp`). Lue
[oppitunti ja paikalliseen käyttöön rajattua identiteettiä koskeva varoitus](../../README.md) ennen HTTP-tilan
suorittamista. Tässä porttauksessa on samat työkalut, siirtokäyttäytyminen ja testit kuin Python-,
TypeScript- ja C# ratkaisuissa.

## Edellytykset ja käyttöönotto

Käytä Rust 1.100.1:tä (edition 2024:llä, `rust-version = "1.100"`). Crate lukitsee version
`rmcp = "=3.12.1"`; `Cargo.lock` on tallennettu versionhallintaan, joten välitä aina `--locked`. Tässä
hakemistossa:

```powershell
cargo build --locked
```

Rakenna ennen asiakkaan suorittamista: se käynnistää rinnakkaisen `server` suoritettavan tiedoston hakemistosta
samasta `target` Python 3.13.17 ja `mcp==2.3.0` tarvitaan vain
jaettuihin protokollatesteihin kohteessa [Varmista](#verify).

## Suorita

```powershell
cargo run --locked --quiet --bin client
```

Odotettu tuloste:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP:tä varten pidä tämä palvelin käynnissä. Se tulostaa
`{"url":"http://127.0.0.1:8017/mcp"}`; välitä `--port 0` väliaikaista porttia varten.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Toisessa pääteikkunassa:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Odotettavissa ovat samat rivit, paitsi että `Created on A; continued on B` (järjestys voi olla
käänteinen). Pysäytä palvelin näppäinyhdistelmällä Ctrl+C.

## Varmista

Suorita nämä tästä hakemistosta sen jälkeen, kun `cargo build --locked`macOS:ssä tai Linuxissa
käytä `target/debug/server`.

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

Odotettavissa ovat `4 passed` (yksikkötestit) ja `2 passed` (`tests/wire.rs`) Cargosta, viisi
läpäistyä protokollatestiä, yksi läpäisty transkriptitesti (yhdeksän siirtovaihetta)ja kaksi
lueteltua työkalua. Tulos `tools/call` sisältää `basket_id` ja
`"replica": "stdio"`.

Osoita Python-testiajurit käännettyyn ohjelmatiedostoon, älä `cargo run`. Kukin testiajuri
odottaa vastausta 15 sekuntia, ja kylmä `cargo run` käännös lasketaan mukaan
tuohon odotusaikaan.

## Mitä rmcp tekee ja mitä se ei tee tässä

rmcp 3.12.1 tarjoaa ilman tämän esimerkin lisäkoodia:

- `server/discover` ja pyyntökohtaiset `_meta` tarkistukset. Tukematon versio
  palauttaa `-32022`; puuttuvat metatiedot palauttavat `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, välimuistivihjekentät ja `Mcp-Method`/`Mcp-Name`
  otsakkeiden tarkistuksen (`-32020`).
- Asiakkaan elinkaaren, pyyntökohtaiset metatiedot, MRTR-kierrokset kohteessa
  `RunningService::call_tool`ja HTTP:n vakio-otsakkeet.
- Loopback- `Host` ja `Origin` tarkistukset; vain `localhost` ja `127.0.0.1` origins-alkuperät
  hyväksytään HTTP:tä käytettäessä.

Tämä esimerkki toteuttaa seuraavat:

- **Työkalujen järjestys.** `ToolRouter::list_all()` lajittelee työkalut nimen mukaan
  (`handler/server/router/tool.rs`), joten `list_tools` kirjoitetaan käsin, jotta
  `create_basket` on ennen `add_document`. Se asettaa `ttlMs: 0` ja
  `cacheScope: "private"`.
- **Tarkoituksellinen `1900-01-01` koetin.** STDIO-tilassa asiakas korvaa arvon
  `_meta` yhdessä pyynnössä arvolla `PeerRequestOptions::with_meta`. HTTP-tilassa se
  lähettää raakamuotoisen POST-pyynnön: SDK:n siirtokerros lisää `Mcp-Method` vain versiolle
  2026-07-28 tai sitä uudemmalle (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identiteetti, replikoiden määrä ja yhdyskäytävä.** axum-väliohjelmisto valvoo
  opetuskäyttöön tarkoitettuja tunnisteita ja hyväksyy vain loopback Origins -alkuperät. rmcp kopioi HTTP-pyynnön
  `Parts` pyynnön kontekstiin, josta käsittelijä lukee kutsujan tiedot.
  Kaksi replikaa ja round-robin-yhdyskäytävä ovat axumia, eivät rmcp:tä.
- **Kahvat.** tallennus, 24 tavun satunnaiset kahvat, viiden minuutin vanhenemisaika ja
  100 korin raja ovat kohteessa `Store`, ja ne jaetaan `Arc`.

Tämä esimerkki ei tarjoa resursseja, joten se ei tarkista, että `resources/read`
palauttaa `-32602` puuttuvalle resurssille. Se ei myöskään testaa MRTR:n
`input_required` tuloksia, `subscriptions/listen`Tasks-laajennusta eikä mitään muutakaan. rmcp
sisältää tyypit niille kaikille, mutta tämä oppitunti ei varmista niitä.

### Windowsin GNU-työkaluketjun huomioita

Vahvistimme toiminnan työkaluketjulla `x86_64-pc-windows-gnu`, sillä MSVC-työkaluketju edellyttää
Visual Studio Build Toolsia. GNU-työkaluketjulla:

- Riippuvuus `windows-link` edellyttää `dlltool`, joka puolestaan tarvitsee assemblerin,
  (`as.exe`) jota Rustin GNU-työkaluketjussa ei toimiteta. Työkaluketjun
  `dlltool` suoritetaan `as` omasta hakemistostaan, ei hakemistosta `PATH`, joten kopioi MinGW-w64:n
  binutils-työkalut `as.exe` (ja DLL-tiedostot sen viereen) hakemistoon
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Uudelleenajo,
  jossa `as.exe` oli vain polussa `PATH` epäonnistui virheeseen `CreateProcess`.
- MinGW `dlltool` epäonnistuu, kun polut ovat yli 260 merkkiä pitkiä. Jos koonti
  ilmoittaa `Can't open def file`, aseta lyhyt `CARGO_TARGET_DIR`esimerkiksi
  `C:\t`. Tällöin binaarit sijaitsevat siellä eivätkä kohteessa `target\debug`.

Nämä vaiheet koskevat vain Windowsin GNU-työkaluketjua. Linux-, macOS- ja MSVC-koonteja
ei suoritettu tässä esimerkissä.

## Muutokset aiempaan

Tässä ovat muutokset 2025-11-25:n aikaisen rmcp 2.x -palvelimen ja asiakkaan sekä tämän
2026-07-28-esimerkin välillä. rmcp 3.0.0 oli ensimmäinen julkaisu, joka tuki versiota 2026-07-28.

- **Asiakkaan käynnistys.** rmcp 2.x:ssä `client_config.serve(transport)` suoritetaan
  `initialize`ja sitten `notifications/initialized`. Tämä asiakas kutsuu
  `serve_with_lifecycle` arvolla
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Se lähettää `server/discover` ja valitsee ensimmäisen ensisijaisen version, jonka
  palvelin ilmoittaa.
- **Kättely.** Vuoden 2025-11-25 istunnossa neuvotellaan kerran. Versiossa 2026-07-28 ei ole
  kättelyä. Tämä palvelin ilmoittaa vain version 2026-07-28, joten rmcp hylkää vanhan
  `initialize` arvolla `-32022`.
- **Pyyntöjen metatiedot.** Vuonna 2025-11-25 istunto sisältää version ja
  ominaisuudet. Nyt jokainen pyyntö sisältää `_meta` protokollaversion,
  asiakkaan tiedot ja asiakkaan ominaisuudet. Palvelin hylkää tuetun version vastaisen
  version (`-32022`) tai puuttuvat kentät (`-32602`).
- **HTTP.** Vuoden 2025-11-25 palvelimet käyttävät `Mcp-Session-Id`, GET-virtaa ja
  `with_stateful_mode`. Tämä palvelin ei lähetä istunto-otsaketta. Se käyttää
  `with_legacy_session_mode(false)` (uudelleennimettyä versiosta `with_stateful_mode`) ja
  `with_stateless_protocol_metadata_required(true)`.
- **Palvelimen tila.** Käsittelijän tila säilyi aiemmin istunnon ajan. HTTP:n kautta rmcp
  luo nyt uuden käsittelijän jokaista pyyntöä varten, joten korien tallennus sijaitsee sen
  ulkopuolella.
- **Työkalujen tulokset.** `call_tool` palauttivat aiemmin `CallToolResult`. Nyt se
  palauttaa MRTR:n huomioivan `CallToolResponse`; `.into()` muuntaa
  `CallToolResult`.
- **Versiokäytäntö.** Versio oli aiemmin implisiittinen. Nyt
  `supported_protocol_versions()` ja `get_info().with_protocol_version(...)`
  ilmoittavat version 2026-07-28. Asiakas käyttää `Discover`, ei `Auto`, joten vanha yhteensopimaton vertaisohjelma
  aiheuttaa virheen eikä hiljaista versiopudotusta.

Jos haluat tietää, miten `Discover` ja `Auto` valitsevat protokollan, katso
[Rustin migraatiokortti](../../../20-migrate-legacy-peer/cards/rust.md). Jos haluat
vertailla tiloja itse, suorita `lifecycle` esimerkki vertaisohjelmaa vasten:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Odotettavissa on `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
Tilat ovat `initialize`, `discover`, `auto`, ja `auto-pinned`. Jos vertaisohjelma käyttää HTTP:tä,
välitä `http <url>` komennon sijaan.

Lähteet:

- [rmcp-v3.0.0-julkaisutiedot](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ja [RMCP 3.0 -migraatio-opas](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1-julkaisu](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ja sen [muutosloki](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Määrityksen [muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [elinkaari](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ja [Streamable HTTP -siirtokerros](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->