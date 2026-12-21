# Scheda di migrazione Java

> Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa questa scheda per aggiornare un peer MCP Java dalla revisione 2025-11-25 alla
2026-07-28. Copre solo la parità delle funzionalità di base e non include esercizi sulle estensioni.

## Scegli la libreria

- **SDK ufficiale.** Usa MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  L'API 2026-07-28 si trova in `io.modelcontextprotocol.modern.server` (punto
  di ingresso `McpServer`) e `io.modelcontextprotocol.modern.client` (punto di ingresso
  `McpClient`). Il `io.modelcontextprotocol.server` e
  `io.modelcontextprotocol.client` pacchetti legacy sono invariati e continuano a usare le
  revisioni precedenti. Il protocollo si sceglie scegliendo il pacchetto. Consulta le
  [note di rilascio della versione 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  e la
  [guida al server moderno](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Seleziona esplicitamente il protocollo moderno. Senza l'impostazione
  , un server o una connessione rimane sul protocollo legacy:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Consulta
    [MCP 2026-07-28 ("moderno") Server](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: imposta `protocol: MODERN` su ogni
    `spring.ai.mcp.client.streamable-http.connections.<name>` punto di ingresso. Consulta
    [MCP 2026-07-28 ("moderne") Connessioni](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** non è l'SDK MCP ufficiale. L'elenco degli
  [SDK](https://modelcontextprotocol.io/docs/sdk) indica
  `modelcontextprotocol/java-sdk` per Java. Un esempio LangChain4j non dimostra la conformità a
  2026-07-28.

## Lo stateless legacy non è lo stateless di luglio

Il server stateless legacy dell'SDK (`McpStatelessSyncServer` con
`HttpServletStatelessServerTransport`) usa la versione 2025-11-25 e le
revisioni precedenti. Eseguirlo senza sessioni non lo rende un server 2026-07-28.
Le note di rilascio della versione 2.2.0 collocano il nuovo protocollo in un pacchetto a sé «per
distinguere questo protocollo 'moderno, stateless' dall'implementazione
'legacy, stateless'».

## Cosa cambia

- Non c'è un `initialize` handshake. Il server moderno rifiuta `initialize`
  con un errore di versione non supportata. I client chiamano `server/discover`, oppure inviano direttamente una
  richiesta.
- Ogni richiesta include la versione del protocollo, le funzionalità del client e le sue
  informazioni in `_meta`. Se manca l'involucro, viene restituito Invalid Params (`-32602`), mentre una
  versione non supportata restituisce `-32022`.
- Non c'è un `Mcp-Session-Id` header. Lo stato risiede in handle emessi dal server
  e associati al chiamante.
- I client HTTP inviano `Mcp-Method` e `Mcp-Name`, e il server li verifica
  rispetto al corpo (`-32020` in caso di mancata corrispondenza).
- Le richieste avviate dal server sono sostituite da richieste con più round trip: il
  server restituisce un risultato con `resultType: "input_required"`. Roots,
  sampling e logging sono
  [deprecati](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consulta il
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Livelli ed estensioni

Java è di livello 2 nell'elenco degli [SDK](https://modelcontextprotocol.io/docs/sdk).
La [pagina dei livelli degli SDK](https://modelcontextprotocol.io/community/sdk-tiers) specifica che
gli SDK di livello 2 «sono mantenuti attivamente e stanno lavorando per raggiungere il pieno supporto della specifica». Un livello non garantisce mai il supporto delle estensioni: la stessa pagina afferma che
le estensioni del protocollo, come Tasks, «non sono richieste per alcun livello». Java SDK
2.2.0 indica Tasks come «Non ancora supportato» per il
server
[e indica «Estensioni, tra cui Tasks» per il](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
client
[.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Non dichiarare il supporto delle estensioni Java sulla base di questa scheda.

## Esegui il controllo di parità

La versione Java della
[lezione sul nucleo stateless](../../17-stateless-core/solution/java/README.md) esegue
gli stessi test indipendenti dal linguaggio delle soluzioni Python, TypeScript e C# .
Usa Temurin JDK 25.0.5.1+2, Maven 3.9.x e Python 3.13.17. Dalla
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Risultati attesi:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test del protocollo:** `Ran 5 tests` e `OK`.
- **Test della trascrizione:** `Ran 1 test` e `OK`. Il test riproduce tutti e nove i passaggi
  della trascrizione wire condivisa.

Questi controlli coprono l'individuazione, l'involucro per richiesta e gli errori di versione,
gli hint della cache con un ordine fisso degli strumenti e un handle associato al chiamante tra
due repliche. Non coprono le richieste con più round trip,
`subscriptions/listen`, le risorse o le estensioni.

## Esegui l'esercizio con il peer precedente

L' [esercizio Java con il peer precedente](../solution/java/README.md) collega i client moderni e legacy dell'SDK 2.2.0 agli stessi peer Python congelati usati dalla
soluzione Python e verifica il wire. Usa lo stesso JDK e Maven e Python 3.10 o
versione successiva come
in `python`. Da
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Risultati attesi `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. I test
hanno rilevato quanto segue su SDK 2.2.0:

- **Non c'è fallback automatico.** Il client moderno non invia mai
  `initialize`, mentre il client legacy lo invia sempre. Scegliere il pacchetto significa
  scegliere l'epoca, quindi la soluzione esegue il fallback solo se lo richiedi esplicitamente.
- **Il client moderno non esegue autonomamente una verifica preliminare.** Chiama prima `discover()` .
  Senza questa chiamata, una `tools/call` verso un peer 2025-11-25 riesce senza errori,
  perché il client considera completa l'assenza di `resultType` . Solo una traccia
  può intercettarlo.
- **Il client moderno non convalida `structuredContent`** rispetto a
  `outputSchema`. La soluzione esegue la convalida con il
  `JsonSchemaValidator`dell'SDK. Il client legacy convalida solo quando chiami
  `enableCallToolSchemaCaching(true)`.
- **Le risposte HTTP 401 e 403 arrivano come `McpHttpStatusException`** con lo stato,
  le intestazioni e il corpo, quindi la `WWW-Authenticate` challenge viene mantenuta. La
  soluzione non invia mai `initialize` dopo di esse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->