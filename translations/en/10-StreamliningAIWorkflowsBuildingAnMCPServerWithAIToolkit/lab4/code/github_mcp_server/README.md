# GitHub workflow MCP server

Learn explicit authorization for Git cloning and editor launches.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, MCP SDK **2.3.0**, optional debugpy **1.8.22**,
and optional Inspector **2.17.0**. These local teaching tools aren't an
authenticated production service.

This is the runnable companion to [Lab 4](../../README.md). The server exposes
two tools, but the operator must explicitly authorize their side effects.
An allowlist is the set of repository URLs the operator permits.

## Install and run

From this directory in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

The endpoint is `http://127.0.0.1:3001/mcp`. For stdio clients, use the same
interpreter with `src\__init__.py stdio`. Both tools are listed immediately,
but side effects are refused until the operator configures permissions.
Stop the HTTP server with Ctrl+C when finished.

For uv, set `UV_PROJECT_ENVIRONMENT` to a short dedicated path such as
`$env:TEMP\mcp10-github-uv`. For the committed transitive resolution, run
`uv sync --frozen --extra dev
--python 3.13.17`, then `uv run --frozen python src/__init__.py http`.
See the [module's setup and platform notes](../../../README.md#install-and-test-the-complete-module).

## Authorize a specific workflow

Stop the listener before changing its environment. In your own terminal,
select a dedicated existing workspace that isn't the curriculum checkout.
Use an HTTPS GitHub repository you are authorized to read:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Create `C:\mcp-workshop` yourself first; the server won't choose a workspace
for you. On macOS/Linux use an absolute native VS Code executable path, not
a shell wrapper. Insiders uses `MCP_VSCODE_INSIDERS_EXE` and the
`use_insiders: true` tool argument.

| Tool | Arguments | Successful structured result |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folder and URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folder and editor |

Use an exact allowlisted URL and a new relative target folder for cloning.
Editor launch takes an existing relative folder and optional `use_insiders`.
Multiple approved repository URLs can be comma-separated. No wildcards,
credentials in URLs, local Git URLs, or arbitrary hosts are accepted.
Submodules aren't recursively cloned. Folder arguments must resolve strictly
inside the workspace. Don't grant untrusted local users write access to that
workspace: path checks aren't a sandbox against concurrent filesystem changes.

Test discovery and refusal behavior first with the
[shared Inspector instructions](../../../inspector/README.md). A real clone
requires operator approval and network access. A tool result confirming editor
launch doesn't prove that its GUI rendered or that the project is trustworthy.
Review cloned code and use VS Code Workspace Trust before enabling extensions,
tasks, or project scripts.

## Debug and test

Stop the listener and start it under debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

In VS Code, select the environment and attach Python Debugger to port 5678.
Connect the MCP client separately; no automatic Toolkit launch profile exists.

To exercise the tools without external GitHub or desktop actions, use the
[module-root validation environment](../../../README.md#install-and-test-the-complete-module).
From the module directory:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Tests use a temporary Git repository, a captured editor process, and real MCP
tool dispatch. They don't clone from GitHub, modify the curriculum checkout,
or launch an actual editor.

## Deployment boundary

HTTP binds to loopback with an exact Host/Origin allowlist. Set `PORT` to change
it and update all client URLs. Don't publish the unauthenticated listener.
Prefer stdio for desktop applications. Production use requires the
[authorization and isolation controls](../../../README.md#connect-and-deploy-safely)
described in the module overview.

## Troubleshooting

- If cloning is refused, check that the URL exactly matches an entry in
  `MCP_ALLOWED_REPOSITORIES`, and that `MCP_WORKSPACE` exists. Restart the
  server after changing environment variables.
- If the target already exists, choose another relative folder. After a
  timeout, inspect any partial target before retrying.
- If editor launch is refused, confirm your approval, `MCP_ALLOW_EDITOR`,
  the native executable path, and the existing folder. An attempted launch
  isn't proof that an editor window opened.
- If port 3001 is busy, stop the other listener or set `PORT` and update the
  client URL.

Return to [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->