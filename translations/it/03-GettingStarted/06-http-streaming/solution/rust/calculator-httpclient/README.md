# Client Rust per Streamable HTTP

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un client Rust con un server calcolatrice locale separato.

## Cosa imparerai

A individuare e chiamare uno strumento MCP tramite Streamable HTTP.

## Prerequisiti

Usa l'SDK Rust ufficiale `rmcp` 3.12.1 e un clone completo del repository che contenga
il server nella directory adiacente.
Usa Rust 1.100.1 (edizione 2024).
Consulta la [lezione su Streamable HTTP](../../../README.md).

## -1- Esegui il server Streamable HTTP

Da questa directory del client, apri un terminale ed esegui:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Lascia aperto il terminale del server. Apri un altro terminale in questa directory del client
per i passaggi successivi.

## -2- Installa le dipendenze e compila il progetto

```bash
cargo build --locked
```

## -3- Esegui l'esempio

```bash
cargo run --locked
```

Il client elenca lo strumento `add` e riporta `Result: 5`. Altri dettagli sull'individuazione
dipendono dal server.

L'endpoint predefinito è `http://127.0.0.1:8000/mcp`. Per scegliere un altro server
locale, passa il relativo URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Il client seleziona esplicitamente la modalità di individuazione. L'SDK invia la versione del protocollo
e le funzionalità del client in ogni richiesta tramite l'intestazione `_meta`, oltre alle intestazioni standard
`Mcp-Method` e `Mcp-Name` . Non viene utilizzato alcun handshake di inizializzazione né ID di sessione
.

## -4- Verifica l'esempio

```bash
cargo test --locked
```

Il test esegue questo client con una fixture loopback e verifica i metadati
e le intestazioni effettivi delle richieste, l'individuazione, l'elenco e l'addizione.

## Cosa hai imparato

A individuare e chiamare strumenti tramite Streamable HTTP senza stato.

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server nella directory adiacente sia in esecuzione all'URL
fornito al client e che la porta non sia occupata da un altro processo.

## Verifica la tua comprensione

Il client HTTP avvia il server? No. Avvia il server in un terminale separato
prima di eseguire il client.

## Riepilogo

Il client individua e chiama un server calcolatrice tramite HTTP.

## Prossimi passi

Continua con [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->