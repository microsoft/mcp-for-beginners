# Rust-kalkulátorminta

Ez a lecke a [MCP specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez az opcionális minta kiegészíti [az első szerveredről szóló leckét](../../01-first-server/README.md)
és a hivatalos Rust SDK-t használja `rmcp` 3.12.1.

Használd a Rust 1.100.1-et (a 2024-es kiadással).

## Amit megtanulsz

Futtass egy helyi kalkulátort, és nézd meg, hogyan jelzi az érvénytelen osztást.

## Előfeltételek

Nézd át fent az első szerverről szóló leckét, és használd a Rust 1.100.1-et. Az Inspectorhoz is
Node.js szükséges.

Íme a [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Telepítés

A `03-GettingStarted/samples/rust`, futtasd:

```bash
cargo build --locked
```

## Futtatás

```bash
cargo run --locked
```

A szerver a szabványos bemeneten várja az ügyfelet, a szabványos kimenetet pedig protokollüzenetek számára tartja fenn.
A stdio az ügyfél által használt szabványos bemeneti és szabványos kimeneti kapcsolat.
Az ügyfelek minden kérésben megadják a protokoll verzióját és az ügyfél képességeit,
így nincs szükség inicializálási kézfogásra. Az ügyfél meghívhatja a `server/discover`
műveletet először, hogy megtudja, mit támogat a szerver, vagy küldhet egy szokásos kérést, például
`tools/list` műveletet először; mindkettő érvényes.

## Tesztelés

```bash
cargo test --locked
```

A tesztek lefedik a számtani műveleteket, a nullával való osztást, valamint egy hivatalos SDK-ügyfelet, amely
felderíti a szervert, determinisztikus sorrendben felsorolja az eszközöket, és mindegyiket meghívja.
A nullával való osztás eszközhiba (`isError: true`), nem pedig sikeres szöveges eredmény.

Készítsd elő a forrásból fordított Inspector 2.18.0 CLI-t az
[első szerverre vonatkozó útmutató szerint](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Egy eszközhívás megvizsgálásához futtasd modern protokollmódban:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShellben a `$env:INSPECTOR_CLI` helyett használd a `"$INSPECTOR_CLI"` és a
záró `\` karakterrel helyettesítsd.
Az összeadás eredményének tartalmaznia kell `5`.

## Amit megtanultál

Tegyél elérhetővé több, típusozott eszközt stdio-n keresztül, és jelezd egyértelműen a számítási hibákat.

## Ellenőrizd a tudásod

Mi történik, ha az osztó nulla? Az eszköz hibaeredményt ad vissza.

## Hibaelhárítás

Ha a szerver nem fordul le, ellenőrizd, hogy telepítve van-e a Rust és a Cargo, és hogy
ebben a könyvtárban futtattad-e a build parancsot.

## Összefoglalás

A helyi szerver számtani eszközöket tesz elérhetővé, és elutasítja a nullával való osztást.

## Mi következik

Folytasd az [első klienseddel](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->