# Mwongozo wa kuhamia TypeScript

> Somo hili linalenga [ubainisho wa MCP wa 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia mwongozo huu kuhamisha seva na mteja wa TypeScript MCP kutoka
`@modelcontextprotocol/sdk` paketI (2025-11-25 na matoleo ya awali) kwenda
paketi za moduli za v2.4.0 (2026-07-28). Kila jina la API hapa limethibitishwa dhidi ya
[lebo ya v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ya msimbo chanzo wa SDK.

> [!IMPORTANT]
> Hatua ya 5 iliendeshwa kwa Node.js 26.14.0 na Python 3.13.14 (2026-12-04).
> Vijisehemu vingine havikuendeshwa kivyake. Majina ya API na tabia iliyonukuliwa
> vimetokana na msimbo chanzo uliowekwa lebo na nyaraka zilizounganishwa katika kila sehemu.

Miongozo miwili rasmi ni:

- [Kuboresha kutoka v1.x hadi v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  uhamishaji wa paketi.
- [Kusaidia marekebisho ya 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  uhamishaji wa itifaki. Nambari za mistari hapa chini zinarejelea faili hii isipokuwa ikielezwa vinginevyo.

## Hatua ya 1: Ondoka kwenye monolith ya v1

v1 ilisafirisha kila kitu katika `@modelcontextprotocol/sdk`. v2 inavigawa:

| Paketi | Toleo | Unachoingiza kutoka kwayo |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio iko kwenye `./stdio` njia ndogo: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio iko kwenye `./stdio` njia ndogo: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` vihisishi. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adapta ya Node ina mfuatano wake wa matoleo. |

Endesha codemod kwenye mzizi wa paketi, si `./src`, kwa sababu pia inaandika upya
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod hushughulikia mabadiliko mengi ya majina. Yatakayoonekana zaidi ni:

- **Uingizaji wa Stdio huhamishiwa kwenye njia ndogo**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` inakuwa
  `@modelcontextprotocol/client/stdio`.
- **Njia ya variadic `server.tool()` imeondolewa**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Tumia `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` sasa ni `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Hitilafu za ndani ni `SdkError`, na hitilafu za HTTP ni
  `SdkHttpError` zenye aina maalum ya `.status`.

## Hatua ya 2: Kuboresha pekee bado kunatumia 2025-11-25

Kuhamisha paketi hakubadilishi mawasiliano ya mtandao. Mwongozo wa uboreshaji unasema hivyo katika hatua ya 7
(`SKILL.md` L38-44): seva ambayo bado huita
`server.connect(new StdioServerTransport())` huhudumia wateja wa enzi ya 2025 pekee, na
"mteja aliyefungwa kwenye 2026-07-28 hawezi kuunganishwa nayo". Kwa upande wa mteja,
"Kwa chaguo-msingi, `Client.connect()` hufanya mazungumzo ya `initialize` kupeana mkono
sawa na ya v1.x, baiti kwa baiti" (L43-44).

Kwa hiyo, mteja chaguo-msingi aliyejengwa kwa mkono bado ni mteja wa zamani:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Hatua ya 3: Washa kipengele kwa mteja

Ongeza `versionNegotiation` kwenye chaguo za mteja (L47-58;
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

`VersionNegotiationMode` iko `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
na `getNegotiatedProtocolVersion()` ziko kwenye `client.ts` L1397 na L1386.

| `mode` | Kinachotokea unapowasiliana na rika linalotumia 2025 pekee |
| --- | --- |
| haipo au `'legacy'` (chaguo-msingi) | Hakuna uchunguzi. `initialize`, kama ilivyo kwenye v1. |
| `'auto'` | Huchunguza `server/discover`, kisha hurudi kwenye `initialize`. `getProtocolEra()` hurejesha `'legacy'`. |
| `{ pin: '2026-07-28' }` | Hakuna kurejea. `connect()` hukataa kwa `SdkError(EraNegotiationFailed)` (L57-58; "hakuna kurejea katika hali ya pin" kwenye `versionNegotiation.ts` L528-530). |

Safu ya pin ndiyo kanuni ya jaribio hili ya "kushuka kimya kimya kwa toleo la zamani hushindwa", iliyojengewa ndani ya SDK.

### Nini `'auto'` huchukulia kuwa ushahidi wa enzi

Sera ya uchunguzi ya mwongozo (L68-89) inalingana na kanuni za ubainisho kuhusu
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
na
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
za uoanifu wa nyuma, na ni kali zaidi kuliko SDK ya Python 2.3.0 kuhusu uthibitishaji:

- **Uthibitishaji hauchagui enzi kamwe.** "HTTP `401` au `403` kukataa uchunguzi si
  ushahidi wa enzi kamwe". `connect()` hukataa kwa `SdkHttpError` ambayo msimbo wake ni
  `ClientHttpAuthentication` au `ClientHttpForbidden`, na hairudi nyuma
  (L75-82). Katika msimbo chanzo, uchunguzi huu huainishwa kama `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Jibu la 5xx pia si ushahidi wa enzi.** Hukataa kwa
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Muda wa kusubiri hutegemea usafirishaji.** Kwenye stdio, kutopata jibu ndani ya `timeoutMs`
  humaanisha toleo la zamani, kwa hiyo mteja hurudi nyuma. Kwenye HTTP, hukataa kwa
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` iko kwenye
  `versionNegotiation.ts` L53.
- **Uchunguzi wa stdio huendeshwa katika mchakato ndugu.** Kwenye `StdioClientTransport`,
  SDK hufanya uchunguzi kutoka kwenye mchakato wa pili wa muda mfupi. Mchakato wa kipindi chako
  hauoni kamwe `server/discover` (L91-98). Sababu iliyotolewa kwenye mwongozo: seva za rmcp huondoka
  kwa ombi lolote linalowasili kabla ya `initialize`. Kwa hiyo, rekodi ya mawasiliano ya TypeScript
  ya kurejea nyuma haitaonyesha uchunguzi kama ufuatiliaji wa Python wa jaribio hili
  unavyoonyesha. Rekodi mchakato ndugu, au angalia `getProtocolEra()`.

Mwongozo pia unasema ni nani asiyehitaji kuweka chaguo-msingi kuwa `'auto'`: CLI zinazozinduliwa kwa kila ombi
na zana za utatuzi, kwa sababu uchunguzi hubadilisha nakala za mazungumzo zilizorekodiwa (L118-123).

## Hatua ya 4: Huhudumia enzi zote mbili kwenye seva

Seva iliyojengwa kwa kutumia `McpServer` haibadiliki. Sehemu yake ya kuingilia ndiyo hubadilika.

**Stdio.** Badilisha `await server.connect(new StdioServerTransport())` na
`serveStdio(() => buildServer())` kutoka `@modelcontextprotocol/server/stdio`
(L197-213). Pitisha `{ legacy: 'reject' }` ili kukataa maunganisho ya enzi ya 2025. Chaguo la
limetangazwa kuwa `legacy?: 'serve' | 'reject'` kwenye
`packages/server/src/server/serveStdio.ts` L98, na `serveStdio` iko kwenye L375.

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

**HTTP.** Tumia `createMcpHandler(factory)` kutoka `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Chaguo-msingi lake `legacy: 'stateless'`
huhudumia maombi ya enzi ya 2025 bila vipindi, na `'reject'` huyakataa
(`createMcpHandler.ts` L168). Kwenye Node, lifunge mara moja kwa kutumia `toNodeHandler(handler)`
kutoka `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ikiwa una seva ya HTTP ya v1 yenye vipindi, elekeza trafiki ya 2025 kwake kwa kutumia
`isLegacyRequest(request)` mbele ya kishughulikiaji cha `{ legacy: 'reject' }` maombi
(L157-174).

Kielelezo chenyewe cha SDK cha
[enzi mbili](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
kinaonyesha yote mawili: `serveStdio(buildServer)` (`server.ts` L47) na
`createMcpHandler(buildServer)` (`server.ts` L50), pamoja na mteja anayeunganisha
mara moja kwa kutumia `mode: 'legacy'` na mara moja kwa kutumia `mode: 'auto'` (`client.ts` L24-43).

## Hatua ya 5: Endesha nakala ya mazungumzo ya pamoja

Somo la msingi la [stateless lina suluhisho la TypeScript](../../17-stateless-core/solution/typescript/README.md)
tayari linatumia `serveStdio(..., { legacy: 'reject' })` na
`createMcpHandler(..., { legacy: 'reject' })` paketi zilizofungwa kwenye toleo la 2.4.0
na adapta ya Node ya toleo la 2.1.2. Tumia Node.js 26.14.0 na Python 3.13.17. Kutoka
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Tarajia `Ran 1 test` na `OK`. `npm test` huendesha nakala hii ya mazungumzo baada ya somo lenyewe
kuwa na `test_protocol.py`, na majaribio ya CI huendesha sampuli `npm test`. Jaribio
hucheza upya
[nakala ya mawasiliano ya mtandao](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), ileile ambayo
lugha nyingine zote hucheza upya.

### Tatizo linalojulikana: ukaguzi wa stdio wa SDK 2.4.0 huangalia toleo wakati wa kufungua pekee

Ubainisho unasema kwamba ikiwa seva haitatekeleza toleo lililoombwa, basi
**LAZIMA** ijibu kwa `UnsupportedProtocolVersionError`, na kwamba "seva
hukubali au hukataa kila ombi kivyake"
([Majadiliano ya toleo la itifaki](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Katika SDK 2.4.0, `serveStdio` huainisha ujumbe wa ufunguzi pekee. Baada ya
ombi la kwanza la kisasa ambalo si `server/discover`, muunganisho hufungwa kwenye toleo hilo
na maombi yanayofuata hupitishwa moja kwa moja kwa seva bila ukaguzi wa toleo. Hatua ya
nakala ya mazungumzo `unsupported-version` iligundua hili: baada ya `tools/list` kwenye
`2026-07-28`, `tools/list` iliyodai `1900-01-01` ilirejesha matokeo badala ya
. Kishughulikiaji cha HTTP hakiathiriwi, kwa sababu hukagua kila ombi. `-32022`Kishughulikiaji cha HTTP hakiathiriwi, kwa sababu hukagua kila ombi.

Seva ya somo hukabiliana na hili kwa usafirishaji mdogo wa `VersionCheckedStdio`
, unaopitishwa kupitia `serveStdio`chaguo la `transport` Usafirishaji hujibu ombi lolote linalodai toleo lisilotumika kwa
na `-32022` pamoja na thamani za
`supported` na `requested` , kisha hupitisha mengine yote. Ondoa
mara tu toleo la SDK litakapokagua kila ombi la stdio. **HAIJATHIBITISHWA:** kama toleo la SDK la baadaye
litarekebisha hili. Hakuna suala lililoripotiwa kwa mradi wa awali kutoka kwenye
kozi hii.

## Hatua ya 6: Endesha zoezi la rika la zamani

Suluhisho la [TypeScript la rika la zamani](../solution/typescript/README.md) huendesha
`@modelcontextprotocol/client` 2.4.0 dhidi ya rika zilezile za Python zilizogandishwa kama
suluhisho la Python, na kurekodi kila ujumbe unaopita kwenye mtandao. Tumia Node.js
26.14.0 na Python 3.10 au toleo la baadaye. Kutoka
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Tarajia `tests 30` na `pass 30`. Majaribio yanathibitisha jedwali la hali katika Hatua ya 3:
`'auto'` hubaki katika hali ya kisasa dhidi ya rika la 2026-07-28, hurudi kwenye `initialize`
kwa kila jibu la uchunguzi wa toleo la zamani, na `{ pin: '2026-07-28' }` hukataa kwa
`EraNegotiationFailed` kabla ya `initialize`. Pia yalibaini maelezo haya,
ambayo hayajaelezwa wazi na vidokezo katika Hatua ya 3:

- **Uchunguzi wa mchakato ndugu huficha enzi kwenye ufuatiliaji wako mwenyewe.** Kwa kutumia
  `StdioClientTransport`, ufuatiliaji wa kipindi hauna `server/discover`, kwa hiyo
  hauwezi kuthibitisha `2026-07-28` hilo pia. Darasa dogo tupu la
  `StdioClientTransport` hufanya uchunguzi katika mchakato wa kipindi chenyewe, ambapo unaweza
  kuirekodi.
- **403 inaweza kujitokeza kama `InsufficientScopeError`.** 403 tupu hutoa
  `SdkHttpError(ClientHttpForbidden)`, lakini 403 yenye
  `error="insufficient_scope"` na bila mtoa huduma wa OAuth hutoa
  `InsufficientScopeError`, ambayo si `SdkError`. Hakuna kati ya hizo hutuma
  `initialize`.
- **Kwenye stdio, hitilafu ya ruhusa kwenye uchunguzi huchagua kipindi.** Ikiwa
  uchunguzi utapata `-32010`, `'auto'` hulichukulia kuwa la zamani na kutuma `initialize`.
  Tumia hali ya pin, au kataa mwenyewe njia mbadala kama ilivyo katika suluhisho
  `refusePermissionFallback()` inavyofanya. Kizuizi hicho ni mazoezi ya maabara hii, si
  sheria ya vipimo.
- **Uthibitishaji wa matokeo unahitaji `listTools()` kwanza.** `callTool()` hukataa
  maudhui yaliyopangwa yanayokiuka masharti ya zana `outputSchema`, katika vipindi vyote viwili, lakini
  tu ikiwa ya awali `listTools()` iliweka schema kwenye akiba.

Rudi kwenye [muhtasari wa somo](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->