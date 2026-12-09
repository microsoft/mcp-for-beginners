# Run this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.1.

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
requests may incur charges. The fixed arithmetic prompt and tool definitions
are sent to the model provider; use non-sensitive examples if you change them.
Tool-call arguments are printed, so review output before sharing it.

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

With a model that selects the `add` tool, review its name and arguments and
enter `y` to approve. A denial or non-interactive input fails closed. Output
can resemble the following; the model's choice and response can vary.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

The client lists the server tools, supplies their definitions to the model,
and prints the result when the model selects a tool. This sample doesn't send
the tool result back to the model for another response.

## Test without cloud credentials

From a full repository clone, follow [the .NET test instructions](../../../tests/dotnet/README.md). The suite starts a local mock model endpoint, checks the generated tool definition, and verifies that a non-interactive tool call is rejected. It makes no cloud calls and needs no credentials.

Live Microsoft Foundry execution requires credentials and an active deployment.
The mock doesn't validate cloud authorization or model availability.

## Troubleshooting

If the client can't start its server, check that `dotnet build` completed in
the server directory. For provider errors, check the endpoint, deployment name,
and API key in the same terminal; don't share the key.

## Check your understanding

Does the offline mock verify access to your cloud deployment? No. It tests the
client and MCP server without making a cloud request.

## Summary

The client supplies MCP tool definitions to the model and calls the server.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->