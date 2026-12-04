# Subscriptions and change events

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn to hear about changes instead of polling for them. A client opens a
`subscriptions/listen` stream, says which changes it cares about, and refetches
data only when the server reports a change. You also learn what to do when the
stream ends, because events you miss are never replayed.

Think of a subscription like a delivery notification. You don't keep checking
your doorstep. You wait for the message, then go and get the parcel. If your
phone was off, you check the doorstep once when it's back on.

## Learning objectives

- Open a `subscriptions/listen` stream with a notification filter.
- Check the acknowledged filter and the subscription ID.
- Refetch a resource when a `ResourceUpdated` event arrives, and understand why
  the SDK evicts the cached copy first.
- Tell a graceful close from a dropped stream.
- Listen again and refetch after any stream ends.

## Prerequisites

Complete [the client lesson](../02-client/README.md) and
[stateless requests](../17-stateless-core/README.md). The
[caching lab](../../04-PracticalImplementation/caching/README.md) explains
`ttlMs` and `cache_mode`, which this lesson uses.

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |

No cloud resources or model credentials are required. The lab uses the stdio
transport only. TypeScript and C# versions aren't implemented here; their
absence isn't evidence of an SDK limitation.

## How a subscription works

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

The client chooses the events it wants with these filter fields. All are
optional; leaving one out means you don't receive that event.

| Filter field | Event the client receives |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` for the listed URIs |

The [subscriptions specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
sets these rules:

- The server **must not** send a notification type the client didn't request.
- The server **must** send `notifications/subscriptions/acknowledged` first.
  Its filter is the subset the server agreed to honor. The client **should**
  compare it with what it asked for.
- Every message on the stream carries
  `io.modelcontextprotocol/subscriptionId` in `_meta`. Its value is the
  JSON-RPC ID of the `subscriptions/listen` request. On stdio, clients
  **must** use it to match notifications to their subscription.
- A client **may** hold several subscriptions at once.
- A server that ends a subscription itself **should** answer the original
  `subscriptions/listen` request with a `complete` result. That's a graceful
  close.
- On stdio, after a reconnect, the client **must** send
  `subscriptions/listen` again. The server keeps no subscription state.

## Run the lab

Follow the [Python solution README](solution/python/README.md). The client
starts the server as a subprocess, then:

1. Reads the empty board.
2. Listens for updates to `board://tasks`.
3. Adds a task, waits for the event, and reads the board again.
4. Calls `drain_subscriptions`, which makes the server gracefully close every
   open stream, as it might during a deployment.
5. Adds a second task while nobody is listening.
6. Listens again, then reads the board twice: once from its cache and once
   with `cache_mode="refresh"`.

Expected output, with whitespace condensed:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 1,
  "refetched_board": {"revision": 2, "tasks": ["Draft the lesson", "Review the lesson"]}
}
```

| Output | What it shows |
| --- | --- |
| `honored` | The server agreed to the whole filter. Compare it with your request. |
| `board_after_event` | The board's `ttlMs` is 60 seconds, yet the read returned fresh data. The SDK evicted the cached board before it handed you the event. |
| `first_stream_end` | The loop ended without an error, so the server closed the stream on purpose. |
| `cached_board_revision` | The second task was added while nobody listened. No event arrived, so the cache still holds revision 1. |
| `refetched_board` | Refetching after you listen again returns the change you missed. |

## Handle every way a stream ends

Events are never replayed, so every ending leads to the same recovery: listen
again, then refetch anything you depend on, bypassing a cached copy. The
difference is only in how you learn the stream ended.

| How it ends | What the Python SDK does | What you do |
| --- | --- | --- |
| Graceful close: the server sends a `complete` result | The `async for` loop ends normally | Listen again when you're ready, then refetch |
| Dropped stream: the connection fails with no result | The loop raises `SubscriptionLost` | Reconnect if needed, listen again, then refetch |
| Your code leaves the `async with` block | The SDK cancels the `subscriptions/listen` request | Nothing, unless you still need events |
| More than 1,024 unread events | The SDK ends the stream as lost and raises `SubscriptionLost` | Read events promptly; listen again and refetch |

Don't repeatedly call `listen()` on a disconnected client. The
[dropped-connection test](solution/python/test_subscriptions.py) demonstrates
the recovery sequence:

1. Observe `SubscriptionLost` when the server's transport output closes without
   a final `subscriptions/listen` result.
2. Leave the old subscription and client contexts so their tasks are cleaned up.
3. Open a **new transport and client**. A shared response cache can still contain
   a fresh-looking but outdated board; reconnecting doesn't make it current.
4. Send `subscriptions/listen` again and check the new acknowledgment and filter.
5. Read the board with `cache_mode="refresh"` to reconcile missed changes.
6. Handle subsequent events normally. The SDK evicts the matching entry before
   handing you each event, so those reads don't need `refresh`.

The test holds the board in memory while replacing the connection. It closes
an SDK memory-stream transport to produce EOF, rather than injecting
`SubscriptionLost` or calling the graceful-drain tool on the first stream.
It then makes a change while disconnected, proves that no missed event is
replayed, and receives a new update after recovery. This is a deterministic
transport-loss test, not a TCP-failure or subprocess-restart test.

A production recovery loop should report the disconnection, apply bounded
backoff with jitter, and honor cancellation. Don't silently retry authentication
or authorization failures. Revalidate the authorization context before reusing
a shared cache; [cache partitioning](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
still applies after a reconnect.

> [!TIP]
> Refetch *after* the new stream is acknowledged, not before. A change made
> between your refetch and the acknowledgment would otherwise be missed.

## Understand the server

[`server.py`](solution/python/server.py) uses the low-level `Server` so it can
keep a reference to its listen handler:

- `InMemorySubscriptionBus` carries events inside one process. `add_task`
  publishes `ResourceUpdated(uri="board://tasks")` on it after changing the
  board.
- `ListenHandler(bus)` serves `subscriptions/listen`. It sends the
  acknowledgment, filters events per stream, and tags each frame with the
  subscription ID. `drain_subscriptions` calls its `close()` method, which
  starts a graceful close of every stream and doesn't wait for them to finish.
- The board result has `ttlMs: 60000`. Delivered update events evict the client's
  copy before expiry, but missed events cannot do so. Refresh after re-listening.

`MCPServer` creates a bus and handler for you. Publish from a tool with
`await ctx.notify_resource_updated(uri)` or
`await ctx.notify_tools_changed()`. Pass `subscriptions=False` to turn
`subscriptions/listen` off.

The board and bus are in memory: restarting the example subprocess loses its
tasks. Use persistent application storage if you need to recover state after a
server restart; reconnecting alone doesn't make data durable.

An in-memory bus only reaches clients connected to the same process. If you
run several replicas behind a load balancer, pass `MCPServer` or
`ListenHandler` a `SubscriptionBus` backed by a shared publish-subscribe
service so every replica sees every event.

## Verify the behavior

From [`solution/python`](solution/python/README.md), run the eight tests in
`test_subscriptions.py`. They use real SDK clients and verify that:

- The acknowledgment carries a subscription ID and the requested filter.
- An update event evicts the cached board, so the next read reaches the server.
- Without a subscription, the cached board stays stale until its TTL expires
  or you refresh.
- An event reaches only streams whose filter matches it.
- A graceful close ends the loop without an error; a second listen gets a new
  ID, and refetching returns the missed change.
- A transport EOF raises `SubscriptionLost`. A new client and transport
  re-listen with a fresh ID, refresh the still-cached board, receive no replay
  of missed events, and receive subsequent updates normally.
- `add_task` rejects a blank title.
- The documented client prints the output shown earlier.

## What this replaces

`subscriptions/listen` replaces `resources/subscribe`,
`resources/unsubscribe`, and the standalone HTTP GET event stream. On HTTP,
each listen request gets its own response stream, and the client cancels by
closing it. On a connection that negotiated an earlier protocol version, the
Python SDK raises `ListenNotSupportedError` and points you to the older
`subscribe_resource()` API. See the
[2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
and [what changed in 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, and
  `src/mcp/server/mcpserver/context.py`.
- The transport-loss fixture uses
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Return to the [module learning path](../README.md#your-learning-path).
