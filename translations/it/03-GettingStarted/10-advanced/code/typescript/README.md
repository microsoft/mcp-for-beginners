# Gestori di strumenti a basso livello

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Avvia un server locale con un registro tipizzato di strumenti e gestori di richieste a basso livello.

## Cosa imparerai

Elencare gli strumenti e convalidarne gli argomenti prima di invocare un gestore.

## Prerequisiti

Usa Node.js 26.14.0 LTS e l'SDK modulare 2.4.0. Questo esempio mantiene un registro tipizzato
degli strumenti e installa gestori a basso livello per i metodi stringa `tools/list`
e `tools/call` fino a `McpServer.server`. Zod convalida gli argomenti prima che vengano eseguiti i
callback; l'SDK aggiunge il moderno involucro di richiesta e risposta.
Consulta prima la [lezione avanzata sul server](../../README.md) .

## Installa, compila ed esegui

Da questa directory:

```sh
npm ci
npm run build
npm start
```

Il server scrive i messaggi diagnostici di avvio su stderr e attende JSON-RPC su
stdin. Il silenzio su stdout non indica un errore. Interrompilo con **Ctrl+C**.

## Test

```sh
npm test
```

Il test compila l'esempio, verifica i callback aritmetici e gli schemi JSON,
e chiama entrambi gli strumenti tramite il client ufficiale dell'SDK, fissato alla versione `2026-07-28`.

Con Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

L'elenco contiene `add` e `subtract`, ciascuno dei quali richiede valori numerici `a` e `b`.
La chiamata restituisce un risultato testuale contenente la risposta del callback `3`.
Il risultato dello strumento include anche gli argomenti forniti; usa valori non sensibili
quando provi l'esempio.

Usa `--tool-name add2` per provare uno strumento sconosciuto, oppure `--tool-arg a=1 c=2`
per omettere gli argomenti obbligatori `b`. Inspector può rifiutare i nomi sconosciuti prima dell'invio;
una chiamata diretta raggiunge il risultato del `isError: true` . Gli argomenti non validi
restituiscono un errore dello strumento con il messaggio diagnostico di Zod, non un
risultato aritmetico.

Consulta la [suite di test condivisa del protocollo](../../../tests/javascript/README.md) per
i controlli grezzi sul protocollo e il ripiego di Inspector basato sulle fonti ufficiali quando il registro
non include la versione fissata.

## Risoluzione dei problemi

Se un comando non trova un file compilato o un pacchetto, esegui `npm ci` e
`npm run build` in questa directory prima di riprovare.

## Verifica la tua comprensione

Cosa succede se un chiamante omette un argomento obbligatorio? Il validatore segnala
un errore dello strumento invece di restituire un risultato aritmetico.

## Riepilogo

Il registro descrive gli strumenti e ne convalida gli argomenti prima dell'invio.

## Prossimi passi

Torna alla [lezione avanzata sul server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->