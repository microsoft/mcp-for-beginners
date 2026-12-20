# Esercizio Java con peer legacy

> Questa lezione è incentrata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa è la versione Java dell'esercizio della lezione sui peer legacy e/peer moderni. Tu
colleghi l'ufficiale
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
agli stessi peer congelati che la [soluzione Python](../python/README.md) utilizza,
poi dimostri tramite i messaggi trasmessi quale revisione del protocollo è stata utilizzata. Copre solo le funzionalità di base
Non ci sono esercizi sulle estensioni per Java.

Java SDK 2.2.0 non esegue fallback automatici. Il suo client moderno
(`io.modelcontextprotocol.modern.client`) parla solo 2026-07-28 e non invia mai
il messaggio `initialize`. Il suo client legacy (`io.modelcontextprotocol.client`)
parla le revisioni 2025 e inizia sempre con `initialize`. Nessuno dei due
passa all'altro. Perciò questa soluzione rende esplicito il downgrade,
che deve essere scelto, e i test mostrano che un client che richiede 2026-07-28
fallisce in modo evidente con un peer legacy, invece di usare silenziosamente 2025-11-25.

Leggi prima la [lezione](../../README.md) e la
[scheda di migrazione Java](../../cards/java.md) . Spiegano le regole che questa
suite verifica.

## Prerequisiti

- Temurin JDK 25 (verificato con 25.0.5.1+2) e Maven 3.9.x (verificato con
  3.9.11).
- Python 3.10 o versioni successive sul tuo `PATH` sistema operativo `python`. I peer usano solo la
  libreria standard di Python, quindi non devi installare nulla per loro. Se il tuo
  interprete ha un nome diverso, imposta la `PYTHON` variabile d'ambiente, ad
  esempio `$env:PYTHON = "python3"`.

Il progetto fissa la versione `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 per i log e JUnit 6.1.3.

## Esegui i test

Da questa cartella:

```powershell
mvn -B -ntp verify
```

Aspettati `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` e
`BUILD SUCCESS` in circa 20 secondi. Ogni test avvia un proprio processo peer
e lo arresta al termine del test. Per eseguire una sola classe, aggiungi
`-Dtest=SilentDowngradeTest`.

L'esecuzione stampa intenzionalmente anche alcune righe di log dell'SDK. Sono previste:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: un peer legacy ha risposto alla sonda con `{}`.
- `Ignoring a malformed message from the server` e
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  il peer che restituisce dati spazzatura, come rilevato prima dal trasporto moderno e poi da quello legacy.
- `Tool call result validation failed`: il client legacy rifiuta
  `--bad-output`.
- `MCP server process failed with code 1`: Windows segnala questo codice di uscita
  quando il client legacy arresta un peer.

## Come funziona la suite

La suite non include un server MCP. I test avviano i peer Python
da `../python` con `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Descrizione |
| --- | --- |
| `auth_error_peer.py` | Un server stdio rigoroso che supporta 2026-07-28. `get_forecast` richiede `WEATHER_TOKEN=let-me-in`, altrimenti restituisce `-32010`. Risponde `initialize` con `-32022`. Con il token, è il peer moderno. |
| `legacy_peer.py` | Un server stdio congelato che supporta 2025-11-25. `--discover-error` sceglie come rispondere `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, oppure non risponde. |
| `broken_peer.py` | Un peer inattivo, che non risponde o invia dati spazzatura. |
| `http_peer.py` | Un server HTTP Streamable congelato che supporta 2025-11-25 e risponde `server/discover` con 400, 401 o 403. |
<!-- markdownlint-enable MD013 -->

Le classi in `src/main/java/com/microsoft/mcp/sample/migration` svolgono il lavoro pratico del
laboratorio:

- `Negotiator` definisce la politica di connessione. Esegue una sonda con `server/discover`
  tramite il client moderno e determina l'epoca dalla risposta. Passa
  al client legacy solo quando `Options.allowLegacy()` è true.
  `Options.strict()` non esegue mai il fallback.
- `RecordingTransport` e `RecordingLegacyTransport` avvolgono i
  trasporti dell'SDK e registrano ogni messaggio JSON-RPC in un'unica `WireTrace`.
- `RevisionProof.prove()` determina dalla sola traccia quale revisione è stata utilizzata.
  `requireModern()` genera un'eccezione `SilentDowngrade` a meno che la traccia non mostri un
  esito positivo `server/discover` e che ogni richiesta successiva contenga `2026-07-28`
  in `_meta`. Usalo come controllo CI.
- `Exercise.tryTool()` e `tryResources()` restituiscono un `Outcome`:
  `unsupported` quando il peer non dichiara una funzionalità o non elenca uno strumento
  (non viene inviato nulla), `failed` quando una richiesta è stata inviata e non è riuscita, oppure `ok`.
- `NegotiationException` ha una sottoclasse per ogni esito della politica:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, e `SilentDowngrade`. I test verificano il tipo, non soltanto
  che si sia verificato un errore.

### Come vengono registrati i messaggi trasmessi

Entrambi i client dell'SDK accettano un trasporto che crei e passi loro. Il client moderno
`McpClientTransport` ha un metodo, `exchange()`quindi `RecordingTransport`
registra ogni richiesta prima di passarla al trasporto effettivo, e
registra ogni messaggio che riceve. `RecordingLegacyTransport` fa
lo stesso per i metodi legacy `sendMessage()` e `connect()` .

Ogni messaggio inviato da un client passa attraverso il wrapper, quindi l'elenco dei metodi inviati
è completo. Quando un test verifica che il client abbia inviato esattamente
`server/discover`, `tools/list`, e `tools/call`, dimostra che non è stato inviato alcun
`initialize` . Il peer non deve collaborare.

## Cosa dimostra ogni test

I nomi dei test sono mostrati come `Class.method`. Ogni classe rispecchia la classe Python
in [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) il cui nome termina con
`Tests` invece di `Test`. Per esempio, `StdioCompatibilityTest` rispecchia
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Cosa dimostra | Regola |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Con il peer moderno, un client rigoroso negozia `2026-07-28`. Il client invia esattamente `server/discover`, `tools/list`, `tools/call`, quindi nessun `initialize`. `structuredContent` corrisponde a `outputSchema`, e `requireModern()` ha esito positivo. | Un client compatibile con entrambe le epoche "**DOVREBBE** eseguire una sonda con `server/discover` prima di inviare qualsiasi altra richiesta" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Un `-32022` che elenca `2026-07-28` fa riprovare l'SDK `server/discover` una volta. Il risultato è moderno, senza fallback, anche quando è consentito il legacy. Usa un trasporto fittizio. | "Il client **DOVREBBE** selezionare una versione supportata da entrambe le parti dall'elenco delle `supported` versioni e riprovare la richiesta" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Un `-32022` che elenca solo `2099-01-01` genera un'eccezione `NoMutualVersion`, anche quando è consentito il legacy. Usa un trasporto fittizio. | Versioning: "oppure mostrare un errore all'utente se non esiste alcuna versione compatibile"; stdio: "Non **eseguire** il fallback a `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` e `-32021` genera un'eccezione `ModernPeer`. Usa un trasporto fittizio. | "un errore JSON-RPC moderno riconosciuto ... identifica un server moderno" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, e `{}` tutti eseguono il fallback a `initialize` con `2025-11-25` quando è consentito il legacy. La traccia è `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, e `requireModern()` lo rifiuta come `legacy`. | "Il fallback **NON DEVE** dipendere da un singolo codice di errore specifico" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Se non arriva una risposta entro il timeout di 1 secondo della sonda, viene eseguito il fallback quando consentito. Un client rigoroso genera un'eccezione `DowngradeRefused` ("nessuna risposta alla richiesta di/discovery entro 1 s") invece. | "non risponde entro un timeout ragionevole: il server è legacy" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Un peer inattivo o che restituisce dati spazzatura genera un'eccezione `PeerUnavailable` entro 7 secondi, anche dopo un fallback. La traccia rimane `unproven`. | Buona pratica: limita la durata di ogni attesa |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Un client rigoroso con `legacy_peer` (`-32601` e `-32000`) genera un'eccezione `DowngradeRefused` con il messaggio "server/discovery non riuscita con -32601 (Metodo non trovato). Il peer potrebbe essere un server 2025-11-25, ma questo client richiede 2026-07-28 e non eseguirà il fallback all'inizializzazione." È stato inviato solo `server/discover` . | Client moderno con server legacy: "Su stdio, i client **DOVREBBERO** inviare `server/discover` per fallire in modo deterministico; il client mostra quindi all'utente un errore che indica come procedere" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Un client moderno senza sonda invia `tools/call` a `legacy_peer`. Il peer lo esegue secondo le regole 2025 e l'SDK restituisce le previsioni senza errori. Solo `requireModern()` segnala: "la traccia indica un esito non verificato: le richieste hanno ricevuto risposta, ma non è riuscito alcun handshake o discovery". | "l'esecuzione della sonda è comunque **RACCOMANDATA**: alcuni server legacy ... elaborerebbero un metodo ambiguo rispetto all'epoca (come `tools/call`) secondo la semantica legacy" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Il client legacy dell'SDK invia `initialize` e `notifications/initialized` e riceve `2025-11-25`. Si ottiene il comportamento 2025 solo scegliendo quel pacchetto. `requireModern()` continua a rifiutare la traccia come `legacy`. | Buona pratica: rendi esplicita la scelta di effettuare il downgrade |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Una traccia in cui entrambi `server/discover` e `initialize` hanno esito positivo dimostra `conflict`, e `requireModern()` lo rifiuta. | Buona pratica: il controllo delle tracce del laboratorio |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` sulla sonda (`--guard-discover`) genera un'eccezione `PermissionDenied`, anche quando è consentito il legacy. | La deviazione intenzionale del laboratorio rispetto alla lettera della specifica; vedi [Decidere quando eseguire il fallback](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Senza il token, l'epoca rimane moderna e `get_forecast` è `failed` con "Errore JSON-RPC -32010: Autorizzazione negata: imposta WEATHER_TOKEN". `requireModern()` continua ad avere esito positivo. | Buona pratica: correggi le credenziali, non eseguire mai il downgrade |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Le risposte HTTP 401 e 403 alla sonda generano un'eccezione `PermissionDenied`, e viene inviato solo `server/discover` . L'SDK `McpHttpStatusException` mantiene la `WWW-Authenticate` richiesta di autenticazione (`resource_metadata=` oppure `insufficient_scope`). | Buona pratica: le risposte 401 e 403 dipendono dall' [autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), non dal versioning |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Una risposta 400 vuota fa sì che un client rigoroso generi un'eccezione `DowngradeRefused`. Quando è consentita la modalità legacy, il client HTTP legacy ripiega sullo stesso URL e `get_forecast` funziona senza alcuna credenziale. Ecco perché il fallback è opt-in. | "In `400 Bad Request`, il client **DOVREBBE** esaminare il corpo della risposta prima di eseguire il fallback"; "Se il corpo è vuoto o non è un errore JSON-RPC moderno riconosciuto, eseguire il fallback su `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valido `structuredContent` è `ok` in entrambe le modalità. | "I server **DEVONO** fornire risultati strutturati conformi a questo schema" ([strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Con `--bad-output`, il client moderno restituisce il contenuto non valido senza verificarlo, quindi `Exercise` lo convalida e segnala `failed` ("Contenuto strutturato non valido: ..."). Il client legacy lo rifiuta autonomamente ("Convalida del risultato della chiamata allo strumento non riuscita"). Il contenuto non valido è sul wire, quindi lo strumento è stato eseguito. | "I client **DOVREBBERO** convalidare i risultati strutturati rispetto a questo schema" (strumenti) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | In entrambe le modalità, `resources` e lo `get_alerts` strumento sono `unsupported`. Dopo la connessione, l'unica richiesta inviata è `tools/list`; né `resources/list` né `tools/call` vengono inviati. | In pratica: non supportato e non riuscito richiedono correzioni diverse; vedi [Non supportato non significa non riuscito](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Il controllo delle tracce Java concorda con quello Python sui transcript in `../python/traces`: `before` è `legacy` a `2025-11-25`, `after` supera `requireModern()` senza `initialize`, e `fallback` è `legacy` dopo una `-32601` risposta alla sonda. | In pratica: verifica ogni linguaggio rispetto a un unico transcript |
<!-- markdownlint-enable MD013 -->

## Comportamento osservato dell'SDK

Questi risultati provengono da esecuzioni dei test del 2026-12-05 con Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 e Python 3.13.14 su Windows.

- **Nessun fallback automatico.** Il client moderno non invia mai `initialize`, e
  non è possibile modificare l'elenco delle versioni: il metodo del `protocolVersions()` builder
  è package-private (`McpClient.java` L165), e l'elenco predefinito è
  `[2026-07-28]` (L91). Il client legacy invia sempre `initialize`. Per
  supportare entrambe le modalità, il codice sceglie il client, come `Negotiator` fa anche.
- **Nessuna sonda automatica.** Il client moderno chiama `server/discover` solo quando
  lo chiami `discover()`. Senza di esso, una chiamata a un peer vecchio può riuscire
  in modo silenzioso, come `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` mostra.
- **Un campo `resultType` assente è considerato `complete`.** La risposta del 2025 non contiene
  `resultType`, e il client moderno la accetta. La
  [README Java della lezione 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  descrive la stessa lacuna.
- **Una risposta `{}` viene decodificata come `DiscoverResult`.** L'SDK inserisce i valori predefiniti
  e registra un avviso. `Negotiator` controlla la risposta grezza per
  `supportedVersions`, quindi `{}` è considerato legacy.
- **Il client moderno non controlla `outputSchema`.** `Exercise` convalida
  `structuredContent` con il proprio `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Il client legacy controlla `outputSchema`** quando si abilita
  `enableCallToolSchemaCaching(true)`. Quindi genera
  `IllegalArgumentException` ("Convalida del risultato della chiamata allo strumento non riuscita"). Con
  la memorizzazione nella cache attiva, invia anche `tools/list` all'interno di `initialize()`, motivo per cui
  la traccia di fallback termina con `tools/list`.
- **`-32022` viene ritentato una volta** con la prima versione del client che
  l'elenco dell'errore `supported` contiene. Altrimenti il client genera
  `McpException`. `-32021` arriva come `McpMissingClientCapabilityException`,
  una sottoclasse di `McpException`.
- **Gli errori HTTP mantengono i loro dettagli.** `McpHttpStatusException` ha
  `statusCode()`, `headers()`, e `body()`, quindi è possibile leggere la
  `WWW-Authenticate` challenge e avviare il flusso di autenticazione.
- **Il trasporto stdio moderno scarta le righe che non sono JSON-RPC**, quindi un
  peer malformato sembra non rispondere: la sonda termina con
  `McpTimeoutException`.
- **Il fallback stdio riavvia il peer.** I due client non condividono un
  trasporto, quindi il client legacy avvia un nuovo processo. Su HTTP, riutilizza
  l'URL.

## Non supportato previsto

Sono funzionalità non offerte da Java SDK 2.2.0. I test le considerano
previste, non errori:

- **Una modalità automatica per entrambe le modalità.** Il `mode="auto"` di Python e quello di TypeScript
  `versionNegotiation: { mode: 'auto' }` non hanno un equivalente Java; le
  prove sono in [Comportamento osservato dell'SDK](#observed-sdk-behavior). Pertanto
  quello di Python `test_sdk_auto_mode_downgrades_on_a_bare_401` non ha una controparte Java: non esiste una modalità automatica per retrocedere.
  Selezione di una versione del protocollo nel client moderno
- **Convalida dello schema di output nel client moderno.**
- **lo fa..** `Exercise` Rifiuto di un campo
- **Il risultato decodificato non indica `resultType`.** se il campo fosse assente, quindi il controllo della traccia è l'unica verifica.
  Estensioni, incluse Tasks
- **Vedi la.** scheda
  [L'SDK ufficiale, non LangChain4j](../../cards/java.md#tier-and-extensions).

## Questa suite usa

, l'SDK Java ufficiale su `io.modelcontextprotocol.sdk:mcp`la
lista degli SDK [. LangChain4j non è](https://modelcontextprotocol.io/docs/sdk)l'SDK MCP ufficiale e un esempio LangChain4j non dimostra la conformità al 2026-07-28
. Spring AI 2.1.0 si basa sull'SDK ufficiale, ma resta sul
protocollo legacy a meno che non si imposti
; vedi la `protocol: MODERN`scheda
[NON VERIFICATO](../../cards/java.md#choose-the-library).

## CI di esempio

- **La cartella è registrata in.** , e `.github/samples.json`superato localmente
  `python .github/scripts/samples_ci.py --run` 19 test (Non è ancora stato eseguito in GitHub Actions. Il job Maven richiede Python nel).
  runner per avviare i peer.
  macOS e Linux
- **È stato eseguito solo su Windows. I peer e i timeout non.** dipendono dal sistema operativo, ma le righe di log possono differire.
  Spring AI
- **La suite usa direttamente l'SDK. `protocol: MODERN`.** , e
- **`-32022`, `-32020`da un peer reale `-32021` Nessun peer congelato invia.** tali richieste, quindi questi test usano un trasporto stub.
  HTTP 5xx, 405, 3xx e timeout HTTP
- **li tratta come un'.** `Negotiator` interruzione del servizio
  , ma nessun peer congelato li invia, quindi nessun test (`PeerUnavailable`)li copre.
  La riga malformata nella traccia
- **Il trasporto stdio moderno la scarta.** prima che
  la veda, quindi la traccia non può mostrarla. `RecordingTransport` Richiede l'SDK Python. Questa suite usa la
- **`modern_peer.py`.** libreria standard
  con il token come peer moderno, quindi `auth_error_peer.py` non è necessario installare nulla per Python.
  Gli altri controlli di Python
- **verificano la.** `RegistrationTests` registrazione di un server Python e
  `x-mcp-header` registrano di nuovo i transcript
  `test_fresh_captures_match_the_committed_traces` con l'SDK Python. Questa suite è solo client e non include né l'una né l'altra.
  con l'SDK Python. Questa suite è solo client e non include né l'una né l'altra.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->