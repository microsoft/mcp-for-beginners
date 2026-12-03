# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This sample uses the official Rust SDK `rmcp` 3.12.1.

Use Rust 1.100.1 (edition 2024); see the [official install guide](https://www.rust-lang.org/tools/install).

The client calls a deployed Microsoft Foundry model through the Azure OpenAI
v1 endpoint.

> [!NOTE]
> The value passed as `model` is your Foundry deployment name, not necessarily
> the underlying model name.

## -0- Configure Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Build the sample

```bash
cargo build --locked
```

## -2- Run the sample

```bash
cargo run --locked
```

The client starts the calculator MCP server from `01-first-server/solution/rust`
itself (with `cargo run`), fetches its tool list, and asks the deployed model to
add two numbers. The model calls the `add` tool, the client sends the tool
result back to the model, and prints the model's final answer. You should see
output similar to:

```text
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

The MCP connection uses `server/discover` without an initialization handshake.
The SDK attaches version and client capabilities to every request.

## -3- Test without cloud credentials

```bash
cargo test --locked
```

The test uses a local mock of the model endpoint and the real Rust MCP server.
It checks the model's tool call, the calculator result sent back to the model,
and the final answer. It doesn't call Azure or require a key. A live Foundry
run requires your own deployment and credentials.

## What you learned

Convert MCP tool schemas into model function definitions and return tool results to the model.

## Check your understanding

Does `cargo test` contact the cloud model? No. It uses a local model mock.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).
