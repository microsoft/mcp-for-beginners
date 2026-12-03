# Running this sample

This sample targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) with the official Rust SDK `rmcp` 3.12.1.

Use Rust 1.100.1 (edition 2024); see [rustup](https://rustup.rs/). Inspector commands also require [Node.js](https://nodejs.org/).

## -1- Install the dependencies and build the project

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

The server uses the stdio transport, so it prints nothing and waits for a client on stdin. Press `Ctrl+C` to stop it.

## -3- Test the sample

Run the arithmetic, official SDK client, and raw protocol tests:

```bash
cargo test --locked
```

The client uses `server/discover`, then sends version and capabilities in each
request's `_meta`. No initialization handshake is needed. The tests also check
`resultType`, list cache hints, and rejection of an unsupported protocol version.

The inspector starts its own copy of the server, so you don't need to keep the one from step 2 running.

To list the tools run:

```bash
npx @modelcontextprotocol/inspector --cli cargo run --method tools/list
```

You should see the `add` tool with its `a` and `b` number parameters.

To invoke the tool run:

```bash
npx @modelcontextprotocol/inspector --cli cargo run --method tools/call --tool-name add --tool-arg a=1 --tool-arg b=2
```

You should see the following output:

```text
{
  "resultType": "complete",
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ],
  "isError": false
}
```

To use the visual interface instead, run `npx @modelcontextprotocol/inspector cargo run`, connect, then list tools and run `add`.

## What you learned

Expose a typed calculator tool over stdio and discover it with a self-contained MCP request.
