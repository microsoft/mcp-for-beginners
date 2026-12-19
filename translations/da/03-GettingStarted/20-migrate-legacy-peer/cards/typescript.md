# TypeScript-migrationskort

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug dette kort til at flytte en TypeScript-MCP-server og -klient fra v1
`@modelcontextprotocol/sdk` pakken (2025-11-25 og tidligere) til v2.4.0
modulære pakker (2026-07-28). Hvert API-navn her blev kontrolleret mod
[v2.4.0-tagget](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
i SDK-kilden.

> [!IMPORTANT]
> Trin 5 blev kørt med Node.js 26.14.0 og Python 3.13.14 (2026-12-04).
> De øvrige kodestykker blev ikke kørt separat. Deres API-navne og citerede funktionsmåde
> stammer fra den taggede kildekode og dokumentation, der er linket til i hvert afsnit.

De to officielle vejledninger er:

- [Opgradering fra v1.x til v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  flytningen af pakker.
- [Understøttelse af revisionen 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  flytningen af protokollen. Linjenumrene nedenfor henviser til denne fil, medmindre andet er angivet.

## Trin 1: Forlad v1-monolitten

v1 leverede alt i `@modelcontextprotocol/sdk`. v2 opdeler det:

| Pakke | Version | Hvad du importerer fra den |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio findes i `./stdio` understien: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio findes i `./stdio` understien: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstanter. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node-adapteren har sin egen versionsrækkefølge. |

Kør codemod'en ved pakkens rod, ikke `./src`, fordi den også omskriver
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod'en håndterer de fleste omdøbninger. Dem, du vil lægge mærke til:

- **Stdio-importer flyttes til en understi**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` bliver til
  `@modelcontextprotocol/client/stdio`.
- **Den variadiske `server.tool()` fjernes**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Brug `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` er nu `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokale fejl er `SdkError`, og HTTP-fejl er
  `SdkHttpError` med en typet `.status`.

## Trin 2: Opgraderingen alene taler stadig 2025-11-25

Flytning af pakker ændrer ikke forbindelsesprotokollen. Opgraderingsvejledningen siger det i trin 7
(`SKILL.md` L38-44): en server, der stadig kalder
`server.connect(new StdioServerTransport())` betjener kun klienter fra 2025-æraen, og
»en klient fastlåst til 2026-07-28 kan ikke oprette forbindelse til den«. På klientsiden,
»Som standard `Client.connect()` udfører det samme handshake fra 2025 `initialize` handshake
som v1.x, byte for byte« (L43-44).

Så en håndbygget standardklient er stadig en ældre klient:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Trin 3: Tilvælg det på klienten

Tilføj `versionNegotiation` til klientindstillingerne (L47-58;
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

`VersionNegotiationMode` er `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
og `getNegotiatedProtocolVersion()` findes ved `client.ts` L1397 og L1386.

| `mode` | Hvad der sker med en peer, der kun understøtter 2025 |
| --- | --- |
| fraværende eller `'legacy'` (standard) | Ingen probe. `initialize`, som i v1. |
| `'auto'` | Prober `server/discover`og falder derefter tilbage til `initialize`. `getProtocolEra()` returnerer `'legacy'`. |
| `{ pin: '2026-07-28' }` | Ingen fallback. `connect()` afviser med `SdkError(EraNegotiationFailed)` (L57-58; »ingen fallback i pin-tilstand« ved `versionNegotiation.ts` L528-530). |

Rækken for pin-tilstand er denne labs regel om, at »stille nedgradering fejler«, indbygget i SDK'et.

### Hvad `'auto'` betragter som tegn på en æra

Vejledningens probepolitik (L68-89) stemmer overens med specifikationens
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
og
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
regler for bagudkompatibilitet, og den er strengere end Python SDK 2.3.0 med hensyn til godkendelse:

- **Godkendelse vælger aldrig en æra.** »En HTTP `401` eller `403` afvisning af proben er
  aldrig tegn på en æra«. `connect()` afviser med en `SdkHttpError` hvis kode er
  `ClientHttpAuthentication` eller `ClientHttpForbidden`, og falder ikke tilbage
  (L75-82). I kilden klassificerer proben det som `'auth-required'`
  (`versionNegotiation.ts` L410).
- **En 5xx er heller ikke tegn på en æra.** Den afviser med
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Tidsgrænser afhænger af transporten.** På stdio betyder intet svar inden for `timeoutMs`
  at det er en ældre version, så klienten falder tilbage. På HTTP afviser den med
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` findes ved
  `versionNegotiation.ts` L53.
- **Stdio-proben kører i en søsterproces.** På `StdioClientTransport`,
  SDK'et prober fra en kortlivet anden proces. Din sessions egen proces
  ser aldrig `server/discover` (L91-98). Vejledningens begrundelse: rmcp-servere afsluttes
  ved enhver anmodning, der ankommer før `initialize`. Derfor vil en TypeScript-trådoptagelse
  af en fallback ikke vise proben, sådan som denne labs Python-sporing
  gør. Optag søsterprocessen, eller kontrollér `getProtocolEra()`.

Vejledningen siger også, hvem der ikke bør bruge standardværdien `'auto'`: CLI-værktøjer, der startes for hver kørsel,
og fejlfindingsværktøjer, fordi proben ændrer de optagede transskripter (L118-123).

## Trin 4: Betjen begge æraer på serveren

Bygget på `McpServer` ændres ikke. Dets indgangspunkt gør.

**Stdio.** Erstat `await server.connect(new StdioServerTransport())` med
`serveStdio(() => buildServer())` fra `@modelcontextprotocol/server/stdio`
(L197-213). Angiv `{ legacy: 'reject' }` for at afvise åbninger fra 2025-æraen. Indstillingen
er deklareret som `legacy?: 'serve' | 'reject'` ved
`packages/server/src/server/serveStdio.ts` L98, og `serveStdio` findes ved L375.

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

**HTTP.** Brug `createMcpHandler(factory)` fra `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Standardindstillingen `legacy: 'stateless'`
betjener anmodninger fra 2025-æraen uden sessioner og `'reject'` afviser dem
(`createMcpHandler.ts` L168). På Node skal du pakke den ind én gang med `toNodeHandler(handler)`
fra `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Hvis du har en sessionsbaseret v1-HTTP-server, skal du dirigere 2025-trafik til den med
`isLegacyRequest(request)` foran en `{ legacy: 'reject' }` handler
(L157-174).

SDK'ets eget
[eksempel på begge æraer](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
viser begge: `serveStdio(buildServer)` (`server.ts` L47) og
`createMcpHandler(buildServer)` (`server.ts` L50), med en klient, der opretter forbindelse
én gang med `mode: 'legacy'` og én gang med `mode: 'auto'` (`client.ts` L24-43).

## Trin 5: Kør det fælles transskript

Den [TypeScript-løsning til lektionen om den tilstandsløse kerne](../../17-stateless-core/solution/typescript/README.md)
bruger allerede `serveStdio(..., { legacy: 'reject' })` og
`createMcpHandler(..., { legacy: 'reject' })` med pakker fastlåst til 2.4.0
og Node-adapteren på 2.1.2. Brug Node.js 26.14.0 og Python 3.13.17. Fra
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Forvent `Ran 1 test` og `OK`. `npm test` kører dette transskript efter lektionens egen
egen `test_protocol.py`, og eksempelvis kører CI `npm test`. Testen
genafspiller det fælles
[wire-transskript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), det samme som
alle andre sprog genafspiller.

### Kendt problem: SDK 2.4.0 stdio kontrollerer kun versionen under åbning

Specifikationen siger, at hvis en server ikke implementerer den anmodede version, skal den
**SKAL** svare med `UnsupportedProtocolVersionError`, og at »serveren
accepterer eller afviser hver anmodning uafhængigt«
([Forhandling af protokolversion](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

I SDK 2.4.0 `serveStdio` klassificerer kun åbningsmeddelelserne. Efter den
første moderne anmodning, der ikke er `server/discover`, fastlåses forbindelsen
og senere anmodninger sendes direkte videre til serveren uden versionskontrol. Transskriptets
trin `unsupported-version` opfangede dette: efter `tools/list` ved
`2026-07-28`, en `tools/list` der hævdede `1900-01-01` returnerede et resultat i stedet
for `-32022`. HTTP-handleren er ikke påvirket, fordi den kontrollerer hver anmodning.

Lektionens server omgår problemet med en lille `VersionCheckedStdio`
transport, der videregives via `serveStdio`s `transport` indstilling. Transporten
besvarer enhver anmodning, der angiver en ikke-understøttet version, med `-32022` og
`supported` og `requested` værdierne og sender alt andet videre. Fjern
den, når en SDK-version kontrollerer hver stdio-anmodning. **IKKE VERIFICERET:** om en
senere SDK-version løser dette. Der er ikke indsendt noget upstream-problem fra dette
kursus.

## Trin 6: Kør øvelsen med den gamle peer

Den [TypeScript-løsning til gamle peers](../solution/typescript/README.md) kører
`@modelcontextprotocol/client` 2.4.0 mod de samme fastfrosne Python-peers som
Python-løsningen og registrerer alle meddelelser på wire-niveau. Brug Node.js
26.14.0 og Python 3.10 eller nyere. Fra
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Forvent `tests 30` og `pass 30`. Testene bekræfter tilstandstabellen i trin 3:
`'auto'` forbliver moderne over for en peer fra 2026-07-28, falder tilbage til `initialize`
ved hvert svar på en ældre probe og `{ pin: '2026-07-28' }` afviser med
`EraNegotiationFailed` før `initialize`. De observerede også disse detaljer,
som punkterne i trin 3 ikke nævner:

- **Søsterproben skjuler æraen fra din egen sporing.** Med
  `StdioClientTransport`indeholder sessionens sporing ingen `server/discover`, så den
  kan ikke bevise `2026-07-28` heller. En tom underklasse af
  `StdioClientTransport` prober i sessionens egen proces, hvor du kan
  registrere det.
- **En 403 kan slippe igennem som `InsufficientScopeError`.** En nøgen 403 giver
  `SdkHttpError(ClientHttpForbidden)`, men en 403 med
  `error="insufficient_scope"` og uden en OAuth-udbyder giver
  `InsufficientScopeError`, hvilket ikke er en `SdkError`. Ingen af dem sender
  `initialize`.
- **På stdio vælger en tilladelsesfejl på proben faktisk en æra.** Hvis proben
  får `-32010`, `'auto'` behandler det som legacy og sender `initialize`.
  Brug pin-tilstand, eller afvis selv fallbacken, sådan som løsningens
  `refusePermissionFallback()` gør. Dette værn er praksis i dette laboratorium, ikke
  en specifikationsregel.
- **Validering af output kræver `listTools()` først.** `callTool()` afviser
  struktureret indhold, der bryder med værktøjets `outputSchema`, i begge æraer, men
  kun når en tidligere `listTools()` havde gemt skemaet i cachen.

Vend tilbage til [lektionens oversigt](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->