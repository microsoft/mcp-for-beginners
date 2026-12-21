# Kartica za migraciju TypeScripta

> Ova lekcija cilja [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovu karticu upotrijebite za prijelaz TypeScript MCP poslužitelja i klijenta s v1
`@modelcontextprotocol/sdk` paketa (i starijih) na v2.4.0
modularne pakete (2026-07-28). Svaki naziv API-ja ovdje provjeren je prema
[oznaci v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
izvornog koda SDK-a.

> [!IMPORTANT]
> Korak 5 pokrenut je s Node.js 26.14.0 i Python 3.13.14 (2026-12-04).
> Ostali isječci nisu zasebno pokrenuti. Njihovi nazivi API-ja i citirano ponašanje
> preuzeti su iz označenog izvornog koda i dokumentacije povezane u svakom odjeljku.

Dva službena vodiča su:

- [Nadogradnja s v1.x na v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  promjena paketa.
- [Podrška za reviziju od 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  promjena protokola. Brojevi redaka u nastavku odnose se na ovu datoteku, osim ako nije navedeno drukčije.

## Korak 1: Napustite monolit v1

v1 je isporučivao sve u `@modelcontextprotocol/sdk`. v2 to razdvaja:

| Paket | Verzija | Što se iz njega uvozi |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio je u `./stdio` podputanji: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio je u `./stdio` podputanji: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstante. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Nodeov adapter ima zaseban niz verzija. |

Pokrenite codemod u korijenu paketa, a ne u `./src`, jer on također prepisuje
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod obrađuje većinu preimenovanja. Ona koja ćete primijetiti:

- **Uvozi za stdio premještaju se u podputanju**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` postaje
  `@modelcontextprotocol/client/stdio`.
- **Varijadni `server.tool()` uklonjen je**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Upotrijebite `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` sada je `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokalne pogreške su `SdkError`, a HTTP pogreške su
  `SdkHttpError` s tipiziranim `.status`.

## Korak 2: Sama nadogradnja i dalje govori jezikom 2025-11-25

Promjena paketa ne mijenja komunikaciju. Vodič za nadogradnju to navodi u 7. koraku
(`SKILL.md` L38-44): poslužitelj koji i dalje poziva
`server.connect(new StdioServerTransport())` opslužuje samo klijente iz razdoblja 2025., a
„klijent fiksiran na 2026-07-28 ne može se povezati s njim”. Na strani klijenta,
„Prema zadanim postavkama `Client.connect()` izvodi isto rukovanje `initialize` rukovanje
kao v1.x, bajt po bajt” (L43-44).

Dakle, ručno izrađeni zadani klijent i dalje je naslijeđeni klijent:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Korak 3: Omogućite to na klijentu

Dodajte `versionNegotiation` u opcije klijenta (L47-58;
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

`VersionNegotiationMode` je na `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
i `getNegotiatedProtocolVersion()` su na `client.ts` L1397 i L1386.

| `mode` | Što se događa s partnerom koji podržava samo 2025. |
| --- | --- |
| izostaje ili je `'legacy'` (zadano) | Nema probe. `initialize`, kao u v1. |
| `'auto'` | Izvodi probe `server/discover`, a zatim se vraća na `initialize`. `getProtocolEra()` vraća `'legacy'`. |
| `{ pin: '2026-07-28' }` | Nema povratka na staro. `connect()` odbija s `SdkError(EraNegotiationFailed)` (L57-58; „nema povratka u načinu fiksiranja” na `versionNegotiation.ts` L528-530). |

Redak za fiksiranje predstavlja pravilo ovog laboratorija „tiho vraćanje na stariju verziju nije dopušteno”, ugrađeno u SDK.

### Što `'auto'` smatra dokazom razdoblja

Pravila probe iz vodiča (L68-89) odgovaraju pravilima kompatibilnosti unatrag iz specifikacije za
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
i
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, a kad je riječ o autentifikaciji, stroža su od Python SDK-a 2.3.0:

- **Autentifikacija nikad ne određuje razdoblje.** „HTTP `401` ili `403` koji odbije probu
  nikad nije dokaz razdoblja.” `connect()` odbija s `SdkHttpError` čiji je kod
  `ClientHttpAuthentication` ili `ClientHttpForbidden`, bez povratka na stariju verziju
  (L75-82). U izvornom kodu proba ga klasificira kao `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ni 5xx nije dokaz razdoblja.** Odbija s
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Vremenska ograničenja ovise o transportu.** Na stdio, izostanak odgovora unutar `timeoutMs`
  znači da se radi o naslijeđenoj verziji pa se klijent vraća na nju. Na HTTP-u odbija s
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` nalazi se na
  `versionNegotiation.ts` L53.
- **Proba za stdio izvodi se u zasebnom procesu.** Na `StdioClientTransport`,
  SDK izvodi probe iz drugog, kratkoživućeg procesa. Vlastiti proces sesije
  nikad ne vidi `server/discover` (L91-98). Vodič objašnjava razlog: poslužitelji rmcp izlaze
  na svaki zahtjev koji stigne prije `initialize`. Stoga snimka komunikacije TypeScripta
  pri vraćanju na stariju verziju neće prikazati probu onako kako to čini Pythonov trag u ovom laboratoriju.
  Snimite zasebni proces ili provjerite `getProtocolEra()`.

Vodič također navodi tko ne bi trebao zadano upotrebljavati `'auto'`: CLI-jevi koji se pokreću za svaki poziv
i alati za otklanjanje pogrešaka jer proba mijenja snimljene transkripte (L118-123).

## Korak 4: Omogućite oba razdoblja na poslužitelju

izrađen na `McpServer` ne mijenja se. Mijenja se njegova ulazna točka.

**Stdio.** Zamijenite `await server.connect(new StdioServerTransport())` s
`serveStdio(() => buildServer())` iz `@modelcontextprotocol/server/stdio`
(L197-213). Proslijedite `{ legacy: 'reject' }` da biste odbili povezivanja iz razdoblja 2025. Opcija
deklarirana je kao `legacy?: 'serve' | 'reject'` na
`packages/server/src/server/serveStdio.ts` L98, a `serveStdio` je na L375.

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

**HTTP.** Upotrijebite `createMcpHandler(factory)` iz `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Njegova zadana postavka `legacy: 'stateless'`
opslužuje zahtjeve iz razdoblja 2025. bez sesija, a `'reject'` odbija ih
(`createMcpHandler.ts` L168). Na Nodeu ga jednom omotajte s `toNodeHandler(handler)`
iz `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ako imate HTTP poslužitelj v1 sa sesijama, usmjerite promet iz 2025. na njega pomoću
`isLegacyRequest(request)` ispred rukovatelja `{ legacy: 'reject' }` zahtjevima
(L157-174).

SDK-ov vlastiti
[primjer za oba razdoblja](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
prikazuje oboje: `serveStdio(buildServer)` (`server.ts` L47) i
`createMcpHandler(buildServer)` (`server.ts` L50), a klijent se povezuje
jednom pomoću `mode: 'legacy'` i jednom pomoću `mode: 'auto'` (`client.ts` L24-43).

## Korak 5: Pokrenite zajednički transkript

Rješenje TypeScript za lekciju o [jezgrenim funkcijama bez stanja](../../17-stateless-core/solution/typescript/README.md)
već upotrebljava `serveStdio(..., { legacy: 'reject' })` i
`createMcpHandler(..., { legacy: 'reject' })` s paketima fiksiranima na 2.4.0
te Node adapterom 2.1.2. Upotrijebite Node.js 26.14.0 i Python 3.13.17. Iz
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Očekujte da `Ran 1 test` i `OK`. `npm test` pokrene ovaj transkript nakon vlastitog
koraka lekcije `test_protocol.py`, a probni CI-izvođači `npm test`test
ponovno izvodi zajednički
[transkript komunikacije](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), isti onaj koji
ponovno izvode svi drugi jezici.

### Poznati problem: stdio u SDK-u 2.4.0 provjerava verziju samo pri otvaranju

Specifikacija kaže da, ako poslužitelj ne implementira zatraženu verziju,
**MORA** odgovoriti s `UnsupportedProtocolVersionError`, te da „poslužitelj
neovisno prihvaća ili odbija svaki zahtjev”
([Dogovaranje verzije protokola](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

U SDK-u 2.4.0, `serveStdio` klasificira samo početne poruke. Nakon
prvog modernog zahtjeva koji nije `server/discover`, veza se fiksira
i kasniji se zahtjevi prosljeđuju izravno poslužitelju bez provjere verzije. Ovaj
korak u transkriptu `unsupported-version` otkrio je problem: nakon `tools/list` na
`2026-07-28`, poslužitelj `tools/list` koji je naveo `1900-01-01` vratio je rezultat umjesto
odgovora `-32022`. To ne utječe na HTTP rukovatelj jer provjerava svaki zahtjev.

Poslužitelj lekcije zaobilazi taj problem malim `VersionCheckedStdio`
transportom, proslijeđenim putem opcije `serveStdio`za `transport` transport. Taj transport
odgovara na svaki zahtjev koji navodi nepodržanu verziju s `-32022` i vrijednostima
`supported` i `requested` , a sve ostalo prosljeđuje dalje. Uklonite
ga kada izdanje SDK-a bude provjeravalo svaki zahtjev stdio. **NEPROVJERENO:** je li
neko kasnije izdanje SDK-a to ispravilo. U ovom tečaju nije prijavljen problem uzvodnom projektu.
tečaja.

## Korak 6: Pokrenite vježbu sa starijim partnerom

Rješenje TypeScript za [vježbu sa starijim partnerom](../solution/typescript/README.md) pokreće
`@modelcontextprotocol/client` verziju 2.4.0 s istim zamrznutim Pythonovim partnerima kao
Pythonovo rješenje i bilježi svaku poruku na žici. Upotrijebite Node.js
26.14.0 i Python 3.10 ili noviji. Iz
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Očekujte da `tests 30` i `pass 30`. Testovi potvrđuju tablicu načina u 3. koraku:
`'auto'` ostaje u modernom načinu s partnerom za 2026-07-28, vraća se na `initialize`
za svaki odgovor probe iz naslijeđenog razdoblja i `{ pin: '2026-07-28' }` odbija s
`EraNegotiationFailed` prije `initialize`. Uočili su i ove pojedinosti,
koje nisu navedene u popisima u 3. koraku:

- **Zasebna proba skriva razdoblje iz vašeg vlastitog traga.** Uz
  `StdioClientTransport`, trag sesije ne sadrži `server/discover`, pa
  ne može dokazati `2026-07-28` ni jedno ni drugo. Prazna potklasa od
  `StdioClientTransport` izvodi probe u vlastitom procesu sesije, gdje je možete
  snimiti.
- **Pogreška 403 može se pojaviti kao `InsufficientScopeError`.** Običan 403 daje
  `SdkHttpError(ClientHttpForbidden)`, ali 403 s
  `error="insufficient_scope"` i bez pružatelja OAuth-a daje
  `InsufficientScopeError`, što nije `SdkError`. Niti jedno ne šalje
  `initialize`.
- **Na stdio sučelju pogreška dopuštenja pri provjeri ipak odabire eru.** Ako sonda
  dobije `-32010`, `'auto'` smatra je naslijeđenom i šalje `initialize`.
  Koristite način rada za fiksiranje verzije ili sami odbijte rezervnu mogućnost, kao što i
  `refusePermissionFallback()` čini. Ta je zaštita praksa ovog laboratorija, a ne
  pravilo specifikacije.
- **Provjera valjanosti izlaza zahtijeva `listTools()` najprije.** `callTool()` odbacuje
  strukturirani sadržaj koji narušava `outputSchema`, u objema erama, ali
  samo kada je neki raniji `listTools()` predmemorirao shemu.

Vratite se na [pregled lekcije](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->