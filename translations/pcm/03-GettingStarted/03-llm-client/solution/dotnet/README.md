# Run dis sample

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wey dey use di official C# SDK 2.4.1.

Run one .NET client wey dey connect model to local calculator server.

## Wetin you go learn

Turn MCP tools into model tool definitions and run di tool wey dem select.

## Wetin you need before you start

> [!NOTE]
> Deploy one active model like `gpt-5.1` for Microsoft Foundry and configure
> im endpoint, API key, and deployment name.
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

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Use full repository clone and run commands from dis directory. Provider
requests fit cost money. Di fixed arithmetic prompt and tool definitions
go to di model provider; use examples wey no sensitive if you change dem.
Dem dey print tool-call arguments, so check di output before you share am.

Di MCP client dey pin protocol version `2026-07-28` so discovery and metadata for each request no go silently fall back to old handshake. Di OpenAI client dey call di model directly; dis sample no dey use sampling wey server start for MCP.

## Build di server

Di client dey start di compiled .NET server from `02-client/solution/server`, so build am first:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Install di libraries

```sh
dotnet restore
```

Dis go install di OpenAI .NET client and Model Context Protocol SDK.

## Run

```sh
dotnet run
```

Wit model wey select di `add` tool, check im name and arguments, then
enter `y` to approve am. If person deny am or input no dey interactive, e go fail safely. Output
fit look like dis; wetin di model choose and im response fit different.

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

Di client dey list di server tools, give their definitions to di model,
and print di result when di model select one tool. Dis sample no dey send
di tool result back to di model make e give another response.

## Test am without cloud credentials

From full repository clone, follow [di .NET test instructions](../../../tests/dotnet/README.md). Di test suite dey start local mock model endpoint, check di tool definition wey e generate, and confirm say dem dey reject tool call wey no interactive. E no dey make any cloud calls and e no need credentials.

To run am live wit Microsoft Foundry, you need credentials and one active deployment.
Di mock no dey check cloud authorization or whether di model dey available.

## How to fix common problems

If di client no fit start im server, check say `dotnet build` don finish for
di server directory. For provider errors, check di endpoint, deployment name,
and API key for di same terminal; no share di key.

## Check wetin you don understand

Di offline mock dey confirm say you fit access your cloud deployment? No. E dey test di
client and MCP server without making any cloud request.

## Summary

Di client dey give di model MCP tool definitions and call di server.

## Wetin to do next

Continue wit [wey dey use server for VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->