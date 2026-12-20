# Scopri le claim JWT firmate in TypeScript

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

In questo esercizio locale si firma e verifica un token Web JSON (JWT) utilizzando un
segreto didattico. Non avvia un server MCP né implementa OAuth. Non usare
il segreto o i token generati per l'autenticazione reale.

## Cosa imparerai

A firmare un JWT e a esaminare le claim restituite dalla verifica.

## Prerequisiti

Usa Node.js 26.14.0 LTS e consulta prima la
[lezione sull'autenticazione](../../../README.md) . Da questa directory,
installa le dipendenze bloccate:

```sh
npm ci
```

## Esegui il codice

```sh
npm run build
```

```sh
npm start
```

L'output contiene un token generato e le claim decodificate. Gli orari di emissione e scadenza
variano. Se la verifica non riesce, controlla l'errore stampato dal programma; non
condividere credenziali o token reali quando chiedi aiuto.

## Concetti

Un JWT contiene claim, come un soggetto e una scadenza. La sua firma aiuta a rilevare
eventuali modifiche a queste claim; firmare un token non equivale a implementare l'accesso OAuth.

## Verifica la tua comprensione

Dovresti usare il segreto fisso di questo laboratorio per l'autenticazione reale? No. È
solo un valore a scopo didattico.

## Riepilogo

L'esempio firma e verifica un token didattico con un segreto condiviso.

## Prossimi passi

Esplora la [soluzione locale di autorizzazione JWT](../../../solution/typescript/README.md),
che usa un segreto generato e verifica l'ambito di autorizzazione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->