# Go and Ruby reference notes

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis na reference notes, no be course track. Di course no get Go or Ruby
solution, so no wetin we fit run against di shared transcript. Each
note answer one question wey migration team fit ask, plus link to di
release wey answer am.

> [!NOTE]
> **NO VERIFY:** Dem no install or run Go or Ruby for dis lab. Every
> statement wey dey below na quote or paraphrase from di tagged source and release
> notes wey e link to.

## Go 1.9.0: stateful HTTP dey quietly negotiate go down

Go SDK 1.9.0 na release wey fix bugs and strengthen security. E
[release notes](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
talk say e "no add any new protocol revision: `2026-07-28` na still di newest version
wey di SDK dey negotiate". Support for 2026-07-28 show for
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
and dat release name di setting wey you suppose check:

> Di streamable HTTP transport dey accept requests for protocol version
> `2026-07-28` only when `StreamableHTTPOptions.Stateless = true`. If you wan
> make di new protocol dey available over HTTP, set `Stateless = true`; if you wan
> keep stateful sessions, your clients go negotiate down to `2025-11-25`.

Di field na `Stateless bool` for `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 for v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
E comment connect am to sessionless MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). For
stateless mode, di handler dey accept only `POST`, and `GET` and `DELETE` go get
`405 Method Not Allowed` (L157, L414-423).

**Why e matter for dis lab.** Stateful Go server no go fail modern
client. E go answer, and di client go land for 2025-11-25. Python SDK 2.3.0 even
get comment for dis case: server wey answer `server/discover` but
no dey advertise any modern version ("go-sdk's stateful streamable default dey do
dis") go get di `initialize` fallback (`mcp/client/_probe.py` L104-111). Na dat
quiet downgrade wey dis lab `require_modern()` guard dey catch. If you
dey migrate Go HTTP server, set `Stateless = true` and check trace, no be only
di build.

## Ruby 1.13.0: subscription bus for more than one process

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
add subscription bus wey dem fit plug in
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Di
problem wey e dey solve na scaling matter: one `subscriptions/listen` stream dey live inside
di process wey accept am, so change wey another worker or
replica publish no reach am. Di PR call dis "di one remaining piece of
cross-process state for di modern lifecycle".

- Pass bus give Streamable HTTP transport with di `subscription_bus:`
  keyword
  ([`streamable_http_transport.rb` L262 for v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  E gatz respond to `publish` and `subscribe`, or di transport go raise
  `ArgumentError` (L380-382).
- Di default `MCP::Server::SubscriptionBus` dey inside one process
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Di [subscriptions guide](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  show example of Redis-backed bus. SDK no ship with any broker adapter.

**Compare am with Python.** Di
[subscriptions lesson](../../19-subscriptions/README.md) dey use Python's
`InMemorySubscriptionBus` and note say replicas wey dey behind load balancer need
one `SubscriptionBus` wey shared publish-subscribe service dey back. Di Ruby PR
talk say e port di same seam wey Python's `SubscriptionBus` and TypeScript's get
`ServerEventBus`. Di design question na the same for all three: which
process dey hold di stream, and how change wey happen elsewhere go reach am?

## Tiers no be promise say feature go dey

For di [SDK list](https://modelcontextprotocol.io/docs/sdk), Go and Ruby dey
both Tier 1. Di [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers)
talk say protocol extensions like Tasks "no be requirement for any tier". Check
each release notes to see whether e get di feature wey you need.

Go back to di [lesson overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->