# Fișă de migrare TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un server și un client MCP TypeScript de la
`@modelcontextprotocol/sdk` pachetul (și versiunile anterioare) la
pachetele modulare (2026-07-28). Fiecare nume de API de aici a fost verificat în
[eticheta v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
din sursa SDK-ului.

> [!IMPORTANT]
> Pasul 5 a fost rulat cu Node.js 26.14.0 și Python 3.13.14 (2026-12-04). Celelalte
> fragmente nu au fost rulate separat. Numele API-urilor și comportamentul citat
> provin din sursa etichetată și din documentele legate în fiecare secțiune.

Cele două ghiduri oficiale sunt:

- [Migrarea de la v1.x la v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  mutarea pachetelor.
- [Compatibilitate cu revizia 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  mutarea protocolului. Numerele de linie de mai jos se referă la acest fișier, dacă nu se specifică altceva.

## Pasul 1: Renunțați la monolitul v1

v1 includea totul în `@modelcontextprotocol/sdk`. v2 îl împarte:

| Pachet | Versiune | Ce importați din el |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio se află în subcalea `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio se află în subcalea `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constante. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adaptorul Node are propria secvență de versiuni. |

Rulați codemodul în rădăcina pachetului, nu în `./src`, deoarece rescrie și
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemodul gestionează majoritatea redenumirilor. Cele pe care le veți observa:

- **Importurile Stdio se mută într-o subcale**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` devine
  `@modelcontextprotocol/client/stdio`.
- **Forma variadică `server.tool()` este eliminată**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Folosiți `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` acum este `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Erorile locale sunt `SdkError`, iar erorile HTTP sunt
  `SdkHttpError` cu un `.status`.

## Pasul 2: Doar actualizarea încă folosește versiunea 2025-11-25

Mutarea pachetelor nu schimbă protocolul. Ghidul de actualizare precizează acest lucru la pasul 7
(`SKILL.md` L38-44): un server care încă apelează
`server.connect(new StdioServerTransport())` servește numai clienți din era 2025, iar
„un client fixat la 2026-07-28 nu se poate conecta la el”. În partea clientului,
„În mod implicit, `Client.connect()` efectuează aceeași negociere `initialize` de versiune
ca v1.x, octet cu octet” (L43-44).

Așadar, un client implicit construit manual este în continuare un client vechi:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Pasul 3: Activați opțiunea pe client

Adăugați `versionNegotiation` la opțiunile clientului (L47-58;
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

`VersionNegotiationMode` este la `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
iar `getNegotiatedProtocolVersion()` se află la `client.ts` L1397 și L1386.

| `mode` | Ce se întâmplă cu un partener care acceptă numai versiunea 2025 |
| --- | --- |
| absent sau `'legacy'` (implicit) | Fără sondare. `initialize`, ca în v1. |
| `'auto'` | Sondează `server/discover`, apoi revine la `initialize`. `getProtocolEra()` returnează `'legacy'`. |
| `{ pin: '2026-07-28' }` | Fără revenire. `connect()` respinge cu `SdkError(EraNegotiationFailed)` (L57-58; „fără revenire în modul de fixare” la `versionNegotiation.ts` L528-530). |

Rândul cu fixarea este regula acestui laborator privind „eșecul retrogradării silențioase”, încorporată în SDK.

### Ce `'auto'` consideră dovezi ale epocii

Politica de sondare din ghid (L68-89) corespunde regulilor din specificație pentru
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
și
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
privind compatibilitatea inversă și este mai strictă decât SDK-ul Python 2.3.0 în privința autentificării:

- **Autentificarea nu determină niciodată epoca.** „O solicitare HTTP `401` sau `403` respingerea sondei nu constituie
  niciodată dovezi ale epocii.” `connect()` respinge cu un `SdkHttpError` al cărui cod este
  `ClientHttpAuthentication` sau `ClientHttpForbidden`, fără să revină la versiunea anterioară
  (L75-82). În sursă, sonda o clasifică drept `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Nici un răspuns 5xx nu constituie dovezi ale epocii.** Respinge cu
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Expirările depind de transport.** Pentru stdio, lipsa unui răspuns în `timeoutMs`
  înseamnă versiune veche, așa că clientul revine la versiunea anterioară. Pentru HTTP, respinge cu
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` se află la
  `versionNegotiation.ts` L53.
- **Sonda stdio rulează într-un proces secundar.** În cazul `StdioClientTransport`, SDK-ul
  sondează dintr-un al doilea proces cu durată scurtă. Procesul propriu al sesiunii
  nu vede niciodată `server/discover` (L91-98). Motivul indicat în ghid: serverele rmcp se opresc
  la orice solicitare primită înainte de `initialize`. Prin urmare, o înregistrare TypeScript a protocolului
  nu va afișa sonda așa cum o face trasarea Python din acest laborator, dacă are loc o revenire la versiunea anterioară
  . Înregistrați procesul secundar sau verificați `getProtocolEra()`.

Ghidul mai precizează cine nu ar trebui să folosească implicit `'auto'`: instrumentele CLI care pornesc un proces pentru fiecare invocare
și instrumentele de depanare, deoarece sonda modifică transcrierile înregistrate (L118-123).

## Pasul 4: Deserviți ambele epoci pe server

Un server construit pe `McpServer` nu se schimbă. Punctul său de intrare se schimbă.

**Stdio.** Înlocuiți `await server.connect(new StdioServerTransport())` cu
`serveStdio(() => buildServer())` din `@modelcontextprotocol/server/stdio`
(L197-213). Transmiteți `{ legacy: 'reject' }` pentru a refuza deschiderile din era 2025. Opțiunea
este declarată ca `legacy?: 'serve' | 'reject'` la
`packages/server/src/server/serveStdio.ts` L98, iar `serveStdio` se află la L375.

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

**HTTP.** Folosiți `createMcpHandler(factory)` din `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). În configurația implicită, `legacy: 'stateless'`
deservește solicitările din era 2025 fără sesiuni și `'reject'` le refuză
(`createMcpHandler.ts` L168). În Node, înfășurați-l o singură dată cu `toNodeHandler(handler)`
din `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Dacă aveți un server HTTP v1 cu sesiuni, direcționați traficul din 2025 către el cu
`isLegacyRequest(request)` în fața unui `{ legacy: 'reject' }` gestionar
(L157-174).

Propriul exemplu al SDK-ului pentru
[ambele epoci](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
le arată pe amândouă: `serveStdio(buildServer)` (`server.ts` L47) și
`createMcpHandler(buildServer)` (`server.ts` L50), cu un client care se conectează
o dată cu `mode: 'legacy'` și o dată cu `mode: 'auto'` (`client.ts` L24-43).

## Pasul 5: Rulați transcrierea comună

Soluția TypeScript pentru lecția [despre nucleul fără stare](../../17-stateless-core/solution/typescript/README.md)
folosește deja `serveStdio(..., { legacy: 'reject' })` și
`createMcpHandler(..., { legacy: 'reject' })` cu pachetele fixate la versiunea 2.4.0
și adaptorul Node la versiunea 2.1.2. Folosiți Node.js 26.14.0 și Python 3.13.17. Din
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Așteptați-vă ca `Ran 1 test` și `OK`. `npm test` să ruleze această transcriere după propriul
pas al lecției `test_protocol.py`, iar execuțiile CI eșantionate `npm test`. Testul
reia transcrierea comună a
[protocolului](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), aceeași pe care o reia
fiecare alt limbaj.

### Problemă cunoscută: verificările stdio din SDK 2.4.0 verifică versiunea doar la deschidere

Specificația spune că, dacă un server nu implementează versiunea solicitată, acesta
**TREBUIE** să răspundă cu `UnsupportedProtocolVersionError`, iar „serverul
acceptă sau respinge fiecare solicitare în mod independent”
([Negocierea versiunii protocolului](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

În SDK 2.4.0, `serveStdio` clasifică doar mesajele de deschidere. După prima
solicitare modernă care nu este `server/discover`, conexiunea este fixată
și solicitările ulterioare ajung direct la server, fără verificarea versiunii. Pasul
din transcriere `unsupported-version` a surprins problema: după `tools/list` la
`2026-07-28`, un `tools/list` care pretindea `1900-01-01` a returnat un rezultat în loc de
. Gestionarul HTTP nu este afectat, deoarece verifică fiecare solicitare. `-32022`Lecția rezolvă problema pe server cu un mic

de transport, transmis prin `VersionCheckedStdio`
opțiunea `serveStdio`a lui `transport` . Transportul
răspunde oricărei solicitări care pretinde o versiune neacceptată cu `-32022` și valorile
`supported` și `requested` , iar pe toate celelalte le transmite mai departe. Eliminați-l
după ce o versiune SDK verifică fiecare solicitare stdio. **NEVERIFICAT:** dacă o
versiune ulterioară a SDK-ului rezolvă problema. Nu a fost înregistrată nicio problemă în amonte pornind de la acest
curs.

## Pasul 6: Rulați exercițiul cu partenerul vechi

Soluția [TypeScript pentru partenerul vechi](../solution/typescript/README.md) rulează
`@modelcontextprotocol/client` versiunea 2.4.0 cu aceiași parteneri Python înghețați ca
soluția Python și înregistrează fiecare mesaj transmis. Folosiți Node.js
26.14.0 și Python 3.10 sau o versiune ulterioară. Din
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Așteptați-vă ca `tests 30` și `pass 30`. Testele confirmă tabelul modurilor din Pasul 3:
`'auto'` rămâne în modul modern cu un partener 2026-07-28, revine la `initialize`
pentru fiecare răspuns vechi la sondare și `{ pin: '2026-07-28' }` respinge cu
`EraNegotiationFailed` înainte de `initialize`. De asemenea, au fost observate următoarele detalii,
care nu sunt explicate în punctele din Pasul 3:

- **Sonda secundară ascunde epoca din propria trasare.** Cu
  `StdioClientTransport`, trasarea sesiunii nu conține `server/discover`, deci
  nu poate demonstra `2026-07-28` niciuna dintre variante. O subclasă goală a lui
  `StdioClientTransport` sondează în propriul proces al sesiunii, unde o puteți
  înregistra.
- **Un 403 poate apărea ca `InsufficientScopeError`.** Un 403 simplu produce
  `SdkHttpError(ClientHttpForbidden)`, dar un 403 cu
  `error="insufficient_scope"` și fără un furnizor OAuth produce
  `InsufficientScopeError`, ceea ce nu este o eroare `SdkError`. Niciunul nu trimite
  `initialize`.
- **În stdio, o eroare de permisiune la sondă selectează într-adevăr o epocă.** Dacă sonda
  primește `-32010`, `'auto'` o tratează ca pe una veche și trimite `initialize`.
  Folosește modul pin sau refuză tu însuți fallback-ul, la fel ca soluția
  `refusePermissionFallback()` face. Această protecție este o practică a acestui laborator, nu
  o regulă din specificație.
- **Validarea ieșirii necesită `listTools()` mai întâi.** `callTool()` respinge
  conținutul structurat care încalcă schema instrumentului `outputSchema`, în ambele epoci, dar
  numai când o solicitare anterioară `listTools()` a stocat schema în cache.

Revino la prezentarea generală a [lecției](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->