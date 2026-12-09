# Explicit context and server-minted handles

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
The example uses Python **3.13.17** and the official `mcp` SDK **2.3.0**.

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
A handle is an opaque identifier used to refer to server-held state. OS means
operating system.

## Learning objectives

- Pass context explicitly through tool arguments and resource URIs.
- Distinguish context selection from permission to access data.
- Create, use, expire, and revoke an opaque context handle.
- Design cross-call state without protocol sessions.

## Why this replaces Roots

An application often needs several calls to refer to the same document. That
doesn't require a client to advertise filesystem roots or a server to remember
an initialized connection. Choose one of three current patterns:

| Requirement | Pattern |
| --- | --- |
| Small context | Pass an allowlisted document name as an argument |
| Addressable content | Read `lesson://documents/weather` |
| Cross-call state | Pass a server-minted opaque handle as an argument |

Neither a URI nor a handle is an authorization decision. A supplied filesystem
path doesn't grant permission to read that path.

## Run the example

From `05-AdvancedTopics`, install the [pinned requirements](../../../../05-AdvancedTopics/requirements.txt)
in a virtual environment, then run:

```powershell
python samples\advanced_client.py
```

The [server](../../../../05-AdvancedTopics/samples/advanced_server.py) uses a small public document
allowlist instead of accepting arbitrary filesystem paths. The
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) opens `weather`, passes the returned
handle to `read_context`, and closes it in a `finally` block. It uses
`Client(..., mode="2026-07-28")`; there is no initialization handshake.

The `ContextStore` binds each handle to the local OS principal, expires it
after 60 seconds, and rechecks the document allowlist on every read. Revocation
removes the handle. Unknown, expired, wrong-owner, and revoked handles produce
the same error so callers can't distinguish another user's handle.

This is a **stdio-only context example**. Its OS-user binding is appropriate
to a locally launched subprocess, not a shared remote HTTP server. A deployed
version must obtain the principal from validated authentication middleware,
not from a tool argument, client metadata, or an arbitrary request header.
Store handles in an authorized shared backend if multiple replicas need them.
Keep expiry and per-operation authorization checks even when the handle is
cryptographically unpredictable.

## Prove caller A's handle is denied to caller B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` in
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) runs two in-process
clients against one shared `ContextStore`, with principals `alice` and `bob`,
and negotiates `2026-07-28`. Alice opens a context and gets a handle. Bob
replays that exact handle and receives the same `Context unavailable` error as
a forged handle, so the error doesn't reveal that the handle exists. Bob's
`close_context` also fails, and Alice can still read afterwards. Remove the
`entry.principal != principal` check in `ContextStore.read` and this test
fails. A handle names state; it never authorizes the caller.

## MRTR isn't a session

When a tool needs more non-sensitive input, return an `InputRequiredResult`
and let the client retry the original operation with `inputResponses`.
The [protocol lesson](../mcp-protocol-features/README.md) exercises that flow.
If you use `requestState`, bind integrity-protected state to the principal,
operation, parameters, and a short expiry; enforce single use server-side when
the operation requires it. This example needs no `requestState` because its
audience choice only affects a read-only brief.

## Exercise

Run the context tests, then add a third document to the server's allowlist.
Verify that an unknown name, traversal string, wrong owner, expired handle,
and closed handle fail. Explain where authentication would supply identity in
a remote deployment.

```powershell
python -m pytest tests\test_advanced.py -q
```

## History: how Roots used to work

> [!NOTE]
> Before `2026-07-28`, a server could send an unsolicited `roots/list` request
> to learn which directories the client exposed. Roots is deprecated in
> `2026-07-28` and becomes eligible for removal on or after 2027-07-28; that
> date isn't a removal promise. A server that still needs roots for
> compatibility asks for them inside an MRTR `input_required` result, not as a
> server-initiated request. Roots were never an access-control boundary: the
> client doesn't enforce them, so the server still authorizes every path.
> Teach explicit arguments, resource URIs, and server-minted handles instead,
> as this lesson does.

## Check and recap

Does possession of a handle prove the caller may read a document? No. The
server must check the caller and expiry on each read. This local example binds
handles to the operating-system user; a shared service needs an authenticated
principal and appropriate shared storage.

## References

- [Deprecated features and replacements](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Stateless lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Multi round-trip requests](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## What's next

**Previous:** [multimodal content](../mcp-multi-modality/README.md) ·
**Next:** [routing](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->