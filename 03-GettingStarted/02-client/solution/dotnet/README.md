# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.0.

Run a client that starts a local .NET calculator server.

## What you'll learn

Discover the server and call its addition tool over stdio.

## Prerequisites

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Use a full repository clone and run commands from this directory.

The client pins `McpClientOptions.ProtocolVersion` to `2026-07-28`, which prevents fallback to a legacy handshake. The SDK discovers the server and sends version and capability metadata with each request.

## -1- Build the server

The client starts the compiled server from the sibling [server](../server/) project, so build it first:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Install the dependencies

```bash
dotnet restore
```

## -3- Run the sample

```bash
dotnet run
```

You should see output similar to the following (the server's log messages on stderr are printed as well):

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Result: Sum 4
```

## Automated test

From a full repository clone, follow [the .NET test instructions](../../../tests/dotnet/README.md). The suite runs this client and checks `Result: Sum 4` in addition to the server's protocol responses.

## Troubleshooting

If the client can't start the server, build the sibling `server` project as
shown above and check the SDK version. Then run the client from this directory.

## Check your understanding

Why build the server first? This client starts the compiled server assembly.

## Summary

The client launches the server, discovers its tool, and calls it.

## What's next

Continue with the [LLM client lesson](../../../03-llm-client/README.md).
