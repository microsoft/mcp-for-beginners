# Primer kalkulatorja v Rustu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta izbirni primer dopolnjuje [vaš prvi strežnik](../../01-first-server/README.md)
in uporablja uradni Rust SDK `rmcp` 3.12.1.

Uporabite Rust 1.100.1 (izdajo 2024).

## Kaj se boste naučili

Zaženite lokalni kalkulator in ugotovite, kako sporoči neveljavno deljenje.

## Predpogoji

Preglejte zgornjo lekcijo o prvem strežniku in uporabite Rust 1.100.1. Inspector tudi
zahteva Node.js.

Tukaj je del kalkulatorja iz [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Namestitev

V `03-GettingStarted/samples/rust`, zaženite:

```bash
cargo build --locked
```

## Zagon

```bash
cargo run --locked
```

Strežnik čaka na odjemalca na stdin in za protokolarna sporočila uporablja stdout.
Stdio je povezava prek standardnega vhoda in standardnega izhoda, ki jo uporablja odjemalec.
Odjemalci v vsako zahtevo vključijo različico protokola in zmožnosti odjemalca,
zato inicializacijsko rokovanje ni potrebno. Odjemalec lahko najprej pokliče `server/discover`
da izve, kaj strežnik podpira, ali pošlje običajno zahtevo, kot je
`tools/list` najprej; oboje je veljavno.

## Preizkus

```bash
cargo test --locked
```

Preizkusi zajemajo aritmetiko, deljenje z nič in uradnega odjemalca SDK-ja, ki
odkrije strežnik, izpiše orodja v determinističnem vrstnem redu in pokliče vsa orodja.
Deljenje z nič je napaka orodja (`isError: true`), ne pa uspešen besedilni rezultat.

Pripravite CLI Inspector 2.18.0, zgrajen iz izvorne kode, po
[navodilih za prvi strežnik](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Če želite pregledati klic orodja, zaženite v sodobnem protokolnem načinu:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

V PowerShellu uporabite `$env:INSPECTOR_CLI` namesto `"$INSPECTOR_CLI"` in
zamenjajte končni `\` z znakom backtick.
Rezultat seštevanja mora vsebovati `5`.

## Kaj ste se naučili

Prek stdio ponudite več orodij z določenimi tipi in izrecno sporočajte napake pri izračunu.

## Preverite svoje razumevanje

Kaj se zgodi, ko je delitelj enak nič? Orodje vrne rezultat z napako.

## Odpravljanje težav

Če strežnika ni mogoče zgraditi, preverite, ali sta nameščena Rust in Cargo ter ali
ste ukaz za gradnjo zagnali v tem imeniku.

## Povzetek

Lokalni strežnik ponuja aritmetična orodja in zavrne deljenje z nič.

## Kaj sledi

Nadaljujte z [svojim prvim odjemalcem](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->