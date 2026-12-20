# Scheda per la migrazione di TypeScript

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa questa scheda per trasferire un server e un client MCP TypeScript dal
`@modelcontextprotocol/sdk` pacchetto (e precedenti) ai pacchetti modulari
modulari (2026-07-28). Ogni nome API qui è stato verificato rispetto al
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
del codice sorgente dell'SDK.

> [!IMPORTANT]
> Il passaggio 5 è stato eseguito con Node.js 26.14.0 e Python 3.13.14 (2026-12-04). Gli
> altri frammenti non sono stati eseguiti separatamente. I nomi delle API e i comportamenti citati
> provengono dal codice sorgente e dalla documentazione collegati in ogni sezione.

Le due guide ufficiali sono:

- [Aggiornamento da v1.x a v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  lo spostamento dei pacchetti.
- [Supporto della revisione 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  lo spostamento del protocollo. I numeri di riga qui sotto si riferiscono a questo file, salvo diversa indicazione.

## Passaggio 1: abbandonare il monolite v1

v1 includeva tutto in `@modelcontextprotocol/sdk`. v2 lo suddivide:

| Pacchetto | Versione | Cosa importare da esso |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio si trova nel `./stdio` sottopercorso: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio si trova nel `./stdio` sottopercorso: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` costanti. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. L'adattatore Node ha una propria sequenza di versioni. |

Esegui il codemod nella radice del pacchetto, non in `./src`, perché riscrive anche
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Il codemod gestisce la maggior parte delle rinominazioni. Quelle che noterai:

- **Gli import di Stdio si spostano in un sottopercorso**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` diventa
  `@modelcontextprotocol/client/stdio`.
- **Il metodo variadico `server.tool()` viene rimosso**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Usa `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ora è `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Gli errori locali sono `SdkError`, mentre gli errori HTTP sono
  `SdkHttpError` con un `.status`.

## Passaggio 2: il solo aggiornamento continua a usare il protocollo 2025-11-25

Lo spostamento dei pacchetti non modifica il protocollo di comunicazione. La guida all'aggiornamento lo chiarisce al passaggio 7
(`SKILL.md` L38-44): un server che continua a chiamare
`server.connect(new StdioServerTransport())` serve solo client dell'era 2025 e
«un client fissato a 2026-07-28 non può connettersi». Dal lato client,
«Per impostazione predefinita, `Client.connect()` esegue lo stesso handshake del 2025 `initialize` handshake
di v1.x, byte per byte» (L43-44).

Quindi un client predefinito creato manualmente è ancora un client legacy:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Passaggio 3: attivare esplicitamente la nuova versione sul client

Aggiungi `versionNegotiation` alle opzioni del client (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` è `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
e `getNegotiatedProtocolVersion()` si trovano a `client.ts` L1397 e L1386.

| `mode` | Comportamento con un peer che supporta solo il 2025 |
| --- | --- |
| assente o `'legacy'` (predefinito) | Nessuna sonda. `initialize`, come in v1. |
| `'auto'` | Esegue una sonda `server/discover`, poi ripiega su `initialize`. `getProtocolEra()` restituisce `'legacy'`. |
| `{ pin: '2026-07-28' }` | Nessun ripiego. `connect()` rifiuta con `SdkError(EraNegotiationFailed)` (L57-58; «nessun ripiego in modalità pin» in `versionNegotiation.ts` L528-530). |

La riga pin esprime la regola di questo laboratorio «il downgrade silenzioso non riesce», integrata nell'SDK.

### Cosa `'auto'` considera prova dell'epoca

La politica di sondaggio della guida (L68-89) corrisponde alle regole delle specifiche per
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
e
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
sulla compatibilità con le versioni precedenti, ed è più rigorosa dell'SDK Python 2.3.0 per quanto riguarda l'autenticazione:

- **L'autenticazione non seleziona mai un'epoca.** «Un HTTP `401` o `403` il rifiuto della sonda non costituisce
  mai una prova dell'epoca». `connect()` rifiuta con un `SdkHttpError` il cui codice è
  `ClientHttpAuthentication` o `ClientHttpForbidden`, senza eseguire il ripiego
  (L75-82). Nel codice sorgente, la sonda lo classifica come `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Neanche un 5xx è una prova dell'epoca.** Rifiuta con
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **I timeout dipendono dal trasporto.** Con stdio, nessuna risposta entro `timeoutMs`
  significa legacy, quindi il client ripiega. Con HTTP, rifiuta con
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` si trova a
  `versionNegotiation.ts` L53.
- **La sonda stdio viene eseguita in un processo fratello.** Su `StdioClientTransport`, l'
  SDK esegue la sonda da un secondo processo di breve durata. Il processo della sessione
  non rileva mai `server/discover` (L91-98). La motivazione indicata dalla guida: i server rmcp terminano
  per qualsiasi richiesta che arrivi prima di `initialize`. Quindi una registrazione del traffico TypeScript
  di un ripiego non mostrerà la sonda come fa la traccia Python di questo laboratorio.
  Registra il processo fratello oppure controlla `getProtocolEra()`.

La guida indica anche chi non dovrebbe usare `'auto'`per impostazione predefinita: CLI che avviano un processo per invocazione
e strumenti di debug, perché la sonda modifica le trascrizioni registrate (L118-123).

## Passaggio 4: servire entrambe le epoche sul server

Un server basato su `McpServer` non cambia. Cambia il suo punto di ingresso.

**Stdio.** Sostituisci `await server.connect(new StdioServerTransport())` con
`serveStdio(() => buildServer())` da `@modelcontextprotocol/server/stdio`
(L197-213). Passa `{ legacy: 'reject' }` per rifiutare le aperture dell'era 2025. L'opzione
è dichiarata come `legacy?: 'serve' | 'reject'` in
`packages/server/src/server/serveStdio.ts` L98, e `serveStdio` si trova a L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Usa `createMcpHandler(factory)` da `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Per impostazione predefinita, `legacy: 'stateless'`
serve le richieste dell'era 2025 senza sessioni e `'reject'` le rifiuta
(`createMcpHandler.ts` L168). Su Node, avvolgilo una volta con `toNodeHandler(handler)`
da `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Se hai un server HTTP v1 con sessioni, instrada il traffico 2025 verso di esso usando
`isLegacyRequest(request)` davanti a un gestore `{ legacy: 'reject' }` gestore
(L157-174).

L'esempio
[dell'SDK](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
per entrambe le epoche `serveStdio(buildServer)` (`server.ts` mostra entrambe:) L47
`createMcpHandler(buildServer)` (`server.ts` e)L50
, con un client che si connette `mode: 'legacy'` una volta con `mode: 'auto'` (`client.ts` e una volta con).

## L24-43

Passaggio 5: eseguire la trascrizione condivisa [La soluzione TypeScript della lezione](../../17-stateless-core/solution/typescript/README.md)
sul nucleo senza stato `serveStdio(..., { legacy: 'reject' })` utilizza già
`createMcpHandler(..., { legacy: 'reject' })` e
con i pacchetti fissati alla versione 2.4.0 e l'adattatore Node alla 2.1.2. Usa Node.js 26.14.0 e Python 3.13.17. Da
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Aspettati `Ran 1 test` e `OK`. `npm test` esegue questa trascrizione dopo il
proprio `test_protocol.py`della lezione, e alcuni test CI eseguono `npm test`. Il test
riproduce la
[trascrizione del protocollo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), la stessa riprodotta da
tutte le altre lingue.

### Problema noto: i controlli stdio dell'SDK 2.4.0 verificano la versione solo durante l'apertura

La specifica dice che, se un server non implementa la versione richiesta, deve
**OBBLIGATORIAMENTE** rispondere con `UnsupportedProtocolVersionError`e che «il server
accetta o rifiuta ogni richiesta in modo indipendente»
([Negoziazione della versione del protocollo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Nell'SDK 2.4.0, `serveStdio` classifica solo i messaggi di apertura. Dopo la
prima richiesta moderna che non è `server/discover`, la connessione viene fissata
e le richieste successive passano direttamente al server senza controllo della versione. Il
passaggio `unsupported-version` della trascrizione ha rilevato il problema: dopo `tools/list` a
`2026-07-28`, un `tools/list` che dichiarava `1900-01-01` ha restituito un risultato invece
di `-32022`. Il gestore HTTP non è interessato, perché controlla ogni richiesta.

Il server della lezione aggira il problema con un piccolo `VersionCheckedStdio`
trasporto, passato attraverso l'opzione `serveStdio`di `transport` . Il trasporto
risponde a qualsiasi richiesta che dichiari una versione non supportata con `-32022` i valori
`supported` e `requested` , e inoltra tutto il resto. Rimuovilo
quando una versione dell'SDK controllerà ogni richiesta stdio. **NON VERIFICATO:** se una
versione successiva dell'SDK risolve il problema. Per questo corso non è stato segnalato alcun problema a monte.
corso.

## Passaggio 6: eseguire l'esercizio con peer meno recenti

La soluzione TypeScript [dell'esercizio con peer meno recenti](../solution/typescript/README.md) esegue
`@modelcontextprotocol/client` la versione 2.4.0 contro gli stessi peer Python congelati della
soluzione Python e registra ogni messaggio sul protocollo. Usa Node.js
26.14.0 e Python 3.10 o versioni successive. Da
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Aspettati `tests 30` e `pass 30`. I test confermano la tabella delle modalità del passaggio 3:
`'auto'` rimane moderna con un peer 2026-07-28 e ripiega su `initialize`
per ogni risposta legacy alla sonda, mentre `{ pin: '2026-07-28' }` rifiuta con
`EraNegotiationFailed` prima di `initialize`. Hanno inoltre rilevato questi dettagli,
non specificati nei punti del passaggio 3:

- **La sonda del processo fratello nasconde l'epoca nella traccia del tuo processo.** Con
  `StdioClientTransport`, la traccia della sessione non contiene `server/discover`, quindi
  non può provarlo `2026-07-28` . Una sottoclasse vuota di
  `StdioClientTransport` esegue la sonda nel processo della sessione, dove puoi
  registrarla.
- **Un 403 può emergere come `InsufficientScopeError`.** Un 403 semplice restituisce
  `SdkHttpError(ClientHttpForbidden)`, ma un 403 con
  `error="insufficient_scope"` e senza un provider OAuth restituisce
  `InsufficientScopeError`, che non è un `SdkError`. Nessuno dei due invia
  `initialize`.
- **Su stdio, un errore di autorizzazione durante il probe determina effettivamente l'era.** Se il
  probe riceve `-32010`, `'auto'` lo considera legacy e invia `initialize`.
  Usa la modalità pin oppure rifiuta tu stesso il fallback, come fa il
  `refusePermissionFallback()` della soluzione. Questa protezione è una prassi di questo laboratorio, non
  una regola della specifica.
- **La convalida dell'output richiede `listTools()` per prima cosa.** `callTool()` rifiuta
  contenuti strutturati che violano lo `outputSchema`, in entrambe le versioni, ma
  solo quando in precedenza `listTools()` aveva memorizzato nella cache lo schema.

Torna alla [panoramica della lezione](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->