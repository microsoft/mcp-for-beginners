# GitHub workflow MCP server

Koyim authorization wey you need to approve by yourself for Git cloning and editor launch.
Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, MCP SDK **2.3.0**, optional debugpy **1.8.22**,
and optional Inspector **2.18.0**. Dis local teaching tools no be
service wey get authentication for production.

Dis na runnable companion wey go with [Lab 4](../../README.md). Server dey expose
two tools, but operator gats approve wetin dem go do with dem by themself.
Allowlist na set of repository URLs wey operator allow.

## Install and run am

For PowerShell, from dis directory:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Endpoint na `http://127.0.0.1:3001/mcp`. For stdio clients, use di same
interpreter wey dey work `src\__init__.py stdio`. Dem go list both tools immediately,
but dem no go allow any side effect until operator set permission.
Stop di HTTP server with Ctrl+C wen you don finish.

For uv, set `UV_PROJECT_ENVIRONMENT` to short special path like
`$env:TEMP\mcp10-github-uv`. For di committed transitive resolution, run
`uv sync --frozen --extra dev
--python 3.13.17`, den `uv run --frozen python src/__init__.py http`.
See di [module setup and platform notes](../../../README.md#install-and-test-the-complete-module).

## Approve one particular workflow

Stop di listener before you change im environment. For your own terminal,
choose one workspace wey don dey already, and no be di curriculum checkout.
Use HTTPS GitHub repository wey you get permission to read:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Create `C:\mcp-workshop` by yourself first; di server no go choose workspace
for you. For macOS/Linux, use absolute native VS Code executable path, no be
shell wrapper. Insiders dey use `MCP_VSCODE_INSIDERS_EXE` and di
`use_insiders: true` tool argument.

| Tool | Arguments | Successful structured result |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folder and URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folder and editor |

Use exact URL wey dey for allowlist and new relative target folder for cloning.
Editor launch need relative folder wey dey already, and optional `use_insiders`.
You fit separate plenty approved repository URLs with commas. E no accept wildcards,
credentials inside URLs, local Git URLs, or any random hosts.
E no go recursively clone submodules. Folder arguments gats resolve fully
inside di workspace. No give local users wey you no trust permission to write for dat
workspace: path checks no be sandbox against filesystem changes wey happen at di same time.

Test discovery and how e dey refuse first with di
[shared Inspector instructions](../../../inspector/README.md). Real clone
need operator approval and network access. Tool result wey confirm say editor don
launch no prove say im GUI don show or say di project dey safe to trust.
Check cloned code and use VS Code Workspace Trust before you enable extensions,
tasks, or project scripts.

## Debug and test am

Stop di listener and start am under debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

For VS Code, choose di environment and attach Python Debugger to port 5678.
Connect di MCP client separately; no automatic Toolkit launch profile dey.

To test di tools without external GitHub or desktop actions, use di
[module-root validation environment](../../../README.md#install-and-test-the-complete-module).
From di module directory:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Tests use temporary Git repository, editor process wey dem capture, and real MCP
tool dispatch. Dem no clone from GitHub, change di curriculum checkout,
or launch real editor.

## Deployment boundary

HTTP dey bind to loopback with exact Host/Origin allowlist. Set `PORT` to change am
and update all client URLs. No publish di listener wey no get authentication.
Prefer stdio for desktop apps. To use am for production, e need di
[authorization and isolation controls](../../../README.md#connect-and-deploy-safely)
wey di module overview describe.

## Troubleshooting

- If cloning no gree, check say di URL match one entry for
  `MCP_ALLOWED_REPOSITORIES`, and say `MCP_WORKSPACE` dey exist. Restart di
  server after you change environment variables.
- If di target dey already, choose another relative folder. After
  timeout, check any partial target before you try again.
- If editor launch no gree, confirm your approval, `MCP_ALLOW_EDITOR`,
  di native executable path, and di folder wey dey already. Say dem try launch
  no prove say editor window open.
- If port 3001 dey busy, stop di other listener or set `PORT` and update di
  client URL.

Go back to [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->