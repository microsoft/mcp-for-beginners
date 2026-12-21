# Sampuli ya uidhinishaji wa CIMD

Somo hili linahusu [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Maabara ya hiari ya kiwango cha juu. Muda unaokadiriwa:** dakika 60–120, bila kujumuisha usanidi,
upakuaji, usanidi wa mtoa huduma na utoaji wa rasilimali za wingu. Kamilisha
[somo la usalama](../../README.md), [somo la uthibitishaji rahisi](../../../03-GettingStarted/11-simple-auth/README.md),
na [somo la OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) kwanza.
Maabara hii inahitaji mtoa huduma wa nje wa uidhinishaji anayelingana na anwani ya umma ya
HTTPS; majaribio ya ndani hayahitaji hivyo.
Maneno ya [kiwango cha juu](../../README.md#terms-for-the-advanced-references)
yanafafanua JWT, PKCE na dhana zinazohusiana na uidhinishaji.

Sampuli hii ya TypeScript inalinganisha njia mbili ambazo mteja wa OAuth anaweza kutumia kupata utambulisho
kabla ya kufikia seva ya MCP iliyolindwa:

- **Hati za Metadata za Kitambulisho cha Mteja (CIMD)** hutumia URL thabiti ya HTTPS kama
  `client_id`. Hii ndiyo njia inayopendelewa kwa wateja na seva za uidhinishaji
  ambazo hazina uhusiano wa awali.
- **Usajili Dinamiki wa Mteja (DCR)** huomba seva ya uidhinishaji itoe
  kitambulisho cha mteja kisichoeleweka wakati wa utekelezaji. MCP `2026-07-28` inaendelea kutumia DCR kwa ajili ya
  uendanifu wa nyuma pekee.

Sampuli hutumia MCP TypeScript SDK v2 thabiti na isiyotumia hali ya
MCP `2026-07-28` maombi. Imeundwa kwa seva ya uidhinishaji ya nje ya OAuth 2.1/OpenID
Connect kama Auth0. Seva ya MCP ni seva ya rasilimali: huthibitisha tokeni za ufikiaji lakini haiwathibitishi watumiaji wala kutoa
tokeni.
Seva

**Inalenga:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
seva ya TypeScript/mteja/msingi **2.4.0**, adapta ya Node **2.1.2**, na adapta ya
Express **2.0.2**. Seva hukataa trafiki ya zamani; wateja wa majaribio hufunga
marekebisho badala ya kuwezesha urejeshaji wa kiotomatiki kwa toleo la zamani. Fuata
[mahitaji ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [mbinu bora za usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Malengo ya Kujifunza

Ukikamilisha sampuli hii, utaweza:

- Kueleza kwa nini CIMD inapendelewa kuliko DCR kwa wateja wapya wa MCP.
- Kuchapisha hati halali ya CIMD kwa mteja asilia wa umma.
- Kusanidi seva ya rasilimali ya MCP kwa ugunduzi wa OAuth na uthibitishaji wa JWT.
- Kujaribu CIMD na DCR kwa seva ileile ya MCP na seva ileile ya uidhinishaji.
- Kutekeleza wigo wa OAuth ndani ya zana ya MCP.
- Kutambua majukumu ya mteja, seva ya rasilimali na seva ya
  uidhinishaji.

## Muundo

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

Seva ya uidhinishaji huchagua na kuthibitisha njia ya usajili.
Seva ya MCP huona tu `client_id` dai lililothibitishwa. URL ya HTTPS
yenye njia ina muundo wa kitambulisho cha CIMD; haithibitishi kwamba mtoa huduma
alithibitisha hati ya metadata. Kitambulisho kisichoeleweka hakitoshi kuthibitisha DCR kwa sababu mteja aliyesajiliwa awali anaweza pia kutumia kitambulisho kisichoeleweka; mpangilio wa
hiari
`DCR_CLIENT_ID_PREFIX` hutoa kidokezo mahususi cha onyesho cha mtoa huduma.

## Kipaumbele cha Usajili

Wateja wa MCP wanaotumia njia zote wanapaswa kufuata mpangilio huu:

1. Tumia taarifa za mteja zilizosajiliwa awali ikiwa tayari zinapatikana.
2. Tumia CIMD wakati seva ya uidhinishaji inapotangaza
   `client_id_metadata_document_supported: true`.
3. Tumia DCR kama njia mbadala tu wakati seva inapotangaza
   `registration_endpoint`.
4. Mwombe mtumiaji taarifa za mteja aliyesajiliwa awali ikiwa hakuna kati ya yaliyo hapo juu
   yanayopatikana.

## Muundo wa Mradi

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

## Mahitaji ya Awali

- Node.js **26.14.0 LTS** au toleo jipya zaidi. Hati hutumia `--env-file` na `--import`.
- Seva ya uidhinishaji ya OAuth 2.1/OpenID Connect inayotumia:
  - Mtiririko wa msimbo wa uidhinishaji wenye PKCE ya S256.
  - Metadata ya Rasilimali Iliyolindwa ya OAuth na Viashiria vya Rasilimali.
  - Tokeni za ufikiaji za JWT na mwisho wa JWKS.
  - CIMD, pamoja na DCR ikiwa ungependa kulinganisha njia mbadala ya zamani.
- MCP Inspector **2.18.0** au mteja mwingine wa MCP wa kisasa `2026-07-28` waziwazi.
- URL ya umma ya HTTPS ya hati ya CIMD. Handaki la ukuzaji linafaa
  kwa maabara; tumia kikoa thabiti katika mazingira ya uzalishaji.

## Sakinisha na Ujaribu

Kutoka kwenye mzizi wa hazina, nenda kwenye saraka ya sampuli:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Katika PowerShell, tumia `cd 02-Security\samples\cimd-dcr-auth` badala yake. Kisha endesha:

```bash
npm ci
npm run build
npm test
```

Majaribio hutumia funguo za ndani za muda za kutia sahihi, mtoaji wa majaribio wa loopback na
programu ileile ya HTTP na kithibitishaji cha JWT kinachotumiwa na `npm start`. Hayahitaji akaunti ya seva ya
uidhinishaji. Uendeshaji uliofanikiwa hukamilika bila majaribio yaliyoshindwa.
Majaribio yanahusu:

- Muundo wa hati ya CIMD na masharti ya URL.
- Uainishaji sahihi wa URL na vitambulisho vya mteja visivyoeleweka.
- Ushughulikiaji wa maombi na majibu ya DCR.
- Kukataa ncha za DCR zisizo salama ambazo si za loopback.
- Uthibitishaji wa sahihi ya JWT, mtoaji, hadhira, muda wa kuisha, kitambulisho cha mteja na wigo.
- Ugunduzi na zana zote mbili kupitia HTTP halisi, bila vichwa vya handshake au session.
- `resultType`vidokezo vya akiba ya faragha, vichwa vya HTTP vinavyohitajika na `-32022` makosa.
- Ukaguzi wa/Host/Origin, uchanganuzi wa Bearer, kukataa tokeni na HTTP `403` kwa ajili ya hatua ya juu ya wigo.
- Kubadilishana msimbo wa uidhinishaji wa S256 kwa kutumia RFC 8707 `resource` na vitambulisho vinavyohusishwa na mtoaji
  kwa kutumia mteja rasmi wa SDK. Kifaa cha majaribio huiga ridhaa ya mtumiaji;
  hili si jaribio la kuingia kwa kivinjari shirikishi au kwa mtoa huduma halisi.
- Ukaguzi wa RFC 9207 kabla ya kubadilishana msimbo, ikijumuisha `iss` iliyopo bila
  tangazo na `iss` isiyokuwepo wakati uwezo umetangazwa.
- Usajili mpya baada ya kuchagua seva tofauti ya uidhinishaji.

Kifaa cha majaribio hakipakui URL ya CIMD ya umma wala kutekeleza seva ya uidhinishaji ya
uzalishaji. Ukaribishaji wa hati ya HTTPS ya umma na ridhaa ya mtoa huduma wako,
uthibitishaji wa CIMD, sera ya tokeni ya kuonyesha upya na usanidi wa dashibodi bado
vinahitaji uthibitishaji wa mikono.

### Muunganisho wa Inspector

Weka `INSPECTOR_CLI` kuwa njia kamili ya ingizo ya CLI ya Inspector iliyosakinishwa au iliyojengwa kutoka chanzo
2.18.0, kisha endesha:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Hii huanzisha huduma za loopback zilizotengwa, huendesha Inspector halisi kwa kutumia
`--transport http --protocol-era modern --connect-timeout 15000`, huorodhesha
zana, huita zana zote mbili kwa JWT ya majaribio iliyothibitishwa na huzima kila kitu.
Haitumii hali yako ya OAuth iliyohifadhiwa.

## Sanidi Seva ya Uidhinishaji

Majina halisi ya vidhibiti hutofautiana kulingana na mtoa huduma. Sanidi uwezo huu:

1. Unda seva ya API au rasilimali ambayo kitambulisho chake kinalingana kabisa na URL yako ya MCP,
   ikijumuisha `/mcp`, kwa mfano `http://127.0.0.1:3001/mcp`.
2. Tumia tokeni za ufikiaji za RS256 na ujumuishe dai la `client_id` au `azp` .
3. Ongeza ruhusa au wigo wa `tool:greet` .
4. Washa mtiririko wa msimbo wa uidhinishaji wenye PKCE ya S256 kwa wateja asilia wa umma.
5. Washa Usajili wa Hati za Metadata za Kitambulisho cha Mteja.
6. Washa Usajili Dinamiki wa Mteja kwa ajili ya ulinganisho pekee.
7. Hakikisha metadata ya seva ya uidhinishaji inatangaza:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` wakati DCR imewashwa
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` wakati majibu
     yanajumuisha RFC 9207 `iss`

### Mfano wa Auth0

Kwa Auth0, washa Usajili wa Hati za Metadata za Kitambulisho cha Mteja, Usajili Dinamiki wa
Programu za OIDC na uoanifu wa Kigezo cha Rasilimali. Unda API
ambayo kitambulisho chake ni URL halisi ya MCP na uongeze `tool:greet` ruhusa.
Ruhusu mtumiaji wa majaribio na wateja wengine waombe ruhusa hiyo.

Dashibodi za watoa huduma na upatikanaji wa vipengele hubadilika kadiri muda unavyopita. Angalia
hati za mtoa huduma kabla ya kutumia mipangilio hii nje ya maabara hii.

## Sanidi Sampuli

Unda `.env` kutoka kwenye mfano:

```powershell
Copy-Item .env.example .env
```

Katika makasha yanayooana na bash:

```bash
cp .env.example .env
```

Weka thamani hizi:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Maelezo muhimu:

- `AUTHORIZATION_SERVER_ISSUER` lazima ilingane kabisa na `issuer` katika metadata ya seva ya uidhinishaji
  , ikijumuisha kufyeka kwa mwisho ikiwa ipo.
- `MCP_SERVER_URL` lazima ilingane na hadhira ya tokeni ya ufikiaji.
- `CLIENT_METADATA_URL` lazima itumie HTTPS, iwe na njia isiyo ya mzizi na iwe
  URL ya umma inayotoa njia ya metadata. Mifuatano ya hoja na vipande vya URL
  huk拒wa ili njia na `client_id` vibaki vilevile.
- `OAUTH_REDIRECT_URIS` ni orodha ya kuruhusu iliyotenganishwa kwa koma. Chaguomsingi ni callback ya loopback ya
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` ni ya hiari na mahususi kwa mtoa huduma. Iache tupu ikiwa
  mtoa huduma wako hana kiambishi awali cha DCR kinachotegemeka.

## Chapisha Hati ya CIMD

Anzisha handaki linaloelekeza asili yake ya HTTPS ya umma kwenda `127.0.0.1:3001`.
Weka `CLIENT_METADATA_URL` kuwa asili hiyo pamoja na `/client-metadata.json`, kisha endesha:

```bash
npm run build
npm start
```

Thibitisha hati zote mbili za ugunduzi:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Ncha ya afya hurejesha `{"status":"ok"}`; ncha za metadata hurejesha
JSON. Kagua `client_id` katika metadata ya mteja na kitambulisho cha rasilimali
katika metadata ya rasilimali iliyolindwa dhidi ya URL ulizosanidi.

Thamani ya `client_id` inayorejeshwa na URL ya metadata ya HTTPS ya umma lazima ilingane nayo
kikamilifu, baiti kwa baiti. Seva ya uidhinishaji lazima ithibitishe hati na
URI yake ya uelekezaji upya kabla ya kutoa tokeni.

> [!NOTE]
> Sampuli inakaribisha hati ya mteja na seva ya rasilimali ya MCP katika mchakato mmoja
> ili kurahisisha maabara. Katika uzalishaji, mteja wa MCP anamiliki na kukaribisha hati yake ya CIMD
> kwa kujitegemea na seva ya rasilimali.

## Linganisha CIMD na DCR

Anzisha MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Tumia Streamable HTTP na uunganishe kwa `http://127.0.0.1:3001/mcp`.
Tumia Inspector 2.18.0 katika **hali ya** itifaki ya kisasa; usichague urejeshaji wa kiotomatiki kwa toleo
la zamani. Ikiwa sajili haijachapisha 2.18.0, tumia
[chanzo rasmi cha toleo](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
badala ya kutumia Inspector ya zamani.

### CIMD (Inayopendelewa)

1. Weka ya umma `CLIENT_METADATA_URL` kama Kitambulisho cha Mteja cha OAuth.
2. Omba `tool:greet` pamoja na wigo wowote wa utambulisho unaohitajika na mtoa huduma wako.
3. Kamilisha kuingia na kutoa ridhaa.
4. Iite `registration-info`. Huripoti `mechanism: "cimd"`.
5. Iite `greet` kwa kutumia `{"name":"Ada"}`. Kwa kutumia `tool:greet`, matokeo yake ya maandishi ni
   `Hello, Ada.` Bila wigo huo, seva hupinga ombi badala yake.

### DCR (Njia Mbadala ya Uoanifu)

1. Futa hali ya OAuth iliyohifadhiwa na Inspector.
2. Acha Kitambulisho cha Mteja cha OAuth wazi ili Inspector iweze kutumia
   `registration_endpoint`.
3. Kamilisha kuingia na kutoa ridhaa.
4. Iite `registration-info`.
5. Ikiwa `DCR_CLIENT_ID_PREFIX` inalingana na vitambulisho vilivyotengenezwa na mtoa huduma, zana
   huripoti `mechanism: "dcr"`; la sivyo huripoti kwa usahihi
   `opaque-client-id`.

Unaweza pia kuonyesha ombi la usajili moja kwa moja:

```bash
npm run build
npm run register:dcr
```

Kisaidizi huonyesha kitambulisho cha mteja kilichorejeshwa lakini hakiwahi kuonyesha siri ya mteja.
Chukulia siri yoyote iliyorejeshwa kuwa nyeti na uihifadhi katika hifadhi sahihi ya siri.

## Utatuzi wa Matatizo

- **Kigezo cha mazingira kinakosekana:** Angalia `.env` dhidi ya `.env.example` na uanzishe upya seva. Usishiriki tokeni au siri unapoomba msaada.
  Kutolingana kwa mtoaji au hadhira
- **Linganisha mtoaji aliyesanidiwa kikamilifu,:** pamoja na kufyeka kwa mwisho ikiwa ipo, na metadata ya mtoa huduma. Hadhira ya tokeni
  lazima ilingane na
  , ikijumuisha `MCP_SERVER_URL`Wigo hautoshi `/mcp`.
- **Omba:** kutoka kwa mtoa huduma na upate tokeni `tool:greet` mpya kabla ya kuita
  CIMD haijapakuliwa `greet`.
- **Thibitisha kwamba URL ya metadata ya HTTPS ya umma:** inafikiwa na mtoa huduma na inalingana kabisa na thamani yake iliyorejeshwa ya
  . Usaidizi na mipangilio ya ridhaa ya mtoa huduma hutofautiana. `client_id`.
  Kifurushi cha Inspector hakipatikani
- **Tumia toleo rasmi la chanzo lililounganishwa:** hapo juu; seti ya majaribio ya ndani haihitaji Inspector.
  Simamisha seva kwa Ctrl+C na usimamishe handaki la ukuzaji ukimaliza.

Zana

## Zana

| Wigo unaohitajika | Lengo | Mteja aliyethibitishwa |
| --- | --- | --- |
| `registration-info` | Ripoti aina ya kitambulisho cha mteja | Onyesha uidhinishaji kwa kila zana |
| `greet` | `tool:greet` | Vidokezo vya Usalama |

## Thibitisha sahihi za JWT kupitia ncha ya JWKS ya seva ya uidhinishaji.

- Hitaji ulinganifu kamili wa mtoaji na hadhira.
- Hitaji madai ya muda wa kuisha na kitambulisho cha mteja.
- Usikubali kamwe tokeni iliyotolewa kwa rasilimali tofauti.
- Usipitishie kamwe tokeni ya MCP kwa API ya hatua inayofuata.
- Funga vitambulisho vya DCR kwa mtoaji aliyezitoa.
- Weka tokeni na usajili kwa kutumia mtoaji kama ufunguo; sajili upya unapobadilisha
- seva za uidhinishaji. Kabla ya kubadilisha msimbo, linganisha
  thamani yoyote iliyopo kikamilifu na mtoaji aliyerekodiwa kabla ya kuelekeza upya, hata kama haikuwa
  `iss` imetangazwa. Kataa thamani
  inayokosekana `iss` wakati metadata inatangaza usaidizi.
- Thibitisha URI za uelekezaji upya za CIMD kwa kulinganisha sahihi kabisa.
- Tumia vidhibiti vya SSRF wakati seva ya uidhinishaji inapochukua URL za CIMD.
- Tekeleza sera ya anwani zilizotatuliwa na uelekezaji upya kwa OAuth/uchukuaji wa CIMD wenye mipaka
  ukubwa wa majibu/muda wa kusubiri na vizuizi vya trafiki ya mtandao inayotoka. Maabara hii ya ndani hukagua
  skimu za vituo vya mwisho zilizosanidiwa na utambulisho wa mtoaji, wala si sera ya jumla ya SSRF
  kwa metadata yoyote ya umma.
- Tumia HTTPS kwa vituo vya mwisho vya uidhinishaji na metadata vilivyo nje ya loopback
  ya uendelezaji.
- Usihitimishe kuwa kuna DCR kutokana na kitambulisho cha mteja kisichoeleweka isipokuwa mtoa huduma aandike
  utaratibu wa kuaminika wa vitambulishi.

## Tabia ya sasa ya itifaki kwenye waya

Kila ombi hubeba toleo la itifaki lililotengwa, maelezo ya mteja na uwezo
katika `_meta`. HTTP pia inahitaji `MCP-Protocol-Version`, `Mcp-Method`,
na `Mcp-Name` kwa `tools/call`. SDK hutoa na kuthibitisha sehemu hizi.
Tumia `server/discover`, si `initialize`; GET na DELETE hurejesha `405`.
Seva huthibitisha `Host` na `Origin`ikiwa ipo, huthibitisha kila JWT, na
hutoa changamoto kwa `greet` kwa kutumia `403 insufficient_scope` kabla ya kuitisha inapohitajika.
`registration-info` bado hufanya kazi ikiwa na tokeni iliyothibitishwa isiyo na `tool:greet`.

SDK hutoa `resultType: "complete"` na huweka chaguomsingi za ugunduzi unaoweza kuhifadhiwa kwenye akiba kwa matokeo ya/orodha
kuwa `ttlMs: 0`, `cacheScope: "private"`. Mfano huu hutangaza zana
pekee: rasilimali, vidokezi, usajili, au mwingiliano wa MRTR haujatekelezwa.
Kwa mwongozo kuhusu MRTR, vidhibiti vya hali vilivyo wazi, utengaji wa mfumo wa faili na ukataji kumbukumbu kwa kila ombi,
tazama [orodha hakiki ya moduli](../../README.md#secure-the-current-request-model).

### Maelezo ya zamani

[Roots, Sampling, Logging, na DCR zimeacha kutumika, lakini hazijaondolewa](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Kisaidizi cha hiari cha DCR hulinganisha mbinu za usajili; hakiwezeshi
utoaji wa itifaki ya zamani ya MCP. Kwa wateja wapya, pendelea CIMD au usajili wa mapema.

## Marejeleo

- [Vipimo vya uidhinishaji vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Usajili wa mteja wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Mbinu bora za usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Mwongozo wa uidhinishaji wa MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Usajili wa Mteja wa OAuth wa Kihamasa (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Rasimu ya Hati ya Metadata ya Kitambulisho cha Mteja wa OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Shukrani

Mbinu ya ufundishaji ya kulinganisha sambamba ilichochewa na
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Mfano huu
ni utekelezaji asilia usiofungamana na mtoa huduma, uliojengwa kwa kutumia
MCP TypeScript SDK v2 rasmi kwa ajili ya mtaala huu.

## Ulichojifunza

Seva ya ndani huthibitisha tokeni katika kila ombi na huhitaji `tool:greet`
kwa `greet`. CIMD na DCR ni njia za kutambua au kusajili mteja; hakuna mojawapo
inayochukua nafasi ya uthibitishaji wa tokeni au uidhinishaji unaofanywa na seva ya rasilimali.

## Endelea na safari yako

**Iliyotangulia:** [Somo la usalama](../../README.md) na
[Somo la OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Linalofuata:** [Usalama wa Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->