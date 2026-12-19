# Migrační karta TypeScriptu

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tuto kartu použijte k převodu serveru a klienta MCP v TypeScriptu z v1
`@modelcontextprotocol/sdk` balíčku (a starší) na v2.4.0
modulární balíčky (2026-07-28). Každý název API zde byl ověřen oproti
[tagu v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
zdrojového kódu SDK.

> [!IMPORTANT]
> Krok 5 byl spuštěn s Node.js 26.14.0 a Pythonem 3.13.14 (2026-12-04).
> Ostatní úryvky nebyly spouštěny samostatně. Jejich názvy API a citované chování
> pocházejí z označeného zdrojového kódu a dokumentace odkazované v jednotlivých oddílech.

Oficiální jsou tyto dva průvodce:

- [Upgrade z v1.x na v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  přechod na nové balíčky.
- [Podpora revize z 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  přechod na nový protokol. Čísla řádků níže odkazují na tento soubor, není-li uvedeno jinak.

## Krok 1: Opusťte monolit v1

v1 dodávalo vše v `@modelcontextprotocol/sdk`. v2 to rozděluje:

| Balíček | Verze | Co z něj importujete |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio je v `./stdio` podcestě: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio je v `./stdio` podcestě: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstanty. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adaptér Node má vlastní číslování verzí. |

Codemod spusťte v kořeni balíčku, nikoli v `./src`, protože také přepisuje
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21–26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod zvládne většinu přejmenování. Změny, kterých si všimnete:

- **Importy Stdio se přesouvají do podcesty**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14–30). `@modelcontextprotocol/sdk/client/stdio.js` se změní na
  `@modelcontextprotocol/client/stdio`.
- **Variadická varianta `server.tool()` je odebrána**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3–17). Použijte `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` je nyní `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5–9, L33–35). Místní selhání jsou `SdkError`, a selhání HTTP jsou
  `SdkHttpError` s typovaným `.status`.

## Krok 2: Samotný upgrade stále komunikuje protokolem 2025-11-25

Přechod na nové balíčky nemění komunikaci. Průvodce upgradem to potvrzuje v kroku 7
(`SKILL.md` L38–44): server, který stále volá
`server.connect(new StdioServerTransport())` obsluhuje pouze klienty z éry 2025 a
„klient připnutý k verzi 2026-07-28 se k němu nemůže připojit“. Na straně klienta platí, že
„Ve výchozím nastavení `Client.connect()` provádí stejné podání ruky z roku 2025 `initialize` handshake
jako v1.x, bajt po bajtu“ (L43–44).

Vlastnoručně sestavený klient s výchozím nastavením je tedy stále zastaralým klientem:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Krok 3: Výslovné zapnutí na klientovi

Přidejte `versionNegotiation` do možností klienta (L47–58;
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
a `getNegotiatedProtocolVersion()` jsou na `client.ts` L1397 a L1386.

| `mode` | Chování při komunikaci s protějškem podporujícím pouze rok 2025 |
| --- | --- |
| chybí nebo je `'legacy'` (výchozí) | Bez sondy. `initialize`, stejně jako ve v1. |
| `'auto'` | Odešle sondu `server/discover`, poté přejde zpět na `initialize`. `getProtocolEra()` vrátí `'legacy'`. |
| `{ pin: '2026-07-28' }` | Bez náhradního postupu. `connect()` odmítne s `SdkError(EraNegotiationFailed)` (L57–58; „v režimu připnutí žádný náhradní postup“ na `versionNegotiation.ts` L528–530). |

Řádek pro připnutí představuje pravidlo této laboratorní úlohy „tiché snížení verze selže“, které je zabudováno do SDK.

### Co `'auto'` považuje za důkaz verze

Zásady sondování popsané v průvodci (L68–89) odpovídají pravidlům specifikace pro
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
a
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
zpětnou kompatibilitu a jsou přísnější než Python SDK 2.3.0, pokud jde o ověřování:

- **Ověřování nikdy neurčuje verzi.** „Požadavek HTTP `401` nebo `403` odmítnutí sondy není
  nikdy důkazem verze.“ `connect()` odmítne s `SdkHttpError` jehož kód je
  `ClientHttpAuthentication` nebo `ClientHttpForbidden`a nepřejde na náhradní postup
  (L75–82). Ve zdrojovém kódu je sonda klasifikuje jako `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ani odpověď 5xx není důkazem verze.** Odmítne s
  `SdkHttpError(EraNegotiationFailed)` (L82–83).
- **Časové limity závisí na přenosové vrstvě.** U stdio znamená, že odpověď nepřijde včas, `timeoutMs`
  že jde o starší verzi, takže klient přejde na náhradní postup. U HTTP požadavek odmítne s
  `SdkError(RequestTimeout)` (L83–87). `timeoutMs` je na
  `versionNegotiation.ts` L53.
- **Sonda stdio běží v podřízeném procesu.** V režimu `StdioClientTransport`SDK
  sonduje z druhého, krátkodobého procesu. Vlastní proces vaší relace
  nikdy nevidí `server/discover` (L91–98). Průvodce uvádí důvod: servery rmcp se ukončí
  při každém požadavku, který dorazí před `initialize`. Záznam komunikace TypeScriptu
  při přechodu na náhradní postup proto sondu nezachytí tak, jako ji zachycuje trasování v Pythonu v této laboratorní úloze
  . Zaznamenejte podřízený proces nebo ověřte `getProtocolEra()`.

Průvodce také uvádí, kdo by neměl používat výchozí hodnotu `'auto'`: CLI spouštěné při každém volání
a ladicí nástroje, protože sonda mění zaznamenané přepisy komunikace (L118–123).

## Krok 4: Zajistěte na serveru podporu obou verzí

Server postavený na `McpServer` se nemění. Mění se jeho vstupní bod.

**Stdio.** Nahraďte `await server.connect(new StdioServerTransport())` za
`serveStdio(() => buildServer())` z `@modelcontextprotocol/server/stdio`
(L197–213). Předejte `{ legacy: 'reject' }` pro odmítání spojení zahajovaných klienty z éry 2025. Možnost
je deklarována jako `legacy?: 'serve' | 'reject'` na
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

**HTTP.** Použijte `createMcpHandler(factory)` z `@modelcontextprotocol/server`
(L138–155; `createMcpHandler.ts` L682). Ve výchozím nastavení `legacy: 'stateless'`
obsluhuje požadavky z éry 2025 bez relací a `'reject'` odmítá je
(`createMcpHandler.ts` L168). V Node jej jednou obalte pomocí `toNodeHandler(handler)`
z `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Pokud máte server HTTP v1 se stavovými relacemi, směrujte provoz z roku 2025 na něj pomocí
`isLegacyRequest(request)` před `{ legacy: 'reject' }` obslužnou rutinou
(L157–174).

Vlastní
[příklad SDK pro obě verze](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ukazuje obě možnosti: `serveStdio(buildServer)` (`server.ts` L47) a
`createMcpHandler(buildServer)` (`server.ts` L50), přičemž klient se připojí
jednou pomocí `mode: 'legacy'` a podruhé pomocí `mode: 'auto'` (`client.ts` L24–43).

## Krok 5: Spusťte sdílený přepis komunikace

Řešení v TypeScriptu pro [lekci o bezestavovém jádru](../../17-stateless-core/solution/typescript/README.md)
již používá `serveStdio(..., { legacy: 'reject' })` a
`createMcpHandler(..., { legacy: 'reject' })` s balíčky připnutými k verzi 2.4.0
a s adaptérem Node ve verzi 2.1.2. Použijte Node.js 26.14.0 a Python 3.13.17. Spusťte z
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Očekávejte, že `Ran 1 test` a `OK`. `npm test` spustí tento přepis po
vlastním `test_protocol.py`lekce a také ho spouštějí ukázkové běhy CI `npm test`. Test
znovu přehrává sdílený
[přepis komunikace](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), tedy tentýž přepis, který
znovu přehrávají všechny ostatní jazyky.

### Známý problém: stdio v SDK 2.4.0 kontroluje verzi pouze při navazování spojení

Specifikace říká, že pokud server nepodporuje požadovanou verzi, musí
**MUST** odpovědět hodnotou `UnsupportedProtocolVersionError`a že „server
každý požadavek samostatně přijme, nebo odmítne“
([Vyjednávání verze protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

V SDK 2.4.0 `serveStdio` klasifikuje pouze úvodní zprávy. Po
prvním moderním požadavku, který není `server/discover`, se spojení připne k verzi
a další požadavky se předávají přímo serveru bez kontroly verze. Tento
krok v přepisu `unsupported-version` to odhalil: po `tools/list` na
`2026-07-28`, server `tools/list` tvrdící `1900-01-01` vrátil výsledek místo
hodnoty `-32022`. Obslužná rutina HTTP tím ovlivněna není, protože kontroluje každý požadavek.

Server v lekci tento problém obchází pomocí malé `VersionCheckedStdio`
přenosové vrstvy předané prostřednictvím `serveStdio`možnosti `transport` . Tato přenosová vrstva
odpovídá na každý požadavek, který uvádí nepodporovanou verzi, hodnotou `-32022` a hodnotami
`supported` a `requested` a vše ostatní předává dál. Odstraňte
ji, až některá verze SDK začne kontrolovat každý požadavek stdio. **NEOVĚŘENO:** zda
pozdější verze SDK tento problém opraví. V rámci tohoto kurzu nebyl nahlášen žádný problém proti upstreamu
.

## Krok 6: Spusťte cvičení se starším protějškem

Řešení pro starší protějšek v [TypeScriptu](../solution/typescript/README.md) spouští
`@modelcontextprotocol/client` verzi 2.4.0 proti stejným zmrazeným protějškům v Pythonu jako
řešení v Pythonu a zaznamenává každou zprávu na síti. Použijte Node.js
26.14.0 a Python 3.10 nebo novější. Spusťte z
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Očekávejte, že `tests 30` a `pass 30`. Testy potvrzují tabulku režimů z kroku 3:
`'auto'` zůstává v moderním režimu při komunikaci s protějškem z 2026-07-28, přejde na `initialize`
při každé odpovědi sondy indikující starší verzi a `{ pin: '2026-07-28' }` odmítne s
`EraNegotiationFailed` dříve, než `initialize`. Byly také pozorovány tyto podrobnosti,
které odrážky v kroku 3 nezmiňují:

- **Sonda v podřízeném procesu skryje verzi před vlastním trasováním.** Při použití
  `StdioClientTransport`trasování relace neobsahuje `server/discover`, takže
  nemůže prokázat `2026-07-28` ani jednu z možností. Prázdná podtřída
  `StdioClientTransport` sonduje v procesu samotné relace, takže ji můžete
  zaznamenat.
- **Odpověď 403 může uniknout jako `InsufficientScopeError`.** Samotná odpověď 403 vrátí
  `SdkHttpError(ClientHttpForbidden)`, ale odpověď 403 s
  `error="insufficient_scope"` a bez poskytovatele OAuth vrátí
  `InsufficientScopeError`, což není `SdkError`. Ani jedna neodesílá
  `initialize`.
- **V režimu stdio chyba oprávnění při sondě skutečně určuje éru.** Pokud
  sonda obdrží `-32010`, `'auto'` považuje ji za starší variantu a odešle `initialize`.
  Použijte režim pinování nebo sami odmítněte záložní variantu, jak to řešení
  `refusePermissionFallback()` dělá. Tato ochrana je postupem této laboratorní úlohy, nikoli
  pravidlem specifikace.
- **Validace výstupu vyžaduje `listTools()` nejprve.** `callTool()` odmítá
  strukturovaný obsah, který porušuje kontrakt nástroje `outputSchema`, a to v obou érách, ale
  pouze pokud dřívější volání `listTools()` uložilo schéma do mezipaměti.

Vraťte se na [přehled lekce](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->