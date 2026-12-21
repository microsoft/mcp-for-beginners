# Esempio: host di base

Questa lezione è conforme alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Un host locale di riferimento che si connette ai server MCP attuali e visualizza
le interfacce utente degli strumenti tramite una sandbox iframe con origine separata. Non è un
confine di sicurezza per applicazioni arbitrarie non attendibili.

Questo host di base può essere usato anche per testare MCP Apps durante lo sviluppo locale.

## Cosa imparerai

Connettere l'host a un server app locale ed esaminare come visualizza l'interfaccia utente di uno strumento.

## Prerequisiti

Usa Node.js 26.14.0 LTS e un browser. Parti da una clonazione completa del repository e
consulta la [lezione su MCP Apps](../../../README.md).

## File chiave

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - host React
  per la selezione degli strumenti, i parametri e la gestione degli iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - esterno
  proxy iframe con convalida e inoltro bidirezionale dei messaggi.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Connessione al server,
  invocazione degli strumenti e configurazione di AppBridge.

## Per iniziare

Esegui `npm test` per il controllo di regressione del tema con Vitest 4 e
`npm run build` per verificare i tipi e creare i bundle di entrambe le pagine host.
Per prima cosa, crea e avvia il [server app](../../../code/typescript/README.md).
Poi, da questa directory, avvia l'host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Per impostazione predefinita, l'host si connette a `http://127.0.0.1:3001/mcp` usando il rilevamento con versione fissata,
`2026-07-28` senza SSE né fallback legacy. Entrambe le porte host
8080 e 8081 devono essere libere. I server si associano solo a `127.0.0.1` e rifiutano
Host e Origin non inclusi nell'elenco. Configura endpoint MCP diversi con un array
JSON in `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Nel browser, seleziona il server e lo `get-time` strumento, quindi seleziona **Invoca
strumento**. Esamina il timestamp restituito e l'interfaccia visualizzata; il timestamp
varia.

## Architettura

Questo esempio usa un modello sandbox con due iframe per isolare l'interfaccia utente:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Perché due iframe?**

- L'iframe esterno viene eseguito su un'origine separata (porta 8081), impedendo l'accesso diretto
  all'host.
- L'iframe interno riceve HTML tramite `srcdoc` ed è limitato dagli attributi
  sandbox.
- I messaggi passano attraverso l'iframe esterno, che li convalida e inoltra.

La separazione delle origini e le restrizioni della sandbox riducono l'accesso al DOM dell'host.
Esamina la convalida dei messaggi, la CSP, i domini delle risorse consentiti, l'autorizzazione
e la configurazione di distribuzione prima di considerare attendibili i contenuti di app esterne.

## Risoluzione dei problemi

Se l'host non riesce a connettersi, verifica che il server app sia in esecuzione su
`http://127.0.0.1:3001/mcp` e che le porte 8080 e 8081 siano libere.
Se l'interfaccia non viene visualizzata, esamina il risultato dello strumento e ricrea l'interfaccia utente
del server app.

## Verifica la tua comprensione

Le restrizioni degli iframe sostituiscono la revisione dei controlli di sicurezza di un'app? No.
Esamina anche la convalida dei messaggi, le autorizzazioni e le impostazioni di distribuzione.

## Riepilogo

L'host si connette a un server MCP e visualizza la risorsa app collegata.

## Prossimi passi

Torna alla [lezione su MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->