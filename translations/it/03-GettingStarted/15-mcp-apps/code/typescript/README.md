# Esegui l'esempio MCP App

Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server MCP locale che fornisce interfacce app interattive a un
host compatibile.

## Cosa imparerai

Avvia il server, connettiti a un host e analizza il risultato di uno strumento e la relativa interfaccia.

## Prerequisiti

Completa la [lezione MCP Apps](../../README.md), usa Node.js 26.14.0 LTS e
parti da una copia completa del repository. Ti servirà VS Code con Copilot oppure l'
host di base incluso e un browser.

## Installazione

1. Vai alla cartella *my-app* Navigate alla cartella
1. Esegui `npm ci` per installare le dipendenze bloccate del frontend e del backend.

Compila le dichiarazioni del backend e l'interfaccia utente del frontend prima di avviare il server:

```sh
npm run build
```

La compilazione verifica i tipi del backend e scrive il bundle dell'interfaccia utente in `dist/mcp-app.html`.
I file generati non vengono sottoposti al commit. Esegui `npm test` per ricompilare e provare il
server senza un host in grado di visualizzare l'interfaccia utente.

## Avvia il backend

`npm start` avvia due processi: Vite ricompila l'interfaccia utente dell'app (`mcp-app.html`)
quando ci sono modifiche, mentre `tsx` avvia il server (`main.ts`). Lo script funziona anche su
Windows.

Questa app è composta da due parti: un backend e un host.

Avvia il backend eseguendo:

```sh
npm start
```

Questo avvia il backend su `http://127.0.0.1:3001/mcp`. Espone `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`e l'applicazione
denominata `ping` (non il metodo ping del protocollo, ormai rimosso). Tutti gli strumenti tranne `ping`
rimandano a una risorsa dell'interfaccia utente (`ui://...`) visualizzata dall'host.

L'esempio è limitato al loopback e consente le origini del browser `http://127.0.0.1:8080`
e `http://localhost:8080`. Una porta inoltrata non deve essere resa pubblica. Una distribuzione remota
richiede impostazioni esplicite per gli header Host/e Origin considerati attendibili, HTTPS e
autenticazione; la distribuzione non rientra in questa esercitazione locale.

## Opzione 1: prova l'app in Visual Studio Code

Con il backend in esecuzione, seleziona **Copilot** come destinazione della sessione di VS Code.
Esegui **MCP: Aggiungi server**, seleziona **HTTP**, e inserisci
`http://127.0.0.1:3001/mcp`. Assegna un nome al server, seleziona **Globale** >
**Copilot Globale**, e valuta eventuali richieste di conferma dell'attendibilità.

Chiedi a Copilot di usare lo strumento del server `get-faq` e analizza il risultato dello strumento.
Un host compatibile con MCP Apps può visualizzare l'interfaccia associata, come in questo
esempio precedente di VS Code:

![Interfaccia FAQ con una risposta sulla garanzia e un campo di ricerca.](../../../../../../translated_images/it/vscode-ui.f2771dcfce25ca0f.webp)

## Opzione 2: prova l'app con un host

Questa lezione include una copia dell'host di base proveniente da
<https://github.com/modelcontextprotocol/ext-apps> in
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Viene installato e compilato autonomamente, quindi non è necessario clonare il repository
a monte. Quel repository contiene altri host da provare, se vuoi.

Lascia in esecuzione il backend del passaggio precedente, quindi apri un terminale separato:

1. Vai a *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installa le dipendenze:

    ```sh
    npm ci
    ```

1. Compila e avvia l'host:

    ```sh
    npm start
    ```

    Questo avvia l'host su `http://localhost:8080` (e la sua sandbox sulla porta
    8081). Aprilo nel browser: si connette al backend all'indirizzo
    `http://127.0.0.1:3001/mcp`. L'host mostra un selettore di server e strumenti:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/it/mcp-app.50dd20a779bea32f.webp)

L'host incluso usa `2026-07-28` e non riprova con un trasporto SSE legacy
Usa Node.js 26.14.0 LTS e un host MCP Apps che supporti questa
revisione del protocollo.

## Prova l'app

Prova l'app nel modo seguente:

- Seleziona il **pulsante Chiama strumento** con `get-time` selezionato. Il
  timestamp restituito varia:

    ![Risultato dello strumento che mostra un timestamp e un indicatore di caricamento per l'interfaccia.](../../../../../../translated_images/it/tool-result.cfec4814ce8e0146.webp)

Controlla il risultato dello strumento e l'interfaccia visualizzata prima di continuare.

## Risoluzione dei problemi

Se l'host non riesce a connettersi, verifica che il backend sia ancora in esecuzione all'indirizzo
`http://127.0.0.1:3001/mcp`. Se l'interfaccia non appare, verifica che
il tuo host supporti MCP Apps e analizza il risultato dello strumento.

## Verifica la tua comprensione

L'esempio dell'app locale fornisce un'autenticazione di produzione? No. Si associa all'indirizzo
loopback e richiede ulteriori misure di sicurezza prima della distribuzione remota.

## Riepilogo

Un host MCP Apps può visualizzare la risorsa dell'interfaccia utente associata a uno strumento.

## Prossimi passi

Esamina l' [host di base](../../ext-apps/examples/basic-host/README.md) per scoprire
come visualizza le interfacce delle app.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->