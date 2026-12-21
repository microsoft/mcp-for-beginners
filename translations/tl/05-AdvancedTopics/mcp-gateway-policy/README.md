# Patakaran ng gateway: pahintulutan ang kahilingang aktuwal na ipinapasa ng gateway

> Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Maraming deployment ng MCP ang naglalagay ng gateway sa harap ng server. Niruruta ng gateway ang
trapiko, nililimitahan ang bilis nito, at nagbibigay ng pahintulot, kadalasan nang hindi sinusuri ang JSON. Mula noong
2026-07-28, kinokopya ng mga HTTP client ang JSON-RPC method, pangalan ng tool o resource,
at mga piling argumento ng tool sa mga HTTP header para magawa ito ng mga gateway
nang hindi gaanong magastos. Mga pahayag ng client ang mga header na iyon, hindi mga katotohanan. Sa lab na ito,
bubuo ka ng gateway na nagpapatunay na tumutugma ang mga header sa body, nagpapatotoo sa
token, at pagkatapos ay nagpapahintulot batay sa token at sa body na ipinapasa nito, hindi kailanman batay sa
header lamang.

Isipin ang front desk ng isang gusaling opisina. Sinasabi ng sticker ng bisita mo na “Ikatlong palapag,
may pulong kay Sam.” Sinusuri ng guwardiya kung tugma ang sticker sa booking sa
talaan ng mga bisita, tinitingnan ang ID card mo, at nagpapasya batay sa booking at sa
ID card. Kung salungat ang sticker sa booking, papabalikin ka nito sa reception,
at hindi kailanman nagbubukas ng pinto ang sticker lamang.

## Mga layunin sa pagkatuto

- Suriin ang `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, at `Mcp-Param-*`
  batay sa JSON-RPC body, at tanggihan ang hindi pagtutugma gamit ang HTTP 400 at `-32020`.
- Lagyan ng anotasyon ang isang hindi sensitibong argumento ng tool gamit ang `x-mcp-header`, at kilalanin ang mga
  anotasyong ipinagbabawal ng specification.
- Panatilihing hiwalay ang pagpapatotoo (lagda, issuer, audience, pag-expire) sa
  pagpapahintulot (mga saklaw), at patunayang hindi kailanman nagbibigay ng access ang mga projected header.
- Magbalik ng `403 insufficient_scope` hamon, pagkatapos ay magsagawa ng limitadong step-up na
  humihiling ng pinagsamang mga saklaw at humahawak sa pagtanggi ng user.
- Dalhin ang W3C `traceparent`, `tracestate`, at `baggage` sa MCP hop patungo sa
  downstream provider, at alisin ang sensitibong baggage habang naglalakbay.
- Ulitin ang isang write na nawala ang tugon gamit ang bagong request ID at kaparehong
  operation key, para isang beses lang maisagawa ang write.

## Mga paunang kailangan

Kumpletuhin ang [Pagbati sa MCP na protektado ng OAuth](../mcp-oauth2-demo/README.md),
[Pagruta sa mga kahilingan ng MCP tool](../mcp-routing/README.md), at
[Mga stateless na kahilingan at tahasang handle](../../03-GettingStarted/17-stateless-core/README.md).
Ipinapakilala ng [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
ang mga pagsusuri sa header at RFC 9207 na pagbabatayan ng lab na ito.

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` at `@modelcontextprotocol/client` 2.4.0 | [Solusyon sa TypeScript](solution/typescript/README.md) |

Hindi mo kailangan ng cloud subscription, tunay na identity provider, o mga kredensyal sa produksyon.
Tumatakbo ang lahat sa `127.0.0.1` gamit ang lokal na issuer na sadyang pampubliko ang signing
key nito, kaya huwag na huwag itong muling gagamitin. Opsyonal na elektibo at hindi sinubukan ang patakaran ng Azure API Management
sa dulo ng araling ito.

## Daloy ng kahilingan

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

Magkakapareho ang apat na bahagi ng bawat solusyon:

| Bahagi | Python | TypeScript | Ginagawa nito |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Nagpapatunay, nagpapatotoo, nagpapahintulot, nagtatala ng span, at nagpapasa ng eksaktong mga byte na sinuri nito. |
| MCP server | `server.py` | `src/server.ts` | Nagbibigay ng `get_forecast(region)` at `book_slot(operation_key, region, slot)`, muling sinusuri ang mga saklaw, at tumatawag sa provider. |
| Host client | `client.py` | `src/client.ts` | Gumagaya sa mga header, nagsasagawa ng step-up ng mga saklaw, nagpapasa ng trace context, at ligtas na inuulit ang mga tugong nawala. |
| Lab issuer | `tokens.py` | `src/tokens.ts` | Lumilikha at nagbeberipika ng mga HS256 token, at nagpapatakbo ng pekeng pahintulot at pagpapalitan ng code. |

## Patakbuhin ang lab

Mula sa [`solution/python`](solution/python/README.md), i-install ang naka-pin na SDK at
patakbuhin ang host client. Sinisimulan nito ang provider, MCP server, at gateway
sa mga loopback port na walang bayad.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Inaasahang output:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Output | Ipinapakita nito |
| --- | --- |
| `tools/list` | Wala sa dalawang tool ang hindi isinama, kaya parehong `x-mcp-header` wasto ang mga anotasyon. |
| `same_trace` | Iisa ang trace ID ng span ng server at ng host. |
| `provider hop` | Ipinadala ng host ang `tenant=contoso,user.email=alice@example.com`. Tanging ang pinapahintulutang `tenant` miyembro lang ang nakarating sa provider. |
| `step-up consent` | Mayroon ang token ng `forecast:read`. Humiling ang `book_slot` hamon ng `slots:book`, at hiniling ng client ang pinagsama ng dalawa. |
| `book_slot` | Itinapon ng gateway ang unang tugon matapos maisagawa ang booking. Gumamit ang muling pagsubok ng bagong request ID at kaparehong operation key, kaya muling ibinalik ng store ang booking sa halip na lumikha ng pangalawa. |

Mga test lang ang laman ng solusyon sa TypeScript. Mula sa
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Ihambing ang mga routing header sa body

Ipinapadala ng Streamable HTTP client ang mga header na ito sa bawat POST. Maaaring
basahin ng gateway ang mga ito nang hindi sinusuri ang JSON, kaya kailangan muna nitong patunayang totoo ang mga ito.

| Header | Pinagmulan sa body | Kinakailangan sa |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Bawat kahilingan |
| `Mcp-Method` | `method` | Bawat kahilingan |
| `Mcp-Name` | `params.name` | `tools/call` at `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Tumatanggap ang gateway ng method na walang tinutukoy, gaya ng `tools/list` o `server/discover`, dahil wala itong
`Mcp-Name`:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Magsimula sa wastong kahilingan at baguhin ang isang bagay; tatanggihan ito ng gateway
bago magpasa ng anuman. Pareho ito ng mga negatibong sitwasyong
[ipinapadala ng 2.x security sample](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
sa server nito:

| Pagbabago sa wastong kahilingan | Resulta | Python test |
| --- | --- | --- |
| Alisin ang `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Ipadala ang `Mcp-Method: tools/list` kasama ang `tools/call` body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Ipadala ang `tools/call` nang wala ang `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Ipadala ang `resources/read` kasama ang `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Alisin ang `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Ipadala ang `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` kasama ang `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Ang wastong `tools/list` kahilingan sa itaas, na walang `Mcp-Name`, ay
`test_tools_list_without_mcp_name_passes`.

Para sa `resources/read`, `Mcp-Name` dala nito ang URI, halimbawa
`Mcp-Name: forecast://regions`. Gumagamit ng
ang halagang hindi maipapadala bilang plain ASCII `=?base64?...?=` sentinel, at dine-decode ito ng gateway bago ihambing.

Isinasagawa ng gateway ang mga pagsusuri nito sa nakatakdang pagkakasunod-sunod, at pinatitigil ng bawat pagkabigo ang
kahilingan bago may maipasa:

1. Tanggihan ang browser `Origin` (403), body na hindi JSON (415), o body na lampas sa
   64 KB (413).
2. Patotohanan ang bearer token (401).
3. I-parse ang isang JSON-RPC na kahilingan (`-32700` o `-32600`).
4. Tanggihan ang paulit-ulit na routing header, nawawalang `MCP-Protocol-Version`
   (`-32020`), o bersyong hindi sinusuportahan ng gateway (`-32022`).
5. Suriin ang `Mcp-Method` at `Mcp-Name` batay sa body (`-32020`).
6. Hanapin sa patakaran ng gateway ang tool o method. Tatanggihan ang anumang hindi nakalista.
   403 `access_denied`.
7. Suriin ang bawat `Mcp-Param-*` header batay sa mga argumento ng tool (`-32020`).
8. Suriin ang mga saklaw (403 `insufficient_scope`).
9. Itala ang span ng gateway at ipasa ang mga napatunayang byte.

Kapag hindi tugma ang isang header sa body, magbabalik ito ng HTTP 400 at JSON-RPC error,
halimbawa:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Gumaya ng hindi sensitibong argumento gamit ang `Mcp-Param-Region`

Maaaring hilingin ng server sa mga client na kopyahin ang argumento ng tool sa isang `Mcp-Param-{Name}`
header. Hindi sensitibo ang rehiyon para sa pagtataya ng panahon, kaya nilalagyan ito ng anotasyon ng Python server:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` pagkatapos ay ibinabalik nito ang schema ng property na ito, at ipinapadala ng client ang
`Mcp-Param-Region: north` sa bawat tawag:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Itinuturing ng specification na hindi wasto ang isang anotasyon kung walang laman ang halaga nito, hindi ito
RFC 9110 token, o inuulit nito ang isa pang anotasyon kung hindi pinag-iiba ang malaki at maliit na titik. Hindi rin ito
wasto sa isang `number`, `object`, o `array` parameter, o sa isang property na
naaabot sa pamamagitan ng `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
o `$ref`. Dapat alisin ng mga client ang tool na may di-wastong anotasyon mula sa kanilang
listahan ng mga tool. Higit pa rito ang ginagawa ng Python SDK at tumatangging irehistro ang tool.

> [!IMPORTANT]
> Nakikita ng mga proxy, load balancer, at log ang mga halaga ng header. Huwag kailanman lagyan ng anotasyon ang
> password, API key, token, o personal na data. Sinasabi ng specification na
> **HINDI DAPAT** gawin ito ng mga server.

Ipinapasa rin ng gateway ang isang `Mcp-Param-*` header na hindi nito kinikilala, gaya ng inaatas ng
specification, ngunit hindi kailanman binabago ng header na iyon ang pasya ng patakaran.

## Magpatotoo, saka magpahintulot batay sa body

Nagsasagawa ang gateway ng dalawang magkahiwalay na pagsusuri, at may test na sumasaklaw sa bawat pagkabigo
nang magkakahiwalay.

**Sinasagot ng pagpapatotoo** ang tanong na “Sino ang tumatawag?” Bineberipika ng gateway ang
lagda, `iss`, `aud`, at `exp`. Mabibigo ang token mula sa ibang issuer kahit
taglay nito ang lahat ng saklaw, at mabibigo rin ang token na ginawa para sa ibang resource
dahil URL ng gateway na ito dapat ang audience. Parehong makakakuha ng 401 `invalid_token`.
Ang kahilingang walang token ay makakakuha ng 401 na walang error code, kasama ang `scope` at
`resource_metadata` para malaman ng client kung saan magsisimula:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Sinasagot ng pagpapahintulot** ang tanong na “Maaari bang gawin ng tumatawag na ito ang hinihiling ng body?”
Kinukuha nito ang pangalan ng tool mula sa body (matapos tiyaking tugma rito ang mga header) at
hinahanap ang kinakailangang saklaw. `slots:admin` Ipinahihiwatig ng `slots:book`, dahil
dapat isaalang-alang ng mga server ang mga hierarchy ng saklaw. Kapag kulang ang saklaw, iisang
hamon ang ibinibigay nito na naglilista ng lahat ng saklaw na kailangan ng operasyon:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Hindi kailanman nagbibigay ng pahintulot ang mga projected header. Mabibigo ang kahilingang may mga header na nagsasaad ng
`get_forecast` samantalang `book_slot` ang body ay tumatawag sa
sa pagsusuri ng header bago tumakbo ang anumang lohika sa mga saklaw. Tanging sa `sub`
claim ng token nagmumula ang pagkakakilanlan ng tumatawag. Hindi pinapansin ng gateway ang `clientInfo` at ipinapasa lamang ang mga pinapahintulutang
header, kaya hindi nakakarating sa server ang header na gaya ng `X-User: admin` .

Muling bineberipika ng MCP server ang kaparehong token at muling sinusuri ang mga saklaw, kaya hindi makagagawa ng higit sa pinapahintulutan ng token nito ang kahilingang lumalampas
sa gateway. Kapag tinawag ng server ang provider, sarili nitong kredensyal ang ginagamit nito, hindi kailanman ang token ng user.
Kapag tinawag ng server ang provider, sarili nitong kredensyal ang ginagamit nito, hindi kailanman ang token ng user.

## Magsagawa ng step-up kapag may nawawalang saklaw

Kapag nakatanggap ang host ng `403 insufficient_scope`, ginagawa nito ang sumusunod:

1. Kinukuha ang `scope` mula sa hamon.
2. Hinihiling ang pinagsamang mga saklaw na hiniling nito kanina at ang mga saklaw na nasa
   hamon. Sa Python, `union_scopes()` mula sa `mcp.client.auth.utils` ang gumagawa nito.
3. Isinasagawa ang pahintulot. Tumatawag ang lab issuer ng consent callback na maaaring itakda ng test
   upang pumayag, tumanggi, o magbigay lamang ng ilan sa mga saklaw.
4. Bineberipika `iss` sa tugon ng pahintulot laban sa naitalang issuer
   bago nito i-redeem ang code (RFC 9207).
5. Muling sinusubukan nang isang beses ang orihinal na kahilingan gamit ang bagong token at bagong request ID.

Pinapayagan ng client ang isang step-up para sa bawat server at operasyon. Kung
tumanggi ang user, maglalabas ang client ng `StepUpDeclined`, pananatilihin ang kasalukuyan nitong token, at
hindi na mag-uudyok muli para sa operasyong iyon. Patuloy na gagana ang mga tawag na pinayagan na ng lumang token.
Kung ilan lang sa mga scope ang ipagkaloob ng issuer,
muli itong mabibigo at hihinto ang client sa halip na umikot nang paulit-ulit.

> [!NOTE]
> Walang browser redirect, PKCE, discovery, o client
> registration ang lab issuer. Ipinapakita lamang nito ang lohika ng pahintulot, pagsasama-sama ng mga scope, `iss`at muling pagsubok. Gamitin ang
> ang [sample ng awtorisasyon ng CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> o isang tunay na identity provider para sa buong daloy ng authorization code.

## Panatilihin ang trace sa kabuuan ng MCP hop

Inilalagay ng host ang W3C trace context sa `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Nagsisimula ang bawat hop ng child span na may kaparehong trace ID at bagong span ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Magkakapatid ang mga span ng gateway at server dahil ipinapasa ng gateway ang
body nang hindi binabago, kaya `_meta.traceparent` ang span ng host pa rin ang tinutukoy nito. Para gawing parent ng server ang
gateway, kakailanganin nitong baguhin ang body na katatapos lang nitong
i-validate.

Sa provider hop, ipinapadala ng server ang trace sa mga karaniwang HTTP header. Ipinapasa nito ang
trace `tracestate` lamang kapag `traceparent` na-parse ito, at pinananatili lamang nito ang mga naka-allowlist na baggage key.
Inaalis nito ang mga property ng miyembro na pinaghihiwalay ng semicolon
dahil hindi pinahihintulutan ng key allowlist ang mga property na iyon. Inaalis nito ang
`user.email` kapwa bilang hiwalay na miyembro at bilang property ng `tenant`. Ang malformed na
`traceparent` ay hindi nagiging sanhi ng pagkabigo ng tawag. Nagsisimula ang server ng bagong trace at inaalis ang
`tracestate`, ayon sa hinihingi ng W3C Trace Context.

## Ulitin ang kahilingang nawala ang tugon nang hindi nagdudulot ng pangalawang side effect

Noong 2026-07-28, nawala ang kasalukuyang kahilingan dahil sa sirang response stream. Walang
pag-uulit `Last-Event-ID` nito. Dapat ipadala muli ng client ang kahilingan gamit ang bagong
request ID, kaya dapat gawing ligtas ng iyong application ang muling pagsubok.

Ipinapasa ng test gateway ang isang `book_slot` tawag, hinahayaang maitala ang booking, at
pagkatapos ay nagbabalik ng walang lamang event stream. Walang natatanggap na tugon ang client at naglalabas ito ng
`ResponseLost`. Pagkatapos ay ipinapadala nito ang parehong mga argument, kasama ang parehong
`operation_key`, sa ilalim ng bagong JSON-RPC ID. Naka-index ang booking store ayon sa tumatawag
at operation key, kaya ibinabalik nito ang unang booking gamit ang `replayed: true`
sa halip na mag-book muli. Ipinapakita ng katugmang test na dalawang beses magbu-book ang bagong key,
at ipinapakita naman ng isa pang test na mabibigo ang muling paggamit ng key na may ibang mga argument.

> [!TIP]
> Bumuo ng operation key nang isang beses para sa bawat layunin ng user, bago ang unang
> pagsubok, at gamitin itong muli sa bawat muling pagsubok para sa layuning iyon.

## Mga normatibong kinakailangan at kasanayan sa lab

| Panuntunan | Antas | Pinagmulan | Ebidensiya sa lab |
| --- | --- | --- | --- |
| Ipadala ang `Mcp-Method` sa bawat kahilingan at `Mcp-Name` sa `tools/call`, `resources/read`, at `prompts/get` | REQUIRED | [Mga karaniwang header ng kahilingan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Mga routing test |
| Tanggihan ang nawawala o hindi tugmang routing header gamit ang 400 at `-32020` | MUST | [Pagpapatunay ng server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Mga routing test |
| Dapat tanggihan ng intermediary na umaasa sa mga naka-mirror na header ang nawawalang bersyon o ang mas lumang bersyon | SHOULD | [Pagpapatunay ng server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Mga version test |
| Maaaring lagyan ng mga server ng annotation ang mga parameter; mina-mirror ito ng mga client at inaalis ang mga tool na may di-wastong annotation | MAY / MUST | [Mga custom header mula sa mga parameter ng tool](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` na mga test |
| Huwag lagyan ng annotation ang mga sensitibong parameter | SHOULD NOT | [Mga tool: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ang tanging value na nilagyan ng annotation |
| I-validate ang mga value ng header laban sa body; ipasa ang mga hindi nakikilalang `Mcp-Param-*` header | MUST | [Gawi ng server para sa mga custom header](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` na mga test |
| I-validate ang `Origin` header at tanggihan ang di-wasto gamit ang 403 | MUST | [Seguridad at endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin test |
| I-validate ang audience ng token; magbalik ng 401 para sa di-wasto o nag-expire na token | MUST | [Pangangasiwa sa token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Mga authentication test |
| Huwag ipasa ang token ng client sa upstream API | MUST NOT | [Mga konsiderasyon sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test ng kredensyal ng provider |
| Magbalik ng 403 kasama ang `insufficient_scope`, `scope`, at `resource_metadata`, na naglilista ng lahat ng kinakailangang scope sa iisang challenge | SHOULD | [Mga error sa runtime dahil sa kulang na scope](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Mga scope test |
| Isaalang-alang ang mga hierarchy ng scope | MUST | [Daloy ng step-up authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` na test |
| Hilingin ang pagsasama-sama ng mga scope, ulitin nang ilang beses lamang, at subaybayan ang mga pagsubok | SHOULD | [Daloy ng step-up authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Mga step-up test |
| I-validate ang naroroon na `iss` bago i-redeem ang code | MUST | [Pagpapatunay ng tugon ng awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Mga RFC 9207 test |
| Kapag naroroon, `traceparent`, `tracestate`, at `baggage` sumunod sa mga format ng W3C | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Mga trace test |
| Muling mag-isyu ng kahilingan mula sa sirang stream gamit ang bagong request ID | MUST | [Item 9 sa changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Mga test ng nawalang tugon |
| Tanggihan ang mga hindi kilalang tool, mag-allowlist ng mga ipinapasang header, salain ang baggage, at gumamit ng operation key | Kasanayan | Ang lab na ito | Lahat ng pangkat ng test |

## Iugnay ang mga pagsusuri sa Azure API Management (opsyonal)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) inilalarawan ang parehong mga pagsusuri gaya ng isang Azure API
patakaran sa Management, na sumusunod sa
[I-configure ang hangganan ng APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Gumagamit ito ng `validate-jwt` para sa pagpapatotoo, sinusuri ang katawan gamit ang
`preserveContent: true`, inihahambing `Mcp-Method`, `Mcp-Name`, at
`Mcp-Param-Region` sa katawan, sinusuri ang mga saklaw mula sa napatunayang token, at
ipinapasa ang kahilingan gamit ang `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ay isang hindi pa nasusubukang opsyon. Hindi ito na-deploy o pinatakbo. Subukan
> ito sa isang hindi pang-produksiyong API Management instance bago ito pagkatiwalaan. Ang
> mga pagsubok sa Python at TypeScript ang batayang asal.

## Mga pagkakaiba sa SDK na mapapansin mo

- **Mga di-wastong anotasyon:** Naglalabas ang Python ng `InvalidSignature` kapag nirerehistro mo
  ang tool. Nagla-log ng babala ang TypeScript 2.4.0 at nirerehistro pa rin ito, kaya sinusuri ng
  pagsubok sa TypeScript ang mismong scanner ng anotasyon ng gateway.
- **Mga pagsusuri sa pagruruta:** Ang `classify_inbound_request()` ng Python ay nagsusuri ng `Mcp-Name`.
  Pinananatiling panloob ng TypeScript SDK ang mga pagsusuri nito sa presensya at pangalan, kaya
  `src/gateway.ts` ito mismo ang nagsasagawa ng mga iyon.
- **Hamon kapag nawawala ang token:** Hindi nagpapadala ng error code ang dalawang gateway ng lab kapag nawawala ang
  token, gaya ng inirerekomenda sa seksiyon 3.1 ng RFC 6750. Ang sariling
  gawain `requireBearerAuth` ng TypeScript SDK ay nagdaragdag ng `invalid_token`.
- **Topolohiya:** Pinapatakbo ng Python ang gateway, server, at provider bilang tatlong
  loopback listener. Gateway lang ang pinapatakbo ng TypeScript sa loopback, at tinatawag nito
  ang server at provider sa loob ng proseso.

## Beripikahin ang asal

May 44 na pagsubok ang Python sa `test_gateway.py`, at may 27 pagsubok ang TypeScript sa
`test/gateway.test.ts`. Offline ang mga ito at gumagamit ng pansamantalang loopback port.

| Pamantayan | Pagsubok sa Python | Pagsubok sa TypeScript |
| --- | --- | --- |
| May-wastong kahilingan na walang `Mcp-Name` ay pumapasa | `test_tools_list_without_mcp_name_passes` | "tools/list nang walang Mcp-Name ay pumapasa" |
| `Mcp-Name` ang URI sa `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Hindi isinama |
| Nawawala o hindi tugmang `Mcp-Method` ay nagbubunga ng 400 at `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "nawawalang Mcp-Method ay tinatanggihan nang may 400 at -32020", "tinatanggihan ang Mcp-Method na hindi tumutugma sa katawan" |
| Nawawala o hindi tugmang `Mcp-Name` ay tinatanggihan at hindi ipinapasa | `test_missing_mcp_name_on_tools_call_rejected` | "tinatanggihan at hindi ipinapasa ang Mcp-Name na hindi tumutugma sa katawan", "tinatanggihan at hindi ipinapasa ang isang tawag sa tools/nang walang Mcp-Name" |
| Sinusuri ang bersiyon ng protocol | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "ang nawawalang bersiyon ng protocol ay -32020 at ang mas lumang bersiyon ay -32022" |
| Mga inuulit na header, `Origin`, at tinatanggihan ang GET | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "tinatanggihan ang inuulit na header ng pagruruta" |
| May-wastong `Mcp-Param-Region` anotasyon ay sinasalamin at bineberipika | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "may x-mcp-header ang nakalistang schema at sinasalamin ito ng kliyente ng SDK" |
| Tinatanggihan ang di-wastong anotasyon | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "mga wasto at di-wastong anotasyon ng x-mcp-header" |
| Ang isang/hindi pagtutugma sa katawan ng `Mcp-Param` header ay tinatanggihan | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "tinatanggihan at hindi ipinapasa ang Region header na hindi tumutugma sa katawan", "tinatanggihan ang nawawalang Region header" |
| Hindi kinikilalang `Mcp-Param` header ay ipinapasa at walang ibinibigay na pahintulot | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Hindi isinama |
| Pagpapatotoo: nawawalang token, issuer, audience, expiry, lagda | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "ang nawawalang token ay nagbubunga ng 401 na may resource metadata at walang error code", "nagbubunga ng 401 ang token mula sa maling issuer kahit taglay nito ang lahat ng saklaw", "nagbubunga ng 401 ang token para sa ibang resource", "nagbubunga ng 401 ang nag-expire na token" |
| Awtorisasyon: mga saklaw, na hiwalay sa issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "ang nawawalang saklaw ay nagbubunga ng 403 insufficient_scope kasama ang saklaw para sa kahilingan" |
| Mga naka-project na header at `clientInfo` ay hindi nagbibigay ng pahintulot | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "hindi nagbibigay ng pahintulot ang mga naka-project na header: pinapangalanan ng mga header ang isang pinapayagang tool, iba naman ang pinapangalanan ng katawan", "mula sa token ang pagkakakilanlan, hindi sa clientInfo o header" |
| Muling sinusuri ng server ang mga saklaw | `test_server_rechecks_scope_when_gateway_bypassed` | "muling sinusuri ng server ang mga saklaw kapag nilaktawan ang gateway" |
| Dagdag na hakbang: hamon, pahintulot, pagsasama, isang muling pagsubok | `test_step_up_challenge_consent_union_and_single_retry` | "hamon, pahintulot, pagsasama ng mga saklaw, at isang muling pagsubok" |
| Pinananatili ng pagtanggi sa dagdag na hakbang ang kasalukuyang access at hindi ito umiikot | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "pinananatili ng pagtanggi ang kasalukuyang access at hindi ito umiikot" |
| May hangganan ang mga muling pagsubok sa dagdag na hakbang | `test_step_up_bounded_when_issuer_grants_subset` | "may hangganan ang mga muling pagsubok kapag subset lang ang ipinagkaloob ng issuer" |
| Sinusuri ang RFC 9207 `iss` bago ang pagpapalitan ng code | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: pinipigilan ng mali o nawawalang iss ang pagpapalitan ng token" |
| Parehong trace ID at mga wastong parent link papunta sa provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "parehong trace ID, mga bagong span ID, pinananatili ang tracestate, inaalis ang sensitibong baggage" |
| `tracestate` pinananatili, inaalis ang sensitibong baggage, hindi ipinapasa ang user token | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "parehong trace ID, mga bagong span ID, pinananatili ang tracestate, inaalis ang sensitibong baggage" |
| Ang sirang `traceparent` ay nagsisimula ng bagong trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | "nagsisimula ng bagong trace ang sirang traceparent sa halip na mabigo ang tawag" |
| Nawalang tugon: bagong ID, parehong key, isang side effect, walang `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | “bagong request ID, parehong operation key, isang booking” |
| Ang nawawalang tugon na wala nang natitirang retry ay nagdudulot ng `ResponseLost` | `test_fresh_key_retry_would_double_book` | “lumalabas ang nawawalang tugon bilang ResponseLost kapag naubos na ang mga retry” |
| Sa bagong key, dalawang beses nagbu-book, at nabibigo ang muling ginamit na key kapag may mga bagong argumento | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Hindi nai-port |
| Tumutugma ang dokumentadong output ng demo | `test_documented_demo_output` | Hindi naaangkop |

## Hindi saklaw ng lab na ito

- Isang tunay na identity provider, mga pag-redirect ng browser, PKCE, pagtuklas sa authorization server,
  pagpaparehistro ng client, at mga refresh token.
- Isang OpenTelemetry SDK at exporter. Itinatala ng lab ang mga span sa memorya upang masubukan ng mga test
  ang mga ito.
- Pag-cache ng mga tugon sa gateway. Suriin ang bawat resulta `cacheScope` mga header nito
  bago ito i-cache ng isang pinagsasaluhang intermediary.
- Ang extension na Tasks, paglilimita sa rate, at pamamahala ng mga key sa production.

## Pinagmulan ng impormasyon

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, at
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (tinatanggihan ang di-wastong `x-mcp-header` sa pagpaparehistro) at
  `src/mcp/client/auth/utils.py` (`union_scopes` at
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) at
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Sinusunod ng mga pattern ng lab ang `02-Security/samples/cimd-dcr-auth` sa
  repositoryong ito, nang hindi ito binabago.
- [Transport na Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  at ang [changelog ng 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), at
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Bumalik sa mga aralin sa [Advanced Topics](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->