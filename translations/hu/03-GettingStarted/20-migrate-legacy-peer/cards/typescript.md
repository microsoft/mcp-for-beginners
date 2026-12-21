# TypeScript-migrációs útmutató

> Ez a lecke a következőre készült: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezzel az útmutatóval állíthat át egy TypeScript MCP-kiszolgálót és -klienst a v1-es
`@modelcontextprotocol/sdk` csomagról (2025-11-25-én és korábban) a v2.4.0-s
moduláris csomagokra (2026-07-28). Az itt szereplő összes API-nevet ellenőriztük a következőben:
[v2.4.0 címke](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
az SDK forráskódjában.

> [!IMPORTANT]
> Az 5. lépést Node.js 26.14.0-val és Python 3.13.14-gyel futtattuk (2026-12-04). A
> többi kódrészletet nem futtattuk külön. Az API-nevek és az idézett viselkedés
> az egyes szakaszokban hivatkozott, megjelölt forráskódból és dokumentációból származik.

A két hivatalos útmutató:

- [Frissítés v1.x-ről v2-re](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  a csomagváltás.
- [A 2026-07-28-as változat támogatása](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  a protokollváltás. Az alábbi sorszámok erre a fájlra vonatkoznak, ha nincs másként jelezve.

## 1. lépés: Lépjen ki a v1-es monolitból

A v1 minden funkciót egyetlen `@modelcontextprotocol/sdk`csomagban szállított. A v2 ezt felosztja:

| Csomag | Verzió | Mit importálhat belőle |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. A stdio a következő `./stdio` alútvonalon található: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. A stdio a következő `./stdio` alútvonalon található: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstansok. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. A Node-adapter saját verziózási sorozatot használ. |

A codemodot a csomag gyökerében futtassa, ne itt: `./src`, mert átírja a következőt is:
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21–26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

A codemod a legtöbb átnevezést elvégzi. Ezeket fogja észrevenni:

- **A stdio-importok alútvonalra kerülnek**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14–30). `@modelcontextprotocol/sdk/client/stdio.js` erre változik
  `@modelcontextprotocol/client/stdio`.
- **A variadikus `server.tool()` megszűnik**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3–17). Használja ezt: `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` mostantól `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5–9, L33–35). A helyi hibák `SdkError`, a HTTP-hibák pedig
  `SdkHttpError` típusos `.status`.

## 2. lépés: A frissítés önmagában továbbra is a 2025-11-25-ös protokollt használja

A csomagok áthelyezése nem változtatja meg a protokollt. A frissítési útmutató 7. lépése ezt is kimondja
(`SKILL.md` L38–44): az a kiszolgáló, amely továbbra is ezt hívja:
`server.connect(new StdioServerTransport())` csak a 2025-ös korszak klienseit szolgálja ki, és
„a 2026-07-28-as verzióhoz rögzített kliens nem tud csatlakozni hozzá”. A kliensoldalon
„Alapértelmezés szerint a `Client.connect()` ugyanazt a 2025-ös `initialize` kézfogást hajtja végre
mint a v1.x, bájtról bájtra” (L43–44).

Tehát a kézzel összeállított alapértelmezett kliens továbbra is régi kliens:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 3. lépés: Engedélyezze a használatát a kliensen

Adja hozzá ezt: `versionNegotiation` a kliens beállításaihoz (L47–58;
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

`VersionNegotiationMode` itt található: `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
és `getNegotiatedProtocolVersion()` itt találhatók: `client.ts` L1397 és L1386.

| `mode` | Mi történik egy kizárólag 2025-ös partner esetén |
| --- | --- |
| hiányzik vagy `'legacy'` (alapértelmezett) | Nincs próba. `initialize`, mint a v1-ben. |
| `'auto'` | Próbálkozik `server/discover`, majd visszaáll erre: `initialize`. `getProtocolEra()` visszaadja `'legacy'`. |
| `{ pin: '2026-07-28' }` | Nincs visszaállás. `connect()` a következő hibával utasítja el: `SdkError(EraNegotiationFailed)` (L57–58; a „rögzítési módban nincs visszaállás” itt található: `versionNegotiation.ts` L528–530). |

A rögzítési sor ennek a gyakorlatnak a „csendes visszaminősítés sikertelen” szabálya, amely be van építve az SDK-ba.

### Mit `'auto'` tekint a protokollkorszakra utaló bizonyítéknak

Az útmutató próbaszabályzata (L68–89) egyezik a specifikáció
[stdio-ra](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
és
[Streamable HTTP-re vonatkozó](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
visszamenőleges kompatibilitási szabályaival, és a hitelesítés tekintetében szigorúbb a Python SDK 2.3.0-nál:

- **A hitelesítés soha nem választja ki a protokollkorszakot.** „Egy HTTP `401` vagy `403` a próba elutasítása
  soha nem utal a protokollkorszakra.” `connect()` a következővel utasítja el: `SdkHttpError` amelynek kódja
  `ClientHttpAuthentication` vagy `ClientHttpForbidden`, és nem áll vissza
  (L75–82). A forráskódban a próba így sorolja be: `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Az 5xx-es válasz sem utal a protokollkorszakra.** A következővel utasítja el:
  `SdkHttpError(EraNegotiationFailed)` (L82–83).
- **Az időtúllépések a szállítási módtól függenek.** stdio esetén, ha nem érkezik válasz ennyi időn belül: `timeoutMs`
  , akkor régi verziót feltételez, és a kliens visszaáll. HTTP esetén ezzel utasítja el:
  `SdkError(RequestTimeout)` (L83–87). `timeoutMs` itt található:
  `versionNegotiation.ts` L53.
- **A stdio-próba egy testvérfolyamatban fut.** Ekkor: `StdioClientTransport`, a
  SDK egy rövid életű második folyamatból végzi a próbát. A saját munkamenetének folyamata
  nem látja `server/discover` (L91–98). Az útmutató indoklása: az rmcp-kiszolgálók leállnak
  minden olyan kérésre, amely azelőtt érkezik, hogy `initialize`. Ezért a TypeScript-huzal
  rögzítésén nem látszik a próba a visszaállásnál úgy, ahogyan ennek a gyakorlatnak a Python-nyomkövetésén
  látszik. Rögzítse a testvérfolyamatot, vagy ellenőrizze itt: `getProtocolEra()`.

Az útmutató azt is leírja, hogy kiknek nem ajánlott alapértelmezésként használni: `'auto'`: az indításonkénti folyamatot létrehozó CLI-k
és hibakereső eszközök, mivel a próba módosítja a rögzített átiratokat (L118–123).

## 4. lépés: Kiszolgálja mindkét protokollkorszakot a szerveren

Erre épített kiszolgáló esetén: `McpServer` nem változik. A belépési pontja viszont igen.

**Stdio.** Cserélje le ezt: `await server.connect(new StdioServerTransport())` erre:
`serveStdio(() => buildServer())` innen: `@modelcontextprotocol/server/stdio`
(L197–213). A következő átadásával: `{ legacy: 'reject' }` elutasíthatja a 2025-ös korszakú kapcsolódásokat. A
beállítás deklarációja `legacy?: 'serve' | 'reject'` itt található:
`packages/server/src/server/serveStdio.ts` L98, a `serveStdio` pedig az L375. sorban.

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

**HTTP.** Használja ezt: `createMcpHandler(factory)` innen: `@modelcontextprotocol/server`
(L138–155; `createMcpHandler.ts` L682). Alapértelmezés szerint `legacy: 'stateless'`
a 2025-ös korszak kéréseit munkamenet nélkül szolgálja ki, és `'reject'` elutasítja azokat
(`createMcpHandler.ts` L168). Node-on csomagolja be egyszer ezzel: `toNodeHandler(handler)`
innen: `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ha van munkamenet-alapú v1-es HTTP-kiszolgálója, irányítsa hozzá a 2025-ös forgalmat ennek használatával:
`isLegacyRequest(request)` egy `{ legacy: 'reject' }` kezelő elé
(L157–174).

Az SDK saját
[két protokollkorszakot kezelő példája](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
mindkettőt bemutatja: `serveStdio(buildServer)` (`server.ts` L47) és
`createMcpHandler(buildServer)` (`server.ts` L50), egy olyan klienssel, amely egyszer csatlakozik
ezzel: `mode: 'legacy'` és egyszer ezzel: `mode: 'auto'` (`client.ts` L24–43).

## 5. lépés: Futtassa a közös átiratot

A [állapot nélküli alapleckéhez tartozó TypeScript-megoldás](../../17-stateless-core/solution/typescript/README.md)
már használja ezt: `serveStdio(..., { legacy: 'reject' })` és ezt:
`createMcpHandler(..., { legacy: 'reject' })` a 2.4.0-ra rögzített csomagokkal
és a 2.1.2-es Node-adapterrel. Használjon Node.js 26.14.0-t és Python 3.13.17-et. Innen:
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Erre számítson: `Ran 1 test` és `OK`. `npm test` ezt az átiratot futtatja a saját
lecke `test_protocol.py`után, a mintaként szolgáló CI-futtatások pedig ezt `npm test`teszt
újrajátssza a közös
[huzalátiratot](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), ugyanazt, amelyet
az összes többi nyelv is újrajátszik.

### Ismert probléma: az SDK 2.4.0 stdio-ellenőrzései csak megnyitáskor vizsgálják a verziót

A specifikáció szerint, ha a kiszolgáló nem támogatja a kért verziót, akkor
**KELL** válaszolnia ezzel: `UnsupportedProtocolVersionError`, továbbá „a kiszolgáló
minden egyes kérést külön-külön elfogad vagy utasít el”
([A protokollverzió egyeztetése](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Az SDK 2.4.0-ban a `serveStdio` csak a megnyitó üzeneteket sorolja be. Az első olyan modern kérés után, amely nem
ez: `server/discover`, a kapcsolat rögzül,
a későbbi kérések pedig verzióellenőrzés nélkül közvetlenül a kiszolgálóhoz jutnak. Az
átirat `unsupported-version` lépése ezt észlelte: a következő után: `tools/list` ennél:
`2026-07-28`, egy `tools/list` azt állító `1900-01-01` eredményt adott vissza,
ahelyett, hogy `-32022`választ adott volna. Ez nem érinti a HTTP-kezelőt, mert az minden kérést ellenőriz.

A lecke kiszolgálója egy kis `VersionCheckedStdio`
szállítási réteggel kerüli meg ezt, amelyet a `serveStdio`beállításán keresztül `transport` ad át. A szállítási réteg
minden olyan kérésre, amely nem támogatott verziót állít, ezzel válaszol: `-32022` és az
`supported` valamint a `requested` értékeket, minden mást pedig továbbít. Távolítsa el
amint az SDK egyik kiadása minden stdio-kérést ellenőriz. **NEM ELLENŐRZÖTT:** hogy egy
későbbi SDK-kiadás javítja-e ezt. A tananyaghoz kapcsolódóan nem nyújtottak be hibajelentést az upstream projekthez.
tanfolyam.

## 6. lépés: Futtassa a régi partnerrel végzett gyakorlatot

A [régi partnerrel végzett TypeScript-megoldás](../solution/typescript/README.md) a
`@modelcontextprotocol/client` 2.4.0-t futtatja ugyanazokkal a befagyasztott Python-partnerekkel, mint
a Python-megoldás, és rögzíti a vezetéken továbbított összes üzenetet. Használjon Node.js
26.14.0-t és legalább Python 3.10-et. Innen:
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Erre számítson: `tests 30` és `pass 30`. A tesztek megerősítik a 3. lépésben szereplő módok táblázatát:
`'auto'` modern marad egy 2026-07-28-as partnerrel, minden régi próba-válasz esetén visszaáll erre: `initialize`
, és `{ pin: '2026-07-28' }` elutasítja ezzel:
`EraNegotiationFailed` azelőtt, hogy `initialize`. Ezeket a részleteket is megfigyelték,
amelyekről a 3. lépés felsorolásai nem szólnak:

- **A testvérfolyamatban végzett próba elrejti a protokollkorszakot a saját nyomkövetése elől.** Ezzel:
  `StdioClientTransport`, a munkamenet nyomkövetéséből hiányzik ez: `server/discover`, ezért
  nem tudja bizonyítani `2026-07-28` sem. Az
  `StdioClientTransport` üres alosztálya a munkamenet saját folyamatában végzi a próbát, ahol
  rögzítheti azt.
- **A 403-as válasz `InsufficientScopeError`.** csupaszon így jelenik meg:
  `SdkHttpError(ClientHttpForbidden)`, de ha a 403-as válaszhoz ez is társul:
  `error="insufficient_scope"` és nincs OAuth-szolgáltató, akkor így jelenik meg:
  `InsufficientScopeError`, ami nem `SdkError`. Egyik sem küld
  `initialize`.
- **stdio esetén a próba jogosultsági hibája valóban kiválaszt egy korszakot.** Ha a
  próba ... kap `-32010`, `'auto'` régi változatként kezeli, és elküldi `initialize`.
  Használj rögzítési módot, vagy magad utasítsd el a tartalékmegoldást, ahogyan a megoldás
  `refusePermissionFallback()` teszi. Ez az ellenőrzés ennek a labornak a gyakorlata, nem
  specifikációs szabály.
- **A kimenet ellenőrzése megköveteli `listTools()` elsőként.** `callTool()` elutasítja
  a strukturált tartalmat, amely sérti az eszköz `outputSchema`, mindkét korszakban, de
  csak akkor, ha egy korábbi `listTools()` gyorsítótárba tette a sémát.

Vissza a [lecke áttekintőjéhez](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->