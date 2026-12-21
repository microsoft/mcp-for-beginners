# TypeScript migravimo kortelė

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite šią kortelę, kad perkeltumėte TypeScript MCP serverį ir klientą iš v1
`@modelcontextprotocol/sdk` paketo (2025-11-25 ir ankstesnių versijų) į v2.4.0
modulinius paketus (2026-07-28). Visi čia nurodyti API pavadinimai patikrinti pagal SDK šaltinio kodą, esantį
[v2.4.0 žymoje](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
.

> [!IMPORTANT]
> 5 žingsnis buvo vykdytas naudojant Node.js 26.14.0 ir Python 3.13.14 (2026-12-04). Kiti
> fragmentai nebuvo vykdomi atskirai. Jų API pavadinimai ir cituojama elgsena
> pateikti kiekviename skyriuje nurodytoje pažymėtoje šaltinio kodo versijoje ir dokumentacijoje.

Yra du oficialūs vadovai:

- [Naujinimas iš v1.x į v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  paketo perkėlimas.
- [2026-07-28 redakcijos palaikymas](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  protokolo perkėlimas. Toliau nurodyti eilučių numeriai žymi šį failą, jei nenurodyta kitaip.

## 1 žingsnis: atsisakykite v1 monolito

v1 buvo pateikiama viskas viename `@modelcontextprotocol/sdk`. v2 viską suskaido:

| Paketas | Versija | Ką iš jo importuojate |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio yra `./stdio` papildomame kelyje: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio yra `./stdio` papildomame kelyje: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstantos. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node adapterio versijų seka yra atskira. |

Vykdykite kodemodą paketo šakniniame kataloge, o ne `./src`, nes jis taip pat perrašo
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21–26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Kodemodas atlieka daugumą pervadinimų. Šie labiausiai kris į akis:

- **Stdio importai perkeliami į papildomą kelią**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14–30). `@modelcontextprotocol/sdk/client/stdio.js` tampa
  `@modelcontextprotocol/client/stdio`.
- **Variadinis `server.tool()` pašalinamas**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3–17). Naudokite `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` dabar yra `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5–9, L33–35). Vietinės klaidos yra `SdkError`, o HTTP klaidos –
  `SdkHttpError` su tipizuotu `.status`.

## 2 žingsnis: vien atnaujinus vis dar naudojamas 2025-11-25 protokolas

Perkėlus paketus, ryšio protokolas nepasikeičia. 7-ajame žingsnyje apie tai rašoma naujinimo vadove
(`SKILL.md` L38–44): serveris, kuris vis dar iškviečia
`server.connect(new StdioServerTransport())` aptarnauja tik 2025 m. klientus, o
„klientas, užfiksuotas 2026-07-28 versijoje, negali prie jo prisijungti“. Kliento pusėje
„Pagal numatytuosius nustatymus `Client.connect()` atlieka tą patį 2025 m. `initialize` rankos paspaudimą
kaip v1.x, baitas į baitą“ (L43–44).

Taigi rankiniu būdu sukurtas numatytasis klientas vis dar yra senasis klientas:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 3 žingsnis: įjunkite kliento palaikymą

Pridėkite `versionNegotiation` prie kliento parinkčių (L47–58;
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

`VersionNegotiationMode` yra `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
o `getNegotiatedProtocolVersion()` yra ties `client.ts` L1397 ir L1386.

| `mode` | Kas nutinka bendraujant su tik 2025 m. protokolą palaikančiu lygiaverčiu mazgu |
| --- | --- |
| nėra arba `'legacy'` (numatytoji reikšmė) | Zondavimo nėra. `initialize`, kaip ir v1. |
| `'auto'` | Zonduoja `server/discover`, tada grįžta prie `initialize`. `getProtocolEra()` grąžina `'legacy'`. |
| `{ pin: '2026-07-28' }` | Grįžimo prie ankstesnio varianto nėra. `connect()` atmeta su `SdkError(EraNegotiationFailed)` (L57–58; „prisegimo režimu grįžimo prie ankstesnio varianto nėra“ nurodyta `versionNegotiation.ts` L528–530). |

Prisegimo eilutėje pateikta šios laboratorinės užduoties taisyklė „tylaus versijos pažeminimo atveju nepavyksta“, įdiegta SDK.

### Ką `'auto'` laiko eros įrodymu

Vadovo zondavimo politika (L68–89) atitinka specifikacijoje nurodytas
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ir
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
atgalinio suderinamumo taisykles ir yra griežtesnė už Python SDK 2.3.0 autentifikavimo atveju:

- **Autentifikavimas nepasirenka eros.** „HTTP `401` arba `403` zondavimo atmetimas
  niekada nėra eros įrodymas.“ `connect()` atmeta su `SdkHttpError` , kurio kodas yra
  `ClientHttpAuthentication` arba `ClientHttpForbidden`, ir negrįžta prie ankstesnio varianto
  (L75–82). Šaltinio kode zondas jį priskiria kategorijai `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx atsakymas taip pat nėra eros įrodymas.** Jis atmeta su
  `SdkHttpError(EraNegotiationFailed)` (L82–83).
- **Skirtojo laiko pabaigos elgsena priklauso nuo transporto.** stdio atveju, negavus atsakymo per `timeoutMs`
  laikoma, kad naudojamas senasis protokolas, todėl klientas grįžta prie ankstesnio varianto. HTTP atveju atmetama su
  `SdkError(RequestTimeout)` (L83–87). `timeoutMs` yra ties
  `versionNegotiation.ts` L53.
- **stdio zondas vykdomas antriniame procese.** Naudojant `StdioClientTransport`,
  SDK zonduoja iš trumpai veikiančio antro proceso. Pačios sesijos procesas
  niekada nepamato `server/discover` (L91–98). Vadove nurodoma tokia priežastis: rmcp serveriai baigia darbą
  gavę bet kokią užklausą, gautą prieš `initialize`. Todėl TypeScript ryšio
  įraše grįžimo prie ankstesnio varianto nebus matyti zondas taip, kaip šios laboratorinės užduoties Python pėdsake.
  Įrašykite antrinį procesą arba patikrinkite `getProtocolEra()`.

Vadove taip pat nurodoma, kam nereikėtų numatyti `'auto'`: kiekvienam iškvietimui atskirai paleidžiamoms CLI
ir derinimo priemonėms, nes zondas pakeičia įrašomus transkriptus (L118–123).

## 4 žingsnis: serveryje aptarnaukite abi eras

Sukurtas naudojant `McpServer` serveris nesikeičia. Keičiasi jo įvesties taškas.

**Stdio.** Pakeiskite `await server.connect(new StdioServerTransport())` į
`serveStdio(() => buildServer())` iš `@modelcontextprotocol/server/stdio`
(L197–213). Perduokite `{ legacy: 'reject' }` kad būtų atmetami 2025 m. protokolo ryšio užmezgimo bandymai. Parinktis
apibrėžta kaip `legacy?: 'serve' | 'reject'` ties
`packages/server/src/server/serveStdio.ts` L98, o `serveStdio` yra ties L375.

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

**HTTP.** Naudokite `createMcpHandler(factory)` iš `@modelcontextprotocol/server`
(L138–155; `createMcpHandler.ts` L682). Numatytoji jo elgsena `legacy: 'stateless'`
aptarnauja 2025 m. užklausas be sesijų, o `'reject'` jas atmeta
(`createMcpHandler.ts` L168). Node aplinkoje apgaubkite jį vieną kartą su `toNodeHandler(handler)`
iš `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Jei turite sesijas naudojantį v1 HTTP serverį, nukreipkite 2025 m. srautą į jį, priešais naudodami
`isLegacyRequest(request)` apdorotuvą `{ legacy: 'reject' }` apdorotuvą
(L157–174).

Pačiame SDK esantis
[abiejų erų pavyzdys](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
rodo abu variantus: `serveStdio(buildServer)` (`server.ts` L47) ir
`createMcpHandler(buildServer)` (`server.ts` L50), kai klientas prisijungia
vieną kartą naudodamas `mode: 'legacy'` ir vieną kartą naudodamas `mode: 'auto'` (`client.ts` L24–43).

## 5 žingsnis: paleiskite bendrą transkriptą

Pamokoje apie [būsenos neturintį branduolį pateiktame TypeScript sprendime](../../17-stateless-core/solution/typescript/README.md)
jau naudojami `serveStdio(..., { legacy: 'reject' })` ir
`createMcpHandler(..., { legacy: 'reject' })` paketai, užfiksuoti 2.4.0 versijoje
ir Node adapteris 2.1.2 versijos. Naudokite Node.js 26.14.0 ir Python 3.13.17. Iš
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Tikimasi `Ran 1 test` ir `OK`. `npm test` šis transkriptas vykdomas po pačios pamokos
sprendimo `test_protocol.py`, o pavyzdinis CI vykdymas `npm test`. Testas
pakartotinai atkuria bendrą
[ryšio transkriptą](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), tą patį, kurį
pakartotinai atkuria visos kitos kalbos.

### Žinoma problema: SDK 2.4.0 stdio tikrina versiją tik užmegzdamas ryšį

Specifikacijoje nurodyta, kad jei serveris nepalaiko prašomos versijos, jis
**PRIVALO** atsakyti `UnsupportedProtocolVersionError`, ir kad „serveris
kiekvieną užklausą priima arba atmeta atskirai“
([Protokolo versijos derybos](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0 versijoje `serveStdio` klasifikuojami tik pradiniai pranešimai. Po
pirmosios modernios užklausos, kuri nėra `server/discover`, ryšio versija užfiksuojama
ir vėlesnės užklausos perduodamos tiesiai serveriui, netikrinant versijos. Transkripto
žingsnyje `unsupported-version` tai aptikta: po `tools/list` ties
`2026-07-28`, serveris, `tools/list` teigiantis, kad `1900-01-01` grąžino rezultatą, o ne
. Tai neturi įtakos HTTP apdorotuvui, nes jis tikrina kiekvieną užklausą. `-32022`Pamokoje pateiktas serveris šią problemą apeina naudodamas nedidelį

transportą, perduodamą per `VersionCheckedStdio`
parinktį `serveStdio`funkcijai `transport` transportas
atsako į bet kurią užklausą, kurioje nurodyta nepalaikoma versija, pateikdamas `-32022` ir
`supported` bei `requested` reikšmes, o visas kitas užklausas perduoda toliau. Pašalinkite
jį, kai SDK versijoje bus tikrinama kiekviena stdio užklausa. **NEPATVIRTINTA:** ar
vėlesnė SDK versija šią problemą išsprendžia. Šiame kurse apie tai nepranešta kaip apie problemą aukštesnio lygio projekte.
kurse.

## 6 žingsnis: atlikite senesnio lygiaverčio mazgo užduotį

Sprendime, skirtame [TypeScript senesniam lygiaverčiam mazgui](../solution/typescript/README.md) vykdoma
`@modelcontextprotocol/client` 2.4.0 versija su tais pačiais fiksuotais Python lygiaverčiais mazgais kaip ir Python sprendime, o kiekvienas pranešimas įrašomas į ryšio žurnalą. Naudokite Node.js
26.14.0 ir Python 3.10 arba naujesnę versiją. Iš
Tikimasi
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

ir `tests 30` . Testai patvirtina 3 žingsnio režimų lentelę: `pass 30`išlieka moderni, kai naudojamas 2026-07-28 protokolo lygiavertis mazgas, grįžta prie
`'auto'` gavusi bet kokį senojo protokolo zondavimo atsakymą ir `initialize`
atmeta su `{ pin: '2026-07-28' }` prieš
`EraNegotiationFailed` . Taip pat pastebėta ši informacija, `initialize`kurios 3 žingsnio punktuose nėra aiškiai nurodyta:
Antrinis zondas paslepia erą nuo jūsų pėdsako

- **Naudojant.** , sesijos pėdsake nėra
  `StdioClientTransport`, todėl jis `server/discover`negali to įrodyti
  nei vienu atveju. Tuščias klasės `2026-07-28` poklasis
  `StdioClientTransport` zonduoja pačiame sesijos procese, kuriame galite
  jį įrašyti.
- **403 klaida gali būti pateikta kaip `InsufficientScopeError`.** Paprastas 403 atsakymas pateikia
  `SdkHttpError(ClientHttpForbidden)`, tačiau 403 atsakymas su
  `error="insufficient_scope"` ir be OAuth teikėjo pateikia
  `InsufficientScopeError`, o tai nėra `SdkError`. Nė vienas iš jų nesiunčia
  `initialize`.
- **Naudojant stdio, leidimo klaida atliekant zondavimą iš tiesų pasirenka epochą.** Jei
  zondas gauna `-32010`, `'auto'` laiko tai pasenusiu režimu ir siunčia `initialize`.
  Naudokite fiksavimo režimą arba patys atsisakykite atsarginio varianto, kaip tai daro sprendimo
  `refusePermissionFallback()` tai daro. Ši apsauga yra šios laboratorinės užduoties praktika, o ne
  specifikacijos taisyklė.
- **Išvesties tikrinimui reikia `listTools()` pirmiausia.** `callTool()` atmeta
  struktūruotą turinį, kuris pažeidžia įrankio `outputSchema`, abiejose epochose, tačiau
  tik tada, kai ankstesnis `listTools()` buvo išsaugojęs schemą talpykloje.

Grįžti į [pamokos apžvalgą](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->