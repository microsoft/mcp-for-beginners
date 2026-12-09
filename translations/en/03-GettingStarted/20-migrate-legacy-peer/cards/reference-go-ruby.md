# Go and Ruby reference notes

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

These are reference notes, not a track. The course has no Go or Ruby
solution, so there's nothing here to run against the shared transcript. Each
note answers one question a migration team tends to ask, with a link to the
release that answers it.

> [!NOTE]
> **UNVERIFIED:** Neither Go nor Ruby was installed or run for this lab. Every
> statement below is quoted or paraphrased from the tagged source and release
> notes it links to.

## Go 1.9.0: stateful HTTP quietly negotiates down

Go SDK 1.9.0 is a fixes-and-hardening release. Its
[release notes](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
say it "adds no new protocol revision: `2026-07-28` remains the newest version
the SDK negotiates". Support for 2026-07-28 arrived in
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
and that release names the setting to check:

> The streamable HTTP transport accepts requests at protocol version
> `2026-07-28` only when `StreamableHTTPOptions.Stateless = true`. If you want
> to expose the new protocol over HTTP, set `Stateless = true`; if you want to
> keep stateful sessions, your clients will negotiate down to `2025-11-25`.

The field is `Stateless bool` on `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 at v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Its comment ties it to sessionless MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). In
stateless mode, the handler accepts only `POST`, and `GET` and `DELETE` get
`405 Method Not Allowed` (L157, L414-423).

**Why it matters for this lab.** A stateful Go server doesn't fail a modern
client. It answers, and the client lands on 2025-11-25. Python SDK 2.3.0 even
has a comment for this case: a server that answers `server/discover` but
advertises no modern version ("go-sdk's stateful streamable default does
this") gets the `initialize` fallback (`mcp/client/_probe.py` L104-111). That's
the silent downgrade this lab's `require_modern()` guard catches. If you
migrate a Go HTTP server, set `Stateless = true` and check a trace, not just
the build.

## Ruby 1.13.0: a subscription bus for more than one process

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
adds a pluggable subscription bus
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). The
problem it solves is a scaling one: a `subscriptions/listen` stream lives in
the process that accepted it, so a change published by another worker or
replica never reached it. The PR calls this "the one remaining piece of
cross-process state on the modern lifecycle".

- Pass a bus to the Streamable HTTP transport with the `subscription_bus:`
  keyword
  ([`streamable_http_transport.rb` L262 at v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  It must respond to `publish` and `subscribe`, or the transport raises
  `ArgumentError` (L380-382).
- The default `MCP::Server::SubscriptionBus` is in-process
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- The [subscriptions guide](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  sketches a Redis-backed bus. No broker adapter ships with the SDK.

**Compare it with Python.** The
[subscriptions lesson](../../19-subscriptions/README.md) uses Python's
`InMemorySubscriptionBus` and notes that replicas behind a load balancer need
a `SubscriptionBus` backed by a shared publish-subscribe service. The Ruby PR
says it ports the same seam as Python's `SubscriptionBus` and TypeScript's
`ServerEventBus`. The design question is the same in all three: which
process holds the stream, and how does a change made elsewhere reach it?

## Tiers aren't feature promises

On the [SDK list](https://modelcontextprotocol.io/docs/sdk), Go and Ruby are
both Tier 1. The [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers)
says protocol extensions such as Tasks "are not required for any tier". Check
each release's notes for the feature you need.

Return to the [lesson overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->