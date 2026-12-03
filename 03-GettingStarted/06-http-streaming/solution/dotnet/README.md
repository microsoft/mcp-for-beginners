# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.0.

Run a local calculator server over Streamable HTTP.

## What you'll learn

Discover and call an HTTP server's addition tool.

## Prerequisites

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) and [Node.js 26.14.0 LTS](https://nodejs.org/) (for Inspector 2.17.0).
Run the commands below from this directory.

The SDK serves stateless requests with `server/discover`, per-request version and capability metadata, and `resultType` fields. Current HTTP clients send `Mcp-Method` and, for tool calls, `Mcp-Name`; there's no initialization handshake or protocol session.

## -1- Install the dependencies

```bash
dotnet restore
```

## -2- Run the sample

```bash
dotnet run
```

The server binds to `127.0.0.1:3001` by default and serves MCP over Streamable HTTP at `/mcp`. The default Host allowlist permits only loopback names and addresses. Requests without an `Origin` header are accepted; a supplied `Origin` must exactly match the request's scheme and authority. This local demo has no authentication. Add authorization and configure `AllowedHosts` for your deployment hostname before exposing it remotely.

## -3- Test the sample

Start a separate terminal before you run the below (ensure the server is still running).

With the server running in one terminal, open another terminal and run the following command:

```bash
npx @modelcontextprotocol/inspector@2.17.0 http://127.0.0.1:3001/mcp
```

This should start a web server with a visual interface allowing you to test the sample.

> Select **Streamable HTTP** as the transport type and set the URL to `http://127.0.0.1:3001/mcp`.

Once the server is connected: 

- try listing tools and run `add_numbers`, with args 2 and 4, you should see 6 in the result.

> [!NOTE]
> The C# method is called `AddNumbers`; the MCP C# SDK publishes it in snake_case as `add_numbers`.

### Testing in CLI mode

You can launch it directly in CLI mode by running the following command:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

This will list all the tools available in the server. You should see the following output:

The excerpts below show the tool data. Full responses also contain `resultType`, and list responses include `ttlMs` and `cacheScope`.

```text
{
  "tools": [
    {
      "name": "add_numbers",
      "description": "Add two numbers together.",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "description": "The first number",
            "type": "integer"
          },
          "b": {
            "description": "The second number",
            "type": "integer"
          }
        },
        "required": [
          "a",
          "b"
        ]
      }
    }
  ]
}
```

To invoke a tool type:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

You should see the following output:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

> [!TIP]
> Read more about the [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automated protocol test

From a full repository clone, follow [the .NET test instructions](../../../tests/dotnet/README.md). The suite checks discovery, listing, `add_numbers`, unsupported-version errors, HTTP metadata headers, absence of protocol sessions, and rejection of untrusted origins, unlisted hosts, and standalone GET streams.

If your npm registry doesn't contain the pinned Inspector release, the linked
test instructions explain how to build it from source. Keep
`--protocol-era modern` to avoid the CLI's legacy default.

## Troubleshooting

If Inspector can't connect, check that the server is running on port 3001 and
that you selected Streamable HTTP with the endpoint shown above.

## Check your understanding

Does this loopback demo authenticate callers? No. Add appropriate authorization
and deployment controls before making it available remotely.

## Summary

The local server handles calculator tool calls over Streamable HTTP.

## What's next

Continue with [MCP Inspector](../../../13-mcp-inspector/README.md).
