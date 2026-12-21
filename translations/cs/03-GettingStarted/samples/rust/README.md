# Ukázková kalkulačka v Rustu

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato volitelná ukázka doplňuje lekci [vašeho prvního serveru](../../01-first-server/README.md)
a používá oficiální SDK pro Rust `rmcp` 3.12.1.

Použijte Rust 1.100.1 (edici 2024).

## Co se naučíte

Spusťte místní kalkulačku a zjistěte, jak oznamuje neplatné dělení.

## Předpoklady

Projděte si výše uvedenou lekci o prvním serveru a použijte Rust 1.100.1. Inspector také
vyžaduje Node.js.

Zde je část s kalkulačkou z [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Instalace

V `03-GettingStarted/samples/rust`, spusťte:

```bash
cargo build --locked
```

## Spuštění

```bash
cargo run --locked
```

Server čeká na klienta na stdin a stdout používá pro zprávy protokolu.
Stdio je připojení přes standardní vstup a standardní výstup, které používá klient.
Klienti do každého požadavku zahrnují verzi protokolu a své schopnosti,
takže není potřeba inicializační handshake. Klient může zavolat `server/discover`
nejprve, aby zjistil, co server podporuje, nebo odeslat běžný požadavek, například
`tools/list` nejprve; obojí je platné.

## Testování

```bash
cargo test --locked
```

Testy pokrývají aritmetiku, dělení nulou a klienta používajícího oficiální SDK, který
vyhledá server, vypíše nástroje v deterministickém pořadí a zavolá každý z nich.
Dělení nulou je chyba nástroje (`isError: true`), nikoli úspěšný textový výsledek.

Připravte CLI Inspector 2.18.0 sestavené ze zdrojových kódů podle pokynů pro
[první server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Chcete-li prozkoumat volání nástroje, spusťte jej v moderním režimu protokolu:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

V PowerShellu použijte `$env:INSPECTOR_CLI` místo `"$INSPECTOR_CLI"` a
nahraďte závěrečné `\` zpětným apostrofem.
Výsledek sčítání by měl obsahovat `5`.

## Co jste se naučili

Zpřístupněte přes stdio několik typovaných nástrojů a výslovně oznamujte chyby výpočtu.

## Ověřte si, co jste se naučili

Co se stane, když je dělitel nula? Nástroj vrátí chybový výsledek.

## Řešení problémů

Pokud se server nepodaří sestavit, zkontrolujte, zda jsou nainstalované Rust a Cargo a zda
jste příkaz pro sestavení spustili v tomto adresáři.

## Shrnutí

Místní server zpřístupňuje aritmetické nástroje a odmítá dělení nulou.

## Co dál

Pokračujte [prvním klientem](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->