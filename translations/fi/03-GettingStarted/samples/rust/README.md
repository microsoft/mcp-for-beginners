# Rust-laskinesimerkki

Tämä oppitunti perustuu [MCP-määrittelyyn 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä valinnainen esimerkki täydentää oppituntia [ensimmäisestä palvelimestasi](../../01-first-server/README.md)
ja käyttää virallista Rust SDK:ta `rmcp` 3.12.1.

Käytä Rust 1.100.1:tä (versiota 2024).

## Mitä opit

Suorita paikallinen laskin ja selvitä, miten se ilmoittaa virheellisestä jakolaskusta.

## Edellytykset

Tutustu yllä olevaan ensimmäisen palvelimen oppituntiin ja käytä Rust 1.100.1:tä. Inspector myös
vaatii Node.js:n.

Tässä on laskimen osa tiedostosta [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Asennus

Siirry hakemistoon `03-GettingStarted/samples/rust`, ja suorita:

```bash
cargo build --locked
```

## Suorita

```bash
cargo run --locked
```

Palvelin odottaa asiakasta stdin-syötteessä ja varaa stdout-tulosteen protokollaviesteille.
Stdio on asiakkaan käyttämä standardisyötteen ja -tulosteen muodostama yhteys.
Asiakkaat sisällyttävät kuhunkin pyyntöön protokollaversion ja asiakkaan ominaisuudet,
joten alustusvaiheen kättelyä ei tarvita. Asiakas voi kutsua `server/discover`
ensin saadakseen selville, mitä palvelin tukee, tai lähettää tavallisen pyynnön, kuten
`tools/list` ensin; molemmat ovat kelvollisia.

## Testaa

```bash
cargo test --locked
```

Testit kattavat laskutoimitukset, nollalla jakamisen sekä virallisen SDK-asiakasohjelman, joka
löytää palvelimen, luettelee työkalut deterministisessä järjestyksessä ja kutsuu jokaista työkalua.
Nollalla jakaminen aiheuttaa työkalussa virheen (`isError: true`), ei onnistunutta tekstimuotoista tulosta.

Valmistele lähdekoodista käännetty Inspector 2.18.0 -CLI noudattamalla
[ensimmäisen palvelimen ohjeita](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Tarkastele työkalukutsua suorittamalla se modernissa protokollatilassa:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Käytä PowerShellissä `$env:INSPECTOR_CLI` sen sijasta `"$INSPECTOR_CLI"` ja
korvaa lopussa oleva `\` takamerkillä.
Yhteenlaskun tuloksen pitäisi sisältää `5`.

## Mitä opit

Tarjoa useita tyypitettyjä työkaluja stdion kautta ja ilmoita laskentavirheistä selkeästi.

## Testaa ymmärryksesi

Mitä tapahtuu, kun jakaja on nolla? Työkalu palauttaa virhetuloksen.

## Vianmääritys

Jos palvelimen kääntäminen epäonnistuu, tarkista, että Rust ja Cargo on asennettu ja että
suoritit käännöskomennon tässä hakemistossa.

## Yhteenveto

Paikallinen palvelin tarjoaa aritmeettisia työkaluja ja hylkää nollalla jakamisen.

## Seuraavaksi

Jatka oppaaseen [ensimmäisestä asiakasohjelmastasi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->