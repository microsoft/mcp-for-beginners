# Ukážková kalkulačka v Rust

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto voliteľná ukážka dopĺňa [lekciu o vašom prvom serveri](../../01-first-server/README.md)
a používa oficiálnu súpravu SDK pre Rust `rmcp` 3.12.1.

Použite Rust 1.100.1 (edíciu 2024).

## Čo sa naučíte

Spustíte lokálnu kalkulačku a zistíte, ako nahlási neplatné delenie.

## Predpoklady

Prejdite si vyššie uvedenú lekciu o prvom serveri a použite Rust 1.100.1. Inspector tiež
vyžaduje Node.js.

Tu je časť kalkulačky z [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Inštalácia

V adresári `03-GettingStarted/samples/rust`spustite:

```bash
cargo build --locked
```

## Spustenie

```bash
cargo run --locked
```

Server čaká na klienta na stdin a stdout ponecháva na správy protokolu.
Stdio je spojenie štandardného vstupu a štandardného výstupu, ktoré používa klient.
Klienti v každej požiadavke uvádzajú verziu protokolu a svoje funkcie,
preto nie je potrebné inicializačné podanie ruky. Klient môže zavolať `server/discover`
a najprv zistiť, čo server podporuje, alebo odoslať bežnú požiadavku, napríklad
`tools/list` ako prvú; obe možnosti sú platné.

## Testovanie

```bash
cargo test --locked
```

Testy pokrývajú aritmetiku, delenie nulou a oficiálneho klienta SDK, ktorý
objaví server, vypíše nástroje v deterministickom poradí a zavolá každý nástroj.
Delenie nulou je chyba nástroja (`isError: true`)a nie úspešný textový výsledok.

Pripravte CLI Inspector 2.18.0 zostavené zo zdrojového kódu podľa pokynov pre
[prvý server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Ak chcete skontrolovať volanie nástroja, spustite ho v modernom režime protokolu:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

V PowerShelli použite `$env:INSPECTOR_CLI` namiesto `"$INSPECTOR_CLI"` a
nahraďte koncové `\` spätným apostrofom.
Výsledok sčítania by mal obsahovať `5`.

## Čo ste sa naučili

Sprístupnite viacero typovaných nástrojov cez stdio a chyby výpočtu nahlasujte výslovne.

## Overte si svoje vedomosti

Čo sa stane, keď je deliteľ nula? Nástroj vráti výsledok s chybou.

## Riešenie problémov

Ak sa server nepodarí zostaviť, skontrolujte, či máte nainštalované Rust a Cargo a či
ste príkaz na zostavenie spustili v tomto adresári.

## Zhrnutie

Lokálny server sprístupňuje aritmetické nástroje a odmieta delenie nulou.

## Čo ďalej

Pokračujte s [prvým klientom](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->