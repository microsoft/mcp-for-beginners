# User input wey need multiple round trips

This lesson dey focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ask user make e choose note style without keeping the original tool request
open. The server go return `input_required`; the client go collect decision and
retry with new request ID. The tool only dey preview text: e no dey call
model, save file, or do any real-world action.

## Wetin you go learn

- Advertise form elicitation inside client capabilities for every request.
- Recognize `input_required`, `inputRequests`, and protected `requestState`.
- Send state back without changing am with `inputResponses` and new JSON-RPC ID.
- Handle accept, decline, cancel, answers wey no correct, and state wey don expire.
- Bind continuation to the caller and im arguments without claiming say replay
  prevention dey or treating user input as authorization.
- Reject `resultType` wey your client no recognize instead of treating am
  as complete.
- Collect secret with URL-mode elicitation: show the exact destination, ask
  for consent, no ever prefetch, and retry the original request to get the outcome.

## Wetin you need first

Complete [the client lesson](../02-client/README.md) and
[stateless requests](../17-stateless-core/README.md). Choose implementation:

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` and ASP.NET Core integration 2.4.1 | [C# solution](solution/dotnet/README.md) |

You no need cloud resources or model credentials. Na repository
target pins be these, no be the earliest releases wey support am; check the
[support-floor table](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java get only URL-mode client; check
[Parity exercise (Java)](#parity-exercise-java). Rust no dey implemented here;
the fact say e no dey no mean say the SDK feature get limitation.

## Run and observe the exchange

Follow the README for your language. By default, the client dey start real STDIO server.
For HTTP, start the server with `--http`, then pass
`--url http://127.0.0.1:8018/mcp` to the client.

| Stage | Wetin actually happen |
| --- | --- |
| Before input | Client dey call `preview_note` with `topic: "MCP"` and form-elicitation capability metadata. |
| Input required | Server dey complete that request with `resultType: "input_required"`, one `style` input request wey im method na `elicitation/create`, and protected continuation state. |
| User decision | Client dey ask for `brief`, `detailed`, `decline`, or `cancel`. Input wey e no recognize no be approval. Server no dey push request to client. |
| Retry | Client dey call the same tool with the same arguments, new JSON-RPC ID, the exact `requestState`, and `inputResponses.style`. E dey send all required metadata again. |
| Completion | Server dey validate state and the answer, then return `resultType: "complete"`. If person accept `brief` e go produce `brief note about MCP`; decline/cancel go produce error result without note. |

Python and TypeScript show the two calls clearly. C# dey use im SDK
elicitation handler and automatic retry; the wire tests dey verify im new ID,
unchanged state, arguments, and input response instead of assuming them.

If you request form input without that capability, e go return `-32021`. Python and C#
dey check am explicitly on every tool call. TypeScript elicitation helper dey check
when e dey return input request, including when e ask again after answer miss.
E no require elicitation to return preview wey don already complete. All three
SDK clients still dey advertise form capability for their retries.

### Check `resultType` before you act

The [basic protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
set three rules for results:

- A result **MUST** include `resultType`. Server wey dey use revision 2026-07-28
  wey leave am out don send invalid result.
- A `resultType` value wey client no recognize **MUST** be considered
  invalid. The supported set na the core values, `complete` and
  `input_required`, plus values from extensions wey dem advertise through
  capabilities. This client no advertise any.
- Clients **MUST** treat missing `resultType` as `complete` only for
  backward compatibility with servers wey dey use earlier protocol revisions, wey
  no dey send the field.

The Python SDK dey reject tool result without `resultType` on a 2026-07-28
connection, but e dey accept unknown string like `"mystery"`. The Python
clients dey close that gap with small `known()` check wey dey raise error
instead of printing result. `test_result_type.py` dey prove both cases against
the real server.

## Protect continuation state

> [!WARNING]
> HTTP mode dey use public teaching identities `Bearer local-alice` and
> `Bearer local-bob`. Dem no be production authentication: another local
> user fit impersonate either one. The listeners dey bind to loopback, restrict Host,
> and reject browser Origin headers. No expose or tunnel them.

The server dey derive identity at this local boundary, never from `clientInfo`
or tool argument. STDIO dey use the process boundary and `local-process`.
Production deployments need independently validated credentials and per-call
authorization.

| Implementation | State protection |
| --- | --- |
| Python | `RequestStateSecurity` with random process-local key, expiry, SDK request binding, and caller-binding callback. |
| TypeScript | `createRequestStateCodec` with random key and expiry; signed method/caller binding plus protected tool/topic values wey dem check on retry. The token dey signed, **e no dey encrypted**. |
| C# | ASP.NET Core ephemeral data protection wey get time limit; dem dey check protected caller, method, tool, and topic on retry. Dem no dey write any keys to the user profile. |

State dey expire after ten minutes. Tests dey set `SAMPLE_STATE_TTL_SECONDS=1` to
test expiry without waiting long. All implementations dey lose their keys when dem
restart. Real multi-instance deployment need securely shared keys and
consistent identity boundary.

Make tokens remain opaque to clients and no put secrets inside them. Integrity and
expiry no make token single-use. The test deliberately dey replay valid
continuation and receive the same harmless preview. Tool wey dey change things go
need durable caller-bound idempotency or transactional nonce consumption.
Input validation and user consent no replace authorization.

## Verify the behavior

Each language dey run the same five tests against im real SDK server. Dem cover
both transports, actual SDK clients, declared capabilities, accept/decline/
cancel, invalid styles, missing answers, tampering, caller/topic changes,
expiry, and safe replay. Forwarding HTTP recorder dey check the SDK client
fresh retry ID and exact state echo. Tests dey supply deterministic answers only
to the client wey test launch; the normal client dey wait for user choice.

Use Inspector 2.18.0 for modern mode to discover each server and list `preview_note`.
The recorded Inspector 2.17.0 check cover **tool discovery**, no be interactive MRTR
completion; use the SDK client or tests for the full input exchange.

HTTP tests dey start only after the server answer real `server/discover`
request. The shared `readiness.py` helper dey retry with backoff for up to 20
seconds and then fail with the last error, so slow machine no go cause
false failure. The servers also dey start listening before dem print their URL.

## Ask for browser without exposing credentials

Form be like when you answer receptionist question aloud: the receptionist
go hear your answer and pass am on. URL mode be like when receptionist point
you to private booth wey belong to bank. You type your PIN inside the
booth, and the receptionist no go hear am. When you come back, the
receptionist go ask the bank again, and the bank go say whether you don finish.

For this lab, the receptionist na the MCP client, the booth na small page wey the
server dey host on `127.0.0.1`, and asking again na retry of the original tool
call. The `demo_forecast` tool need made-up API key before e go return
made-up forecast. The key no dey ever reach the client, im logs, or model.
This part dey implemented for Python only.

### Choose form mode or URL mode

| | Form mode (`preview_note`) | URL mode (`demo_forecast`) |
| --- | --- | --- |
| Server dey send | `mode: "form"`, `message`, and `requestedSchema` | `mode: "url"`, `message`, and `url`; no fields |
| Person dey answer | Inside the client own UI | For the server page, inside browser |
| Client dey return | `accept` with `content`, `decline`, or `cancel` | `accept` (consent only), `decline`, or `cancel`; no content |
| Who dey see the answer | Client, then server | Server only |
| Use am for | Choices wey no sensitive, like note style | Passwords, API keys, access tokens, payment credentials |
| Client opt-in | `elicitation.form` (empty `elicitation` object also mean form) | `elicitation.url` |

> [!IMPORTANT]
> Servers **MUST NOT** use form mode to request passwords, API keys, access
> tokens, or payment credentials, and **MUST** use URL mode for them
> ([Elicitation: user interaction model](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> No ever add password field to form, even for demo.

### Follow the exchange

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Opt in.** The client dey declare
   `{"elicitation": {"form": {}, "url": {}}}` inside each request
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servers **MUST NOT**
   send mode wey the client no support
   ([capabilities](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Without `url`, the server go return error `-32021` with
   `data.requiredCapabilities` and e no go create link. No form fallback dey,
   because secret no fit use form mode. The Python SDK dey advertise both modes
   anytime you pass any `elicitation_callback`, so `url_client.py` dey cancel
   form requests wey e no render.
2. **Correlate opaquely.** The link dey end with random 32-character ID. E no hold
   user name, city, or key. The server dey keep the owner and expiry inside im own
   memory and put the same ID inside `requestState`, wey `MCPServer` dey seal so
   the client no fit read or change am.
3. **Ask for consent.** The client dey show which server dey ask, the reason,
   the full URL, and the highlighted host, plus warnings for Punycode, text
   before `@`, and non-HTTPS pages. Only `open` dey open the browser; any other
   answer na cancel. The client no dey ever fetch the URL or im metadata.
4. **Finish out of band.** The page dey accept the key only from the same person
   wey start the request, only from im own origin, and only once.
5. **Retry to get the outcome.** `accept` mean "I consented," no be "I finished."
   The client dey retry the original `tools/call` with new JSON-RPC ID, the
   same arguments, the exact `requestState`, and `inputResponses.connect`.
   The server dey check im own store. If the page never finish, the server
   go return another `input_required` with the same link, and the client no go
   ask for consent again
   ([URL mode requests](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 remove `notifications/elicitation/complete` and the
`elicitationId` field. The client dey learn the outcome by retrying the original
request, and servers wey need correlate retries dey put their own identifier inside
`requestState` ([changelog item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
No wait for completion notification.

### Run URL-mode lab

For `solution/python`, wey environment come from di
[Python solution](solution/python/README.md) dey active:

```powershell
python -W error url_client.py
```

Type `open`. Your default browser go open di page. Sign in as `local-process`,
enter any made-up key like `demo-key-12345` (8-64 letters, digits, hyphens, or
underscores), and choose **Connect**. Go back to di terminal and press Enter.
Di port and link ID dey different every time you run am:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

If you press Enter before you finish, you go see second
`input_required` line and `The server says the browser step isn't finished yet.`
Run am again and type `decline` to see clear say e no succeed:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Use `--no-browser` to print di URL instead of opening browser. For HTTP,
run `python -W error url_server.py --http` for one terminal and
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` for another one.
Di client dey send `Bearer local-alice`, so sign in to di page as `local-alice`.
Those sign-ins for teaching dey public; real page get im own sign-in, like
OpenID Connect session.

### How di lab dey meet di security rules

All di rules come from di
[elicitation page](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
unless dem note am.

| Rule | Strength | For dis lab |
| --- | --- | --- |
| Show which server dey request information | Client **MUST** | Di prompt name di server and im transport. |
| Give clear options to decline and cancel | Client **MUST** | `decline` and `cancel` for di prompt; `cancel` while e dey wait. |
| No prefetch di URL or im metadata | Client **MUST NOT** | Di client no ever connect to di page; tests count every request to di page. |
| No open di URL without clear consent | Client **MUST NOT** | Na only `open` dey start di browser. |
| Show di full URL before consent | Client **MUST** | `Full URL:` line, with non-ASCII characters escaped. |
| Highlight di domain; warn about Punycode | Client **SHOULD** | `Destination: >>> host <<<` and warnings. |
| Open di URL so di client and model no fit see di content or input | Client **MUST** | Di system browser go open am; di client no ever read di page. |
| No end-user data or pre-authenticated access inside di URL | Server **MUST NOT** | Di link get only random ID; di page still need sign-in. |
| Di user wey complete di step must be di same user wey start am | Server **MUST** | Di page sign-in must match di caller wey create di link. |
| Bind elicitation to di client and user identity | Server **MUST** | Di link and sealed `requestState` dey bound to di caller. |
| Credentials no pass through di client; di server no send dem to di client | **MUST** ([OAuth flows section](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Di tool result only talk say di key remain for di server. |
| Handle decline and cancel | Server **MUST** | Di server dey discard di link and return error result. |
| Use HTTPS outside development | Server **SHOULD** | Loopback HTTP na only for dis lab. |

These choices na practice, no be protocol rules: each link work one time and
e expire together with di request state after ten minutes, and di page check `Host`
and `Origin` and send `no-store` and restrictive Content Security Policy.
URL mode dey connect to third-party service; e no be sign-in to di MCP server.
Servers **MUST NOT** depend on URL mode to authorize users for themselves.

### Check URL mode

For `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Expect `Ran 27 tests` and `OK`. Tests answer for di person through injected
callbacks and act like browser with local HTTP client, so no real browser
go open.

| Wetin don prove | Tests for `test_url_mode.py` unless dem note am |
| --- | --- |
| Local opt-in | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Exact destination and consent | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| No prefetch | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Opaque correlation | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Secret stay off di client | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Retry for di outcome; no `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Form versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Decline mean clear failure | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Same user start and finish | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Unknown `resultType` no valid | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Parity exercise (Java)

Port di URL-mode client to di Java SDK modern API
(`io.modelcontextprotocol.modern`). You go find one worked answer for di
[Java URL-mode client](solution/java/README.md). Na client only; e dey talk
to di Python `url_server.py`.

1. Advertise `elicitation.url` inside each request client capabilities.
2. When tool return `input_required` with URL-mode request, print di
   server name, full URL, and host, then read `open`, `decline`, or
   `cancel`.
3. Open di URL only after `open`, with `java.awt.Desktop.browse` or by
   printing am. No send any HTTP request to am from di client.
4. Retry di original `tools/call` with fresh request ID, di same
   arguments, di exact `requestState`, and `inputResponses.connect`.
5. Reject any `resultType` wey no be `complete` or `input_required`.
6. Point am to `url_server.py --http` and check say e print di same
   `complete:` and `error: decline:` lines as di Python client.

Di worked answer get 4 JUnit tests, and `parity_check.py` e run 6 scenarios
wey compare Java and Python transcripts line by line. One gap still dey:
Java SDK 2.2.0 dey accept result wey no get `resultType` as `complete`, even from
2026-07-28 server, and one parity test record am. Opening real browser na
**UNVERIFIED**; di automated checks dey use `--no-browser`.

## Wetin dis one replace

Elicitation dey use di current
[MRTR pattern](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
E no turn deprecated Sampling or Roots payloads into recommended APIs.
For model generation, use di existing
[direct-provider clients](../03-llm-client/README.md) or
[call model directly (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
For context, use [allowlisted document arguments](../17-stateless-core/README.md).
See [wey lesson 3.14 move](../14-sampling/README.md) and di
[deprecated registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  and `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR guide](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  and `packages/server/src/server/requestStateCodec.ts`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  and `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL mode dey use di installed `mcp==2.3.0` types `ElicitRequestURLParams` and
  `InputRequiredResult` (`mcp_types/_types.py`). Di client capability come
  from `ClientSession` (`mcp/client/session.py`), wey declare form and URL
  modes together whenever one `elicitation_callback` dey set.
- Specification: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [multi round-trip requests (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  and [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Recorded runs and limitations dey inside di [migration report](../../working/mcp-2026-07-28-migration.md).
Go back to di [module learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->