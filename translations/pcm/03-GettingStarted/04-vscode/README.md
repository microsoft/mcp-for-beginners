# Using server from GitHub Copilot Agent mode

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Estimated time:** 45–90 minutes, no include setup.
**Wetin you need first:** [Make client](../02-client/README.md), one local MCP
server, Visual Studio Code, and GitHub Copilot extension.
Dis exercise dey use Node.js 26.14.0 LTS and full repository clone.

**Journey:** [Previous: Client wey get LLM](../03-llm-client/README.md) |
[Next: stdio transport](../05-stdio-server/README.md).

Visual Studio Code wey get GitHub Copilot na MCP host. Di host dey create one
MCP client for each server, so e dey make dat server tools available inside your
editor. For example, GitHub MCP server fit let you work with GitHub through
prompts instead make you type every command for terminal.

## Overview

Dis lesson go show how to connect MCP server to Copilot session for
Visual Studio Code.

## Wetin You Go Learn

By di time you finish dis lesson, you go fit:

- Use MCP Server through Visual Studio Code.
- Run capabilities like tools through GitHub Copilot.
- Set up Visual Studio Code to find and manage your MCP Server.

## How to Use Am

Use VS Code interface to add di server to Copilot session. Check server
command and permissions before you start am.

### Earlier interface examples

Dis screenshots show earlier interface. Follow di current steps
wey dey below for Copilot sessions.

![Earlier chat mode menu wey Agent dey selected.](../../../../translated_images/pcm/chat-mode-agent.729a22473f822216.webp)
![Earlier tool selector wey list fetch and memory server tools.](../../../../translated_images/pcm/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Earlier server list wey show fetch and memory servers wey stop.](../../../../translated_images/pcm/mcp-list-servers.fce89eefe3f30032.webp)

Make we talk more about how we dey use di visual interface for di next sections.

## Approach

Na so we need to approach dis matter for high level:

- Set up file to find our MCP Server.
- Start/Connect to dat server make e list im capabilities.
- Use dem capabilities through GitHub Copilot Chat interface.

Good, now we understand di flow, make we try use MCP Server through Visual Studio Code with one exercise.

## Exercise: Using server

For dis exercise, we go set up Visual Studio Code to find your MCP server so you fit use am from GitHub Copilot Chat interface.

### -1- Build di server

Dis example assume say you don open dis repository for VS Code and e start di
[first TypeScript server](../01-first-server/solution/typescript/README.md).
Build dat server first, inside im own project folder:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Add di server to Copilot

1. For VS Code chat session, select **Copilot** as di session target.
1. Open Command Palette, run **MCP: Add Server**, and choose **Command
   (stdio)**.
1. Enter `node` followed by di absolute path to di built
   `01-first-server/solution/typescript/build/index.js` file inside your checkout.
   Put di path inside quotation marks if e get spaces.
1. Name di server `hello-mcp`, and choose **Global** > **Copilot Global**.
   Check di server trust prompt before you accept am.

Di guided setup dey use Copilot native configuration. Di older
`.vscode/mcp.json` `servers` format dey managed by di editor and belong to di
deprecated Local harness; eligible existing entries fit forward, but dem
no suppose be di default for new Copilot setup. See di
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for workspace sharing and compatibility.

### -3- Run tool

1. Ask Copilot to use di `hello-mcp` addition tool to add 22 and 1.
1. Check and approve di tool call if e ask you. Check di tool-call details
   to confirm say e use di `add` tool and return 23.

If di server no start, check di absolute path, make sure `node` dey for
your PATH, and check di server output through **MCP: List Servers**. For
more help, see [MCP troubleshooting](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Assignment

Add di server to Copilot, call im `add` tool, and check di result.
Then disable di server when you no need am again.

## Solution

[Solution](./solution/README.md)

## Important Points

Di important points from dis chapter na dese:

- Visual Studio Code wey get GitHub Copilot na host wey dey create client for
  each MCP server wey e connect to.
- GitHub Copilot Chat interface na how you dey interact with di servers.
- Native Copilot configuration dey different from di older format wey di editor manage.
  No put API keys inside shared configuration files.

## Check wetin you understand

Why you suppose check di tool call as well as di chat response? Di tool-call details
show which MCP tool dem call and wetin e return.

## Samples

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## Extra Resources

- [Visual Studio documentation](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Wetin Go Happen Next

- Next: [Creating stdio Server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->