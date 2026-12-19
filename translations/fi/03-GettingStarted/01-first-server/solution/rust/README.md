# Ensimmäinen Rust-palvelin

Tässä oppaassa käytetään [MCP-määrityksen versiota 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tässä esimerkissä käytetään virallista Rust-SDK:ta `rmcp` 3.12.1.

Käynnistä paikallinen Rust-palvelin, joka tarjoaa yhteenlaskutyökalun.

## Mitä opit

Käynnistämään palvelimen stdio-siirtoyhteyden kautta ja tarkastelemaan sen työkalua.

## Edellytykset

Käytä Rust-versiota 1.100.1 (edition 2024); katso [rustup](https://rustup.rs/). Inspectorin
komennot edellyttävät myös [Node.js:ää](https://nodejs.org/).
Suorita alla olevat komennot tästä hakemistosta.
Tutustu [ensimmäisen palvelimen oppaaseen](../../README.md).

## -1- Asenna riippuvuudet ja käännä projekti

```bash
cargo build --locked
```

## -2- Suorita esimerkki

```bash
cargo run --locked
```

Palvelin käyttää stdio-siirtoyhteyttä ja odottaa asiakasta stdin-syötteessä. Cargo saattaa
tulostaa koontitietoja. Pysäytä se painamalla `Ctrl+C` .

## -3- Testaa esimerkki

Suorita aritmetiikka-, virallisen SDK-asiakkaan ja raakaprotokollan testit:

```bash
cargo test --locked
```

Asiakas käyttää `server/discover`, lähettää sitten version ja ominaisuudet kussakin
pyynnön `_meta`. Alustuskättelyä ei tarvita. Testeillä tarkistetaan myös
`resultType`, listausvälimuistin vihjeet ja yhteensopimattoman protokollaversion hylkääminen.

### Valmistele MCP Inspector 2.18.0

Alla olevissa komennoissa käytetään versiosta koottua CLI-työkalua
[virallisen Inspector 2.18.0:n lähdekoodista](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Jos vastaavaa npm-pakettia ei ole saatavilla rekisterissäsi, käännä se lähdekoodista.
Suorita seuraavat komennot erillisessä työkaluhakemistossa:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

Käytä PowerShellissä [lähdekoodista koontiohjetta](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ja aseta sitten `$env:INSPECTOR_CLI = $inspector`. Käytä `$env:INSPECTOR_CLI` sen sijasta
kuin `"$INSPECTOR_CLI"` alla ja korvaa jokainen lopussa oleva `\` takamerkillä.
Palaa Rust-esimerkin hakemistoon ennen Inspector-komentojen suorittamista.
Inspector suodattaa palvelimen ympäristömuuttujat. Jos Rust on asennettu vain nykyistä istuntoa varten, välitä
asennus, välitä edelleen `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, ja
`CARGO_TARGET_DIR` erikseen toistuvilla `-e KEY=VALUE` valitsimilla ennen `--`.

Inspector käynnistää oman palvelininstanssinsa, joten sinun ei tarvitse jättää vaiheen 2 palvelinta käyntiin.
vaiheesta 2 käynnissä.

Listaa työkalut suorittamalla:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Näet `add` työkalun, jolla on parametrit `a` ja `b` .

Kutsu työkalua suorittamalla:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Palautetun työkalusisällön pitäisi sisältää `3` ja ilmoittaa, ettei työkalussa ilmennyt virhettä.

Inspector näyttää työkalun sisällön, ei koko siirtoprotokollan kirjekuorta. Raakaprotokollan
testit tarkistavat erikseen `resultType: "complete"`. Valitsin
`--protocol-era modern` valitsee etsintään perustuvan protokollan.

## Mitä opit

Tarjoamaan tyypitetyn laskintyökalun stdio-yhteyden kautta ja löytämään sen
itsenäisellä MCP-pyynnöllä.

## Vianmääritys

Jos Inspector ei pysty käynnistämään palvelinta, tarkista, että Rust ja Cargo on asennettu
ja että komento `cargo build --locked` onnistuu tässä hakemistossa.

## Testaa ymmärrystäsi

Pitääkö vaiheen 2 palvelimen olla käynnissä? Ei. Näytetyt
Inspector-komennot käynnistävät oman palvelimensa.

## Yhteenveto

Inspector käynnistää palvelimen ja kutsuu sen yhteenlaskutyökalua stdio-yhteyden kautta.

## Seuraavaksi

Jatka oppaaseen [ensimmäisestä asiakkaastasi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->