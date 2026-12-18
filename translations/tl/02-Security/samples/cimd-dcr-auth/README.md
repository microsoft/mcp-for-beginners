# Halimbawa ng awtorisasyon ng CIMD

Nakatuon ang araling ito sa [Espesipikasyon ng MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Opsyonal na mas masulong na lab. Tinatayang oras:** 60–120 minuto, hindi kasama ang pagse-set up,
mga download, pag-configure sa provider, at paglalaan ng mga cloud resource. Kumpletuhin ang
[aralin sa seguridad](../../README.md), [simpleng pagpapatotoo](../../../03-GettingStarted/11-simple-auth/README.md),
at [aralin sa OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) muna.
Nangangailangan ang lab na ito ng katugmang panlabas na provider ng awtorisasyon at pampublikong
HTTPS endpoint; hindi ito kailangan ng mga lokal na pagsubok.
Ang [mga mas masulong na termino](../../README.md#terms-for-the-advanced-references)
ay nagbibigay-kahulugan sa JWT, PKCE, at mga kaugnay na konsepto ng awtorisasyon.

Ang halimbawang TypeScript na ito ay naghahambing ng dalawang paraan kung paano makakakuha ang isang OAuth client ng pagkakakilanlan
bago maka-access sa isang protektadong MCP server:

- **Client ID Metadata Documents (CIMD)** ay gumagamit ng matatag na HTTPS URL bilang
  `client_id`. Ito ang mas ginustong mekanismo para sa mga kliyente at mga authorization
  server na walang pre-existing na ugnayan.
- **Dynamic Client Registration (DCR)** ay humihiling sa authorization server na gumawa ng
  opaque na client ID sa oras ng pagpapatakbo. Pinapanatili ng MCP `2026-07-28` ang DCR
  para sa backward compatibility lamang.

Gumagamit ang halimbawa ng stable na MCP TypeScript SDK v2 at ng stateless
MCP `2026-07-28` na modelo ng request. Dinisenyo ito para sa isang panlabas na OAuth 2.1/OpenID
Connect na server ng awtorisasyon gaya ng Auth0. Ang MCP server ay isang resource
server: bine-validate nito ang mga access token pero hindi nito ina-authenticate ang mga user o nag-iisyu ng
mga token.

**Target:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
server ng TypeScript/kliyente/core **2.4.0**, adapter ng Node **2.1.2**, at Express
adapter **2.0.2**. Tinatanggihan ng server ang legacy na trapiko; itinatakda ng mga test client ang
rebisyon sa halip na paganahin ang awtomatikong fallback para sa legacy. Sundin ang
[mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at [pinakamahuhusay na kagawian sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng halimbawang ito, magagawa mong:

- Ipaliwanag kung bakit mas pinipili ang CIMD kaysa sa DCR para sa mga bagong MCP client.
- Maglathala ng isang valid na dokumento ng CIMD para sa isang pampublikong native na client.
- I-configure ang isang MCP resource server para sa OAuth discovery at JWT validation.
- Subukan ang CIMD at DCR gamit ang parehong MCP server at authorization server.
- Ipataw ang isang OAuth scope sa loob ng isang MCP tool.
- Tukuyin kung alin sa mga responsibilidad ang para sa client, resource server, at
  authorization server.

## Arkitektura

```mermaid
flowchart LR
    Client[MCP Inspektor o kliyente]
    CIMD[Dokumento ng metadata ng HTTPS kliyente]
    AS[OAuth na server ng awtorisasyon]
    MCP[MCP na server ng pinagkukunan]

    Client -->|CIMD: URL client_id| AS
    AS -->|kunin at i-validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token at kahilingan ng MCP| MCP
    MCP -->|tuklasin ang mga susi at i-validate ang token| AS
```

Pinipili at bine-verify ng authorization server ang mekanismo ng pagpaparehistro.
Nakikita lamang ng MCP server ang nagresultang beripikadong `client_id` claim. Ang isang HTTPS URL
na may path ay may anyo ng CIMD identifier; hindi nito pinatutunayang ang provider
ay nag-validate ng metadata document. Hindi sapat ang isang opaque ID upang patunayang DCR ito dahil ang isang
paunang nakarehistrong kliyente ay maaari ring gumamit ng opaque ID; ang opsyonal na
`DCR_CLIENT_ID_PREFIX` setting ay nagbibigay ng pahiwatig para sa demo na partikular sa provider.

## Prayoridad sa Pagpaparehistro

Dapat gamitin ng mga MCP client na sumusuporta sa lahat ng mekanismo ang ganitong ayos:

1. Gamitin ang pre-registered client information kapag ito ay mayroon na.
2. Gamitin ang CIMD kapag ang authorization server ay nag-aanunsyo ng
   `client_id_metadata_document_supported: true`.
3. Gamitin ang DCR bilang fallback lamang kapag ang server ay nag-aanunsyo ng
   `registration_endpoint`.
4. Tanungin ang gumagamit para sa pre-registered client information kapag wala sa mga nasa itaas ang
   magagamit.

## Layout ng Proyekto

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

## Mga Kinakailangan

- Node.js **26.14.0 LTS** o mas bago. Ginagamit ng mga script ang `--env-file` at `--import`.
- Isang OAuth 2.1/OpenID Connect authorization server na sumusuporta sa:
  - Authorization code flow na may S256 PKCE.
  - OAuth Protected Resource Metadata at Resource Indicators.
  - Mga JWT access token at isang JWKS endpoint.
  - CIMD, kasama ang DCR kung gusto mong ikumpara ang legacy fallback.
- MCP Inspector **2.18.0** o isa pang tahasang modernong MCP `2026-07-28` client.
- Isang pampublikong HTTPS URL para sa dokumento ng CIMD. Ang development tunnel ay angkop
  para sa lab; gumamit ng matatag na domain sa production.

## I-install at Subukan

Mula sa root ng repository, pumasok sa direktoryo ng sample:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Sa PowerShell, gamitin ang `cd 02-Security\samples\cimd-dcr-auth` sa halip. Pagkatapos, patakbuhin:

```bash
npm ci
npm run build
npm test
```

Gumagamit ang mga test ng mga panandaliang lokal na signing key, isang loopback test issuer, at
ng parehong HTTP application at JWT verifier na ginagamit ng `npm start`. Hindi nila kailangan ng
account sa authorization server. Matagumpay na natatapos ang run nang walang nabigong test.
Sinasaklaw ng mga test ang:

- Hugis ng dokumentong CIMD at mga limitasyon sa URL.
- Tapat na pag-uuri sa mga URL at opaque na client ID.
- Pangangasiwa sa mga kahilingan at tugon ng DCR.
- Pagtanggi sa mga hindi ligtas na DCR endpoint na hindi loopback.
- Pagpapatunay sa lagda ng JWT, issuer, audience, expiration, client ID, at scope.
- Discovery at ang parehong tool sa totoong HTTP, nang walang mga header ng handshake o session.
- `resultType`, mga pribadong pahiwatig para sa cache, mga kinakailangang HTTP header, at `-32022` mga error.
- Host/Mga pagsusuri sa Origin, pag-parse ng Bearer, pagtanggi sa token, at HTTP `403` pagtaas ng scope.
- Pagpapalitan ng authorization code gamit ang S256 at `resource` na nakatali sa issuer
  mga kredensyal gamit ang opisyal na SDK client. Ginagaya ng fixture ang pahintulot ng user;
  hindi ito pagsubok ng interactive na browser o pag-sign in sa totoong provider.
- Mga pagsusuri sa RFC 9207 bago ang pagpapalitan ng code, kabilang ang isang naroroong `iss` nang walang
  abiso at isang nawawalang `iss` kapag inaanunsyo ang suporta.
- Bagong pagpaparehistro matapos pumili ng ibang authorization server.

Hindi kumukuha ang fixture ng pampublikong CIMD URL o nagpapatupad ng production
authorization server. Kailangan pa ring manu-manong beripikahin ang pagho-host ng pampublikong HTTPS document at ang pahintulot ng iyong provider,
pagpapatunay ng CIMD, patakaran sa refresh-token, at configuration ng dashboard
sa pamamagitan ng manu-manong beripikasyon.

### Pagsasama ng Inspector

Itakda `INSPECTOR_CLI` sa ganap na path ng isang naka-install o binuo mula sa source na Inspector
2.18.0 CLI entry point, pagkatapos ay patakbuhin:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Sinisimulan nito ang mga nakahiwalay na loopback service, pinapatakbo ang aktuwal na Inspector gamit ang
`--transport http --protocol-era modern --connect-timeout 15000`, inililista ang mga
tool, tinatawag ang parehong tool gamit ang beripikadong test JWT, at isinasara ang lahat.
Hindi nito ginagamit ang naka-save mong OAuth state.

## I-configure ang Authorization Server

Nag-iiba ang eksaktong mga pangalan ng kontrol ayon sa provider. I-configure ang mga kakayahan na ito:

1. Gumawa ng API o resource server na ang identifier ay eksaktong tumutugma sa iyong MCP
   URL, kabilang ang `/mcp`, halimbawa `http://127.0.0.1:3001/mcp`.
2. Gumamit ng mga RS256 access token at magsama ng `client_id` o `azp` claim.
3. Idagdag ang `tool:greet` pahintulot o saklaw.
4. Paganahin ang daloy ng authorization code na may S256 PKCE para sa mga pampublikong native client.
5. Paganahin ang Client ID Metadata Documents.
6. Para sa paghahambing lamang, paganahin ang Dynamic Client Registration.
7. Tiyaking inaanunsyo ng metadata ng authorization server ang:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` kapag pinagana ang DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` kapag ang mga tugon
     ay may kasamang RFC 9207 `iss`

### Halimbawa mula sa Auth0

Para sa Auth0, paganahin ang Client ID Metadata Document Registration, OIDC Dynamic
Application Registration, at Resource Parameter compatibility. Gumawa ng API
na may identifier na eksaktong MCP URL at idagdag ang `tool:greet` permiso.
Pahintulutan ang test user at third-party clients na humiling ng permisong iyon.

Nagbabago ang mga dashboard ng provider at availability ng feature sa paglipas ng panahon. Suriin ang
dokumentasyon ng provider bago gamitin ang mga setting na ito sa labas ng lab na ito.

## I-configure ang Halimbawa

Gumawa ng `.env` mula sa halimbawa:

```powershell
Copy-Item .env.example .env
```

Sa mga bash-compatible na shell:

```bash
cp .env.example .env
```

Itakda ang mga halagang ito:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Mahahalagang detalye:

- `AUTHORIZATION_SERVER_ISSUER` ay dapat eksaktong tumugma sa `issuer` sa natuklasang
  metadata ng authorization server, kabilang ang anumang trailing slash.
- `MCP_SERVER_URL` ay dapat tumugma sa audience ng access token.
- `CLIENT_METADATA_URL` ay dapat gumamit ng HTTPS, maglaman ng non-root na path, at maging ang
  pampublikong URL na naghahain ng metadata route. Tinanggihan ang query strings at fragments
  upang manatiling pareho ang ruta at `client_id`.
- `OAUTH_REDIRECT_URIS` ay isang comma-separated na allowlist. Ang default ay ang MCP
  Inspector loopback callback.
- Ang `DCR_CLIENT_ID_PREFIX` ay opsyonal at naka-specify sa provider. Iwan itong blangko kapag
  ang iyong provider ay walang maaasahang DCR prefix.

## Ilathala ang Dokumento ng CIMD

Simulan ang isang tunnel na nagtutulak ng pampublikong HTTPS origin nito sa `127.0.0.1:3001`.
Itakda ang `CLIENT_METADATA_URL` sa origin na iyon kasama ang `/client-metadata.json`, pagkatapos patakbuhin:

```bash
npm run build
npm start
```

Suriin ang parehong discovery documents:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Ibinabalik ng health endpoint ang `{"status":"ok"}`; ibinabalik naman ng mga metadata endpoint ang
JSON. Suriin ang `client_id` sa metadata ng client at ang identifier ng resource
sa metadata ng protected resource, at ihambing ang mga ito sa iyong mga naka-configure na URL.

Ang `client_id` na ibinalik ng pampublikong HTTPS metadata URL ay dapat byte-for-byte
kapareho ng URL na iyon. Dapat suriin ng authorization server ang dokumento at
ang redirect URI bago mag-isyu ng token.

> [!NOTE]
> Naghahost ang halimbawa ng client document at MCP resource server sa isang proseso
> upang panatilihing maliit ang lab. Sa produksyon, ang MCP client ang may-ari at naghahost ng sarili nitong CIMD
> dokumento nang hiwalay mula sa resource server.

## Ihambing ang CIMD at DCR

Simulan ang MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Gamitin ang Streamable HTTP at kumonekta sa `http://127.0.0.1:3001/mcp`.
Gamitin ang Inspector 2.18.0 sa **moderno** na mode ng protocol; huwag piliin ang awtomatikong
legacy fallback. Kung hindi pa nailalathala ng registry ang 2.18.0, gamitin ang
[opisyal na pinagmulan ng release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
sa halip na palitan ito ng mas lumang Inspector.

### CIMD (Pinipili)

1. Ilagay ang pampublikong `CLIENT_METADATA_URL` bilang OAuth Client ID.
2. Humiling ng `tool:greet` kasama ang anumang identity scope na kailangan ng iyong provider.
3. Kumpletuhin ang pag-sign in at pagbibigay ng pahintulot.
4. Tumawag sa `registration-info`. Iniuulat nito `mechanism: "cimd"`.
5. Tumawag sa `greet` gamit ang `{"name":"Ada"}`. Gamit ang `tool:greet`, ang text result nito ay
   `Hello, Ada.` Kung wala ang scope na iyon, sa halip ay hinahamon ng server ang request.

### DCR (Compatibility Fallback)

1. I-clear ang na-save na estado ng OAuth ng Inspector.
2. Iwanang walang laman ang OAuth Client ID upang magamit ng Inspector ang inihayag na
   `registration_endpoint`.
3. Kumpletuhin ang pag-sign-in at pahintulot.
4. Tawagan ang `registration-info`.
5. Kung tumutugma ang `DCR_CLIENT_ID_PREFIX` sa mga ID na ginawa ng provider, iniulat ng tool
   ang `mechanism: "dcr"`; kung hindi, tama nitong iniulat ang
   `opaque-client-id`.

Maaari mo ring ipakita nang direkta ang kahilingan sa pagpaparehistro:

```bash
npm run build
npm run register:dcr
```

Ipinapakita ng helper ang ibinalik na client ID ngunit hindi kailanman nagpi-print ng client secret.
Tratuhin ang anumang ibinalik na secret bilang sensitibo at itago ito sa tamang secret store.

## Paglutas ng mga problema

- **Nawawalang variable ng environment:** Suriin `.env` ayon sa `.env.example` at
  i-restart ang server. Huwag magbahagi ng mga token o lihim na impormasyon kapag humihingi ng tulong.
- **Hindi tugma ang issuer o audience:** Ihambing nang eksakto ang naka-configure na issuer,
  kasama ang panghuling slash, sa metadata ng provider. Ang audience ng token
  ay dapat tumugma `MCP_SERVER_URL`, kasama ang `/mcp`.
- **Hindi sapat ang scope:** Humiling `tool:greet` sa provider at kumuha ng
  bagong token bago tumawag `greet`.
- **Hindi kinukuha ang CIMD:** Tiyaking naa-access ng provider ang pampublikong HTTPS metadata URL at
  eksaktong tumutugma ito sa ibinalik nitong `client_id`.
  Nagkakaiba-iba ang suporta ng provider at mga setting ng pahintulot.
- **Hindi available ang Inspector package:** Gamitin ang opisyal na source release na naka-link
  sa itaas; hindi kailangan ng Inspector ang lokal na test suite.

Kapag tapos na, ihinto ang server sa pamamagitan ng Ctrl+C at ihinto ang development tunnel.

## Mga Tool

| Tool | Kinakailangang saklaw | Layunin |
| --- | --- | --- |
| `registration-info` | Pinatunayan na client | Iulat ang uri ng client ID |
| `greet` | `tool:greet` | Ipakita ang per-tool na awtorisasyon |

## Mga Tala sa Seguridad

- I-validate ang mga lagda ng JWT sa pamamagitan ng JWKS endpoint ng authorization server.
- Tiyaking eksaktong nagtutugma ang issuer at audience.
- Tiyaking may mga claim na expiration at client ID.
- Huwag tumanggap kailanman ng token na inilabas para sa ibang resource.
- Huwag kailanman ipasa ang MCP token sa downstream API.
- Panatilihing nakatali ang mga kredensyal ng DCR sa issuer na gumawa sa mga ito.
- I-key ang mga token at registration ayon sa issuer; mag-register muli kapag nagpapalit ng
  mga authorization server. Bago magpalit ng code, ihambing ang anumang naroroon
  `iss` nang eksakto sa issuer na naitala bago mag-redirect, kahit hindi ito
  inihayag. Tanggihan ang nawawalang `iss` issuer kapag ipinahihiwatig ng metadata na sinusuportahan ito.
- I-validate ang mga redirect URI ng CIMD gamit ang eksaktong pagtutugma.
- Magpatupad ng mga kontrol laban sa SSRF kapag kumukuha ang isang authorization server ng mga CIMD URL.
- Ipatupad ang patakaran sa nalutas na address at pag-redirect para sa mga pagkuha ng/CIMD, pati ang mga limitasyon sa
  laki ng tugon,/timeout, at paghihigpit sa papalabas na trapiko sa network. Sinusuri ng lokal na lab na ito ang
  mga naka-configure na scheme ng endpoint at pagkakakilanlan ng issuer, hindi ang pangkalahatang patakaran laban sa SSRF
  para sa di-makatwirang pampublikong metadata.
- Gumamit ng HTTPS para sa mga endpoint ng authorization at metadata sa labas ng loopback
  na development environment.
- Huwag ipagpalagay na DCR ito batay sa isang opaque na client ID maliban kung nagdodokumento ang provider ng isang
  mapagkakatiwalaang kumbensyon sa mga identifier.

## Kasalukuyang gawi ng wire

Bawat kahilingan ay may dalang nakalaang bersyon ng protocol, impormasyon ng kliyente, at mga kakayahan
sa `_meta`. Nangangailangan din ang HTTP ng `MCP-Protocol-Version`, `Mcp-Method`,
at `Mcp-Name` para sa `tools/call`. Ibinibigay at bine-validate ng SDK ang mga field na ito.
Gamitin ang `server/discover`, hindi `initialize`; ibinabalik ng GET at DELETE ang `405`.
Bine-validate ng server ang `Host` at ang naroroon `Origin`, bine-verify ang bawat JWT, at
hinahamon ang `greet` gamit ang `403 insufficient_scope` bago ang pagtawag kapag kinakailangan.
`registration-info` ay gumagana pa rin gamit ang na-verify na token na walang `tool:greet`.

Naglalabas ang SDK ng `resultType: "complete"` at itinatakda bilang default ang pagtuklas na maaaring i-cache/listahan
ang mga resulta sa `ttlMs: 0`, `cacheScope: "private"`. Ipinapakita ng halimbawang ito ang mga tool
lamang: walang resource, prompt, subscription, o interaksiyon sa MRTR na ipinatupad.
Para sa MRTR, mga tahasang state handle, paghihiwalay ng filesystem, at pag-log sa bawat kahilingan
na gabay, tingnan ang [checklist ng module](../../README.md#secure-the-current-request-model).

### Mga lumang tala

[Hindi na inirerekomenda ang Roots, Sampling, Logging, at DCR, ngunit hindi inalis](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Inihahambing ng opsyonal na DCR helper ang mga mekanismo ng pagpaparehistro; hindi nito pinapagana ang
paghahatid ng legacy MCP protocol. Mas piliin ang CIMD o paunang pagpaparehistro para sa mga bagong client.

## Mga Sanggunian

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 authorization guide](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Pasasalamat

Ang magkatabing paraan ng pagtuturo ay hango sa
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Ang
sample na ito ay isang orihinal, neutral sa provider na implementasyon na ginawa gamit ang opisyal na
MCP TypeScript SDK v2 para sa kurikulum na ito.

## Ang mga natutuhan mo

Sinusuri ng lokal na server ang mga token sa bawat kahilingan at nangangailangan ng `tool:greet`
para sa `greet`. Mga paraan ang CIMD at DCR upang tukuyin o irehistro ang isang kliyente; wala sa mga ito ang
pumapalit sa pagpapatunay ng token o pagpapahintulot ng resource server.

## Ipagpatuloy ang iyong paglalakbay

**Nakaraan:** [Aralin sa seguridad](../../README.md) at
[Aralin sa OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Susunod:** [Seguridad ng Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->