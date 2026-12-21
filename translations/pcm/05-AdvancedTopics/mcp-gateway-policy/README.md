# Gateway policy: authorize request wey gateway really forward

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Plenty MCP deployments put gateway for front of server. Gateway dey route,
limit rate, and authorize traffic, plenty times without parsing JSON. Since
2026-07-28, HTTP clients dey copy JSON-RPC method, tool or resource name,
and selected tool arguments enter HTTP headers so gateways fit do am
cheaply. Na claims wey client make those headers show, no be facts. For dis lab,
you go build gateway wey prove say headers match body, authenticate
token, then authorize from token and body wey e dey forward, never from
header alone.

Think of front desk for office building. Your visitor sticker talk say "Floor 3,
meeting with Sam." Guard check say sticker match booking for
visitor log, check your ID card, and decide based on booking and ID
card. If sticker no match booking, dem go send you back to reception,
and sticker alone no go ever open door.

## Wetin you go learn

- Check `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, and `Mcp-Param-*`
  against JSON-RPC body, and reject mismatch with HTTP 400 and `-32020`.
- Annotate tool argument wey no be secret with `x-mcp-header`, and sabi
  annotations wey specification no allow.
- Keep authentication (signature, issuer, audience, expiry) separate from
  authorization (scopes), and prove say projected headers no dey give access.
- Return `403 insufficient_scope` challenge, then run bounded step-up wey
  request union of scopes and handle user wey refuse.
- Carry W3C `traceparent`, `tracestate`, and `baggage` across MCP hop go
  downstream provider, and drop sensitive baggage on di way.
- Retry write wey response lost with new request ID and same
  operation key, so di write happen once.

## Wetin you need before you start

Complete [OAuth-protected MCP greeting](../mcp-oauth2-demo/README.md),
[Route MCP tool requests](../mcp-routing/README.md), and
[Stateless requests and explicit handles](../../03-GettingStarted/17-stateless-core/README.md).
Di [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
show header and RFC 9207 checks wey dis lab build on.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` and `@modelcontextprotocol/client` 2.4.0 | [TypeScript solution](solution/typescript/README.md) |

You no need cloud subscription, real identity provider, or production
credentials. Everything dey run on `127.0.0.1` with local issuer wey e signing
key dey public on purpose, so no ever reuse am. Azure API Management policy
wey dey end of dis lesson na optional, untested elective.

## How request dey flow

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

Each solution get same four parts:

| Part | Python | TypeScript | Wetin e dey do |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | E validate, authenticate, authorize, record span, and forward exact bytes wey e check. |
| MCP server | `server.py` | `src/server.ts` | E expose `get_forecast(region)` and `book_slot(operation_key, region, slot)`, re-check scopes, and call provider. |
| Host client | `client.py` | `src/client.ts` | E mirror headers, step up scopes, propagate trace context, and safely retry lost responses. |
| Lab issuer | `tokens.py` | `src/tokens.ts` | E mint and verify HS256 tokens, and run fake consent and code exchange. |

## Run di lab

From [`solution/python`](solution/python/README.md), install pinned SDK and
run host client. E start provider, MCP server, and gateway
for free loopback ports.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Expected output:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Output | Wetin e show |
| --- | --- |
| `tools/list` | No tool dey excluded, so both `x-mcp-header` annotations dey valid. |
| `same_trace` | Server span get same trace ID as host own. |
| `provider hop` | Host send `tenant=contoso,user.email=alice@example.com`. Na allowlisted `tenant` member reach provider. |
| `step-up consent` | Token get `forecast:read`. Di `book_slot` challenge ask for `slots:book`, and client request union of both. |
| `book_slot` | Gateway drop di first response after booking commit. Retry use new request ID and same operation key, so store replay di booking instead of making second one. |

TypeScript solution get tests only. From
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Check routing headers against body

Streamable HTTP client dey send these headers for every POST. Gateway fit
read dem without parsing JSON, so e must first prove say dem true.

| Header | Body source | Must dey for |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Every request |
| `Mcp-Method` | `method` | Every request |
| `Mcp-Name` | `params.name` | `tools/call` and `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Method wey no name anything, like `tools/list` or `server/discover`, no get
`Mcp-Name`, and gateway accept am:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Start with valid request and change one thing, and gateway go refuse am
before e forward anything. Na the same negative cases wey
[2.x security sample](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
send to its server:

| Change wey you make to valid request | Result | Python test |
| --- | --- | --- |
| Remove `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Send `Mcp-Method: tools/list` with a `tools/call` body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Send `tools/call` without `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Send `resources/read` with `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Remove `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Send `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` with `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Di valid `tools/list` request wey dey up there, without `Mcp-Name`, na
`test_tools_list_without_mcp_name_passes`.

For `resources/read`, `Mcp-Name` carry URI, for example
`Mcp-Name: forecast://regions`. Value wey no fit travel as plain ASCII use
di `=?base64?...?=` sentinel, and gateway decode am before e compare.

Gateway dey run im checks for fixed order, and each failure stop di
request before dem forward anything:

1. Reject browser `Origin` (403), body wey no be JSON (415), or body wey pass
   64 KB (413).
2. Authenticate bearer token (401).
3. Parse one JSON-RPC request (`-32700` or `-32600`).
4. Reject repeated routing header, missing `MCP-Protocol-Version`
   (`-32020`), or version wey gateway no support (`-32022`).
5. Check `Mcp-Method` and `Mcp-Name` against body (`-32020`).
6. Find tool or method for gateway policy. Anything wey no dey list go
   403 `access_denied`.
7. Check each `Mcp-Param-*` header against tool arguments (`-32020`).
8. Check scopes (403 `insufficient_scope`).
9. Record gateway span and forward validated bytes.

Header wey no match body go get HTTP 400 and JSON-RPC error,
for example:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Mirror argument wey no be secret with `Mcp-Param-Region`

Server fit ask clients make dem copy tool argument enter `Mcp-Param-{Name}`
header. Forecast region no be secret, so Python server annotate am:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` then return dis property schema, and client send
`Mcp-Param-Region: north` with every call:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Specification make annotation invalid if its value empty, no be
RFC 9110 token, or e repeat another annotation without case difference. E
still invalid for `number`, `object`, or `array` parameter, or property
wey dem reach through `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
or `$ref`. Clients must remove tool wey get invalid annotation from their
tool list. Python SDK go further and refuse to register di tool.

> [!IMPORTANT]
> Proxies, load balancers, and logs fit see header values. No ever annotate
> password, API key, token, or personal data. Specification talk say servers
> **SHOULD NOT** do am.

Gateway still forward any `Mcp-Param-*` header wey e no recognize, just as
specification require, but that header no ever change policy decision.

## Authenticate, then authorize from body

Gateway dey run two separate checks, and test dey cover each failure on its
own.

**Authentication** answer "Who dey call?" Gateway verify di
signature, `iss`, `aud`, and `exp`. Token from another issuer go fail even
if e carry every scope, and token wey dem mint for another resource go fail
because audience must be URL of dis gateway. Both go get 401 `invalid_token`.
Request wey no get token go get 401 without error code, plus `scope` and
`resource_metadata` so client go sabi where to start:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Authorization** answer "Caller fit do wetin body ask?" Gateway
read tool name from body (after e don confirm say headers match am) and
check required scope. `slots:admin` imply `slots:book`, because
servers must take scope hierarchies into account. If scope dey miss, e go get one
challenge wey list every scope wey operation need:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projected headers no dey authorize. Request wey im headers name
`get_forecast` while body call `book_slot` go fail header check before
any scope logic run. Caller identity come only from token `sub`
claim. Gateway ignore `clientInfo` and forward only allowlist of
headers, so header like `X-User: admin` no go ever reach server.

MCP server dey validate same token again and re-check scopes, so request
wey bypass gateway still no fit do pass wetin im token allow. When
server call provider, e use im own credential, never user token.

## Step up when scope dey miss

When host get `403 insufficient_scope`, e go:

1. Read `scope` from challenge.
2. Request union of scopes wey e ask for before and the challenged
   scopes. For Python, `union_scopes()` from `mcp.client.auth.utils` dey do am.
3. Run consent. Lab issuer call consent callback wey test fit set
   to approve, refuse, or grant only some scopes.
4. Dey validate `iss` for authorization response against the issuer we don record
   before e redeem the code (RFC 9207).
5. E go try the original request one more time with the new token and new request ID.

The client allow one step-up for each server and operation. If the user
no gree, the client go raise `StepUpDeclined`, keep the token wey e already get, and
no go prompt again for that operation. The calls wey the old token don already
allow go continue to work. If the issuer grant only some of the scopes, the retry
go fail again and the client go stop instead of looping.

> [!NOTE]
> The lab issuer no get browser redirect, PKCE, discovery, or client
> registration. E only show the consent, union, `iss`, and retry logic. Use
> the [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> or real identity provider for the full authorization code flow.

## Carry trace across the MCP hop

The host put W3C trace context inside the request `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Each hop start child span wey get the same trace ID and new span ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

The gateway and server spans be siblings because the gateway forward the
body as e be, so `_meta.traceparent` still dey name the host span. To make the
gateway be the server parent, e go need change the body wey e just
validate.

For the provider hop, the server send the trace inside standard HTTP headers. E
forward am `tracestate` only when e don `traceparent` parse, and e keep only
baggage keys wey dey on the allowlist. E remove member properties wey semicolon separate
because the key allowlist no authorize those properties. This remove
`user.email` both as separate member and as property on `tenant`. If
`traceparent` no dey well-formed, e no go make the call fail. The server go start new trace and drop
`tracestate`, as W3C Trace Context require.

## Retry request wey response lose without causing side effect twice

For 2026-07-28, broken response stream make the request wey dey process get lost. No
dey `Last-Event-ID` replay. The client must send the request again with new
request ID, so your application must make the retry safe.

The test gateway forward one `book_slot` call, allow the booking to commit, and
then return empty event stream. The client no see response and raise
`ResponseLost`. E then send the same arguments, including the same
`operation_key`, with new JSON-RPC ID. The booking store use caller
and operation key as key, so e return the first booking with `replayed: true`
instead of booking again. One matching test show say fresh key go book
twice, and another show say if you reuse key with different arguments, e go fail.

> [!TIP]
> Generate the operation key once for each user intent, before the first
> attempt, and reuse am for every retry of that intent.

## Rules wey dem require and lab practice

| Rule | Level | Source | Lab evidence |
| --- | --- | --- | --- |
| Send `Mcp-Method` for every request and `Mcp-Name` for `tools/call`, `resources/read`, and `prompts/get` | MUST | [Standard request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing tests |
| Reject routing header wey dey miss or no match with 400 and `-32020` | MUST | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing tests |
| Intermediary wey depend on mirrored headers go reject version wey no dey or old | SHOULD | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Version tests |
| Servers fit add annotations to parameters; clients mirror them and drop tools wey get invalid annotations | MAY / MUST | [Custom headers from tool parameters](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tests |
| No annotate sensitive parameters | SHOULD NOT | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` na only value wey get annotation |
| Check header values against body; forward `Mcp-Param-*` headers wey dem no recognize | MUST | [Server behavior for custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tests |
| Check the `Origin` header and reject invalid one with 403 | MUST | [Security and endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin test |
| Check token audience; return 401 for token wey no valid or don expire | MUST | [Token handling](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authentication tests |
| No pass client's token go upstream API | MUST NOT | [Security considerations](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Provider credential test |
| Return 403 with `insufficient_scope`, `scope`, and `resource_metadata`, list all the scopes wey dem need inside one challenge | SHOULD | [Runtime insufficient scope errors](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope tests |
| Take scope hierarchies into account | MUST | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Request union of scopes, retry small number of times at most, and track attempts | SHOULD | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Step-up tests |
| Check `iss` if e dey before you redeem the code | MUST | [Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 tests |
| If e dey, `traceparent`, `tracestate`, and `baggage` follow W3C formats | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace tests |
| Send request again from broken stream with new request ID | MUST | [Changelog item 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Dropped-response tests |
| Block tools wey dem no know, allowlist forwarded headers, filter baggage, use operation key | Practice | This lab | All test groups |

## Map the checks to Azure API Management (optional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) show the same checks as Azure API
Management policy, according to
[Set up the APIM boundary](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
E use `validate-jwt` for authentication, parse the body with
`preserveContent: true`, compare `Mcp-Method`, `Mcp-Name`, and
`Mcp-Param-Region` with the body, check scopes from the validated token, and
forward the request with `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` na elective wey dem never test. Dem never deploy or run am. Test
> am inside non-production API Management instance before you rely on am. The
> Python and TypeScript tests na the reference behavior.

## Differences between SDKs wey you go notice

- **Invalid annotations:** Python raise `InvalidSignature` when you register
  the tool. TypeScript 2.4.0 log warning but still register am, so the
  TypeScript test check the gateway annotation scanner by itself.
- **Routing checks:** Python `classify_inbound_request()` check `Mcp-Name`.
  The TypeScript SDK keep its presence and name checks inside, so
  `src/gateway.ts` e do them by itself.
- **Missing-token challenge:** Both lab gateways no send error code when the
  token dey miss, as RFC 6750 section 3.1 recommend. The TypeScript SDK own
  own `requireBearerAuth` add `invalid_token`.
- **Topology:** Python run the gateway, server, and provider as three
  loopback listeners. TypeScript run only the gateway on loopback and call
  the server and provider inside the process.

## Check the behavior

Python get 44 tests inside `test_gateway.py`, and TypeScript get 27 tests inside
`test/gateway.test.ts`. Dem dey offline and use temporary loopback ports.

| Criterion | Python test | TypeScript test |
| --- | --- | --- |
| Valid request wey no get `Mcp-Name` pass | `test_tools_list_without_mcp_name_passes` | "tools/list without Mcp-Name pass" |
| `Mcp-Name` na the URI on `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | No ported |
| If `Mcp-Method` no dey or no match, e get 400 and `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "missing Mcp-Method get rejected with 400 and -32020", "Mcp-Method wey no agree with the body get rejected" |
| If `Mcp-Name` no dey or no match, e get rejected and no forward | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name wey no agree with the body get rejected and no forward", "tools/call without Mcp-Name get rejected and no forward" |
| Dem check protocol version | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "missing protocol version na -32020 and older one na -32022" |
| Repeated headers, `Origin`, and GET get rejected | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "dem reject repeated routing header" |
| Valid `Mcp-Param-Region` annotation get mirrored and validated | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "the listed schema get x-mcp-header and the SDK client mirror am" |
| Dem reject invalid annotation | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "valid and invalid x-mcp-header annotations" |
| Header/body mismatch or missing `Mcp-Param` header get rejected | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "dem reject and no forward Region header wey no agree with body", "dem reject missing Region header" |
| Header wey dem no recognize `Mcp-Param` get forwarded but e no grant anything | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | No ported |
| Authentication: token, issuer, audience, expiry, or signature dey miss | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "missing token get 401 with resource metadata and no error code", "token from wrong issuer get 401 even with every scope", "token for another resource get 401", "expired token get 401" |
| Authorization: scopes, kept separate from issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "missing scope get 403 insufficient_scope with the scope wey person suppose request" |
| Projected headers and `clientInfo` no give authorization | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "projected headers no give authorization: headers name one allowed tool, body name another", "identity come from token, no be clientInfo or header" |
| The server check scopes again | `test_server_rechecks_scope_when_gateway_bypassed` | "server check scopes again if gateway no dey used" |
| Step-up: challenge, consent, union, one retry | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, union of scopes, and one retry" |
| If person refuse step-up, existing access remain and e no loop | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "refusal keep existing access and no loop" |
| Step-up retries get limit | `test_step_up_bounded_when_issuer_grants_subset` | "retries get limit when issuer grant only some of the scopes" |
| RFC 9207 `iss` dem check am before the code exchange | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: wrong or missing iss stop the process before token exchange" |
| Same trace ID and correct parent links to provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "same trace ID, new span IDs, tracestate kept, sensitive baggage dropped" |
| `tracestate` kept, sensitive baggage dropped, user token no forward | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "same trace ID, new span IDs, tracestate kept, sensitive baggage dropped" |
| If `traceparent` no dey well-formed, e start new trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | "malformed traceparent start new trace instead of making the call fail" |
| Response wey lost: new ID, same key, one side effect, no `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "new request ID, same operation key, one booking" |
| If response lost and retry don finish, e go throw `ResponseLost` | `test_fresh_key_retry_would_double_book` | "if response lost, e go show as ResponseLost when retries don finish" |
| New key fit book am twice, and if dem reuse key with new arguments, e go fail | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Dem no port am |
| The documented demo output match | `test_documented_demo_output` | E no apply |

## Wetin dis lab no cover

- A real identity provider, browser redirects, PKCE, authorization server
  discovery, client registration, and refresh tokens.
- An OpenTelemetry SDK and exporter. Dis lab dey record spans for memory so tests
  fit assert on dem.
- Response caching for the gateway. Check each result im `cacheScope` bifo wan
  shared intermediary cache am.
- The Tasks extension, rate limiting, and production key management.

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, and
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (no accept an invalid `x-mcp-header` for registration) and
  `src/mcp/client/auth/utils.py` (`union_scopes` and
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) and
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- The lab patterns follow `02-Security/samples/cimd-dcr-auth` for dis
  repository, without changing am.
- [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  and di [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), and
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Go back to di [Advanced Topics lessons](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->