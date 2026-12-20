# Server Rust con Streamable HTTP

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server calcolatrice Rust locale tramite Streamable HTTP.

## Cosa imparerai

Esporre e testare uno strumento di addizione tramite HTTP.

## Prerequisiti

Usa l'SDK ufficiale per Rust `rmcp` 3.12.1 e Node.js per Inspector.
Usa Rust 1.100.1 (edizione 2024).
Esegui i comandi seguenti da questa directory.
Consulta la [lezione su Streamable HTTP](../../../README.md).

## -1- Installa le dipendenze e compila il progetto

```bash
cargo build --locked
```

## -2- Esegui l'esempio

```bash
cargo run --locked
```

Il server è in ascolto su `http://127.0.0.1:8000` ed espone MCP tramite Streamable HTTP
all'indirizzo `/mcp`. Prepara l'Inspector CLI 2.18.0 compilato dai sorgenti come descritto nelle
[istruzioni del primo server](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
, quindi testalo in modalità protocollo moderna:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

La chiamata allo strumento restituisce testo `6` con `isError: false`. In PowerShell, usa
`$env:INSPECTOR_CLI` al posto di `"$INSPECTOR_CLI"` e sostituisci ogni
`\` finale con un backtick.

Questo è un esempio didattico locale e non autenticato, non una distribuzione per la produzione.
Si collega solo all'interfaccia di loopback e controlla l'header `Host` . Le richieste del browser con un header
`Origin` vengono rifiutate; i client da riga di comando senza `Origin` sono consentiti.

Ogni richiesta porta il proprio contesto di protocollo in `_meta` e l'header standard
`Mcp-Method` per le chiamate agli strumenti (`Mcp-Name` . Il server usa risposte)senza stato
, non una procedura di handshake di inizializzazione, ID di sessione o un flusso di eventi GET.

## -3- Testa l'esempio

```bash
cargo test --locked
```

I test si collegano a una porta di loopback non utilizzata ed esercitano l'individuazione, l'elenco e l'addizione
usando il client ufficiale per Rust e richieste HTTP grezze. Verificano i tipi dei risultati,
gli hint di cache dell'elenco, le versioni non supportate, le origini e gli host del browser rifiutati,
e l'assenza di un ID di sessione e di un endpoint GET.

## Cosa hai imparato

Esporre uno strumento calcolatrice tramite Streamable HTTP senza stato e con contesto per ogni richiesta.

## Risoluzione dei problemi

Se Inspector non riesce a connettersi, controlla che il server sia in esecuzione sulla porta 8000 e
che nessun altro processo stia usando la porta.

## Verifica la tua comprensione

Il server di loopback è una distribuzione per la produzione? No. Non autentica
i chiamanti ed è destinato all'apprendimento in locale.

## Riepilogo

Il server espone tramite HTTP uno strumento di addizione locale e non autenticato.

## Prossimamente

Continua con [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->