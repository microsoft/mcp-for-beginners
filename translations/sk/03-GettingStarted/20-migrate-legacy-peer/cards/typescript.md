# Prehľad migrácie TypeScriptu

> Táto lekcia sa zameriava na [špecifikáciu MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento prehľad použite na prechod servera a klienta MCP v TypeScripte z
`@modelcontextprotocol/sdk` balíka (z 2025-11-25 a starších) na
modulárne balíky (2026-07-28). Každý názov API v tomto dokumente bol overený oproti
[značke v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
zdrojového kódu SDK.

> [!IMPORTANT]
> Krok 5 bol spustený s Node.js 26.14.0 a Pythonom 3.13.14 (2026-12-04).
> Ostatné úryvky sa nespúšťali samostatne. Názvy ich rozhraní API a citované správanie
> pochádzajú zo zdrojového kódu a dokumentácie označených verziou, na ktoré odkazuje každá časť.

Dve oficiálne príručky sú:

- [Prechod z v1.x na v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  presun balíkov.
- [Podpora revízie z 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  zmena protokolu. Čísla riadkov nižšie odkazujú na tento súbor, pokiaľ nie je uvedené inak.

## Krok 1: Opustite monolit v1

Verzia v1 dodávala všetko v `@modelcontextprotocol/sdk`. Verzia v2 to rozdeľuje:

| Balík | Verzia | Čo z neho importujete |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio sa nachádza v podceste `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio sa nachádza v podceste `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Konštanty Zod. `*Schema` konštanty. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adaptér Node má vlastnú postupnosť verzií. |

Spustite codemod v koreňovom adresári balíka, nie v `./src`, pretože prepisuje aj
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod zvládne väčšinu premenovaní. Zmeny, ktoré si všimnete:

- **Importy Stdio sa presúvajú do podcesty**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` sa zmení na
  `@modelcontextprotocol/client/stdio`.
- **Variadická forma `server.tool()` sa odstraňuje**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Použite `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` teraz je `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokálne zlyhania sú `SdkError`, a zlyhania HTTP sú
  `SdkHttpError` s typovaným `.status`.

## Krok 2: Samotná aktualizácia stále používa protokol z 2025-11-25

Presun balíkov nemení komunikáciu po sieti. Príručka k aktualizácii to uvádza v kroku 7
(`SKILL.md` L38-44): server, ktorý stále volá
`server.connect(new StdioServerTransport())` obsluhuje iba klientov z éry 2025 a
„klient pripnutý k verzii 2026-07-28 sa k nemu nemôže pripojiť“. Na strane klienta
„Predvolene `Client.connect()` vykonáva rovnaké nadviazanie spojenia z roku 2025 `initialize` handshake
ako v1.x, bajt po bajte“ (L43-44).

Ručne vytvorený predvolený klient je teda stále klientom používajúcim starší protokol:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Krok 3: Aktivujte podporu na strane klienta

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

`VersionNegotiationMode` je `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
a `getNegotiatedProtocolVersion()` sú na `client.ts` L1397 a L1386.

| `mode` | Správanie pri spojení s partnerom podporujúcim iba verziu z roku 2025 |
| --- | --- |
| chýba alebo `'legacy'` (predvolené) | Žiadne testovacie volanie. `initialize`, ako vo v1. |
| `'auto'` | Vykoná testovacie volanie `server/discover`, potom prejde späť na `initialize`. `getProtocolEra()` vracia `'legacy'`. |
| `{ pin: '2026-07-28' }` | Bez záložného režimu. `connect()` odmietne s chybou `SdkError(EraNegotiationFailed)` (L57-58; „v režime pripnutia nie je k dispozícii záložný režim“ na `versionNegotiation.ts` L528-530). |

Riadok s pripnutím vyjadruje pravidlo tejto skúšobnej úlohy: „tichý prechod na staršiu verziu zlyhá“. Je zabudované do SDK.

### Čo `'auto'` považuje za dôkaz éry protokolu

Politika testovacieho volania v príručke (L68-89) zodpovedá pravidlám špecifikácie pre
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
a
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
a pri overovaní je prísnejšia než Python SDK 2.3.0:

- **Overenie nikdy neurčuje éru protokolu.** „HTTP `401` alebo `403` odmietnutie testovacieho volania nie je
  nikdy dôkazom éry protokolu.“ `connect()` odmietne s `SdkHttpError` ktorého kód je
  `ClientHttpAuthentication` alebo `ClientHttpForbidden`, a neprejde na záložný režim
  (L75-82). V zdrojovom kóde sa testovacie volanie klasifikuje ako `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ani chyba 5xx nie je dôkazom éry protokolu.** Odmietne s chybou
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Časové limity závisia od prenosovej vrstvy.** V prípade stdio sa neodpovedanie do uplynutia `timeoutMs`
  považuje za staršiu verziu, takže klient prejde na záložný režim. V prípade HTTP sa odmietne s chybou
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` sa nachádza na
  `versionNegotiation.ts` L53.
- **Testovacie volanie stdio sa vykonáva v samostatnom procese.** V prípade `StdioClientTransport`,
  SDK vykonáva testovacie volanie v druhom, krátkodobom procese. Vlastný proces relácie
  nikdy nevidí `server/discover` (L91-98). Príručka uvádza dôvod: servery rmcp sa ukončujú
  pri každej požiadavke, ktorá príde pred `initialize`. Preto záznam komunikácie po sieti v TypeScripte
  nezobrazí testovacie volanie pri prechode na záložný režim tak, ako ho zobrazuje trasovanie Pythonu v tejto úlohe
  . Zaznamenajte samostatný proces alebo skontrolujte `getProtocolEra()`.

Príručka tiež uvádza, komu sa neodporúča predvolene používať `'auto'`: nástroje CLI spúšťané pri každom vyvolaní
a nástroje na ladenie, pretože testovacie volanie mení zaznamenané prepisy komunikácie (L118-123).

## Krok 4: Obsluhujte obe éry protokolu na serveri

Server postavený na `McpServer` sa nemení. Mení sa jeho vstupný bod.

**Stdio.** Nahraďte `await server.connect(new StdioServerTransport())` pomocou
`serveStdio(() => buildServer())` z `@modelcontextprotocol/server/stdio`
(L197-213). Odovzdajte `{ legacy: 'reject' }` na odmietnutie spojení používajúcich verziu z roku 2025. Možnosť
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
(L138-155; `createMcpHandler.ts` L682). Predvolene `legacy: 'stateless'`
obsluhuje požiadavky z éry 2025 bez relácií a `'reject'` ich odmieta
(`createMcpHandler.ts` L168). V Node ho zabaľte raz pomocou `toNodeHandler(handler)`
z `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ak máte server HTTP v1, ktorý používa relácie, presmerujte naň komunikáciu z roku 2025 pomocou
`isLegacyRequest(request)` pred obslužným prvkom `{ legacy: 'reject' }` obsluhy
(L157-174).

Vlastný príklad SDK
[pre obe éry protokolu](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ukazuje oboje: `serveStdio(buildServer)` (`server.ts` L47) a
`createMcpHandler(buildServer)` (`server.ts` L50), pričom klient sa pripája
raz pomocou `mode: 'legacy'` a raz pomocou `mode: 'auto'` (`client.ts` L24-43).

## Krok 5: Spustite zdieľaný prepis komunikácie

Riešenie TypeScriptu pre lekciu [o bezstavovom jadre](../../17-stateless-core/solution/typescript/README.md)
už používa `serveStdio(..., { legacy: 'reject' })` a
`createMcpHandler(..., { legacy: 'reject' })` s balíkmi pripnutými k verzii 2.4.0
a s adaptérom Node vo verzii 2.1.2. Použite Node.js 26.14.0 a Python 3.13.17. Z adresára
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Očakávajte, že `Ran 1 test` a `OK`. `npm test` spustia tento prepis komunikácie po vykonaní vlastného kroku lekcie
jej `test_protocol.py`a že vzorové úlohy CI spustia `npm test`test
prehráva zdieľaný
[prepis komunikácie po sieti](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), ten istý
ktorý prehrávajú všetky ostatné jazyky.

### Známy problém: stdio v SDK 2.4.0 kontroluje verziu iba pri otváraní spojenia

Špecifikácia uvádza, že ak server nepodporuje požadovanú verziu, musí
**MUST** odpovedať pomocou `UnsupportedProtocolVersionError`, a že „server
každú požiadavku prijíma alebo odmieta nezávisle“
([Vyjednávanie verzie protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

V SDK 2.4.0 `serveStdio` klasifikuje iba úvodné správy. Po
prvej modernej požiadavke, ktorá nie je `server/discover`, spojenie sa pripne k danej verzii
a následné požiadavky sa bez kontroly verzie odošlú priamo serveru. Tento problém zachytil
prepis komunikácie `unsupported-version` v kroku: po `tools/list` na
`2026-07-28`sa `tools/list` vydávajúca za `1900-01-01` vrátila výsledok namiesto
. `-32022`. Obslužný prvok HTTP to neovplyvní, pretože kontroluje každú požiadavku.

Server lekcie tento problém obchádza pomocou malej `VersionCheckedStdio`
prenosovej vrstvy, ktorú odovzdáva cez `serveStdio`možnosť `transport` prenosová vrstva
odpovedá na každú požiadavku, ktorá uvádza nepodporovanú verziu, pomocou `-32022` a hodnotami
`supported` a `requested` , pričom všetko ostatné posúva ďalej. Odstráňte ju
po vydaní verzie SDK, ktorá bude kontrolovať každú požiadavku stdio. **NEOVERENÉ:** či
neskoršia verzia SDK tento problém opraví. V rámci tohto kurzu nebola nahlásená žiadna chyba upstreamu
.

## Krok 6: Spustite cvičenie so starým partnerom

Riešenie TypeScriptu pre [cvičenie so starým partnerom](../solution/typescript/README.md) spúšťa
`@modelcontextprotocol/client` verziu 2.4.0 oproti rovnakým zmrazeným partnerom v Pythone ako
riešenie v Pythone a zaznamenáva každú správu prenesenú po sieti. Použite Node.js
26.14.0 a Python 3.10 alebo novší. Z adresára
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Očakávajte, že `tests 30` a `pass 30`. Testy potvrdzujú tabuľku režimov v kroku 3:
`'auto'` zostáva v modernom režime pri spojení s partnerom používajúcim verziu 2026-07-28 a pri každej odpovedi na testovacie volanie pre staršiu verziu prejde na `initialize`
a `{ pin: '2026-07-28' }` odmietne s chybou
`EraNegotiationFailed` pred `initialize`. Zistili tiež tieto podrobnosti,
ktoré odrážky v kroku 3 výslovne nespomínajú:

- **Testovacie volanie v samostatnom procese sa vo vašom vlastnom zázname neobjaví.** Pri použití
  `StdioClientTransport`, záznam relácie neobsahuje `server/discover`, takže
  to nedokáže preukázať `2026-07-28` ani jednu z možností. Prázdna podtrieda
  `StdioClientTransport` vykonáva testovacie volanie v samotnom procese relácie, kde ho môžete
  zaznamenať.
- **Chyba 403 sa môže prejaviť ako `InsufficientScopeError`.** Samotná chyba 403 vyvolá
  `SdkHttpError(ClientHttpForbidden)`, ale chyba 403 s
  `error="insufficient_scope"` a bez poskytovateľa OAuth vyvolá
  `InsufficientScopeError`, čo nie je `SdkError`.
  `initialize`.
- **Pri použití stdio chyba oprávnení pri sonde skutočne určuje éru.** Ak
  sonda dostane `-32010`, `'auto'` považuje ju za zastaranú a odošle `initialize`.
  Použite režim pripnutia alebo sami odmietnite záložný postup, ako to robí riešenie
  `refusePermissionFallback()` robí. Táto ochrana je postupom tohto laboratória, nie
  pravidlom špecifikácie.
- **Validácia výstupu vyžaduje `listTools()` najprv.** `callTool()` odmieta
  štruktúrovaný obsah, ktorý porušuje pravidlá nástroja `outputSchema`, v oboch obdobiach, ale
  iba vtedy, keď predchádzajúci `listTools()` uložil schému do vyrovnávacej pamäte.

Vráťte sa na [prehľad lekcie](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->