# Context wey dem state clearly and handles wey server create

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Di example dey use Python **3.13.17** and di official `mcp` SDK **2.3.0**.

**Stage 5 · Advanced · E go take about 60–120 minutes**, no count setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare di [local test environment](../README.md#run-and-validate).
Opaque identifier wey dem dey use to refer to state wey server dey hold. OS mean
operating system.

## Learning objectives

- Pass context directly through tool arguments and resource URIs.
- Know di difference between choosing context and getting permission to access data.
- Create, use, expire, and revoke opaque context handle.
- Design state wey go work across calls without protocol sessions.

## Why dis one dey replace Roots

Application fit need several calls to refer to di same document. Dat
no mean say client must advertise filesystem roots or server must remember
connection wey don initialize. Choose one of these three current patterns:

| Wetin you need | Pattern |
| --- | --- |
| Small context | Pass document name wey dey on allowlist as argument |
| Content wey person fit address | Read `lesson://documents/weather` |
| State wey dey cross calls | Pass opaque handle wey server create as argument |

URI or handle no be authorization decision. Filesystem
path wey person provide no give permission to read dat path.

## Run di example

From `05-AdvancedTopics`, install di [requirements wey dem pin](../../../../05-AdvancedTopics/requirements.txt)
inside virtual environment, then run:

```powershell
python samples\advanced_client.py
```

Di [server](../../../../05-AdvancedTopics/samples/advanced_server.py) dey use small allowlist of public documents
instead of accepting any filesystem path. Di
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) dey open `weather`, pass di returned
handle to `read_context`, and close am inside `finally` block. E dey use
`Client(..., mode="2026-07-28")`; no initialization handshake dey happen.

Di `ContextStore` dey tie each handle to di local OS principal, make am expire
after 60 seconds, and check di document allowlist again every time e read. Revocation
remove di handle. Unknown, expired, wrong-owner, and revoked handles dey produce
di same error so callers no fit tell say handle belong to another user.

Dis na **context example wey use stdio only**. Di way e tie am to OS user dey right
for subprocess wey dem launch locally, no be shared remote HTTP server. Version wey dem deploy
must get di principal from authentication middleware wey dem validate,
no be from tool argument, client metadata, or any request header wey person fit choose.
Store handles inside authorized shared backend if several replicas need dem.
Keep expiry and authorization checks for every operation even when handle
hard to predict cryptographically.

## Prove say caller B no fit use caller A handle

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` inside
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) dey run two clients inside di same process
against one shared `ContextStore`, with principals `alice` and `bob`,
and negotiate `2026-07-28`. Alice open context and get handle. Bob
try use dat exact handle again and get di same `Context unavailable` error as
forged handle, so di error no reveal say di handle dey exist. Bob
`close_context` one too fail, and Alice still fit read afterwards. Remove di
`entry.principal != principal` check inside `ContextStore.read` and dis test
go fail. Handle point to state; e no ever give caller authorization.

## MRTR no be session

When tool need more input wey no sensitive, return one `InputRequiredResult`
and make client try di original operation again with `inputResponses`.
Di [protocol lesson](../mcp-protocol-features/README.md) dey teach dat flow.
If you use `requestState`, tie state wey integrity-protected to di principal,
operation, parameters, and short expiry; enforce single use for am on server side when
di operation need am. Dis example no need `requestState` because di
audience choice dey only affect brief wey person fit read.

## Exercise

Run di context tests, then add third document to di server allowlist.
Check say unknown name, traversal string, wrong owner, expired handle,
and closed handle no work. Explain where authentication go provide identity for
remote deployment.

```powershell
python -m pytest tests\test_advanced.py -q
```

## History: how Roots bin work before

> [!NOTE]
> Before `2026-07-28`, server fit send request wey person no ask for `roots/list` request
> to find out which directories client expose. Roots don depreciate for
> `2026-07-28` and fit be removed on or after 2027-07-28; dat
> date no mean say dem promise to remove am. Server wey still need Roots for
> compatibility dey ask for dem inside MRTR `input_required` result, no be as request wey
> server start by itself. Roots no be access-control boundary at any time: di
> client no dey enforce dem, so server still need authorize every path.
> Teach explicit arguments, resource URIs, and handles wey server create instead,
> as dis lesson dey do.

## Check and recap

If caller get handle, e prove say e fit read document? No. Di
server must check caller and expiry every time e read. Dis local example tie
handles to operating-system user; shared service need authenticated
principal and suitable shared storage.

## References

- [Deprecated features and wetin replace dem](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Stateless lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Requests wey need several round trips](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Wetin come next

**Previous:** [multimodal content](../mcp-multi-modality/README.md) ·
**Next:** [routing](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->