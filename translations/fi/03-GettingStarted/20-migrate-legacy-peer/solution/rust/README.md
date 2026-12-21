# Vanhan vertaispalvelimen harjoitus Rustilla

> Tämä oppitunti kohdistuu versioon [MCP-spesifikaatio 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä Cargo-projekti suorittaa oppitunnin vanhan vertaispalvelimen/modernin vertaispalvelimen harjoituksen käyttäen
virallista Rust-SDK:ta, `rmcp` 3.12.1. Testit käynnistävät jäädytetyt Python-vertaisohjelmat versiossa
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), muodostavat yhteyden kunkin rmcp-elinkaaritilan avulla ja tallentavat
jokaisen JSON-RPC-viestin. Ne todistavat, mikä revisio suoritettiin, havaitsevat hiljaisen
version alentamisen ja ilmoittavat eri tavoin tuen puuttumisesta ja epäonnistuneesta toiminnosta.
Lue ensin [oppitunti](../../README.md) ja
[Rustin migraatiokortti](../../cards/rust.md) .

## Edellytykset

- Rust 1.100.1 (versio 2024, `rust-version = "1.100"`). Crate lukitsee versiot
  `rmcp = "=3.12.1"`, ja `Cargo.lock` on lisätty versionhallintaan, joten välitä aina
  `--locked`.
- Python 3.13 -tulkki ympäristömuuttujassa `PATH` arvona `python`. Vertaisohjelmat käyttävät vain vakiokirjastoa,
  joten mitään ei tarvitse asentaa. Jos haluat käyttää toista tulkkia, aseta `PYTHON`
  ympäristömuuttujaksi sen polku.

HTTP-testit käyttävät rmcp:n reqwest-siirtoyhteyttä ilman TLS:ää, joten koonti ei
tarvitse C-kääntäjää. Noudata Windowsin GNU-työkaluketjussa
[Windowsin GNU-työkaluketjun ohjeita](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
oppitunnilta 17.

## Testien suorittaminen

Suorita tässä kansiossa:

```powershell
cargo test --locked
```

Tuloksena pitäisi olla neljä riviä, yksi kullekin testibinaarille:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` kestää noin 13 sekuntia, koska `Auto` odottaa 10 sekuntia
hiljaista vertaisohjelmaa ennen varatilaan siirtymistä. Jokainen käynnistys tapahtuu aikarajan puitteissa,
joten viallinen vertaisohjelma aiheuttaa testin epäonnistumisen sen sijaan, että se jäisi jumiin.

## Projektin sisältö

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) sisältää apufunktiot. Ne jäljittelevät
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` kietoo minkä tahansa rmcp-asiakassiirtoyhteyden ja kirjoittaa jokaisen viestin
    `Trace`-tiedostoon, samassa `{"dir", "message"}` muodossa kuin Python-jäljissä.
  - `connect` kutsuu `serve_with_lifecycle` sisällä `tokio::time::timeout`.
  - `refuse_downgrade` epäonnistuu, ellei rmcp valitse versiota 2026-07-28.
  - `prove_revision` ja `require_modern` päättelevät pelkän jäljen perusteella, mikä
    revisio suoritettiin.
  - `try_tool` ja `try_resources` palauttavat `ok`, `unsupported`, tai `failed`.
  - `check_output` tarkistaa `structuredContent` työkalun
    `outputSchema`vastaan. Se kattaa `type`, `properties`, `required`, ja `items`,
    se riittää tämän oppitunnin työkalulle. Käytä tuotantokäytössä täysimittaista JSON Schema -validaattoria
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) käsittelee sitä, miten `Discover` valitsevat revision. `Auto`
  valitsee revision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) käsittelee Streamable HTTP -vastauksia.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) käsittelee tuen puuttumisen ja epäonnistumisen
  tuloksia sekä tulosskeemaa.

Vertaisohjelmat ovat seuraavat:

| Vertaisohjelma | Toiminta |
| --- | --- |
| `auth_error_peer.py` käyttäen `WEATHER_TOKEN=let-me-in` | Tiukka 2026-07-28-palvelin. Se hylkää pyynnön, jos siinä ei ole `initialize` mukana `-32022`. Ilman tunnistetta `get_forecast` palauttaa `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Jäädytetty 2025-11-25-palvelin, jossa on vain `tools` ominaisuus. `<reply>` määrittää, miten se vastaa `server/discover`. |
| `broken_peer.py --mode silent` | Lukee pyynnöt eikä koskaan vastaa niihin. |
| `http_peer.py --discover-status <status>` | Jäädytetty 2025-11-25 Streamable HTTP -palvelin, joka vastaa `server/discover` käyttäen `<status>`. |

## Mitä kukin testi todistaa

| Testi | Mitä se todistaa | Spesifikaation sääntö |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` valitsee version 2026-07-28. Siirrettävä data on `server/discover`, `tools/list`, `tools/call`, eikä siinä ole `initialize`. `get_forecast` palauttaa `structuredContent` joka vastaa sen `outputSchema`, ja `require_modern` hyväksyy jäljen. | Kahden aikakauden asiakas "**PITÄISI** tunnustella versiota käyttäen `server/discover` ennen muiden pyyntöjen lähettämistä" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Vastassa `-32601`, `-32602`, ja `-32000`, `Discover` palauttaa vertaisohjelman virheen lähetettyään vain `server/discover`. `Auto` lähettää `initialize` version 2025-11-25 ja valitsee sen, ja `refuse_downgrade` havaitsee sen. A `{}` tulos pysäyttää molemmat tilat: `ExpectedInitResult`. Modernia vertaisohjelmaa vastassa `Auto` valitsee myös version 2026-07-28. | "Varatilaan siirtyminen **EI SAA** riippua yhdestä tietystä virhekoodista" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Vain modernia versiota tukeva asiakas epäonnistuu vanhaa versiota käyttävällä palvelimella: "stdio-tilassa asiakkaiden **PITÄISI** lähettää `server/discover` ensin, jotta virhe havaitaan deterministisesti; asiakas näyttää sen jälkeen käyttäjälle hyödyllisen virheilmoituksen" ([versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Ilman `legacy_version`, varatilaan siirtyvä asiakas `initialize` pyytää versiota 2026-07-28, joka on `ClientConfig` versio. Vanha vertaisohjelma vastaa silti versiolla 2025-11-25. | SDK:n toiminta. Katso [kortti](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Jäljen tarkistus hylkää version 2025-11-25 jäljen, vaikka työkalukutsu onnistui. Epäonnistunut `Discover` jättää jäljen todentamatta, minkä vuoksi tarkistus hylkää senkin. | Sama versiointisääntö: näytä käyttäjälle hyödyllinen virheilmoitus, älä jatka toimintaa hiljaisesti. |
| `silent_peers_are_bounded` | `Auto` siirtyy varatilaan 10 sekunnin hiljaisuuden jälkeen. `Discover` ei koskaan palaa itsestään, joten kutsujan aikaraja (3 sekuntia tässä) pysäyttää sen. Varatilaan siirtymisen jälkeen `Auto` siirtyy odottamaan rajattomasti, joten kuollut vertaisohjelma pysäytetään vain kutsujan aikarajan avulla `initialize` 13 sekuntia tässä (Aikakatkaisu on legacy-tapaus, jos vertaisohjelma "ei vastaa kohtuullisen ajan kuluessa"). | stdio ([Virhe 401 tai 403 osoitteessa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | pysäyttää molemmat tilat, ja `server/discover` haaste tulee lähteestä `WWW-Authenticate` . Kumpikaan ei lähetä `auth_challenge()`Virheet 401 ja 403 johtuvat `initialize`. | valtuutuksesta [, eivät versioinnista, joten ne eivät todista aikakautta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)oppitunnin käytäntö (rmcp muuntaa tyhjän 400-virhevastauksen muotoon). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | palauttaa sen; `-32600`. `Discover` siirtyy varatilaan versioon 2025-11-25. `Auto` Kahden aikakauden asiakas | VOI "**selvittää, mitä aikakautta palvelin käyttää, kokeilemalla ensin modernia pyyntöä. Kun käytössä on** , asiakas `400 Bad Request`PITÄISI **tarkastella vastauksen runkoa ennen varatilaan siirtymistä"** Streamable HTTP ([Vanhalla vertaisohjelmalla ei ole](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | ominaisuutta eikä `resources` työkalua. Molemmat ovat `get_alerts` , eikä siirrettävässä datassa ole `unsupported`ja vain yksi `resources/list` , kohteelle `tools/call`Kummankin osapuolen `get_forecast`. | ON **käytettävä vain onnistuneesti neuvoteltuja ominaisuuksia"** 2025-11-25-elinkaari ([Ilman tunnistetta](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | palauttaa `get_forecast` . Tulos on `-32010`, asiakas pysyy versiossa 2026-07-28, eikä kumpikaan tila lähetä `failed`. `initialize`Aikakauden ratkaisee vain tunnustelupyyntö. Epäonnistunut kutsu ei selvitä asiaa | oppitunnin käytäntö (Kun vertaisohjelma hylkää pyynnön). |
| `a_guarded_discover_fails_both_modes` | käyttäen `server/discover` palauttaa `-32010`, `Discover` tulkitsee sen vanhaa aikakautta käyttäväksi, lähettää `-32010`. `Auto` ja palauttaa `initialize`käyttäen `LegacyFallbackFailed` ja tiukan vertaisohjelman `-32010` Mikä tahansa muu kuin tunnistettu moderni virhe "osoittaa vanhaa palvelinta" `-32022`. | versiointi ([. Oppitunnin käytännön mukaan käyttöoikeusvirheen kohdalla ei siirrytä varatilaan; Rustissa käytä siihen](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). `Discover` Kun käytössä on |
| `output_that_breaks_the_schema_is_a_failure` | , rmcp `--bad-output`palauttaa virheellisen `call_tool` onnistumisena. `structuredContent` ilmoittaa `try_tool` , molemmilla aikakausilla. `failed`"Palvelinten | ON **annettava skeeman mukaisia jäsenneltyjä tuloksia. Asiakkaiden** PITÄISI **validoida jäsennellyt tulokset tätä skeemaa vasten"** työkalut ([Kaksi yksikkötestiä tiedostossa](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

tarkistavat `src/lib.rs` ja sen, että `check_output` havaitsee pyynnön, jossa ei ole versiota 2026-07-28
`prove_revision` . `_meta` Mitä rmcp tekee ja mitä se ei tee

## Havaitsimme nämä toimintatavat rmcp-versiossa 3.12.1. Lähdekoodirivit löytyvät

Rustin migraatiokortista
[.](../../cards/rust.md).

- `Discover` ei koskaan siirry varatilaan. Se palauttaa vertaisohjelman virheen, eikä sillä ole omaa
  aikakatkaisua.
- `Auto` siirtyy tunnustelupyynnön kohdalla varatilaan minkä tahansa JSON-RPC-virheen yhteydessä, paitsi modernien
  virheiden `-32022`, `-32021`ja `-32020`kohdalla. Testit osoittavat tämän `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP:n)ja `-32010`kohdalla. Se siirtyy varatilaan myös
  10 sekunnin hiljaisuuden jälkeen. Tätä aikakatkaisua ei voi määrittää.
- Kun `Auto` siirtyy varatilaan, `initialize` pyynnöllä ei ole aikakatkaisua. Kääri
  käynnistys aikarajan sisään `tokio::time::timeout` molemmissa tiloissa.
- Onnistumisvastaus, joka ei ole `DiscoverResult`, kuten `{}`, pysäyttää molemmat tilat
  ilmoituksella `ExpectedInitResult`. Oppitunnin stdio-taulukko luokittelee vastauksen vanhaksi, joten
  ei siirry varatilaan, vaikka oppitunnin mukaan niin voisi tehdä. `Auto` HTTP-yhteydessä virheet 401 ja 403 pysyvät siirtoyhteysvirheinä, joten
- ei alenna versiota. `Auto` palauttaa
  arvon molemmissa tapauksissa, mutta `auth_challenge()` koskee `WWW-Authenticate` vain virhettä 401.
  rmcp ei tarkista `is_authorization_required()` arvoa `true` asiakkaalla. Validoi se itse, kuten
- tekee. `structuredContent` VAHVISTAMATON `outputSchema` Muut alustat
  Suoritimme testit vain Windowsissa käyttäen `try_tool` työkaluketjua. Linux-, macOS- ja MSVC-koonteja ei

## suoritettu.

- **Muotoilu ja lint-tarkistukset.** ja
  `x86_64-pc-windows-gnu` eivät olleet asennettuina
  validointityökaluketjuun, joten niitä ei
- **eikä.** `rustfmt` suoritettu. `clippy` Ei käsitellä
  Testit eivät kata `cargo fmt --check` uudelleenyritystä, `cargo clippy` tai
  tunnustelupyynnössä, MRTR
- **kierroksia tai.** Tasks-laajennusta. Mikään tämän oppitunnin jäädytetyistä vertaisohjelmista ei tuota tällaisia vastauksia. `-32022` Tasks
  `-32020` MRTR `-32021` version `input_required` vanhan version
  Näitä vastauksia tuottavaa jäädytettyä vertaisohjelmaa ei ole tässä oppitunnissa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->