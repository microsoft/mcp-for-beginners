# Core senza stato con Java

> Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Scopri il rilevamento, i metadati per richiesta, gli handle espliciti e l'autorizzazione
tra repliche con l'SDK ufficiale MCP per Java. Leggi la
[lezione e l'avviso sull'identità limitata all'ambiente locale](../../README.md) prima di eseguire la modalità
HTTP.

Questo port usa solo l'API moderna dell'SDK, `io.modelcontextprotocol.modern`. Non
usa le API legacy `io.modelcontextprotocol.server` né i pacchetti
`io.modelcontextprotocol.client` o Spring. Si comporta come le soluzioni Python,
TypeScript e C# e supera gli stessi test indipendenti dal linguaggio.

## Prerequisiti e configurazione

Usa Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x e Python 3.13.17 per
i runner di test della libreria standard. In questa directory:

```powershell
mvn -B -ntp clean verify
```

Questo compila con `--release 25`, esegue tre test JUnit e crea due
file JAR eseguibili: `target\server.jar` e `target\client.jar`. La compilazione tratta gli
avvisi come errori.

Le versioni fissate sono:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` più il mapper JSON Jackson 3
  mapper).
- `tomcat-embed-core` 11.0.29, il container servlet che esegue l'SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, che registra i log su stderr affinché STDIO resti pulito.
- JUnit 6.1.3.

L'SDK stesso include `reactor-core` 3.9.0-RC1, che è la versione
`mcp-core` dichiarata da 2.2.0. Questo esempio non la sovrascrive.

I file sorgente si trovano in `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` contiene i due strumenti e l'archivio condiviso dei cestini:
  handle emessi dal server e vincolati al chiamante, una scadenza di 300 secondi e un limite di
  100 cestini.
- `StatelessServer.java` esegue un SDK `McpServer` su STDIO oppure, con `--http`
  esegue due repliche Tomcat dietro un gateway.
- `LocalBoundary.java` è un filtro servlet con controlli di Origin, Host e
  token didattico. Passa il chiamante all'SDK tramite il contesto
  di trasporto.
- `Gateway.java` è un gateway HTTP round-robin che aggiunge un'intestazione `X-Replica` a ogni risposta
  a ogni risposta.
- `StatelessClient.java` è il client SDK: rilevamento, una verifica della versione non supportata, suggerimenti per la cache e un handle che continua su un'altra replica.
  è il client SDK: rilevamento, una verifica della versione non supportata, suggerimenti per la cache e un handle che continua su un'altra replica.

## Esecuzione

```powershell
java -jar target\client.jar
```

Il client avvia `target\server.jar` su STDIO e stampa:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Il client fissa la revisione ed esegue il rilevamento effettivo, senza fallback
legacy.

Per HTTP, lascia il server in esecuzione:

```powershell
java -jar target\server.jar --http
```

Stampa `{"url":"http://127.0.0.1:8017/mcp"}`. Usa `--port 0` per scegliere una porta
libera. In un altro terminale:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Aspettati `Created on A; continued on B` (oppure `B` quindi `A`) e
`Documents: guide`. Arresta il server con Ctrl+C.

## Verifica

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Aspettati:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test del protocollo:** cinque test superati.
- **Test della trascrizione:** un test superato che riproduce tutti e nove i passaggi della
  trascrizione condivisa sul wire.
- **Inspector:** due strumenti elencati, nell'ordine: `create_basket` poi
  `add_document`.

I test avviano e arrestano i propri server. La provenienza delle API e i limiti delle prove
sono descritti nella [lezione](../../README.md#inspector-and-source-provenance).

## Cosa fa e cosa non fa l'SDK Java in questo caso

L'SDK gestisce il nucleo del protocollo. Questo esempio si affida a esso per:

- `server/discover` e l'involucro per richiesta `_meta` Una richiesta senza
  `_meta` restituisce Invalid Params (`-32602`). Una versione non supportata restituisce
  `-32022`, con l'elenco delle versioni supportate in `data.supported`.
- Suggerimenti per la cache. `ToolsFeature.ofSync` viene impostato `tools/list` su `ttlMs=0` e
  `cacheScope=private`. Il repository restituisce gli strumenti in un ordine fisso.
- Verifica che le intestazioni `Mcp-Method` e `Mcp-Name` corrispondano al corpo, con
  `-32020` in caso di mancata corrispondenza.
- Convalida degli argomenti degli strumenti e dei risultati strutturati rispetto agli schemi di input
  e output di ciascuno strumento.
- Controlli dell'intestazione Host tramite `DefaultServerTransportSecurityValidator`.
- Su HTTP non c'è un'intestazione di sessione. Ogni richiesta viene gestita separatamente, quindi il
  gateway può inoltrarla a una delle due repliche.

L'esempio aggiunge alcune funzionalità e altre non sono implementate:

- **Convalida di Origin.** La lezione accetta solo `http` Origin per
  `localhost` o `127.0.0.1`; Origin vuoti e non locali ricevono 403.
- **Identità del chiamante.** La mappatura da token bearer a chiamante è codice d'esempio e
  accetta solo i due token didattici locali documentati. L'SDK fornisce l'hook
  `contextExtractor` che passa il chiamante agli strumenti. Su STDIO non ci sono
  intestazioni, quindi il chiamante è `local-process`.
- **Verifica della versione non supportata.** Il client SDK invia sempre la propria versione del protocollo. Il client crea l'involucro della
  richiesta a mano e `1900-01-01` la invia tramite il metodo
  del trasporto SDK. `exchange` del trasporto SDK.
- **Repliche e gateway.** Entrambe le repliche vengono eseguite nella stessa JVM e condividono l'archivio dei cestini
  e la chiave che protegge lo stato della richiesta tra più round trip. Un insieme di
  processi separati richiederebbe un database e una chiave condivisa configurata. Il
  gateway è codice d'esempio, non fa parte dell'SDK.
- **Non verificato.** Richieste con più round trip (`input_required`),
  `subscriptions/listen`, e le risorse sono supportate dall'SDK ma non vengono usate
  in questa lezione, quindi i test non le verificano.
- **Non supportato.** L'estensione Tasks non è supportata da Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Questo esempio non dichiara di supportare l'estensione.
- **Stabilità dell'API.** L'API moderna potrebbe cambiare nelle versioni minori fino alla 3.0.
- **Directory temporanee.** Tomcat crea directory temporanee vuote sotto
  `%TEMP%\mcp-for-beginners-17-java`. Puoi eliminarle al termine dell'esecuzione.

## Differenze della migrazione

Queste sono le modifiche rispetto a un server Java scritto per la revisione 2025-11-25.
Fonti: le
[note di rilascio di Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
e il [changelog della specifica](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Per le modifiche all'API nella linea 2.x, consulta
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Scelta dell'API.** Un server dell'epoca della revisione 2025-11-25 usa l'API legacy
  `io.modelcontextprotocol.server.McpServer`. Questo server usa
  `io.modelcontextprotocol.modern.server.McpServer`. Il protocollo si sceglie
  scegliendo il pacchetto; non avviene alcun cambio automatico.
- **Handshake.** Lo scambio `initialize` e `notifications/initialized` è stato rimosso. Il server moderno rifiuta
  con un errore di versione non supportata. I client chiamano `initialize` , oppure inviano direttamente una richiesta.
  Capacità e versione `server/discover`Questi venivano negoziati una sola volta per connessione. Ora
- **ogni richiesta li include in.** e
  Sessioni `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Non c'è alcuna intestazione
  `clientInfo`).
- **e non c'è stato per sessione..** Il server non invia intestazioni di sessione. Lo stato risiede in handle emessi dal server `Mcp-Session-Id` e vincolati al chiamante.
  Intestazioni HTTP
  I client inviano
- **e.** , e il server li `Mcp-Method` verifica rispetto al corpo. `Mcp-Name`Cataloghi
  Le specifiche registrate sul server sono sostituite da
- **repository da implementare, come.** , con suggerimenti per la cache
  suggerimenti per la cache. `McpSyncToolRepository`Richieste dal server al client
  Sampling, elicitation, roots e ping sono
- **sostituiti dai.** risultati. Roots, sampling e logging sono
  deprecati. `input_required` L'opzione legacy senza stato
  con

non è il protocollo 2026-07-28. Parla ancora (`McpStatelessSyncServer` delle revisioni 2025-11-25 e precedenti. Le note di rilascio 2.2.0 affermano che il pacchetto moderno
`HttpServletStatelessServerTransport`) esiste «per differenziare questo protocollo 'moderno, senza stato' dall'implementazione
'legacy, senza stato'». Se usi Spring AI 2.1.0, seleziona esplicitamente la modalità
; un'impostazione predefinita legacy non rende un server conforme a
; un'impostazione predefinita legacy non rende un server conforme a
`MODERN` .
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->