# Eseguire questo esempio

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Cosa imparerai

Avviare un server e ispezionarne lo strumento, la risorsa e il prompt.

## Prerequisiti

È necessario [Node.js](https://nodejs.org/) 26.14.0 LTS, che include `npm` e `npx`. Usa una versione LTS supportata.
Questo esempio accompagna [il tuo primo server](../../README.md). Fornisce uno
strumento di addizione, una risorsa di saluto e un prompt per la revisione del codice. Esegui i comandi
qui sotto da questa directory.

## Concetti

Uno strumento esegue un'azione, una risorsa fornisce dati e un prompt fornisce un messaggio
riutilizzabile. Stdio trasporta messaggi MCP tramite lo standard
input e output del processo.

## -1- Installare le dipendenze

```bash
npm ci
```

## -2- Compilare l'esempio

```bash
npm run build
```

Questo compila `src/index.ts` in `build/index.js`.

## -3- Eseguire l'esempio

```bash
npm start
```

Il server usa il trasporto stdio, quindi non stampa nulla e attende un client su stdin. Premi `Ctrl+C` per arrestarlo.

## -4- Testare l'esempio

Non è necessario mantenere in esecuzione il server del passaggio 3: l'inspector avvia una propria copia del server. Esegui il comando seguente:

```bash
npm run inspector
```

Dovrebbe avviare un server web con un'interfaccia visiva che consente di testare l'esempio.

Una volta connesso il server:

- prova a elencare gli strumenti ed esegui `add`, con gli argomenti 2 e 4, dovresti vedere 6 nel risultato.
- vai a risorse e modelli di risorsa e seleziona `greeting`, inserisci un nome e dovresti vedere un saluto con il nome fornito.
- vai a prompt e seleziona `review-code`, inserisci del codice e dovresti vedere un prompt che chiede di revisionarlo.

### Test in modalità CLI

L'inspector che hai eseguito è un'app Node.js. Puoi anche avviarlo in modalità CLI eseguendo il comando seguente:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Questo elenca gli strumenti del server. L'output include uno `add` strumento con input numerici
`a` e `b` come segue; potrebbero apparire metadati aggiuntivi:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Per invocare uno strumento, digita:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Il testo restituito include `3`, come segue; potrebbero apparire metadati aggiuntivi
potrebbero apparire:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Per leggere la risorsa di saluto, digita:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Il contenuto restituito include un saluto, come segue; potrebbero apparire metadati aggiuntivi
potrebbero apparire:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Scopri di più su [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Risoluzione dei problemi

Se il tuo registro npm non riesce a trovare Inspector 2.18.0, usa le
[istruzioni per compilare dai sorgenti](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
per compilare invece la CLI. La CLI compilata dai sorgenti è separata dall'interfaccia web.

## Verifica la tua comprensione

È necessario che il server del passaggio 3 continui a essere in esecuzione per Inspector? No. Inspector
avvia un proprio server.

## Riepilogo

Il server espone uno strumento, un modello di risorsa e un prompt tramite stdio.

## Prossimi passi

Continua con [il tuo primo client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->