# Memorizzare nella cache un catalogo in TypeScript

> Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo porting della [lezione sulla memorizzazione nella cache](../README.md) serve lo stesso catalogo con
l'SDK TypeScript. I test contano le richieste che raggiungono il server in ogni
scenario della
[tabella dei conteggi delle richieste](../README.md#count-the-requests-that-reach-the-server),
quindi completa prima la lezione Python.

## Prerequisiti e configurazione

Usa Node.js 26.14.0. In questa directory:

```powershell
npm ci
npm run build
```

I pacchetti modulari client, server e core sono fissati alla versione 2.4.0, Zod alla versione
4.6.7, `@types/node` alla 26.0.0 e TypeScript alla 6.0.3.

L' `cross-spawn` override fissa il commit della release upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, seguendo la convenzione del repository
per la dipendenza con patch che avvia processi su Windows. npm verifica l'integrità dell'archivio nel
lockfile; non è necessario aggirare TLS.

## Esegui

```powershell
npm run client
```

Il client avvia il server tramite stdio e stampa ciò che ha restituito ogni lettura.
Come nella lezione Python, se un numero di risposta si ripete significa che il client ha servito
quella lettura dalla cache:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

L'output reale è distribuito su più righe indentate. Ogni lettura del report richiede due
richieste: un `input_required` round, poi un nuovo tentativo che include la risposta.
Nessuna delle due viene memorizzata nella cache, quindi i numeri saltano.

`npm start` serve lo stesso catalogo tramite stdio a qualsiasi client MCP.

## Comprendere i file

| File | Funzione |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Il server del catalogo, un `RequestLog` per ogni richiesta che lo raggiunge, e un endpoint Streamable HTTP in-process dietro token bearer di fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` per un contesto di autorizzazione, `createCatalogClient()`, e `readWithInput()` per i round MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) e [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | La demo stdio qui sopra. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Un test per ogni scenario di conteggio delle richieste. |

Il server usa il `Server` di basso livello perché il catalogo controlla le proprie
pagine. Imposta il suggerimento per l'elenco a livello di server con `cacheHints` e restituisce
`ttlMs` e `cacheScope` a ogni lettura, come il server Python.

`createCatalogClient()` fissa `2026-07-28`, passa `cachePartition` e un
condiviso facoltativo `responseCacheStore`, e disattiva l'auto-completamento MRTR.
La sezione successiva spiega perché.

## Come il client TypeScript memorizza nella cache

Il client TypeScript memorizza nella cache per impostazione predefinita, con un archivio in memoria privato per
client. Differisce dal client Python in modi che i test rendono evidenti:

| Comportamento | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Elenco senza cursore | Memorizza nella cache solo la prima pagina. | Attraversa tutte le pagine e memorizza nella cache un unico aggregato sotto gli hint della prima pagina. Un elenco a cache fredda invia qui due richieste. |
| Elenco con cursore, incluso `""` | Raggiunge sempre il server. Un errore `-32602` espelle dalla cache la prima pagina. | Raggiunge sempre il server. Un errore `-32602` non espelle nulla, quindi il laboratorio passa `cacheMode: 'refresh'` per ricominciare. |
| Partizione privata | `CacheConfig(partition=...)` | L' `cachePartition` opzione. |
| Orologio | `CacheConfig(clock=...)` | `Date.now`, letto quando si costruisce il client. I test simulano `Date` per primo. |
| Modifica dell'elenco o aggiornamento della risorsa su uno `subscriptions/listen` stream | L'SDK espelle automaticamente la voce. | L'SDK espelle automaticamente la voce. |
| Un risultato ottenuto tramite `input_required`, o un nuovo tentativo con seed | Mai memorizzato nella cache. | `readResource()` memorizza nella cache il risultato finale di uno scambio completato automaticamente, indicizzato solo per URI, e serve quella voce a un successivo nuovo tentativo con seed. |

La specifica dice che i risultati di un nuovo tentativo che porta `inputResponses` o
`requestState` **NON DEVONO** essere memorizzati nella cache. Dice anche che i client **NON DEVONO** servire
una risposta memorizzata nella cache per una richiesta il cui metodo o parametri differiscono dalla
richiesta che l'ha prodotta. L'ultima riga viola entrambe le regole. Il test canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` lo dimostra: un nuovo tentativo con seed `json` riceve il report `csv` memorizzato nella cache.

Perciò il client del laboratorio imposta `inputRequired: { autoFulfill: false }`. Poi
`readResource()` rifiuta un `input_required` risultato con
`UNSUPPORTED_RESULT_TYPE`, e `readWithInput()` gestisce ogni round tramite
`client.request()`, che non legge né scrive mai nella cache delle risposte. Se il
canary inizia a fallire dopo un aggiornamento dell'SDK, controlla le note di rilascio prima di
rimuovere questa protezione.

La specifica descrive ogni pagina come una risposta memorizzabile autonomamente nella cache.
L'aggregato è una scelta progettuale dell'SDK; qui rimane sicuro perché il
server applica un unico `cacheScope` a ogni pagina, come la specifica
richiede.

## Verifica

```powershell
npm test
```

Aspettati `pass 8` e `fail 0`. I test eseguono il server in-process tramite
Streamable HTTP con un `fetch`personalizzato, quindi nessun processo resta in ascolto su una porta. I
token di fixture `Bearer local-alice` e `Bearer local-bob` fungono da
credenziali convalidate; non sono autenticazione reale.

Come esercizio pratico, fai in modo che `cachePartition()` restituisca una costante ed esegui di nuovo i
test. Il test di cambio chiamante fallisce perché a Bob viene servito il profilo in cache di Alice:
Ripristina l'hash prima di continuare.

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Provenienza del codice sorgente

## e

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` nel
  `ClientResponseCache` bundle pubblicato. `dist` e
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` Specifica della memorizzazione nella cache `acceptedContent()`.
- [e](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  specifica della paginazione [.](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->