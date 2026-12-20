# Skaičiuotuvo pavyzdys su Rust

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis pasirenkamas pavyzdys papildo pamoką [apie pirmąjį serverį](../../01-first-server/README.md)
ir naudoja oficialųjį Rust SDK `rmcp` 3.12.1.

Naudokite Rust 1.100.1 (2024 m. leidimą).

## Ko išmoksite

Paleisite vietinį skaičiuotuvą ir sužinosite, kaip jis praneša apie negaliojantį dalybos veiksmą.

## Būtinosios žinios

Peržiūrėkite pirmiau pateiktą pamoką apie pirmąjį serverį ir naudokite Rust 1.100.1. Inspector taip pat
reikalauja Node.js.

Štai skaičiuotuvo dalis iš [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Įdiegimas

Iš `03-GettingStarted/samples/rust`, paleiskite:

```bash
cargo build --locked
```

## Paleidimas

```bash
cargo run --locked
```

Serveris laukia kliento per stdin ir naudoja stdout protokolo pranešimams.
Stdio – kliento naudojamas standartinės įvesties ir standartinės išvesties ryšys.
Kiekvienoje užklausoje klientai nurodo protokolo versiją ir kliento galimybes,
todėl inicializavimo pasikeitimas nebūtinas. Klientas gali pirmiausia iškviesti `server/discover`
ir sužinoti, ką palaiko serveris, arba siųsti įprastą užklausą, pavyzdžiui,
`tools/list` pirmiausia; abu variantai galioja.

## Testavimas

```bash
cargo test --locked
```

Testai apima aritmetinius veiksmus, dalybą iš nulio ir oficialaus SDK klientą, kuris
aptinka serverį, pateikia įrankius deterministine tvarka ir iškviečia kiekvieną įrankį.
Dalyba iš nulio yra įrankio klaida (`isError: true`), o ne sėkmingas teksto rezultatas.

Paruoškite iš šaltinio sukompiliuotą Inspector 2.18.0 CLI, vadovaudamiesi
[pirmojo serverio instrukcijomis](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Norėdami peržiūrėti įrankio iškvietimą, paleiskite šiuolaikiniu protokolo režimu:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell aplinkoje naudokite `$env:INSPECTOR_CLI` vietoj `"$INSPECTOR_CLI"` ir
pabaigoje esantį `\` pakeiskite atgaliniu apostrofu.
Sudėties rezultatas turėtų apimti `5`.

## Ko išmokote

Per stdio pateikite kelis tipizuotus įrankius ir aiškiai praneškite apie skaičiavimo klaidas.

## Pasitikrinkite, ką išmokote

Kas nutinka, kai daliklis yra nulis? Įrankis pateikia klaidos rezultatą.

## Trikčių šalinimas

Jei serverio nepavyksta sukurti, patikrinkite, ar įdiegti Rust ir Cargo ir ar
sukūrimo komandą paleidote šiame kataloge.

## Santrauka

Vietinis serveris pateikia aritmetinius įrankius ir atmeta dalybą iš nulio.

## Kas toliau

Toliau pereikite prie [pirmojo kliento kūrimo](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->