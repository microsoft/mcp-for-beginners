# Rust-kalkylatorexempel

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här valfria exemplet kompletterar [din första server](../../01-first-server/README.md)
och använder den officiella Rust-SDK:n `rmcp` 3.12.1.

Använd Rust 1.100.1 (utgåva 2024).

## Vad du får lära dig

Kör en lokal kalkylator och ta reda på hur den rapporterar en ogiltig division.

## Förkunskaper

Läs igenom lektionen om den första servern ovan och använd Rust 1.100.1. Inspector
kräver också Node.js.

Här är kalkylatordelen av [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Installera

Från `03-GettingStarted/samples/rust`kör du:

```bash
cargo build --locked
```

## Kör

```bash
cargo run --locked
```

Servern väntar på en klient via stdin och använder stdout för protokollmeddelanden.
Stdio är anslutningen via standardindata och standardutdata som klienten använder.
Klienter inkluderar protokollversionen och klientfunktionerna i varje begäran,
så någon initieringshandskakning behövs inte. En klient kan anropa `server/discover`
först för att ta reda på vad servern stöder, eller skicka en vanlig begäran, till exempel
`tools/list` först; båda är giltiga.

## Testa

```bash
cargo test --locked
```

Testerna omfattar aritmetik, division med noll och en officiell SDK-klient som
hittar servern, listar verktygen i deterministisk ordning och anropar varje verktyg.
Division med noll är ett verktygsfel (`isError: true`), inte ett lyckat textresultat.

Förbered den från källkod byggda Inspector 2.18.0 CLI med hjälp av
[instruktionerna för den första servern](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Om du vill granska ett verktygsanrop kör du i modernt protokolläge:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

I PowerShell använder du `$env:INSPECTOR_CLI` i stället för `"$INSPECTOR_CLI"` och
ersätter det avslutande `\` med en grav accent.
Resultatet av additionen ska innehålla `5`.

## Det här har du lärt dig

Exponera flera typade verktyg via stdio och rapportera beräkningsfel uttryckligen.

## Kontrollera dina kunskaper

Vad händer när divisorn är noll? Verktyget returnerar ett felsvar.

## Felsökning

Om servern inte går att bygga kontrollerar du att Rust och Cargo är installerade och att
du körde byggkommandot i den här katalogen.

## Sammanfattning

Den lokala servern exponerar aritmetikverktyg och avvisar division med noll.

## Nästa steg

Fortsätt med [din första klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->