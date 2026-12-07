# Gateway policy: authorize the request a gateway actually forwards

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Many MCP deployments put a gateway in front of the server. The gateway routes,
rate-limits, and authorizes traffic, often without parsing JSON. Since
2026-07-28, HTTP clients copy the JSON-RPC method, the tool or resource name,
and selected tool arguments into HTTP headers so that gateways can do this
cheaply. Those headers are claims made by the client, not facts. In this lab,
you build a gateway that proves the headers match the body, authenticates the
token, and then authorizes from the token and the body it forwards, never from
a header alone.

Think of an office building's front desk. Your visitor sticker says "Floor 3,
meeting with Sam." The guard checks that the sticker matches the booking in
the visitor log, checks your ID card, and decides from the booking and the ID
card. A sticker that disagrees with the booking sends you back to reception,
and a sticker on its own never opens a door.

## Learning objectives

- Check `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, and `Mcp-Param-*`
  against the JSON-RPC body, and reject a mismatch with HTTP 400 and `-32020`.
- Annotate a nonsecret tool argument with `x-mcp-header`, and recognize the
  annotations the specification forbids.
- Keep authentication (signature, issuer, audience, expiry) separate from
  authorization (scopes), and prove that projected headers never grant access.
- Return a `403 insufficient_scope` challenge, then run a bounded step-up that
  requests the union of scopes and handles a user who refuses.
- Carry W3C `traceparent`, `tracestate`, and `baggage` across the MCP hop to a
  downstream provider, and drop sensitive baggage on the way.
- Retry a write whose response was lost with a new request ID and the same
  operation key, so the write happens once.

## Prerequisites

Complete [OAuth-protected MCP greeting](../mcp-oauth2-demo/README.md),
[Route MCP tool requests](../mcp-routing/README.md), and
[Stateless requests and explicit handles](../../03-GettingStarted/17-stateless-core/README.md).
The [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
introduces the header and RFC 9207 checks that this lab builds on.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` and `@modelcontextprotocol/client` 2.4.0 | [TypeScript solution](solution/typescript/README.md) |

You don't need a cloud subscription, a real identity provider, or production
credentials. Everything runs on `127.0.0.1` with a local issuer whose signing
key is public on purpose, so never reuse it. The Azure API Management policy
at the end of this lesson is an optional, untested elective.

## How the request flows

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

Each solution has the same four parts:

| Part | Python | TypeScript | What it does |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validates, authenticates, authorizes, records a span, and forwards the exact bytes it checked. |
| MCP server | `server.py` | `src/server.ts` | Exposes `get_forecast(region)` and `book_slot(operation_key, region, slot)`, re-checks scopes, and calls the provider. |
| Host client | `client.py` | `src/client.ts` | Mirrors headers, steps up scopes, propagates trace context, and retries lost responses safely. |
| Lab issuer | `tokens.py` | `src/tokens.ts` | Mints and verifies HS256 tokens, and runs a fake consent and code exchange. |

## Run the lab

From [`solution/python`](solution/python/README.md), install the pinned SDK and
run the host client. It starts the provider, the MCP server, and the gateway
on free loopback ports.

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

| Output | What it shows |
| --- | --- |
| `tools/list` | Neither tool is excluded, so both `x-mcp-header` annotations are valid. |
| `same_trace` | The server's span shares the host's trace ID. |
| `provider hop` | The host sent `tenant=contoso,user.email=alice@example.com`. Only the allowlisted `tenant` member reached the provider. |
| `step-up consent` | The token had `forecast:read`. The `book_slot` challenge asked for `slots:book`, and the client requested the union of both. |
| `book_slot` | The gateway dropped the first response after the booking committed. The retry used a new request ID and the same operation key, so the store replayed the booking instead of making a second one. |

The TypeScript solution has tests only. From
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Check the routing headers against the body

A Streamable HTTP client sends these headers on every POST. A gateway can
read them without parsing JSON, so it must first prove they're true.

| Header | Body source | Required on |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Every request |
| `Mcp-Method` | `method` | Every request |
| `Mcp-Name` | `params.name` | `tools/call` and `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

A method that names nothing, such as `tools/list` or `server/discover`, has no
`Mcp-Name`, and the gateway accepts it:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Start from a valid request and change one thing, and the gateway refuses it
before forwarding anything. These are the same negative cases the
[2.x security sample](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
sends to its server:

| Change to a valid request | Result | Python test |
| --- | --- | --- |
| Remove `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Send `Mcp-Method: tools/list` with a `tools/call` body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Send `tools/call` without `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Send `resources/read` with `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Remove `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Send `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` with `data.supported` | `test_older_protocol_version_rejected_400_32022` |

The valid `tools/list` request above, with no `Mcp-Name`, is
`test_tools_list_without_mcp_name_passes`.

For `resources/read`, `Mcp-Name` carries the URI, for example
`Mcp-Name: forecast://regions`. A value that can't travel as plain ASCII uses
the `=?base64?...?=` sentinel, and the gateway decodes it before comparing.

The gateway runs its checks in a fixed order, and each failure stops the
request before anything is forwarded:

1. Reject a browser `Origin` (403), a non-JSON body (415), or a body over
   64 KB (413).
2. Authenticate the bearer token (401).
3. Parse one JSON-RPC request (`-32700` or `-32600`).
4. Reject a repeated routing header, a missing `MCP-Protocol-Version`
   (`-32020`), or a version the gateway doesn't support (`-32022`).
5. Check `Mcp-Method` and `Mcp-Name` against the body (`-32020`).
6. Look up the tool or method in the gateway policy. Anything not listed gets
   403 `access_denied`.
7. Check each `Mcp-Param-*` header against the tool arguments (`-32020`).
8. Check scopes (403 `insufficient_scope`).
9. Record a gateway span and forward the validated bytes.

A header that disagrees with the body gets HTTP 400 and a JSON-RPC error,
for example:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Mirror a nonsecret argument with `Mcp-Param-Region`

A server may ask clients to copy a tool argument into an `Mcp-Param-{Name}`
header. The forecast region isn't secret, so the Python server annotates it:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` then returns this property schema, and the client sends
`Mcp-Param-Region: north` with every call:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

The specification makes an annotation invalid when its value is empty, isn't
an RFC 9110 token, or repeats another annotation case-insensitively. It's
also invalid on a `number`, `object`, or `array` parameter, or on a property
reached through `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
or `$ref`. Clients must drop a tool with an invalid annotation from their
tool list. The Python SDK goes further and refuses to register the tool.

> [!IMPORTANT]
> Proxies, load balancers, and logs can see header values. Never annotate a
> password, API key, token, or personal data. The specification says servers
> **SHOULD NOT** do this.

The gateway also forwards an `Mcp-Param-*` header it doesn't recognize, as the
specification requires, but that header never changes a policy decision.

## Authenticate, then authorize from the body

The gateway runs two separate checks, and a test covers each failure on its
own.

**Authentication** answers "Who is calling?" The gateway verifies the
signature, `iss`, `aud`, and `exp`. A token from another issuer fails even
when it carries every scope, and a token minted for another resource fails
because the audience must be this gateway's URL. Both get 401 `invalid_token`.
A request with no token gets 401 with no error code, plus `scope` and
`resource_metadata` so the client knows where to start:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Authorization** answers "May this caller do what the body asks?" The gateway
reads the tool name from the body (after confirming the headers match it) and
looks up the required scope. `slots:admin` implies `slots:book`, because
servers must account for scope hierarchies. A missing scope gets a single
challenge that lists every scope the operation needs:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projected headers never authorize. A request whose headers name
`get_forecast` while the body calls `book_slot` fails the header check before
any scope logic runs. The caller's identity comes only from the token's `sub`
claim. The gateway ignores `clientInfo` and forwards only an allowlist of
headers, so a header such as `X-User: admin` never reaches the server.

The MCP server re-validates the same token and re-checks scopes, so a request
that bypasses the gateway still can't do more than its token allows. When the
server calls the provider, it uses its own credential, never the user's token.

## Step up when a scope is missing

When the host gets `403 insufficient_scope`, it:

1. Reads `scope` from the challenge.
2. Requests the union of the scopes it asked for earlier and the challenged
   scopes. In Python, `union_scopes()` from `mcp.client.auth.utils` does this.
3. Runs consent. The lab issuer calls a consent callback that a test can set
   to approve, refuse, or grant only some scopes.
4. Validates `iss` in the authorization response against the recorded issuer
   before it redeems the code (RFC 9207).
5. Retries the original request once with the new token and a new request ID.

The client allows one step-up for each server and operation. If the user
refuses, the client raises `StepUpDeclined`, keeps its existing token, and
doesn't prompt again for that operation. The calls the old token already
allowed keep working. If the issuer grants only some of the scopes, the retry
fails again and the client stops instead of looping.

> [!NOTE]
> The lab issuer has no browser redirect, PKCE, discovery, or client
> registration. It only shows the consent, union, `iss`, and retry logic. Use
> the [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> or a real identity provider for the full authorization code flow.

## Carry a trace across the MCP hop

The host puts W3C trace context in the request's `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Each hop starts a child span with the same trace ID and a new span ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

The gateway and server spans are siblings because the gateway forwards the
body unchanged, so `_meta.traceparent` still names the host span. To make the
gateway the server's parent, it would have to rewrite the body it just
validated.

On the provider hop, the server sends the trace in standard HTTP headers. It
forwards `tracestate` only when `traceparent` parsed, and it keeps only
allowlisted baggage keys. It strips semicolon-delimited member properties
because the key allowlist doesn't authorize those properties. This drops
`user.email` both as a separate member and as a property on `tenant`. A malformed
`traceparent` doesn't fail the call. The server starts a new trace and drops
`tracestate`, as W3C Trace Context requires.

## Retry a lost response without a second side effect

In 2026-07-28, a broken response stream loses the in-flight request. There's
no `Last-Event-ID` replay. The client must send the request again with a new
request ID, so your application must make the retry safe.

The test gateway forwards a `book_slot` call, lets the booking commit, and
then returns an empty event stream. The client sees no response and raises
`ResponseLost`. It then sends the same arguments, including the same
`operation_key`, under a new JSON-RPC ID. The booking store is keyed by caller
and operation key, so it returns the first booking with `replayed: true`
instead of booking again. A matching test shows that a fresh key would book
twice, and another shows that reusing a key with different arguments fails.

> [!TIP]
> Generate the operation key once for each user intent, before the first
> attempt, and reuse it for every retry of that intent.

## Normative requirements and lab practice

| Rule | Level | Source | Lab evidence |
| --- | --- | --- | --- |
| Send `Mcp-Method` on every request and `Mcp-Name` on `tools/call`, `resources/read`, and `prompts/get` | REQUIRED | [Standard request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing tests |
| Reject a missing or mismatched routing header with 400 and `-32020` | MUST | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing tests |
| An intermediary that relies on mirrored headers rejects an absent or older version | SHOULD | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Version tests |
| Servers may annotate parameters; clients mirror them and drop tools with invalid annotations | MAY / MUST | [Custom headers from tool parameters](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tests |
| Don't annotate sensitive parameters | SHOULD NOT | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` is the only annotated value |
| Validate header values against the body; forward unrecognized `Mcp-Param-*` headers | MUST | [Server behavior for custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` tests |
| Validate the `Origin` header and reject an invalid one with 403 | MUST | [Security and endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin test |
| Validate the token audience; return 401 for an invalid or expired token | MUST | [Token handling](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authentication tests |
| Don't pass the client's token through to an upstream API | MUST NOT | [Security considerations](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Provider credential test |
| Return 403 with `insufficient_scope`, `scope`, and `resource_metadata`, listing all needed scopes in one challenge | SHOULD | [Runtime insufficient scope errors](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope tests |
| Account for scope hierarchies | MUST | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Request the union of scopes, retry a few times at most, and track attempts | SHOULD | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Step-up tests |
| Validate a present `iss` before redeeming the code | MUST | [Authorization response validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 tests |
| When present, `traceparent`, `tracestate`, and `baggage` follow W3C formats | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace tests |
| Re-issue a request from a broken stream with a new request ID | MUST | [Changelog item 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Dropped-response tests |
| Deny unknown tools, allowlist forwarded headers, filter baggage, use an operation key | Practice | This lab | All test groups |

## Map the checks to Azure API Management (optional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) sketches the same checks as an Azure API
Management policy, following
[Configure the APIM boundary](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
It uses `validate-jwt` for authentication, parses the body with
`preserveContent: true`, compares `Mcp-Method`, `Mcp-Name`, and
`Mcp-Param-Region` with the body, checks scopes from the validated token, and
forwards the request with `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` is an untested elective. It wasn't deployed or run. Test
> it in a non-production API Management instance before you rely on it. The
> Python and TypeScript tests are the reference behavior.

## SDK differences you'll notice

- **Invalid annotations:** Python raises `InvalidSignature` when you register
  the tool. TypeScript 2.4.0 logs a warning and registers it anyway, so the
  TypeScript test checks the gateway's own annotation scanner.
- **Routing checks:** Python's `classify_inbound_request()` checks `Mcp-Name`.
  The TypeScript SDK keeps its presence and name checks internal, so
  `src/gateway.ts` performs them itself.
- **Missing-token challenge:** Both lab gateways send no error code when the
  token is missing, as RFC 6750 section 3.1 recommends. The TypeScript SDK's
  own `requireBearerAuth` adds `invalid_token`.
- **Topology:** Python runs the gateway, server, and provider as three
  loopback listeners. TypeScript runs only the gateway on loopback and calls
  the server and provider in process.

## Verify the behavior

Python has 44 tests in `test_gateway.py`, and TypeScript has 27 tests in
`test/gateway.test.ts`. They're offline and use ephemeral loopback ports.

| Criterion | Python test | TypeScript test |
| --- | --- | --- |
| A valid request with no `Mcp-Name` passes | `test_tools_list_without_mcp_name_passes` | "tools/list without Mcp-Name passes" |
| `Mcp-Name` is the URI on `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Not ported |
| Missing or mismatched `Mcp-Method` gets 400 and `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "missing Mcp-Method is rejected with 400 and -32020", "Mcp-Method that disagrees with the body is rejected" |
| Missing or mismatched `Mcp-Name` is rejected and not forwarded | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name that disagrees with the body is rejected and not forwarded", "a tools/call without Mcp-Name is rejected and not forwarded" |
| Protocol version is checked | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "missing protocol version is -32020 and an older one is -32022" |
| Repeated headers, `Origin`, and GET are rejected | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "a repeated routing header is rejected" |
| A valid `Mcp-Param-Region` annotation is mirrored and validated | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "the listed schema carries x-mcp-header and the SDK client mirrors it" |
| An invalid annotation is rejected | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "valid and invalid x-mcp-header annotations" |
| A header/body mismatch or missing `Mcp-Param` header is rejected | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "a Region header that disagrees with the body is rejected and not forwarded", "a missing Region header is rejected" |
| An unrecognized `Mcp-Param` header is forwarded and grants nothing | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Not ported |
| Authentication: missing token, issuer, audience, expiry, signature | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "a missing token gets 401 with resource metadata and no error code", "a token from the wrong issuer gets 401 even with every scope", "a token for another resource gets 401", "an expired token gets 401" |
| Authorization: scopes, kept separate from issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "a missing scope gets 403 insufficient_scope with the scope to request" |
| Projected headers and `clientInfo` don't authorize | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "projected headers don't authorize: headers name an allowed tool, the body names another", "identity comes from the token, not clientInfo or a header" |
| The server re-checks scopes | `test_server_rechecks_scope_when_gateway_bypassed` | "the server re-checks scopes when the gateway is bypassed" |
| Step-up: challenge, consent, union, one retry | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, union of scopes, and one retry" |
| Step-up refusal keeps existing access and doesn't loop | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "a refusal keeps existing access and doesn't loop" |
| Step-up retries are bounded | `test_step_up_bounded_when_issuer_grants_subset` | "retries are bounded when the issuer grants only a subset" |
| RFC 9207 `iss` is checked before the code exchange | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: a wrong or missing iss stops before the token exchange" |
| Same trace ID and correct parent links to the provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "same trace ID, new span IDs, tracestate kept, sensitive baggage dropped" |
| `tracestate` kept, sensitive baggage dropped, user token not forwarded | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "same trace ID, new span IDs, tracestate kept, sensitive baggage dropped" |
| A malformed `traceparent` starts a new trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | "a malformed traceparent starts a new trace instead of failing the call" |
| Dropped response: new ID, same key, one side effect, no `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "new request ID, same operation key, one booking" |
| A lost response with no retry left raises `ResponseLost` | `test_fresh_key_retry_would_double_book` | "a lost response surfaces as ResponseLost when retries run out" |
| A fresh key books twice, and a reused key with new arguments fails | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Not ported |
| The documented demo output matches | `test_documented_demo_output` | Not applicable |

## What this lab doesn't cover

- A real identity provider, browser redirects, PKCE, authorization server
  discovery, client registration, and refresh tokens.
- An OpenTelemetry SDK and exporter. The lab records spans in memory so tests
  can assert on them.
- Response caching at the gateway. Check each result's `cacheScope` before a
  shared intermediary caches it.
- The Tasks extension, rate limiting, and production key management.

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, and
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rejects an invalid `x-mcp-header` at registration) and
  `src/mcp/client/auth/utils.py` (`union_scopes` and
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) and
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- The lab's patterns follow `02-Security/samples/cimd-dcr-auth` in this
  repository, without changing it.
- [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  and the [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), and
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Return to the [Advanced Topics lessons](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->