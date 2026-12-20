# CIMD autorizavimo pavyzdys

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Pasirenkama pažangi praktinė užduotis. Numatoma trukmė:** 60–120 minučių, neįskaitant paruošimo,
atsisiuntimų, teikėjo konfigūravimo ir debesijos išteklių parengimo. Pirmiausia atlikite
[saugumo pamoką](../../README.md), [paprastojo autentifikavimo](../../../03-GettingStarted/11-simple-auth/README.md),
ir [OAuth pamoką](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Šiai praktinei užduočiai reikia suderinamo išorinio autorizavimo teikėjo ir viešo
HTTPS galinio punkto; vietiniams testams jo nereikia.
Sąvokų [išplėstinės sąlygos](../../README.md#terms-for-the-advanced-references)
apibrėžia JWT, PKCE ir susijusias autorizavimo sąvokas.

Šiame TypeScript pavyzdyje palyginami du būdai, kuriais OAuth klientas gali gauti tapatybę
prieš pasiekdamas apsaugotą MCP serverį:

- **Kliento ID metaduomenų dokumentai (CIMD)** kaip stabilų HTTPS URL naudoja
  `client_id`. Tai yra pageidaujamas būdas klientams ir autorizavimo
  serveriams, tarp kurių anksčiau nebuvo užmegztas ryšys.
- **Dinaminė kliento registracija (DCR)** prašo autorizavimo serverio sugeneruoti
  nepermatomą kliento ID vykdymo metu. MCP `2026-07-28` palieka DCR tik atgaliniam
  suderinamumui.

Pavyzdyje naudojama stabili MCP TypeScript SDK v2 ir būsenos neturinti
MCP `2026-07-28` užklausų schema. Ji skirta išoriniam OAuth 2.1/OpenID
Connect autorizavimo serveriui, pavyzdžiui, Auth0. MCP serveris yra išteklių
serveris: jis tikrina prieigos žetonus, bet neautentifikuoja naudotojų ir neišduoda
žetonų.

**Tikslas:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript serverio/kliento/branduolys **2.4.0**, Node adapterio **2.1.2**, ir Express
adapterio **2.0.2**. Serveris atmeta senąjį srautą; testų klientai fiksuoja
versiją, o ne įjungia automatinį senosios versijos atsarginį naudojimą. Laikykitės
[autorizavimo reikalavimų](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [geriausios saugumo praktikos](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Mokymosi tikslai

Atlikę šią praktinę užduotį galėsite:

- Paaiškinti, kodėl naujiems MCP klientams teikiama pirmenybė CIMD, o ne DCR.
- Paskelbti galiojantį viešojo kliento CIMD dokumentą.
- Sukonfigūruoti MCP išteklių serverį OAuth aptikimui ir JWT tikrinimui.
- Išbandyti CIMD ir DCR su tuo pačiu MCP serveriu ir autorizavimo serveriu.
- Taikyti OAuth apimtį MCP įrankyje.
- Nustatyti, kokios atsakomybės tenka klientui, išteklių serveriui ir
  autorizavimo serveriui.

## Architektūra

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

Autorizavimo serveris pasirenka registracijos mechanizmą ir jį patikrina.
MCP serveris mato tik gautą patvirtintą `client_id` claim. HTTPS URL
su keliu atitinka CIMD identifikatoriaus formą; tai neįrodo, kad teikėjas
patikrino metaduomenų dokumentą. Nepermatomas ID nėra pakankamas DCR įrodymas, nes ir iš anksto
užregistruotas klientas gali naudoti nepermatomą ID; pasirenkamas
`DCR_CLIENT_ID_PREFIX` nustatymas pateikia teikėjui skirtą demonstracinę užuominą.

## Registracijos pirmenybės tvarka

MCP klientai, palaikantys visus mechanizmus, turėtų naudoti šią tvarką:

1. Naudokite iš anksto užregistruoto kliento informaciją, jei ji jau prieinama.
2. Naudokite CIMD, kai autorizavimo serveris skelbia
   `client_id_metadata_document_supported: true`.
3. DCR naudokite tik kaip atsarginį būdą, kai serveris skelbia
   `registration_endpoint`.
4. Paprašykite naudotojo iš anksto užregistruoto kliento informacijos, jei nė vienas iš pirmiau nurodytų būdų nėra
   prieinamas.

## Projekto struktūra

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

## Būtinosios sąlygos

- Node.js **26.14.0 LTS** arba naujesnė versija. Scenarijuose naudojami `--env-file` ir `--import`.
- OAuth 2.1/OpenID Connect autorizavimo serveris, palaikantis:
  - Autorizavimo kodo srautą su S256 PKCE.
  - OAuth Protected Resource Metadata ir Resource Indicators.
  - JWT prieigos žetonus ir JWKS galinį punktą.
  - CIMD ir DCR, jei norite palyginti seną atsarginį būdą.
- MCP Inspector **2.18.0** arba kitą aiškiai šiuolaikinį MCP `2026-07-28` klientą.
- Viešas HTTPS URL CIMD dokumentui. Praktinei užduočiai tinka kūrimo tunelis;
  produkcijoje naudokite stabilų domeną.

## Įdiegimas ir testavimas

Iš saugyklos šakninio katalogo pereikite į pavyzdžio katalogą:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell aplinkoje naudokite `cd 02-Security\samples\cimd-dcr-auth` vietoj to. Tada paleiskite:

```bash
npm ci
npm run build
npm test
```

Testuose naudojami trumpalaikiai vietiniai pasirašymo raktai, ciklinio ryšio testinis išdavėjas ir
ta pati HTTP programa bei JWT tikrintuvas kaip ir `npm start`. Jiems nereikia autorizavimo
serverio paskyros. Sėkmingai užbaigus testus, nė vienas testas nebūna nesėkmingas.
Testai apima:

- CIMD dokumento formą ir URL apribojimus.
- Teisingą URL ir nepermatomų kliento ID klasifikavimą.
- DCR užklausų ir atsakymų apdorojimą.
- Nesaugių DCR galinių punktų, kurie nėra skirti cikliniam ryšiui, atmetimą.
- JWT parašo, išdavėjo, auditorijos, galiojimo pabaigos, kliento ID ir apimties tikrinimą.
- Aptikimą ir abu įrankius per tikrą HTTP, be rankos paspaudimo ar seanso antraščių.
- `resultType`, privačios talpyklos užuominas, privalomas HTTP antraštes ir `-32022` klaidas.
- Host/Origin patikras, Bearer analizę, žetonų atmetimą ir HTTP `403` apimties išplėtimą.
- S256 autorizavimo kodo apsikeitimą pagal RFC 8707 `resource` ir pagal išdavėją indeksuotus
  prisijungimo duomenis naudojant oficialų SDK klientą. Bandomoji aplinka imituoja naudotojo sutikimą;
  tai nėra interaktyvi naršyklė ar tikro prisijungimo prie teikėjo testas.
- RFC 9207 patikras prieš apsikeitimą kodu, įskaitant pateiktą `iss` be
  skelbimo ir trūkstamą `iss` kai skelbiama, kad palaikoma.
- Naują registraciją pasirinkus kitą autorizavimo serverį.

Bandomoji aplinka negauna viešo CIMD URL ir neįgyvendina produkcinio
autorizavimo serverio. Viešo HTTPS dokumento priegloba, jūsų teikėjo sutikimo nuostatos,
CIMD tikrinimas, atnaujinimo žetonų politika ir valdymo skydelio konfigūracija vis dar turi būti
patikrinti rankiniu būdu.

### Inspector integravimas

Nustatykite `INSPECTOR_CLI` į įdiegto arba iš šaltinio sukurto Inspector
2.18.0 CLI įvesties failo absoliutųjį kelią, tada paleiskite:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Taip paleidžiamos izoliuotos ciklinio ryšio tarnybos, tikras Inspector su
`--transport http --protocol-era modern --connect-timeout 15000`, išvardijami
įrankiai, iškviečiami abu įrankiai su patikrintu testiniu JWT ir viskas išjungiama.
Jūsų išsaugota OAuth būsena nenaudojama.

## Autorizavimo serverio konfigūravimas

Tikslūs valdiklių pavadinimai skiriasi priklausomai nuo teikėjo. Sukonfigūruokite šias galimybes:

1. Sukurkite API arba išteklių serverį, kurio identifikatorius tiksliai sutampa su jūsų MCP
   URL, įskaitant `/mcp`, pavyzdžiui, `http://127.0.0.1:3001/mcp`.
2. Naudokite RS256 prieigos žetonus ir įtraukite `client_id` arba `azp` claim.
3. Pridėkite `tool:greet` leidimą arba apimtį.
4. Įjunkite viešųjų vietinių klientų autorizavimo kodo srautą su S256 PKCE.
5. Įjunkite Client ID Metadata Documents.
6. Tik palyginimui įjunkite Dynamic Client Registration.
7. Užtikrinkite, kad autorizavimo serverio metaduomenyse būtų skelbiama:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` kai įjungtas DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` kai atsakymuose
     įtrauktas RFC 9207 `iss`

### Auth0 pavyzdys

Naudodami Auth0 įjunkite Client ID Metadata Document Registration, OIDC Dynamic
Application Registration ir Resource Parameter suderinamumą. Sukurkite API,
kurio identifikatorius yra tikslus MCP URL, ir pridėkite `tool:greet` leidimą.
Leiskite bandomajam naudotojui ir trečiųjų šalių klientams prašyti šio leidimo.

Teikėjų valdymo skydeliai ir funkcijų prieinamumas laikui bėgant keičiasi. Prieš naudodami šiuos
nustatymus ne šioje praktinėje užduotyje, patikrinkite teikėjo dokumentaciją.

## Pavyzdžio konfigūravimas

Sukurkite `.env` iš pavyzdžio:

```powershell
Copy-Item .env.example .env
```

Su bash suderinamuose apvalkaluose:

```bash
cp .env.example .env
```

Nustatykite šias reikšmes:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Svarbi informacija:

- `AUTHORIZATION_SERVER_ISSUER` turi tiksliai sutapti su `issuer` aptiktais
  autorizavimo serverio metaduomenimis, įskaitant galinį pasvirąjį brūkšnį.
- `MCP_SERVER_URL` turi sutapti su prieigos žetono auditorija.
- `CLIENT_METADATA_URL` turi naudoti HTTPS, turėti ne šakninį kelią ir būti
  viešasis URL, kuriuo pateikiamas metaduomenų maršrutas. Užklausos eilutės ir fragmentai
  atmetami, kad maršrutas ir `client_id` išliktų identiški.
- `OAUTH_REDIRECT_URIS` yra kableliais atskirtas leidžiamų reikšmių sąrašas. Numatytoji reikšmė – MCP
  Inspector ciklinio ryšio atgalinio iškvietimo URL.
- `DCR_CLIENT_ID_PREFIX` yra pasirenkamas ir priklauso nuo teikėjo. Palikite jį tuščią, jei
  jūsų teikėjas neturi patikimo DCR prefikso.

## CIMD dokumento publikavimas

Paleiskite tunelį, kuris nukreipia viešą HTTPS kilmės adresą į `127.0.0.1:3001`.
Nustatykite `CLIENT_METADATA_URL` į šį kilmės adresą su pridėtu `/client-metadata.json`, tada paleiskite:

```bash
npm run build
npm start
```

Patikrinkite abu aptikimo dokumentus:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Būsenos galinis punktas grąžina `{"status":"ok"}`; metaduomenų galiniai punktai grąžina
JSON. Patikrinkite `client_id` kliento metaduomenyse ir išteklių identifikatorių
apsaugoto ištekliaus metaduomenyse pagal sukonfigūruotus URL.

Reikšmė, `client_id` grąžinama viešuoju HTTPS metaduomenų URL, turi baitas į baitą sutapti
su tuo URL. Autorizavimo serveris turi patikrinti dokumentą ir
jo peradresavimo URI prieš išduodamas žetoną.

> [!NOTE]
> Pavyzdyje kliento dokumentas ir MCP išteklių serveris talpinami viename procese,
> kad praktinė užduotis būtų paprastesnė. Produkcinėje aplinkoje MCP klientas pats valdo ir talpina savo CIMD
> dokumentą, nepriklausomai nuo išteklių serverio.

## CIMD ir DCR palyginimas

Paleiskite MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Pasirinkite Streamable HTTP ir prisijunkite prie `http://127.0.0.1:3001/mcp`.
Naudokite Inspector 2.18.0 su **šiuolaikiniu** protokolo režimu; nesirinkite automatinio
senojo atsarginio režimo. Jei registre dar nepaskelbta 2.18.0 versija, naudokite
[oficialų leidinio šaltinį](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
vietoj to, kad pasirinktumėte senesnę Inspector versiją.

### CIMD (Pageidaujamas būdas)

1. Įveskite viešąjį `CLIENT_METADATA_URL` kaip OAuth kliento ID.
2. Prašykite `tool:greet` ir visų jūsų teikėjo reikalaujamų tapatybės nustatymo apimčių.
3. Užbaikite prisijungimą ir sutikimą.
4. Iškvieskite `registration-info`. Jis pateikia `mechanism: "cimd"`.
5. Iškvieskite `greet` su `{"name":"Ada"}`. Kai naudojamas `tool:greet`, jo tekstinis rezultatas yra
   `Hello, Ada.` Be šios apimties serveris pateikia užklausos iššūkį.

### DCR (Atsarginis suderinamumo būdas)

1. Išvalykite Inspector išsaugotą OAuth būseną.
2. Palikite OAuth kliento ID tuščią, kad Inspector galėtų naudoti skelbiamą
   `registration_endpoint`.
3. Užbaikite prisijungimą ir sutikimą.
4. Iškvieskite `registration-info`.
5. Jei `DCR_CLIENT_ID_PREFIX` sutampa su teikėjo sugeneruotais ID, įrankis
   pateikia `mechanism: "dcr"`; kitu atveju teisingai pateikia
   `opaque-client-id`.

Registracijos užklausą taip pat galite tiesiogiai pademonstruoti:

```bash
npm run build
npm run register:dcr
```

Pagalbinė programa išveda grąžintą kliento ID, bet niekada neišveda kliento paslapties.
Bet kokią grąžintą paslaptį laikykite jautria informacija ir saugokite tinkamoje paslapčių saugykloje.

## Trikčių šalinimas

- **Trūksta aplinkos kintamojo:** Patikrinkite `.env` pagal `.env.example` ir
  paleiskite serverį iš naujo. Prašydami pagalbos nesidalykite žetonais ar paslaptimis.
- **Išdavėjo arba auditorijos neatitiktis:** Palyginkite tiksliai sukonfigūruotą išdavėją,
  įskaitant galinį pasvirąjį brūkšnį, su teikėjo metaduomenimis. Žetono auditorija
  turi sutapti su `MCP_SERVER_URL`, įskaitant `/mcp`.
- **Nepakankama apimtis:** Prašykite teikėjo išduoti `tool:greet` ir gaukite
  naują žetoną prieš iškviesdami `greet`.
- **CIMD negaunamas:** Patikrinkite, ar viešasis HTTPS metaduomenų URL yra
  pasiekiamas teikėjui ir tiksliai sutampa su jo grąžintu `client_id`.
  Teikėjų palaikymas ir sutikimo nuostatos skiriasi.
- **Inspector paketas nepasiekiamas:** Naudokite aukščiau pateiktą nuorodą į oficialų šaltinio leidinį
  ; vietinių testų rinkiniui Inspector nereikia.

Baigę sustabdykite serverį paspausdami Ctrl+C ir išjunkite kūrimo tunelį.

## Įrankiai

| Įrankis | Privaloma apimtis | Paskirtis |
| --- | --- | --- |
| `registration-info` | Patikrintas klientas | Pranešti kliento ID tipą |
| `greet` | `tool:greet` | Pademonstruoti kiekvieno įrankio autorizavimą |

## Saugumo pastabos

- Tikrinkite JWT parašus per autorizavimo serverio JWKS galinį punktą.
- Reikalaukite tikslaus išdavėjo ir auditorijos atitikimo.
- Reikalaukite galiojimo pabaigos ir kliento ID claim.
- Niekada nepriimkite žetono, išduoto kitam ištekliui.
- Niekada neperduokite MCP žetono tolesnės grandies API.
- Susiekite DCR prisijungimo duomenis su juos sukūrusiu išdavėju.
- Indeksuokite žetonus ir registracijas pagal išdavėją; iš naujo užregistruokite pakeitę
  autorizavimo serverius. Prieš apsikeisdami kodu, palyginkite bet kokią pateiktą
  `iss` reikšmę su išdavėju, užfiksuotu prieš peradresavimą, net jei ji nebuvo
  paskelbta. Atmeskite trūkstamą `iss` kai metaduomenyse skelbiama, kad ši funkcija palaikoma.
- Tikrinkite CIMD peradresavimo URI, tiksliai sutikrindami reikšmes.
- Taikykite SSRF apsaugos priemones, kai autorizavimo serveris gauna CIMD URL.
- Užtikrinkite išspręstų adresų ir peradresavimų politikos taikymą OAuth/CIMD užklausoms, ribokite
  atsakymų dydžius,/skirtąjį laiką ir apribokite išeinantį tinklo srautą. Ši vietinė laboratorija tikrina
  sukonfigūruotas galinių punktų schemas ir išdavėjo tapatybę, o ne bendrosios paskirties SSRF
  politiką, taikomą bet kokiems viešiesiems metaduomenims.
- Naudokite HTTPS autorizavimo ir metaduomenų galiniams punktams, esantiems už vietinio loopback ryšio ribų
  kūrimo aplinkoje.
- Nedarykite prielaidos apie DCR pagal nepermatomą kliento ID, nebent teikėjas dokumentuoja
  patikimą identifikatoriaus konvenciją.

## Dabartinė protokolo lygmens elgsena

Kiekvienoje užklausoje pateikiama rezervuota protokolo versija, kliento informacija ir galimybės
lauke `_meta`. HTTP taip pat reikalauja `MCP-Protocol-Version`, `Mcp-Method`,
ir `Mcp-Name` skirtą `tools/call`. SDK pateikia ir patikrina šiuos laukus.
Naudokite `server/discover`, o ne `initialize`; GET ir DELETE grąžina `405`.
Serveris patikrina `Host` ir, jei yra, `Origin`, patikrina kiekvieną JWT ir
pateikia iššūkį `greet` su `403 insufficient_scope` prieš iškvietimą, kai reikia.
`registration-info` vis tiek veikia su patvirtintu žetonu, kuriame nėra `tool:greet`.

SDK generuoja `resultType: "complete"` ir pagal numatytuosius nustatymus talpykloje saugomus aptikimo/sąrašo
rezultatus nustato į `ttlMs: 0`, `cacheScope: "private"`. Šiame pavyzdyje skelbiami tik įrankiai: ištekliai, raginimai, prenumeratos ir MRTR sąveikos neįgyvendintos.
Šiame pavyzdyje skelbiami tik įrankiai: ištekliai, raginimai, prenumeratos ir MRTR sąveikos neįgyvendintos.
MRTR atveju informacijos apie aiškias būsenos tvarkykles, failų sistemos izoliavimą ir kiekvienos užklausos žurnalų registravimą
rekomendacijas rasite [modulio kontroliniame sąraše](../../README.md#secure-the-current-request-model).

### Pasenusios funkcijos

[Roots, Sampling, Logging ir DCR yra nebenaudojami, bet nepašalinti](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Pasirinktinis DCR pagalbinis įrankis palygina registravimo mechanizmus; jis neįgalina
senojo MCP protokolo aptarnavimo. Naujiems klientams rinkitės CIMD arba išankstinę registraciją.

## Nuorodos

- [MCP autorizavimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP kliento registracija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP saugos geriausios praktikos](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 autorizavimo vadovas](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth dinaminė kliento registracija (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth kliento ID metaduomenų dokumento projektas](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Padėka

Mokymo metodą, kuriame abu variantai pateikiami greta, įkvėpė
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Šis
pavyzdys yra originalus, nuo teikėjo nepriklausomas įgyvendinimas, sukurtas naudojant oficialų
MCP TypeScript SDK v2 šiai mokymo programai.

## Ką išmokote

Vietinis serveris tikrina žetonus kiekvienoje užklausoje ir reikalauja `tool:greet`
skirto `greet`. CIMD ir DCR yra kliento identifikavimo arba registravimo būdai; nė vienas iš jų
nepakeičia išteklių serverio atliekamo žetonų tikrinimo ar autorizavimo.

## Tęskite mokymąsi

**Ankstesnė:** [saugos pamoka](../../README.md) ir
[OAuth pamoka](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Kita:** [Microsoft Entra sauga](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->