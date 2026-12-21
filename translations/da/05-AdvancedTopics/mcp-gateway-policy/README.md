# Gatewaypolitik: godkend den anmodning, som en gateway faktisk videresender

> Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mange MCP-installationer placerer en gateway foran serveren. Gatewayen dirigerer,
hastighedsbegrænser og godkender trafik, ofte uden at fortolke JSON. Siden
2026-07-28 kopierer HTTP-klienter JSON-RPC-metoden, værktøjs- eller ressourcenavnet,
og udvalgte værktøjsargumenter ind i HTTP-headere, så gateways kan gøre dette
effektivt. Disse headere er påstande fra klienten, ikke fakta. I dette lab
bygger du en gateway, der beviser, at headerne stemmer overens med brødteksten, godkender
tokenet og derefter autoriserer ud fra tokenet og den brødtekst, den videresender, aldrig ud fra
en header alene.

Tænk på receptionen i en kontorbygning. Dit besøgsbadge siger »3. sal,
møde med Sam«. Vagten kontrollerer, at badget stemmer med reservationen i
besøgsloggen, kontrollerer dit ID-kort og træffer en afgørelse ud fra reservationen og ID-
kortet. Et badge, der ikke stemmer overens med reservationen, sender dig tilbage til receptionen,
og et badge alene åbner aldrig en dør.

## Læringsmål

- Kontrollér `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, og `Mcp-Param-*`
  i forhold til JSON-RPC-brødteksten, og afvis uoverensstemmelser med HTTP 400 og `-32020`.
- Annotér et ikke-hemmeligt værktøjsargument med `x-mcp-header`, og genkend de
  annoteringer, som specifikationen forbyder.
- Hold godkendelse (signatur, udsteder, målgruppe, udløb) adskilt fra
  autorisation (scopes), og bevis, at projicerede headere aldrig giver adgang.
- Returnér en `403 insufficient_scope` udfordring, og gennemfør derefter en afgrænset step-up, der
  anmoder om foreningen af scopes og håndterer en bruger, der afslår.
- Medfør W3C `traceparent`, `tracestate`, og `baggage` på tværs af MCP-hoppen til en
  downstream-udbyder, og fjern følsom ballast undervejs.
- Gentag en skrivehandling, hvis svar gik tabt, med et nyt request-id og samme
  operationsnøgle, så skrivehandlingen kun udføres én gang.

## Forudsætninger

Gennemfør [OAuth-beskyttet MCP-hilsen](../mcp-oauth2-demo/README.md),
[Dirigér MCP-værktøjsanmodninger](../mcp-routing/README.md), og
[Tilstandsløse anmodninger og eksplicitte handles](../../03-GettingStarted/17-stateless-core/README.md).
Eksemplet [CIMD-godkendelse](../../02-Security/samples/cimd-dcr-auth/README.md)
introducerer header- og RFC 9207-kontrollerne, som dette lab bygger videre på.

| Sprog | Køretid | Fastlåst SDK | Vejledning |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` og `@modelcontextprotocol/client` 2.4.0 | [TypeScript-løsning](solution/typescript/README.md) |

Du behøver ikke et cloud-abonnement, en rigtig identitetsudbyder eller produktions-
legitimationsoplysninger. Alt kører på `127.0.0.1` med en lokal udsteder, hvis signerings-
nøgle med vilje er offentlig, så genbrug den aldrig. Azure API Management-politikken
sidst i denne lektion er et valgfrit, uprøvet tillægsarbejde.

## Sådan forløber anmodningen

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Hver løsning består af de samme fire dele:

| Del | Python | TypeScript | Hvad den gør |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validerer, godkender, autoriserer, registrerer et span og videresender præcis de bytes, den kontrollerede. |
| MCP-server | `server.py` | `src/server.ts` | Eksponerer `get_forecast(region)` og `book_slot(operation_key, region, slot)`, kontrollerer scopes igen og kalder udbyderen. |
| Værtsklient | `client.py` | `src/client.ts` | Spejler headere, optrapper scopes, viderefører sporingskontekst og gentager sikkert anmodninger, hvis svar gik tabt. |
| Lab-udsteder | `tokens.py` | `src/tokens.ts` | Udsteder og verificerer HS256-tokens og udfører et falsk samtykke- og kodeudvekslingsforløb. |

## Kør labbet

Fra [`solution/python`](solution/python/README.md), installér det fastlåste SDK og
kør værtsklienten. Den starter udbyderen, MCP-serveren og gatewayen
på ledige loopback-porte.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Forventet output:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Output | Hvad det viser |
| --- | --- |
| `tools/list` | Ingen af værktøjerne er udelukket, så begge `x-mcp-header` annoteringer er gyldige. |
| `same_trace` | Serverens span deler værtens sporings-id. |
| `provider hop` | Værten sendte `tenant=contoso,user.email=alice@example.com`. Kun det tilladte `tenant` medlem nåede frem til udbyderen. |
| `step-up consent` | Tokenet havde `forecast:read`. Udfordringen `book_slot` bad om `slots:book`, og klienten anmodede om foreningen af begge. |
| `book_slot` | Gatewayen droppede det første svar, efter at reservationen var gennemført. Gentagelsen brugte et nyt request-id og samme operationsnøgle, så lageret afspillede reservationen igen i stedet for at oprette en til. |

TypeScript-løsningen indeholder kun tests. Fra
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kontrollér routingheadere i forhold til brødteksten

En Streamable HTTP-klient sender disse headere med hver POST. En gateway kan
læse dem uden at fortolke JSON, så den skal først bevise, at de er sande.

| Header | Kilde i brødtekst | Påkrævet ved |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Hver anmodning |
| `Mcp-Method` | `method` | Hver anmodning |
| `Mcp-Name` | `params.name` | `tools/call` og `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

En metode, der ikke angiver noget, såsom `tools/list` eller `server/discover`, har ingen
`Mcp-Name`, og gatewayen accepterer den:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Start med en gyldig anmodning, ændr én ting, og gatewayen afviser den
før noget videresendes. Dette er de samme negative tilfælde, som
[sikkerhedseksemplet i 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
sender til sin server:

| Ændring af en gyldig anmodning | Resultat | Python-test |
| --- | --- | --- |
| Fjern `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Send `Mcp-Method: tools/list` med en `tools/call` brødtekst | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Send `tools/call` uden `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Send `resources/read` med `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Fjern `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Send `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` med `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Den gyldige `tools/list` anmodning ovenfor uden `Mcp-Name`er
`test_tools_list_without_mcp_name_passes`.

For `resources/read`, `Mcp-Name` indeholder URI'en, for eksempel
`Mcp-Name: forecast://regions`. En værdi, der ikke kan overføres som almindelig ASCII, bruger
det `=?base64?...?=` sentinel, og gatewayen afkoder den, før den sammenligner.

Gatewayen udfører sine kontroller i en fast rækkefølge, og hver fejl stopper
anmodningen, før noget videresendes:

1. Afvis en browser- `Origin` (403), en ikke-JSON-brødtekst (415)eller en brødtekst større end
   64 KB (413).
2. Godkend bearer-tokenet (401).
3. Fortolk én JSON-RPC-anmodning (`-32700` eller `-32600`).
4. Afvis en gentaget routingheader, en manglende `MCP-Protocol-Version`
   (`-32020`)eller en version, som gatewayen ikke understøtter (`-32022`).
5. Kontrollér `Mcp-Method` og `Mcp-Name` i forhold til brødteksten (`-32020`).
6. Slå værktøjet eller metoden op i gatewaypolitikken. Alt, der ikke er angivet, får
   403 `access_denied`.
7. Kontrollér hver `Mcp-Param-*` header i forhold til værktøjsargumenterne (`-32020`).
8. Kontrollér scopes (403 `insufficient_scope`).
9. Registrér et gateway-span, og videresend de validerede bytes.

En header, der ikke stemmer overens med brødteksten, giver HTTP 400 og en JSON-RPC-fejl,
for eksempel:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Spejl et ikke-hemmeligt argument med `Mcp-Param-Region`

En server kan bede klienter om at kopiere et værktøjsargument til en `Mcp-Param-{Name}`
header. Prognoseregionen er ikke hemmelig, så Python-serveren annoterer den:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` returnerer derefter dette egenskabsskema, og klienten sender
`Mcp-Param-Region: north` med hvert kald:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Specifikationen gør en annotering ugyldig, hvis dens værdi er tom, ikke er
et RFC 9110-token eller gentager en anden annotering uden forskel på store og små bogstaver. Den er
også ugyldig på en `number`, `object`eller `array` parameter eller på en egenskab
der nås via `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
eller `$ref`. Klienter skal udelade et værktøj med en ugyldig annotering fra deres
værktøjsliste. Python-SDK'et går videre og nægter at registrere værktøjet.

> [!IMPORTANT]
> Proxyer, load balancere og logfiler kan se headerværdier. Annotér aldrig en
> adgangskode, API-nøgle, token eller personoplysninger. Specifikationen siger, at servere
> **BØR IKKE** gøre dette.

Gatewayen videresender også en `Mcp-Param-*` header, som den ikke genkender, sådan som
specifikationen kræver, men denne header ændrer aldrig en politikbeslutning.

## Godkend, og autorisér derefter ud fra brødteksten

Gatewayen udfører to separate kontroller, og en test dækker hver fejl for sig.
for sig.

**Godkendelse** besvarer spørgsmålet »Hvem kalder?« Gatewayen verificerer
signaturen, `iss`, `aud`og `exp`. Et token fra en anden udsteder fejler, selv
når det indeholder alle scopes, og et token udstedt til en anden ressource fejler
fordi målgruppen skal være URL'en til denne gateway. Begge giver 401 `invalid_token`.
En anmodning uden token giver 401 uden fejlkode, plus `scope` og
`resource_metadata` så klienten ved, hvor den skal begynde:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorisation** besvarer spørgsmålet »Må denne kalder gøre det, brødteksten anmoder om?« Gatewayen
læser værktøjsnavnet fra brødteksten (efter at have bekræftet, at headerne stemmer overens med det) og
slår det krævede scope op. `slots:admin` medfører `slots:book`, fordi
servere skal tage højde for scope-hierarkier. Et manglende scope giver én enkelt
udfordring, der angiver alle de scopes, handlingen kræver:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projicerede headere giver aldrig autorisation. En anmodning, hvis headere angiver
`get_forecast` , mens brødteksten kalder `book_slot` fejler headerkontrollen, før
nogen scopelogik køres. Kalders identitet kommer kun fra tokenets `sub`
claim. Gatewayen ignorerer `clientInfo` og videresender kun en tilladelsesliste over
headere, så en header som `X-User: admin` når aldrig frem til serveren.

MCP-serveren validerer det samme token igen og kontrollerer scopes på ny, så en anmodning
der omgår gatewayen, stadig ikke kan gøre mere, end tokenet tillader. Når
serveren kalder udbyderen, bruger den sin egen legitimationsoplysning, aldrig brugerens token.

## Optrap, når et scope mangler

Når værten modtager `403 insufficient_scope`, gør den følgende:

1. Læser `scope` fra udfordringen.
2. Anmoder om foreningen af de scopes, den tidligere bad om, og de udfordrede
   scopes. I Python gør `union_scopes()` fra `mcp.client.auth.utils` dette.
3. Gennemfører samtykke. Lab-udstederen kalder en samtykkecallback, som en test kan indstille
   til at godkende, afslå eller kun give nogle scopes.
4. Validerer `iss` i autorisationssvaret i forhold til den registrerede udsteder
   før den indløser koden (RFC 9207).
5. Forsøger den oprindelige anmodning igen én gang med det nye token og et nyt anmodnings-id.

Klienten tillader ét trinvis autorisationsløft for hver server og handling. Hvis brugeren
afslår, udløser klienten `StepUpDeclined`, beholder sit eksisterende token og
beder ikke igen om tilladelse til den pågældende handling. Kald, som det gamle token allerede
tillod, fortsætter med at virke. Hvis udstederen kun giver tilladelse til nogle af scopes, mislykkes forsøget igen,
og klienten stopper i stedet for at gå i ring.

> [!NOTE]
> Labudstederen har ikke browseromdirigering, PKCE, discovery eller klient
> registrering. Den viser kun samtykke-, union-, `iss`og genforsøgslogikken. Brug
> det [autorisationseksempel med CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> eller en rigtig identitetsudbyder til hele autorisationskodeforløbet.

## Før et spor videre gennem MCP-hoppen

Værten indsætter W3C-sporkontekst i anmodningens `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Hvert hop starter et underspan med samme spor-id og et nyt span-id:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Gatewayens og serverens spans er søskende, fordi gatewayen videresender
brødteksten uændret, så `_meta.traceparent` henviser stadig til værtens span. Hvis gatewayen skulle være serverens
overordnede span, skulle den omskrive den brødtekst, som den netop har
valideret.

På udbyderhoppen sender serveren sporet i standard-HTTP-headere. Den
videresender `tracestate` kun når `traceparent` er parset, og den beholder kun
tilladte baggage-nøgler. Den fjerner semikolonseparerede medlemsegenskaber,
fordi nøglelisten ikke tillader disse egenskaber. Det fjerner
`user.email` både som et separat medlem og som en egenskab på `tenant`. En fejlformet
`traceparent` får ikke kaldet til at mislykkes. Serveren starter et nyt spor og fjerner
`tracestate`, som W3C Trace Context kræver.

## Forsøg igen efter et tabt svar uden en ekstra sideeffekt

Den 2026-07-28 går den igangværende anmodning tabt på grund af en ødelagt svarstrøm. Der er
ingen `Last-Event-ID` genafspilning. Klienten skal sende anmodningen igen med et nyt
anmodnings-id, så din applikation skal gøre genforsøget sikkert.

Testgatewayen videresender et `book_slot` kald, lader bookingen blive gennemført og
returnerer derefter en tom hændelsesstrøm. Klienten modtager intet svar og udløser
`ResponseLost`. Derefter sender den de samme argumenter, herunder den samme
`operation_key`, med et nyt JSON-RPC-id. Bookinglageret bruger kaldende part
og handlingsnøgle som nøgle, så det returnerer den første booking med `replayed: true`
i stedet for at foretage en ny booking. En tilhørende test viser, at en ny nøgle ville foretage
to bookinger, og en anden viser, at genbrug af en nøgle med andre argumenter mislykkes.

> [!TIP]
> Generér handlingsnøglen én gang for hver brugerhensigt, før det første
> forsøg, og genbrug den ved hvert genforsøg af den pågældende hensigt.

## Normative krav og praksis i labben

| Regel | Niveau | Kilde | Dokumentation fra labben |
| --- | --- | --- | --- |
| Send `Mcp-Method` på hver anmodning og `Mcp-Name` på `tools/call`, `resources/read`, og `prompts/get` | OBLIGATORISK | [Standardanmodningsheadere](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routingtest |
| Afvis en manglende eller uoverensstemmende routingheader med 400 og `-32020` | SKAL | [Servervalidering](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routingtest |
| Et mellemled, der bygger på spejlede headere, afviser en manglende eller ældre version | BØR | [Servervalidering](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versionstest |
| Servere kan annotere parametre; klienter spejler dem og fjerner værktøjer med ugyldige annotationer | KAN / SKAL | [Tilpassede headere fra værktøjsparametre](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` test |
| Annotér ikke følsomme parametre | BØR IKKE | [Værktøjer: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` er den eneste annoterede værdi |
| Validér headerværdier i forhold til brødteksten; videresend ukendte `Mcp-Param-*` headere | SKAL | [Serveradfærd for tilpassede headere](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` test |
| Validér `Origin` headeren, og afvis en ugyldig header med 403 | SKAL | [Sikkerhed og slutpunkt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Oprindelsestest |
| Validér tokenets målgruppe; returnér 401 for et ugyldigt eller udløbet token | SKAL | [Tokenhåndtering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Autentificeringstest |
| Videregiv ikke klientens token til en upstream-API | MÅ IKKE | [Sikkerhedsovervejelser](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test af udbyderlegitimationsoplysninger |
| Returnér 403 med `insufficient_scope`, `scope`og `resource_metadata`, hvor alle nødvendige scopes angives i én udfordring | BØR | [Fejl om utilstrækkeligt scope under kørsel](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scopetest |
| Tag højde for scope-hierarkier | SKAL | [Forløb for trinvis autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Anmod om unionen af scopes, forsøg højst et par gange, og hold styr på forsøgene | BØR | [Forløb for trinvis autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Test af trinvis autorisation |
| Validér et angivet `iss` før koden indløses | SKAL | [Validering af autorisationssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207-test |
| Når angivet, `traceparent`, `tracestate`og `baggage` følg W3C-formaterne | SKAL | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Sporingstest |
| Send en anmodning igen fra en ødelagt strøm med et nyt anmodnings-id | SKAL | [Punkt 9 i ændringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Test af tabte svar |
| Afvis ukendte værktøjer, tillad videresendte headere via en tilladelsesliste, filtrér baggage, og brug en handlingsnøgle | Praksis | Denne lab | Alle testgrupper |

## Knyt kontrollerne til Azure API Management (valgfrit)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) skitserer de samme kontroller som en Azure API
Management-politik, efter
[Konfigurér APIM-grænsen](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Den bruger `validate-jwt` til autentificering, parser brødteksten med
`preserveContent: true`, sammenligner `Mcp-Method`, `Mcp-Name`og
`Mcp-Param-Region` med brødteksten, kontrollerer scopes fra det validerede token og
videresender anmodningen med `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` er et uprøvet valgfrit element. Det blev ikke implementeret eller kørt. Afprøv
> det i en ikke-produktionsinstans af API Management, før du stoler på det. Testene i
> Python og TypeScript er referenceadfærden.

## SDK-forskelle, du vil bemærke

- **Ugyldige annotationer:** Python udløser `InvalidSignature` når du registrerer
  værktøjet. TypeScript 2.4.0 logger en advarsel og registrerer det alligevel, så
  TypeScript-testen kontrollerer gatewayens egen annotationsscanner.
- **Routingkontroller:** Pythons `classify_inbound_request()` kontrollerer `Mcp-Name`.
  TypeScript SDK holder sine kontroller af tilstedeværelse og navn interne, så
  `src/gateway.ts` udfører den dem selv.
- **Udfordring ved manglende token:** Begge labgateways sender ingen fejlkode, når
  tokenet mangler, som RFC 6750 afsnit 3.1 anbefaler. TypeScript SDK'ets egne
  egne `requireBearerAuth` tilføjer `invalid_token`.
- **Topologi:** Python kører gatewayen, serveren og udbyderen som tre
  loopback-lyttere. TypeScript kører kun gatewayen på loopback og kalder
  serveren og udbyderen i processen.

## Verificér adfærden

Python har 44 test i `test_gateway.py`, og TypeScript har 27 test i
`test/gateway.test.ts`. De er offline og bruger midlertidige loopback-porte.

| Kriterium | Python-test | TypeScript-test |
| --- | --- | --- |
| En gyldig anmodning uden `Mcp-Name` består | `test_tools_list_without_mcp_name_passes` | "værktøjs/liste uden Mcp-Name består" |
| `Mcp-Name` er URI'en på `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Ikke porteret |
| Manglende eller uoverensstemmende `Mcp-Method` giver 400 og `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "manglende Mcp-Method afvises med 400 og -32020", "Mcp-Method, der ikke stemmer overens med brødteksten, afvises" |
| Manglende eller uoverensstemmende `Mcp-Name` afvises og videresendes ikke | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name, der ikke stemmer overens med brødteksten, afvises og videresendes ikke", "et værktøjs/kald uden Mcp-Name afvises og videresendes ikke" |
| Protokolversionen kontrolleres | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "manglende protokolversion giver -32020, og en ældre version giver -32022" |
| Gentagne headere, `Origin`og GET afvises | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "en gentaget routingheader afvises" |
| En gyldig `Mcp-Param-Region` annotation spejles og valideres | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "det angivne skema indeholder x-mcp-header, og SDK-klienten spejler den" |
| En ugyldig annotation afvises | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "gyldige og ugyldige x-mcp-header-annotationer" |
| En header/uoverensstemmelse med brødteksten eller en manglende `Mcp-Param` header afvises | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "en Region-header, der ikke stemmer overens med brødteksten, afvises og videresendes ikke", "en manglende Region-header afvises" |
| En ukendt `Mcp-Param` header videresendes og giver ingen tilladelser | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Ikke porteret |
| Autentificering: manglende token, udsteder, målgruppe, udløbstid, signatur | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "et manglende token giver 401 med ressourcemetadata og ingen fejlkode", "et token fra den forkerte udsteder giver 401, selv med alle scopes", "et token til en anden ressource giver 401", "et udløbet token giver 401" |
| Autorisation: scopes, holdt adskilt fra udstederen | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "et manglende scope giver 403 insufficient_scope med det scope, der skal anmodes om" |
| Projicerede headere og `clientInfo` giver ikke autorisation | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "projicerede headere giver ikke autorisation: headere angiver et tilladt værktøj, mens brødteksten angiver et andet", "identiteten bestemmes af tokenet, ikke af clientInfo eller en header" |
| Serveren kontrollerer scopes igen | `test_server_rechecks_scope_when_gateway_bypassed` | "serveren kontrollerer scopes igen, når gatewayen omgås" |
| Trinvis autorisation: udfordring, samtykke, union, ét genforsøg | `test_step_up_challenge_consent_union_and_single_retry` | "udfordring, samtykke, union af scopes og ét genforsøg" |
| Afslag på trinvis autorisation bevarer den eksisterende adgang og går ikke i ring | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "et afslag bevarer den eksisterende adgang og går ikke i ring" |
| Genforsøg ved trinvis autorisation er begrænsede | `test_step_up_bounded_when_issuer_grants_subset` | "genforsøg er begrænsede, når udstederen kun giver tilladelse til et undersæt" |
| RFC 9207 `iss` kontrolleres før kodeudvekslingen | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: et forkert eller manglende iss standser forløbet før tokenudvekslingen" |
| Samme spor-id og korrekte overordnede links til udbyderen | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "samme spor-id, nye span-id'er, tracestate bevaret, følsom baggage fjernet" |
| `tracestate` bevaret, følsom baggage fjernet, brugerens token ikke videresendt | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "samme spor-id, nye span-id'er, tracestate bevaret, følsom baggage fjernet" |
| En fejlformet `traceparent` starter et nyt spor | `test_malformed_traceparent_starts_new_trace_not_rejected` | "en fejlformet traceparent starter et nyt spor i stedet for at få kaldet til at mislykkes" |
| Tabt svar: nyt id, samme nøgle, én sideeffekt, ingen `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "nyt anmodnings-id, samme handlingsnøgle, én booking" |
| Et mistet svar, når der ikke er flere forsøg tilbage, udløser `ResponseLost` | `test_fresh_key_retry_would_double_book` | "et mistet svar vises som ResponseLost, når der ikke er flere forsøg tilbage" |
| En ny nøgle opretter en reservation to gange, og en genbrugt nøgle med nye argumenter fejler | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Ikke porteret |
| Det dokumenterede demooutput stemmer overens | `test_documented_demo_output` | Ikke relevant |

## Hvad dette lab ikke dækker

- En rigtig identitetsudbyder, browseromdirigeringer, PKCE, opdagelse af autorisationsservere,
  klientregistrering og opdateringstokener.
- Et OpenTelemetry-SDK og en eksportør. Labbet registrerer spans i hukommelsen, så test
  kan kontrollere dem.
- Svarcaching ved gatewayen. Kontrollér hvert resultats `cacheScope` før en
  delt mellemliggende cache gemmer det.
- Tasks-udvidelsen, hastighedsbegrænsning og nøglehåndtering til produktion.

## Kildeproveniens

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, og
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (afviser en ugyldig `x-mcp-header` ved registrering) og
  `src/mcp/client/auth/utils.py` (`union_scopes` og
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) og
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Labbet følger mønstrene fra `02-Security/samples/cimd-dcr-auth` i dette
  repository uden at ændre det.
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  og den [ændringslog fra 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), og
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Gå tilbage til [lektionerne om avancerede emner](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->