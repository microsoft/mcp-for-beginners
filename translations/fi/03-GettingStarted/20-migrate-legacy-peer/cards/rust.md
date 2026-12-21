# Rustin siirtymäkortti

> Tämä oppitunti kohdistuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä tätä korttia siirtääksesi Rust MCP -vertaisohjelman versiosta 2025-11-25 versioon
2026-07-28 virallisella SDK:lla, `rmcp` 3.12.1. Siinä käsitellään, miten asiakas
valitsee version, MRTR-tietoiset vastaustyypit ja sen, missä palvelimen tila
sijaitsee. Tässä ei ole laajennusharjoituksia.

Lähdelinkit osoittavat
[`rmcp-v3.12.1` tunnisteeseen](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Polut ovat suhteessa kohteeseen `crates/rmcp/src`.

## Valitse aloituskohta

- **Asiakas.** `ServiceExt::serve` käyttää edelleen vanhaa `initialize`
  kättelyä (`service/client.rs`, rivi 746). Käyttääksesi versiota 2026-07-28, kutsu
  `ClientServiceExt::serve_with_lifecycle` (rivi 768) parametrilla
  `ClientLifecycleMode` (rivit 749–762).
  [rmcp-v3.0.0-version julkaisutiedoissa](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  sanotaan, että asiakkaat "ottavat tämän elinkaaren käyttöön kutsumalla `serve_with_lifecycle` ja
  `ClientLifecycleMode::Discover` tai `Auto`".
- **Palvelin.** Palauta tukemasi versiot kohteesta
  `ServerHandler::supported_protocol_versions`. Jos luettelossa ei ole versiota
  kättelyn yhteydessä, rmcp hylkää `initialize` virheellä `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, rivit 478–505). Käytä
  HTTP:n kautta `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (uudelleennimetty nimestä `with_stateful_mode` tiedostossa
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Miten Discover ja Auto valitsevat version

Molemmat tilat lähettävät `server/discover` ensin kohteen kautta `discover_startup`
(`service/client.rs`, rivit 1070–1190):

- Pyynnön `_meta` nimeää vuorollaan jokaisen kohteen `preferred_versions` puolestaan.
  Kohteessa oleva versio `ClientConfig::with_protocol_version` ei ole tässä käytössä.
- Kohteessa `DiscoverResult`rmcp valitsee ensimmäisen ensisijaisen version, jonka
  palvelin luettelee (`select_protocol_version`, rivi 326). Jos mikään ei täsmää, se
  palauttaa `NoCompatibleProtocolVersion` (rivin 1126)Tyhjä arvo
  `preferred_versions` palauttaa `NoPreferredProtocolVersion` (rivin 1083).
- Kohteessa `-32022`rmcp yrittää uudelleen seuraavalla ensisijaisella versiolla, jonka virheen
  `data.supported` luettelee, tai palauttaa `NoCompatibleProtocolVersion`
  (rivin 1169).
- Onnistuminen, joka ei ole `DiscoverResult`kuten `{}`palauttaa
  `ExpectedInitResult` (rivin 1143). Kumpikaan tila ei siirry varatapaan.
- Mikä tahansa muu korreloitu JSON-RPC-virhe merkitsee vertaisohjelman vanhaksi (rivin 1187),
  lukuun ottamatta `-32021` ja `-32020`, jotka ovat nykyaikaisia hylkäyksiä
  (`is_modern_rejection_code`, rivi 973). Kuljetusvirheet palautetaan, niitä ei
  käsitellä vanhan vertaisohjelman merkkinä.
- Streamable HTTP:n kautta 4xx-vastaus pyyntöön `server/discover` muuttuu korreloiduksi
  JSON-RPC-virheeksi. rmcp säilyttää palvelimen oman virheen tai luo `-32600`
  virheen tyhjälle tai pelkkää tekstiä sisältävälle rungolle. 401- ja 403-virheet pysyvät kuljetusvirheinä
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  riveillä 412–454).

Tilat eroavat toisistaan vain siinä, mitä tapahtuu seuraavaksi (`service/client.rs`,
riveillä 886–964):

- **`Initialize`** ei koskaan lähetä `server/discover`Se suorittaa `initialize`
  kättelyn `ClientConfig` version kanssa.
- **`Discover { preferred_versions }`** palauttaa vanhan vertaisohjelman virheen:
  "Discover-tila ei siirry varatilan kautta" (rivi 902). Siinä ei ole sisäänrakennettua aikakatkaisua,
  joten se odottaa hiljaista vertaisohjelmaa.
- **`Auto { preferred_versions, legacy_version }`** suorittaa `initialize` vanhan vastauksen jälkeen. Jos se epäonnistuu, se palauttaa
  molemmat `LegacyFallbackFailed` virheineen
  riveillä 924–937 (. Se siirtyy varatilaan myös, jos vertaisohjelma ei vastaa)10 sekunnissa
  , rivi 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ja jättää sitten huomiotta)myöhäisen Discover-vastauksen
  riveillä 939–951 (. Varatapa)käyttää `initialize` jos se on
  `legacy_version` , muuten `Some`versiota `ClientConfig` riveillä 926–928 ja 941–943
  (Versio).

on oletusarvoisesti `ClientConfig` , joka on `ProtocolVersion::LATEST`, rivit 156–159 ja 176
2026-07-28 (`model.rs`. Tässä versiossa ei ole)kättelyä, joten versioon kiinnittämätön
varatapa lähettää `Auto` arvolla `initialize` . Kiinnitä versio arvolla
`"protocolVersion": "2026-07-28"`, rivi 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. 10 sekunnin aikakatkaisua ei voi määrittää asetuksilla)rivi 862
`serve_with_lifecycle` (Mitattu version valinta).

### Suoritimme kaikki tilat oppitunnin jäädytettyjä vertaisohjelmia vasten käyttäen

esimerkkiä kohteessa `lifecycle`
Rustin tilattoman ytimen ratkaisussa
[Ensimmäisellä viidellä rivillä käytetään](../../17-stateless-core/solution/rust/README.md).
. HTTP-riveillä `legacy_peer.py --discover-error <reply>`käytetään
. Päivämäärä on ilmoitettu versio, jonka `http_peer.py --discover-status <status>`vertaisohjelma
ilmoitti; kaikki muu on käynnistyksen `peer_info().protocol_version` virhe.
antoi saman tuloksen kiinnitetyllä versiolla ja ilman sitä `Auto` Vertaisohjelman vastaus
`legacy_version`.

| Ei tulosta 20 sekunnin jälkeen | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 10 sekunnin jälkeen | HTTP 400, tyhjä runko |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust-palvelin 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Kiinnitys vaikuttaa verkossa lähetettävään viestiin, ei tähän taulukkoon. Varatilaan siirryttäessä versioon kiinnittämätön | `-32022` | 2026-07-28 | 2026-07-28 |

lähettää `Auto`
arvolla `initialize` , ja versioon kiinnitetty `"protocolVersion": "2026-07-28"`lähettää 2025-11-25. `Auto`
Mitä tämä tarkoittaa asiakkaallesi:

vaihtaa alempaan versioon minkä tahansa vanhalta näyttävän virheen yhteydessä, mukaan lukien

- `Auto` ja `-32602` , sekä hitaan vertaisohjelman tapauksessa. Käynnistyksen jälkeen tarkista
  `-32000`ja kirjaa alennus tai kieltäydy siitä.
  `peer_info().protocol_version` ei vaihda alempaan versioon HTTP 401- tai 403-virheen kohdalla, joten todennuksen välityspalvelin ei voi pakottaa sitä
- `Auto` käyttämään vanhaa kättelyä.
  ei koskaan vaihda alempaan versioon, mutta se ei aikakatkaise hiljaista vertaisohjelmaa.
- `Discover` Kääri
  kohteeseen `serve_with_lifecycle` Asiakas, jossa ei ole `tokio::time::timeout`.
- ei voi tavoittaa vain versiota 2026-07-28 tukevaa palvelinta. `Initialize` Olemassa oleva Rustin HTTP-asiakas käyttää Discover-tilaa

## oppitunnin 06 kohteessa kutsuu

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
käyttäen `serve_with_lifecycle` kohteessa
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
rivit 20–27 `StreamableHttpClientTransport` (. Se tulostaa valitun)version kohteesta
rivit 32 ja 40 `peer_info()` (. Sen)kutsu
`with_protocol_version(V_2026_07_28)` rivit 14–18 (ei vaikuta) Discover-valintaan.
Koska sillä ei ole varatapaa, se epäonnistuu kaikkien vanhojen vertaisohjelmien kanssa. Vertaisohjelman

kohdalla se päättyy virheeseen
`http_peer.py`tyhjällä 400-vastauksella, `-32600` virheellä `AuthRequired` 401:lle ja
virheellä `InsufficientScope` 403:lle. Sen savutesti tarkistaa, että
pyynnöt ovat `server/discover`, `tools/list`, sitten `tools/call`, pyyntökohtaisella
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`arvolla `_meta`eikä
`Mcp-Session-Id`.

## MRTR-tietoiset vastaustyypit

- **Palvelin.** `ServerHandler::call_tool` palauttaa `CallToolResponse`eikä
  `CallToolResult` (`handler/server.rs`riviä 639). `get_prompt` ja
  `read_resource` palauttavat `GetPromptResponse` versiot `ReadResourceResponse`
  (riveillä 511 ja 553). `CallToolResponse` on `Complete`, `InputRequired`tai
  `Task` (`model/mrtr.rs`rivit 105–113), ja `CallToolResult` muuntaa käyttämällä
  `.into()` (riviä 115). rmcp lähettää `input_required` vain version 2026-07-28 vertaisohjelmille
  (`handler/server.rs`, rivit 86–113).
- **Asiakas.** `RunningService::call_tool` vastaa `input_required` kierrosta
  oman `ClientHandler`kautta, enintään `DEFAULT_MRTR_MAX_ROUNDS` (10)kierrosta, ja
  palauttaa lopullisen `CallToolResult` (`service/client.rs`rivi 2417;
  `model/mrtr.rs`rivi 53). `Peer::call_tool` lähettää yhden kierroksen ja käsittelee
  MRTR- tai tehtävävastauksen odottamattomana (rivi 1832). Tarkastele raakavastausta käyttämällä
  `call_tool_once` (riviä 1583).

Oppitunnin 17 palvelin palauttaa vain `Complete` tuloksia. Se ei harjoittele
`InputRequired` eikä `Task`.

## Säilytä tila pyyntökohtaisen käsittelijän ulkopuolella

rmcp-v3.0.0-version julkaisutiedoissa sanotaan: "RMCP luo uuden käsittelijän jokaista
pyyntöä varten, joten pysyvän tilan on oltava käsittelijän ulkopuolella."
`StreamableHttpServerConfig` dokumentaatiossa lisätään, että version 2026-07-28 pyynnöt "käsitellään aina
tilattomasti" vanhan istuntoasetuksen arvosta riippumatta
(`transport/streamable_http_server/tower.rs`, rivit 227–230).

Oppitunnin 17 palvelin säilyttää korinsa `Store` (tyypissä
`Arc<Mutex<HashMap>>`) ja kloonaa sen jokaiseen käsittelijään palvelutehtaassa
(`replica_app` kohteessa
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Jokainen käsittelijä sidotaan sen luoneeseen kutsujaan, joten asiakas, joka siirtyy
replikoiden välillä, säilyttää korinsa eivätkä muut kutsujat voi käyttää sitä.

## Tasot ja laajennukset

Rust on tasolla 1 [SDK-luettelossa](https://modelcontextprotocol.io/docs/sdk).
SDK-tasojen [sivulla](https://modelcontextprotocol.io/community/sdk-tiers)
sanotaan, että tason 1 SDK:t "toteuttavat kaikki kokeellisia ominaisuuksia lukuun ottamatta" ja että
"protokollalaajennukset (kuten Tasks ja MCP Apps) eivät ole pakollisia millään
tasolla". rmcp 3.12.1 sisältää tyypit `io.modelcontextprotocol/tasks`
laajennukselle, mutta tässä oppitunnissa niitä ei testata. Älä väitä Rustin tukevan laajennuksia
tämän kortin perusteella.

## Suorita vanhan vertaisohjelman harjoitus

Oppitunnin [Rustin vanhan vertaisohjelman harjoitus](../solution/rust/README.md) suorittaa oppitunnin
vanhan vertaisohjelman ja/nykyaikaisen vertaisohjelman testit jäädytettyjä Python-vertaisohjelmia vasten. Suorita kohteesta
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`komento
`cargo test --locked` ja odota 13 läpäistyä testiä neljässä binäärissä.

Testit vahvistavat mitatun valintataulukon ja lisäävät seuraavan:

- **`Discover`** palauttaa vanhan vertaisohjelman virheen lähetettyään vain
  `server/discover`, joten se ei koskaan vaihda alempaan versioon huomaamatta.
- **`Auto`** lähettää `initialize` ja valitsee päivämääräksi 2025-11-25 `-32601`,
  `-32602`, `-32000`, tyhjän HTTP 400 -vastauksen ja 10 sekunnin hiljaisuuden. Se myös
  turvautuu `-32010` koetuksesta. Tiukan modernin vertaispalvelimen kanssa tämä
  päättyy `LegacyFallbackFailed` molempiin virheisiin.
- Kun `Auto` turvautuu vararatkaisuun, `initialize` ei ole aikakatkaisua, joten käynnistys on käärittävä
  `tokio::time::timeout` molemmissa tiloissa.
- rmcp ei validoi `structuredContent` suhteessa `outputSchema` -
  asiakaspuolella, joten harjoituksen `try_tool` validoi.

## Suorita vastaavuustarkistus

Käytä Rust 1.100.1:tä ja Python 3.13.17:ää komennolla `mcp==2.3.0`. Hakemistosta
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Odotusarvo:

- **Cargo::** `4 passed` (yksikkötestit) ja `2 passed` (`tests/wire.rs`).
- **protokollatesti:** `Ran 5 tests` ja `OK`.
- **transkriptiotesti:** `Ran 1 test` ja `OK`. Testi toistaa kaikki yhdeksän vaihetta
  jaetusta verkkoprotokollan transkriptiosta.

Voit toistaa valintataulukon rivin suorittamalla `lifecycle` esimerkin
tilassa (`initialize`, `discover`, `auto`, tai `auto-pinned`) ja vertaispalvelimen kanssa:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Odotusarvo `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Kun
`discover`, odotusarvona on `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ja paluukoodi 1. Ajat vaihtelevat.

Käynnistä HTTP-vertaispalvelinta varten `http_peer.py` yhdessä päätelaitteessa. Se tulostaa
`Serving http://127.0.0.1:<port>/mcp`. Anna toisessa päätelaitteessa tämä URL-osoite:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Oppitunnin 06 asiakkaan savutestin suorittamiseksi hakemistosta
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Odotusarvo `1 passed` komennosta `tests/smoke.rs`.

Nämä tarkistukset kattavat etsinnän, pyyntökohtaisen kääreen ja versiovirheet,
välimuistivihjeet kiinteässä työkalujärjestyksessä, kutsujaan sidotun kahden
replikan käsittelykahvan sekä elinkaaren valinnan jäädytettyjä vertaispalvelimia vasten. Ne eivät kata
MRTR `input_required` kierroksia, `subscriptions/listen`, resursseja tai mitään
laajennusta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->