# Migreringskort for TypeScript

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk dette kortet til å flytte en TypeScript MCP-server og -klient fra v1
`@modelcontextprotocol/sdk` pakken (2025-11-25 og tidligere) til v2.4.0
modulære pakker (2026-07-28). Alle API-navnene her er kontrollert mot
[v2.4.0-taggen](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
i SDK-kildekoden.

> [!IMPORTANT]
> Trinn 5 ble kjørt med Node.js 26.14.0 og Python 3.13.14 (2026-12-04). De
> andre kodeeksemplene ble ikke kjørt separat. API-navnene og den beskrevne oppførselen
> kommer fra den taggede kildekoden og dokumentasjonen det lenkes til i hver del.

De to offisielle veiledningene er:

- [Oppgradering fra v1.x til v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  endringen av pakker.
- [Støtte for revisjonen 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  endringen av protokollen. Linjenumrene nedenfor viser til denne filen med mindre annet er angitt.

## Trinn 1: Gå bort fra v1-monolitten

v1 leverte alt i `@modelcontextprotocol/sdk`. v2 deler det opp:

| Pakke | Versjon | Hva du importerer fra den |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio ligger i `./stdio` undermodulen: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio ligger i `./stdio` undermodulen: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstanter. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node-adapteren har sin egen versjonsserie. |

Kjør codemod-en i pakkeroten, ikke i `./src`, for den skriver også om
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod-en håndterer de fleste navneendringene. De du vil legge merke til:

- **Stdio-importer flyttes til en undermodul**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` blir til
  `@modelcontextprotocol/client/stdio`.
- **Den variadiske `server.tool()` fjernes**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Bruk `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` er nå `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokale feil er `SdkError`, og HTTP-feil er
  `SdkHttpError` med en typet `.status`.

## Trinn 2: Oppgraderingen alene snakker fortsatt 2025-11-25

Det å flytte pakker endrer ikke protokollen. Oppgraderingsveiledningen sier det i trinn 7
(`SKILL.md` L38-44): en server som fortsatt kaller
`server.connect(new StdioServerTransport())` betjener bare klienter fra 2025-æraen, og
«en klient som er låst til 2026-07-28, kan ikke koble til den». På klientsiden
«Som standard `Client.connect()` utfører den samme 2025 `initialize` håndtrykk
som v1.x, byte for byte» (L43-44).

Så en håndbygd standardklient er fortsatt en eldre klient:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Trinn 3: Slå på støtte på klienten

Legg til `versionNegotiation` i klientalternativene (L47-58;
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

`VersionNegotiationMode` er ved `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
og `getNegotiatedProtocolVersion()` står ved `client.ts` L1397 og L1386.

| `mode` | Hva skjer med en motpart som bare støtter 2025 |
| --- | --- |
| mangler eller `'legacy'` (standard) | Ingen probing. `initialize`, som i v1. |
| `'auto'` | Utfører probing `server/discover`, og faller deretter tilbake til `initialize`. `getProtocolEra()` returnerer `'legacy'`. |
| `{ pin: '2026-07-28' }` | Ingen tilbakefall. `connect()` avviser med `SdkError(EraNegotiationFailed)` (L57-58; «ingen tilbakefall i låsemodus» ved `versionNegotiation.ts` L528-530). |

Låseraden er denne labens regel om at «stille nedgradering feiler», innebygd i SDK-en.

### Hva `'auto'` regner som bevis på protokollæra

Veiledningens policy for probing (L68-89) samsvarer med spesifikasjonens regler for
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
og
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
for bakoverkompatibilitet, og den er strengere enn Python SDK 2.3.0 når det gjelder autentisering:

- **Autentisering velger aldri protokollæra.** «En HTTP `401` eller `403` avvisning av probeforespørselen er
  aldri bevis på protokollæra.» `connect()` avviser med en `SdkHttpError` med koden
  `ClientHttpAuthentication` eller `ClientHttpForbidden`, og faller ikke tilbake
  (L75-82). I kildekoden klassifiserer probeforespørselen dette som `'auth-required'`
  (`versionNegotiation.ts` L410).
- **En 5xx-feil er heller ikke bevis på protokollæra.** Den avviser med
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Tidsavbrudd avhenger av transporten.** På stdio betyr manglende svar innen `timeoutMs`
  at motparten er eldre, så klienten faller tilbake. På HTTP avviser den med
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` står ved
  `versionNegotiation.ts` L53.
- **Stdio-probeforespørselen kjøres i en separat søsterprosess.** På `StdioClientTransport`, kjører
  SDK-en probeforespørselen fra en kortvarig, separat prosess. Prosessen i selve økten
  ser aldri `server/discover` (L91-98). Veiledningen forklarer at rmcp-servere avsluttes
  ved enhver forespørsel som kommer før `initialize`. Derfor vil et TypeScript-opptak av trafikken
  ikke vise probeforespørselen slik denne labens Python-sporing gjør.
  Ta opp søsterprosessen, eller sjekk `getProtocolEra()`.

Veiledningen sier også hvem som ikke bør ha `'auto'`som standard: CLI-er som startes for hver kjøring
og feilsøkingsverktøy, fordi probeforespørselen endrer opptatte transkripsjoner (L118-123).

## Trinn 4: Betjen begge protokollærene på serveren

En server som bygges med `McpServer` endres ikke. Inngangspunktet gjør det.

**Stdio.** Erstatt `await server.connect(new StdioServerTransport())` med
`serveStdio(() => buildServer())` fra `@modelcontextprotocol/server/stdio`
(L197-213). Send inn `{ legacy: 'reject' }` for å avvise tilkoblingsforsøk fra 2025-æraen. Alternativet
er deklarert som `legacy?: 'serve' | 'reject'` ved
`packages/server/src/server/serveStdio.ts` L98, og `serveStdio` står ved L375.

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

**HTTP.** Bruk `createMcpHandler(factory)` fra `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Standardinnstillingen `legacy: 'stateless'`
betjener forespørsler fra 2025-æraen uten økter, og `'reject'` avviser dem
(`createMcpHandler.ts` L168). På Node pakker du den inn én gang med `toNodeHandler(handler)`
fra `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Hvis du har en v1-HTTP-server med økter, ruter du 2025-trafikken til den med
`isLegacyRequest(request)` foran en `{ legacy: 'reject' }` behandler
(L157-174).

SDK-ens eget
[eksempel med støtte for begge protokollærene](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
viser begge: `serveStdio(buildServer)` (`server.ts` L47) og
`createMcpHandler(buildServer)` (`server.ts` L50), med en klient som kobler til
én gang med `mode: 'legacy'` og én gang med `mode: 'auto'` (`client.ts` L24-43).

## Trinn 5: Kjør den delte transkripsjonen

Den [TypeScript-løsningen til leksjonen om den tilstandsløse kjernen](../../17-stateless-core/solution/typescript/README.md)
bruker allerede `serveStdio(..., { legacy: 'reject' })` og
`createMcpHandler(..., { legacy: 'reject' })` med pakker låst til versjon 2.4.0
og Node-adapteren på versjon 2.1.2. Bruk Node.js 26.14.0 og Python 3.13.17. Fra
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Forvent `Ran 1 test` og `OK`. `npm test` kjører denne transkripsjonen etter leksjonens egen
egen `test_protocol.py`, og eksempelkjøringer i CI `npm test`. Testen
spiller av den delte
[protokolltranskripsjonen](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), den samme som
alle de andre språkene spiller av.

### Kjent problem: stdio i SDK 2.4.0 kontrollerer versjonen bare ved åpning

Spesifikasjonen sier at hvis en server ikke implementerer den forespurte versjonen, skal den
**MÅ** svare med `UnsupportedProtocolVersionError`, og at «serveren
godtar eller avviser hver forespørsel uavhengig av de andre»
([Forhandling av protokollversjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

I SDK 2.4.0 `serveStdio` klassifiserer bare åpningsmeldingene. Etter den
første moderne forespørselen som ikke er `server/discover`, låses tilkoblingen
og senere forespørsler sendes rett videre til serveren uten versjonskontroll. Trinnet
i transkripsjonen `unsupported-version` avslørte dette: etter `tools/list` ved
`2026-07-28`, en `tools/list` som hevdet `1900-01-01` returnerte et resultat i stedet
for `-32022`. HTTP-behandleren påvirkes ikke, fordi den kontrollerer hver forespørsel.

Leksjonens server løser dette med en liten `VersionCheckedStdio`
transport, sendt inn via `serveStdio`sitt `transport` alternativ. Transporten
besvarer enhver forespørsel som hevder å bruke en versjon som ikke støttes, med `-32022` og
`supported` samt `requested` verdiene, og sender alt annet videre. Fjern
den når en SDK-utgivelse kontrollerer hver stdio-forespørsel. **IKKE VERIFISERT:** om en
senere SDK-utgivelse løser dette. Det er ikke meldt inn noen sak til oppstrømsprosjektet fra dette
kurset.

## Trinn 6: Kjør øvelsen med den eldre motparten

Den [TypeScript-løsningen for den eldre motparten](../solution/typescript/README.md) kjører
`@modelcontextprotocol/client` 2.4.0 mot de samme fastlåste Python-motpartene som
Python-løsningen, og registrerer hver melding på protokollen. Bruk Node.js
26.14.0 og Python 3.10 eller nyere. Fra
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Forvent `tests 30` og `pass 30`. Testene bekrefter modusoversikten i trinn 3:
`'auto'` forblir moderne mot en motpart med støtte for 2026-07-28, faller tilbake til `initialize`
for hvert svar fra en eldre probeforespørsel, og `{ pin: '2026-07-28' }` avviser med
`EraNegotiationFailed` før `initialize`. De observerte også disse detaljene,
som ikke er uttrykkelig nevnt i punktene i trinn 3:

- **Søsterprosessen skjuler protokollæraen fra din egen sporing.** Med
  `StdioClientTransport`, inneholder ikke øktens sporing `server/discover`, så den
  kan ikke bevise `2026-07-28` noen av delene. En tom underklasse av
  `StdioClientTransport` kjører probeforespørselen i øktens egen prosess, der du kan
  registrere den.
- **En 403 kan slippe gjennom som `InsufficientScopeError`.** En naken 403 gir
  `SdkHttpError(ClientHttpForbidden)`, men en 403 med
  `error="insufficient_scope"` og uten OAuth-leverandør gir
  `InsufficientScopeError`, som ikke er en `SdkError`. Ingen av dem sender
  `initialize`.
- **På stdio avgjør en tillatelsesfeil ved sonderingen faktisk hvilken protokollgenerasjon som brukes.** Hvis sonderingen
  får `-32010`, `'auto'` behandler det som eldre protokoll og sender `initialize`.
  Bruk pin-modus, eller avvis selv reservealternativet, slik løsningens
  `refusePermissionFallback()` gjør. Denne kontrollen er praksisen i dette laboratoriet, ikke
  en regel i spesifikasjonen.
- **Validering av utdata krever `listTools()` først.** `callTool()` avviser
  strukturert innhold som bryter med verktøyets `outputSchema`, i begge protokollgenerasjonene, men
  bare når en tidligere `listTools()` bufret skjemaet.

Gå tilbake til [oversikten over leksjonen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->