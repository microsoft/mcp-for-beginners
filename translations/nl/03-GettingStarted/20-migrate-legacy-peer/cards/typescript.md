# TypeScript-migratiekaart

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik deze kaart om een TypeScript-MCP-server en -client van de v1
`@modelcontextprotocol/sdk` pakket (2025-11-25 en eerder) naar de v2.4.0
modulaire pakketten (2026-07-28). Elke API-naam hierin is gecontroleerd aan de hand van de
[v2.4.0-tag](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
van de SDK-broncode.

> [!IMPORTANT]
> Stap 5 is uitgevoerd met Node.js 26.14.0 en Python 3.13.14 (2026-12-04). De
> andere fragmenten zijn niet afzonderlijk uitgevoerd. De API-namen en het beschreven gedrag
> komen uit de getagde broncode en de documentatie waarnaar in elke sectie wordt gelinkt.

De twee officiële handleidingen zijn:

- [Upgraden van v1.x naar v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  de pakketwijziging.
- [Ondersteuning voor de revisie van 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  de protocolwijziging. De regelnummers hieronder verwijzen naar dit bestand, tenzij anders vermeld.

## Stap 1: Verlaat de v1-monoliet

v1 leverde alles in `@modelcontextprotocol/sdk`. v2 splitst dit op:

| Pakket | Versie | Wat je ervan importeert |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio staat in de `./stdio` subpath: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio staat in de `./stdio` subpath: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constanten. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. De Node-adapter heeft een eigen versienummering. |

Voer de codemod uit in de pakketroot, niet in `./src`, want hij herschrijft ook
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

De codemod verwerkt de meeste hernoemingen. De belangrijkste zijn:

- **Stdio-imports verhuizen naar een subpad**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` wordt
  `@modelcontextprotocol/client/stdio`.
- **De variadische `server.tool()` is verwijderd**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Gebruik `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` is nu `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokale fouten zijn `SdkError`, en HTTP-fouten zijn
  `SdkHttpError` met een getypeerde `.status`.

## Stap 2: Na alleen de upgrade praat je nog steeds 2025-11-25

Het verplaatsen van pakketten verandert het protocol niet. De upgradehandleiding vermeldt dit in stap 7
(`SKILL.md` L38-44): een server die nog steeds
`server.connect(new StdioServerTransport())` aanroept, bedient alleen clients uit het 2025-tijdperk, en
"een client die is vastgezet op 2026-07-28 kan er geen verbinding mee maken". Aan de clientzijde
"voert `Client.connect()` standaard dezelfde 2025- `initialize` handshake uit
als v1.x, byte voor byte" (L43-44).

Een zelfgebouwde standaardclient is dus nog steeds een oudere client:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Stap 3: Schakel dit in op de client

Voeg `versionNegotiation` toe aan de clientopties (L47-58;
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

`VersionNegotiationMode` staat op `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
en `getNegotiatedProtocolVersion()` staan op `client.ts` L1397 en L1386.

| `mode` | Wat er gebeurt met een peer die alleen 2025 ondersteunt |
| --- | --- |
| ontbreekt of is `'legacy'` (standaard) | Geen probe. `initialize`, zoals in v1. |
| `'auto'` | Voert een probe uit `server/discover`, en valt daarna terug op `initialize`. `getProtocolEra()` geeft terug `'legacy'`. |
| `{ pin: '2026-07-28' }` | Geen terugval. `connect()` weigert met `SdkError(EraNegotiationFailed)` (L57-58; "geen terugval in de pinmodus" op `versionNegotiation.ts` L528-530). |

De pinrij is de regel van dit lab: "stille downgrade mislukt", ingebouwd in de SDK.

### Wat `'auto'` als bewijs voor het tijdperk beschouwt

Het probe-beleid van de handleiding (L68-89) komt overeen met de compatibiliteitsregels van de specificatie voor
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
en
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, en is strenger dan Python SDK 2.3.0 wat betreft authenticatie:

- **Authenticatie bepaalt nooit het tijdperk.** "Een HTTP- `401` of `403` afwijzing van de probe is
  nooit bewijs voor het tijdperk". `connect()` weigert met een `SdkHttpError` waarvan de code
  `ClientHttpAuthentication` of `ClientHttpForbidden`is, en valt niet terug
  (L75-82). In de broncode classificeert de probe dit als `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Een 5xx is evenmin bewijs voor het tijdperk.** De probe weigert met
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Time-outs zijn afhankelijk van het transport.** Bij stdio betekent geen antwoord binnen `timeoutMs`
  dat het om legacy gaat, dus valt de client terug. Bij HTTP weigert de probe met
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` staat op
  `versionNegotiation.ts` L53.
- **De stdio-probe wordt uitgevoerd in een sibling-proces.** Bij `StdioClientTransport`voert de
  SDK de probe uit vanuit een tweede, kortlevend proces. Het eigen proces van je sessie
  ziet nooit `server/discover` (L91-98). De reden volgens de handleiding: rmcp-servers stoppen
  bij elk verzoek dat binnenkomt voordat `initialize`. Een TypeScript-opname van het protocol
  laat de probe dus niet zien bij terugval, zoals het Python-trace van dit lab
  wel doet. Neem het sibling-proces op of controleer `getProtocolEra()`.

De handleiding vermeldt ook wie niet standaard `'auto'`moet gebruiken: CLI's die bij elke aanroep een proces starten
en debuggingtools, omdat de probe opgenomen transcripts wijzigt (L118-123).

## Stap 4: Bied beide tijdperken aan op de server

Gebouwd op `McpServer` verandert niet. Het entrypoint wel.

**Stdio.** Vervang `await server.connect(new StdioServerTransport())` door
`serveStdio(() => buildServer())` uit `@modelcontextprotocol/server/stdio`
(L197-213). Geef `{ legacy: 'reject' }` mee om openingen uit het 2025-tijdperk te weigeren. De
optie is gedeclareerd als `legacy?: 'serve' | 'reject'` op
`packages/server/src/server/serveStdio.ts` L98, en `serveStdio` staat op L375.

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

**HTTP.** Gebruik `createMcpHandler(factory)` uit `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Standaard `legacy: 'stateless'`
bedient het verzoeken uit het 2025-tijdperk zonder sessies, en `'reject'` weigert die
(`createMcpHandler.ts` L168). Wikkel het op Node één keer in met `toNodeHandler(handler)`
uit `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Als je een v1-HTTP-server met sessies hebt, routeer dan het verkeer uit 2025 ernaartoe met
`isLegacyRequest(request)` vóór een `{ legacy: 'reject' }` handler
(L157-174).

Het eigen
[voorbeeld met beide tijdperken](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
van de SDK `serveStdio(buildServer)` (`server.ts` L47) en
`createMcpHandler(buildServer)` (`server.ts` L50), met een client die één keer verbinding maakt
met `mode: 'legacy'` en één keer met `mode: 'auto'` (`client.ts` L24-43).

## Stap 5: Voer het gedeelde transcript uit

De [TypeScript-oplossing van de les over de stateless core](../../17-stateless-core/solution/typescript/README.md)
gebruikt al `serveStdio(..., { legacy: 'reject' })` en
`createMcpHandler(..., { legacy: 'reject' })` met pakketten vastgezet op 2.4.0
en de Node-adapter op 2.1.2. Gebruik Node.js 26.14.0 en Python 3.13.17. Voer vanuit
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Verwacht `Ran 1 test` en `OK`. `npm test` voert dit transcript uit na de eigen
van de les `test_protocol.py`, en voorbeeld-CI-runs `npm test`. De test
speelt het gedeelde
[protocoltranscript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)opnieuw af
hetzelfde transcript dat elke andere taal opnieuw afspeelt.

### Bekend probleem: stdio in SDK 2.4.0 controleert de versie alleen tijdens het openen

De specificatie zegt dat als een server de aangevraagde versie niet implementeert, deze
**MOET** antwoorden met `UnsupportedProtocolVersionError`, en dat "de server
elk verzoek afzonderlijk accepteert of weigert"
([Onderhandeling over de protocolversie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

In SDK 2.4.0 `serveStdio` classificeert alleen de openingsberichten. Na het
eerste moderne verzoek dat niet `server/discover`is, wordt de verbinding vastgezet
en gaan latere verzoeken zonder versiecontrole rechtstreeks naar de server. De
stap in het transcript `unsupported-version` bracht dit aan het licht: na `tools/list` op
`2026-07-28`, gaf een `tools/list` dat beweerde `1900-01-01` een resultaat terug in plaats van
. De HTTP-handler wordt hierdoor niet geraakt, omdat die elk verzoek controleert. `-32022`De server van de les omzeilt dit met een kleine

transportlaag, doorgegeven via de optie `VersionCheckedStdio`
van `serveStdio`. Het transport `transport` beantwoordt elk verzoek dat een niet-ondersteunde versie claimt met
en de waarden `-32022` en
`supported` , en geeft al het overige door. Verwijder `requested` zodra een SDK-release elk stdio-verzoek controleert.
NIET GEVERIFIEERD **of een:** latere SDK-release dit oplost. Vanuit deze cursus is geen issue bij het upstream-project ingediend.
Stap 6: Voer de oefening met een oude peer uit
De

## TypeScript-oplossing voor de oude peer

voert [2.4.0 uit tegen dezelfde vastgezette Python-peers als](../solution/typescript/README.md) de Python-oplossing, en registreert elk bericht op het protocol. Gebruik Node.js
`@modelcontextprotocol/client` 26.14.0 en Python 3.10 of hoger. Voer vanuit
Verwacht
en
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

De tests bevestigen de modustabel in stap 3: `tests 30` blijft modern tegenover een peer van 2026-07-28, valt terug op `pass 30`bij elk antwoord van een legacy-probe, en
`'auto'` weigert met `initialize`
voordat `{ pin: '2026-07-28' }` . Ook zijn de volgende details waargenomen,
`EraNegotiationFailed` die niet worden uitgelegd in de opsomming bij stap 3: `initialize`De sibling-probe verbergt het tijdperk in je eigen trace
Met

- **bevat de trace van de sessie geen.** , dus kun je er
  `StdioClientTransport`geen bewijs mee leveren `server/discover`voor een van beide. Een lege subklasse van
  voert de probe uit in het eigen proces van de sessie, waar je die kunt `2026-07-28` registreren.
  `StdioClientTransport` Een 403 kan als
  ontsnappen
- **Een kale 403 geeft `InsufficientScopeError`.** terug, maar een 403 met
  `SdkHttpError(ClientHttpForbidden)`en zonder OAuth-provider geeft
  `error="insufficient_scope"` terug, wat geen
  `InsufficientScopeError`is. Geen van beide verstuurt `SdkError`een
  `initialize`.
- **Op stdio bepaalt een permissiefout bij de probe wél de versie.** Als de
  probe `-32010`, `'auto'` behandelt dit als legacy en verstuurt `initialize`.
  Gebruik de vastgezette modus, of weiger zelf de terugval, zoals de oplossing
  `refusePermissionFallback()` doet. Die beveiliging is de werkwijze van dit lab, geen
  specificatieregel.
- **Uitvoervalidatie vereist `listTools()` als eerste.** `callTool()` wijst af
  gestructureerde inhoud die niet voldoet aan het door de tool opgegeven `outputSchema`, in beide versies, maar
  alleen als een eerdere `listTools()` het schema in de cache had opgeslagen.

Terug naar het [overzicht van de les](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->