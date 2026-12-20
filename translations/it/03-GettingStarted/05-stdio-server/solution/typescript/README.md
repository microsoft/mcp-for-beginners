# Server stdio TypeScript

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server MCP locale che comunica tramite input e output standard.
L'host avvia il server come sottoprocesso e scambia richieste e risposte JSON-RPC strutturate
attraverso questi flussi.

## Cosa imparerai

Individuare e chiamare strumenti usando il trasporto stdio.

## Prerequisiti

Usa Node.js 26.14.0 LTS e l'SDK modulare 2.4.0.
Questo esempio accompagna la [lezione su stdio](../../README.md).

## Configurazione ed esecuzione

Da questa directory:

```sh
npm ci
npm run build
npm run inspector
```

Seleziona l'era moderna del protocollo in Inspector. Per una verifica solo da CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

L'elenco degli strumenti include `add`, `multiply`, `get_greeting`, e `get_server_info`.
Ad esempio, `add` con `a` impostato su `2` e `b` impostato su `3` restituisce
`2 + 3 = 5`.

Se il registro dei pacchetti non riesce a trovare Inspector 2.18.0, usa le
[istruzioni per compilare dai sorgenti](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
come alternativa utilizzabile solo da CLI.

Chiama `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, e `get_server_info()`.
`serveStdio(createServer)` gestisce l'individuazione e gli inviluppi delle richieste moderne
(le informazioni che accompagnano ogni richiesta). L'SDK aggiunge campi wire `resultType`
e cache per descrivere la completezza e il riutilizzo delle risposte; i chiamanti non
inizializzano una sessione MCP. Le informazioni diagnostiche all'avvio vengono inviate a stderr, mai a stdout.

`npm start` attende input JSON-RPC e non apre una porta HTTP. Un host
normalmente avvia questo processo autonomamente. Usa un host che supporti `2026-07-28`
l'individuazione e fissa quella versione, invece di presupporre quella predefinita dell'SDK.

## Risoluzione dei problemi

Se Inspector non riesce ad avviare il server, verifica che `npm ci` e `npm run build`
siano stati completati in questa directory prima di riprovare.

## Verifica la tua comprensione

Apre `npm start` una porta HTTP? No. Il server attende messaggi stdio.

## Riepilogo

Un host MCP avvia il server come sottoprocesso e scambia messaggi tramite stdio.

## Prossimi passi

Continua con [HTTP trasmissibile](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->