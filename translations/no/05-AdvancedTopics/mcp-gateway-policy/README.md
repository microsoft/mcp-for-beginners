# Gateway-policy: autoriser forespørselen som gatewayen faktisk videresender

> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mange MCP-distribusjoner plasserer en gateway foran serveren. Gatewayen ruter,
begrenser hastigheten og autoriserer trafikk, ofte uten å analysere JSON. Siden
2026-07-28 kopierer HTTP-klienter JSON-RPC-metoden, verktøy- eller ressursnavnet
og utvalgte verktøyargumenter inn i HTTP-hoder, slik at gatewayene kan gjøre dette
enkelt. Disse headerne er påstander fra klienten, ikke fakta. I denne øvelsen
bygger du en gateway som beviser at headerne samsvarer med innholdet, autentiserer
tokenet og deretter autoriserer ut fra tokenet og innholdet den videresender, aldri ut fra
en header alene.

Tenk på resepsjonen i et kontorbygg. Besøksmerket ditt sier «3. etasje,
møte med Sam». Vakten kontrollerer at merket samsvarer med bookingen i
besøksloggen, sjekker ID-kortet ditt og tar en beslutning ut fra bookingen og ID-
kortet. Hvis merket ikke samsvarer med bookingen, blir du sendt tilbake til resepsjonen,
og et merke alene åpner aldri en dør.

## Læringsmål

- Kontroller `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, og `Mcp-Param-*`
  mot JSON-RPC-innholdet, og avvis avvik med HTTP 400 og `-32020`.
- Annoter et ikke-hemmelig verktøyargument med `x-mcp-header`, og gjenkjenn
  annotasjonene som spesifikasjonen forbyr.
- Hold autentisering (signatur, utsteder, målgruppe, utløpstid) atskilt fra
  autorisasjon (omfang), og vis at projiserte headere aldri gir tilgang.
- Returner en `403 insufficient_scope` utfordring, og gjennomfør deretter et avgrenset trinnvis løft som
  ber om foreningen av omfangene og håndterer en bruker som avslår.
- Viderefør W3C `traceparent`, `tracestate`, og `baggage` gjennom MCP-hoppet til en
  nedstrømsleverandør, og fjern sensitive data på veien.
- Prøv en skriving på nytt når svaret gikk tapt, med en ny forespørsels-ID og samme
  operasjonsnøkkel, slik at skrivingen bare skjer én gang.

## Forutsetninger

Fullfør [OAuth-beskyttet MCP-hilsen](../mcp-oauth2-demo/README.md),
[Rute MCP-verktøyforespørsler](../mcp-routing/README.md), og
[Tilstandsløse forespørsler og eksplisitte håndtak](../../03-GettingStarted/17-stateless-core/README.md).
Eksempelet på [CIMD-autorisasjon](../../02-Security/samples/cimd-dcr-auth/README.md)
introduserer header- og RFC 9207-kontrollene som denne øvelsen bygger videre på.

| Språk | Kjøretid | Fastlåst SDK-versjon | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` og `@modelcontextprotocol/client` 2.4.0 | [TypeScript-løsning](solution/typescript/README.md) |

Du trenger ikke et skyabonnement, en ekte identitetsleverandør eller produksjons-
påloggingsinformasjon. Alt kjøres på `127.0.0.1` med en lokal utsteder der signerings-
nøkkelen med hensikt er offentlig, så bruk den aldri på nytt. Azure API Management-policyen
på slutten av denne leksjonen er et valgfritt, uprøvd tillegg.

## Slik flyter forespørselen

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

Hver løsning har de samme fire delene:

| Del | Python | TypeScript | Hva den gjør |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validerer, autentiserer, autoriserer, registrerer et spor og videresender nøyaktig bytefølgen den kontrollerte. |
| MCP-server | `server.py` | `src/server.ts` | Tilbyr `get_forecast(region)` og `book_slot(operation_key, region, slot)`, kontrollerer omfang på nytt og kaller leverandøren. |
| Vertsprogramklient | `client.py` | `src/client.ts` | Speiler headere, utvider omfang trinnvis, viderefører sporingskontekst og prøver trygt på nytt etter tapte svar. |
| Testutsteder | `tokens.py` | `src/tokens.ts` | Utsteder og verifiserer HS256-tokener, og kjører en falsk samtykke- og kodeutveksling. |

## Kjør øvelsen

Fra [`solution/python`](solution/python/README.md), installer den fastlåste SDK-versjonen og
kjør vertsprogramklienten. Den starter leverandøren, MCP-serveren og gatewayen
på ledige loopback-porter.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Forventet resultat:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Resultat | Hva det viser |
| --- | --- |
| `tools/list` | Ingen av verktøyene er ekskludert, så begge `x-mcp-header` annotasjonene er gyldige. |
| `same_trace` | Serverens spor deler vertsprogrammets sporings-ID. |
| `provider hop` | Vertsprogrammet sendte `tenant=contoso,user.email=alice@example.com`. Bare det tillatte `tenant` medlemmet nådde leverandøren. |
| `step-up consent` | Tokenet hadde `forecast:read`. `book_slot` Utfordringen ba om `slots:book`, og klienten ba om foreningen av begge. |
| `book_slot` | Gatewayen droppet det første svaret etter at bookingen var lagret. Ved gjentakelsen ble en ny forespørsels-ID og samme operasjonsnøkkel brukt, slik at lageret spilte av bookingen på nytt i stedet for å opprette en til. |

TypeScript-løsningen har bare tester. Fra
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kontroller rutingsheaderne mot innholdet

En Streamable HTTP-klient sender disse headerne med hver POST. En gateway kan
lese dem uten å analysere JSON, så den må først bevise at de stemmer.

| Header | Kilde i innholdet | Obligatorisk for |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Alle forespørsler |
| `Mcp-Method` | `method` | Alle forespørsler |
| `Mcp-Name` | `params.name` | `tools/call` og `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

En metode som ikke navngir noe, for eksempel `tools/list` eller `server/discover`, har ingen
`Mcp-Name`, og gatewayen godtar den:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Ta utgangspunkt i en gyldig forespørsel og endre én ting; gatewayen avviser den
før den videresender noe. Dette er de samme negative testtilfellene som
[sikkerhetseksempelet for versjon 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
sender til serveren:

| Endring av en gyldig forespørsel | Resultat | Python-test |
| --- | --- | --- |
| Fjern `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Send `Mcp-Method: tools/list` med en `tools/call` kropp | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Send `tools/call` uten `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Send `resources/read` med `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Fjern `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Send `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` med `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Den gyldige `tools/list` forespørselen ovenfor, uten `Mcp-Name`, er
`test_tools_list_without_mcp_name_passes`.

For `resources/read`, `Mcp-Name` inneholder URI-en, for eksempel
`Mcp-Name: forecast://regions`. En verdi som ikke kan sendes som ren ASCII, bruker
den `=?base64?...?=` plassholderen, og gatewayen dekoder den før sammenligning.

Gatewayen kjører kontrollene i en fast rekkefølge, og hver feil stopper
forespørselen før noe videresendes:

1. Avvis en nettleser `Origin` (403), en kropp som ikke er JSON (415), eller en kropp som er større enn
   64 KB (413).
2. Autentiser bearer-tokenet (401).
3. Analyser én JSON-RPC-forespørsel (`-32700` eller `-32600`).
4. Avvis en gjentatt rutingsheader, en manglende `MCP-Protocol-Version`
   (`-32020`), eller en versjon som gatewayen ikke støtter (`-32022`).
5. Kontroller `Mcp-Method` og `Mcp-Name` mot innholdet (`-32020`).
6. Slå opp verktøyet eller metoden i gateway-policyen. Alt som ikke er oppført, blir
   403 `access_denied`.
7. Kontroller hver `Mcp-Param-*` header mot verktøyargumentene (`-32020`).
8. Kontroller omfang (403 `insufficient_scope`).
9. Registrer et gatewayspor og videresend de validerte bytene.

En header som ikke samsvarer med innholdet, gir HTTP 400 og en JSON-RPC-feil,
for eksempel:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Speil et ikke-hemmelig argument med `Mcp-Param-Region`

En server kan be klienter om å kopiere et verktøyargument inn i en `Mcp-Param-{Name}`
header. Værregionen er ikke hemmelig, så Python-serveren annoterer den:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` og returnerer deretter dette egenskapsskjemaet, og klienten sender
`Mcp-Param-Region: north` med hvert kall:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Spesifikasjonen gjør en annotasjon ugyldig hvis verdien er tom, ikke er
et RFC 9110-token eller gjentas av en annen annotasjon uten hensyn til store og små bokstaver. Den er
også ugyldig på en `number`, `object`, eller `array` parameter, eller på en egenskap
som nås via `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
eller `$ref`. Klienter må utelate verktøy med ugyldige annotasjoner fra
verktøylisten sin. Python-SDK-et går enda lenger og nekter å registrere verktøyet.

> [!IMPORTANT]
> Proxyer, lastbalanserere og logger kan se headerverdier. Annoter aldri et
> passord, en API-nøkkel, et token eller personopplysninger. Spesifikasjonen sier at servere
> **IKKE BØR** gjøre dette.

Gatewayen videresender også en `Mcp-Param-*` header den ikke kjenner igjen, slik
spesifikasjonen krever, men denne headeren påvirker aldri en policybeslutning.

## Autentiser, og autoriser deretter ut fra innholdet

Gatewayen kjører to separate kontroller, og en test dekker hver feil for seg.
alene.

**Autentisering** besvarer spørsmålet «Hvem ringer?» Gatewayen verifiserer
signaturen, `iss`, `aud`og `exp`. Et token fra en annen utsteder feiler selv
om det inneholder alle omfangene, og et token utstedt for en annen ressurs feiler
fordi målgruppen må være URL-en til denne gatewayen. Begge gir 401. `invalid_token`.
En forespørsel uten token får 401 uten feilkode, pluss `scope` og
`resource_metadata` slik at klienten vet hvor den skal begynne:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorisasjon** besvarer spørsmålet «Har denne anroperen lov til å gjøre det innholdet ber om?» Gatewayen
leser verktøynavnet fra innholdet (etter å ha bekreftet at headerne samsvarer med det) og
slår opp det påkrevde omfanget. `slots:admin` innebærer `slots:book`, fordi
servere må ta hensyn til omfangshierarkier. Et manglende omfang gir én enkelt
utfordring som oppgir alle omfangene operasjonen trenger:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projiserte headere gir aldri autorisasjon. En forespørsel der headerne angir
`get_forecast` mens innholdet kaller `book_slot` feiler headerkontrollen før
noen omfangskontroller kjøres. Anroperens identitet kommer bare fra tokenets `sub`
claim. Gatewayen ignorerer `clientInfo` og videresender bare en tillatelsesliste med
headere, så en header som `X-User: admin` når aldri fram til serveren.

MCP-serveren validerer det samme tokenet på nytt og kontrollerer omfangene igjen, slik at en forespørsel
som omgår gatewayen, fortsatt ikke kan gjøre mer enn tokenet tillater. Når
serveren kaller leverandøren, bruker den sin egen legitimasjon, aldri brukerens token.

## Utvid tilgangen når et omfang mangler

Når vertsprogrammet får `403 insufficient_scope`, gjør det følgende:

1. Leser `scope` fra utfordringen.
2. Ber om foreningen av omfangene det ba om tidligere, og omfangene i
   utfordringen. I Python gjør `union_scopes()` fra `mcp.client.auth.utils` dette.
3. Kjører samtykke. Testutstederen kaller en samtykkefunksjon som en test kan konfigurere
   til å godkjenne, avslå eller bare gi noen av omfangene.
4. Validerer `iss` i autorisasjonssvaret mot den registrerte utstederen
   før den løser inn koden (RFC 9207).
5. Prøver den opprinnelige forespørselen på nytt én gang med det nye tokenet og en ny forespørsels-ID.

Klienten tillater ett trinnvis løft av tilgang per server og operasjon. Hvis brukeren
avslår, utløser klienten `StepUpDeclined`, beholder det eksisterende tokenet og
ber ikke på nytt om tillatelse for den operasjonen. Kall som det gamle tokenet allerede
tillot, fortsetter å fungere. Hvis utstederen bare gir tilgang til noen av omfangene, mislykkes
forsøket på nytt, og klienten stopper i stedet for å gå i en løkke.

> [!NOTE]
> Labutstederen har ingen nettleseromdirigering, PKCE, discovery eller klient
> registrering. Den viser bare logikken for samtykke, union, `iss`og nytt forsøk. Bruk
> enten [CIMD-autoriseringseksemplet](../../02-Security/samples/cimd-dcr-auth/README.md)
> eller en ekte identitetsleverandør for hele autorisasjonskodeflyten.

## Før sporingskontekst videre gjennom MCP-hoppet

Verten legger W3C-sporingskontekst i forespørselens `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Hvert hopp starter et underordnet span med samme sporings-ID og en ny span-ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Gateway- og serverspanene er søsken fordi gatewayen videresender
brødteksten uendret, så `_meta.traceparent` viser fortsatt til vertsspanet. For at
gatewayen skulle være serverens overordnede span, måtte den skrive om brødteksten den nettopp
validerte.

På leverandørhoppet sender serveren sporingen i standard HTTP-hoder. Den
videresender `tracestate` bare når `traceparent` er analysert, og beholder bare
tillatte baggage-nøkler. Den fjerner semikolonseparerte medlemsegenskaper
fordi nøkkeltillatelseslisten ikke autoriserer disse egenskapene. Dette fjerner
`user.email` både som et separat medlem og som en egenskap på `tenant`. En feilformatert
`traceparent` fører ikke til at kallet mislykkes. Serveren starter et nytt spor og fjerner
`tracestate`, slik W3C Trace Context krever.

## Prøv en tapt respons på nytt uten en ny bivirkning

Den 2026-07-28 går den pågående forespørselen tapt fordi en ødelagt responsstrøm mister den. Det finnes
ingen `Last-Event-ID` avspilling. Klienten må sende forespørselen på nytt med en ny
forespørsels-ID, så applikasjonen din må gjøre forsøket på nytt trygt.

Testgatewayen videresender et `book_slot` kall, lar bestillingen bli fullført og
returnerer deretter en tom hendelsesstrøm. Klienten mottar ikke noe svar og utløser
`ResponseLost`. Deretter sender den de samme argumentene, inkludert den samme
`operation_key`, med en ny JSON-RPC-ID. Bestillingslageret bruker innringer
og operasjonsnøkkel som nøkkel, så det returnerer den første bestillingen med `replayed: true`
i stedet for å bestille på nytt. En tilhørende test viser at en ny nøkkel ville ha opprettet
to bestillinger, og en annen viser at gjenbruk av en nøkkel med andre argumenter mislykkes.

> [!TIP]
> Generer operasjonsnøkkelen én gang for hver brukerintensjon, før det første
> forsøket, og bruk den på nytt for hvert nytt forsøk for den intensjonen.

## Normative krav og praksis i laben

| Regel | Nivå | Kilde | Belegg fra laben |
| --- | --- | --- | --- |
| Send `Mcp-Method` på hver forespørsel og `Mcp-Name` på `tools/call`, `resources/read`og `prompts/get` | PÅKREVD | [Standard forespørselshoder](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Rutetester |
| Avvis en manglende eller feilaktig rutingsheader med 400 og `-32020` | MÅ | [Validering på serveren](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Rutetester |
| Et mellomledd som er avhengig av speilvendte headere, avviser en manglende eller eldre versjon | BØR | [Validering på serveren](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versjonstester |
| Servere kan kommentere parametere; klienter speiler dem og forkaster verktøy med ugyldige merknader | KAN / MÅ | [Egendefinerte headere fra verktøyparametere](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tester |
| Ikke legg til merknader på sensitive parametere | BØR IKKE | [Verktøy: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` er den eneste verdien med merknad |
| Valider headerværdier mot brødteksten; videresend ukjente `Mcp-Param-*` headere | MÅ | [Serveratferd for egendefinerte headere](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tester |
| Valider `Origin` headeren, og avvis en ugyldig verdi med 403 | MÅ | [Sikkerhet og endepunkt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-test |
| Valider tokenets målgruppe; returner 401 for et ugyldig eller utløpt token | MÅ | [Tokenhåndtering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Autentiseringstester |
| Ikke send klientens token videre til et oppstrøms-API | MÅ IKKE | [Sikkerhetshensyn](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test av leverandørlegitimasjon |
| Returner 403 med `insufficient_scope`, `scope`og `resource_metadata`, og oppgi alle nødvendige omfang i én utfordring | BØR | [Feil om utilstrekkelig omfang under kjøring](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Omfangstester |
| Ta hensyn til hierarkier for omfang | MÅ | [Flyt for trinnvis tilgangsautorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Be om unionen av omfang, prøv på nytt høyst noen få ganger, og hold oversikt over forsøkene | BØR | [Flyt for trinnvis tilgangsautorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Tester av trinnvis tilgang |
| Valider en tilstedeværende `iss` før koden løses inn | MÅ | [Validering av autorisasjonssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207-tester |
| Når `traceparent`, `tracestate`og `baggage` følger W3C-formater | MÅ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Sporingstester |
| Send en forespørsel på nytt fra en ødelagt strøm med en ny forespørsels-ID | MÅ | [Endringslogg, punkt 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Tester av tapte svar |
| Avvis ukjente verktøy, tillat bare oppførte videresendte headere, filtrer baggage, og bruk en operasjonsnøkkel | Praksis | Denne laben | Alle testgrupper |

## Knytt kontrollene til Azure API Management (valgfritt)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) skisserer de samme kontrollene som en Azure API
Management-policy, i tråd med
[Konfigurer APIM-grensen](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Den bruker `validate-jwt` til autentisering, analyserer brødteksten med
`preserveContent: true`, sammenligner `Mcp-Method`, `Mcp-Name`og
`Mcp-Param-Region` med brødteksten, kontrollerer omfang fra det validerte tokenet og
videresender forespørselen med `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` er et uprøvd valgfritt tillegg. Det er ikke distribuert eller kjørt. Test
> det i en ikke-produksjonsinstans av API Management før du stoler på det. Testene i
> Python og TypeScript definerer referanseatferden.

## SDK-forskjeller du vil legge merke til

- **Ugyldige merknader:** Python utløser `InvalidSignature` når du registrerer
  verktøyet. TypeScript 2.4.0 logger en advarsel og registrerer det likevel, så
  TypeScript-testen kontrollerer gatewayens egen merknadsskanner.
- **Rutingskontroller:** Pythons `classify_inbound_request()` kontrollerer `Mcp-Name`.
  TypeScript-SDK-en utfører kontrollene av tilstedeværelse og navn internt, så
  `src/gateway.ts` utfører dem selv.
- **Utfordring ved manglende token:** Begge labgatewayene sender ingen feilkode når
  tokenet mangler, slik RFC 6750 avsnitt 3.1 anbefaler. TypeScript-SDK-ens
  egen `requireBearerAuth` legger til `invalid_token`.
- **Topologi:** Python kjører gatewayen, serveren og leverandøren som tre
  loopback-lyttere. TypeScript kjører bare gatewayen på loopback og kaller
  serveren og leverandøren i prosessen.

## Kontroller atferden

Python har 44 tester i `test_gateway.py`, og TypeScript har 27 tester i
`test/gateway.test.ts`. De kjøres offline og bruker midlertidige loopback-porter.

| Kriterium | Python-test | TypeScript-test |
| --- | --- | --- |
| En gyldig forespørsel uten `Mcp-Name` består | `test_tools_list_without_mcp_name_passes` | «tools/liste uten Mcp-Name består» |
| `Mcp-Name` er URI-en på `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Ikke overført |
| Manglende eller feilaktig `Mcp-Method` gir 400 og `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «manglende Mcp-Method avvises med 400 og -32020», «Mcp-Method som ikke samsvarer med brødteksten, avvises» |
| Manglende eller feilaktig `Mcp-Name` avvises og videresendes ikke | `test_missing_mcp_name_on_tools_call_rejected` | «Mcp-Name som ikke samsvarer med brødteksten, avvises og videresendes ikke», «et tools/kall uten Mcp-Name avvises og videresendes ikke» |
| Protokollversjonen kontrolleres | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «manglende protokollversjon gir -32020, og en eldre versjon gir -32022» |
| Gjentatte headere, `Origin`og GET avvises | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «en gjentatt rutingsheader avvises» |
| En gyldig `Mcp-Param-Region` merknad speiles og valideres | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «det oppførte skjemaet har x-mcp-header, og SDK-klienten speiler den» |
| En ugyldig merknad avvises | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «gyldige og ugyldige x-mcp-header-merknader» |
| En header/med avvik fra brødteksten eller manglende `Mcp-Param` header avvises | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «en Region-header som ikke samsvarer med brødteksten, avvises og videresendes ikke», «en manglende Region-header avvises» |
| En ukjent `Mcp-Param` header videresendes og gir ingen tillatelser | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Ikke overført |
| Autentisering: manglende token, utsteder, målgruppe, utløp, signatur | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «et manglende token gir 401 med ressursmetadata og ingen feilkode», «et token fra feil utsteder gir 401 selv med alle omfang», «et token for en annen ressurs gir 401», «et utløpt token gir 401» |
| Autorisasjon: omfang holdes adskilt fra utsteder | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «et manglende omfang gir 403 insufficient_scope med omfanget som skal bes om» |
| Projiserte headere og `clientInfo` gir ikke autorisasjon | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «projiserte headere gir ikke autorisasjon: headere angir ett tillatt verktøy, mens brødteksten angir et annet», «identiteten kommer fra tokenet, ikke fra clientInfo eller en header» |
| Serveren kontrollerer omfang på nytt | `test_server_rechecks_scope_when_gateway_bypassed` | «serveren kontrollerer omfang på nytt når gatewayen omgås» |
| Trinnvis tilgang: utfordring, samtykke, union, ett nytt forsøk | `test_step_up_challenge_consent_union_and_single_retry` | «utfordring, samtykke, union av omfang og ett nytt forsøk» |
| Avslag på trinnvis tilgang beholder eksisterende tilgang og fører ikke til en løkke | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «et avslag beholder eksisterende tilgang og fører ikke til en løkke» |
| Nye forsøk ved trinnvis tilgang er begrenset | `test_step_up_bounded_when_issuer_grants_subset` | «antallet nye forsøk er begrenset når utstederen bare gir tilgang til et delsett» |
| RFC 9207 `iss` kontrolleres før kodeutvekslingen | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: feil eller manglende iss stopper før tokenutvekslingen» |
| Samme sporings-ID og riktige overordnede koblinger til leverandøren | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «samme sporings-ID, nye span-ID-er, tracestate beholdes, sensitiv baggage fjernes» |
| `tracestate` beholdes, sensitiv baggage fjernes, brukertoken videresendes ikke | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «samme sporings-ID, nye span-ID-er, tracestate beholdes, sensitiv baggage fjernes» |
| En feilformatert `traceparent` starter et nytt spor | `test_malformed_traceparent_starts_new_trace_not_rejected` | «en feilformatert traceparent starter et nytt spor i stedet for å føre til at kallet mislykkes» |
| Tapt svar: ny ID, samme nøkkel, én bivirkning, ingen `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «ny forespørsels-ID, samme operasjonsnøkkel, én bestilling» |
| Et tapt svar uten flere gjenstående forsøk utløser `ResponseLost` | `test_fresh_key_retry_would_double_book` | «Et tapt svar vises som ResponseLost når alle nye forsøk er brukt opp» |
| En ny nøkkel oppretter to bestillinger, og en gjenbrukt nøkkel med nye argumenter mislykkes | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Ikke overført |
| Det dokumenterte demoresultatet stemmer | `test_documented_demo_output` | Ikke aktuelt |

## Dette laboratoriet dekker ikke

- En ekte identitetsleverandør, nettleseromdirigeringer, PKCE, oppdagelse av autorisasjonsservere,
  klientregistrering og oppdateringstokener.
- En OpenTelemetry-SDK og eksportør. Laboratoriet registrerer spenn i minnet, slik at testene
  kan kontrollere dem.
- Mellomlagring av svar ved gatewayen. Kontroller hvert resultats `cacheScope` før en
  delt mellomtjener mellomlagrer det.
- Tasks-utvidelsen, hastighetsbegrensning og nøkkelhåndtering i produksjon.

## Kildeopphav

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, og
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (avviser en ugyldig `x-mcp-header` ved registrering) og
  `src/mcp/client/auth/utils.py` (`union_scopes` og
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) og
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Mønstrene i laboratoriet følger `02-Security/samples/cimd-dcr-auth` i dette
  depotet, uten å endre det.
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  og [endringsloggen fra 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), og
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Gå tilbake til [leksjonene om avanserte emner](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->