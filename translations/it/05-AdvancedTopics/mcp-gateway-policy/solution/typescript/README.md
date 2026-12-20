# Policy del gateway in TypeScript

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa versione portata della [fixture Python](../python/README.md) utilizza l'SDK modulare
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` e
`@modelcontextprotocol/server`). Include solo test, senza una guida passo passo
Leggi prima la [panoramica della lezione](../../README.md) .

## Prerequisiti e configurazione

Usa Node.js 26.14.0. In questa directory:

```powershell
npm ci
```

`npm ci` installa le versioni esatte indicate in `package-lock.json`. I pacchetti SDK
sono bloccati alla versione 2.4.0. Il laboratorio usa anche `jose` per firmare e verificare i token del laboratorio
e `zod` per gli schemi degli input degli strumenti.

## Verifica

```powershell
npm test
npm run build
```

Aspettati 27 test superati: il riepilogo mostra `tests 27`, `pass 27`, e
`fail 0`. `npm run build`
verifica i tipi dei sorgenti e dei test in modalità rigorosa e scrive `dist/`.

I test sono offline. Solo il gateway è in ascolto su una porta di loopback, scelta dal
sistema operativo. Il gateway chiama il server MCP e lo stub del provider
all'interno del processo, quindi questa porta non ha un listener separato per il server o il provider.

| Gruppo di test | Criterio |
| --- | --- |
| "le intestazioni di routing devono corrispondere al corpo" | `Mcp-Method`, `Mcp-Name`, e la versione del protocollo corrisponde al corpo; `tools/list` senza `Mcp-Name` supera il test. |
| "Mcp-Param-Region rispecchia l'argomento region annotato" | Il client SDK rispecchia `Region`; le annotazioni non valide e le discrepanze tra intestazioni e/corpo vengono rifiutate. |
| "l'autorizzazione deriva dal token, mai dalle intestazioni" | Gli errori di issuer, audience e scadenza (401) sono distinti dagli errori di ambito (403); l'identità deriva solo dal token. |
| "autorizzazione con verifica aggiuntiva" | Sfida, consenso, unione degli ambiti, un nuovo tentativo, rifiuto, tentativi limitati e RFC 9207 `iss`. |
| "il contesto di traccia W3C attraversa il passaggio MCP" | Stesso ID di traccia, nuovi ID di span, `tracestate`mantenuti, e baggage sensibile eliminato. |
| "una risposta persa viene ritentata senza un secondo effetto collaterale" | Un nuovo ID di richiesta con la stessa chiave operativa effettua una sola prenotazione. |

La tabella [Verifica il comportamento](../../README.md#verify-the-behavior) della lezione
associa ogni nome di test al relativo criterio.

## File

| File | Contenuto |
| --- | --- |
| `src/gateway.ts` | Il gateway delle policy, `startStack()`e il guasto che causa la perdita della risposta. |
| `src/mcpParams.ts` | `x-mcp-header` scansione, `Mcp-Param-*` codifica e convalida di intestazioni e/corpo. |
| `src/server.ts` | `McpServer` con `get_forecast` e `book_slot`, quello idempotente `BookingStore`e `ProviderStub`. |
| `src/client.ts` | `HostClient`: rispecchiamento delle intestazioni, verifica aggiuntiva con tentativi limitati, contesto di traccia e tentativi sicuri. |
| `src/tokens.ts` | L'issuer del laboratorio: token HS256, gerarchia degli ambiti, consenso e scambio di codici con `iss`. |
| `src/tracing.ts` | W3C `traceparent` analisi, filtraggio del baggage e un registro degli span in memoria. |
| `test/gateway.test.ts` | 27 `node:test` test eseguiti tramite `tsx`. |

## Differenze rispetto alla fixture Python

- TypeScript SDK 2.4.0 registra un avviso per un'annotazione `x-mcp-header`
  non valida e registra comunque lo strumento. Python genera un'eccezione `InvalidSignature`.
  Perciò `src/mcpParams.ts` analizza autonomamente le annotazioni e il gateway usa questa
  scansione.
- L'SDK mantiene interni i propri controlli sulle intestazioni di routing, quindi `src/gateway.ts` controlla
  `Mcp-Method`, `Mcp-Name`e controlla anche la versione del protocollo.
- Solo i test Python coprono il controllo `resources/read` dell'URI, il `Origin`
  e il rifiuto delle richieste GET, oltre alla dimostrazione della doppia prenotazione con una chiave nuova. Il
  gateway TypeScript rifiuta anche le `Origin` intestazioni e le richieste non POST, ma
  nessun test TypeScript verifica questi percorsi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->