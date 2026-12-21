# Run dis sample

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis sample dey use di official Rust SDK `rmcp` 3.12.1.

Run client wey go connect model to local calculator server.

## Wetin you go learn

Make model choose tool, then return di tool result for final answer.

## Wetin you need before you start

Use Rust 1.100.1 (edition 2024); see di [official install guide](https://www.rust-lang.org/tools/install).
Use full repository clone wey get di Rust server wey dey beside am and one Microsoft
Foundry model deployment. Run commands from dis directory. Requests wey go provider
fit cost money.
Dem dey send di fixed arithmetic prompt and tool definitions go provider, just as dem dey send
di tool result when di model choose tool. Use examples wey no get sensitive information
if you change di prompt.

Di client dey call deployed Microsoft Foundry model through di Azure OpenAI
v1 endpoint.

> [!NOTE]
> Di value wey you pass as `model` na your Foundry deployment name, e no need be
> di model name wey dey underneath.

## -0- Set up Microsoft Foundry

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

## -1- Build di sample

```bash
cargo build --locked
```

## -2- Run di sample

```bash
cargo run --locked
```

Di client dey start di calculator MCP server from `01-first-server/solution/rust`
imself (wit `cargo run`), collect im tool list, then ask di deployed model to
add two numbers. If di model choose `add`, di client go show di
name and arguments wey e propose make you approve. Enter `y` to run
am; any other answer, or if you run am without interactive terminal, e go deny di
call. Approval no mean say tool safe. If you approve am, di client go
send di result back to di model and print di final answer. Di wording and model
behavior fit change. Output fit look like dis:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Di MCP connection dey use `server/discover` without initialization handshake.
Di SDK dey attach version and client capabilities to every request.

## -3- Test am without cloud credentials

```bash
cargo test --locked
```

Di test dey use local mock of di model endpoint and di real Rust MCP server.
E dey check say tool wey di model choose go get denied if input no dey interactive.
Dem dey test di approval helper too with approved, rejected, and empty answers.
E no dey call Azure or need key. For live Foundry
run, you need your own deployment and credentials.

## Wetin you don learn

Turn MCP tool schemas into model function definitions, then return tool results to di model.

## How to solve problems

If di server no fit start, check say di full clone include di Rust
server wey dey beside am. For provider errors, check di endpoint, deployment, and key for di
same terminal, but no share di key.

## Check wetin you don understand

E `cargo test` dey contact di cloud model? No. E dey use local model mock.

## Summary

Di client dey run di tool wey di model choose and return di result to di model.

## Wetin to do next

Continue with [using server for VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->