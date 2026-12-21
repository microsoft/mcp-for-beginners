# Compito: app Sasso-carta-forbici

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo è un progetto di partenza basato su stdio, non un insieme di file da copiare in un altro progetto.

## Cosa imparerai

Estendere la presentazione del risultato di uno strumento in un'app MCP.

## Prerequisiti

Consulta la [lezione sulle app MCP](../../README.md) e usa Node.js 26.14.0 LTS
con una copia completa del repository.

## Creazione ed esecuzione

Da questa directory:

```sh
cd my-app
npm ci
npm run build
```

Da `my-app`, configura un host moderno compatibile con le app MCP per avviare il server
con `node --import tsx main.ts`, oppure usa Inspector per avviarlo ed effettuare una chiamata:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Il risultato indica una vittoria, una sconfitta o un pareggio; la scelta del server è casuale.
L'host o Inspector avvia il server tramite input e output standard
(stdio), quindi non eseguire un `npm start` separato per quella connessione.

## Estendi l'app

Il `play-rps` rimanda alla `ui://get-time/mcp-app.html` inclusa.
Estendi la presentazione del risultato in `src/mcp-app.ts`, quindi ricostruisci il progetto. Usa l'
[esempio HTTP completo](../../code/typescript/README.md) per collegare l'
host browser incluso invece di configurare un host desktop basato su stdio.

## Risoluzione dei problemi

Se la risorsa UI non si carica, ricostruisci il progetto da `my-app` per generare il relativo HTML.
Se Inspector non riesce a installare dal tuo registro, consulta l'
[alternativa basata sulla compilazione dai sorgenti](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Verifica la tua comprensione

Questo progetto di partenza basato su stdio include l'host browser? No. Usa l'
esempio e il relativo host per i test nel browser.

## Riepilogo

L'host esegue il rendering di una risorsa app collegata allo `play-rps` .

## Prossimi passi

Confronta le tue modifiche con l' [esempio HTTP completo](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->