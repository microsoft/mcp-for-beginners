# TypeScript-migreringskort

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd det här kortet för att flytta en TypeScript-MCP-server och -klient från v1
`@modelcontextprotocol/sdk` paketet (november 2025 och tidigare) till v2.4.0:s
modulära paket (2026-07-28). Varje API-namn här har kontrollerats mot
[v2.4.0-taggen](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
i SDK-källkoden.

> [!IMPORTANT]
> Steg 5 kördes med Node.js 26.14.0 och Python 3.13.14 (2026-12-04). De
> övriga kodsnuttarna kördes inte separat. Deras API-namn och citerade beteende
> kommer från den taggade källkoden och dokumentationen som länkas till i varje avsnitt.

De två officiella guiderna är:

- [Uppgradering från v1.x till v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  paketbytet.
- [Stöd för revisionen 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  protokollbytet. Radnumren nedan hänvisar till den här filen om inget annat anges.

## Steg 1: Lämna v1-monoliten

v1 levererades med allt i `@modelcontextprotocol/sdk`. v2 delar upp det:

| Paket | Version | Vad du importerar från det |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio finns i `./stdio` undersökvägen: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio finns i `./stdio` undersökvägen: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstanter. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node-adaptern har sin egen versionsserie. |

Kör codemodden i paketroten, inte `./src`, eftersom den också skriver om
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemodden hanterar de flesta namnbyten. De du kommer att märka:

- **Stdio-importer flyttas till en undersökväg**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` blir
  `@modelcontextprotocol/client/stdio`.
- **Den variadiska `server.tool()` tas bort**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Använd `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` är nu `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokala fel är `SdkError`, och HTTP-fel är
  `SdkHttpError` med en typad `.status`.

## Steg 2: Uppgraderingen ensam talar fortfarande 2025-11-25

Paketflytten ändrar inte wire-protokollet. Uppgraderingsguiden säger det i steg 7
(`SKILL.md` L38-44): en server som fortfarande anropar
`server.connect(new StdioServerTransport())` betjänar bara klienter från 2025-eran, och
”en klient som är låst till 2026-07-28 kan inte ansluta till den”. På klientsidan,
”Som standard `Client.connect()` utför samma 2025 `initialize` handskakning
som v1.x, byte för byte” (L43-44).

Alltså är en handbyggd standardklient fortfarande en äldre klient:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Steg 3: Aktivera det på klienten

Lägg till `versionNegotiation` i klientalternativen (L47-58;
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

`VersionNegotiationMode` är `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
och `getNegotiatedProtocolVersion()` finns vid `client.ts` L1397 och L1386.

| `mode` | Vad som händer med en motpart som bara stöder 2025 |
| --- | --- |
| saknas eller är `'legacy'` (standard) | Ingen avsökning. `initialize`, som i v1. |
| `'auto'` | Avsöker `server/discover`, och faller sedan tillbaka till `initialize`. `getProtocolEra()` returnerar `'legacy'`. |
| `{ pin: '2026-07-28' }` | Ingen återgång. `connect()` avvisar med `SdkError(EraNegotiationFailed)` (L57-58; ”ingen återgång i pin-läge” vid `versionNegotiation.ts` L528-530). |

Pinnaraden är den här labbens regel om att ”tyst nedgradering misslyckas”, inbyggd i SDK:t.

### Vad `'auto'` betraktar som belägg för protokoll-era

Guidens avsökningspolicy (L68-89) motsvarar specifikationens
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
och
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
regler för bakåtkompatibilitet, och den är striktare än Python SDK 2.3.0 när det gäller autentisering:

- **Autentisering väljer aldrig protokoll-era.** ”En HTTP `401` eller `403` som avvisar avsökningen är
  aldrig belägg för protokoll-era.” `connect()` avvisar med en `SdkHttpError` vars kod är
  `ClientHttpAuthentication` eller `ClientHttpForbidden`, och gör ingen återgång
  (L75-82). I källkoden klassificerar avsökningen detta som `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ett 5xx-fel är inte heller belägg för protokoll-era.** Den avvisar med
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Tidsgränserna beror på transporten.** På stdio innebär uteblivet svar inom `timeoutMs`
  att det är äldre, så klienten faller tillbaka. På HTTP avvisar den med
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` finns vid
  `versionNegotiation.ts` L53.
- **Stdio-avsökningen körs i en syskonprocess.** På `StdioClientTransport`, gör
  SDK:t avsökningen från en kortlivad andra process. Din sessions egen process
  ser aldrig `server/discover` (L91-98). Guidens motivering: rmcp-servrar avslutas
  vid varje begäran som anländer före `initialize`. Därför visar en TypeScript-inspelning av wire-trafiken
  av en återgång inte avsökningen på samma sätt som Python-spårningen i den här labben
  gör. Spela in syskonprocessen eller kontrollera `getProtocolEra()`.

Guiden säger också vilka som inte bör ha `'auto'`som standard: CLI-verktyg som startas per anrop
och felsökningsverktyg, eftersom avsökningen ändrar inspelade transkript (L118-123).

## Steg 4: Hantera båda protokoll-erorna på servern

En server byggd på `McpServer` ändras inte. Det är startpunkten som gör det.

**Stdio.** Ersätt `await server.connect(new StdioServerTransport())` med
`serveStdio(() => buildServer())` från `@modelcontextprotocol/server/stdio`
(L197-213). Skicka med `{ legacy: 'reject' }` för att avvisa öppningar från 2025-eran. Alternativet
deklareras som `legacy?: 'serve' | 'reject'` vid
`packages/server/src/server/serveStdio.ts` L98, och `serveStdio` finns vid L375.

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

**HTTP.** Använd `createMcpHandler(factory)` från `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Standardläget `legacy: 'stateless'`
hanterar förfrågningar från 2025-eran utan sessioner, och `'reject'` avvisar dem
(`createMcpHandler.ts` L168). I Node, omslut det en gång med `toNodeHandler(handler)`
från `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Om du har en sessionsbaserad v1 HTTP-server, dirigera 2025-trafiken till den med
`isLegacyRequest(request)` framför en `{ legacy: 'reject' }` hanterare
(L157-174).

SDK:ts eget
[exempel med stöd för båda protokoll-erorna](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
visar båda: `serveStdio(buildServer)` (`server.ts` L47) och
`createMcpHandler(buildServer)` (`server.ts` L50), med en klient som ansluter
en gång med `mode: 'legacy'` och en gång med `mode: 'auto'` (`client.ts` L24-43).

## Steg 5: Kör det gemensamma transkriptet

Den [TypeScript-lösningen till lektionen om tillståndslös kärna](../../17-stateless-core/solution/typescript/README.md)
använder redan `serveStdio(..., { legacy: 'reject' })` och
`createMcpHandler(..., { legacy: 'reject' })` med paket låsta till 2.4.0
och Node-adaptern till 2.1.2. Använd Node.js 26.14.0 och Python 3.13.17. Från
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Förvänta dig att `Ran 1 test` och `OK`. `npm test` kör det här transkriptet efter lektionens egen
körning `test_protocol.py`, och exempel på CI kör `npm test`testet
återuppspelar det gemensamma
[wire-transkriptet](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), samma transkript som
alla andra språk återuppspelar.

### Känt problem: SDK 2.4.0 stdio kontrollerar versionen endast vid öppning

Specifikationen säger att om en server inte implementerar den begärda versionen ska den
**MÅSTE** svara med `UnsupportedProtocolVersionError`, och att ”servern
accepterar eller avvisar varje begäran oberoende”
([Protokollversionsförhandling](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

I SDK 2.4.0 `serveStdio` klassificerar endast öppningsmeddelandena. Efter det
första moderna anropet som inte är `server/discover`, låses anslutningen
och senare anrop skickas direkt till servern utan versionskontroll. Transkriptets
steg `unsupported-version` fångade detta: efter `tools/list` vid
`2026-07-28`, en `tools/list` som hävdade `1900-01-01` returnerade ett resultat i stället
för `-32022`. HTTP-hanteraren påverkas inte, eftersom den kontrollerar varje begäran.

Lektionens server kringgår problemet med en liten `VersionCheckedStdio`
transport, som skickas via `serveStdio`s `transport` alternativ. Transporten
svarar på varje begäran som anger en version som inte stöds med `-32022` och
`supported` värdena `requested` , och skickar vidare allt annat. Ta bort
när en SDK-version kontrollerar varje stdio-begäran. **OBEKRÄFTAT:** om en
senare SDK-version åtgärdar detta. Inget ärende har rapporterats uppströms från den här
kursen.

## Steg 6: Kör övningen med den gamla motparten

Den [TypeScript-lösningen för den gamla motparten](../solution/typescript/README.md) kör
`@modelcontextprotocol/client` 2.4.0 mot samma frysta Python-motparter som
Python-lösningen, och spelar in varje meddelande på wire-nivå. Använd Node.js
26.14.0 och Python 3.10 eller senare. Från
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Förvänta dig att `tests 30` och `pass 30`. Testerna bekräftar lägestabellen i steg 3:
`'auto'` förblir i modernt läge mot en motpart från 2026-07-28, faller tillbaka till `initialize`
för varje svar på en äldre avsökning, och `{ pin: '2026-07-28' }` avvisar med
`EraNegotiationFailed` före `initialize`. De observerade också följande detaljer,
som inte uttrycks i punkterna i steg 3:

- **Syskonavsökningen döljer protokoll-eran för din egen spårning.** Med
  `StdioClientTransport`, innehåller sessionsspårningen ingen `server/discover`, så den
  kan inte bevisa `2026-07-28` heller. En tom underklass av
  `StdioClientTransport` avsöker i sessionens egen process, där du kan
  spela in den.
- **Ett 403-fel kan komma ut som `InsufficientScopeError`.** Ett rent 403-fel ger
  `SdkHttpError(ClientHttpForbidden)`, men ett 403-fel med
  `error="insufficient_scope"` och ingen OAuth-leverantör ger
  `InsufficientScopeError`, vilket inte är en `SdkError`. Ingetdera skickar
  `initialize`.
- **På stdio väljer ett behörighetsfel vid probe-kontrollen faktiskt en era.** Om
  kontrollen får `-32010`, `'auto'` behandlar det som äldre format och skickar `initialize`.
  Använd pin-läge eller avvisa själv reservlösningen, som lösningens
  `refusePermissionFallback()` gör. Det skyddet är den här labbens praxis, inte
  en specifikationsregel.
- **Validering av utdata kräver `listTools()` först.** `callTool()` avvisar
  strukturerat innehåll som bryter mot verktygets `outputSchema`, i båda epokerna, men
  bara när en tidigare `listTools()` cachade schemat.

Gå tillbaka till [lektionens översikt](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->