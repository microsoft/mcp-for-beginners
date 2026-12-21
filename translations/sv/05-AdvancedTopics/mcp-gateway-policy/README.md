# Gatewaypolicy: auktorisera begäran som gatewayen faktiskt vidarebefordrar

> Den här lektionen är avsedd för [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Många MCP-installationer placerar en gateway framför servern. Gatewayen dirigerar
trafik, begränsar hastigheten och auktoriserar den, ofta utan att tolka JSON. Sedan
2026-07-28 kopierar HTTP-klienter JSON-RPC-metoden, verktygs- eller resursnamnet
och valda verktygsargument till HTTP-huvuden, så att gatewayar kan göra detta
effektivt. Dessa huvuden är påståenden från klienten, inte fakta. I den här labben
bygger du en gateway som bevisar att huvudena stämmer överens med innehållet, autentiserar
token och auktoriserar sedan utifrån token och innehållet som den vidarebefordrar, aldrig enbart från
ett huvud.

Tänk dig receptionen i en kontorsbyggnad. Ditt besöksmärke säger ”Våning 3,
möte med Sam.” Vakten kontrollerar att märket stämmer med bokningen i
besöksloggen, kontrollerar din legitimation och fattar ett beslut utifrån bokningen och
legitimationen. Ett märke som inte stämmer med bokningen skickar dig tillbaka till receptionen,
och ett märke öppnar aldrig en dörr på egen hand.

## Lärandemål

- Kontrollera `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`och `Mcp-Param-*`
  mot JSON-RPC-innehållet och avvisa avvikelser med HTTP 400 och `-32020`.
- Annotera ett icke-hemligt verktygsargument med `x-mcp-header`och känna igen
  annoteringarna som specifikationen förbjuder.
- Håll autentisering (signatur, utfärdare, målgrupp, förfallodatum) åtskild från
  auktorisering (omfång)och visa att projicerade huvuden aldrig ger åtkomst.
- Returnera en `403 insufficient_scope` utmaning och utför sedan en begränsad stegvis åtkomsthöjning som
  begär unionen av omfången och hanterar en användare som tackar nej.
- För vidare W3C `traceparent`, `tracestate`och `baggage` genom MCP-hoppet till en
  nedströmsleverantör och ta bort känsligt extrabagage på vägen.
- Försök igen med en skrivning vars svar gick förlorat, med ett nytt begärande-ID och samma
  operationsnyckel, så att skrivningen bara utförs en gång.

## Förkunskaper

Slutför [OAuth-skyddad MCP-hälsningsbegäran](../mcp-oauth2-demo/README.md),
[Dirigera MCP-verktygsbegäranden](../mcp-routing/README.md)och
[Tillståndslösa begäranden och uttryckliga handtag](../../03-GettingStarted/17-stateless-core/README.md).
Exemplet [CIMD-auktorisering](../../02-Security/samples/cimd-dcr-auth/README.md)
introducerar kontroller av huvuden och RFC 9207 som den här labben bygger vidare på.

| Språk | Körmiljö | Fastlåst SDK | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` och `@modelcontextprotocol/client` 2.4.0 | [TypeScript-lösning](solution/typescript/README.md) |

Du behöver inget molnabonnemang, ingen riktig identitetsleverantör och inga produktions-
autentiseringsuppgifter. Allt körs på `127.0.0.1` med en lokal utfärdare vars signeringsnyckel
är offentlig med avsikt, så återanvänd den aldrig. Azure API Management-policyn
i slutet av den här lektionen är ett valfritt, otestat tillval.

## Så flödar begäran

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

Varje lösning har samma fyra delar:

| Del | Python | TypeScript | Vad den gör |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validerar, autentiserar, auktoriserar, registrerar ett span och vidarebefordrar exakt de byte som den kontrollerade. |
| MCP-server | `server.py` | `src/server.ts` | exponerar `get_forecast(region)` och `book_slot(operation_key, region, slot)`, kontrollerar omfång igen och anropar leverantören. |
| Värdklient | `client.py` | `src/client.ts` | Spegelkopierar huvudena, höjer omfång stegvis, vidarebefordrar spårningskontext och försöker säkert igen vid förlorade svar. |
| Labbutfärdare | `tokens.py` | `src/tokens.ts` | Skapar och verifierar HS256-token samt kör ett fejkat samtyckes- och kodutbyte. |

## Kör labben

Från [`solution/python`](solution/python/README.md), installera det fastlåsta SDK:t och
kör värdklienten. Den startar leverantören, MCP-servern och gatewayen
på lediga loopback-portar.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Förväntat resultat:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Utdata | Vad det visar |
| --- | --- |
| `tools/list` | Inget av verktygen är undantaget, så båda `x-mcp-header` annoteringarna är giltiga. |
| `same_trace` | Serverns span delar värdklientens spårnings-ID. |
| `provider hop` | Värden skickade `tenant=contoso,user.email=alice@example.com`. Endast den tillåtna `tenant` medlemmen nådde leverantören. |
| `step-up consent` | Token hade `forecast:read`. `book_slot` Utmaningen begärde `slots:book`, och klienten begärde unionen av båda. |
| `book_slot` | Gatewayen släppte det första svaret efter att bokningen hade bekräftats. Återförsöket använde ett nytt begärande-ID och samma operationsnyckel, så lagringen återspelade bokningen i stället för att skapa en till. |

TypeScript-lösningen innehåller bara tester. Från
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kontrollera routningshuvudena mot innehållet

En Streamable HTTP-klient skickar de här huvudena med varje POST. En gateway kan
läsa dem utan att tolka JSON, så den måste först bevisa att de stämmer.

| Huvud | Källa i innehållet | Krävs för |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Varje begäran |
| `Mcp-Method` | `method` | Varje begäran |
| `Mcp-Name` | `params.name` | `tools/call` och `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

En metod som inte anger något, till exempel `tools/list` eller `server/discover`, har ingen
`Mcp-Name`, och gatewayen godtar den:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Utgå från en giltig begäran och ändra en sak, så avvisar gatewayen den
innan något vidarebefordras. Det här är samma negativa testfall som
[säkerhetsexemplet för 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
skickar till sin server:

| Ändring av en giltig begäran | Resultat | Python-test |
| --- | --- | --- |
| Ta bort `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Skicka `Mcp-Method: tools/list` med en `tools/call` meddelandekropp | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Skicka `tools/call` utan `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Skicka `resources/read` med `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Ta bort `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Skicka `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` med `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Den giltiga `tools/list` begäran ovan, utan `Mcp-Name`, är
`test_tools_list_without_mcp_name_passes`.

För `resources/read`, `Mcp-Name` innehåller URI:n, till exempel
`Mcp-Name: forecast://regions`. Ett värde som inte kan överföras som vanlig ASCII använder
den `=?base64?...?=` platshållaren, och gatewayen avkodar det före jämförelsen.

Gatewayen kör sina kontroller i en fast ordning, och varje fel stoppar
begäran innan något vidarebefordras:

1. Avvisa en webbläsare `Origin` (403), en icke-JSON-meddelandekropp (415)eller en meddelandekropp som överstiger
   64 kB (413).
2. Autentisera bearer-tokenen (401).
3. Tolka en JSON-RPC-begäran (`-32700` eller `-32600`).
4. Avvisa ett upprepat routningshuvud, ett saknat `MCP-Protocol-Version`
   (`-32020`)eller en version som gatewayen inte stöder (`-32022`).
5. Kontrollera `Mcp-Method` och `Mcp-Name` mot innehållet (`-32020`).
6. Slå upp verktyget eller metoden i gatewayens policy. Allt som inte finns med får
   403 `access_denied`.
7. Kontrollera varje `Mcp-Param-*` huvud mot verktygsargumenten (`-32020`).
8. Kontrollera omfång (403 `insufficient_scope`).
9. Registrera ett gateway-span och vidarebefordra de validerade byten.

Ett huvud som inte stämmer med innehållet ger HTTP 400 och ett JSON-RPC-fel,
till exempel:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Spegelkopiera ett icke-hemligt argument med `Mcp-Param-Region`

En server kan be klienter att kopiera ett verktygsargument till ett `Mcp-Param-{Name}`
huvud. Prognosregionen är inte hemlig, så Python-servern annoterar den:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` och returnerar sedan det här egenskapsschemat; klienten skickar
`Mcp-Param-Region: north` med varje anrop:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Enligt specifikationen är en annotering ogiltig om dess värde är tomt, inte är
en RFC 9110-token eller upprepar en annan annotering utan hänsyn till skiftläge. Den är
också ogiltig för en `number`, `object`eller `array` parameter, eller för en egenskap
som nås via `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
eller `$ref`. Klienter måste utelämna verktyg med ogiltiga annoteringar från sin
verktygslista. Python-SDK:t går längre och vägrar att registrera verktyget.

> [!IMPORTANT]
> Proxyservrar, lastbalanserare och loggar kan se huvudvärden. Annotera aldrig ett
> lösenord, en API-nyckel, en token eller personuppgifter. Specifikationen säger att servrar
> **BÖR INTE** göra detta.

Gatewayen vidarebefordrar också ett `Mcp-Param-*` huvud som den inte känner igen, vilket
specifikationen kräver, men det huvudet påverkar aldrig ett policybeslut.

## Autentisera och auktorisera sedan utifrån innehållet

Gatewayen utför två separata kontroller, och ett test täcker varje fel för sig.
Separat.

**Autentisering** besvarar frågan ”Vem anropar?” Gatewayen verifierar
signaturen, `iss`, `aud`och `exp`. En token från en annan utfärdare misslyckas även
om den innehåller alla omfång, och en token som utfärdats för en annan resurs misslyckas
eftersom målgruppen måste vara gatewayens URL. Båda ger 401 `invalid_token`.
En begäran utan token ger 401 utan felkod, samt `scope` och
`resource_metadata` så att klienten vet var den ska börja:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Auktorisering** besvarar frågan ”Får den här anroparen göra det som innehållet begär?” Gatewayen
läser verktygsnamnet från innehållet (efter att ha bekräftat att huvudena stämmer överens med det) och
slår upp det nödvändiga omfånget. `slots:admin` innebär `slots:book`, eftersom
servrar måste ta hänsyn till omfångshierarkier. Ett saknat omfång ger en enda
utmaning som listar varje omfång som åtgärden kräver:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projicerade huvuden auktoriserar aldrig. En begäran vars huvuden anger
`get_forecast` medan innehållet anropar `book_slot` misslyckas vid huvudkontrollen innan
någon omfångslogik körs. Anroparens identitet hämtas enbart från tokenens `sub`
anspråk. Gatewayen ignorerar `clientInfo` och vidarebefordrar endast en tillåtelselista med
huvuden, så ett huvud som `X-User: admin` når aldrig servern.

MCP-servern validerar samma token igen och kontrollerar omfången på nytt, så en begäran
som kringgår gatewayen kan ändå inte göra mer än vad tokenen tillåter. När
servern anropar leverantören använder den sina egna autentiseringsuppgifter, aldrig användarens token.

## Höj åtkomsten när ett omfång saknas

När värden får `403 insufficient_scope`, gör den följande:

1. Läser `scope` från utmaningen.
2. Begär unionen av omfången som den begärde tidigare och de omfång som utmaningen
   anger. I Python gör `union_scopes()` från `mcp.client.auth.utils` detta.
3. Kör samtyckesflödet. Labbutfärdaren anropar en samtyckesåteranropning som ett test kan ställa in
   för att godkänna, neka eller bevilja endast vissa omfång.
4. Validerar `iss` i auktoriseringssvaret mot den registrerade utfärdaren
   innan den löser in koden (RFC 9207).
5. Försöker igen med den ursprungliga begäran en gång, med den nya tokenen och ett nytt begärande-ID.

Klienten tillåter ett enda stegvis auktoriseringsförlopp per server och åtgärd. Om användaren
avböjer utlöser klienten `StepUpDeclined`, behåller sin befintliga token och
frågar inte igen för den åtgärden. Anrop som den gamla tokenen redan
tillät fortsätter att fungera. Om utfärdaren beviljar endast vissa av omfattningarna misslyckas
försöket igen och klienten avbryter i stället för att fastna i en loop.

> [!NOTE]
> Labbutfärdaren har ingen webbläsaromdirigering, PKCE, discovery eller klient
> registrering. Den visar bara logiken för samtycke, union, `iss`och nytt försök. Använd
> det [auktoriseringskodexemplet för CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> eller en riktig identitetsleverantör för hela auktoriseringskodflödet.

## Följ en spårning genom MCP-hoppet

Värden lägger in W3C-spårningskontext i begärans `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Varje hopp startar ett barnspann med samma spårnings-ID och ett nytt spann-ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Gateway- och serverspannen är syskon eftersom gatewayen vidarebefordrar
oförändrad, så `_meta.traceparent` namnger fortfarande värdspannet. För att göra
gatewayen till serverns förälder skulle den behöva skriva om den kropp som den just
validerat.

På leverantörshoppet skickar servern spårningen i HTTP-standardrubriker. Den
vidarebefordrar `tracestate` endast när `traceparent` har tolkats och behåller bara
tillåtna baggage-nycklar. Den tar bort medlemsmetadata som avgränsas med semikolon
eftersom nyckelns tillåtelselista inte godkänner dessa egenskaper. Detta tar bort
`user.email` både som en separat medlem och som en egenskap på `tenant`. En felaktig
`traceparent` orsakar inte att anropet misslyckas. Servern startar en ny spårning och tar bort
`tracestate`, enligt kraven i W3C Trace Context.

## Försök igen efter ett förlorat svar utan en andra bieffekt

Den 2026-07-28 går en pågående begäran förlorad på grund av en trasig svarström. Det finns
ingen `Last-Event-ID` återuppspelning. Klienten måste skicka begäran igen med ett nytt
begärande-ID, så ditt program måste se till att det går säkert att försöka igen.

Testgatewayen vidarebefordrar ett `book_slot` anrop, låter bokningen genomföras och
returnerar sedan en tom händelseström. Klienten ser inget svar och utlöser
`ResponseLost`. Därefter skickar den samma argument, inklusive samma
`operation_key`, med ett nytt JSON-RPC-ID. Bokningslagret använder anropare
och åtgärdsnyckel som nyckel, så det returnerar den första bokningen med `replayed: true`
i stället för att boka igen. Ett matchande test visar att en ny nyckel skulle ge två bokningar
och ett annat visar att det misslyckas om en nyckel återanvänds med andra argument.

> [!TIP]
> Skapa åtgärdsnyckeln en gång för varje användaravsikt, före det första
> försöket, och återanvänd den vid varje nytt försök för den avsikten.

## Normativa krav och laborationspraxis

| Regel | Nivå | Källa | Belägg i labben |
| --- | --- | --- | --- |
| Skicka `Mcp-Method` vid varje begäran och `Mcp-Name` på `tools/call`, `resources/read`, och `prompts/get` | OBLIGATORISKT | [Standardbegäranderubriker](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routingtester |
| Avvisa en saknad eller felaktig routingrubrik med 400 och `-32020` | MÅSTE | [Servervalidering](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routingtester |
| En mellanhand som förlitar sig på speglade rubriker avvisar en saknad eller äldre version | BÖR | [Servervalidering](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versionstester |
| Servrar får annotera parametrar; klienter speglar dem och tar bort verktyg med ogiltiga annoteringar | FÅR / MÅSTE | [Anpassade rubriker från verktygsparametrar](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tester |
| Annotera inte känsliga parametrar | BÖR INTE | [Verktyg: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` är det enda annoterade värdet |
| Validera rubrikvärden mot brödtexten; vidarebefordra okända `Mcp-Param-*` rubriker | MÅSTE | [Serverbeteende för anpassade rubriker](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tester |
| Validera rubriken `Origin` och avvisa ogiltiga värden med 403 | MÅSTE | [Säkerhet och slutpunkt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-test |
| Validera tokenens målgrupp; returnera 401 för en ogiltig eller utgången token | MÅSTE | [Tokenhantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Autentiseringstester |
| Skicka inte klientens token vidare till ett uppströms-API | FÅR INTE | [Säkerhetsaspekter](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test av leverantörsuppgifter |
| Returnera 403 med `insufficient_scope`, `scope`och `resource_metadata`, med alla nödvändiga omfattningar angivna i en enda utmaning | BÖR | [Körtidsfel för otillräcklig omfattning](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Omfattningstester |
| Ta hänsyn till hierarkier mellan omfattningar | MÅSTE | [Flöde för stegvis auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Begär unionen av omfattningar, försök igen högst ett fåtal gånger och spåra försöken | BÖR | [Flöde för stegvis auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Tester för stegvis auktorisering |
| Validera en befintlig `iss` innan koden löses in | MÅSTE | [Validering av auktoriseringssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207-tester |
| När det finns, `traceparent`, `tracestate`och `baggage` följ W3C-format | MÅSTE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Spårningstester |
| Skicka en begäran på nytt från en trasig ström med ett nytt begärande-ID | MÅSTE | [Ändringsloggpost 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Tester för förlorade svar |
| Neka okända verktyg, tillåt endast vidarebefordrade rubriker från listan, filtrera baggage och använd en åtgärdsnyckel | Praxis | Den här labben | Alla testgrupper |

## Mappa kontrollerna till Azure API Management (valfritt)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) skissar upp motsvarande kontroller som en Azure API
Management-policy, enligt
[Konfigurera APIM-gränsen](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Den använder `validate-jwt` för autentisering, tolkar kroppen med
`preserveContent: true`, jämför `Mcp-Method`, `Mcp-Name`och
`Mcp-Param-Region` med kroppen, kontrollerar omfattningar från den validerade tokenen och
vidarebefordrar begäran med `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` är en oprövad valbar uppgift. Den har inte distribuerats eller körts. Testa
> den i en icke-produktionsinstans av API Management innan du förlitar dig på den. Tester i
> Python och TypeScript utgör referensbeteendet.

## SDK-skillnader du kommer att märka

- **Ogiltiga annoteringar:** Python utlöser `InvalidSignature` när du registrerar
  verktyget. TypeScript 2.4.0 loggar en varning och registrerar det ändå, så
  TypeScript-testet kontrollerar gatewayens egen annoteringsskanner.
- **Routingkontroller:** Pythons `classify_inbound_request()` kontrollerar `Mcp-Name`.
  TypeScript SDK håller sina kontroller av förekomst och namn interna, så
  `src/gateway.ts` utför dem själv.
- **Utmaning när token saknas:** Båda labbgatewayarna skickar ingen felkod när
  tokenen saknas, vilket rekommenderas i avsnitt 3.1 i RFC 6750. TypeScript SDK:s
  egen `requireBearerAuth` lägger till `invalid_token`.
- **Topologi:** Python kör gatewayen, servern och leverantören som tre
  loopback-lyssnare. TypeScript kör endast gatewayen på loopback och anropar
  servern och leverantören i processen.

## Verifiera beteendet

Python har 44 tester i `test_gateway.py`och TypeScript har 27 tester i
`test/gateway.test.ts`. De körs offline och använder tillfälliga loopback-portar.

| Kriterium | Python-test | TypeScript-test |
| --- | --- | --- |
| En giltig begäran utan `Mcp-Name` godkänns | `test_tools_list_without_mcp_name_passes` | "verktygs/lista utan Mcp-Name godkänns" |
| `Mcp-Name` är URI:n på `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Inte implementerat |
| Saknad eller felaktig `Mcp-Method` ger 400 och `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "saknat Mcp-Method avvisas med 400 och -32020", "Mcp-Method som inte överensstämmer med kroppen avvisas" |
| Saknad eller felaktig `Mcp-Name` avvisas och vidarebefordras inte | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name som inte överensstämmer med kroppen avvisas och vidarebefordras inte", "ett tools/anrop utan Mcp-Name avvisas och vidarebefordras inte" |
| Protokollversionen kontrolleras | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "saknad protokollversion ger -32020 och en äldre version ger -32022" |
| Upprepade rubriker, `Origin`och GET avvisas | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "en upprepad routingrubrik avvisas" |
| En giltig `Mcp-Param-Region` annotering speglas och valideras | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "det listade schemat innehåller x-mcp-header och SDK-klienten speglar det" |
| En ogiltig annotering avvisas | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "giltiga och ogiltiga x-mcp-header-annoteringar" |
| En rubrik/som inte stämmer överens med kroppen eller en saknad `Mcp-Param` rubrik avvisas | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "en Region-rubrik som inte överensstämmer med kroppen avvisas och vidarebefordras inte", "en saknad Region-rubrik avvisas" |
| En okänd `Mcp-Param` rubrik vidarebefordras och beviljar inget | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Inte implementerat |
| Autentisering: saknad token, utfärdare, målgrupp, giltighetstid, signatur | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "saknad token ger 401 med resursmetadata och ingen felkod", "token från fel utfärdare ger 401 även med alla omfattningar", "token för en annan resurs ger 401", "utgången token ger 401" |
| Auktorisering: omfattningar, åtskilda från utfärdaren | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "saknad omfattning ger 403 insufficient_scope med omfattningen som ska begäras" |
| Projicerade rubriker och `clientInfo` auktoriserar inte | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "projicerade rubriker auktoriserar inte: rubrikerna anger ett tillåtet verktyg, kroppen ett annat", "identiteten kommer från tokenen, inte från clientInfo eller en rubrik" |
| Servern kontrollerar omfattningarna igen | `test_server_rechecks_scope_when_gateway_bypassed` | "servern kontrollerar omfattningarna igen när gatewayen kringgås" |
| Stegvis auktorisering: utmaning, samtycke, union, ett nytt försök | `test_step_up_challenge_consent_union_and_single_retry` | "utmaning, samtycke, union av omfattningar och ett nytt försök" |
| Avböjd stegvis auktorisering behåller befintlig åtkomst och fastnar inte i en loop | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "ett avböjande behåller befintlig åtkomst och fastnar inte i en loop" |
| Nya försök vid stegvis auktorisering är begränsade | `test_step_up_bounded_when_issuer_grants_subset` | "antalet nya försök är begränsat när utfärdaren endast beviljar en delmängd" |
| RFC 9207 `iss` kontrolleras före kodutbytet | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: felaktig eller saknad iss stoppar flödet före tokenutbytet" |
| Samma spårnings-ID och korrekta föräldralänkar till leverantören | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "samma spårnings-ID, nya spann-ID:n, tracestate bevaras, känslig baggage tas bort" |
| `tracestate` bevaras, känslig baggage tas bort, användartoken vidarebefordras inte | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "samma spårnings-ID, nya spann-ID:n, tracestate bevaras, känslig baggage tas bort" |
| En felaktig `traceparent` startar en ny spårning | `test_malformed_traceparent_starts_new_trace_not_rejected` | "felaktig traceparent startar en ny spårning i stället för att anropet misslyckas" |
| Förlorat svar: nytt ID, samma nyckel, en bieffekt, ingen `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "nytt begärande-ID, samma åtgärdsnyckel, en bokning" |
| Ett förlorat svar utan fler omförsök leder till `ResponseLost` | `test_fresh_key_retry_would_double_book` | ”ett förlorat svar visas som ResponseLost när omförsöken tar slut” |
| En ny nyckel bokar två gånger, och en återanvänd nyckel med nya argument misslyckas | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Inte porterat |
| Den dokumenterade demoutmatningen stämmer | `test_documented_demo_output` | Inte tillämpligt |

## Vad det här labbet inte omfattar

- En verklig identitetsleverantör, webbläsaromdirigeringar, PKCE, auktoriseringsserver
  identifiering, klientregistrering och uppdateringstoken.
- Ett OpenTelemetry-SDK och en exporterare. Labbet registrerar spann i minnet så att tester
  kan kontrollera dem.
- Svarscachning vid gatewayen. Kontrollera varje resultats `cacheScope` innan en
  delad mellanliggande cache lagrar det.
- Tasks-tillägget, hastighetsbegränsning och hantering av nycklar i produktion.

## Källornas ursprung

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, och
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (avvisar en ogiltig `x-mcp-header` vid registreringen) och
  `src/mcp/client/auth/utils.py` (`union_scopes` och
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) och
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Labbets mönster följer `02-Security/samples/cimd-dcr-auth` i det här
  arkivet, utan att ändra det.
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  och [ändringsloggen från 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), och
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Återgå till lektionerna om [avancerade ämnen](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->