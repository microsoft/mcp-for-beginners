# Rust-rekenvoorbeeld

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit optionele voorbeeld hoort bij [je eerste server](../../01-first-server/README.md)
en gebruikt de officiële Rust-SDK `rmcp` 3.12.1.

Gebruik Rust 1.100.1 (editie 2024).

## Wat je leert

Een lokale rekenmachine uitvoeren en herkennen hoe deze een ongeldige deling meldt.

## Vereisten

Bekijk de bovenstaande les over de eerste server en gebruik Rust 1.100.1. Inspector
vereist ook Node.js.

Hier is het rekenmachinegedeelte van [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Installeren

Voer vanuit `03-GettingStarted/samples/rust`, uit:

```bash
cargo build --locked
```

## Uitvoeren

```bash
cargo run --locked
```

De server wacht op een client via stdin en gebruikt stdout voor protocolberichten.
Stdio is de verbinding via standaardinvoer en standaarduitvoer die door de client wordt gebruikt.
Clients nemen de protocolversie en clientmogelijkheden op in elk verzoek,
dus is er geen initialisatiehandshake nodig. Een client kan `server/discover`
eerst aanroepen om te ontdekken wat de server ondersteunt, of een gewoon verzoek sturen, zoals
`tools/list` eerst; beide zijn geldig.

## Testen

```bash
cargo test --locked
```

De tests omvatten rekenkundige bewerkingen, delen door nul en een officiële SDK-client die
de server ontdekt, tools in een deterministische volgorde weergeeft en elke tool aanroept.
Delen door nul is een toolfout (`isError: true`), geen geslaagd tekstresultaat.

Bereid de vanuit de broncode gebouwde Inspector 2.18.0 CLI voor volgens de
[instructies voor de eerste server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Om een toolaanroep te inspecteren, voer je deze uit in de moderne protocolmodus:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Gebruik in PowerShell `$env:INSPECTOR_CLI` in plaats van `"$INSPECTOR_CLI"` en
vervang de afsluitende `\` door een backtick.
In het resultaat van de optelling moet `5`.

## Wat je hebt geleerd

Bied meerdere getypeerde tools aan via stdio en meld rekenfouten expliciet.

## Controleer of je het hebt begrepen

Wat gebeurt er als de deler nul is? De tool retourneert een foutresultaat.

## Problemen oplossen

Als de server niet wordt gebouwd, controleer dan of Rust en Cargo zijn geïnstalleerd en of
je de buildopdracht in deze map hebt uitgevoerd.

## Samenvatting

De lokale server biedt rekentools aan en weigert deling door nul.

## Volgende stappen

Ga verder met [je eerste client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->