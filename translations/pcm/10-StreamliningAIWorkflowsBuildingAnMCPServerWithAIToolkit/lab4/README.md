# Lab 4: Automate GitHub and VS Code workflow

Build MCP tools wey go clone GitHub repository wey operator don clearly authorize, and open
the folder wey come out for VS Code with MCP SDK **2.3.0**.
Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Level:** Intermediate. **Time:** 45–90 minutes, setup, downloads,
and cloud provisioning no dey inside.

## Wetin you go learn

- Separate wetin model wan do from wetin operator authorize.
- Limit filesystem and process access before you add tools give agent.
- Return results wey get correct type and clear execution errors.
- Test tools wey dey cause side effects through real MCP routes with isolated fixtures.
- Know difference between local teaching code and authenticated production service.

## Wetin you need before you start

Finish [Labs 1-3](../README.md#learning-path). Install CPython **3.13.17**
and Git. To actually open editor, you still need VS Code or VS Code
Insiders and clear approval from operator. Debugging dey use optional debugpy
**1.8.22** and [Inspector **2.18.0**](../inspector/README.md).
You no need model subscription for the tests.

## Design the tools

Read [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). E provide
`git_clone_repo` and `open_in_vscode`; dem don remove the copied weather tool.
The tools dey return Pydantic models so clients fit receive output wey machine fit read.

The operator (the person wey dey run the server) set up one dedicated existing
`MCP_WORKSPACE`. Allowlist na clear list of values wey permission cover.
Every folder wey person request must resolve strictly inside am. To clone too,
e need exact HTTPS GitHub URL for `MCP_ALLOWED_REPOSITORIES`.
E no go accept target wey don already dey. Git process no dey enter submodules recursively
and e get time limit. E no dey use shell.

To open project na separate side effect. Require `MCP_ALLOW_EDITOR=1`
and trusted native executable for `MCP_VSCODE_EXE` or
`MCP_VSCODE_INSIDERS_EXE`. The tools no dey turn path wey model provide into
shell command or depend on Windows file associations.

Annotation like `destructiveHint: false` na descriptive metadata, e no be
authorization grant. Authenticated deployment still need per-user
permissions and confirmation flow before cloning or opening editor.

## Run the sample

Follow [the sample setup and commands exactly](code/github_mcp_server/README.md).
By default, discovery dey work but both tools no go allow side effects. Make you keep
that default as you dey explore schemas and error results for Inspector.
Try `git_clone_repo` with HTTPS GitHub URL and new relative folder
wey no set allowlist. You go expect error wey talk say repository no dey
inside `MCP_ALLOWED_REPOSITORIES`; cloning no suppose start.

For desktop Agent Builder or Copilot agent mode, add the local
Streamable HTTP endpoint by hand, or set up the stdio process. Use only host
version wey support the target protocol, and approve only the tools wey you intend to use.
Choose model wey dey available for your account; no depend on model name from
the old workshop.

After operator don set up workspace, repository allowlist, and editor,
one example prompt na:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Tool prompts no replace confirmation wey host must enforce. No provide
credentials or run this prompt against real repository during automated
validation.

## Test am without external changes

From [the module-root validation environment](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

The Git test dey create and clone temporary local repository. E dey replace only
the remote GitHub source, so actual Git and filesystem behavior dey run inside
the fixture. The editor test dey capture exact native process invocation
without opening application. Repeated-target, invalid URL, path escape,
permission, and timeout cases dey return clear errors through MCP.

These tests no prove real GitHub clone or desktop GUI. Run checks like that
only with separate permission inside dedicated directory. Read
[the production boundary](../README.md#connect-and-deploy-safely) before you deploy
any service wey dey launch process.

## Check and fix wahala

Why example prompt no count as enough authorization? Model fit request
tool, but server dey enforce workspace, URL allowlist, and editor
choice; production host still need confirmation for each user. If call
no work even after approval, check exact URL, existing workspace, and
relative folder with [the sample instructions](code/github_mcp_server/README.md#troubleshooting).

## Wetin you don practice

You don practice model selection, modern tool discovery, browser automation,
typed weather capabilities, and workflow tools wey dey respect authorization.
Previous: [Lab 3: Build and debug weather server](../lab3/README.md).
Continue go
[Module 11](../../11-MCPServerHandsOnLabs/README.md), or go back check
[Module 10 overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->