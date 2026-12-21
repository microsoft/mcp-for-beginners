# TypeScript-migraatiokortti

> Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä tätä korttia siirtääksesi TypeScriptillä toteutetun MCP-palvelimen ja -asiakkaan v1
`@modelcontextprotocol/sdk` -paketista (versiosta 2025-11-25 ja sitä aiemmista versioista) v2.4.0:n
modulaarisiin paketteihin (2026-07-28). Jokainen tässä mainittu API-nimi tarkistettiin SDK-lähdekoodin
[v2.4.0-tagista](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
.

> [!IMPORTANT]
> Vaihe 5 suoritettiin Node.js 26.14.0:lla ja Python 3.13.14:llä (2026-12-04).
> Muita katkelmia ei ajettu erikseen. Niiden API-nimet ja lainattu toiminta
> perustuvat kussakin osiossa linkitettyyn versiotagiin ja dokumentaatioon.

Virallisia oppaita on kaksi:

- [Päivitys v1.x:stä v2:een](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  paketin siirto.
- [Vuoden 2026-07-28 version tukeminen](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  protokollan siirto. Alla olevat rivinumerot viittaavat tähän tiedostoon, ellei toisin mainita.

## Vaihe 1: Jätä v1:n monoliitti

v1 sisälsi kaiken paketissa `@modelcontextprotocol/sdk`. v2 jakaa sen osiin:

| Paketti | Versio | Mitä siitä tuodaan |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio on `./stdio` alipolussa: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio on `./stdio` alipolussa: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` vakiot. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node-sovittimella on oma versionumerointinsa. |

Suorita codemod paketin juurihakemistossa, älä `./src`, sillä se muokkaa myös tiedostoa
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21–26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod hoitaa useimmat nimimuutokset. Huomattavimmat ovat:

- **Stdio-tuonnit siirtyvät alipolkuun**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14–30). `@modelcontextprotocol/sdk/client/stdio.js` muuttuu muotoon
  `@modelcontextprotocol/client/stdio`.
- **Muuttuva-argumenttinen `server.tool()` on poistettu**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3–17). Käytä `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` on nyt `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5–9, L33–35). Paikalliset virheet ovat `SdkError`, ja HTTP-virheet ovat
  `SdkHttpError` tyypitetyllä `.status`.

## Vaihe 2: Pelkkä päivitys käyttää edelleen versiota 2025-11-25

Pakettien siirto ei muuta verkkoprotokollaa. Päivitysopas sanoo tämän vaiheessa 7
(`SKILL.md` L38–44): palvelin, joka kutsuu yhä
`server.connect(new StdioServerTransport())` palvelee vain 2025-aikakauden asiakkaita, ja
”vuoden 2026-07-28 versioon lukittu asiakas ei voi muodostaa siihen yhteyttä”. Asiakaspuolella
”oletusarvoisesti `Client.connect()` suorittaa saman vuoden 2025 `initialize` kättelyn
kuin v1.x, tavu tavulta” (L43–44).

Itse rakennetun oletusasiakkaan käyttö tarkoittaa siis yhä vanhaa asiakasta:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Vaihe 3: Ota käyttöön asiakkaassa

Lisää `versionNegotiation` asiakkaan asetuksiin (L47–58;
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
ja `getNegotiatedProtocolVersion()` ovat kohdissa `client.ts` L1397 ja L1386.

| `mode` | Toiminta vuoden 2025 versiota tukevan vertaispään kanssa |
| --- | --- |
| puuttuu tai on `'legacy'` (oletusarvoinen) | Ei koetinta. `initialize`, kuten v1:ssä. |
| `'auto'` | Kokeilee ensin `server/discover`, ja palaa sitten käyttämään `initialize`. `getProtocolEra()` palauttaa `'legacy'`. |
| `{ pin: '2026-07-28' }` | Ei vararatkaisua. `connect()` hylkää virheellä `SdkError(EraNegotiationFailed)` (L57–58; ”ei vararatkaisua kiinnitystilassa” kohdassa `versionNegotiation.ts` L528–530). |

Kiinnitysrivi on tämän harjoituksen ”hiljaisen palautumisen estämisen” sääntö, joka on sisäänrakennettu SDK:hon.

### Mitä `'auto'` pitää aikakauden tunnisteena

Oppaan koetinkäytäntö (L68–89) vastaa määrityksen
[stdio-](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ja
[Streamable HTTP -protokollan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
taaksepäinyhteensopivuussääntöjä, ja on todennuksen osalta Python SDK 2.3.0:aa tiukempi:

- **Todennus ei koskaan valitse aikakautta.** ”HTTP `401` tai `403` kokeilun hylkääminen ei ole
  koskaan aikakauden tunniste.” `connect()` hylkää virheellä `SdkHttpError` , jonka koodi on
  `ClientHttpAuthentication` tai `ClientHttpForbidden`, eikä siirry varatilaan
  (L75–82). Lähdekoodissa koetin luokittelee sen näin: `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Myöskään 5xx-virhe ei ole aikakauden tunniste.** Se hylkää virheellä
  `SdkHttpError(EraNegotiationFailed)` (L82–83).
- **Aikakatkaisut riippuvat siirtotavasta.** stdio-tilassa vastaamattomuus määräajassa `timeoutMs`
  tarkoittaa vanhaa versiota, joten asiakas siirtyy varatilaan. HTTP-tilassa se hylkää virheellä
  `SdkError(RequestTimeout)` (L83–87). `timeoutMs` on kohdassa
  `versionNegotiation.ts` L53.
- **stdio-koetin suoritetaan rinnakkaisprosessissa.** Käytettäessä `StdioClientTransport`,
  SDK suorittaa koetuksen lyhytikäisestä toisesta prosessista. Istuntosi oma prosessi
  ei koskaan näe sitä `server/discover` (L91–98). Oppaan perustelu: rmcp-palvelimet sulkeutuvat
  minkä tahansa pyynnön saapuessa ennen `initialize`. TypeScriptillä tehty verkkoliikenne
  varatilan käytön tallenne ei siis näytä koetinta samalla tavalla kuin tämän harjoituksen Python-jäljite
  näyttää. Tallenna rinnakkaisprosessi tai tarkista `getProtocolEra()`.

Opas kertoo myös, kenen ei kannata käyttää oletuksena asetusta `'auto'`: käynnistyskohtaiset CLI-työkalut
ja virheenjäljitystyökalut, sillä koetin muuttaa tallennettuja keskustelujälkiä (L118–123).

## Vaihe 4: Palvele molempia aikakausia palvelimella

Rakennettaessa palvelinta käyttäen `McpServer` ei muutu. Sen aloituspiste muuttuu.

**Stdio.** Korvaa `await server.connect(new StdioServerTransport())` arvolla
`serveStdio(() => buildServer())` lähteestä `@modelcontextprotocol/server/stdio`
(L197–213). Välitä `{ legacy: 'reject' }` kieltäytyäksesi vuoden 2025 aikakauden avauksista. Asetus
on määritelty muodossa `legacy?: 'serve' | 'reject'` kohdassa
`packages/server/src/server/serveStdio.ts` L98, ja `serveStdio` on kohdassa L375.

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

**HTTP.** Käytä `createMcpHandler(factory)` lähteestä `@modelcontextprotocol/server`
(L138–155; `createMcpHandler.ts` L682). Oletusarvoisesti se `legacy: 'stateless'`
palvelee vuoden 2025 aikakauden pyynnöt ilman istuntoja ja `'reject'` hylkää ne
(`createMcpHandler.ts` L168). Node-ympäristössä kääri se kerran käyttämällä `toNodeHandler(handler)`
lähteestä `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Jos sinulla on tilallisen istunnon sisältävä v1-HTTP-palvelin, reititä vuoden 2025 liikenne siihen käyttämällä
`isLegacyRequest(request)` ennen `{ legacy: 'reject' }` käsittelijää
(L157–174).

SDK:n oma
[molempien aikakausien esimerkki](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
näyttää molemmat: `serveStdio(buildServer)` (`server.ts` L47) ja
`createMcpHandler(buildServer)` (`server.ts` L50), ja asiakas muodostaa yhteyden
kerran käyttäen `mode: 'legacy'` ja kerran käyttäen `mode: 'auto'` (`client.ts` L24–43).

## Vaihe 5: Suorita yhteinen keskustelujälki

TypeScript-ratkaisu [tilattoman ytimen oppitunnissa](../../17-stateless-core/solution/typescript/README.md)
käyttää jo `serveStdio(..., { legacy: 'reject' })` ja
`createMcpHandler(..., { legacy: 'reject' })` paketteja, joiden versio on lukittu arvoon 2.4.0
sekä Node-sovitinta versiossa 2.1.2. Käytä Node.js 26.14.0:aa ja Python 3.13.17:ää. Suorita komennot hakemistossa
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Odotettavissa `Ran 1 test` ja `OK`. `npm test` suorittaa tämän keskustelujäljen oppitunnin oman
testinsä jälkeen `test_protocol.py`, ja CI:n näyteajot suorittavat `npm test`Testi
toistaa yhteisen
[verkkoliikennejäljen](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), saman jonka
kaikki muutkin kielet toistavat.

### Tunnettu ongelma: SDK 2.4.0:n stdio tarkistaa version vain avauksen yhteydessä

Määrityksen mukaan palvelimen, joka ei toteuta pyydettyä versiota,
**TÄYTYY** vastata arvolla `UnsupportedProtocolVersionError`, ja ”palvelin
hyväksyy tai hylkää jokaisen pyynnön erikseen”
([Protokollaversion neuvottelu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0:ssa `serveStdio` luokittelee vain avausviestit. Ensimmäisen nykyaikaisen pyynnön jälkeen, joka ei ole
, yhteys lukitaan versioon `server/discover`ja myöhemmät pyynnöt välitetään suoraan palvelimelle ilman versiontarkistusta. Keskustelujäljen
vaihe
paljasti tämän: pyynnön `unsupported-version` jälkeen kohdassa `tools/list` ,
`2026-07-28`väitti `tools/list` mutta palautti tuloksen sen sijaan, että se olisi palauttanut `1900-01-01` . HTTP-käsittelijä ei kärsi tästä, sillä se tarkistaa jokaisen pyynnön.
Oppitunnin palvelin kiertää ongelman pienellä `-32022`siirtotavalla, joka välitetään

-asetuksen kautta. Siirtotapa `VersionCheckedStdio`
vastaa jokaiseen tuettua versiota väittävään pyyntöön virheellä `serveStdio`ja `transport` -arvoilla, ja välittää kaiken muun eteenpäin. Poista
se, kun SDK-julkaisu tarkistaa jokaisen stdio-pyynnön. `-32022` VAHVISTAMATON
`supported` onko jokin `requested` myöhempi SDK-julkaisu korjannut tämän. Tästä ei ole tehty ilmoitusta upstreamiin tämän
kurssin yhteydessä. **Vaihe 6: Suorita vanhan vertaispään harjoitus:** TypeScript-ratkaisu vanhalle vertaispäälle
suorittaa
2.4.0:aa samoja jäädytettyjä Python-vertaispäitä vasten kuin

## Python-ratkaisu ja tallentaa kaikki verkkoliikenteen viestit. Käytä Node.js:ää

26.14.0 ja Python 3.10:tä tai uudempaa. Suorita komennot hakemistossa [Odotettavissa](../solution/typescript/README.md) ja
`@modelcontextprotocol/client` . Testit vahvistavat vaiheen 3 tilataulukon:
pysyy nykyaikaisena vuoden 2026-07-28 vertaispään kanssa, siirtyy käyttämään
jokaisen vanhan koetinvastauksen yhteydessä ja
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

hylkää virheellä `tests 30` ennen `pass 30`. Lisäksi testeissä havaittiin seuraavat yksityiskohdat,
`'auto'` joita vaiheen 3 luettelokohdissa ei mainita: `initialize`
Rinnakkaiskoetin piilottaa aikakauden omasta jäljestäsi `{ pin: '2026-07-28' }` Kun käytössä on
`EraNegotiationFailed` , istunnon jäljessä ei ole `initialize`, joten se
ei voi todistaa

- **kumpaakaan. Luokan.** tyhjä aliluokka
  `StdioClientTransport`suorittaa koetuksen istunnon omassa prosessissa, jossa voit `server/discover`tallentaa sen.
  403-virhe voi tulla näkyviin muodossa `2026-07-28` Pelkkä 403 palauttaa
  `StdioClientTransport` , mutta 403 yhdessä
  kanssa ilman OAuth-tarjoajaa palauttaa
- **, mikä ei ole `InsufficientScopeError`.** . Kumpikaan ei lähetä
  `SdkHttpError(ClientHttpForbidden)`SAML-fragmentteja
  `error="insufficient_scope"` käytettäessä
  `InsufficientScopeError`mukaan lukien `SdkError`asiakirjoja
  `initialize`.
- **stdio-tilassa probe-testin käyttöoikeusvirhe valitsee aikakauden.** Jos
  probe saa `-32010`, `'auto'` käsittelee sen legacy-versiona ja lähettää `initialize`.
  Käytä pin-tilaa tai estä itse varavaihtoehdon käyttö, kuten ratkaisusi
  `refusePermissionFallback()` tekee. Tämä suojaus on tämän laboratorion käytäntö, ei
  määrityksen sääntö.
- **Tulosteen validointi edellyttää `listTools()` ensin.** `callTool()` hylkää
  rakenteisen sisällön, joka rikkoo työkalun `outputSchema`, molemmilla aikakausilla, mutta
  vain jos aiempi `listTools()` tallensi skeeman välimuistiin.

Palaa takaisin [oppitunnin yleiskatsaukseen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->