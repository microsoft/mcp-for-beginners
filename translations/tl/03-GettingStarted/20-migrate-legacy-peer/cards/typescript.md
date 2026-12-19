# Gabay sa paglipat ng TypeScript

> Tinutukoy ng araling ito ang [espesipikasyon ng MCP noong 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang gabay na ito para ilipat ang TypeScript MCP server at client mula sa v1
`@modelcontextprotocol/sdk` package (at mas luma) patungo sa v2.4.0
na mga modular na package (2026-07-28). Sinuri ang bawat pangalan ng API rito batay sa
[tag na v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ng source code ng SDK.

> [!IMPORTANT]
> Isinagawa ang Hakbang 5 gamit ang Node.js 26.14.0 at Python 3.13.14 (2026-12-04). Ang
> iba pang snippet ay hindi pinatakbo nang hiwalay. Ang mga pangalan ng API at ang siniping gawi ng mga ito
> ay mula sa source code at dokumentasyong naka-link sa bawat seksyon, na naka-tag.

Ito ang dalawang opisyal na gabay:

- [Pag-upgrade mula v1.x patungong v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  paglipat ng package.
- [Pagsuporta sa rebisyong 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  paglipat ng protocol. Tumutukoy sa file na ito ang mga numero ng linya sa ibaba, maliban kung may ibang binanggit.

## Hakbang 1: Iwanan ang monolitikong v1

Kasama na sa v1 ang lahat sa `@modelcontextprotocol/sdk`. Hinati ito sa v2:

| Package | Bersyon | Mga ini-import mula rito |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Nasa subpath na `./stdio` ang Stdio: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Nasa subpath na `./stdio` ang Stdio: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Mga constant ng `*Schema` Zod. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. May sarili itong pagkakasunod-sunod ng bersyon para sa Node adapter. |

Patakbuhin ang codemod sa root ng package, hindi sa `./src`, dahil nire-rewrite din nito ang
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Karamihan sa pagpapalit ng pangalan ay ginagawa ng codemod. Narito ang mga kapansin-pansin:

- **Inilipat ang mga import ng Stdio sa subpath**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` nagiging
  `@modelcontextprotocol/client/stdio`.
- **Inalis ang variadic `server.tool()` na**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Gamitin ang `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` na ngayon ay `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Ang mga lokal na pagkabigo ay `SdkError`, at ang mga pagkabigo sa HTTP ay
  `SdkHttpError` na may nakatalagang uri `.status`.

## Hakbang 2: 2025-11-25 pa rin ang ginagamit ng upgrade lamang

Hindi binabago ng paglilipat ng mga package ang wire protocol. Ganoon ang sinasabi sa hakbang 7 ng gabay sa pag-upgrade
(`SKILL.md` L38-44): server na tumatawag pa rin sa
`server.connect(new StdioServerTransport())` ay nagsisilbi lang sa mga client noong 2025, at
"hindi makakakonekta rito ang client na naka-pin sa 2026-07-28". Sa panig ng client,
"Bilang default, `Client.connect()` ginagawa ang kaparehong 2025 `initialize` handshake
gaya ng v1.x, byte por byte" (L43-44).

Kaya legacy client pa rin ang client na binuo nang mano-mano gamit ang mga default:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Hakbang 3: Mag-opt in sa client

Idagdag ang `versionNegotiation` sa mga opsyon ng client (L47-58;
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

`VersionNegotiationMode` ay nasa `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
at `getNegotiatedProtocolVersion()` nasa `client.ts` L1397 at L1386.

| `mode` | Ano ang nangyayari sa katapat na gumagamit lang ng 2025 |
| --- | --- |
| wala o `'legacy'` (default) | Walang probe. `initialize`, gaya ng sa v1. |
| `'auto'` | Nagsasagawa ng probe `server/discover`, saka bumabalik sa `initialize`. `getProtocolEra()` nagbabalik ng `'legacy'`. |
| `{ pin: '2026-07-28' }` | Walang fallback. `connect()` tumatanggi gamit ang `SdkError(EraNegotiationFailed)` (L57-58; "walang fallback sa pin mode" sa `versionNegotiation.ts` L528-530). |

Ang tuntunin ng lab na ito na "nabibigo ang tahimik na pag-downgrade" ay nakapaloob sa SDK, gaya ng ipinapakita sa hanay na pin.

### Ano ang `'auto'` itinuturing na ebidensiya ng panahon

Ang patakaran ng gabay tungkol sa probe (L68-89) ay naaayon sa mga tuntunin sa backward compatibility ng espesipikasyon para sa
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
at
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, at mas mahigpit ito kaysa Python SDK 2.3.0 pagdating sa pagpapatotoo:

- **Hindi kailanman pumipili ng panahon ang pagpapatotoo.** "Ang HTTP `401` o `403` na tumatanggi sa probe ay
  hindi kailanman ebidensiya ng panahon." `connect()` tumatanggi gamit ang isang `SdkHttpError` na ang code ay
  `ClientHttpAuthentication` o `ClientHttpForbidden`, at hindi bumabalik sa dating paraan
  (L75-82). Iniuuri ito sa source bilang `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Hindi rin ebidensiya ng panahon ang 5xx.** Tumatanggi ito gamit ang
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Nakadepende sa transport ang mga timeout.** Sa stdio, kapag walang sagot sa loob ng `timeoutMs`
  nangangahulugang legacy ito, kaya bumabalik sa dating paraan ang client. Sa HTTP, tumatanggi ito gamit ang
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` nasa
  `versionNegotiation.ts` L53.
- **Tumatakbo ang probe ng stdio sa katabing proseso.** Sa `StdioClientTransport`, ang
  SDK ay nagsasagawa ng probe mula sa ikalawang prosesong panandalian lang tumatakbo. Hindi
  nakikita ng sarili mong proseso para sa session ang `server/discover` (L91-98). Ito ang paliwanag ng gabay: lumalabas ang mga server ng rmcp
  kapag may dumarating na kahilingan bago ang `initialize`. Kaya hindi ipapakita ng TypeScript wire
  recording ng fallback ang probe sa paraang ipinapakita ito ng Python trace sa lab na ito
  . Itala ang katabing proseso, o tingnan ang `getProtocolEra()`.

Sinasabi rin ng gabay kung sino ang hindi dapat gumamit bilang default ng `'auto'`: mga CLI na lumilikha ng proseso sa bawat pagpapatakbo
at mga tool sa pag-debug, dahil binabago ng probe ang mga naitalang transcript (L118-123).

## Hakbang 4: Ihain ang dalawang panahon sa server

na binuo sa `McpServer` ay hindi nagbabago. Nagbabago ang entry point nito.

**Stdio.** Palitan ang `await server.connect(new StdioServerTransport())` ng
`serveStdio(() => buildServer())` mula sa `@modelcontextprotocol/server/stdio`
(L197-213). Ipasa ang `{ legacy: 'reject' }` para tanggihan ang mga pagbubukas mula sa panahon ng 2025. Ipinapahayag ang opsyong
bilang `legacy?: 'serve' | 'reject'` sa
`packages/server/src/server/serveStdio.ts` L98, at ang `serveStdio` ay nasa L375.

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

**HTTP.** Gamitin ang `createMcpHandler(factory)` mula sa `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Bilang default, `legacy: 'stateless'`
naghahain ito ng mga kahilingan mula sa panahon ng 2025 nang walang session, at `'reject'` tinatanggihan ang mga iyon
(`createMcpHandler.ts` L168). Sa Node, balutin ito nang isang beses gamit ang `toNodeHandler(handler)`
mula sa `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Kung mayroon kang v1 HTTP server na gumagamit ng session, iruta rito ang trapiko ng 2025 gamit ang
`isLegacyRequest(request)` sa unahan ng isang `{ legacy: 'reject' }` handler
(L157-174).

Ang sariling
[halimbawa ng SDK para sa dalawang panahon](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ay nagpapakita ng pareho: `serveStdio(buildServer)` (`server.ts` L47) at
`createMcpHandler(buildServer)` (`server.ts` L50), gamit ang client na kumokonekta
nang isang beses gamit ang `mode: 'legacy'` at nang isang beses gamit ang `mode: 'auto'` (`client.ts` L24-43).

## Hakbang 5: Patakbuhin ang pinagsasaluhang transcript

Gumagamit na ang [solusyong TypeScript ng araling stateless core](../../17-stateless-core/solution/typescript/README.md)
ng `serveStdio(..., { legacy: 'reject' })` at
`createMcpHandler(..., { legacy: 'reject' })` na mga package na naka-pin sa 2.4.0
at Node adapter na 2.1.2. Gamitin ang Node.js 26.14.0 at Python 3.13.17. Mula sa
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Asahan ang `Ran 1 test` at `OK`. `npm test` na nagpapatakbo ng transcript na ito pagkatapos ng sariling
ng aralin `test_protocol.py`, at nagpapatakbo ng halimbawang CI ng `npm test`. Muling
pinapatakbo ng test ang pinagsasaluhang
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), ang kaparehong transcript na
muling pinapatakbo ng lahat ng iba pang wika.

### Kilalang isyu: bersyon lang ang sinusuri ng stdio sa SDK 2.4.0 habang binubuksan

Ayon sa espesipikasyon, kung hindi ipinapatupad ng server ang hiniling na bersyon,
**KINAKAILANGANG** sumagot ito ng `UnsupportedProtocolVersionError`, at "ang server
ay tumatanggap o tumatanggi sa bawat kahilingan nang magkakahiwalay"
([Negosasyon sa bersyon ng protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Sa SDK 2.4.0, `serveStdio` ang mga pambungad na mensahe lamang ang inuuri. Pagkatapos ng
unang makabagong kahilingan na hindi `server/discover`, naka-pin na ang koneksyon
at direktang ipinapasa sa server ang mga susunod na kahilingan nang walang pagsusuri ng bersyon. Nahuli ito ng
hakbang sa `unsupported-version` transcript: pagkatapos ng `tools/list` sa
`2026-07-28`, isang `tools/list` na nagsasabing `1900-01-01` ay nagbalik ng resulta sa halip na
. Hindi apektado ang HTTP handler dahil sinusuri nito ang bawat kahilingan. `-32022`Gumagawa ng paraan ang server ng aralin para rito gamit ang maliit na

transport, na ipinapasa sa `VersionCheckedStdio`
na opsyong `serveStdio`ng `transport` . Sinasagot ng transport ang anumang kahilingang nagsasaad ng hindi sinusuportahang bersyon gamit ang
at ang mga halagang `-32022` at
`supported` , at ipinapasa ang lahat ng iba pa. Alisin ito `requested` kapag may bersyon na ng SDK na sumusuri sa bawat kahilingan ng stdio.
HINDI BERIPIKADO **kung naayos ito sa mas huling bersyon ng SDK. Walang naiulat na isyu sa upstream mula sa kursong ito.:** Hakbang 6: Patakbuhin ang pagsasanay gamit ang lumang katapat
Ang
solusyong TypeScript para sa lumang katapat

## ay nagpapatakbo ng

2.4.0 laban sa kaparehong nakapirming Python peer gaya ng solusyon sa Python, at itinatala ang bawat mensahe sa wire. Gamitin ang Node.js [26.14.0 at Python 3.10 o mas bago. Mula sa](../solution/typescript/README.md) Asahan ang
`@modelcontextprotocol/client` at
. Kinukumpirma ng mga test ang talahanayan ng mga mode sa Hakbang 3:
nananatiling moderno sa katapat na gumagamit ng 2026-07-28, bumabalik sa
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

para sa bawat sagot ng legacy probe, at `tests 30` tumatanggi gamit ang `pass 30`bago ang
`'auto'` . Napansin din nila ang mga detalyeng ito `initialize`
na hindi tahasang binabanggit ng mga bullet sa Hakbang 3: `{ pin: '2026-07-28' }` Itinatago ng katabing probe ang panahon sa sarili mong trace
`EraNegotiationFailed` Kapag `initialize`, walang
sa trace ng session, kaya hindi nito

- **mapatutunayan.** alinman. Ang walang lamang subclass ng
  `StdioClientTransport`ay nagsasagawa ng probe sa mismong proseso ng session, kung saan maitatala mo ito. `server/discover`Maaaring lumabas ang 403 bilang
  Ang payak na 403 ay nagbibigay ng `2026-07-28` , pero ang 403 na may
  `StdioClientTransport` at walang OAuth provider ay nagbibigay ng
  , na hindi isang
- **. Walang ipinapadala sa alinman sa mga ito. `InsufficientScopeError`.** Nananatiling moderno sa katapat na gumagamit ng 2026-07-28
  `SdkHttpError(ClientHttpForbidden)`para sa bawat sagot ng legacy probe
  `error="insufficient_scope"` tumatanggi gamit ang
  `InsufficientScopeError`bago ang `SdkError`.
  `initialize`.
- **Sa stdio, talagang nagtatakda ng era ang error sa pahintulot sa probe.** Kung ang
  probe ay makakuha ng `-32010`, `'auto'` ituturing ito bilang legacy at ipapadala ang `initialize`.
  Gamitin ang pin mode, o ikaw mismo ang tumanggi sa fallback gaya ng ginagawa ng solusyon
  `refusePermissionFallback()` din. Ang guard na iyon ay praktika ng lab na ito, hindi
  tuntunin ng spec.
- **Kailangan ng validation ng output ang `listTools()` muna.** `callTool()` tinatanggihan
  structured content na lumalabag sa `outputSchema`, ng tool, sa parehong era, ngunit
  lamang kapag ang naunang `listTools()` ang nag-cache ng schema.

Bumalik sa [pangkalahatang-ideya ng aralin](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->