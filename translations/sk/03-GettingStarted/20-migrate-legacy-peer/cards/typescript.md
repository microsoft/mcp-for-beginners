# Migračná karta TypeScriptu

> Táto lekcia sa zameriava na [špecifikáciu MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pomocou tejto karty môžete migrovať server a klienta MCP v TypeScripte z verzie v1
`@modelcontextprotocol/sdk` balíka (a starších) na verziu v2.4.0
modulárnych balíkov (2026-07-28). Každý názov API tu bol overený voči
[značke v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
zdrojového kódu SDK.

> [!IMPORTANT]
> Krok 5 bol spustený s Node.js 26.14.0 a Python 3.13.14 (2026-12-04). Ostatné úryvky
> neboli spustené samostatne. Ich názvy API a citované správanie
> vychádzajú zo zdrojového kódu s označenou verziou a z dokumentácie odkazovanej v jednotlivých častiach.

Dva oficiálne návody sú:

- [Prechod z v1.x na v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  presun balíkov.
- [Podpora revízie z 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  prechod protokolu. Čísla riadkov nižšie odkazujú na tento súbor, ak nie je uvedené inak.

## Krok 1: Opustite monolit v1

Verzia v1 obsahovala všetko v `@modelcontextprotocol/sdk`. Verzia v2 to rozdeľuje:

| Balík | Verzia | Čo z neho importujete |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio je v `./stdio` podceste: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio je v `./stdio` podceste: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konštanty. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adaptér Node má vlastnú číselnú postupnosť verzií. |

Spustite codemod v koreňovom adresári balíka, nie v `./src`, pretože prepisuje aj
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod sa postará o väčšinu premenovaní. Zmeny, ktoré si všimnete:

- **Importy Stdio sa presúvajú do podcesty**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` sa zmení na
  `@modelcontextprotocol/client/stdio`.
- **Variadická verzia `server.tool()` sa odstránila**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Použite `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` je teraz `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokálne zlyhania sú `SdkError`, HTTP zlyhania sú
  `SdkHttpError` s typovaným `.status`.

## Krok 2: Samotná aktualizácia stále používa protokol z 2025-11-25

Presun balíkov nemení komunikáciu po sieti. Návod na aktualizáciu to uvádza v kroku 7
(`SKILL.md` L38-44): server, ktorý stále volá
`server.connect(new StdioServerTransport())` obsluhuje iba klientov z éry 2025 a
„klient pripnutý k verzii 2026-07-28 sa k nemu nemôže pripojiť“. Na strane klienta platí, že
„Predvolene `Client.connect()` vykonáva rovnaké podanie ruky z roku 2025 `initialize` ako
vo verzii v1.x, bajt po bajte“ (L43-44).

Ručne vytvorený predvolený klient je teda stále zastaraný klient:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Krok 3: Zapnite podporu na klientovi

Pridajte `versionNegotiation` do možností klienta (L47-58;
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
a `getNegotiatedProtocolVersion()` sú na `client.ts` L1397 a L1386.

| `mode` | Správanie pri komunikácii s partnerom podporujúcim iba verziu z roku 2025 |
| --- | --- |
| chýba alebo je `'legacy'` (predvolená) | Bez sondy. `initialize`, ako vo verzii v1. |
| `'auto'` | Vykoná sondy `server/discover`, potom prejde späť na `initialize`. `getProtocolEra()` vráti `'legacy'`. |
| `{ pin: '2026-07-28' }` | Bez návratu k staršej verzii. `connect()` zamietne požiadavku s `SdkError(EraNegotiationFailed)` (L57-58; „v režime pripnutia nedochádza k návratu k staršej verzii“ v `versionNegotiation.ts` L528-530). |

Riadok režimu pripnutia predstavuje pravidlo tohto cvičenia „tiché zníženie verzie zlyhá“, ktoré je zabudované do SDK.

### Čo `'auto'` považuje za dôkaz éry

Politika sondovania v návode (L68-89) zodpovedá pravidlám špecifikácie pre
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
a
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
týkajúcim sa spätnej kompatibility, pričom pri overovaní je prísnejšia než Python SDK 2.3.0:

- **Overenie nikdy neurčuje éru.** „HTTP `401` alebo `403` zamietnutie sondy nikdy nie je
  dôkazom éry“. `connect()` zamietne požiadavku s `SdkHttpError` s kódom
  `ClientHttpAuthentication` alebo `ClientHttpForbidden`a neprejde na staršiu verziu
  (L75-82). Zdrojový kód klasifikuje sondu ako `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ani chyba 5xx nie je dôkazom éry.** Zamietne požiadavku s
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Časové limity závisia od prenosovej vrstvy.** V prípade stdio sa neprijatie odpovede do uplynutia `timeoutMs`
  považuje za zastaranú verziu, takže klient prejde späť na ňu. V prípade HTTP zamietne požiadavku s
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` je na
  `versionNegotiation.ts` L53.
- **Sonda stdio sa spúšťa v samostatnom procese.** V prípade `StdioClientTransport`, SDK vykoná sondu z druhého, krátkodobého procesu. Vlastný proces
  vašej relácie
  nikdy neuvidí `server/discover` (L91-98). Návod vysvetľuje dôvod: servery rmcp ukončujú činnosť
  pri každej požiadavke, ktorá príde pred `initialize`. Záznam komunikácie TypeScriptu
  pri návrate k staršej verzii preto nezachytí sondu tak, ako ju zachytáva trasovanie v Pythone v tomto cvičení.
  Zaznamenajte komunikáciu samostatného procesu alebo si pozrite `getProtocolEra()`.

Návod tiež uvádza, kto by nemal predvolene používať `'auto'`: CLI spúšťané pri každom vyvolaní
a nástroje na ladenie, pretože sonda mení zaznamenané prepisy (L118-123).

## Krok 4: Obsluhujte na serveri obe éry

Vytvorené na základe `McpServer` sa nemení. Mení sa jeho vstupný bod.

**Stdio.** Nahraďte `await server.connect(new StdioServerTransport())` pomocou
`serveStdio(() => buildServer())` z `@modelcontextprotocol/server/stdio`
(L197-213). Odovzdajte `{ legacy: 'reject' }` na odmietnutie pripojení z éry 2025. Možnosť
je deklarovaná ako `legacy?: 'serve' | 'reject'` na
`packages/server/src/server/serveStdio.ts` L98 a `serveStdio` je na L375.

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

**HTTP.** Použite `createMcpHandler(factory)` z `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Jeho predvolená konfigurácia `legacy: 'stateless'`
obsluhuje požiadavky z éry 2025 bez relácií a `'reject'` ich odmieta
(`createMcpHandler.ts` L168). V Node ho raz obaľte pomocou `toNodeHandler(handler)`
z `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ak máte HTTP server v1 s reláciami, smerujte naň prenos z roku 2025 pomocou
`isLegacyRequest(request)` pred `{ legacy: 'reject' }` obslužnou funkciou
(L157-174).

Vlastný príklad SDK pre
[obe éry](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ukazuje oboje: `serveStdio(buildServer)` (`server.ts` L47) a
`createMcpHandler(buildServer)` (`server.ts` L50), ku ktorému sa klient pripája
raz pomocou `mode: 'legacy'` a raz pomocou `mode: 'auto'` (`client.ts` L24-43).

## Krok 5: Spustite spoločný prepis komunikácie

Riešenie v [TypeScripte pre základnú lekciu bezstavového servera](../../17-stateless-core/solution/typescript/README.md)
už používa `serveStdio(..., { legacy: 'reject' })` a
`createMcpHandler(..., { legacy: 'reject' })` s balíkmi pripnutými na verziu 2.4.0
a s adaptérom Node vo verzii 2.1.2. Použite Node.js 26.14.0 a Python 3.13.17. Spustite z
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Očakávajte, že `Ran 1 test` a `OK`. `npm test` spustí tento prepis po vlastnom teste
lekcie `test_protocol.py`, a že ukážková CI spustí testy `npm test`. Test
opakovane prehráva spoločný
[prepis komunikácie po sieti](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), teda ten istý prepis, ktorý
opakovane prehrávajú všetky ostatné jazyky.

### Známy problém: stdio v SDK 2.4.0 kontroluje verziu iba pri otváraní spojenia

Špecifikácia uvádza, že ak server nepodporuje požadovanú verziu,
**MUSÍ** odpovedať hodnotou `UnsupportedProtocolVersionError`a že „server
prijíma alebo odmieta každú požiadavku nezávisle“
([Vyjednávanie verzie protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

V SDK 2.4.0 `serveStdio` klasifikuje iba úvodné správy. Po
prvej modernej požiadavke, ktorá nie je `server/discover`sa spojenie pripne k danej verzii
a ďalšie požiadavky sa bez kontroly verzie odovzdajú priamo serveru. Tento
krok v prepise `unsupported-version` odhalil problém: po `tools/list` na
`2026-07-28`klient `tools/list` tvrdil, že používa `1900-01-01` a namiesto toho vrátil výsledok
ako `-32022`. Obslužná funkcia HTTP nie je týmto ovplyvnená, pretože kontroluje každú požiadavku.

Server v lekcii tento problém obchádza pomocou malej `VersionCheckedStdio`
prenosovej vrstvy odovzdanej cez `serveStdio`voľbu `transport` . Prenosová vrstva
odpovedá na každú požiadavku, ktorá uvádza nepodporovanú verziu, hodnotou `-32022` a hodnotami
`supported` a `requested` , pričom všetko ostatné prepúšťa ďalej. Odstráňte ju
po vydaní verzie SDK, ktorá kontroluje každú požiadavku stdio. **NEOVERENÉ:** je, či
novšia verzia SDK tento problém opravuje. V rámci tohto
kurzu nebol nahlásený žiadny problém upstreamu.

## Krok 6: Spustite cvičenie so zastaraným partnerom

Riešenie v [TypeScripte pre cvičenie so zastaraným partnerom](../solution/typescript/README.md) spúšťa
`@modelcontextprotocol/client` verziu 2.4.0 voči tým istým zmrazeným partnerom v Pythone ako
riešenie v Pythone a zaznamenáva každú správu prenášanú po sieti. Použite Node.js
26.14.0 a Python 3.10 alebo novší. Spustite z
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Očakávajte, že `tests 30` a `pass 30`. Testy potvrdzujú tabuľku režimov z kroku 3:
`'auto'` zostáva v modernom režime pri komunikácii s partnerom z 2026-07-28, pri každej odpovedi sondy pre zastaranú verziu prechádza späť na `initialize`
a `{ pin: '2026-07-28' }` odmieta požiadavku s
`EraNegotiationFailed` pred `initialize`. Z testov vyplynuli aj tieto podrobnosti,
ktoré odrážky v kroku 3 neuvádzajú:

- **Sonda v samostatnom procese skryje éru pred vaším vlastným trasovaním.** Pri použití
  `StdioClientTransport`trasovanie relácie neobsahuje `server/discover`, takže
  nedokáže nič dokázať `2026-07-28` ani jedno, ani druhé. Prázdna podtrieda
  `StdioClientTransport` vykonáva sondu v procese samotnej relácie, kde ju môžete
  zaznamenať.
- **Odpoveď 403 môže uniknúť ako `InsufficientScopeError`.** Samotná odpoveď 403 vráti
  `SdkHttpError(ClientHttpForbidden)`, ale odpoveď 403 s
  `error="insufficient_scope"` a bez poskytovateľa OAuth vráti
  `InsufficientScopeError`, čo nie je `SdkError`. Ani jedna z nich neodosiela
  `initialize`.
- **Pri použití stdio chyba oprávnení pri sonde skutočne určuje zvolenú éru.** Ak
  sonda dostane `-32010`, `'auto'` považuje to za starší režim a odošle `initialize`.
  Použite režim pin alebo sami odmietnite záložný postup, ako to robí riešenie
  `refusePermissionFallback()` urobí. Táto ochrana je postupom tohto laboratórneho cvičenia, nie
  pravidlom špecifikácie.
- **Validácia výstupu vyžaduje `listTools()` najprv.** `callTool()` odmieta
  štruktúrovaný obsah, ktorý porušuje požiadavky nástroja `outputSchema`, v oboch érach, ale
  iba vtedy, keď predchádzajúci `listTools()` uložil schému do vyrovnávacej pamäte.

Vráťte sa na [prehľad lekcie](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->