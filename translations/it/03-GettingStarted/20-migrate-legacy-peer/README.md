# Migrare un peer di novembre e dimostrare quale protocollo è stato usato

> Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aggiornare un SDK non ti dice quale protocollo usa la tua connessione. Un
client creato per 2026-07-28 può comunque finire per comunicare con un
server obsoleto usando 2025-11-25, senza che si verifichino errori. In questo laboratorio eseguirai il probe su peer vecchi e nuovi, effettuerai il fallback
alla revisione di novembre solo se lo hai consentito e registrerai una traccia wire
che dimostra quale revisione è stata usata.

Immaginalo come una telefonata in cui inizi chiedendo: «Parli il nuovo
dialetto?». Se rispondono di sì, continui. Se dicono: «Sì, ma solo
queste versioni», ne scegli una e continui a usare il nuovo dialetto. Se sono
confusi o non rispondono, passi al vecchio dialetto, ma solo se hai
l'autorizzazione. E se dicono: «Non hai il permesso di chiamare questo numero»,
non passi a un altro dialetto. Vai a chiedere l'autorizzazione.

## Obiettivi di apprendimento

- Confrontare sul wire una connessione 2025-11-25 con una 2026-07-28.
- Eseguire il probe con `server/discover` e gestire tutti gli esiti definiti dalla specifica.
- Creare un client che richiede 2026-07-28 e che fallisce in modo esplicito invece di effettuare il downgrade.
- Escludere gli errori di autorizzazione dalla logica di fallback.
- Segnalare una funzionalità non supportata in modo diverso da una funzionalità non riuscita.
- Individuare le differenze della migrazione per Python, TypeScript, C#, Java e Rust e
  verificare ciascuna rispetto a una trascrizione wire condivisa.

## Prerequisiti

Completa prima [le richieste senza stato e gli handle espliciti](../17-stateless-core/README.md)
. Introduce `server/discover`, per richiesta, `_meta`e la trascrizione
wire riutilizzata in questo laboratorio.

| Linguaggio | Runtime | SDK bloccato | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluzione Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Soluzione TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404 | `ModelContextProtocol` 2.4.1 | [Soluzione# di C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Soluzione Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Soluzione Java](solution/java/README.md) |

Il laboratorio è offline. Ogni peer è un processo locale e non servono risorse cloud né
credenziali. Il percorso principale è Python e i peer Python congelati
in [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) forniscono tutte le lingue. Le soluzioni TypeScript,
C#, Rust e Java usano gli stessi peer con i rispettivi SDK e
registrano le proprie tracce. Java SDK 2.2.0 non dispone di fallback automatico, quindi la
soluzione Java rende esplicita la scelta di effettuare il downgrade. Ogni linguaggio ha anche una
[scheda di migrazione](#language-deltas). Go è solo una nota di riferimento.

## Cosa è cambiato tra le revisioni

Il [changelog 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
rimuove l' `initialize` handshake e le sessioni (SEP-2575, SEP-2567). Queste
righe mostrano le modifiche visibili sul wire:

| | 2025-11-25 (prima) | 2026-07-28 (dopo) |
| --- | --- | --- |
| Apertura | `initialize`, poi `notifications/initialized` | Probe `server/discover` facoltativo |
| Dove si trova la versione | Nell'handshake, una volta per connessione | In `_meta` a ogni richiesta |
| Identità del server | `serverInfo` in `initialize` risultato | `io.modelcontextprotocol/serverInfo` nel risultato `_meta` |
| Stato | Una sessione per connessione (`Mcp-Session-Id` su HTTP) | Nessuno; ogni richiesta è indipendente ([Ciclo di vita](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Risultati | Oggetti risultato semplici | Includono `resultType`, ad esempio `"complete"` (SEP-2322); anche i risultati delle liste includono `ttlMs` e `cacheScope` (SEP-2549) |
| Versione non corrispondente | Il server sceglie una versione nella risposta | `-32022` `UnsupportedProtocolVersionError` con `data.supported` ([gestione delle versioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

In Python, la modifica lato server è minima. `MCPServer` sostituisce `FastMCP`e lo
stesso processo continua ad accettare l'handshake di un client obsoleto. Ecco perché un server e una sola
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)hanno prodotto entrambe le tracce, prima
e dopo, riportate qui sotto:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

È nella modifica del client che si nasconde il downgrade. I livelli creati manualmente continuano a usare
2025-11-25 con SDK 2.3.0. `Client` esegue il probe per impostazione predefinita:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

La [scheda Python](cards/python.md) contiene i dettagli del prima e del dopo, con la
tabella delle modalità e le tracce acquisite.

## Leggere il wire: prima, dopo e fallback

Questa è la trascrizione annotata del laboratorio. È stata realizzata a partire dalle tre
tracce incluse in [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Ogni `→` o `←`
riga è un messaggio JSON-RPC compattato, con `…` i campi rimossi indicati da
`→` indica client-server e `←` indica server-client.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

I file di traccia contengono anche `event` registrazioni come `probe` e `negotiated`.
Queste sono annotazioni del client, non messaggi wire. `prove_revision()` le ignora
e determina l'epoca basandosi solo sui messaggi.

> [!TIP]
> Questa trascrizione serve per la lettura. Quella verificata automaticamente si trova
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) nella
> lezione fondamentale sulle richieste senza stato. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> la riproduce con il server di qualsiasi linguaggio, come mostrato in
> [Verificare ogni linguaggio rispetto a un'unica trascrizione](#check-every-language-against-one-transcript).

## Decidere quando effettuare il fallback

Le [regole di compatibilità retroattiva per stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
indicano che un client che supporta entrambe le epoche **DOVREBBE** eseguire il probe con `server/discover`
prima di qualsiasi altra richiesta. L'esito determina l'epoca:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Il fallback **NON DEVE** basarsi su uno specifico codice di errore, perché i server legacy rispondono a una richiesta pre-
sconosciuta con errori «definiti dall'implementazione»,`initialize` comunemente
o (oppure `-32601` o `-32602`) nessuna risposta»
([su stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Esiti su stdio

| Esito del probe | Indicazione della specifica | SDK 2.3.0 `negotiate()` | di questo laboratorio `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderno. Seleziona una versione da `supportedVersions`. | Moderno | Moderno | `test_discover_success_runs_modern` |
| (b) `-32022` con una versione supportata da entrambi | Moderno. Usa una versione elencata; non effettuare il fallback. | Riprova una volta con quella versione | Riprova una volta | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, nessuna versione condivisa | Moderno. Non effettuare il fallback. | `NoMutualVersionError` | Genera un'eccezione se `supported` elenca solo versioni moderne; altrimenti effettua il fallback | `test_no_mutual_version_never_falls_back` |
| `-32020` o `-32021` | Gli errori moderni riconosciuti identificano un server moderno | `ModernPeerError` | Effettua il fallback | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, un altro errore oppure un risultato che non è un `DiscoverResult` | Legacy. Effettua il fallback. | Effettua il fallback solo se consentito | Effettua il fallback | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Nessuna risposta entro il timeout | Legacy. Effettua il fallback. | Effettua il fallback solo se consentito; il timeout è configurabile | Effettua il fallback dopo 10 secondi | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Errore di autorizzazione (`-32010`, un codice definito dall'implementazione usato in questo laboratorio) | Secondo la lettera della specifica, «qualsiasi altro errore», quindi legacy | `PermissionDeniedError`; non effettua mai il fallback | Effettua il fallback | `test_permission_error_on_the_probe_never_falls_back` |

La colonna dell'SDK deriva da `negotiate_auto` in
`mcp/client/_probe.py` (L52-114). L'SDK riprova in caso di versione `-32022` (L72-77)
e invia `initialize` per ogni altro errore JSON-RPC (L80-81). Il timeout del probe
è `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

La riga relativa alle autorizzazioni rappresenta l'unico scostamento deliberato del laboratorio dalla lettera della
specifica. La pagina di
[gestione delle versioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
afferma che qualsiasi cosa diversa da un errore moderno riconosciuto «identifica un server
legacy». Il laboratorio considera un errore di autorizzazione come una prova non conclusiva e
si ferma. Un client può sempre farlo: un client che accetta solo versioni moderne fallisce comunque qui
e un `initialize` inviato senza autorizzazione non risolve il
problema di autorizzazione.

### Esiti su Streamable HTTP

Su HTTP, un client compatibile con entrambe le epoche **PUÒ** provare prima una richiesta moderna. Su
`400 Bad Request`, **DOVREBBE** esaminare il corpo: un errore moderno riconosciuto
significa che occorre riprovare o correggere la richiesta, mentre un corpo vuoto o non riconosciuto significa
effettuare il fallback
([su Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Risposta | Questo laboratorio | Test |
| --- | --- | --- |
| 400 con corpo vuoto | Possibile server legacy. Effettua il fallback solo se consentito. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 o 403 | `PermissionDeniedError`, anche se il fallback è consentito | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx o timeout | `PeerUnavailableError`. Un'interruzione del servizio non è una prova dell'epoca. | Coperto dal codice dei criteri; nessun peer congelato |

La regola HTTP riguarda i `400` corpi. Un `401` o un `403` deriva da
[autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, non dalla gestione delle versioni, quindi il laboratorio non lo interpreta mai come indicazione dell'epoca. I criteri di
probe dell'SDK TypeScript fanno la stessa distinzione. Quelli di SDK 2.3.0 `mode="auto"` no: su HTTP,
un 401 semplice diventa un errore JSON-RPC e il client effettua il downgrade.
`test_sdk_auto_mode_downgrades_on_a_bare_401` registra questo comportamento, così puoi
capire perché il laboratorio lo gestisce con un wrapper.

> [!IMPORTANT]
> Un downgrade causato da un token mancante nasconde il vero problema. Il client
> si connette usando 2025-11-25, poi fallisce in seguito o funziona con meno funzionalità, e
> nessuno controlla le credenziali. Rileva gli errori di autorizzazione prima di valutare
> l'epoca.

## Fare in modo che un downgrade silenzioso causi un errore

La matrice di compatibilità della specifica indica che un client moderno che comunica con un server legacy
fallisce e che il client **DOVREBBE** eseguire prima il probe, così il fallimento è
deterministico e «mostra all'utente un errore su cui può agire»
([gestione delle versioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Il laboratorio lo impone in due modi:

1. **Al momento della connessione.** `negotiate(allow_legacy=False)` genera un'eccezione
   `DowngradeRefusedError` quando il probe indica un server legacy.
2. **Dalla traccia.** `require_modern(records)` genera un'eccezione `SilentDowngradeError`
   a meno che il wire non mostri un `server/discover` riuscito e tutte le richieste
   successive non abbiano incluso `2026-07-28` in `_meta`. Usalo come controllo CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` copre entrambi i casi.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` mostra
perché il secondo controllo è importante: `Client(mode="2026-07-28")` non invia alcun probe, quindi
il peer obsoleto esegue il `tools/call` prima che l'SDK rifiuti la risposta. La traccia
mostra che la chiamata è stata eseguita e `require_modern` lo segnala.

## Non supportato non significa non riuscito

Quando un peer non dichiara una funzionalità o non elenca uno strumento, il laboratorio
segnala `unsupported` e non invia nulla. Un `failed` esito significa che la richiesta
è stata inviata e qualcosa è andato storto: un errore JSON-RPC, `isError`, oppure un risultato che
viola lo `outputSchema`. Richiedono correzioni diverse. Non supportato
significa che scegli un'altra strada. Non riuscito significa che indaghi.

La [specifica degli strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
afferma che i server **DEVONO** restituire risultati strutturati conformi allo schema di output
e i client **DOVREBBERO** convalidarli. SDK 2.3.0 li convalida su
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) e genera l'errore "Invalid structured content returned by tool" (L1154). Il
laboratorio segnala questo come `failed`, in entrambe le epoche.

| Caso | Esito | Test |
| --- | --- | --- |
| `structuredContent` corrisponde `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` non corrisponde `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Peer legacy senza la funzionalità resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Differenze tra linguaggi

Ogni SDK mantiene in qualche punto 2025-11-25 come valore predefinito, quindi un semplice aggiornamento può
lasciarti alla vecchia revisione. Questa tabella mostra cosa modificare. Ogni scheda contiene
i dettagli e le righe del codice sorgente.

| Linguaggio | Prima (stile 2025-11-25) | Dopo (2026-07-28) | Insidia del downgrade | Fonte | Scheda |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` con `mode="auto"` oppure `mode="2026-07-28"` | Su HTTP, `mode="auto"` esegue il downgrade con un 401 senza corpo; un pin non invia alcuna richiesta di verifica | [Migrazione alla v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server e core 2.4.0 più `@modelcontextprotocol/node` 2.1.2; `serveStdio()` oppure `createMcpHandler()` con `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Un valore predefinito `connect()` è ancora l'handshake del 2025 | [Supporto 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP con stato; `ProtocolVersion` rimasto a una revisione precedente | `ProtocolVersion = "2026-07-28"` sulle opzioni di server e client; `WithHttpTransport(o => o.Stateless = true)` | Un client senza pin esegue il fallback dopo un'attesa di 5 secondi `DiscoverProbeTimeout`, che un avvio a freddo può superare senza rilevarlo | [Release v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` e `.client`, incluso il server stateless legacy | `io.modelcontextprotocol.modern.server.McpServer` e `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Il server stateless legacy non supporta 2026-07-28; Spring AI resta legacy senza l'impostazione | [Release v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` con `ClientLifecycleMode::Discover` oppure `Auto`; `with_legacy_session_mode(false)` | `serve()` continua a funzionare `initialize` | [Release rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go e Ruby non rientrano nei percorsi di questo corso. Le
[note di riferimento per Go e Ruby](cards/reference-go-ruby.md) illustrano
`StreamableHTTPOptions.Stateless` e il bus di sottoscrizione di Ruby 1.13.0.

> [!NOTE]
> Le righe sulle differenze provengono dalle note di rilascio e dal codice sorgente delle versioni contrassegnate di ciascun SDK. La
> trascrizione condivisa qui sotto è stata eseguita in ogni linguaggio il 2026-12-04. Ogni scheda
> indica quali degli altri snippet sono stati eseguiti dal relativo autore.

### Verifica ogni linguaggio con un'unica trascrizione

Il server core stateless di ogni linguaggio riproduce gli stessi nove passaggi
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) con
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Esegui ciascuno a partire da
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Linguaggio | Cartella | Build | Test della trascrizione | Esegui qui |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Sì: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` poi `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Sì, con una soluzione alternativa per stdio (vedi sotto) |
| C# | `dotnet` | `dotnet restore` poi `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Sì: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Sì: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Sì: `Ran 1 test`, `OK` |

I comandi usano percorsi Windows. Su macOS o Linux, usa le barre oblique (/).
L'esecuzione CI di esempio usa la stessa trascrizione per tutti e cinque i linguaggi.

La trascrizione ha rilevato una deviazione dell'SDK. Il `serveStdio`
di TypeScript SDK 2.4.0 smette di verificare la versione del protocollo dopo la prima richiesta moderna, quindi una
versione non supportata è arrivata al server invece di restituire `-32022`. La
soluzione TypeScript aggiunge un controllo etichettato per ogni richiesta. La
[scheda TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
lo spiega.

La [matrice delle funzionalità](capability-matrix.md) elenca, per ogni funzionalità e
linguaggio, il test che la dimostra, i casi che dovrebbero risultare
non supportati e il motivo per cui una cella è NON VERIFICATA.

L'osservazione remota [facoltativa e datata](remote-observations/README.md) mostra
perché questa distinzione è importante: il 5 dicembre, Microsoft Learn ha rifiutato il rilevamento moderno,
mentre una connessione legacy selezionata separatamente ha negoziato 2025-06-18.
Le acquisizioni non modificano l'obiettivo di luglio del corso. Il normale laboratorio resta offline.

## Livelli e strumenti rispondono a domande diverse

- **Livelli SDK.** Nell' [elenco degli SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust e Ruby sono di livello 1 e Java è di livello 2. Un livello non garantisce il
  supporto delle estensioni: la [pagina dei livelli SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  afferma che le estensioni, come Tasks, «non sono obbligatorie per alcun livello».
- **Tre controlli, tre domande.** Il ripristino di un pacchetto risponde alla domanda «Le
  versioni fissate si risolvono?». Un risultato positivo di [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  risponde alla domanda «Questo server ha risposto a questo specifico client?». Uno
  [scenario di conformità upstream](https://github.com/modelcontextprotocol/conformance)
  superato risponde alla domanda «Il server si comporta come previsto da questo scenario?».
  Conformance v0.1.16 è stato pubblicato il 2026-03-27, prima della revisione 2026-07-28,
  quindi verifica che uno scenario copra la revisione a cui punti. Nessuno dei
  tre controlli indica quale revisione è stata usata da una specifica connessione. Lo fa la traccia
  .

## Esegui il laboratorio

Da [`solution/python`](solution/python/README.md), installa l'SDK fissato
e prova prima un peer moderno, poi uno legacy:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Output previsto:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Il secondo comando termina intenzionalmente con il codice 1. La
[soluzione Python](solution/python/README.md) elenca gli altri peer: uno silenzioso,
uno che restituisce dati spazzatura e uno che rifiuta la connessione con un errore di autorizzazione.

## Verifica

Da `solution/python`, esegui:

```powershell
python -W error -m unittest -v test_migration
```

Aspettati `Ran 25 tests` e `OK`. La suite non richiede una connessione di rete e i test
che attendono un peer silenzioso superano un timeout di 0,5 secondi invece di restare in attesa. Inoltre
verifica che:

- Le tracce di prima, dopo e fallback incluse nel repository dimostrano 2025-11-25,
  2026-07-28 e un fallback intenzionale; una nuova acquisizione corrisponde a tali tracce
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 rifiuta un' `x-mcp-header` annotazione su un `float` parametro quando
  registri lo strumento (`test_x_mcp_header_is_validated_at_registration`).
  La [specifica degli strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  consente l'annotazione solo per i parametri interi, stringa e booleani.

Il [README della soluzione Python](solution/python/README.md#verify) associa tutti i 25
test a ciò che dimostrano.

## Provenienza delle fonti

- Specifica 2026-07-28:
  [compatibilità retroattiva di stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilità retroattiva di Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclo di vita](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  e il [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, e
  `src/mcp/server/mcpserver/tools/base.py`. Le
  [note di rilascio v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  descrivono la convalida `x-mcp-header` al momento della registrazione (#3620).
- I sorgenti TypeScript, C#, Java, Rust, Go e Ruby sono elencati in ciascuna
  [scheda](#language-deltas).
- I peer congelati in `solution/python` usano solo la libreria standard per i
  byte trasmessi, quindi un aggiornamento dell'SDK non può modificare ciò che inviano.

Torna al [percorso di apprendimento del modulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->