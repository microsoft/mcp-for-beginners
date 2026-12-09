# Multi-round-trip user input

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ask a user to choose a note style without holding the original tool request
open. The server returns `input_required`; the client obtains a decision and
retries with a fresh request ID. The tool only previews text: it doesn't call a
model, save a file, or perform a real-world action.

## Learning objectives

- Advertise form elicitation in each request's client capabilities.
- Recognize `input_required`, `inputRequests`, and protected `requestState`.
- Echo state unchanged with `inputResponses` and a new JSON-RPC ID.
- Handle accept, decline, cancel, malformed answers, and expired state.
- Bind a continuation to its caller and arguments without claiming replay
  prevention or treating user input as authorization.
- Reject a `resultType` your client doesn't recognize instead of treating it
  as complete.
- Collect a secret with URL-mode elicitation: show the exact destination, ask
  for consent, never prefetch, and retry the original request for the outcome.

## Prerequisites

Complete [the client lesson](../02-client/README.md) and
[stateless requests](../17-stateless-core/README.md). Choose an implementation:

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` and ASP.NET Core integration 2.4.1 | [C# solution](solution/dotnet/README.md) |

No cloud resources or model credentials are required. These are repository
target pins, not the earliest supporting releases; see the
[support-floor table](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java has a URL-mode client only; see
[Parity exercise (Java)](#parity-exercise-java). Rust isn't implemented here;
its absence isn't evidence of an SDK feature limitation.

## Run and observe the exchange

Follow your language README. The client starts a real STDIO server by default.
For HTTP, start the server with `--http`, then pass
`--url http://127.0.0.1:8018/mcp` to the client.

| Stage | Actual behavior |
| --- | --- |
| Before input | Client calls `preview_note` with `topic: "MCP"` and form-elicitation capability metadata. |
| Input required | Server completes that request with `resultType: "input_required"`, a `style` input request whose method is `elicitation/create`, and protected continuation state. |
| User decision | Client asks for `brief`, `detailed`, `decline`, or `cancel`. Unrecognized input isn't approval. No server-to-client request is pushed. |
| Retry | Client calls the same tool with the same arguments, a fresh JSON-RPC ID, the exact `requestState`, and `inputResponses.style`. All required metadata is sent again. |
| Completion | Server validates state and the answer, then returns `resultType: "complete"`. Accepting `brief` produces `brief note about MCP`; decline/cancel produces an error result with no note. |

Python and TypeScript show the two calls explicitly. C# uses its SDK's
elicitation handler and automatic retry; the wire tests verify its new ID,
unchanged state, arguments, and input response rather than assuming them.

Requesting form input without that capability returns `-32021`. Python and C#
check it explicitly on every tool call. TypeScript's elicitation helper checks
when returning an input request, including a re-prompt after a missing answer.
It doesn't require elicitation to return an already-complete preview. All three
SDK clients continue to advertise form capability on their retries.

### Check `resultType` before you act

The [basic protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
sets three rules for results:

- A result **MUST** include `resultType`. A server on revision 2026-07-28
  that omits it has sent an invalid result.
- A `resultType` value the client doesn't recognize **MUST** be considered
  invalid. The supported set is the core values, `complete` and
  `input_required`, plus values from extensions advertised through
  capabilities. This client advertises none.
- Clients **MUST** treat an absent `resultType` as `complete` only for
  backward compatibility with servers on earlier protocol revisions, which
  don't send the field.

The Python SDK rejects a tool result without `resultType` on a 2026-07-28
connection, but it accepts an unknown string such as `"mystery"`. The Python
clients close that gap with a small `known()` check that raises an error
instead of printing a result. `test_result_type.py` proves both cases against
the real server.

## Protect continuation state

> [!WARNING]
> HTTP mode uses public teaching identities `Bearer local-alice` and
> `Bearer local-bob`. They aren't production authentication: another local
> user can impersonate either. The listeners bind to loopback, restrict Host,
> and reject browser Origin headers. Don't expose or tunnel them.

The server derives identity at this local boundary, never from `clientInfo`
or a tool argument. STDIO uses the process boundary and `local-process`.
Production deployments need independently validated credentials and per-call
authorization.

| Implementation | State protection |
| --- | --- |
| Python | `RequestStateSecurity` with a random process-local key, expiry, SDK request binding, and a caller-binding callback. |
| TypeScript | `createRequestStateCodec` with a random key and expiry; signed method/caller binding plus protected tool/topic values checked on retry. The token is signed, **not encrypted**. |
| C# | ASP.NET Core ephemeral, time-limited data protection; protected caller, method, tool, and topic checked on retry. No keys are written to the user's profile. |

State expires after ten minutes. Tests set `SAMPLE_STATE_TTL_SECONDS=1` to
exercise expiry without a long wait. All implementations lose their keys on
restart. A real multi-instance deployment needs securely shared keys and a
consistent identity boundary.

Keep tokens opaque to clients and don't put secrets in them. Integrity and
expiry don't make a token single-use. The test deliberately replays a valid
continuation and receives the same harmless preview. A mutating tool would
need durable caller-bound idempotency or transactional nonce consumption.
Input validation and user consent don't replace authorization.

## Verify the behavior

Each language runs the same five tests against its real SDK server. They cover
both transports, actual SDK clients, declared capabilities, accept/decline/
cancel, invalid styles, missing answers, tampering, caller/topic changes,
expiry, and safe replay. A forwarding HTTP recorder checks the SDK client's
fresh retry ID and exact state echo. Tests supply deterministic answers only
to the test-launched client; the normal client waits for the user's choice.

Inspector 2.17.0 in modern mode discovers each server and lists `preview_note`.
The recorded Inspector check is **tool discovery**, not interactive MRTR
completion; use the SDK client or tests for the full input exchange.

HTTP tests start only after the server answers a real `server/discover`
request. The shared `readiness.py` helper retries with backoff for up to 20
seconds and then fails with the last error, so a slow machine doesn't cause a
false failure. The servers also start listening before they print their URL.

## Ask in the browser without exposing credentials

A form is like answering a receptionist's question out loud: the receptionist
hears your answer and passes it on. URL mode is like the receptionist pointing
you to a private booth that belongs to the bank. You type your PIN in the
booth, and the receptionist never hears it. When you come back, the
receptionist asks the bank again, and the bank says whether you finished.

In this lab, the receptionist is the MCP client, the booth is a small page the
server hosts on `127.0.0.1`, and asking again is a retry of the original tool
call. The `demo_forecast` tool needs a made-up API key before it returns a
made-up forecast. The key never reaches the client, its logs, or a model.
This part is implemented in Python only.

### Choose form mode or URL mode

| | Form mode (`preview_note`) | URL mode (`demo_forecast`) |
| --- | --- | --- |
| Server sends | `mode: "form"`, `message`, and `requestedSchema` | `mode: "url"`, `message`, and `url`; no fields |
| Person answers | In the client's own UI | On the server's page, in a browser |
| Client returns | `accept` with `content`, `decline`, or `cancel` | `accept` (consent only), `decline`, or `cancel`; no content |
| Who sees the answer | Client, then server | Server only |
| Use it for | Non-sensitive choices, such as a note style | Passwords, API keys, access tokens, payment credentials |
| Client opt-in | `elicitation.form` (an empty `elicitation` object also means form) | `elicitation.url` |

> [!IMPORTANT]
> Servers **MUST NOT** use form mode to request passwords, API keys, access
> tokens, or payment credentials, and **MUST** use URL mode for them
> ([Elicitation: user interaction model](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Never add a password field to a form, even for a demo.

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

1. **Opt in.** The client declares
   `{"elicitation": {"form": {}, "url": {}}}` in each request's
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servers **MUST NOT**
   send a mode the client doesn't support
   ([capabilities](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Without `url`, the server returns error `-32021` with
   `data.requiredCapabilities` and creates no link. There's no form fallback,
   because a secret can't use form mode. The Python SDK advertises both modes
   whenever you pass any `elicitation_callback`, so `url_client.py` cancels
   form requests it doesn't render.
2. **Correlate opaquely.** The link ends in a random 32-character ID. It holds
   no user name, city, or key. The server keeps the owner and expiry in its own
   memory and puts the same ID in `requestState`, which `MCPServer` seals so
   the client can't read or change it.
3. **Ask for consent.** The client shows which server is asking, the reason,
   the full URL, and the highlighted host, plus warnings for Punycode, text
   before `@`, and non-HTTPS pages. Only `open` opens the browser; any other
   answer is a cancel. The client never fetches the URL or its metadata.
4. **Finish out of band.** The page accepts the key only from the same person
   who started the request, only from its own origin, and only once.
5. **Retry for the outcome.** `accept` means "I consented," not "I finished."
   The client retries the original `tools/call` with a fresh JSON-RPC ID, the
   same arguments, the exact `requestState`, and `inputResponses.connect`.
   The server checks its own store. If the page isn't finished, the server
   returns another `input_required` with the same link, and the client doesn't
   ask for consent again
   ([URL mode requests](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 removed `notifications/elicitation/complete` and the
`elicitationId` field. The client learns the outcome by retrying the original
request, and servers that need to correlate retries put their own identifier in
`requestState` ([changelog item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Don't wait for a completion notification.

### Run the URL-mode lab

In `solution/python`, with the environment from the
[Python solution](solution/python/README.md) active:

```powershell
python -W error url_client.py
```

Type `open`. Your default browser opens the page. Sign in as `local-process`,
enter a made-up key such as `demo-key-12345` (8-64 letters, digits, hyphens, or
underscores), and select **Connect**. Return to the terminal and press Enter.
The port and link ID differ on each run:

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

If you press Enter before you finish, you see a second
`input_required` line and `The server says the browser step isn't finished yet.`
Run again and type `decline` to see a clear non-success:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Use `--no-browser` to print the URL instead of opening a browser. For HTTP,
run `python -W error url_server.py --http` in one terminal and
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` in another.
The client sends `Bearer local-alice`, so sign in to the page as `local-alice`.
Those teaching sign-ins are public; a real page uses its own sign-in, such as
an OpenID Connect session.

### How the lab meets the security rules

All rules come from the
[elicitation page](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
unless noted.

| Rule | Strength | In this lab |
| --- | --- | --- |
| Show which server is requesting information | Client **MUST** | The prompt names the server and its transport. |
| Offer clear decline and cancel options | Client **MUST** | `decline` and `cancel` at the prompt; `cancel` while waiting. |
| Don't prefetch the URL or its metadata | Client **MUST NOT** | The client never connects to the page; tests count every page request. |
| Don't open the URL without explicit consent | Client **MUST NOT** | Only `open` starts the browser. |
| Show the full URL before consent | Client **MUST** | `Full URL:` line, with non-ASCII characters escaped. |
| Highlight the domain; warn about Punycode | Client **SHOULD** | `Destination: >>> host <<<` and warnings. |
| Open the URL so the client and model can't see the content or input | Client **MUST** | The system browser opens it; the client never reads the page. |
| No end-user data or pre-authenticated access in the URL | Server **MUST NOT** | The link holds only a random ID; the page still requires sign-in. |
| The user who completes the step is the user who started it | Server **MUST** | The page's sign-in must match the caller that created the link. |
| Bind elicitation to the client and user identity | Server **MUST** | The link and sealed `requestState` are bound to the caller. |
| Credentials don't transit the client; the server doesn't send them to the client | **MUST** ([OAuth flows section](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | The tool result says only that the key stayed on the server. |
| Handle decline and cancel | Server **MUST** | The server discards the link and returns an error result. |
| Use HTTPS outside development | Server **SHOULD** | Loopback HTTP is for this lab only. |

These choices are practice, not protocol rules: each link works once and
expires with the request state after ten minutes, and the page checks `Host`
and `Origin` and sends `no-store` and a restrictive Content Security Policy.
URL mode connects a third-party service; it isn't sign-in to the MCP server.
Servers **MUST NOT** rely on URL mode to authorize users for themselves.

### Verify URL mode

In `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Expect `Ran 27 tests` and `OK`. Tests answer for the person through injected
callbacks and act as the browser with a local HTTP client, so no real browser
opens.

| What's proven | Tests in `test_url_mode.py` unless noted |
| --- | --- |
| Local opt-in | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Exact destination and consent | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| No prefetch | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Opaque correlation | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Secret stays off the client | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Retry for the outcome; no `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Form versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Decline is a clear non-success | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Same user starts and finishes | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Unknown `resultType` is invalid | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Parity exercise (Java)

Port the URL-mode client to the Java SDK's modern API
(`io.modelcontextprotocol.modern`). A worked answer is in the
[Java URL-mode client](solution/java/README.md). It is a client only; it talks
to the Python `url_server.py`.

1. Advertise `elicitation.url` in each request's client capabilities.
2. When a tool returns `input_required` with a URL-mode request, print the
   server name, the full URL, and the host, then read `open`, `decline`, or
   `cancel`.
3. Open the URL only after `open`, with `java.awt.Desktop.browse` or by
   printing it. Don't send any HTTP request to it from the client.
4. Retry the original `tools/call` with a fresh request ID, the same
   arguments, the exact `requestState`, and `inputResponses.connect`.
5. Reject any `resultType` other than `complete` or `input_required`.
6. Point it at `url_server.py --http` and check that it prints the same
   `complete:` and `error: decline:` lines as the Python client.

The worked answer has 4 JUnit tests, and `parity_check.py` runs 6 scenarios
that compare the Java and Python transcripts line by line. One gap remains:
Java SDK 2.2.0 accepts a result with no `resultType` as `complete`, even from a
2026-07-28 server, and a parity test records that. Opening a real browser is
**UNVERIFIED**; the automated checks use `--no-browser`.

## What this replaces

Elicitation uses the current
[MRTR pattern](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
It doesn't turn deprecated Sampling or Roots payloads into recommended APIs.
For model generation, use the existing
[direct-provider clients](../03-llm-client/README.md) or
[call a model directly (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
For context, use [allowlisted document arguments](../17-stateless-core/README.md).
See [where lesson 3.14 moved](../14-sampling/README.md) and the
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
- URL mode uses the installed `mcp==2.3.0` types `ElicitRequestURLParams` and
  `InputRequiredResult` (`mcp_types/_types.py`). The client capability comes
  from `ClientSession` (`mcp/client/session.py`), which declares form and URL
  modes together whenever an `elicitation_callback` is set.
- Specification: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [multi round-trip requests (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  and [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Recorded runs and limitations are in the [migration report](../../working/mcp-2026-07-28-migration.md).
Return to the [module learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->