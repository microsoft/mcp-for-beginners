# Esercitazione sui peer legacy in TypeScript

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa è la versione TypeScript dell'esercitazione sui peer legacy/e moderni della lezione.
Colleghi il client TypeScript ufficiale agli stessi peer congelati usati dalla
[soluzione Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) e dimostri tramite il traffico di rete quale revisione del protocollo
è stata eseguita. I test mostrano quando SDK 2.4.0 ripiega su 2025-11-25, quando
rifiuta la connessione e come far fallire un downgrade silenzioso.

Leggi prima la [lezione](../../README.md) e la
[scheda di migrazione TypeScript](../../cards/typescript.md) . Spiegano le
regole verificate da questa suite.

## Requisiti

- Node.js 26.14.0.
- Python 3.10 o versione successiva nel tuo `PATH` come `python`. I peer usano solo la
  libreria standard di Python, quindi non devi installare nulla per eseguirli. Se il tuo
  interprete si chiama `python3`, imposta `PYTHON=python3` prima di eseguire i
  test.

Il client è `@modelcontextprotocol/client` bloccato alla versione 2.4.0. TypeScript è
bloccato alla versione 6.0.3 e `@types/node` alla versione 26.0.0. L' `cross-spawn` override blocca
il commit della release upstream 7.1.1, seguendo `f408280b07671b1c24d22c7282259016da80403a`,
la stessa convenzione del repository usata dalla [soluzione core stateless](../../../17-stateless-core/solution/typescript/README.md)
. npm verifica l'integrità dell'archivio indicata nel file di lock.

## Esecuzione dei test

Da questa cartella:

```powershell
npm ci
npm run build
npm test
```

Aspettati `tests 30`, `pass 30` e `fail 0` in meno di 15 secondi. Ogni test
avvia il proprio processo peer e lo arresta al termine del test.

## Funzionamento della suite

I test non includono un server MCP. Avviano i peer Python da
`../python` con `python <peer>.py`:

| Peer | Descrizione |
| --- | --- |
| `auth_error_peer.py` | Un server stdio rigoroso per 2026-07-28. `get_forecast` richiede `WEATHER_TOKEN=let-me-in`, altrimenti restituisce `-32010`. Risponde `initialize` con `-32022`. |
| `legacy_peer.py` | Un server stdio congelato per 2025-11-25. `--discover-error` sceglie come rispondere `server/discover`. |
| `broken_peer.py` | Un peer inattivo, silenzioso o che invia dati spazzatura. |
| `http_peer.py` | Un server Streamable HTTP congelato per 2025-11-25 che risponde `server/discover` con 400, 401 o 403. |

Gli helper in `src` svolgono il lavoro di laboratorio:

- `trace.ts` registrano ogni messaggio JSON-RPC su stdio (`recordTransport`) oppure
  HTTP (`recordingFetch`). `proveRevision()` determinano dalla sola traccia
  quale revisione è stata eseguita. `requireModern()` genera un errore `SilentDowngradeError` a meno che
  la traccia non mostri un `server/discover` riuscito e che ogni richiesta successiva
  abbia incluso `2026-07-28` in `_meta`. Usalo come controllo CI.
- `peers.ts` avvia i peer. `InPlaceStdioClientTransport` è una sottoclasse vuota
  di `StdioClientTransport`. SDK 2.4.0 esegue il probe stdio in un processo fratello di breve durata solo per la classe base; la sottoclasse mantiene
  il probe nel processo della sessione, dove la traccia può rilevarlo.
  segnala
- `outcomes.ts` quando il peer non dichiara una `unsupported` funzionalità o non elenca uno strumento, senza inviare la richiesta. Segnala
  quando una richiesta è stata inviata e ha causato un errore.
  `failed` contiene la regola di autorizzazione del laboratorio, descritta in
- `policy.ts` Comportamento osservato dell'SDK
  [Cosa dimostra ogni test](#observed-sdk-behavior).

## I nomi dei test sono mostrati come

Test `suite > test`.

| Cosa dimostra | Regola | un peer 2026-07-28 in modalità automatica |
| --- | --- | --- |
| rileva 2026-07-28, non invia mai initialize e riceve contenuti strutturati conformi allo schema > fornisce | `mode: 'auto'` e `getProtocolEra() === 'modern'` . La traccia è `2026-07-28`, ogni richiesta include `server/discover`, `tools/list`, `tools/call`in `2026-07-28` e `_meta`va a buon fine. `requireModern()` stdio: un client compatibile con due epoche | DOVREBBE "**eseguire il probe con** prima di inviare qualsiasi altra richiesta" `server/discover` stdio ([un peer 2026-07-28 in modalità automatica](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| esegue il probe in un processo fratello con StdioClientTransport della classe base, quindi la traccia della sessione non può dimostrare l'epoca > Con il | , la traccia della sessione inizia da `StdioClientTransport`, quindi `tools/list`dice `proveRevision()` e genera un errore, anche se `unproven` dice `requireModern()` Esercitazione: dimostra l'epoca usando il traffico registrato `getProtocolEra()` un peer 2025-11-25 in modalità automatica `modern`. | ripiega su initialize quando server |
| discover restituisce method-not-found, invalid-params, un errore definito dall'implementazione o un risultato vuoto > Tutti e 4 i test/e un risultato vuoto fanno ripiegare su (in) | `-32601`, `-32602`, `-32000` . La chiamata funziona comunque e `initialize` genera un errore. `2025-11-25`stdio: «Il fallback `requireModern()` NON DEVE | essere legato a un codice di errore specifico» **un peer 2025-11-25 in modalità automatica** mostra initialize ma non il probe quando StdioClientTransport della classe base esegue il probe in un processo fratello |
| Con il probe nel processo fratello, la traccia della sessione mostra > e | ma nessun `initialize` Esercitazione, come sopra `notifications/initialized` un downgrade silenzioso provoca un errore `server/discover`. | la modalità pin rifiuta un peer 2025-11-25 prima di initialize |
| rifiuta con > codice | `{ pin: '2026-07-28' }` . È stata inviata solo `SdkError` Versionamento `EraNegotiationFailed`: client moderno contro server legacy: «Su stdio, i client `server/discover` DOVREBBERO | [inviare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)per primo, così da fallire in modo deterministico» **un downgrade silenzioso provoca un errore** la modalità pin con probe nel processo fratello non avvia mai il processo della sessione `server/discover` Con il probe nel processo fratello, la modalità pin fallisce prima che il processo della sessione invii alcunché. |
| Versionamento, come sopra > un downgrade silenzioso provoca un errore | la modalità predefinita usa 2025-11-25 senza probe e il controllo della traccia rileva il problema | La modalità predefinita |
| invia > per primo, si connette con | e la chiamata funziona. Solo (`'legacy'`) se ne accorge. `initialize` Esercitazione: il controllo della traccia del laboratorio `2025-11-25`un downgrade silenzioso provoca un errore `requireModern()` la modalità predefinita fallisce in modo esplicito con un peer che supporta solo 2026-07-28 | Il peer rigoroso rifiuta |
| con > e | , quindi `initialize` rifiuta. `UnsupportedProtocolVersionError` (`-32022`) Versionamento `supported: ['2026-07-28']`: un client legacy contro un server moderno fallisce e il codice di errore è definito dall'implementazione. Un server che supporta solo la versione moderna `connect()` DOVREBBE | [indicare le versioni del protocollo supportate in qualsiasi errore restituito a una richiesta](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)» "**un peer che non risponde mai al probe** viene considerato legacy su stdio dopo il timeout di 500 ms del probe in modalità automatica `initialize` Nessuna risposta entro |
| ripiega su > stdio: «non risponde entro un timeout ragionevole: il server è legacy» | un peer che non risponde mai al probe `probe.timeoutMs` fallisce in modalità pin invece di ripiegare `initialize`. | Lo stesso silenzio causa il rifiuto con |
| in modalità pin. > Versionamento, come sopra: fallimento deterministico | un peer che non risponde mai al probe `EraNegotiationFailed` fallisce entro il limite previsto quando il peer è morto | silenzioso o invia dati spazzatura |
| Un peer morto viene rifiutato con > codice (entro i timeout del probe e della richiesta. La traccia resta) | Esercitazione: limita la durata di ogni attesa `SdkError` l'autenticazione non determina mai un'epoca su Streamable HTTP `RequestTimeout` un 401 al probe rifiuta la connessione `unproven`. | e non invia mai initialize |
| Un 401 causa il rifiuto con > codice() , stato 401. L'unico scambio HTTP è il probe. | Esercitazione: 401 e 403 dipendono da `SdkHttpError` autorizzazione `ClientHttpAuthentication`, non dal versionamento | l'autenticazione non determina mai un'epoca su Streamable HTTP [un 403 con](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)viene propagato come InsufficientScopeError e non invia mai initialize |
| Un 403 con > causa il rifiuto con insufficient_scope , che non è un | . Nessun `WWW-Authenticate: Bearer error="insufficient_scope"` Come sopra `InsufficientScopeError`l'autenticazione non determina mai un'epoca su Streamable HTTP `SdkError`un 403 semplice al probe causa il rifiuto con ClientHttpForbidden `initialize`. | Un 403 senza quell'intestazione causa il rifiuto con |
| codice > . Il test risponde al probe con uno | stub locale. `SdkHttpError` Come sopra `ClientHttpForbidden`un'interruzione del servizio non è una prova dell'epoca su Streamable HTTP `fetch` un 500 al probe causa il rifiuto con EraNegotiationFailed | Un 500 causa il rifiuto con |
| codice > , stato 500. Usa uno stub. | Esercitazione: un'interruzione non è una prova dell'epoca `SdkHttpError` un'interruzione del servizio non è una prova dell'epoca su Streamable HTTP `EraNegotiationFailed`nessuna risposta entro il timeout del probe causa il rifiuto con RequestTimeout | Un probe bloccato causa il rifiuto con |
| codice > su HTTP. Non esegue il fallback. Usa uno stub. | Come sopra `SdkError` un 400 vuoto al probe `RequestTimeout` ripiega su 2025-11-25 in modalità automatica | Un 400 vuoto ripiega su |
| , quindi > e | funzionano. `initialize`Streamable HTTP: su 400, il client `tools/list` DOVREBBE `tools/call` esaminare il corpo della risposta»; un corpo vuoto significa «ripiega su | Streamable HTTP "**un 400 vuoto al probe** fallisce in modalità pin invece di ripiegare `initialize`" ([Lo stesso 400 causa il rifiuto con](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| in modalità pin. > Come sopra | non supportato non significa non riuscito `EraNegotiationFailed` segnala una funzionalità mancante e uno strumento mancante come non supportati, senza inviarli | e |
| sono > . Né | `resources` né `get_alerts` viene inviato. `unsupported`Esercitazione: non supportato e non riuscito richiedono correzioni diverse `resources/list` un errore di autorizzazione è un fallimento, mai un downgrade `tools/call` una chiamata tools | negata è un errore e la sessione resta su 2026-07-28 |
| con > è/, l'epoca resta | `-32010` e non viene inviata alcuna `tools/call` . Con il token, la chiamata ha `failed`Esercitazione: correggi le credenziali, non eseguire mai un downgrade `modern`un errore di autorizzazione è un fallimento, mai un downgrade `initialize` la modalità automatica di SDK 2.4.0 interpreta come legacy un probe stdio negato e invia initialize `ok`. | Con |
| , il probe riceve > e | invia comunque `--guard-discover`. Registra il comportamento dell'SDK. `-32010`stdio, alla lettera: «qualsiasi altro errore ... il server è legacy» `'auto'` un errore di autorizzazione è un fallimento, mai un downgrade `initialize` il controllo del laboratorio interrompe un probe stdio negato prima di initialize | rifiuta |
| con > prima che venga inviato | `refusePermissionFallback()` . `connect()` Esercitazione: la deroga intenzionale del laboratorio alla formulazione letterale `PermissionDeniedError` un errore di autorizzazione è un fallimento, mai un downgrade `initialize` anche la modalità pin interrompe un probe stdio negato prima di initialize | La modalità pin rifiuta con |
| e viene inviato solo > . | Versionamento, come sopra: fallimento deterministico `EraNegotiationFailed`Versionamento, come sopra: fallimento deterministico `server/discover` Versionamento, come sopra: fallimento deterministico | Versionamento, come sopra: fallimento deterministico |
| contenuto strutturato che non rispetta lo schema di output > viene rifiutato dal client e segnalato come non riuscito (moderno, legacy) | Con `--bad-output`, `callTool()` genera `ProtocolError` `-32602` "Structured content does not match the tool's output schema", in entrambe le modalità. Il contenuto errato è sul wire, quindi lo strumento è stato eseguito. | [Strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "I server **MUST** devono fornire risultati strutturati conformi a questo schema" e "i client **SHOULD** convalidare i risultati strutturati rispetto a questo schema" |
| contenuto strutturato che non rispetta lo schema di output > non viene controllato da SDK 2.4.0 quando callTool() viene eseguito prima di listTools() | Senza una precedente `listTools()`, `callTool()` restituisce il contenuto errato senza errori. Registra il comportamento dell'SDK. | Come sopra |

## Comportamento osservato dell'SDK

Questi risultati provengono dalle esecuzioni dei test del 2026-12-05 con SDK 2.4.0, Node.js 26.14.0
e Python 3.13.14 su Windows.

- **Il test stdio viene eseguito in un processo fratello.** La classe base
  `StdioClientTransport` esegue il test in un secondo processo di breve durata, quindi la tua
  traccia della sessione non mostra mai `server/discover`. Usa una sottoclasse, come
  `InPlaceStdioClientTransport`, se ti serve eseguire il test nella stessa traccia.
- **L'autenticazione HTTP non seleziona mai una modalità.** Un 401 restituisce
  `SdkHttpError(ClientHttpAuthentication)` e un 403 senza altro restituisce
  `SdkHttpError(ClientHttpForbidden)`. Un 403 con
  `error="insufficient_scope"` restituisce `InsufficientScopeError` invece: il
  percorso di escalation dell'ambito del trasporto genera l'errore quando non hai configurato un
  provider OAuth e l'errore arriva a `connect()` invariato. Gestisci entrambi i casi se
  gestisci 403. Python SDK 2.3.0 effettua il fallback con un 401 senza altro; TypeScript SDK
  2.4.0 no.
- **Un errore di autorizzazione nel test stdio seleziona una modalità.** `'auto'`
  tratta `-32010` come qualsiasi altro errore non riconosciuto e invia `initialize`.
  Questo segue alla lettera la regola stdio, ma nasconde il vero problema.
  Usa la modalità pin o una guardia come `refusePermissionFallback()`.
- **La convalida dell'output richiede una cache già popolata.** `callTool()` controlla
  `structuredContent` rispetto allo `outputSchema` memorizzato nella cache da una precedente
  `listTools()`, in entrambe le modalità. Senza quella chiamata, non convalida. Ecco
  perché `tryTool()` elenca prima gli strumenti.
- **Un peer stdio non reattivo raggiunge `initialize`.** Il silenzio nel test stdio
  indica la modalità legacy, quindi `'auto'` invia `initialize` e poi va in timeout con
  `RequestTimeout`. Passa `{ timeout }` a `connect()` per limitare il tempo di attesa.

## Non verificato

**UNVERIFIED:**

- **Linux e macOS.** La suite è stata eseguita solo su Windows. La CI di esempio la esegue su
  Linux e nessuna esecuzione CI l'ha ancora eseguita.
- **Il `-32022` nuovo tentativo correttivo.** La suite Python verifica che un client
  effettui un solo nuovo tentativo con una versione condivisa dopo `-32022`. Questa implementazione non lo fa, perché
  servirebbe un client che proponga prima una versione sconosciuta. L'opzione dell'SDK
  `supportedProtocolVersions` potrebbe consentirlo, ma non è stata testata.
- **`-32020` e `-32021` nel test.** Nessun peer simulato invia questi valori, quindi la gestione da parte dell'SDK
  non è stata eseguita.
- **Pubblico `npm ci`.** Il lockfile registra il proxy npm interno che gli
  altri lockfile inclusi nel repository utilizzano. `npm ci` dal registry pubblico non è stato
  eseguito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->