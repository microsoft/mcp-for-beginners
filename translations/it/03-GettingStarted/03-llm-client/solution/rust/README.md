# Esecuzione di questo esempio

Questa lezione è destinata a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo esempio usa l'SDK ufficiale Rust `rmcp` 3.12.1.

Esegui un client che connette un modello a un server calcolatrice locale.

## Cosa imparerai

Consenti a un modello di selezionare uno strumento e di restituirne il risultato per una risposta finale.

## Prerequisiti

Usa Rust 1.100.1 (edizione 2024); consulta la [guida ufficiale all'installazione](https://www.rust-lang.org/tools/install).
Usa un clone completo del repository che includa il server Rust adiacente e un deployment di modello Microsoft
Foundry. Esegui i comandi da questa directory. Le richieste al provider
possono comportare costi.
Il prompt aritmetico predefinito e le definizioni degli strumenti vengono inviati al provider, così come
il risultato dello strumento quando il modello ne seleziona uno. Se modifichi il prompt, usa esempi
che non contengano dati sensibili.

Il client chiama un modello Microsoft Foundry distribuito tramite l'endpoint Azure OpenAI
v1.

> [!NOTE]
> Il valore passato come `model` è il nome del deployment Foundry, non necessariamente
> il nome del modello sottostante.

## -0- Configura Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Compila l'esempio

```bash
cargo build --locked
```

## -2- Esegui l'esempio

```bash
cargo run --locked
```

Il client avvia il server MCP della calcolatrice da `01-first-server/solution/rust`
stesso (con `cargo run`)e recupera l'elenco degli strumenti, quindi chiede al modello distribuito di
sommare due numeri. Se il modello seleziona `add`, il client mostra il nome e gli argomenti proposti
per l'approvazione. Inserisci `y` per eseguire
la chiamata; qualsiasi altra risposta, o l'esecuzione senza un terminale interattivo, la rifiuta. L'approvazione non garantisce che uno strumento sia sicuro. Se la chiamata viene approvata, il client
invia il risultato al modello e stampa la risposta finale. La formulazione e il comportamento del modello
possono variare. L'output potrebbe essere simile a:
Il client usa

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

per la connessione MCP `server/discover` senza una stretta di mano di inizializzazione.
L'SDK allega la versione e le funzionalità del client a ogni richiesta.

## -3- Esegui i test senza credenziali cloud

```bash
cargo test --locked
```

Il test usa una simulazione locale dell'endpoint del modello e il server MCP Rust reale.
Verifica che uno strumento selezionato dal modello venga rifiutato quando l'input non è interattivo.
Viene testato anche l'helper di approvazione con risposte di approvazione, rifiuto e vuote.
Non chiama Azure e non richiede una chiave. Un'esecuzione live di Foundry
richiede un deployment e credenziali personali.

## Cosa hai imparato

Converti gli schemi degli strumenti MCP in definizioni di funzioni del modello e restituisci i risultati degli strumenti al modello.

## Risoluzione dei problemi

Se il server non si avvia, verifica che il clone completo includa il server Rust
adiacente. In caso di errori del provider, controlla l'endpoint, il deployment e la chiave nello
stesso terminale, senza condividere la chiave.

## Verifica la tua comprensione

Il comando `cargo test` contatta il modello cloud? No. Usa una simulazione locale del modello.

## Riepilogo

Il client esegue lo strumento selezionato dal modello e gli restituisce il risultato.

## Prossimi passi

Continua con [l'uso di un server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->