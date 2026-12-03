# Case Study: Publishing to Social Networks from an Agent with a Remote MCP Server

> **Disclaimer:** Several services and open-source projects can publish to social networks, and a team could also integrate each network's API directly. The scenario below is provided as one worked example of how a **write-capable remote MCP server** can be designed and consumed. Publora is a commercial service with a free tier; the patterns described here apply to any MCP server that performs irreversible actions on a user's behalf.

## Overview

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, excluding account setup.
Complete the [documentation case](./docs-mcp/README.md) and review
[security](../02-Security/README.md). This is a paper-based exercise; it
doesn't require a Publora account or access to a social network.

A *write-capable* tool changes data or performs an external action. A draft is
not the same as an enforced approval gate. *Idempotency* means that repeating
the same request has the intended effect only once under a documented contract.
OAuth is a way for a user to grant an application limited access without
sharing a password. PKCE (Proof Key for Code Exchange) helps protect an OAuth
authorization code from interception.

## Learning objectives

- Distinguish a draft from a server-enforced approval boundary.
- Identify safe behavior when the outcome of a publishing request is uncertain.

Product capabilities below are attributed to the vendor's
[README at revision baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
The source snapshot and hosted service differ. Hosted protocol compatibility,
publication, retry behavior, and no-op behavior are **UNVERIFIED**; don't treat
either version as a verified MCP 2026-07-28 implementation.

Agents are good at drafting content and poor at delivering it. A model can write a release announcement in seconds, and then the work stops: publishing it means an API per network, an OAuth app per network, and a different set of media rules for each. Most teams solve this by copying the text into a browser by hand.

This case study looks at how that last step is closed with a single remote MCP server, and — more usefully for anyone building one — at the design decisions a **write-capable** server has to get right. Reading data is forgiving. Publishing is not: a wrong tool call is visible to an audience and cannot be undone.

## Scenario

A small developer-relations team drafts posts inside an agent (Claude, VS Code, Cursor — the client does not matter). They want the agent to:

- see which social accounts the team has connected,
- draft a post and keep it as a draft for a human to approve,
- attach an image,
- schedule it to several networks at a chosen time,
- and later report how it performed.

Crucially, they want the agent to be *unable* to publish accidentally while they are still experimenting.

## Tools Used

- [Publora MCP Server](https://github.com/publora/mcp-server) — the vendor
  documents a hosted Streamable HTTP service with publishing, scheduling,
  media, and account tools. Its current README states that LinkedIn analytics
  is available through its REST API, **not** hosted MCP. Registry listings and
  tool names are not evidence of protocol conformance or authorization safety.

## Conceptual workflow

The sequence below describes an intended workflow, not a verified hosted
execution. Check the current tool schemas and permissions before relying on
any operation. For this lesson, don't connect an account or publish a post.

1. **Connect the server.** The vendor documents browser sign-in for supported
   OAuth clients and API keys for other environments. Headless execution does
   not inherently imply that OAuth is unsupported. Verify the client and
   server's actual capabilities; keep credentials out of committed configuration.
2. **List connections.** The agent calls `list_connections` and receives the connected accounts with their identifiers.
3. **Draft.** The agent calls `create_post` *without* a scheduled time. The post is stored as a draft — nothing is published.
4. **Attach media.** Public image URLs are passed in the same call; the server downloads and validates them.
5. **Schedule.** After a human approves, `update_post` sets the status to scheduled with an ISO 8601 time.
6. **Measure.** Discover the available statistics tools for your network.
   The vendor documents `post_stats` for supported Mastodon and Bluesky accounts;
   use its REST API documentation for LinkedIn analytics rather than assuming
   that the older `linkedin_post_stats` MCP tool still exists on the hosted service.

## Example Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Technical Implementation

The lessons below are design requirements to evaluate in a write-capable
integration, not claims that unexecuted vendor behavior has been verified.

### Open discovery, authenticated execution

An implementation may make tool schemas public while requiring authorization
for execution, or it may protect both. Do not assume that Publora permits
anonymous `tools/list`: the published source snapshot checks an API key before handling
MCP requests
([source](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

For a current-protocol implementation, use per-request metadata and
`server/discover`, not an `initialize` handshake. For OAuth-protected operations,
follow the current specification's `401` challenge, protected-resource metadata,
and authorization-server discovery requirements. Open discovery is a deployment
choice, not permission to invoke a tool.

### Registration: dynamic client registration, and what replaces it

The vendor documents browser OAuth sign-in, but the hosted metadata, PKCE,
refresh-token behavior, and registration mechanisms remain **UNVERIFIED** here.
Inspect actual protected-resource metadata and the associated authorization
server before selecting a registration flow.

Dynamic registration removed the manual step for legacy clients: without it,
each client needed a pre-issued `client_id` from the vendor.

Treat DCR as compatibility behavior rather than the design to copy. MCP
`2026-07-28` recommends Client ID Metadata Documents (CIMD), where the client
hosts metadata at an HTTPS URL used as the `client_id`. Pre-registration is also
supported; DCR is deprecated compatibility behavior. Authorization-server
discovery supports OAuth metadata and OpenID Connect discovery. Clients validate
the authorization-response issuer as specified, use PKCE, and request tokens
for the intended resource. None of those requirements establishes that this
particular hosted service already supports CIMD.

### Tool annotations are not decoration

For your implementation, give tools useful titles and applicable hints:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, and `openWorldHint`.

Clients may use these hints when presenting confirmation choices. They are
untrusted hints, not authorization or approval enforcement; a server must enforce
its own rules. Check each connector directory's current review requirements
rather than assuming a universal policy.

### Make identifiers un-inventable

Copy platform identifiers from `list_connections` rather than guessing them.
In your server, validate those identifiers and their ownership before changing
or publishing a post. Vendor-side rejection behavior remains **UNVERIFIED** here.

Models are fluent guessers. Any write-capable server should assume an identifier will eventually be hallucinated and make that path fail loudly and early, rather than act on a plausible-looking value.

### Fail before publishing, with an actionable message

Some networks require media. Validate platform-specific requirements before
scheduling and return an error that identifies the missing requirement.

An agent can recover from "Instagram requires media — attach an image or video" without another round trip. It cannot recover from a generic `400`.

### Make retries safe

Do not assume that `create_post` or `update_post` accepts or enforces an
idempotency key: their hosted behavior was not verified. Discover the current
schemas and read the provider's retry contract. If a timeout leaves a publication
outcome uncertain, inspect the existing post before retrying instead of creating
another one.

For a server you control, accept an idempotency key, bind it to the caller and
request, reject conflicting reuse, and replay the recorded outcome for identical
retries. Test duplicate and concurrent requests with an injected publishing
provider before relying on that guarantee.

### Provide a way to test that publishes nothing

Use a provider-documented sandbox or an injected publisher when testing write
paths. A made-up target string is not a safety boundary; don't assume that it
prevents publication.

For a server you control, isolate test credentials and destinations from
production, test approval and duplicate-request handling, and assert that the
publisher received no real-account request. Do not run mutation probes merely
to discover whether an undocumented no-op exists.

## Practice and check

Using the scenario above, write a three-step proposal: show the draft and
destination to a human, record approval, then schedule the approved content.
Now suppose the scheduling call times out. Don't send a second write blindly:
first inspect the existing post and the provider's retry contract. A prompt
alone doesn't enforce approval; a policy layer or separate credentials must
enforce it.

If a read-only discovery request fails, check the provider's authentication and
protocol documentation. Don't probe permissions by publishing to a real
account. Without a documented sandbox, keep this exercise on paper.

## Summary

- The publishing step moved from a browser to the same conversation where the content is written, and a draft-first habit keeps a human in the loop. Be precise about what that is: a draft is a convention, not a boundary. The same credential can schedule or publish, so anyone who needs a real approval gate has to enforce it outside the tool surface — separate credentials, or a policy layer in front of the server.
- Per-network differences — media requirements, threading, reply controls — are handled once in the server instead of in every agent that talks to it.
- The vendor documents multiple client integrations. Whether a particular
  integration supports current-protocol discovery or CIMD must be checked
  independently; neither was verified here.

## References

- [Publora MCP Server (source)](https://github.com/publora/mcp-server)
- [Publora API and MCP documentation](https://docs.publora.com)
- [MCP Registry entry: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP specification — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP specification — Tools and annotations](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## What's Next

- Previous optional case: [API Management](./apimsample.md)
- Back to: [Case studies overview](./README.md)
- After the cases: [Advanced topics](../05-AdvancedTopics/README.md)
