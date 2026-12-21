# Migrare un peer di novembre con C# SDK

> Questa lezione si rivolge alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui gli stessi peer MCP congelati, vecchi e nuovi, della
[soluzione Python](../python/README.md) con l'SDK ufficiale C# SDK,
`ModelContextProtocol` 2.4.1 e dimostra dal traffico di rete quale revisione è stata eseguita. Leggi
la [panoramica della lezione](../../README.md) e la [scheda# C](../../cards/csharp.md)
prima.

L'autotest risponde alle stesse domande per C# a cui rispondono i test Python
per Python:

- Il client raggiunge 2026-07-28 senza `initialize` handshake?
- Torna a 2025-11-25 solo se glielo consenti?
- Un downgrade silenzioso genera un errore esplicito?
- «unsupported» e «failed» restano distinti?

## Prerequisiti

- **..NET SDK 10.0.404.** Il progetto è destinato a `net10.0`.
- **Python 3.10 o versioni successive** sul tuo `PATH` come `python`. CI usa 3.13.17. I
  peer usano solo la libreria standard di Python, quindi non c'è nulla da installare
  con pip. Per usare un altro interprete, imposta la `PYTHON` variabile d'ambiente,
  ad esempio `$env:PYTHON = "py"`.

L'unico pacchetto NuGet è `ModelContextProtocol` 2.4.1. Dopo `dotnet restore`,
l'autotest non ha bisogno della rete: ogni peer viene eseguito sul tuo computer e il peer HTTP
è in ascolto su `127.0.0.1`.

## Contenuto di questa cartella

| File | Ruolo |
| --- | --- |
| `MigrationLab.csproj` | App console. Considera gli avvisi come errori. |
| `Program.cs` | Punto di ingresso. Esegue l'autotest. `--trace-dir <folder>` scrive anche una traccia JSON Lines per ogni scenario. |
| `SelfTest.cs` | I sette controlli. Stampa `PASS` o `FAIL` per ciascuno ed esce con codice 1 se un controllo non va a buon fine. |
| `LabPolicy.cs` | Le regole del laboratorio applicate all'SDK: `ProveRevision`, il `RequireModern` controllo della traccia, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`e un piccolo `outputSchema` verificatore. |
| `Wire.cs` | I registratori e gli avviatori dei peer. |

I peer non vengono copiati. L'autotest avvia i peer congelati in
[`../python`](../python/README.md) con `python`, così ogni linguaggio comunica con
gli stessi byte:

| Peer | Usato come |
| --- | --- |
| `auth_error_peer.py` | Il peer moderno: un server rigoroso 2026-07-28. Con `WEATHER_TOKEN=let-me-in`, `get_forecast` funziona. Senza, la chiamata fallisce con `-32010`. `--guard-discover` rifiuta anche la sonda. |
| `legacy_peer.py` | Un server congelato 2025-11-25. `--discover-error` determina come risponde `server/discover`. |
| `broken_peer.py` | Un peer inattivo che non risponde mai (`--mode silent`) né scrive JSON non valido (`--mode garbage`). |
| `http_peer.py` | Un server Streamable HTTP congelato 2025-11-25 che risponde `server/discover` con 400, 401 o 403. |

## Esecuzione

Dalla radice del repository:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Output previsto. La prima riga mostra il percorso completo sul tuo computer e i
tempi variano:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

L'esecuzione dura circa 10 secondi, soprattutto per avviare i processi Python. Ogni attesa
ha un limite: i peer silenziosi ricevono un timeout della sonda di 0,5 secondi, i peer inattivi falliscono
entro 6 secondi e ogni scenario ha una scadenza di 30 secondi.

Per conservare le tracce di rete, passa una cartella:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Ogni file contiene un oggetto JSON per messaggio, con `seq`, `dir`
(`client->server` oppure `server->client`), lo stato HTTP per gli scenari HTTP,
e il JSON-RPC `message`. Le tracce C# non vengono salvate nel repository, perché ogni esecuzione
verifica gli stessi fatti. Elimina la cartella quando hai finito.

## Come viene registrato il traffico di rete

L'SDK non registra il traffico per te, quindi il laboratorio lo registra sotto il client:

- **stdio.** `RecordingClientTransport` avvolge `StdioClientTransport`. Registra
  ogni `JsonRpcMessage` che il client invia e ogni messaggio che l'SDK
  riceve.
- **HTTP.** `RecordingHandler`, un `DelegatingHandler` su `HttpClient` che
  `HttpClientTransport` usa, registra ogni corpo della richiesta e lo stato
  e il corpo della risposta.

`ProveRevision` poi determina l'epoca basandosi solo su quei messaggi. Un
`initialize` riuscito dimostra la compatibilità legacy. Un `server/discover`riuscito, seguito solo da
richieste che contengono `io.modelcontextprotocol/protocolVersion` in `_meta`,
dimostra la modalità moderna. Qualsiasi altra cosa non costituisce una prova.

Traccia moderna, abbreviata. Non viene inviato alcun `initialize` e ogni richiesta
contiene la versione:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Traccia di fallback con `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Cosa dimostra ogni controllo

Le regole in **grassetto** citano la specifica. Le righe contrassegnate *come pratica* sono scelte ingegneristiche di questo
laboratorio, non requisiti della specifica.

| Controllo | Cosa dimostra | Regola |
| --- | --- | --- |
| 1. Peer moderno, senza `initialize` | Con `ProtocolVersion` lasciato `null`, il client negozia 2026-07-28 con `auth_error_peer.py`. Il traffico è esattamente `server/discover`, `tools/list`, `tools/call`. Ogni richiesta contiene la versione in `_meta`. `structuredContent` corrisponde a `outputSchema`e `RequireModern` ha esito positivo. | Un client che supporta entrambe le epoche **DOVREBBE** inviare una sonda con `server/discover` prima di qualsiasi altra richiesta ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Il peer vecchio attiva il fallback | `-32601`, `-32602`e `-32000` nella sonda portano entrambi a `initialize`. `NegotiatedProtocolVersion` è `2025-11-25`, `get_forecast` funziona ancora, `ProveRevision` indica la modalità legacy e `RequireModern` genera `SilentDowngradeException`. Un risultato di discover vuoto genera `{}` e non invia alcun `JsonException` . `initialize`. | Il fallback **NON DEVE** dipendere da un codice di errore specifico ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Il client bloccato rifiuta il downgrade | Con `ProtocolVersion = "2026-07-28"`, il client genera `McpException` («non supporta la versione del protocollo richiesta '2026-07-28'») dopo la sonda e prima di `initialize`. Il traffico contiene solo `server/discover`e la prova è inconcludente. | Un client solo moderno **DOVREBBE** inviare prima una sonda, così da fallire in modo deterministico e «presentare all'utente un errore su cui può agire» ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Peer silenziosi e inattivi hanno limiti | Un peer che ignora la sonda riceve `notifications/cancelled` dopo il timeout della `DiscoverProbeTimeout`di 0,5 secondi, poi `initialize`e termina su 2025-11-25. Con il client bloccato, lo stesso peer fallisce con `McpException`. Un peer inattivo, silenzioso o che scrive dati non validi, fallisce `TimeoutException` entro 6 secondi e la sua traccia resta inconcludente. | I server legacy rispondono con «errori definiti dall'implementazione, (comunemente `-32601` oppure `-32602`) oppure nessuna risposta» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Il limite di 6 secondi è *una pratica*. |
| 5. L'autenticazione non seleziona un'epoca | Su HTTP, 401 e 403 alla sonda generano `HttpRequestException`e viene inviata solo `server/discover` . Un 400 vuoto attiva il fallback a 2025-11-25 e un client bloccato lo rifiuta. Su stdio, l'SDK risponde a una `-32010` sonda inviando `initialize`. `LabPolicy.ConnectAsync` blocca `initialize` prima che raggiunga il traffico di rete e consente comunque a un peer `-32601` di attivare il fallback. | Un client che supporta entrambe le epoche **PUÒ** provare prima una richiesta moderna e, in caso di `400 Bad Request` essa **DOVREBBE** ispezionare il corpo ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 e 403 derivano dall' [autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), non dal versioning. Il rifiuto di attivare il fallback dopo `-32010` è *una pratica*: una scelta deliberata del laboratorio che si discosta dalla lettera della specifica. |
| 6. Unsupported non significa failed | Con il peer vecchio, `resources` non è supportato perché `ServerCapabilities.Resources` è `null`e non viene inviato alcun `resources/list` . `get_alerts` non è supportato perché `tools/list` non lo include e non viene inviato alcun `tools/call` . Una `get_forecast` chiamata senza il token fallisce con `-32010`e il client resta su 2026-07-28 senza `initialize`. | *Pratica.* Non supportato significa scegliere un'altra strada. Fallito significa indagare. |
| 7. Caso negativo dello schema di output | Con `--bad-output`entrambi i peer restituiscono `"temperature_c": "warm"` e nessun `conditions`. `CallToolAsync` restituisce quel risultato senza errori in entrambe le epoche. `TryToolAsync` lo verifica rispetto allo `outputSchema` e segnala `failed`. | I server **DEVONO** restituire risultati strutturati conformi allo schema di output e i client **DOVREBBERO** convalidarli ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Ogni controllo fallisce per il motivo giusto. Quando il controllo delle autorizzazioni in
`RefusePermissionDowngrade` e il controllo dello schema sono stati disattivati, i controlli 5 e 7
sono falliti e l'esecuzione è terminata con codice 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Comportamento di SDK 2.4.1

Questi comportamenti derivano dalle esecuzioni sopra e da
[`McpClientImpl.cs` alla versione v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
L'autotest verifica ciascuno di essi, quindi una modifica dell'SDK che li altera fa fallire
l'esecuzione.

- **Qualsiasi errore JSON-RPC nella sonda attiva il fallback,** tranne `-32020`, `-32021`,
  e `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Ciò include `-32010`. L'SDK non tratta un errore di autorizzazione in modo speciale,
  ed è per questo che il laboratorio avvolge `ConnectAsync`.
- **HTTP 400 e 404 attivano il fallback. Gli altri stati no**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Un 401 o 403 viene esposto come `HttpRequestException`quindi su HTTP l'SDK
  rifiuta già di interpretare un errore di autorizzazione come un'epoca.
- **Un timeout della sonda attiva il fallback**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Il client invia anche `notifications/cancelled` per la sonda.
- **Un client bloccato invia comunque la sonda,** e poi genera `McpException` prima di
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Il messaggio dice che il server «sembra richiedere l'handshake initialize»,
  anche quando la sonda è stata rifiutata con `-32010`. Leggi la traccia per trovare la
  causa reale.
- **Un risultato discover vuoto non è un segnale di fallback.** `{}` genera
  `JsonException` perché mancano i membri obbligatori. La `DiscoverResult` tabella stdio della lezione considera «un risultato che non è un
  » come `DiscoverResult`legacy, e il laboratorio Python attiva il fallback. Il client C
  invece fallisce in modo esplicito.# .
- **Il client non convalida `structuredContent`.** `CallToolAsync`
  restituisce contenuti che violano il `outputSchema` senza segnalare errori. Convalidatelo
  voi stessi, come `TryToolAsync` fa.
- **Il lettore stdio scarta le righe che non sono JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Un peer che invia dati senza senso sembra identico a uno silenzioso, e il registratore
  non può vedere quelle righe perché si trova a monte del parser.

`SchemaCheck` in `LabPolicy.cs` copre solo le parole chiave utilizzate dagli schemi del laboratorio:
`type`, `enum`, `required`, `properties`, `items`, e lo `false` schema. In
produzione, utilizzate un validatore JSON Schema 2020-12 completo.

## NON VERIFICATO

Questi casi non vengono testati, quindi questo README non fa affermazioni al riguardo oltre a
quanto indicato dal codice sorgente dell'SDK:

- **`-32022` con una versione in comune, o senza una versione in comune.** I peer congelati
  supportano una sola versione moderna, quindi non possono attivare il percorso di nuovo tentativo dell'SDK
  di nuovo tentativo
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` e `-32021` durante il controllo.** Nessun peer congelato li invia. Il
  codice sorgente rilancia entrambi gli errori senza fallback
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, reindirizzamenti e timeout HTTP.** `http_peer.py` solo
  risponde con 400, 401 e 403.
- **Linux e macOS.** L'autotest è stato superato solo su Windows. CI lo esegue su
  `ubuntu-24.04`, cosa che non è ancora stata osservata per questo progetto.
- **Avvii a freddo.** I peer che rispondono dispongono di 10 secondi di
  `DiscoverProbeTimeout`, come la [C# scheda](../../cards/csharp.md) suggerisce.
  L'autotest non è stato misurato su un agente di compilazione sotto carico.
- **OAuth e `subscriptions/listen`.** Il laboratorio non copre nessuno dei due.

Torna alla [panoramica della lezione](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->