# Primo server Rust

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo esempio usa l'SDK ufficiale per Rust `rmcp` 3.12.1.

Esegui un server Rust locale che espone uno strumento di addizione.

## Cosa imparerai

Avvia il server tramite stdio ed esamina il suo strumento.

## Prerequisiti

Usa Rust 1.100.1 (edizione 2024); consulta [rustup](https://rustup.rs/). Inspector
anche i comandi [Node.js](https://nodejs.org/).
Esegui i comandi qui sotto da questa directory.
Consulta la [lezione sul primo server](../../README.md).

## -1- Installa le dipendenze e compila il progetto

```bash
cargo build --locked
```

## -2- Esegui l'esempio

```bash
cargo run --locked
```

Il server usa il trasporto stdio e attende un client su stdin. Cargo potrebbe
visualizzare informazioni sulla compilazione. Premi `Ctrl+C` per interromperlo.

## -3- Verifica l'esempio

Esegui i test aritmetici, del client dell'SDK ufficiale e del protocollo grezzo:

```bash
cargo test --locked
```

Il client usa `server/discover`, quindi invia la versione e le funzionalità in ogni
della richiesta `_meta`. Non è necessario alcun handshake di inizializzazione. I test verificano anche
`resultType`, gli hint della cache di list e il rifiuto di una versione del protocollo non supportata.

### Prepara MCP Inspector 2.18.0

I comandi qui sotto usano la CLI compilata dal
[codice sorgente ufficiale di Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Se il pacchetto npm corrispondente non è disponibile nel tuo registry, compilalo dal codice sorgente.
In una directory separata per gli strumenti, esegui:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

In PowerShell, segui la [guida alla compilazione dal codice sorgente](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
quindi imposta `$env:INSPECTOR_CLI = $inspector`. Usa `$env:INSPECTOR_CLI` al posto
di `"$INSPECTOR_CLI"` qui sotto e sostituisci ogni `\` backtick finale.
Torna alla directory dell'esempio Rust prima di eseguire i comandi di Inspector.
Inspector filtra l'ambiente del server. Per un'installazione di Rust disponibile solo per la sessione, inoltra
anche `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`e
`CARGO_TARGET_DIR` esplicitamente, usando ripetutamente l'opzione `-e KEY=VALUE` prima di `--`.

Inspector avvia una propria copia del server, quindi non è necessario lasciare in esecuzione quella
del passaggio 2.

Per elencare gli strumenti, esegui:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Dovresti vedere lo strumento `add` con i suoi parametri `a` e `b` numerici.

Per invocare lo strumento, esegui:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Il contenuto restituito dallo strumento dovrebbe includere `3` e indicare che non si sono verificati errori dello strumento.

Inspector mostra il contenuto dello strumento, non l'intero envelope del protocollo. I test del protocollo grezzo verificano separatamente
il protocollo `resultType: "complete"`. L'opzione
`--protocol-era modern` seleziona il protocollo basato sulla discovery.

## Cosa hai imparato

Esporre uno strumento calcolatrice tipizzato tramite stdio e scoprirlo con una
richiesta MCP autonoma.

## Risoluzione dei problemi

Se Inspector non riesce ad avviare il server, verifica che Rust e Cargo siano installati
e che `cargo build --locked` funzioni in questa directory.

## Verifica la tua comprensione

Inspector deve lasciare in esecuzione il server del passaggio 2? No. I comandi di Inspector mostrati
avviano un proprio server.

## Riepilogo

Inspector avvia il server e invoca il suo strumento di addizione tramite stdio.

## Prossimi passi

Continua con [il tuo primo client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->