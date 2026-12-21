# Sera ya lango: idhinisha ombi ambalo lango linapeleka kwa hakika

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uwekaji mwingi wa MCP huweka lango mbele ya seva. Lango huelekeza
trafiki, huiwekea vikomo vya kasi na kuiidhinisha, mara nyingi bila kuchanganua JSON. Tangu
2026-07-28, wateja wa HTTP hunakili njia ya JSON-RPC, jina la zana au rasilimali,
na hoja teule za zana kwenye vichwa vya HTTP ili lango liweze kufanya hivi
kwa gharama ndogo. Vichwa hivyo ni madai yanayotolewa na mteja, si ukweli. Katika maabara hii,
utajenga lango linalothibitisha kuwa vichwa vinalingana na mwili, kuthibitisha
tokeni, kisha kuidhinisha kwa kutumia tokeni na mwili unaopelekwa, kamwe si
kwa kutegemea kichwa pekee.

Fikiria dawati la mapokezi la jengo la ofisi. Kibandiko chako cha mgeni kinasema "Ghorofa ya 3,
mkutano na Sam." Mlinzi hukagua kuwa kibandiko kinalingana na nafasi iliyowekwa kwenye
rejista ya wageni, hukagua kitambulisho chako, kisha hufanya uamuzi kwa kutumia nafasi iliyowekwa na kitambulisho
chako. Kibandiko kisicholingana na nafasi iliyowekwa hukurudisha mapokezi,
na kibandiko pekee hakiwezi kamwe kufungua mlango.

## Malengo ya kujifunza

- Kagua `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, na `Mcp-Param-*`
  dhidi ya mwili wa JSON-RPC, na ukatae kutolingana kwa HTTP 400 na `-32020`.
- Weka maelezo kwenye hoja ya zana isiyo ya siri kwa kutumia `x-mcp-header`, na utambue
  maelezo ambayo vipimo vinakataza.
- Tenganisha uthibitishaji (saini, mtoaji, hadhira, muda wa kuisha) na
  uidhinishaji (wigo), na thibitisha kuwa vichwa vilivyokadiriwa havitoi kamwe ruhusa ya kufikia.
- Rejesha `403 insufficient_scope` changamoto, kisha tekeleza hatua ya ziada yenye ukomo inayo
  omba jumla ya wigo na kushughulikia mtumiaji anayekataa.
- Peleka `traceparent`, `tracestate`, na `baggage` kupitia hatua ya MCP hadi kwa
  mtoa huduma wa chini, na uondoe taarifa nyeti njiani.
- Rudia jaribio la uandishi ambalo jibu lake lilipotea kwa kutumia kitambulisho kipya cha ombi na ufunguo uleule wa
  operesheni, ili uandishi ufanyike mara moja.

## Mahitaji ya awali

Kamilisha [salamu ya MCP inayolindwa na OAuth](../mcp-oauth2-demo/README.md),
[Elekeza maombi ya zana za MCP](../mcp-routing/README.md), na
[Maombi yasiyo na hali na vishikio vilivyo wazi](../../03-GettingStarted/17-stateless-core/README.md).
Sampuli ya uidhinishaji ya [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
inaanzisha ukaguzi wa vichwa na RFC 9207 ambao somo hili linajenga juu yake.

| Lugha | Mazingira ya utekelezaji | SDK iliyofungwa kwenye toleo mahususi | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` na `@modelcontextprotocol/client` 2.4.0 | [Suluhisho la TypeScript](solution/typescript/README.md) |

Huhitaji usajili wa huduma ya wingu, mtoa huduma halisi wa utambulisho, wala
vitambulisho vya uzalishaji. Kila kitu hufanya kazi kwenye `127.0.0.1` na mtoaji wa ndani ambaye ufunguo wake wa kusaini
umewekwa wazi kimakusudi, kwa hiyo usiutumia tena kamwe. Sera ya Azure API Management
mwishoni mwa somo hili ni chaguo la ziada ambalo halijajaribiwa.

## Jinsi ombi linavyopita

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

Kila suluhisho lina sehemu nne zinazofanana:

| Sehemu | Python | TypeScript | Kazi yake |
| --- | --- | --- | --- |
| Lango | `gateway.py` | `src/gateway.ts` | Huthibitisha uhalali, huthibitisha utambulisho, huidhinisha, hurekodi span, na kupeleka baiti zilezile ilizokagua. |
| Seva ya MCP | `server.py` | `src/server.ts` | Hutoa `get_forecast(region)` na `book_slot(operation_key, region, slot)`, hukagua tena wigo, na huita mtoa huduma. |
| Mteja mwenyeji | `client.py` | `src/client.ts` | Huakisi vichwa, huongeza wigo, hueneza muktadha wa ufuatiliaji, na hujaribu tena majibu yaliyopotea kwa usalama. |
| Mtoaji wa maabara | `tokens.py` | `src/tokens.ts` | Hutoa na kuthibitisha tokeni za HS256, na huendesha idhini bandia na ubadilishanaji wa msimbo. |

## Endesha maabara

Kutoka kwenye [`solution/python`](solution/python/README.md), sakinisha SDK iliyofungwa kwenye toleo mahususi na
uendeshe mteja mwenyeji. Huanza mtoa huduma, seva ya MCP na lango
kwenye milango ya loopback isiyolipishwa.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Matokeo yanayotarajiwa:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Matokeo | Yanachoonyesha |
| --- | --- |
| `tools/list` | Hakuna kati ya zana hizo mbili iliyozuiwa, kwa hiyo maelezo yote mawili `x-mcp-header` ni halali. |
| `same_trace` | Span ya seva inashiriki kitambulisho cha ufuatiliaji cha mwenyeji. |
| `provider hop` | Mwenyeji alituma `tenant=contoso,user.email=alice@example.com`. Ni `tenant` mshiriki aliyeruhusiwa pekee aliyefika kwa mtoa huduma. |
| `step-up consent` | Tokeni ilikuwa na `forecast:read`. `book_slot` Changamoto iliomba `slots:book`, na mteja aliomba jumla ya vyote viwili. |
| `book_slot` | Lango lilitupa jibu la kwanza baada ya nafasi ya kuweka nafasi kuthibitishwa. Jaribio tena lilitumia kitambulisho kipya cha ombi na ufunguo uleule wa operesheni, kwa hiyo hifadhi ilirejesha nafasi iliyowekwa badala ya kuunda nyingine. |

Suluhisho la TypeScript lina majaribio pekee. Kutoka kwenye
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kagua vichwa vya uelekezaji dhidi ya mwili

Mteja wa Streamable HTTP hutuma vichwa hivi kwa kila POST. Lango linaweza
kuvisoma bila kuchanganua JSON, kwa hiyo lazima kwanza lithibitishe kuwa ni vya kweli.

| Kichwa | Chanzo katika mwili | Kinahitajika kwenye |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Kila ombi |
| `Mcp-Method` | `method` | Kila ombi |
| `Mcp-Name` | `params.name` | `tools/call` na `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Njia isiyotaja kitu chochote, kama vile `tools/list` au `server/discover`, haina
`Mcp-Name`, na lango huikubali:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Anza na ombi halali, badilisha kitu kimoja, na lango hulikataa
kabla ya kupeleka chochote. Hizi ndizo hali zilezile hasi ambazo
[sampuli ya usalama ya 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
hutuma kwa seva yake:

| Mabadiliko kwenye ombi halali | Matokeo | Jaribio la Python |
| --- | --- | --- |
| Ondoa `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Tuma `Mcp-Method: tools/list` na `tools/call` mwili | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Tuma `tools/call` bila `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Tuma `resources/read` na `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Ondoa `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Tuma `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` na `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Ombi halali `tools/list` hapo juu, lisilo na `Mcp-Name`, ni
`test_tools_list_without_mcp_name_passes`.

Kwa `resources/read`, `Mcp-Name` hubeba URI, kwa mfano
`Mcp-Name: forecast://regions`. Thamani isiyoweza kusafirishwa kama ASCII ya kawaida hutumia
kiashiria `=?base64?...?=` , na lango huifasiri kabla ya kulinganisha.

Lango hutekeleza ukaguzi wake kwa mpangilio usiobadilika, na kila hitilafu husimamisha
ombi kabla chochote hakijapelekwa:

1. Kataa ombi la kivinjari `Origin` (403), mwili usio wa JSON (415), au mwili unaozidi
   KB 64 (413).
2. Thibitisha tokeni ya bearer (401).
3. Changanua ombi moja la JSON-RPC (`-32700` au `-32600`).
4. Kataa kichwa cha uelekezaji kilichojirudia, `MCP-Protocol-Version`
   (`-32020`)isiyokuwapo, au toleo ambalo lango haliungi mkono (`-32022`).
5. Kagua `Mcp-Method` na `Mcp-Name` dhidi ya mwili (`-32020`).
6. Tafuta zana au njia kwenye sera ya lango. Kitu chochote kisichoorodheshwa hukataliwa
   403 `access_denied`.
7. Kagua kila kichwa cha `Mcp-Param-*` dhidi ya hoja za zana (`-32020`).
8. Kagua wigo (403 `insufficient_scope`).
9. Rekodi span ya lango na upeleke baiti zilizothibitishwa.

Kichwa kisicholingana na mwili hupata HTTP 400 na hitilafu ya JSON-RPC,
kwa mfano:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Akisi hoja isiyo ya siri kwa kutumia `Mcp-Param-Region`

Seva inaweza kuwaomba wateja kunakili hoja ya zana kwenye `Mcp-Param-{Name}`
kichwa. Eneo la utabiri wa hali ya hewa si siri, kwa hiyo seva ya Python huweka maelezo yake:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` kisha hurejesha skima hii ya sifa, na mteja hutuma
`Mcp-Param-Region: north` kwa kila mwito:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Vipimo hufanya maelezo kuwa batili ikiwa thamani yake ni tupu, si
tokeni ya RFC 9110, au inajirudia na maelezo mengine bila kujali herufi kubwa au ndogo. Pia ni
batili kwenye `number`, `object`, au kigezo cha `array` , au kwenye sifa
inayofikiwa kupitia `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
au `$ref`. Wateja lazima waondoe zana yenye maelezo batili kwenye
orodha ya zana zao. SDK ya Python huenda mbali zaidi na hukataa kusajili zana hiyo.

> [!IMPORTANT]
> Wakala wa kati, visawazishaji mizigo na kumbukumbu za shughuli zinaweza kuona thamani za vichwa. Usiweke kamwe maelezo kwenye
> nenosiri, ufunguo wa API, tokeni au data ya kibinafsi. Vipimo vinasema seva
> **HAIPASWI** kufanya hivi.

Lango pia hupeleka kichwa cha `Mcp-Param-*` ambacho halikitambui, kama
vipimo vinavyotaka, lakini kichwa hicho hakibadilishi kamwe uamuzi wa sera.

## Thibitisha utambulisho, kisha idhinisha kwa kutumia mwili

Lango hutekeleza ukaguzi mbili tofauti, na jaribio hukagua kila hitilafu kivyake.
bila kutegemea nyingine.

**Uthibitishaji** hujibu swali "Nani anayepiga simu?" Lango huthibitisha
saini, `iss`, `aud`, na `exp`. Tokeni kutoka kwa mtoaji mwingine hushindwa hata
ikiwa ina kila wigo, na tokeni iliyotolewa kwa rasilimali nyingine hushindwa
kwa sababu hadhira lazima iwe URL ya lango hili. Zote mbili hupata 401 `invalid_token`.
Ombi lisilo na tokeni hupata 401 bila msimbo wa hitilafu, pamoja na `scope` na
`resource_metadata` ili mteja ajue aanzie wapi:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Uidhinishaji** hujibu swali "Je, mpigaji huyu anaruhusiwa kufanya kile ambacho mwili unaomba?" Lango
husoma jina la zana kutoka kwenye mwili (baada ya kuthibitisha kuwa vichwa vinalingana nalo) na
hutafuta wigo unaohitajika. `slots:admin` humaanisha `slots:book`, kwa sababu
seva lazima zizingatie ngazi za wigo. Wigo usipokuwapo, changamoto moja
huorodhesha kila wigo unaohitajika kwa operesheni:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Vichwa vilivyokadiriwa haviidhinishi kamwe. Ombi ambalo vichwa vyake vinataja
`get_forecast` lakini mwili unaita `book_slot` hushindwa ukaguzi wa vichwa kabla
mantiki yoyote ya wigo haijaanza kutekelezwa. Utambulisho wa mpigaji hutoka tu kwenye dai la `sub`
tokeni. Lango hupuuza `clientInfo` na hupeleka vichwa vilivyo kwenye orodha ya ruhusa pekee
, kwa hiyo kichwa kama `X-User: admin` hakifiki kamwe kwa seva.

Seva ya MCP huthibitisha tena tokeni ileile na hukagua tena wigo, kwa hiyo ombi
linalopita bila kupitia lango bado haliwezi kufanya zaidi ya kile ambacho tokeni yake inaruhusu. Seva
inapopiga simu kwa mtoa huduma, hutumia kitambulisho chake yenyewe, kamwe si tokeni ya mtumiaji.

## Ongeza ruhusa wakati wigo haupo

Mwenyeji anapopata `403 insufficient_scope`, hufanya yafuatayo:

1. Husoma `scope` kutoka kwenye changamoto.
2. Huomba jumla ya wigo iliyoomba awali na wigo iliyo kwenye changamoto.
   Katika Python, `union_scopes()` kutoka `mcp.client.auth.utils` hufanya hivi.
3. Huendesha idhini. Mtoaji wa maabara huita kitendakazi cha kurudisha idhini ambacho jaribio linaweza kuweka
   kiidhinishe, kikatae, au kitoe baadhi tu ya wigo.
4. Huthibitisha `iss` katika jibu la uidhinishaji dhidi ya mtoaji aliyerekodiwa
   kabla haijatumia msimbo (RFC 9207).
5. Hujaribu tena ombi la awali mara moja kwa kutumia tokeni mpya na kitambulisho kipya cha ombi.

Mteja huruhusu hatua moja ya kuongeza ruhusa kwa kila seva na operesheni. Mtumiaji ak
akikataa, mteja huibua `StepUpDeclined`, huhifadhi tokeni yake iliyopo, na
hauombi tena kwa operesheni hiyo. Simu ambazo tokeni ya zamani tayari
iliruhusu huendelea kufanya kazi. Mtoaji akitoa baadhi tu ya wigo wa ruhusa, jaribio jipya
hushindwa tena na mteja husimama badala ya kuendelea kujirudia.

> [!NOTE]
> Mtoaji wa majaribio hana uelekezaji upya wa kivinjari, PKCE, ugunduzi, wala usajili wa mteja.
> Unaonyesha tu mantiki ya idhini, muungano, `iss`, na jaribio jipya. Tumia
> mfano wa uidhinishaji wa [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> au mtoa huduma halisi wa utambulisho kwa mtiririko kamili wa msimbo wa uidhinishaji.

## Peleka ufuatiliaji kwenye hatua ya MCP

Mwenyeji huweka muktadha wa ufuatiliaji wa W3C kwenye ombi la `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Kila hatua huanza kipindi mtoto chenye kitambulisho kilekile cha ufuatiliaji na kitambulisho kipya cha kipindi:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Vipindi vya lango na seva ni ndugu kwa sababu lango husambaza mwili wa ombi bila kuubadilisha, kwa hiyo
bado hutaja kipindi cha mwenyeji. Ili kufanya `_meta.traceparent` lango liwe mzazi wa seva, lingelazimika kuandika upya mwili wa ombi ambalo limethibitisha hivi punde.
lango liwe mzazi wa seva, lingelazimika kuandika upya mwili wa ombi ambalo limethibitisha hivi punde.
lango liwe mzazi wa seva, lingelazimika kuandika upya mwili wa ombi ambalo limethibitisha hivi punde.

Kwenye hatua ya mtoa huduma, seva hutuma ufuatiliaji kwenye vichwa vya kawaida vya HTTP. Husambaza
hupeleka `tracestate` tu wakati `traceparent` imechanganuliwa, na huhifadhi tu
vitufe vya baggage vilivyo kwenye orodha iliyoruhusiwa. Huondoa sifa za vipengee zinazotenganishwa kwa nusukoloni
kwa sababu orodha ya vitufe iliyoruhusiwa haiidhinishi sifa hizo. Hii huondoa
`user.email` kama kipengee tofauti na kama sifa ya `tenant`. Iwapo
`traceparent` haishindwi. Seva huanzisha ufuatiliaji mpya na kuondoa
`tracestate`, kama W3C Trace Context inavyotaka.

## Jaribu tena baada ya jibu kupotea bila kutekeleza athari mara ya pili

Tarehe 2026-07-28, mtiririko wa majibu ulioharibika hupoteza ombi linalochakatwa. Hakuna
kurudia `Last-Event-ID` kwa kutumia kitambulisho kipya cha
ombi, kwa hiyo programu yako lazima ihakikishe jaribio jipya ni salama.

Lango la majaribio husambaza simu ya `book_slot` , huruhusu uhifadhi wa nafasi kukamilika, kisha
hurudisha mtiririko wa matukio ulio tupu. Mteja haoni jibu na huibua
`ResponseLost`. Kisha hutuma hoja zilezile, ikijumuisha
`operation_key`, chini ya kitambulisho kipya cha JSON-RPC. Hifadhi ya nafasi huorodheshwa kwa mpigaji simu
na ufunguo wa operesheni, kwa hiyo hurudisha nafasi ya kwanza kwa kutumia `replayed: true`
badala ya kuhifadhi nafasi tena. Jaribio linalolingana linaonyesha kuwa ufunguo mpya ungehifadhi nafasi mara mbili, na jingine linaonyesha kuwa kutumia tena ufunguo wenye hoja tofauti husababisha hitilafu.
Badala ya kuhifadhi nafasi tena. Jaribio linalolingana linaonyesha kuwa ufunguo mpya ungehifadhi nafasi mara mbili, na jingine linaonyesha kuwa kutumia tena ufunguo wenye hoja tofauti husababisha hitilafu.

> [!TIP]
> Tengeneza ufunguo wa operesheni mara moja kwa kila nia ya mtumiaji, kabla ya jaribio la kwanza,
> na uutumie tena katika kila jaribio la nia hiyo.

## Mahitaji ya lazima na mazoezi ya maabara

| Kanuni | Kiwango | Chanzo | Ushahidi wa maabara |
| --- | --- | --- | --- |
| Tuma `Mcp-Method` kwa kila ombi na `Mcp-Name` kwenye `tools/call`, `resources/read`, na `prompts/get` | INAHITAJIKA | [Vichwa vya kawaida vya ombi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Majaribio ya uelekezaji |
| Kataa kichwa cha uelekezaji kisichokuwepo au kisicholingana kwa kutumia 400 na `-32020` | LAZIMA | [Uthibitishaji wa seva](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Majaribio ya uelekezaji |
| Kiunganishi kinachotegemea vichwa vilivyoakisiwa hukataa toleo lisilokuwepo au la zamani | INAPASWA | [Uthibitishaji wa seva](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Majaribio ya toleo |
| Seva zinaweza kuweka maelezo kwenye vigezo; wateja huyaakisi na kuondoa zana zenye maelezo batili | INAWEZA / LAZIMA | [Vichwa maalum kutoka kwenye vigezo vya zana](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ya majaribio |
| Usiweke maelezo kwenye vigezo nyeti | HAIPASWI | [Zana: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ndiyo thamani pekee iliyo na maelezo |
| Thibitisha thamani za vichwa dhidi ya mwili wa ombi; sambaza vichwa visivyotambuliwa `Mcp-Param-*` vichwa | LAZIMA | [Tabia ya seva kwa vichwa maalum](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ya majaribio |
| Thibitisha kichwa cha `Origin` na ukatae kisicho halali kwa kutumia 403 | LAZIMA | [Usalama na kituo cha mwisho](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Jaribio la Origin |
| Thibitisha hadhira ya tokeni; rudisha 401 kwa tokeni batili au iliyoisha muda wake | LAZIMA | [Ushughulikiaji wa tokeni](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Majaribio ya uthibitishaji |
| Usipitishie tokeni ya mteja kwenye API ya juu | HAIRUHUSIWI | [Mazingatio ya usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Jaribio la kitambulisho cha mtoa huduma |
| Rudisha 403 pamoja na `insufficient_scope`, `scope`, na `resource_metadata`, ukiorodhesha wigo wote unaohitajika katika changamoto moja | INAPASWA | [Hitilafu za muda wa utekelezaji za wigo usiotosha](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Majaribio ya wigo |
| Zingatia ngazi za wigo | LAZIMA | [Mtiririko wa uidhinishaji wa kuongeza ruhusa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` la majaribio |
| Omba muungano wa wigo, jaribu tena mara chache tu, na fuatilia majaribio | INAPASWA | [Mtiririko wa uidhinishaji wa kuongeza ruhusa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Majaribio ya kuongeza ruhusa |
| Thibitisha `iss` iliyopo kabla ya kutumia msimbo | LAZIMA | [Uthibitishaji wa jibu la uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Majaribio ya RFC 9207 |
| Ikiwepo, `traceparent`, `tracestate`, na `baggage` fuata miundo ya W3C | LAZIMA | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Majaribio ya ufuatiliaji |
| Toa tena ombi kutoka kwenye mtiririko ulioharibika kwa kutumia kitambulisho kipya cha ombi | LAZIMA | [Kipengee cha 9 cha kumbukumbu ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Majaribio ya majibu yaliyopotea |
| Kataa zana zisizojulikana, ruhusu vichwa vinavyosambazwa vilivyo kwenye orodha, chuja baggage, tumia ufunguo wa operesheni | Mazoezi | Maabara hii | Vikundi vyote vya majaribio |

## Linganishia ukaguzi na Azure API Management (si lazima)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) inaonyesha ukaguzi huohuo kama
sera ya Azure API Management, kwa kufuata
[Sanidi mpaka wa APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Inatumia `validate-jwt` kwa uthibitishaji, huchanganua mwili kwa kutumia
`preserveContent: true`, hulinganisha `Mcp-Method`, `Mcp-Name`, na
`Mcp-Param-Region` na mwili, hukagua wigo kutoka kwenye tokeni iliyothibitishwa, na
hutuma ombi kwa kutumia `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ni zoezi la hiari ambalo halijajaribiwa. Halikuwekwa wala kuendeshwa. Ijaribu
> kwenye hali ya API Management isiyo ya uzalishaji kabla ya kuitegemea. Majaribio ya
> Python na TypeScript ndiyo tabia ya marejeo.

## Tofauti za SDK utakazoziona

- **Maelezo batili:** Python huibua `InvalidSignature` unaposajili
  zana. TypeScript 2.4.0 huandika onyo kwenye kumbukumbu na huisajili hata hivyo, kwa hiyo
  jaribio la TypeScript hukagua kichanganuzi chake cha maelezo cha lango.
- **Ukaguzi wa uelekezaji:** ya Python `classify_inbound_request()` hukagua `Mcp-Name`.
  SDK ya TypeScript huweka ukaguzi wa uwepo na jina ndani yake, kwa hiyo
  `src/gateway.ts` huzifanya yenyewe.
- **Changamoto ya tokeni isiyokuwepo:** Lango zote mbili za maabara hazitumi msimbo wa hitilafu tokeni
  inapokosekana, kama inavyopendekezwa na RFC 6750 sehemu ya 3.1. SDK ya TypeScript ina
  yake `requireBearerAuth` huongeza `invalid_token`.
- **Topolojia:** Python huendesha lango, seva na mtoa huduma kama wasikilizaji watatu wa loopback. TypeScript huendesha lango pekee kwenye loopback na kuwasiliana na
  seva na mtoa huduma ndani ya mchakato.
  seva na mtoa huduma ndani ya mchakato.

## Thibitisha tabia

Python ina majaribio 44 kwenye `test_gateway.py`, na TypeScript ina majaribio 27 kwenye
`test/gateway.test.ts`. Hayahitaji mtandao na hutumia milango ya muda ya loopback.

| Kigezo | Jaribio la Python | Jaribio la TypeScript |
| --- | --- | --- |
| Ombi halali lisilo na `Mcp-Name` hufaulu | `test_tools_list_without_mcp_name_passes` | "orodha ya zana/bila Mcp-Name hufaulu" |
| `Mcp-Name` ndiyo URI kwenye `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Haijahamishwa |
| Isiyokuwepo au isiyolingana `Mcp-Method` husababisha 400 na `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method iliyokosekana hukataliwa kwa 400 na -32020", "Mcp-Method isiyolingana na mwili wa ombi hukataliwa" |
| Isiyokuwepo au isiyolingana `Mcp-Name` hukatazwa na haisambazwi | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name isiyolingana na mwili wa ombi hukataliwa na haisambazwi", "simu ya zana/bila Mcp-Name hukataliwa na haisambazwi" |
| Toleo la itifaki hukaguliwa | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "toleo la itifaki likikosekana ni -32020 na la zamani ni -32022" |
| Vichwa vinavyojirudia, `Origin`, na GET hukataliwa | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "kichwa cha uelekezaji kinachojirudia hukataliwa" |
| Halali `Mcp-Param-Region` maelezo yanaakisiwa na kuthibitishwa | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "schema iliyoorodheshwa ina x-mcp-header na mteja wa SDK hukiaakisi" |
| Maelezo batili hukataliwa | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "maelezo halali na batili ya x-mcp-header" |
| Kichwa/kutolingana kwa mwili au kutokuwepo kwa `Mcp-Param` kichwa hukataliwa | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "kichwa cha Region kisicholingana na mwili wa ombi hukataliwa na hakisambazwi", "kichwa cha Region kisichokuwepo hukataliwa" |
| Kisichotambuliwa `Mcp-Param` kichwa husambazwa na hakitoi ruhusa yoyote | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Haijahamishwa |
| Uthibitishaji: tokeni, mtoaji, hadhira, muda wa kuisha au sahihi haipo | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "tokeni ikikosekana hupata 401 yenye metadata ya rasilimali na bila msimbo wa hitilafu", "tokeni kutoka kwa mtoaji asiye sahihi hupata 401 hata ikiwa ina wigo wote", "tokeni ya rasilimali nyingine hupata 401", "tokeni iliyoisha muda wake hupata 401" |
| Uidhinishaji: wigo, unaohifadhiwa tofauti na mtoaji | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "wigo ukikosekana hupata 403 insufficient_scope pamoja na wigo wa kuomba" |
| Vichwa vilivyokadiriwa na `clientInfo` haviidhinishi | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "vichwa vilivyokadiriwa havitoi ruhusa: vichwa hutaja zana inayoruhusiwa, mwili hutaja nyingine", "utambulisho hutokana na tokeni, si clientInfo au kichwa" |
| Seva hukagua tena wigo | `test_server_rechecks_scope_when_gateway_bypassed` | "seva hukagua tena wigo lango linapokwepwa" |
| Kuongeza ruhusa: changamoto, idhini, muungano, jaribio moja tena | `test_step_up_challenge_consent_union_and_single_retry` | "changamoto, idhini, muungano wa wigo, na jaribio moja tena" |
| Kukataa kuongeza ruhusa huhifadhi ufikiaji uliopo na hakusababishi mzunguko | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "kukataa huhifadhi ufikiaji uliopo na hakusababishi mzunguko" |
| Majaribio mapya ya kuongeza ruhusa yana kikomo | `test_step_up_bounded_when_issuer_grants_subset` | "majaribio mapya yana kikomo mtoaji anapotoa sehemu tu ya wigo" |
| RFC 9207 `iss` hukaguliwa kabla ya kubadilishana msimbo | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss isiyo sahihi au isiyokuwepo husimamisha mchakato kabla ya kubadilishana tokeni" |
| Kitambulisho kilekile cha ufuatiliaji na viungo sahihi vya mzazi kwa mtoa huduma | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "kitambulisho kilekile cha ufuatiliaji, vitambulisho vipya vya kipindi, tracestate imehifadhiwa, baggage nyeti imeondolewa" |
| `tracestate` imehifadhiwa, baggage nyeti imeondolewa, tokeni ya mtumiaji haijasambazwa | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "kitambulisho kilekile cha ufuatiliaji, vitambulisho vipya vya kipindi, tracestate imehifadhiwa, baggage nyeti imeondolewa" |
| Iliyoharibika `traceparent` huanzisha ufuatiliaji mpya | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent iliyoharibika huanzisha ufuatiliaji mpya badala ya kusababisha simu ishindwe" |
| Jibu lililopotea: kitambulisho kipya, ufunguo uleule, athari moja, hakuna `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "kitambulisho kipya cha ombi, ufunguo uleule wa operesheni, nafasi moja" |
| Jibu lililopotea bila jaribio la kurudia lililosalia husababisha `ResponseLost` | `test_fresh_key_retry_would_double_book` | "jibu lililopotea huibua ResponseLost majaribio ya kurudia yanapoisha" |
| Ufunguo mpya huhifadhi mara mbili, na kutumia tena ufunguo wenye hoja mpya hushindwa | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Haijatekelezwa |
| Matokeo ya onyesho yaliyoandikwa yanafanana | `test_documented_demo_output` | Haitumiki |

## Mambo ambayo maabara hii haijumuishi

- Mtoa huduma halisi wa utambulisho, uelekezaji upya wa kivinjari, PKCE, ugunduzi wa seva ya uidhinishaji
  usajili wa mteja na tokeni za kuonyesha upya.
- SDK ya OpenTelemetry na kisafirishaji. Maabara huhifadhi spans kwenye kumbukumbu ili majaribio
  yaweze kuzihakiki.
- Kuhifadhi majibu kwenye akiba kwenye lango. Kagua kichwa cha `cacheScope` kabla ya
  mpatanishi wa pamoja kuyahifadhi kwenye akiba.
- Kiendelezi cha Tasks, udhibiti wa kiwango na usimamizi wa funguo katika uzalishaji.

## Asili ya vyanzo

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, na
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (hukataa thamani batili ya `x-mcp-header` wakati wa usajili) na
  `src/mcp/client/auth/utils.py` (`union_scopes` na
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) na
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Miundo ya maabara hii hufuata `02-Security/samples/cimd-dcr-auth` katika
  hazina hii, bila kuibadilisha.
- [Usafirishaji wa Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  na [daftari la mabadiliko la 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), na
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Rudi kwenye [masomo ya Mada za Juu](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->