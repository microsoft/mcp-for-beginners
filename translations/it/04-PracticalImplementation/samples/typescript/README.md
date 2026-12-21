# Server pratico TypeScript

Questa lezione è basata sulla specifica [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, e Zod
`4.6.7`. Questa è una delle opzioni disponibili nella
[lezione pratica di implementazione](../../README.md), stimata in 60–120
minuti, esclusi configurazione e download. È necessario conoscere le basi di TypeScript e degli strumenti MCP.
Realizzerai e avvierai il server, proverai il suo strumento tipizzato e la sua risorsa e
individuerai quali risposte sono simulate.
L'SDK è la libreria usata per realizzare il server. Un modello di risorsa definisce
indirizzi con una parte variabile, mentre la convalida verifica i tipi degli argomenti degli strumenti.
Gli eventi di monitoraggio sono messaggi emessi dal programma per registrare ciò che è successo.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) illustra la registrazione tipizzata degli strumenti, la convalida,
gli eventi di monitoraggio e il `test://{query}` modello di risorsa. Il suo `demo-model`
completamento e i risultati di ricerca sono simulati; non sono necessarie credenziali di un provider.
Le opzioni di completamento non costituiscono una vera implementazione di generazione
di modelli o di streaming.

## Installa, compila e avvia

Da questa directory:

```powershell
npm ci
npm run build
npm start
```

Il server attende un client tramite l'input standard/output (stdio). Usa
`serveStdio` per avviare il protocollo corrente e rifiutare connessioni
non valide. I log vengono inviati allo standard error (stderr), non allo standard output (stdout),
che trasporta i messaggi del protocollo.
Premi Ctrl+C per fermarlo. Per provarlo senza Inspector, fermalo ed esegui
i test condivisi qui sotto; avviano un proprio server.

## Prova entrambe le implementazioni Node

La suite condivisa si trova in
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installa anche la dipendenza del client:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

L'individuazione consente a un client di scoprire le funzionalità supportate dal server. I quattro controlli avviano
entrambi i server e coprono l'individuazione, le operazioni sugli strumenti e sulle risorse, i modelli non validi
e le versioni non supportate. Esaminano anche i metadati del
risultato e della cache: i metadati della cache descrivono se un risultato può essere
memorizzato e riutilizzato.
Aspettati quattro test superati e nessun errore. Se manca una dipendenza, verifica
che `npm ci` sia andato a buon fine in entrambe le directory. Se manca la compilazione, esegui di nuovo
`npm run build` in questa directory.

## Esamina il server compilato

Segui prima le istruzioni per [la configurazione di Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

L'esempio non include un listener HTTP né un'implementazione OAuth. OAuth è un
framework per concedere l'accesso ai servizi. Non esporre questo trasporto di sottoprocesso
come servizio remoto non autenticato.

## Verifica e continua

Individua la registrazione tipizzata dello strumento `completion` in [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Che cosa restituisce senza contattare un modello?

Il server usa la registrazione tipizzata degli strumenti e convalida gli input. I risultati del completamento
e della risorsa sono simulati; non viene contattato alcun provider. Torna all'
[esercizio della lezione](../../README.md#exercise) oppure prova la
[paginazione](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->