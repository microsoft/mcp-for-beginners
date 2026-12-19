# Gatewaybeleid: autoriseer het verzoek dat een gateway daadwerkelijk doorstuurt

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Veel MCP-implementaties plaatsen een gateway vóór de server. De gateway routeert,
beperkt de frequentie en autoriseert verkeer, vaak zonder JSON te parseren. Sinds
2026-07-28 kopiëren HTTP-clients de JSON-RPC-methode, de tool- of resourcenaam,
en geselecteerde toolargumenten naar HTTP-headers, zodat gateways dit
efficiënt kunnen doen. Die headers zijn beweringen van de client, geen feiten. In dit lab
bouw je een gateway die bewijst dat de headers overeenkomen met de body, het
token verifieert en vervolgens autoriseert op basis van het token en de body die hij doorstuurt, nooit alleen op basis van
een header.

Denk aan de receptie van een kantoorgebouw. Op je bezoekerssticker staat: ‘Verdieping 3,
afspraak met Sam.’ De bewaker controleert of de sticker overeenkomt met de reservering in
het bezoekerslogboek, controleert je identiteitsbewijs en beslist op basis van de reservering en het identiteitsbewijs. Een sticker die niet overeenkomt met de reservering stuurt je terug naar de receptie,
en een sticker op zichzelf opent nooit een deur.
en een sticker op zichzelf opent nooit een deur.

## Leerdoelen

- Controleer `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`en `Mcp-Param-*`
  aan de hand van de JSON-RPC-body, en wijs een afwijking af met HTTP 400 en `-32020`.
- Voorzie een niet-geheim toolargument van de annotatie `x-mcp-header`, en herken de
  annotaties die volgens de specificatie verboden zijn.
- Houd authenticatie (handtekening, uitgever, doelgroep, vervaldatum) gescheiden van
  autorisatie (scopes), en bewijs dat geprojecteerde headers nooit toegang verlenen.
- Geef een `403 insufficient_scope` challenge terug en voer daarna een begrensde stap omhoog uit die
  de verzameling scopes aanvraagt en afhandelt wanneer een gebruiker weigert.
- Geef W3C `traceparent`, `tracestate`door, en `baggage` over de MCP-hop naar een
  downstreamprovider, en laat onderweg gevoelige gegevens achterwege.
- Probeer een schrijfbewerking waarvan het antwoord verloren is gegaan opnieuw met een nieuwe aanvraag-ID en dezelfde
  bewerkingssleutel, zodat de bewerking maar één keer wordt uitgevoerd.

## Vereisten

Voltooi [OAuth-beveiligde MCP-begroeting](../mcp-oauth2-demo/README.md),
[MCP-toolaanvragen routeren](../mcp-routing/README.md), en
[Stateless-aanvragen en expliciete handles](../../03-GettingStarted/17-stateless-core/README.md).
Het [CIMD-autorisatievoorbeeld](../../02-Security/samples/cimd-dcr-auth/README.md)
introduceert de header- en RFC 9207-controles waarop dit lab voortbouwt.

| Taal | Runtime | Vastgezette SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` en `@modelcontextprotocol/client` 2.4.0 | [TypeScript-oplossing](solution/typescript/README.md) |

Je hebt geen cloudabonnement, echte identiteitsprovider of productiegegevens
nodig. Alles draait op `127.0.0.1` met een lokale uitgever waarvan de ondertekeningssleutel bewust openbaar is, dus hergebruik deze nooit. Het Azure API Management-beleid
aan het einde van deze les is een optionele, niet-geteste keuzeopdracht.
aan het einde van deze les is een optionele, niet-geteste keuzeopdracht.

## Verloop van de aanvraag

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

Elke oplossing bestaat uit dezelfde vier onderdelen:

| Onderdeel | Python | TypeScript | Wat het doet |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Valideert, authenticeert en autoriseert, registreert een span en stuurt exact de gecontroleerde bytes door. |
| MCP-server | `server.py` | `src/server.ts` | Biedt `get_forecast(region)` en `book_slot(operation_key, region, slot)`aan, controleert scopes opnieuw en roept de provider aan. |
| Hostclient | `client.py` | `src/client.ts` | Spiegelt headers, schaalt scopes op, geeft tracecontext door en probeert verloren antwoorden veilig opnieuw. |
| Lab-uitgever | `tokens.py` | `src/tokens.ts` | Maakt HS256-tokens aan en verifieert ze, en voert een nep-toestemmings- en code-uitwisseling uit. |

## Het lab uitvoeren

Voer vanuit [`solution/python`](solution/python/README.md)de vastgezette SDK-installatie uit en
start de hostclient. Deze start de provider, de MCP-server en de gateway
op vrije loopbackpoorten.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Verwachte uitvoer:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Uitvoer | Wat het laat zien |
| --- | --- |
| `tools/list` | Geen van beide tools is uitgesloten, dus beide `x-mcp-header` annotaties zijn geldig. |
| `same_trace` | De span van de server deelt de trace-ID van de host. |
| `provider hop` | De host heeft `tenant=contoso,user.email=alice@example.com`verzonden. Alleen het toegestane `tenant` lid heeft de provider bereikt. |
| `step-up consent` | Het token had `forecast:read`. De `book_slot` challenge vroeg om `slots:book`, en de client vroeg de combinatie van beide aan. |
| `book_slot` | De gateway liet het eerste antwoord vallen nadat de reservering was vastgelegd. De nieuwe poging gebruikte een nieuwe aanvraag-ID en dezelfde bewerkingssleutel, zodat de opslagplaats de reservering opnieuw afspeelde in plaats van een tweede te maken. |

De TypeScript-oplossing bevat alleen tests. Voer vanuit
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Controleer de routeringsheaders aan de hand van de body

Een Streamable HTTP-client verstuurt deze headers bij elke POST. Een gateway kan
ze lezen zonder JSON te parseren, dus moet hij eerst bewijzen dat ze kloppen.

| Header | Bron in de body | Vereist bij |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Elke aanvraag |
| `Mcp-Method` | `method` | Elke aanvraag |
| `Mcp-Name` | `params.name` | `tools/call` en `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Een methode die niets benoemt, zoals `tools/list` of `server/discover`, heeft geen
`Mcp-Name`, en de gateway accepteert deze:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Begin met een geldige aanvraag en verander één ding; de gateway weigert deze
voordat er iets wordt doorgestuurd. Dit zijn dezelfde negatieve gevallen die het
[beveiligingsvoorbeeld voor 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
naar zijn server stuurt:

| Wijziging in een geldige aanvraag | Resultaat | Python-test |
| --- | --- | --- |
| Verwijder `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Verstuur `Mcp-Method: tools/list` met een `tools/call` body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Verstuur `tools/call` zonder `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Verstuur `resources/read` met `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Verwijder `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Verstuur `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` met `data.supported` | `test_older_protocol_version_rejected_400_32022` |

De geldige `tools/list` aanvraag hierboven, zonder `Mcp-Name`, is
`test_tools_list_without_mcp_name_passes`.

Voor `resources/read`, `Mcp-Name` bevat de URI, bijvoorbeeld
`Mcp-Name: forecast://regions`. Een waarde die niet als gewone ASCII-tekst kan worden verzonden, gebruikt
de `=?base64?...?=` sentinel; de gateway decodeert deze voordat hij vergelijkt.

De gateway voert de controles in een vaste volgorde uit, en elke fout stopt de
aanvraag voordat er iets wordt doorgestuurd:

1. Wijs een browserverzoek `Origin` (403), een niet-JSON-body (415), of een body groter dan
   64 KB (413).
2. Verifieer het bearer-token (401).
3. Parse één JSON-RPC-aanvraag (`-32700` of `-32600`).
4. Wijs een herhaalde routeringsheader, een ontbrekende `MCP-Protocol-Version`
   (`-32020`)of een versie die de gateway niet ondersteunt af (`-32022`).
5. Controleer `Mcp-Method` en `Mcp-Name` aan de hand van de body (`-32020`).
6. Zoek de tool of methode op in het gatewaybeleid. Alles wat niet is opgenomen, wordt afgewezen
   403 `access_denied`.
7. Controleer elke `Mcp-Param-*` header aan de hand van de toolargumenten (`-32020`).
8. Controleer scopes (403 `insufficient_scope`).
9. Registreer een gateway-span en stuur de gevalideerde bytes door.

Een header die niet overeenkomt met de body krijgt HTTP 400 en een JSON-RPC-fout,
bijvoorbeeld:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Een niet-geheim argument spiegelen met `Mcp-Param-Region`

Een server kan clients vragen een toolargument naar een `Mcp-Param-{Name}`
header te kopiëren. De regio voor de weersverwachting is niet geheim, dus de Python-server annoteert deze:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` geeft vervolgens dit eigenschappenschema terug, waarna de client
`Mcp-Param-Region: north` bij elke aanroep meestuurt:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Volgens de specificatie is een annotatie ongeldig als de waarde leeg is, geen
RFC 9110-token is of hoofdletterongevoelig overeenkomt met een andere annotatie. De annotatie is ook ongeldig voor een
parameter, of voor een eigenschap `number`, `object`die wordt bereikt via `array` of voor een
die wordt bereikt via `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
of `$ref`. Clients moeten een tool met een ongeldige annotatie uit hun
toollijst verwijderen. De Python-SDK gaat verder en weigert de tool te registreren.

> [!IMPORTANT]
> Proxies, load balancers en logs kunnen headerwaarden zien. Annoteer nooit een
> wachtwoord, API-sleutel, token of persoonsgegevens. De specificatie zegt dat servers dit
> **NIET ZOUDEN MOETEN** doen.

De gateway stuurt ook een `Mcp-Param-*` header door die hij niet herkent, zoals de
specificatie vereist, maar die header verandert nooit een beleidsbeslissing.

## Authenticeer en autoriseer daarna op basis van de body

De gateway voert twee afzonderlijke controles uit, en voor elke controle is er een test die de fout
afzonderlijk behandelt.

**Authenticatie** beantwoordt de vraag: ‘Wie doet de aanroep?’ De gateway verifieert de
handtekening, `iss`, `aud`en `exp`. Een token van een andere uitgever wordt afgewezen, zelfs
als het alle scopes bevat; een token dat voor een andere resource is gemaakt, wordt ook afgewezen
omdat de doelgroep de URL van deze gateway moet zijn. Beide krijgen 401 `invalid_token`.
Een aanvraag zonder token krijgt 401 zonder foutcode, plus `scope` en
`resource_metadata` zodat de client weet waar te beginnen:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorisatie** beantwoordt de vraag: ‘Mag deze aanroeper doen wat de body vraagt?’ De gateway
leest de toolnaam uit de body (nadat is gecontroleerd of de headers ermee overeenkomen,) en
zoekt de vereiste scope op. `slots:admin` impliceert `slots:book`, omdat
servers rekening moeten houden met scopehiërarchieën. Bij een ontbrekende scope wordt één
challenge gegeven waarin alle scopes staan die de bewerking vereist:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Geprojecteerde headers verlenen nooit autorisatie. Een aanvraag waarvan de headers
`get_forecast` noemen terwijl de body `book_slot` aanroept, faalt bij de headercontrole voordat
er scopecontroles worden uitgevoerd. De identiteit van de aanroeper komt uitsluitend uit de `sub`
claim van het token. De gateway negeert `clientInfo` en stuurt alleen een allowlist van
headers door, zodat een header zoals `X-User: admin` nooit de server bereikt.

De MCP-server valideert hetzelfde token opnieuw en controleert de scopes opnieuw, zodat een aanvraag
die de gateway omzeilt nog steeds niet meer kan doen dan het token toestaat. Wanneer de
server de provider aanroept, gebruikt deze zijn eigen inloggegevens, nooit het token van de gebruiker.

## Verhoog het toegangsniveau wanneer een scope ontbreekt

Wanneer de host `403 insufficient_scope`ontvangt, doet deze het volgende:

1. Leest `scope` uit de challenge.
2. Vraagt de combinatie aan van de scopes die eerder zijn aangevraagd en de
   uitgedaagde scopes. In Python doet `union_scopes()` van `mcp.client.auth.utils` dit.
3. Voert de toestemmingsstap uit. De lab-uitgever roept een toestemmingscallback aan die een test kan instellen
   om goed te keuren, te weigeren of slechts enkele scopes toe te kennen.
4. Valideert `iss` in het autorisatieantwoord aan de hand van de vastgelegde issuer
   voordat de code wordt ingewisseld (RFC 9207).
5. Probeert de oorspronkelijke aanvraag één keer opnieuw met het nieuwe token en een nieuwe aanvraag-ID.

De client staat één step-up toe per server en bewerking. Als de gebruiker
weigert, geeft de client `StepUpDeclined`af, behoudt het bestaande token en
vraagt niet opnieuw om toestemming voor die bewerking. De aanroepen die het oude token al
toestond, blijven werken. Als de issuer slechts een deel van de scopes verleent, mislukt de retry
opnieuw en stopt de client in plaats van in een lus terecht te komen.

> [!NOTE]
> De lab-issuer heeft geen browserredirect, PKCE, discovery of clientregistratie.
> Hij toont alleen de toestemmings-, samenvoegings- `iss`en retrylogica. Gebruik
> het [CIMD-autorisatievoorbeeld](../../02-Security/samples/cimd-dcr-auth/README.md)
> of een echte identiteitsprovider voor de volledige autorisatiecodestroom.

## Een trace door de MCP-hop heen volgen

De host plaatst W3C-tracecontext in de aanvraag `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Elke hop begint een child-span met dezelfde trace-ID en een nieuwe span-ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

De gateway- en serverspans zijn siblings omdat de gateway de
body ongewijzigd doorstuurt, dus `_meta.traceparent` verwijst nog steeds naar de hostspan. Om de
gateway de parent van de server te maken, zou die de zojuist
gevalideerde body moeten herschrijven.

Tijdens de provider-hop verstuurt de server de trace in standaard HTTP-headers. Hij
stuurt die `tracestate` alleen door als die `traceparent` is geparsed, en behoudt alleen
toegestane baggage-sleutels. Eigenschappen van leden, gescheiden door puntkomma's, worden verwijderd
omdat de sleutel-allowlist die eigenschappen niet toestaat. Dit verwijdert
`user.email` zowel als apart lid als eigenschap van `tenant`Een ongeldige
`traceparent` laat de aanroep niet mislukken. De server begint een nieuwe trace en verwijdert
`tracestate`, zoals W3C Trace Context vereist.

## Een verloren antwoord opnieuw proberen zonder een tweede neveneffect

Op 2026-07-28 gaat door een defecte antwoordstream de aanvraag die in behandeling is verloren. Er is
geen `Last-Event-ID` herhaling. De client moet de aanvraag opnieuw versturen met een nieuwe
aanvraag-ID, dus moet je toepassing retries veilig afhandelen.

De testgateway stuurt een `book_slot` aanroep door, laat de boeking vastleggen en
stuurt daarna een lege eventstream terug. De client ontvangt geen antwoord en geeft
`ResponseLost`af. Vervolgens verstuurt die dezelfde argumenten, inclusief dezelfde
`operation_key`, onder een nieuwe JSON-RPC-ID. De boekingsopslag is geïndexeerd op aanroeper
en bewerkingssleutel, dus geeft de eerste boeking terug met `replayed: true`
in plaats van opnieuw te boeken. Een bijbehorende test toont aan dat een nieuwe sleutel twee keer zou boeken,
en een andere test laat zien dat hergebruik van een sleutel met andere argumenten mislukt.

> [!TIP]
> Genereer de bewerkingssleutel één keer per gebruikersintentie, vóór de eerste
> poging, en hergebruik die voor elke retry van die intentie.

## Normatieve vereisten en labpraktijk

| Regel | Niveau | Bron | Labbewijs |
| --- | --- | --- | --- |
| Verstuur `Mcp-Method` bij elke aanvraag en `Mcp-Name` bij `tools/call`, `resources/read`, en `prompts/get` | VEREIST | [Standaard aanvraagheaders](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routeringstests |
| Wijs een ontbrekende of afwijkende routeringsheader af met 400 en `-32020` | MOET | [Servervalidatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routeringstests |
| Een tussenliggende component die vertrouwt op gespiegelde headers, wijst een ontbrekende of oudere versie af | ZOU MOETEN | [Servervalidatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versietests |
| Servers mogen parameters annoteren; clients spiegelen die en laten tools met ongeldige annotaties weg | MAG / MOET | [Aangepaste headers uit toolparameters](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tests |
| Annoteer geen gevoelige parameters | ZOU NIET MOETEN | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` is de enige geannoteerde waarde |
| Valideer headerwaarden aan de hand van de body; stuur niet-herkende `Mcp-Param-*` headers door | MOET | [Servergedrag voor aangepaste headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tests |
| Valideer de `Origin` header en wijs een ongeldige header af met 403 | MOET | [Beveiliging en endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origintest |
| Valideer de tokenaudience; retourneer 401 voor een ongeldig of verlopen token | MOET | [Tokenafhandeling](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authenticatietests |
| Geef het token van de client niet door aan een upstream-API | MAG NIET | [Beveiligingsoverwegingen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test van providerreferenties |
| Retourneer 403 met `insufficient_scope`, `scope`, en `resource_metadata`, met alle benodigde scopes in één challenge | ZOU MOETEN | [Fouten wegens onvoldoende scopes tijdens runtime](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scopetests |
| Houd rekening met scopehiërarchieën | MOET | [Step-up-autorisatiestroom](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Vraag de unie van scopes aan, probeer hoogstens een paar keer opnieuw en houd pogingen bij | ZOU MOETEN | [Step-up-autorisatiestroom](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Step-uptests |
| Valideer een aanwezige `iss` voordat de code wordt ingewisseld | MOET | [Validatie van autorisatieantwoord](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207-tests |
| Wanneer aanwezig, `traceparent`, `tracestate`, en `baggage` volgen W3C-indelingen | MOET | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Tracetests |
| Verstuur een aanvraag uit een defecte stream opnieuw met een nieuwe aanvraag-ID | MOET | [Wijzigingslogitem 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Tests voor verloren antwoorden |
| Weiger onbekende tools, gebruik een allowlist voor doorgestuurde headers, filter baggage en gebruik een bewerkingssleutel | Praktijk | Dit lab | Alle testgroepen |

## De controles koppelen aan Azure API Management (optioneel)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) schetst dezelfde controles als een Azure API
Management-beleid, volgens
[De APIM-grens configureren](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Het gebruikt `validate-jwt` voor authenticatie, parseert de body met
`preserveContent: true`, vergelijkt `Mcp-Method`, `Mcp-Name`, en
`Mcp-Param-Region` met de body, controleert scopes aan de hand van het gevalideerde token en
stuurt de aanvraag door met `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` is een niet-geteste keuzeopdracht. Deze is niet geïmplementeerd of uitgevoerd. Test
> deze in een niet-productie-API Management-instantie voordat je erop vertrouwt. De
> Python- en TypeScript-tests vormen het referentiegedrag.

## SDK-verschillen die opvallen

- **Ongeldige annotaties:** Python geeft `InvalidSignature` wanneer je
  de tool registreert. TypeScript 2.4.0 registreert een waarschuwing en registreert de tool toch, dus controleert de
  TypeScript-test de eigen annotatiescanner van de gateway.
- **Routeringscontroles:** Pythons `classify_inbound_request()` controleert `Mcp-Name`.
  De TypeScript-SDK houdt zijn aanwezigheids- en naamcontroles intern, dus
  `src/gateway.ts` voert die zelf uit.
- **Challenge bij ontbrekend token:** Beide lab-gateways versturen geen foutcode wanneer het
  token ontbreekt, zoals RFC 6750 sectie 3.1 aanbeveelt. De eigen
  van de TypeScript-SDK `requireBearerAuth` voegt `invalid_token`.
- **Topologie:** Python voert de gateway, server en provider uit als drie
  loopback-listeners. TypeScript voert alleen de gateway uit op loopback en roept
  de server en provider in hetzelfde proces aan.

## Het gedrag controleren

Python heeft 44 tests in `test_gateway.py`, en TypeScript heeft 27 tests in
`test/gateway.test.ts`. Ze werken offline en gebruiken tijdelijke loopback-poorten.

| Criterium | Python-test | TypeScript-test |
| --- | --- | --- |
| Een geldige aanvraag zonder `Mcp-Name` slaagt | `test_tools_list_without_mcp_name_passes` | "tools/lijst zonder Mcp-Name slaagt" |
| `Mcp-Name` is de URI op `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Niet overgezet |
| Ontbrekende of afwijkende `Mcp-Method` krijgt 400 en `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "ontbrekende Mcp-Method wordt afgewezen met 400 en -32020", "Mcp-Method die niet overeenkomt met de body wordt afgewezen" |
| Ontbrekende of afwijkende `Mcp-Name` wordt afgewezen en niet doorgestuurd | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name die niet overeenkomt met de body wordt afgewezen en niet doorgestuurd", "een tools/aanroep zonder Mcp-Name wordt afgewezen en niet doorgestuurd" |
| Protocolversie wordt gecontroleerd | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "ontbrekende protocolversie geeft -32020 en een oudere versie geeft -32022" |
| Dubbele headers, `Origin`, en GET worden afgewezen | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "een dubbele routeringsheader wordt afgewezen" |
| Een geldige `Mcp-Param-Region` annotatie wordt gespiegeld en gevalideerd | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "het vermelde schema bevat x-mcp-header en de SDK-client spiegelt dit" |
| Een ongeldige annotatie wordt afgewezen | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "geldige en ongeldige x-mcp-header-annotaties" |
| Een header-/body-afwijking of ontbrekende `Mcp-Param` header wordt afgewezen | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "een Region-header die niet overeenkomt met de body wordt afgewezen en niet doorgestuurd", "een ontbrekende Region-header wordt afgewezen" |
| Een niet-herkende `Mcp-Param` header wordt doorgestuurd en verleent geen rechten | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Niet overgezet |
| Authenticatie: ontbrekend token, issuer, audience, vervaldatum, handtekening | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "een ontbrekend token geeft 401 met resource-metadata en geen foutcode", "een token van de verkeerde issuer geeft 401, zelfs met alle scopes", "een token voor een andere resource geeft 401", "een verlopen token geeft 401" |
| Autorisatie: scopes, gescheiden van de issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "een ontbrekende scope geeft 403 insufficient_scope met de aan te vragen scope" |
| Geprojecteerde headers en `clientInfo` verlenen geen autorisatie | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "geprojecteerde headers verlenen geen autorisatie: headers noemen een toegestane tool, de body noemt een andere", "de identiteit komt uit het token, niet uit clientInfo of een header" |
| De server controleert scopes opnieuw | `test_server_rechecks_scope_when_gateway_bypassed` | "de server controleert scopes opnieuw wanneer de gateway wordt omzeild" |
| Step-up: challenge, toestemming, unie, één retry | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, toestemming, unie van scopes en één retry" |
| Een step-up-weigering behoudt bestaande toegang en leidt niet tot een lus | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "een weigering behoudt bestaande toegang en leidt niet tot een lus" |
| Step-up-retries zijn begrensd | `test_step_up_bounded_when_issuer_grants_subset` | "retries zijn begrensd wanneer de issuer slechts een deelverzameling verleent" |
| RFC 9207 `iss` wordt gecontroleerd vóór de code-uitwisseling | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: een onjuiste of ontbrekende iss stopt vóór de tokenuitwisseling" |
| Dezelfde trace-ID en correcte parent-koppelingen naar de provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "dezelfde trace-ID, nieuwe span-ID's, tracestate behouden, gevoelige baggage verwijderd" |
| `tracestate` behouden, gevoelige baggage verwijderd, gebruikerstoken niet doorgestuurd | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "dezelfde trace-ID, nieuwe span-ID's, tracestate behouden, gevoelige baggage verwijderd" |
| Een ongeldige `traceparent` begint een nieuwe trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | "een ongeldige traceparent begint een nieuwe trace in plaats van de aanroep te laten mislukken" |
| Verloren antwoord: nieuwe ID, dezelfde sleutel, één neveneffect, geen `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "nieuwe aanvraag-ID, dezelfde bewerkingssleutel, één boeking" |
| Een verloren antwoord zonder resterende pogingen veroorzaakt `ResponseLost` | `test_fresh_key_retry_would_double_book` | "een verloren antwoord wordt weergegeven als ResponseLost wanneer de pogingen op zijn" |
| Een nieuwe sleutel boekt twee keer, en een hergebruikte sleutel met nieuwe argumenten mislukt | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Niet overgezet |
| De gedocumenteerde demo-uitvoer komt overeen | `test_documented_demo_output` | Niet van toepassing |

## Wat dit lab niet behandelt

- Een echte identiteitsprovider, browseromleidingen, PKCE, autorisatieserver
  detectie, clientregistratie en vernieuwingstokens.
- Een OpenTelemetry-SDK en exporter. Het lab registreert spans in het geheugen, zodat tests
  deze kunnen controleren.
- Responsecaching bij de gateway. Controleer voor elk resultaat de `cacheScope` voordat een
  gedeelde tussenliggende cache het opslaat.
- De Tasks-extensie, snelheidslimieten en sleutelbeheer voor productie.

## Herkomst van de bron

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, en
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (wijst een ongeldige `x-mcp-header` bij registratie) en
  `src/mcp/client/auth/utils.py` (`union_scopes` en
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) en
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- De patronen van het lab volgen `02-Security/samples/cimd-dcr-auth` in deze
  repository, zonder deze te wijzigen.
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  en de [changelog van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), en
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Keer terug naar de [lessen over geavanceerde onderwerpen](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->