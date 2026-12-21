# Kartica za migracijo TypeScript

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

S to kartico preselite strežnik in odjemalca MCP v TypeScriptu iz paketa v1
`@modelcontextprotocol/sdk` paketa (in starejših) na v2.4.0
modularne pakete (2026-07-28). Vsako ime API-ja tukaj je bilo preverjeno glede na
[oznako v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
izvorne kode SDK-ja.

> [!IMPORTANT]
> Korak 5 je bil izveden z Node.js 26.14.0 in Python 3.13.14 (2026-12-04).
> Drugi izseki niso bili izvedeni ločeno. Imena njihovih API-jev in navedeno vedenje
> izhajajo iz označene izvorne kode in dokumentacije, povezane v posameznih razdelkih.

Uradna vodnika sta:

- [Nadgradnja z v1.x na v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  premik paketov.
- [Podpora reviziji 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  premik protokola. Številke vrstic spodaj se nanašajo na to datoteko, razen če je navedeno drugače.

## Korak 1: Zapustite monolit v1

v1 je vseboval vse v `@modelcontextprotocol/sdk`. v2 to razdeli:

| Paket | Različica | Kaj uvozite iz njega |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio je v podpoti `./stdio` podpoti: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio je v podpoti `./stdio` podpoti: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstante. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adapter Node ima svoje zaporedje različic. |

Codemod zaženite v korenu paketa, ne v `./src`, saj prepiše tudi
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod poskrbi za večino preimenovanj. Opazili boste predvsem naslednje:

- **Uvozi Stdio se premaknejo v podpot**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` postane
  `@modelcontextprotocol/client/stdio`.
- **Variadični `server.tool()` je odstranjen**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Uporabite `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` je zdaj `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokalni neuspehi so `SdkError`, neuspehi HTTP pa so
  `SdkHttpError` z označenim tipom `.status`.

## Korak 2: Sama nadgradnja še vedno uporablja 2025-11-25

Premik paketov ne spremeni komunikacije. Vodnik za nadgradnjo to pove v 7. koraku
(`SKILL.md` L38-44): strežnik, ki še vedno kliče
`server.connect(new StdioServerTransport())` streže samo odjemalcem iz obdobja 2025, in
»odjemalec, pripet na 2026-07-28, se ne more povezati z njim«. Na strani odjemalca
Privzeto `Client.connect()` izvede isto rokovanje iz leta 2025 `initialize` rokovanje
kot v1.x, bajt za bajtom« (L43-44).

Torej je ročno sestavljen privzeti odjemalec še vedno podedovani odjemalec:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Korak 3: Omogočite to na odjemalcu

Dodajte `versionNegotiation` možnostim odjemalca (L47-58;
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

`VersionNegotiationMode` je pri `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
in `getNegotiatedProtocolVersion()` sta pri `client.ts` L1397 in L1386.

| `mode` | Kaj se zgodi pri povezavi z vrstnikom, ki podpira samo leto 2025 |
| --- | --- |
| manjka ali je `'legacy'` (privzeto) | Brez preverjanja. `initialize`, kot v v1. |
| `'auto'` | Preveri `server/discover`, nato preklopi na `initialize`. `getProtocolEra()` vrne `'legacy'`. |
| `{ pin: '2026-07-28' }` | Brez preklopa. `connect()` zavrne z `SdkError(EraNegotiationFailed)` (L57-58; »v načinu pripenjanja ni preklopa« pri `versionNegotiation.ts` L528-530). |

Vrstica s pripenjanjem izraža pravilo tega laboratorija »tiha degradacija ne uspe«, ki je vgrajeno v SDK.

### Kaj `'auto'` obravnava kot dokaz za obdobje

Pravila preverjanja v vodniku (L68-89) se ujemajo s pravili specifikacije za
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
in
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
o združljivosti za nazaj, pri preverjanju pristnosti pa so strožja kot SDK Python 2.3.0:

- **Preverjanje pristnosti nikoli ne določa obdobja.** »Odgovor HTTP `401` ali `403` zavrnitev preverjanja
  nikoli nista dokaz za obdobje.« `connect()` zavrne z `SdkHttpError` katerega koda je
  `ClientHttpAuthentication` ali `ClientHttpForbidden`, in ne preklopi na rezervno možnost
  (L75-82). V izvorni kodi ga preverjanje razvrsti kot `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Tudi napaka 5xx ni dokaz za obdobje.** Zavrne z
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Časovne omejitve so odvisne od transporta.** na stdio pomeni, da ni odgovora, zato odjemalec sklepa, da gre za podedovano različico, in preklopi na rezervno možnost. Pri HTTP zavrne z `timeoutMs`
  pomeni podedovano različico, zato odjemalec preklopi na rezervno možnost. Pri HTTP zavrne z
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` je pri
  `versionNegotiation.ts` L53.
- **Preverjanje stdio poteka v vzporednem procesu.** Pri `StdioClientTransport`, SDK preverjanje izvede v drugem, kratkoživečem procesu. Lastni proces vaše seje
  nikoli ne vidi
  L91-98 `server/discover` (. Vodnik pojasnjuje, da se strežniki rmcp končajo)ob vsaki zahtevi, ki prispe pred
  . Zato posnetek komunikacije TypeScript `initialize`pri preklopu na rezervno možnost ne bo pokazal preverjanja tako kot sled Python v tem laboratoriju
  kaže. Zabeležite vzporedni proces ali preverite
  Vodnik tudi pove, kdo naj ne nastavi privzete vrednosti na `getProtocolEra()`.

: CLI-ji, ki se zaženejo za vsak klic, `'auto'`in orodja za odpravljanje napak, saj preverjanje spremeni posnete prepise
L118-123 (Korak 4: Na strežniku podprite obe obdobji).

## Strežnik, zgrajen na

se ne spremeni. Spremeni se njegova vstopna točka. `McpServer` Stdio

**Zamenjajte.** z `await server.connect(new StdioServerTransport())` iz
`serveStdio(() => buildServer())` L197-213 `@modelcontextprotocol/server/stdio`
(. Podajte)za zavrnitev povezav iz obdobja 2025. Možnost `{ legacy: 'reject' }` je deklarirana kot
pri `legacy?: 'serve' | 'reject'` L98, možnost
`packages/server/src/server/serveStdio.ts` pa je pri L375. `serveStdio` HTTP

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

**Uporabite.** iz `createMcpHandler(factory)` L138-155; `@modelcontextprotocol/server`
(L682 `createMcpHandler.ts` . Privzeta nastavitev)streže zahtevam iz obdobja 2025 brez sej, zahteve iz tega obdobja pa `legacy: 'stateless'`
zavrne `'reject'` L168
(`createMcpHandler.ts` . V Node ga enkrat ovijte z)iz `toNodeHandler(handler)`
L176; `@modelcontextprotocol/node` (L129 `packages/middleware/node/src/toNodeHandler.ts`
. Če imate strežnik HTTP v1, ki uporablja seje, usmerite promet 2025 nanj z uporabo)pred
`isLegacyRequest(request)` obdelovalnikom `{ legacy: 'reject' }` L157-174
(Lastni).

primer za obe obdobji
[SDK-ja](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
prikazuje oboje: `serveStdio(buildServer)` (`server.ts` L47) in
`createMcpHandler(buildServer)` (`server.ts` L50), odjemalec pa se poveže
enkrat z `mode: 'legacy'` in enkrat z `mode: 'auto'` (`client.ts` L24-43).

## Korak 5: Zaženite skupni prepis komunikacije

Rešitev TypeScript za [lekcijo o jedru brez stanja](../../17-stateless-core/solution/typescript/README.md)
že uporablja `serveStdio(..., { legacy: 'reject' })` in
`createMcpHandler(..., { legacy: 'reject' })` s paketi, pripetimi na različico 2.4.0
in adapterjem Node različice 2.1.2. Uporabite Node.js 26.14.0 in Python 3.13.17. V
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Pričakujte, da bosta `Ran 1 test` in `OK`. `npm test` izvedla ta prepis komunikacije po lekcijinih lastnih
, vzorčni zagoni CI pa `test_protocol.py`. Preizkus `npm test`ponovno predvaja skupni
prepis komunikacije
[, isti, ki ga ponovno predvajajo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)vsi drugi jeziki.
Znana težava: stdio v SDK-ju 2.4.0 preveri različico samo ob vzpostavitvi povezave

### Specifikacija pravi, da se mora strežnik, če ne podpira zahtevane različice, odzvati z

MUST
**z** , in da »strežnik `UnsupportedProtocolVersionError`vsako zahtevo sprejme ali zavrne neodvisno«
Pogajanje o različici protokola
([V SDK-ju 2.4.0](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

razvrsti samo začetna sporočila. Po `serveStdio` prvi sodobni zahtevi, ki ni
, se različica povezave pripne `server/discover`in poznejše zahteve se posredujejo neposredno strežniku brez preverjanja različice. Ta
korak v prepisu komunikacije
je to odkril: po `unsupported-version` pri `tools/list` , je zahteva
`2026-07-28`trdila, da `tools/list` namesto tega vrnila rezultat `1900-01-01` in ne
. To ne vpliva na obdelovalnik HTTP, saj ta preveri vsako zahtevo. `-32022`Strežnik v lekciji to obide z majhnim

transportom, posredovanim prek možnosti `VersionCheckedStdio`
v `serveStdio`. Transport `transport` na vsako zahtevo, ki navaja nepodprto različico, odgovori z
in vrednostma `-32022` ter
`supported` , vse drugo pa posreduje naprej. Odstranite `requested` ga, ko bo izdaja SDK-ja preverjala vsako zahtevo stdio.
NEPREVERJENO **ali:** bo poznejša izdaja SDK-ja to odpravila. V okviru tega tečaja ni bila vložena nobena prijava težave navzgor v projekt.
Korak 6: Zaženite vajo z vrstnikom starejše različice
Rešitev TypeScript za

## vajo z vrstnikom starejše različice

zažene [različico 2.4.0 proti istim zamrznjenim vrstnikom Python kot](../solution/typescript/README.md) rešitev Python in zabeleži vsako sporočilo v komunikaciji. Uporabite Node.js
`@modelcontextprotocol/client` 26.14.0 in Python 3.10 ali novejši. V
Pričakujte, da bosta
in
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

izvedla preizkuse. Ti potrjujejo tabelo načinov iz 3. koraka: `tests 30` ostane v sodobnem načinu pri povezavi z vrstnikom 2026-07-28, preklopi na `pass 30`za vsak odgovor na preverjanje podedovane različice in
`'auto'` zavrne z `initialize`
pred `{ pin: '2026-07-28' }` . Opazili so tudi naslednje podrobnosti,
`EraNegotiationFailed` ki niso navedene v alinejah 3. koraka: `initialize`Preverjanje v vzporednem procesu skrije obdobje pred vašo sledjo
Pri uporabi

- **, sled seje ne vsebuje.** , zato
  `StdioClientTransport`ne more potrditi `server/discover`niti enega niti drugega. Prazna podrazreda razreda
  preverja v lastnem procesu seje, kjer ga lahko `2026-07-28` zabeležite.
  `StdioClientTransport` Napaka 403 se lahko prikaže kot
  Preprost 403 vrne
- **, toda 403 z `InsufficientScopeError`.** in brez ponudnika OAuth vrne
  `SdkHttpError(ClientHttpForbidden)`, kar ni
  `error="insufficient_scope"` . Noben od njiju ne pošlje»} } os.Getenv?
  `InsufficientScopeError`» `SdkError`.
  `initialize`.
- **Pri stdio napaka dovoljenj pri sondi vendarle določi obdobje.** Če
  sonda prejme `-32010`, `'auto'` to obravnava kot podedovano različico in pošlje `initialize`.
  Uporabite način pripenjanja ali pa sami zavrnite nadomestno možnost, tako kot rešitev
  `refusePermissionFallback()` to počne. Ta varovalka je praksa tega laboratorija, ne
  pravilo specifikacije.
- **Preverjanje izhoda zahteva `listTools()` najprej.** `callTool()` zavrne
  strukturirano vsebino, ki krši omejitev orodja `outputSchema`, v obeh obdobjih, vendar
  samo če je predhodni `listTools()` predpomnil shemo.

Vrnite se na [pregled lekcije](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->