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

From `05-AdvancedTopics`, install the [pinned requirements](../requirements.txt)
in a virtual environment, then run:

```powershell
python samples\advanced_client.py
```

The [server](../samples/advanced_server.py) uses a small public document
allowlist instead of accepting arbitrary filesystem paths. The
[client](../samples/advanced_client.py) opens `weather`, passes the returned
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

## Legacy note

Roots is deprecated in MCP `2026-07-28`. During compatibility maintenance,
`roots/list` travels inside MRTR rather than an unsolicited server request;
roots still aren't an access-control boundary. New examples in this lesson
use explicit arguments, resource URIs, and server-minted handles instead.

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
