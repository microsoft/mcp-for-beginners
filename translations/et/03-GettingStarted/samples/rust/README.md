# Rusti kalkulaatori näidis

See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See valikuline näidis täiendab [teie esimest serverit](../../01-first-server/README.md)
ja kasutab ametlikku Rusti SDK-d `rmcp` 3.12.1.

Kasutage Rusti 1.100.1 (2024. aasta väljaannet).

## Mida õpite

Käivitage kohalik kalkulaator ja tehke kindlaks, kuidas see vigasest jagamisest teatab.

## Eeltingimused

Vaadake üle ülaltoodud esimese serveri õppetund ja kasutage Rusti 1.100.1. Inspector
nõuab ka Node.js-i.

Siin on kalkulaatori osa failist [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Paigaldamine

Liikuge kataloogi `03-GettingStarted/samples/rust`ja käivitage:

```bash
cargo build --locked
```

## Käivitamine

```bash
cargo run --locked
```

Server ootab klienti stdin-i kaudu ja kasutab stdout-i protokollisõnumite jaoks.
Stdio on kliendi kasutatav standardse sisendi ja standardväljundi ühendus.
Kliendid lisavad igasse päringusse protokolli versiooni ja kliendi võimalused,
seega pole lähtestamise käepigistust vaja. Klient võib esmalt kutsuda `server/discover`
et teada saada, mida server toetab, või saata tavalise päringu, näiteks
`tools/list` esmalt; mõlemad variandid sobivad.

## Testimine

```bash
cargo test --locked
```

Testid hõlmavad aritmeetikat, nulliga jagamist ja ametlikku SDK klienti, mis
avastab serveri, loetleb tööriistad kindlas järjekorras ja kutsub kõiki tööriistu.
Nulliga jagamine on tööriistaviga (`isError: true`), mitte edukas tekstiline tulemus.

Valmistage lähtekoodist koostatud Inspector 2.18.0 CLI ette, järgides
[esimese serveri juhiseid](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Tööriistakutse kontrollimiseks käivitage tänapäevases protokollirežiimis:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShellis kasutage `$env:INSPECTOR_CLI` asemel `"$INSPECTOR_CLI"` ja
asendage lõpus olev `\` tagasikriipsuga.
Liitmise tulemus peaks sisaldama `5`.

## Mida õppisite

Tehke stdio kaudu kättesaadavaks mitu tüübistatud tööriista ja teatage arvutusvigadest selgesõnaliselt.

## Kontrolli oma arusaamist

Mis juhtub, kui jagaja on null? Tööriist tagastab veatulemuse.

## Tõrkeotsing

Kui serveri ehitamine ebaõnnestub, kontrollige, kas Rust ja Cargo on installitud ning kas
käivitasite ehituskäsu selles kataloogis.

## Kokkuvõte

Kohalik server pakub aritmeetikatööriistu ja lükkab nulliga jagamise tagasi.

## Järgmisena

Jätkake teemaga [teie esimene klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->