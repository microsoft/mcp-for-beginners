# Esempio di calcolatrice in Rust

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo esempio facoltativo accompagna [il tuo primo server](../../01-first-server/README.md)
e usa l'SDK ufficiale di Rust `rmcp` 3.12.1.

Usa Rust 1.100.1 (edizione 2024).

## Cosa imparerai

Esegui una calcolatrice locale e scopri come segnala una divisione non valida.

## Prerequisiti

Ripassa la lezione sul primo server qui sopra e usa Rust 1.100.1. Inspector inoltre
richiede Node.js.

Ecco la parte della calcolatrice di [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Installazione

Da `03-GettingStarted/samples/rust`, esegui:

```bash
cargo build --locked
```

## Esecuzione

```bash
cargo run --locked
```

Il server attende un client su stdin e mantiene stdout riservato ai messaggi del protocollo.
Stdio è la connessione standard di input e output usata dal client.
I client includono la versione del protocollo e le capacità del client in ogni richiesta,
quindi non è necessario alcun handshake di inizializzazione. Un client può chiamare `server/discover`
per prima cosa per scoprire le funzionalità supportate dal server, oppure inviare una richiesta ordinaria come
`tools/list` per prima cosa; entrambe le opzioni sono valide.

## Test

```bash
cargo test --locked
```

I test coprono le operazioni aritmetiche, la divisione per zero e un client dell'SDK ufficiale che
individua il server, elenca gli strumenti in ordine deterministico e chiama ogni strumento.
La divisione per zero è un errore dello strumento (`isError: true`), non un risultato testuale riuscito.

Prepara l'Inspector CLI 2.18.0 compilato dai sorgenti seguendo le
[istruzioni per il primo server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Per ispezionare una chiamata a uno strumento, esegui in modalità protocollo moderna:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

In PowerShell, usa `$env:INSPECTOR_CLI` al posto di `"$INSPECTOR_CLI"` e
sostituisci il `\` finale con un accento grave.
Il risultato dell'addizione dovrebbe contenere `5`.

## Cosa hai imparato

Esponi più strumenti tipizzati tramite stdio e segnala esplicitamente gli errori di calcolo.

## Verifica la tua comprensione

Cosa succede quando il divisore è zero? Lo strumento restituisce un risultato di errore.

## Risoluzione dei problemi

Se il server non viene compilato, verifica che Rust e Cargo siano installati e che
tu abbia eseguito il comando di compilazione in questa directory.

## Riepilogo

Il server locale espone strumenti aritmetici e rifiuta la divisione per zero.

## Prossimi passi

Prosegui con [il tuo primo client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->