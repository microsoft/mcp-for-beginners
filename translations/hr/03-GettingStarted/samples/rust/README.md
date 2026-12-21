# Primjer kalkulatora u Rustu

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj neobavezni primjer prati [vaš prvi poslužitelj](../../01-first-server/README.md)
i koristi službeni Rust SDK `rmcp` 3.12.1.

Upotrijebite Rust 1.100.1 (izdanje 2024).

## Što ćete naučiti

Pokrenite lokalni kalkulator i utvrdite kako prijavljuje nevažeće dijeljenje.

## Preduvjeti

Pregledajte prethodnu lekciju o prvom poslužitelju i upotrijebite Rust 1.100.1. Inspector također
zahtijeva Node.js.

Evo dijela kalkulatora iz [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Instalacija

U `03-GettingStarted/samples/rust`, pokrenite:

```bash
cargo build --locked
```

## Pokretanje

```bash
cargo run --locked
```

Poslužitelj čeka klijenta na stdin-u, a stdout čuva za poruke protokola.
Stdio je veza standardnog ulaza i standardnog izlaza koju koristi klijent.
Klijenti u svaki zahtjev uključuju verziju protokola i mogućnosti klijenta,
pa rukovanje za inicijalizaciju nije potrebno. Klijent može najprije pozvati `server/discover`
da bi saznao što poslužitelj podržava ili poslati običan zahtjev, primjerice
`tools/list` najprije; oba su načina valjana.

## Testiranje

```bash
cargo test --locked
```

Testovi obuhvaćaju aritmetiku, dijeljenje s nulom i klijenta službenog SDK-a koji
otkriva poslužitelj, ispisuje alate determinističkim redoslijedom i poziva svaki alat.
Dijeljenje s nulom pogreška je alata (`isError: true`), a ne uspješan tekstualni rezultat.

Pripremite CLI programa Inspector 2.18.0, izgrađenog iz izvornog koda, prema uputama za
[prvi poslužitelj](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Da biste pregledali poziv alata, pokrenite ga u modernom načinu rada protokola:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

U PowerShellu upotrijebite `$env:INSPECTOR_CLI` umjesto `"$INSPECTOR_CLI"` i
završni `\` zamijenite obrnutim apostrofom.
Rezultat zbrajanja trebao bi sadržavati `5`.

## Što ste naučili

Izložite više tipiziranih alata putem stdio veze i izričito prijavite pogreške u izračunu.

## Provjerite svoje razumijevanje

Što se događa kada je djelitelj nula? Alat vraća rezultat s pogreškom.

## Otklanjanje poteškoća

Ako se poslužitelj ne izgradi, provjerite jesu li Rust i Cargo instalirani i jeste li
pokrenuli naredbu za izgradnju u ovom direktoriju.

## Sažetak

Lokalni poslužitelj izlaže aritmetičke alate i odbija dijeljenje s nulom.

## Što slijedi

Nastavite s lekcijom [o vašem prvom klijentu](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->