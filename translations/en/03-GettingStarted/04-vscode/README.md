# Consuming a server from GitHub Copilot Agent mode

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Planning estimate:** 45–90 minutes, excluding setup.
**Prerequisite:** [Create a client](../02-client/README.md), a local MCP
server, Visual Studio Code, and the GitHub Copilot extension.
The exercise uses Node.js 26.14.0 LTS and a full repository clone.

**Journey:** [Previous: Client with an LLM](../03-llm-client/README.md) |
[Next: stdio transport](../05-stdio-server/README.md).

Visual Studio Code with GitHub Copilot is an MCP host. The host creates an
MCP client for each server, making that server's tools available in your
editor. For example, a GitHub MCP server can let you work with GitHub through
prompts rather than typing every command in a terminal.

## Overview

This lesson covers how to connect an MCP server to a Copilot session in
Visual Studio Code.

## Learning Objectives

By the end of this lesson, you will be able to:

- Consume an MCP Server via Visual Studio Code.
- Run capabilities like tools via GitHub Copilot.
- Configure Visual Studio Code to find and manage your MCP Server.

## Usage

Use the VS Code interface to add the server to a Copilot session. Review a
server's command and permissions before starting it.

### Earlier interface examples

These screenshots illustrate an earlier interface. Follow the current steps
below for Copilot sessions.

![Earlier chat mode menu with Agent selected.](../../../../translated_images/en/chat-mode-agent.729a22473f822216.webp)
![Earlier tool selector listing fetch and memory server tools.](../../../../translated_images/en/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Earlier server list showing stopped fetch and memory servers.](../../../../translated_images/en/mcp-list-servers.fce89eefe3f30032.webp)

Let's talk more about how we use the visual interface in the next sections.

## Approach

Here's how we need to approach this at high level:

- Configure a file to find our MCP Server.
- Start up/Connect to said server to have it list its capabilities.
- Use said capabilities through GitHub Copilot Chat interface.

Great, now that we understand the flow, let's try use an MCP Server through Visual Studio Code through an exercise.

## Exercise: Consuming a server

In this exercise, we will configure Visual Studio Code to find your MCP server so that it can be used from GitHub Copilot Chat interface.

### -1- Build the server

This example assumes you opened this repository in VS Code and starts the
[TypeScript first server](../01-first-server/solution/typescript/README.md).
Build that server first, in its own project folder:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Add the server to Copilot

1. In a VS Code chat session, select **Copilot** as the session target.
1. Open the Command Palette, run **MCP: Add Server**, and choose **Command
   (stdio)**.
1. Enter `node` followed by the absolute path to the built
   `01-first-server/solution/typescript/build/index.js` file in your checkout.
   Put the path in quotes if it contains spaces.
1. Name the server `hello-mcp`, and choose **Global** > **Copilot Global**.
   Review the server trust prompt before accepting it.

The guided setup uses Copilot's native configuration. The older
`.vscode/mcp.json` `servers` format is editor-managed and belongs to the
deprecated Local harness; eligible existing entries can be forwarded, but
shouldn't be used as the default for a new Copilot setup. See the
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for workspace sharing and compatibility.

### -3- Run a tool

1. Ask Copilot to use the `hello-mcp` addition tool to add 22 and 1.
1. Review and approve the tool call if prompted. Check the tool-call details
   to confirm that it used the `add` tool and returned 23.

If the server doesn't start, check the absolute path, confirm `node` is on
your PATH, and inspect the server output through **MCP: List Servers**. For
more help, see [MCP troubleshooting](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Assignment

Add the server to Copilot, call its `add` tool, and inspect the result.
Then disable the server when you no longer need it.

## Solution

[Solution](./solution/README.md)

## Key Takeaways

The takeaways from this chapter is the following:

- Visual Studio Code with GitHub Copilot is a host that creates a client for
  each MCP server it connects to.
- GitHub Copilot Chat interface is how you interact with the servers.
- Native Copilot configuration differs from the older editor-managed format.
  Don't put API keys in shared configuration files.

## Check your understanding

Why check the tool call as well as the chat response? The tool-call details
show which MCP tool was invoked and what it returned.

## Samples

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## Additional Resources

- [Visual Studio docs](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## What's Next

- Next: [Creating a stdio Server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->