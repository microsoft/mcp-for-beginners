# Client della calcolatrice Rust

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo esempio usa l'SDK ufficiale per Rust `rmcp` 3.12.1.

Esegui un client che avvia un server locale della calcolatrice Rust.

## Cosa imparerai

Individuare il server e chiamare il suo strumento di addizione tramite stdio.

## Prerequisiti

Usa Rust 1.100.1 (edizione 2024). Questo client avvia il
[primo server Rust](../../../01-first-server/solution/rust/README.md) con
`cargo run --quiet --locked`; non è necessaria alcuna installazione di .NET.
Usa un clone completo del repository ed esegui i comandi da questa directory.
Consulta la [prima lezione sui client](../../README.md).

## -1- Installa le dipendenze e compila il progetto

```bash
cargo build --locked
```

## -2- Esegui l'esempio

```bash
cargo run --locked
```

Non è necessario avviare il server manualmente. Il client elenca lo `add` strumento
e segnala `Result: 5`; i log del server vengono visualizzati anche su stderr. Altri dettagli relativi all'individuazione
dipendono dal server.

Il client seleziona esplicitamente la modalità di individuazione anziché la modalità legacy di
inizializzazione dell'SDK. Ogni richiesta include la propria versione e le funzionalità del client;
il server rifiuta le versioni non supportate.

## -3- Verifica l'esempio

```bash
cargo test --locked
```

Il test rapido avvia questo client, che individua il vero server Rust ed elenca
i suoi strumenti e chiama `add`.

## Cosa hai imparato

Avviare un server in un processo figlio e usare l'individuazione, l'elenco degli strumenti e le chiamate agli strumenti
tramite stdio.

## Risoluzione dei problemi

Se il client non riesce ad avviare il server, verifica che Rust e Cargo siano disponibili
e che la soluzione del primo server collegata sia presente nel clone del repository.

## Verifica la tua comprensione

Devi avviare il server separatamente? No. Il client lo avvia come processo
figlio.

## Riepilogo

Il client avvia un server Rust e chiama il suo strumento di addizione.

## Prossimi passi

Continua con la [lezione sul client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->