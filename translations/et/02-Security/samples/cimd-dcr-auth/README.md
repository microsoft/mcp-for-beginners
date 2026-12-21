# CIMD autoriseerimise näidis

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Valikuline edasijõudnute labor. Eeldatav kestus:** 60–120 minutit, seadistusaega arvestamata,
allalaadimisi, teenusepakkuja seadistamist ja pilveressursside loomist. Läbi tuleb teha esmalt
[turvalisuse õppetund](../../README.md), [lihtsa autentimise õppetund](../../../03-GettingStarted/11-simple-auth/README.md),
ja [OAuthi õppetund](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
See labor nõuab ühilduvat välist autoriseerimisteenuse pakkujat ja avalikku
HTTPS-i lõpp-punkti; kohalikud testid seda ei vaja.
Mõisted [edasijõudnute terminid](../../README.md#terms-for-the-advanced-references)
selgitavad JWT-d, PKCE-d ja nendega seotud autoriseerimiskontseptsioone.

See TypeScripti näidis võrdleb kahte võimalust, kuidas OAuthi klient saab identiteedi
enne kaitstud MCP-serverile juurdepääsu saamist:

- **Kliendi ID metaandmete dokumendid (CIMD)** kasutavad stabiilset HTTPS-i URL-i
  `client_id`. See on eelistatud mehhanism klientidele ja autoriseerimisserveritele,
  kellega neil pole varasemat seost.
- **Dünaamiline kliendi registreerimine (DCR)** palub autoriseerimisserveril luua
  käitusajal läbipaistmatu kliendi ID. MCP `2026-07-28` säilitab DCR-i ainult tagasiühilduvuse
  tagamiseks.

Näidis kasutab stabiilset MCP TypeScripti SDK v2 ja olekuta
MCP `2026-07-28` päringumudelit. See on mõeldud välise OAuth 2.1/OpenID
Connecti autoriseerimisserveri, näiteks Auth0 jaoks. MCP-server on ressursiserver:
see valideerib juurdepääsutõendeid, kuid ei autendi kasutajaid ega väljasta
tõendeid.

**Sihtversioonid:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScripti server/klient/tuum **2.4.0**, Node'i adapter **2.1.2**, ja Expressi
adapter **2.0.2**. Server lükkab tagasi pärandprotokolli liikluse; testkliendid fikseerivad
versiooni, selle asemel et lubada automaatset pärandprotokollile üleminekut. Järgi
[autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja [turvalisuse parimaid tavasid](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Õpieesmärgid

Selle näidise läbimise järel oskad:

- selgitada, miks eelistatakse uute MCP-klientide puhul CIMD-d DCR-ile.
- avaldada avaliku natiivkliendi jaoks korrektse CIMD-dokumendi.
- seadistada MCP-ressursiserveri OAuthi tuvastuseks ja JWT valideerimiseks.
- katsetada sama MCP-serveri ja autoriseerimisserveriga CIMD-d ja DCR-i.
- jõustada OAuthi ulatust MCP-tööriista sees.
- teha kindlaks, millised ülesanded kuuluvad kliendile, ressursiserverile ja
  autoriseerimisserverile.

## Arhitektuur

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Autoriseerimisserver valib registreerimismehhanismi ja valideerib selle.
MCP-server näeb ainult saadud kontrollitud `client_id` väidet. HTTPS-i URL
koos teega on CIMD identifikaatori kujuga; see ei tõenda, et teenusepakkuja
metaandmete dokumenti valideeris. Läbipaistmatu ID ei tõenda DCR-i, sest ka
eelregistreeritud klient võib kasutada läbipaistmatut ID-d; valikuline
`DCR_CLIENT_ID_PREFIX` seade annab teenusepakkuja spetsiifilise näpunäite demo jaoks.

## Registreerimise prioriteet

MCP-kliendid, mis toetavad kõiki mehhanisme, peaksid järgima järgmist järjestust:

1. kasuta saadaolevat eelregistreeritud klienditeavet.
2. kasuta CIMD-d, kui autoriseerimisserver reklaamib
   `client_id_metadata_document_supported: true`.
3. kasuta DCR-i ainult varumehhanismina, kui server reklaamib
   `registration_endpoint`.
4. küsi kasutajalt eelregistreeritud klienditeavet, kui ükski eelnev võimalus pole
   saadaval.

## Projekti paigutus

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Eeltingimused

- Node.js **26.14.0 LTS** või uuem. Skriptid kasutavad `--env-file` ja `--import`.
- OAuth 2.1/OpenID Connecti autoriseerimisserverit, mis toetab järgmist:
  - S256 PKCE-ga autoriseerimiskoodivoog.
  - OAuthi kaitstud ressursi metaandmed ja ressursi indikaatorid.
  - JWT-juurdepääsutõendid ja JWKS-i lõpp-punkt.
  - CIMD ning DCR, kui soovid võrrelda pärandvarumehhanismi.
- MCP Inspector **2.18.0** või mõni muu selgesõnaliselt kaasaegne MCP `2026-07-28` klient.
- CIMD-dokumendi avalik HTTPS-i URL. Labori jaoks sobib arendustunnel;
  tootmiskeskkonnas kasuta stabiilset domeeni.

## Paigaldamine ja testimine

Mine hoidla juurkataloogist näidise kataloogi:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShellis kasuta selle `cd 02-Security\samples\cimd-dcr-auth` asemel. Seejärel käivita:

```bash
npm ci
npm run build
npm test
```

Testides kasutatakse ajutisi kohalikke allkirjastamisvõtmeid, loopback-testväljastajat ja
sama HTTP-rakendust ning JWT-kontrollijat, mida kasutab `npm start`. Need ei vaja
autoriseerimisserveri kontot. Eduka käivitamise korral ei nurju ükski test.
Testid hõlmavad järgmist:

- CIMD-dokumendi kuju ja URL-i piirangud.
- URL-ide ja läbipaistmatute kliendi ID-de korrektne klassifitseerimine.
- DCR-i päringu ja vastuse töötlemine.
- ebaturvaliste, mitte-loopback DCR-i lõpp-punktide tagasilükkamine.
- JWT allkirja, väljastaja, sihtrühma, aegumise, kliendi ID ja ulatuse valideerimine.
- Tuvastus ja mõlemad tööriistad päris HTTP kaudu, ilma käepigistuse või seansi päisteta.
- `resultType`, privaatsed vahemäluvihjed, nõutavad HTTP-päised ja `-32022` vead.
- Hosti/ja Origin-päise kontrollid, Beareri parsimine, tõendi tagasilükkamine ning HTTP `403` ulatuse suurendamine.
- S256 autoriseerimiskoodi vahetamine koos RFC 8707 `resource` ja väljastaja järgi võtmega
  mandaatidega, kasutades ametlikku SDK klienti. Seade jäljendab kasutaja nõusolekut;
  see ei ole interaktiivne brauseri ega päris teenusepakkuja sisselogimise test.
- RFC 9207 kontrollid enne koodi vahetamist, sealhulgas olemasolev `iss` ilma
  reklaamimiseta ning puuduva `iss` korral, kui tugi on reklaamitud.
- Uus registreerimine pärast teise autoriseerimisserveri valimist.

Seade ei hangi avalikku CIMD URL-i ega rakenda tootmiskõlblikku
autoriseerimisserverit. Avaliku HTTPS-dokumendi majutamist ning teenusepakkuja nõusoleku,
CIMD valideerimise, värskendustõendi poliitika ja juhtpaneeli seadistuse kontrollimist tuleb
endiselt teha käsitsi.

### Inspectori integratsioon

Määra `INSPECTOR_CLI` paigaldatud või lähtekoodist ehitatud Inspectori
2.18.0 CLI sisendpunkti absoluutse teena ja käivita seejärel:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

See käivitab eraldatud loopback-teenused, käivitab tegeliku Inspectori käsuga
`--transport http --protocol-era modern --connect-timeout 15000`, loetleb
tööriistad, kutsub mõlemat tööriista kontrollitud test-JWT-ga ja sulgeb kõik teenused.
See ei kasuta sinu salvestatud OAuthi olekut.

## Autoriseerimisserveri seadistamine

Juhtnuppude täpsed nimetused sõltuvad teenusepakkujast. Seadista järgmised võimalused:

1. Loo API või ressursiserver, mille identifikaator vastab täpselt sinu MCP
   URL-ile, sealhulgas `/mcp`, näiteks `http://127.0.0.1:3001/mcp`.
2. Kasuta RS256 juurdepääsutõendeid ja lisa `client_id` või `azp` väide.
3. Lisa `tool:greet` õigus või ulatus.
4. Luba avalikele natiivklientidele S256 PKCE-ga autoriseerimiskoodivoog.
5. Luba kliendi ID metaandmete dokumendid.
6. Luba võrdluse jaoks dünaamiline kliendi registreerimine.
7. Veendu, et autoriseerimisserveri metaandmed reklaamivad järgmist:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` kui DCR on lubatud
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` kui vastused
     sisaldavad RFC 9207 `iss`

### Auth0 näide

Auth0 puhul luba kliendi ID metaandmete dokumendi registreerimine, OIDC dünaamiline
rakenduse registreerimine ja ressursiparameetri ühilduvus. Loo API,
mille identifikaator on täpne MCP URL, ja lisa `tool:greet` õigus.
Luba testkasutajal ja kolmandate osapoolte klientidel seda õigust taotleda.

Teenusepakkujate juhtpaneelid ja funktsioonide kättesaadavus muutuvad aja jooksul. Enne
nende seadete kasutamist väljaspool laborit vaata teenusepakkuja dokumentatsiooni.

## Näidise seadistamine

Loo `.env` näite põhjal:

```powershell
Copy-Item .env.example .env
```

Bashiga ühilduvates kestades:

```bash
cp .env.example .env
```

Määra järgmised väärtused:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Olulised üksikasjad:

- `AUTHORIZATION_SERVER_ISSUER` peab täpselt vastama väärtusele `issuer` avastatud
  autoriseerimisserveri metaandmetes, sealhulgas võimaliku lõpus oleva kaldkriipsuga.
- `MCP_SERVER_URL` peab vastama juurdepääsutõendi sihtrühmale.
- `CLIENT_METADATA_URL` peab kasutama HTTPS-i, sisaldama muud kui juurkataloogi teed ja olema
  avalik URL, mille kaudu metaandmete marsruut on kättesaadav. Päringustringid ja fragmendid
  lükatakse tagasi, et marsruut ja `client_id` jääksid samaks.
- `OAUTH_REDIRECT_URIS` on komadega eraldatud lubatud loend. Vaikimisi on selleks MCP
  Inspectori loopbacki tagasihelistus-URL.
- `DCR_CLIENT_ID_PREFIX` on valikuline ja teenusepakkuja spetsiifiline. Jäta see tühjaks, kui
  su teenusepakkujal pole usaldusväärset DCR-i prefiksit.

## CIMD-dokumendi avaldamine

Käivita tunnel, mis suunab avaliku HTTPS-i lähtekoha aadressile `127.0.0.1:3001`.
Määra `CLIENT_METADATA_URL` sellele lähtekohale ja `/client-metadata.json`ning käivita seejärel:

```bash
npm run build
npm start
```

Kontrolli mõlemat tuvastusdokumenti:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Tervisekontrolli lõpp-punkt tagastab `{"status":"ok"}`; metaandmete lõpp-punktid tagastavad
JSON-i. Kontrolli `client_id` kliendi metaandmetes ja ressursi identifikaatorit
kaitstud ressursi metaandmetes ning võrdle neid seadistatud URL-idega.

Avaliku HTTPS-i metaandmete URL-i kaudu `client_id` tagastatu peab olema baidi täpsusega
sama mis see URL. Autoriseerimisserver peab dokumenti ja selle
ümbersuunamise URI-d enne tõendi väljastamist valideerima.

> [!NOTE]
> Näidis majutab kliendi dokumendi ja MCP-ressursiserveri ühes protsessis,
> et labor oleks lihtne. Tootmiskeskkonnas haldab ja majutab MCP-klient oma CIMD
> dokumenti ressursiserverist sõltumatult.

## CIMD ja DCR-i võrdlemine

Käivita MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Kasuta Streamable HTTP-d ja loo ühendus aadressiga `http://127.0.0.1:3001/mcp`.
Kasuta Inspectori versiooni 2.18.0 **kaasaegses** protokollirežiimis; ära vali automaatset
pärandprotokollile üleminekut. Kui registris pole versiooni 2.18.0 avaldatud, kasuta
[ametlikku väljalaskeallikat](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
selle asemel et asendada see vanema Inspectoriga.

### CIMD (Eelistatud)

1. Sisesta avalik `CLIENT_METADATA_URL` OAuthi kliendi ID-ks.
2. Taotle `tool:greet` ja kõiki teenusepakkuja nõutavaid identiteediulatusi.
3. Lõpeta sisselogimine ja anna nõusolek.
4. Kutsu `registration-info`. See teatab `mechanism: "cimd"`.
5. Kutsu `greet` koos `{"name":"Ada"}`-ga. Kui kasutusel on `tool:greet`, on selle tekstivastus
   `Hello, Ada.` Selle ulatuseta esitab server päringule vastuväite.

### DCR (Ühilduvuse varumehhanism)

1. Kustuta Inspectori salvestatud OAuthi olek.
2. Jäta OAuthi kliendi ID tühjaks, et Inspector saaks kasutada reklaamitud
   `registration_endpoint`.
3. Lõpeta sisselogimine ja anna nõusolek.
4. Kutsu `registration-info`.
5. Kui `DCR_CLIENT_ID_PREFIX` vastab teenusepakkuja loodud ID-dele, siis tööriist
   teatab `mechanism: "dcr"`; vastasel juhul teatab see õigesti
   `opaque-client-id`.

Registreerimispäringut saab näidata ka otse:

```bash
npm run build
npm run register:dcr
```

Abitööriist väljastab tagastatud kliendi ID, kuid ei väljasta kunagi kliendi saladust.
Käsitle tagastatud saladust tundlikuna ja salvesta see sobivasse saladuste hoidlasse.

## Tõrkeotsing

- **Keskkonnamuutuja puudub:** Kontrolli `.env` väärtust võrreldes väärtusega `.env.example` ja
  käivita server uuesti. Ära jaga abi küsides tõendeid ega saladusi.
- **Väljastaja või sihtrühma mittevastavus:** Võrdle seadistatud väljastajat täpselt,
  sealhulgas lõpus oleva kaldkriipsuga, teenusepakkuja metaandmetega. Tõendi sihtrühm
  peab vastama väärtusele `MCP_SERVER_URL`, sealhulgas `/mcp`.
- **Ebapiisav ulatus:** Taotle teenusepakkujalt `tool:greet` ja hangi
  uus tõend enne kutsumist `greet`.
- **CIMD-d ei hangita:** Veendu, et avalik HTTPS-i metaandmete URL on
  teenusepakkujale kättesaadav ja vastab täpselt tagastatud `client_id`.
  väärtusele. Teenusepakkuja tugi ja nõusolekuseaded on erinevad.
- **Inspectori pakett pole saadaval:** Kasuta ülal lingitud ametlikku lähtekoodiväljalaset;
  kohalik testikomplekt ei nõua Inspectorit.

Peata lõpetamisel server klahvikombinatsiooniga Ctrl+C ja peata arendustunnel.

## Tööriistad

| Tööriist | Nõutav ulatus | Eesmärk |
| --- | --- | --- |
| `registration-info` | Kontrollitud klient | Teata kliendi ID tüüp |
| `greet` | `tool:greet` | Näita tööriistapõhist autoriseerimist |

## Turvamärkused

- Valideeri JWT allkirjad autoriseerimisserveri JWKS-i lõpp-punkti kaudu.
- Nõua väljastaja ja sihtrühma täpset vastavust.
- Nõua aegumise ja kliendi ID väiteid.
- Ära kunagi aktsepteeri teise ressursi jaoks väljastatud tõendit.
- Ära edasta MCP-tõendit kunagi allavoolu API-le.
- Seo DCR-i mandaadid need loonud väljastajaga.
- Seo tõendid ja registreeringud väljastajaga; registreeri uuesti, kui vahetad
  autoriseerimisserverit. Enne koodi vahetamist võrdle olemasolu korral
  `iss` täpselt väljastajaga, mis salvestati enne ümbersuunamist, isegi kui seda ei
  reklaamitud. Lükka tagasi puuduv `iss` juhul, kui metaandmed reklaamivad selle tuge.
- Valideeri CIMD ümbersuunamise URI-d täpse vaste alusel.
- Rakenda SSRF-i kaitsemeetmeid, kui autoriseerimisserver hangib CIMD URL-e.
- Jõusta OAuthi jaoks lahendatud aadresside ja ümbersuunamiste reeglid/CIMD-päringute puhul, piirates
  vastuste suurust/ajalõppe ja piirates võrgu väljaminevat liiklust. See kohalik labor kontrollib
  konfigureeritud lõpp-punktide skeeme ja väljastaja identiteeti, mitte üldotstarbelist SSRF-i
  poliitikat suvaliste avalike metaandmete jaoks.
- Kasuta HTTPS-i autoriseerimis- ja metaandmete lõpp-punktide puhul, mis asuvad väljaspool loopback-aadressi
  arenduskeskkonda.
- Ära järelda DCR-i läbipaistmatu kliendi ID põhjal, välja arvatud juhul, kui teenusepakkuja dokumenteerib
  usaldusväärse identifikaatorite tava.

## Praegune traaditasandi käitumine

Iga päring sisaldab reserveeritud protokolliversiooni, klienditeavet ja võimekusi
päistes `_meta`. HTTP nõuab lisaks `MCP-Protocol-Version`, `Mcp-Method`,
ja `Mcp-Name` järgmiste jaoks `tools/call`. SDK lisab need väljad ja valideerib need.
Kasuta `server/discover`, mitte `initialize`; GET ja DELETE tagastavad `405`.
Server valideerib `Host` ja olemasolu korral ka `Origin`, kontrollib iga JWT-d ning
esitab enne käivitamist vajaduse korral `greet` väljakutse koos `403 insufficient_scope` -ga.
`registration-info` töötab endiselt ka juhul, kui kontrollitud märgis ei sisalda `tool:greet`.

SDK väljastab `resultType: "complete"` ja määrab vahemällu salvestatavate avastamisloendi/üksuste
tulemustele vaikeväärtuseks `ttlMs: 0`, `cacheScope: "private"`. See näidis reklaamib ainult tööriistu
: ressursse, viipasid, tellimusi ega MRTR-i toiminguid ei rakendata.
MRTR-i, selgesõnaliste olekuviidete, failisüsteemi isoleerimise ja päringupõhise logimise
juhiste saamiseks vaata [mooduli kontrollnimekirja](../../README.md#secure-the-current-request-model).

### Pärandmärkused

[Roots, Sampling, Logging ja DCR on aegunud, kuid neid pole eemaldatud](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Valikuline DCR-i abifunktsioon võrdleb registreerimismehhanisme; see ei luba
kasutada pärand-MCP-protokolli. Uute klientide puhul eelista CIMD-d või eelregistreerimist.

## Viited

- [MCP autoriseerimise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP kliendi registreerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP turvalisuse parimad tavad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScripti SDK v2 autoriseerimise juhend](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuthi dünaamiline kliendi registreerimine (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuthi kliendi ID metaandmete dokumendi kavand](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Tänuavaldus

Kõrvutamisega õpetamise lähenemisviis sai inspiratsiooni
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)-st. See
näidis on originaalne, teenusepakkujast sõltumatu teostus, mis on loodud ametliku
MCP TypeScripti SDK v2 abil selle õppekava jaoks.

## Mida õppisid

Kohalik server valideerib igal päringul märgiseid ja nõuab `tool:greet`
järgmist `greet`. CIMD ja DCR on kliendi tuvastamise või registreerimise viisid; kumbki neist ei
asenda märgise valideerimist ega ressursiserveri poolset autoriseerimist.

## Jätka õpiteekonda

**Eelmine:** [Turvalisuse õppetund](../../README.md) ja
[OAuthi õppetund](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Järgmine:** [Microsoft Entra turvalisus](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->