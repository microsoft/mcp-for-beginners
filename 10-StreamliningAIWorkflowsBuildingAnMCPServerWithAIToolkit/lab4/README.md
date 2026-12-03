# Lab 4: Automate a GitHub and VS Code workflow

Build MCP tools that clone an explicitly authorized GitHub repository and open
the resulting folder in VS Code with MCP SDK **2.3.0**. Allow about 30 minutes.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Learning objectives

- Separate model intent from the operator's authorization.
- Constrain filesystem and process access before adding tools to an agent.
- Return typed results and explicit execution errors.
- Test side-effecting tools through real MCP routes with isolated fixtures.
- Distinguish local teaching code from an authenticated production service.

## Prerequisites

Complete [Labs 1-3](../README.md#learning-path). Install CPython **3.13.17**
and Git. Actual editor launch additionally requires VS Code or VS Code
Insiders and explicit operator approval. Debugging uses optional debugpy
**1.8.22** and [Inspector **2.17.0**](../inspector/README.md).
No model subscription is required for the tests.

## Design the tools

Read [src/server.py](code/github_mcp_server/src/server.py). It provides
`git_clone_repo` and `open_in_vscode`; the copied weather tool has been removed.
The tools return Pydantic models so clients receive machine-readable output.

The operator configures a dedicated existing `MCP_WORKSPACE`.
Every requested folder must resolve strictly inside it. Cloning additionally
requires an exact HTTPS GitHub URL in `MCP_ALLOWED_REPOSITORIES`.
Existing targets are rejected. The Git process doesn't recurse into submodules
and has a bounded timeout. No shell is used.

Opening a project is a separate side effect. Require `MCP_ALLOW_EDITOR=1`
and a trusted native executable in `MCP_VSCODE_EXE` or
`MCP_VSCODE_INSIDERS_EXE`. The tools don't turn a model-supplied path into
a shell command or rely on Windows file associations.

An annotation such as `destructiveHint: false` is descriptive metadata, not
an authorization grant. An authenticated deployment still needs per-user
permissions and a confirmation flow before cloning or launching an editor.

## Run the sample

Follow the [sample's exact setup and commands](code/github_mcp_server/README.md).
By default, discovery works but both tools refuse side effects. Keep that
default while exploring schemas and error results in Inspector.

For desktop Agent Builder or Copilot agent mode, manually add the local
Streamable HTTP endpoint, or configure the stdio process. Use only a host
version that supports the target protocol and approve only the intended tools.
Choose an available model in your account; don't depend on a model name from
the old workshop.

After the operator configures the workspace, repository allowlist, and editor,
an example prompt is:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Tool prompts don't replace host-enforced confirmation. Don't provide
credentials or execute this prompt against a real repository during automated
validation.

## Test without external mutations

From the [module-root validation environment](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

The Git test creates and clones a temporary local repository. It replaces only
the remote GitHub source, so actual Git and filesystem behavior run inside
the fixture. The editor test captures the exact native process invocation
without opening an application. Repeated-target, invalid URL, path escape,
permission, and timeout cases return explicit errors through MCP.

These tests aren't proof of a real GitHub clone or desktop GUI. Run such
checks only with separate permission in a dedicated directory. See the
[production boundary](../README.md#connect-and-deploy-safely) before deploying
any process-launching service.

## Workshop outcomes

You have practiced model selection, modern tool discovery, browser automation,
typed weather capabilities, and authorization-aware workflow tools.
Continue to [Module 11](../../11-MCPServerHandsOnLabs/README.md), or return to
the [Module 10 overview](../README.md).
