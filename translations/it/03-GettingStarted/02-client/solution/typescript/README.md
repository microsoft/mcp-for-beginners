# Esecuzione di questo esempio

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un client che avvia e comunica con un server MCP locale.

## Cosa imparerai

Ottieni un prompt, leggi una risorsa e chiama uno strumento.

## Prerequisiti

Ti serve [Node.js](https://nodejs.org/) 26.14.0 LTS. Usa una versione LTS supportata.
Questo esempio accompagna la [lezione sul client](../../README.md).
Esegui i comandi seguenti da questa directory.

## -1- Installa le dipendenze

```bash
npm ci
```

## -2- Compila l'esempio

```bash
npm run build
```

Questo compila il server (`src/index.ts`) e il client (`src/client.ts`)
in `build/`.

## -3- Esegui il client

```sh
npm run client
```

Il client avvia il server tramite input e output standard (stdio)quindi non
hai bisogno di un terminale server separato. Ottiene un prompt (un messaggio riutilizzabile),
elenca i modelli di risorsa (schemi per gli indirizzi delle risorse), legge la
`greeting://hello` risorsa, chiama lo `add` strumento e poi termina.

Dovresti vedere un risultato simile a:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Il risultato dello strumento può includere metadati aggiuntivi.

## Risoluzione dei problemi

Se il client non riesce a trovare il server, esegui `npm ci` e `npm run build` in questa
directory prima. Il client avvia `build/index.js` se stesso.

## Verifica di aver capito

Ti serve un terminale server separato? No. Il client avvia il server stdio.

## Riepilogo

Il client avvia un server, usa il relativo prompt, la risorsa e lo strumento, quindi lo chiude.

## Prossimi passi

Continua con la [lezione sul client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->