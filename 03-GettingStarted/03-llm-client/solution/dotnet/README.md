# Run this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.0.

Run a .NET client that connects a model to a local calculator server.

## What you'll learn

Convert MCP tools into model tool definitions and execute a selected tool.

## Prerequisites

> [!NOTE]
> Deploy an active model such as `gpt-5.1` in Microsoft Foundry and configure
> its endpoint, API key, and deployment name.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Use a full repository clone and run commands from this directory. Provider
requests may incur charges.

The MCP client pins protocol version `2026-07-28` so discovery and per-request metadata don't silently fall back to a legacy handshake. The OpenAI client calls the model directly; this sample doesn't use server-initiated MCP sampling.

## Build the server

The client starts the compiled .NET server from `02-client/solution/server`, so build it first:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Install libraries

```sh
dotnet restore
```

This installs the OpenAI .NET client and the Model Context Protocol SDK.

## Run

```sh
dotnet run
```

You should see an output similar to:

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Tool call 0: add with arguments {"a":2,"b":4}
Sum 6
```

A lot of the output is just debugging but what's important is that you are listing tools from the MCP Server, turn those into LLM tools and you end up with an MCP client response "Sum 6".

## Test without cloud credentials

From a full repository clone, follow [the .NET test instructions](../../../tests/dotnet/README.md). The suite starts a local mock model endpoint, runs this client, checks the generated tool definition, and verifies the MCP response `Sum 6`. It makes no cloud calls and needs no credentials.

Live Microsoft Foundry execution requires credentials and an active deployment.
The mock doesn't validate cloud authorization or model availability.

## Check your understanding

Does the offline mock verify access to your cloud deployment? No. It tests the
client and MCP server without making a cloud request.

## Summary

The client supplies MCP tool definitions to the model and calls the server.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).
