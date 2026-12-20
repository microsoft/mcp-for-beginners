# Exemplu de calculator în Rust

Această lecție are ca țintă [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest exemplu opțional însoțește lecția [primului tău server](../../01-first-server/README.md)
și folosește SDK-ul oficial Rust `rmcp` 3.12.1.

Folosește Rust 1.100.1 (ediția 2024).

## Ce vei învăța

Rulează un calculator local și află cum raportează o împărțire invalidă.

## Cerințe preliminare

Parcurge lecția de mai sus despre primul server și folosește Rust 1.100.1. Inspector
necesită și Node.js.

Iată porțiunea de calculator din [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Instalare

Din `03-GettingStarted/samples/rust`, execută:

```bash
cargo build --locked
```

## Rulare

```bash
cargo run --locked
```

Serverul așteaptă un client pe stdin și păstrează stdout pentru mesajele de protocol.
Stdio este conexiunea standard de intrare și ieșire folosită de client.
Clienții includ versiunea protocolului și capabilitățile clientului în fiecare solicitare,
așadar nu este necesară o negociere inițială. Un client poate apela `server/discover`
mai întâi, pentru a afla ce acceptă serverul, sau poate trimite o solicitare obișnuită, precum
`tools/list` mai întâi; ambele variante sunt valide.

## Testare

```bash
cargo test --locked
```

Testele acoperă operațiile aritmetice, împărțirea la zero și un client oficial al SDK-ului care
descoperă serverul, enumeră instrumentele într-o ordine deterministă și apelează fiecare instrument.
Împărțirea la zero este o eroare a instrumentului (`isError: true`), nu un rezultat text reușit.

Pregătește CLI-ul Inspector 2.18.0 construit din sursă, urmând instrucțiunile pentru
[primul server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Pentru a inspecta un apel de instrument, rulează în modul de protocol modern:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

În PowerShell, folosește `$env:INSPECTOR_CLI` în loc de `"$INSPECTOR_CLI"` și
înlocuiește `\` de la final cu un backtick.
Rezultatul adunării ar trebui să conțină `5`.

## Ce ai învățat

Expune mai multe instrumente cu tipuri definite prin stdio și raportează explicit erorile de calcul.

## Verifică ce ai înțeles

Ce se întâmplă când divizorul este zero? Instrumentul returnează un rezultat de eroare.

## Depanare

Dacă serverul nu se construiește, verifică dacă Rust și Cargo sunt instalate și dacă
ai rulat comanda de construire în acest director.

## Rezumat

Serverul local expune instrumente aritmetice și respinge împărțirea la zero.

## Ce urmează

Continuă cu [primul tău client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->