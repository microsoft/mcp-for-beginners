# TypeScripti migratsioonikaart

> See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta seda kaarti TypeScripti MCP-serveri ja kliendi viimiseks versioonilt v1
`@modelcontextprotocol/sdk` paketilt (2025-11-25 ja varasemalt) versioonile v2.4.0
modulaarsetele pakettidele (2026-07-28). Kõik siin toodud API nimed kontrolliti
[v2.4.0 sildi](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK lähtekoodi põhjal.

> [!IMPORTANT]
> 5. samm käivitati Node.js 26.14.0 ja Python 3.13.14 abil (2026-12-04).
> Teisi koodinäiteid eraldi ei käivitatud. Nende API nimed ja kirjeldatud käitumine
> pärinevad igas jaotises lingitud märgistatud lähtekoodist ja dokumentatsioonist.

Kaks ametlikku juhendit on järgmised:

- [Versioonilt v1.x versioonile v2 üleminek](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  pakettide ümberkorraldust.
- [2026-07-28 versiooni toetamine](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  protokolli muudatust. Allpool olevad reanumbrid viitavad sellele failile, kui pole märgitud teisiti.

## 1. samm: loobu v1 monoliidist

v1 sisaldas kõike paketis `@modelcontextprotocol/sdk`. v2 jagab selle osadeks:

| Pakett | Versioon | Mida sellest impordid |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio asub `./stdio` alamteel: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio asub `./stdio` alamteel: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` konstandid. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node'i adapteril on oma versioonijada. |

Käivita koodimodifikatsioon paketi juurkaustas, mitte `./src`, sest see kirjutab ümber ka
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Koodimodifikatsioon käsitleb enamiku ümbernimetamisi. Märkad järgmisi:

- **Stdio impordid liiguvad alamteele**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` muutub
  `@modelcontextprotocol/client/stdio`.
- **Variadilise `server.tool()` kasutamine on eemaldatud**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Kasuta `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` on nüüd `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Kohalikud tõrked on `SdkError`ja HTTP-tõrked on
  `SdkHttpError` koos tüübistatud `.status`.

## 2. samm: ainuüksi uuendamine räägib endiselt versiooni 2025-11-25

Pakettide muutmine ei muuda protokolli. Uuendusjuhendi 7. samm ütleb seda
(`SKILL.md` L38-44): server, mis kutsub endiselt
`server.connect(new StdioServerTransport())` teenindab ainult 2025. aasta ajastu kliente ning
„2026-07-28 versioonile lukustatud klient ei saa sellega ühendust luua”. Kliendi poolel
Vaikimisi `Client.connect()` teeb sama 2025. aasta `initialize` käepigistuse
nagu v1.x, baidihaaval” (L43-44).

Seega on käsitsi loodud vaikeklient endiselt pärandklient:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 3. samm: luba see kliendis

Lisa `versionNegotiation` kliendi suvanditesse (L47-58;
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

`VersionNegotiationMode` on `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ja `getNegotiatedProtocolVersion()` asuvad `client.ts` L1397 ja L1386.

| `mode` | Mis juhtub 2025. aasta versiooni toetava partneriga |
| --- | --- |
| puudub või on `'legacy'` (vaikimisi) | Sondi ei tehta. `initialize`, nagu v1-s. |
| `'auto'` | Teeb sondi `server/discover`, seejärel läheb tagasi `initialize`. `getProtocolEra()` tagastab `'legacy'`. |
| `{ pin: '2026-07-28' }` | Tagasiminekut ei toimu. `connect()` lükkab tagasi veaga `SdkError(EraNegotiationFailed)` (L57-58; „pin-režiimis tagasiminekut ei toimu” aadressil `versionNegotiation.ts` L528-530). |

Pin-rida väljendab selle labori reeglit „vaikne madaldamine nurjub”, mis on SDK-sse sisse ehitatud.

### Mida `'auto'` käsitleb ajastu tõendina

Juhendi sondimise poliitika (L68-89) vastab spetsifikatsiooni
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ja
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
tagasiühilduvuse reeglitele ning on autentimise osas rangem kui Pythoni SDK 2.3.0:

- **Autentimine ei määra kunagi ajastut.** „HTTP `401` või `403` sondi tagasilükkamine ei ole
  kunagi ajastu tõend.” `connect()` lükkab tagasi veaga `SdkHttpError` mille kood on
  `ClientHttpAuthentication` või `ClientHttpForbidden`ega lähe tagasi
  (L75-82). Lähtekoodis liigitab sond selle `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ka 5xx pole ajastu tõend.** See lükkab tagasi veaga
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Aegumine sõltub transpordist.** Stdio puhul tähendab vastuse puudumine aja jooksul `timeoutMs`
  pärandversiooni, seega läheb klient tagasi. HTTP puhul lükkab see tagasi veaga
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` asub
  `versionNegotiation.ts` L53.
- **Stdio sond töötab kõrvalprotsessis.** Režiimis `StdioClientTransport`teeb
  SDK sondi lühiajalise teise protsessi kaudu. Sinu seansi enda protsess
  ei näe kunagi `server/discover` (L91-98). Juhendi põhjendus: rmcp-serverid lõpetavad töö
  iga päringu korral, mis saabub enne `initialize`. Seega ei näita TypeScripti salvestatud võrguliikluse
  jälg tagasimineku sondi nii, nagu selle labori Pythoni jälg seda teeb. Salvesta kõrvalprotsessi tegevus või kontrolli
  Juhend ütleb ka, kes ei peaks kasutama vaikeväärtust `getProtocolEra()`.

: iga kutse jaoks uue protsessi käivitavad CLI-d `'auto'`ja silumistööriistad, sest sond muudab salvestatud transkripte
L118-123 (4. samm: teeninda serveris mõlemat ajastut).

## Põhineb

serveri puhul ei muutu midagi. Muutub selle sisenemispunkt. `McpServer` Stdio

**Asenda.** järgmisega `await server.connect(new StdioServerTransport())` asukohast
`serveStdio(() => buildServer())` L197-213 `@modelcontextprotocol/server/stdio`
(. Anna edasi)et keelduda 2025. aasta ajastu ühenduse avamisest. Suvand `{ legacy: 'reject' }` on deklareeritud kujul
asukohas `legacy?: 'serve' | 'reject'` L98 ja
`packages/server/src/server/serveStdio.ts` asub L375. `serveStdio` HTTP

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

**Kasuta.** asukohast `createMcpHandler(factory)` L138-155; `@modelcontextprotocol/server`
(L682 `createMcpHandler.ts` . Vaikimisi)teenindab see 2025. aasta ajastu päringuid ilma seanssideta ja `legacy: 'stateless'`
keeldub neist `'reject'` L168
(`createMcpHandler.ts` . Node'is mähi see ühe korra funktsiooniga)asukohast `toNodeHandler(handler)`
L176; `@modelcontextprotocol/node` (L129 `packages/middleware/node/src/toNodeHandler.ts`
. Kui sul on seansse kasutav v1 HTTP-server, suuna 2025. aasta liiklus sellele, kasutades eespool)asuvat
`isLegacyRequest(request)` käitlejat `{ legacy: 'reject' }` L157-174
(SDK enda).

mõlema ajastu näide
[näitab mõlemat:](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L47 `serveStdio(buildServer)` (`server.ts` ja) L50
`createMcpHandler(buildServer)` (`server.ts` , kus klient loob ühenduse)korra, kasutades
ning korra, kasutades `mode: 'legacy'` L24-43 `mode: 'auto'` (`client.ts` 5. samm: käivita ühine transkript).

## Õppetunni

olekuvaba tuuma TypeScripti lahendus [kasutab juba](../../17-stateless-core/solution/typescript/README.md)
ja `serveStdio(..., { legacy: 'reject' })` pakettidega, mille versiooniks on fikseeritud 2.4.0
`createMcpHandler(..., { legacy: 'reject' })` ning Node'i adapteriga versioonis 2.1.2. Kasuta Node.js 26.14.0 ja Python 3.13.17. Käivita
Eelda
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ja `Ran 1 test` käivitab selle transkripti pärast õppetunni enda `OK`. `npm test` samme ning näidist CI-käivitustel
. Test `test_protocol.py`esitab uuesti ühise `npm test`võrguliikluse transkripti
, sama transkripti, mida esitavad uuesti
[kõik teised keeled.](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)Teadaolev probleem: SDK 2.4.0 stdio kontrollib versiooni ainult ühenduse avamisel
Spetsifikatsioon ütleb, et kui server ei toeta soovitud versiooni, peab see

### PEAB

vastama versiooniga
**ning server** võtab iga päringu eraldi vastu või lükkab tagasi” `UnsupportedProtocolVersionError`Protokolliversiooni läbirääkimine
SDK-s 2.4.0
([liigitab ainult avamissõnumeid. Pärast](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

esimest tänapäevast päringut, mis pole `serveStdio` , fikseeritakse ühendus
ning hilisemad päringud edastatakse otse serverile versioonikontrollita. Transkripti `server/discover`samm tuvastas selle: pärast
aadressil
, üks `unsupported-version` väites `tools/list` tagastas tulemuse, mitte
`2026-07-28`. See ei mõjuta HTTP-käitlejat, sest see kontrollib iga päringut. `tools/list` Õppetunni server lahendab selle väikese `1900-01-01` transpordikihiga, mis edastatakse läbi
suvandi `-32022`. Transport

vastab igale päringule, mis väidab toetamata versiooni, veaga `VersionCheckedStdio`
ning väärtustega `serveStdio`ja `transport` ning edastab kõik muu edasi. Eemalda
see, kui SDK väljalase kontrollib iga stdio päringu versiooni. `-32022` KINNITAMATA
`supported` kas `requested` hilisem SDK väljalase selle parandab. Selle kursuse käigus pole ülesvoolu probleemi esitatud
kursuse kohta. **6. samm: tee läbi vana partneri harjutus:** Lahendus
TypeScripti vana partneri jaoks
käivitab

## versiooni 2.4.0 samade fikseeritud Pythoni partneritega nagu Pythoni lahendus ja salvestab kõik võrguliikluse sõnumid. Kasuta Node.js-i

26.14.0 ja Pythonit 3.10 või uuemat versiooni. Käivita [Eelda](../solution/typescript/README.md) ja
`@modelcontextprotocol/client` . Testid kinnitavad 3. sammu režiimitabelit:
jääb 2026-07-28 partneriga kasutama tänapäevast režiimi, läheb iga pärandversiooni sondi vastuse korral tagasi režiimi
ning
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

lükkab tagasi veaga `tests 30` enne `pass 30`. Lisaks täheldati järgmisi üksikasju, mida 3. sammu täpploend ei kirjelda:
`'auto'` Kõrvalprotsessi sond varjab ajastu sinu enda jälje eest `initialize`
Kasutades `{ pin: '2026-07-28' }` , ei sisalda seansi jälg
`EraNegotiationFailed` , seega ei saa see `initialize`kumbagi tõestada. Klassist
tuletatud tühi alamklass teeb sondi seansi enda protsessis, kus saad selle

- **salvestada..** 403 võib tulla läbi veana
  `StdioClientTransport`Tavaline 403 annab tulemuseks `server/discover`, kuid
  ja OAuthi pakkuja puudumisel annab 403 tulemuseks `2026-07-28` , mis pole
  `StdioClientTransport` . Kumbki ei saada
  .
- **Sond kõrvalprotsessis peidab ajastu sinu enda jälje eest `InsufficientScopeError`.** Kui kasutad
  `SdkHttpError(ClientHttpForbidden)`, pole seansi jäljes
  `error="insufficient_scope"` , seega see
  `InsufficientScopeError`ei saa tõestada `SdkError`kumbagi.
  `initialize`.
- **stdio puhul määrab sondi õiguste tõrge siiski ajastu.** Kui
  sond saab `-32010`, `'auto'` käsitleb seda pärandversioonina ja saadab `initialize`.
  Kasutage pin-režiimi või keelduge ise varuvariandist, nagu lahenduse
  `refusePermissionFallback()` teeb. See kaitse on selle labori tava, mitte
  spetsifikatsiooni nõue.
- **Väljundi valideerimine vajab `listTools()` esmalt.** `callTool()` lükkab tagasi
  struktureeritud sisu, mis rikub tööriista `outputSchema`, mõlemal ajastul, kuid
  ainult siis, kui varasem `listTools()` salvestas skeemi vahemällu.

Tagasi [õppetunni ülevaatesse](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->