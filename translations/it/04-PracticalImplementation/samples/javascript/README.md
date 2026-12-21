# Server pratico JavaScript

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa `26.14.0`, `@modelcontextprotocol/server` e il client di test `2.4.0`,
e Zod `4.6.7`. Questa è una delle opzioni nella
[lezione pratica di implementazione](../../README.md), con una durata stimata di 60–120
minuti, esclusi configurazione e download. È necessario conoscere le basi di JavaScript e gli strumenti MCP.
Avvierai il server, proverai uno strumento e una risorsa e individuerai quali
risposte sono simulate.
L’SDK è la libreria usata per creare il server. Un modello di risorsa definisce
indirizzi con una parte variabile; la convalida dello schema verifica che gli argomenti dello strumento
abbiano la struttura prevista. Un evento di monitoraggio è un messaggio emesso dal programma
per registrare ciò che è accaduto.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) mostra uno strumento di completamento, una risorsa basata su un modello,
`search://{query}` la convalida dello schema e gli eventi di monitoraggio locali.
L’identificatore del modello è `demo-model`: le risposte, il conteggio dei token e i ritardi sono
simulati. Non viene contattato alcun servizio di IA o di ricerca e questo non è un esempio di generazione
in streaming. I token sono porzioni di testo usate da un modello; i conteggi dei token di questo esempio
sono simulati, non misurazioni dell’utilizzo del modello.

## Installazione ed esecuzione

Da questa directory:

```powershell
npm ci
npm start
```

Il server attende un client tramite lo standard input/output (stdio). Non digitare
comandi della shell al suo interno. I log vengono inviati allo standard error (stderr); lo standard output
(stdout) è riservato ai messaggi MCP.
Premi Ctrl+C per arrestare il server. Per provarlo senza Inspector, arrestalo
e poi esegui la suite di test condivisa qui sotto; la suite avvia un proprio server.

L’implementazione usa i metodi dell’SDK `registerTool` e `registerResource`
. `serveStdio` avvia la comunicazione usando il protocollo corrente e
rifiuta le aperture di connessione meno recenti. Un semplice elenco delle versioni supportate
non seleziona il modo in cui vengono inviati i messaggi.

## Esegui i test condivisi del protocollo

La suite avvia sia questo server sia la variante TypeScript compilata:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

La fase di discovery consente a un client di scoprire le funzionalità del server. I quattro test
verificano la discovery effettiva, lo strumento di completamento, l’input del modello
non valido, i modelli e le letture delle risorse, la coerenza dell’elenco degli strumenti, i metadati delle richieste e
della cache, le versioni non supportate e l’assenza di handshake precedenti. I metadati della cache
indicano se un risultato può essere memorizzato e riutilizzato.
Usano l’SDK ufficiale reale e messaggi stdio grezzi, non un protocollo simulato.
Aspettati quattro test superati e nessun errore. Se `npm ci` non riesce, controlla la versione di Node e la connessione al registro dei pacchetti. Se la suite non trova la
versione e la connessione al registro dei pacchetti. Se la suite non trova la compilazione
TypeScript, ripeti i passaggi di installazione e compilazione prima di eseguire `npm test`.

## Esamina il server

Segui [la configurazione della CLI di Inspector](../../README.md#inspector-cli-setup) per prima cosa.
Da questa directory:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Altrimenti, i comandi Inspector eseguiti ad hoc usano per impostazione predefinita l’era del protocollo legacy.
Questo esempio non include un listener remoto né un’implementazione OAuth. OAuth è un
framework per concedere l’accesso ai servizi; in questo caso, il confine di fiducia è il
processo locale che avvia il server.

## Verifica e prosegui

Individua la registrazione di `completion` in [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Cosa
restituisce senza contattare un modello?

Il server convalida gli input degli strumenti e fornisce un modello di risorsa; sia le risposte di
completamento sia quelle di ricerca sono simulate. Torna all’
[esercizio della lezione](../../README.md#exercise) oppure prova
[l’impaginazione](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->