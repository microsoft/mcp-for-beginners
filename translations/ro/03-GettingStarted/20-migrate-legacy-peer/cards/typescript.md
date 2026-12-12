# Fișă de migrare TypeScript

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un server și un client MCP TypeScript de la
`@modelcontextprotocol/sdk` pachetul (și versiunile anterioare, din 2025-11-25) la
pachetele modulare (2026-07-28). Fiecare nume de API de aici a fost verificat în
[eticheta v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
din codul sursă al SDK-ului.

> [!IMPORTANT]
> Pasul 5 a fost rulat cu Node.js 26.14.0 și Python 3.13.14 (2026-12-04). Cele
> celelalte fragmente de cod nu au fost rulate separat. Numele API-urilor și comportamentul citat
> provin din codul sursă etichetat și din documentele asociate în fiecare secțiune.

Cele două ghiduri oficiale sunt:

- [Actualizarea de la v1.x la v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  mutarea pachetelor.
- [Compatibilitatea cu revizia 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  mutarea protocolului. Numerele de linie de mai jos se referă la acest fișier, dacă nu se specifică altceva.

## Pasul 1: Părăsiți monolitul v1

v1 includea totul în `@modelcontextprotocol/sdk`. v2 îl împarte:

| Pachet | Versiune | Ce importați din el |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio se află în subcalea `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio se află în subcalea `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constante. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adaptorul Node are propria secvență de versiuni. |

Rulați codemodul la rădăcina pachetului, nu în `./src`, deoarece rescrie și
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
- **Forma variadică a `server.tool()` este eliminată**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Folosiți `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` este acum `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Erorile locale sunt `SdkError`, iar erorile HTTP sunt
  `SdkHttpError` cu un tipizat `.status`.

## Pasul 2: Doar actualizarea nu schimbă protocolul din 2025-11-25

Mutarea pachetelor nu schimbă protocolul transmis. Ghidul de actualizare precizează acest lucru la pasul 7
(`SKILL.md` L38-44): un server care încă apelează
`server.connect(new StdioServerTransport())` servește doar clienți din era 2025, iar
„un client fixat la 2026-07-28 nu se poate conecta la acesta”. Pe partea clientului,
„În mod implicit, `Client.connect()` efectuează același `initialize` handshake
ca v1.x, octet cu octet” (L43-44).

Așadar, un client implicit construit manual este tot un client vechi:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Pasul 3: Activați explicit funcționalitatea pe client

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

`VersionNegotiationMode` este `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
iar `getNegotiatedProtocolVersion()` sunt la `client.ts` L1397 și L1386.

| `mode` | Ce se întâmplă cu un peer care acceptă doar versiunea din 2025 |
| --- | --- |
| absent sau `'legacy'` (implicit) | Nu sondează. `initialize`, ca în v1. |
| `'auto'` | Sondează `server/discover`, apoi revine la `initialize`. `getProtocolEra()` returnează `'legacy'`. |
| `{ pin: '2026-07-28' }` | Fără revenire la versiunea veche. `connect()` respinge cu `SdkError(EraNegotiationFailed)` (L57-58; „fără revenire la versiunea veche în modul pin” la `versionNegotiation.ts` L528-530). |

Rândul pentru modul pin exprimă regula acestui laborator: „retrogradarea eșuează în mod silențios”, implementată în SDK.

### Ce `'auto'` consideră drept dovadă a epocii

Politica de sondare din ghid (L68-89) coincide cu regulile specificației pentru
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
și
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
privind compatibilitatea inversă și este mai strictă decât SDK-ul Python 2.3.0 în privința autentificării:

- **Autentificarea nu determină niciodată epoca.** „Un răspuns HTTP `401` sau `403` care respinge sonda
  nu constituie niciodată o dovadă a epocii”. `connect()` respinge cu un `SdkHttpError` al cărui cod este
  `ClientHttpAuthentication` sau `ClientHttpForbidden`și nu revine la versiunea veche
  (L75-82). În codul sursă, sonda îl clasifică drept `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Nici un răspuns 5xx nu este o dovadă a epocii.** Respinge cu
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Expirările de timp depind de transport.** În stdio, lipsa unui răspuns în `timeoutMs`
  înseamnă că peerul este vechi, așa că clientul revine la versiunea veche. În HTTP, respinge cu
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` se află la
  `versionNegotiation.ts` L53.
- **Sonda stdio rulează într-un proces-soră.** În `StdioClientTransport`, SDK-ul
  sondează dintr-un al doilea proces cu durată scurtă. Procesul propriu al sesiunii
  nu vede niciodată `server/discover` (L91-98). Motivul indicat în ghid: serverele rmcp se închid
  la orice solicitare care ajunge înainte de `initialize`. Prin urmare, o înregistrare TypeScript a traficului în cazul revenirii la versiunea veche
  nu va arăta sonda așa cum o arată urma Python din acest laborator
  . Înregistrați procesul-soră sau verificați `getProtocolEra()`.

Ghidul mai precizează și cine nu ar trebui să folosească implicit `'auto'`: CLI-uri care pornesc câte un proces pentru fiecare invocare
și instrumente de depanare, deoarece sonda modifică transcrierile înregistrate (L118-123).

## Pasul 4: Deserviți ambele epoci pe server

Un server construit pe `McpServer` nu se schimbă. Punctul său de intrare, da.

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
(L138-155; `createMcpHandler.ts` L682). În mod implicit, `legacy: 'stateless'`
servește solicitările din era 2025 fără sesiuni, iar `'reject'` le refuză
(`createMcpHandler.ts` L168). În Node, încapsulați-l o singură dată cu `toNodeHandler(handler)`
din `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Dacă aveți un server HTTP v1 cu sesiuni, direcționați traficul din 2025 către acesta folosind
`isLegacyRequest(request)` în fața unui `{ legacy: 'reject' }` handler
(L157-174).

Propriul
[exemplu cu două epoci al SDK-ului](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
le arată pe ambele: `serveStdio(buildServer)` (`server.ts` L47) și
`createMcpHandler(buildServer)` (`server.ts` L50), cu un client care se conectează
o dată folosind `mode: 'legacy'` și o dată folosind `mode: 'auto'` (`client.ts` L24-43).

## Pasul 5: Rulați transcrierea comună

Soluția TypeScript a [lecției de bază fără stare](../../17-stateless-core/solution/typescript/README.md)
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
test al lecției `test_protocol.py`, iar eșantionul CI să ruleze `npm test`. Testul
redă transcrierea comună
[a traficului](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), aceeași pe care o redă
orice alt limbaj.

### Problemă cunoscută: stdio din SDK 2.4.0 verifică versiunea numai la deschidere

Specificația spune că, dacă un server nu implementează versiunea solicitată, acesta
**TREBUIE** să răspundă cu `UnsupportedProtocolVersionError`, și că „serverul
acceptă sau respinge fiecare solicitare în mod independent”
([Negocierea versiunii protocolului](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

În SDK 2.4.0, `serveStdio` clasifică numai mesajele de deschidere. După
prima solicitare modernă care nu este `server/discover`, conexiunea rămâne fixată
iar solicitările ulterioare sunt trimise direct serverului, fără verificarea versiunii. Pasul din
transcriere `unsupported-version` a detectat acest lucru: după `tools/list` la
`2026-07-28`, un `tools/list` care pretindea că folosește `1900-01-01` a returnat un rezultat în loc
de `-32022`. Handlerul HTTP nu este afectat, deoarece verifică fiecare solicitare.

Serverul lecției ocolește problema cu un mic `VersionCheckedStdio`
transport, transmis prin `serveStdio`opțiunea `transport` a acestuia. Transportul
răspunde la orice solicitare care pretinde că folosește o versiune nesuportată cu `-32022` și valorile
`supported` și `requested` , iar restul îl transmite mai departe. Eliminați-l
după ce o versiune a SDK-ului verifică fiecare solicitare stdio. **NEVERIFICAT:** dacă o
versiune ulterioară a SDK-ului remediază această problemă. Nu a fost raportată nicio problemă în amonte în cadrul acestui
curs.

## Pasul 6: Rulați exercițiul cu peerul vechi

Soluția [TypeScript pentru peerul vechi](../solution/typescript/README.md) rulează
`@modelcontextprotocol/client` versiunea 2.4.0 împotriva acelorași peers Python înghețați ca
soluția Python și înregistrează fiecare mesaj transmis pe fir. Folosiți Node.js
26.14.0 și Python 3.10 sau o versiune ulterioară. Din
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Așteptați-vă ca `tests 30` și `pass 30`. Testele confirmă tabelul modurilor din Pasul 3:
`'auto'` rămâne în modul modern cu un peer 2026-07-28, revine la `initialize`
pentru fiecare răspuns de sondare vechi și `{ pin: '2026-07-28' }` respinge cu
`EraNegotiationFailed` înainte de `initialize`. De asemenea, au observat aceste detalii,
pe care punctele din Pasul 3 nu le explică:

- **Sonda procesului-soră ascunde epoca din propria urmă.** Cu
  `StdioClientTransport`, urma sesiunii nu conține `server/discover`, așa că
  nu poate demonstra `2026-07-28` nici una dintre ele. O subclasă goală a
  `StdioClientTransport` sondează în procesul propriu al sesiunii, unde o puteți
  înregistra.
- **Un răspuns 403 poate apărea ca `InsufficientScopeError`.** Un răspuns 403 simplu produce
  `SdkHttpError(ClientHttpForbidden)`, dar un răspuns 403 cu
  `error="insufficient_scope"` și fără un furnizor OAuth produce
  `InsufficientScopeError`, ceea ce nu este un `SdkError`. Niciunul nu trimite
  `initialize`.
- **Pe stdio, o eroare de permisiune la sondă chiar selectează o eră.** Dacă
  sonda primește `-32010`, `'auto'` o tratează ca pe o versiune veche și trimite `initialize`.
  Folosește modul pin sau refuză tu însuți fallbackul, așa cum
  `refusePermissionFallback()` procedează. Această protecție este practica acestui laborator, nu
  o regulă din specificație.
- **Validarea ieșirii necesită `listTools()` mai întâi.** `callTool()` respinge
  conținutul structurat care încalcă contractul instrumentului `outputSchema`, în ambele ere, dar
  doar atunci când un pas anterior `listTools()` a memorat schema în cache.

Reveniți la [prezentarea generală a lecției](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->