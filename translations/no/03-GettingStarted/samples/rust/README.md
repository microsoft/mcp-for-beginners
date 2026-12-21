# Rust-eksempel på kalkulator

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette valgfrie eksemplet følger [din første server](../../01-first-server/README.md)
og bruker den offisielle Rust-SDK-en `rmcp` 3.12.1.

Bruk Rust 1.100.1 (utgave 2024).

## Dette lærer du

Kjør en lokal kalkulator og se hvordan den rapporterer ugyldig divisjon.

## Forutsetninger

Gå gjennom leksjonen om den første serveren ovenfor, og bruk Rust 1.100.1. Inspector
krever også Node.js.

Her er kalkulatordelen av [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Installer

Fra `03-GettingStarted/samples/rust`, kjør:

```bash
cargo build --locked
```

## Kjør

```bash
cargo run --locked
```

Serveren venter på en klient på stdin og bruker stdout til protokollmeldinger.
Stdio er tilkoblingen for standard inndata og standard utdata som klienten bruker.
Klienter inkluderer protokollversjonen og klientens funksjoner i hver forespørsel,
så det er ikke nødvendig med et initialiseringshåndtrykk. En klient kan kalle `server/discover`
først for å finne ut hva serveren støtter, eller sende en vanlig forespørsel som
`tools/list` først; begge deler er gyldig.

## Test

```bash
cargo test --locked
```

Testene dekker aritmetikk, divisjon med null og en offisiell SDK-klient som
oppdager serveren, viser verktøyene i en deterministisk rekkefølge og kaller hvert verktøy.
Divisjon med null er en verktøyfeil (`isError: true`), ikke et vellykket tekstresultat.

Klargjør den kildebygde Inspector 2.18.0 CLI-en ved hjelp av
[instruksjonene for den første serveren](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Kjør i moderne protokollmodus for å inspisere et verktøykall:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

I PowerShell bruker du `$env:INSPECTOR_CLI` i stedet for `"$INSPECTOR_CLI"` og
bytter ut den avsluttende `\` med en backtick.
Resultatet av addisjon skal inneholde `5`.

## Dette har du lært

Eksponer flere typede verktøy via stdio, og rapporter beregningsfeil eksplisitt.

## Sjekk hva du har forstått

Hva skjer når divisoren er null? Verktøyet returnerer et feilresultat.

## Feilsøking

Hvis serveren ikke bygges, kontroller at Rust og Cargo er installert, og at
du kjørte byggekommandoen i denne katalogen.

## Sammendrag

Den lokale serveren eksponerer aritmetikkverktøy og avviser divisjon med null.

## Neste steg

Fortsett med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->