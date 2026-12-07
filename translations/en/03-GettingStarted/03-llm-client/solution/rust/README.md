# Running this sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This sample uses the official Rust SDK `rmcp` 3.12.1.

Run a client that connects a model to a local calculator server.

## What you'll learn

Let a model select a tool and return the tool result for a final answer.

## Prerequisites

Use Rust 1.100.1 (edition 2024); see the [official install guide](https://www.rust-lang.org/tools/install).
Use a full repository clone containing the sibling Rust server and a Microsoft
Foundry model deployment. Run commands from this directory. Provider requests
may incur charges.
The fixed arithmetic prompt and tool definitions are sent to the provider, as
is the tool result when the model selects a tool. Use non-sensitive examples
if you change the prompt.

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
add two numbers. If the model selects `add`, the client displays the proposed
name and arguments for approval. Enter `y` to run
it; any other answer, or running without an interactive terminal, denies the
call. Approval doesn't establish that a tool is safe. If approved, the client
sends the result back to the model and prints the final answer. Wording and model
behavior can vary. Output can resemble:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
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
It checks that a model-selected tool is denied when input isn't interactive.
The approval helper is also tested with approved, rejected and empty answers.
It doesn't call Azure or require a key. A live Foundry
run requires your own deployment and credentials.

## What you learned

Convert MCP tool schemas into model function definitions and return tool results to the model.

## Troubleshooting

If the server can't start, check that the full clone includes the sibling Rust
server. For provider errors, check the endpoint, deployment, and key in the
same terminal without sharing the key.

## Check your understanding

Does `cargo test` contact the cloud model? No. It uses a local model mock.

## Summary

The client runs the model-selected tool and returns the result to the model.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->