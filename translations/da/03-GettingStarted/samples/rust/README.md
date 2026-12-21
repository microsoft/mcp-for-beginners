# Rust-regner-eksempel

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette valgfrie eksempel ledsager [din første server](../../01-first-server/README.md)
og bruger det officielle Rust-SDK `rmcp` 3.12.1.

Brug Rust 1.100.1 (udgave 2024).

## Det lærer du

Kør en lokal lommeregner, og se, hvordan den rapporterer en ugyldig division.

## Forudsætninger

Gennemgå lektionen om den første server ovenfor, og brug Rust 1.100.1. Inspector
kræver også Node.js.

Her er lommeregnerdelen af [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

Fra `03-GettingStarted/samples/rust`, kør:

```bash
cargo build --locked
```

## Kør

```bash
cargo run --locked
```

Serveren venter på en klient via stdin og bruger stdout til protokolmeddelelser.
Stdio er forbindelsen via standardinput og standardoutput, som klienten bruger.
Klienter inkluderer protokolversionen og klientfunktionerne i hver anmodning,
så et initialiseringshåndtryk ikke er nødvendigt. En klient kan kalde `server/discover`
først for at finde ud af, hvad serveren understøtter, eller sende en almindelig anmodning som
`tools/list` først; begge dele er gyldige.

## Test

```bash
cargo test --locked
```

Testene dækker aritmetik, division med nul og en officiel SDK-klient, der
finder serveren, viser værktøjer i deterministisk rækkefølge og kalder hvert værktøj.
Division med nul er en værktøjsfejl (`isError: true`), ikke et vellykket tekstresultat.

Klargør den kildebyggede Inspector 2.18.0 CLI ved hjælp af
[instruktionerne til den første server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
For at inspicere et værktøjskald skal du køre i moderne protokoltilstand:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

I PowerShell skal du bruge `$env:INSPECTOR_CLI` i stedet for `"$INSPECTOR_CLI"` og
udskift det afsluttende `\` med et backtick.
Tilføjelsesresultatet bør indeholde `5`.

## Det har du lært

Eksponér flere typede værktøjer via stdio, og rapportér beregningsfejl eksplicit.

## Kontrollér din forståelse

Hvad sker der, når divisoren er nul? Værktøjet returnerer et fejlresultat.

## Fejlfinding

Hvis serveren ikke kan bygges, skal du kontrollere, at Rust og Cargo er installeret, og at
du kørte build-kommandoen i denne mappe.

## Resumé

Den lokale server eksponerer aritmetiske værktøjer og afviser division med nul.

## Hvad er det næste

Fortsæt med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->