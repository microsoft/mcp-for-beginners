# VS Code configuration example

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configure a local server for Copilot in VS Code, then compare the legacy
editor-managed configuration format.

## What you'll learn

Add a stdio server and check the result of a tool call.

## Prerequisites

Use VS Code with Copilot and the [TypeScript first server](../../01-first-server/solution/typescript/README.md)
built in a full repository clone.

## Current Copilot setup

Build the [TypeScript first server](../../01-first-server/solution/typescript/README.md).
In a Copilot session, run **MCP: Add Server**, choose **Command (stdio)**,
and enter `node` followed by the absolute path to the built `build/index.js`.
Name it `hello-mcp` and choose **Global** > **Copilot Global**. Ask Copilot
to use its `add` tool and check the tool result. See the [lesson](../README.md)
for the complete steps.

## Legacy configuration example

The configuration below is an older editor-managed example for the deprecated
Local harness. Eligible entries can be forwarded to Copilot, but the
Local-specific input prompt in the .NET example cannot. See the
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
before reusing it.

### Legacy editor-managed mcp.json

Here's a file you use for reference, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copy it to a `.vscode` folder in the workspace you open in VS Code.

Change the server entry as needed to point to your server, including the full command to run it. Use an absolute path or `${workspaceFolder}`: a relative path such as `build/index.js` only works when the workspace you opened is the server's own folder.

In the example file referred above the server entry looks like so. It assumes you opened this repository as the workspace and starts the TypeScript server from [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), so build that server first:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

You might have to enter the GitHub repository root, which can be fetched from the command, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

The node.js entry corresponds to running `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. The .NET entry also works with `${workspaceFolder}` in place of `${input:repository-root}` when you opened the repository as the workspace.

- Change this server entry to fit where your server file is located or to what's needed to startup your server depending on your chosen runtime and server location.

## Consume the features in the legacy server

- Click the `play` icon, once you've added *mcp.json* to the *.vscode* folder,

    Observe the tooling icon change to increase the number of available tools. Tooling icon is located right above the chat field in GitHub Copilot.

## Run a tool in the legacy interface

- Type a prompt in your chat window that matches the description of your tool. For example to trigger the tool `add` type something like "add 3 to 20".

    You should see a tool being presented above the chat text box indicating for you to select to run the tool like in this visual:

    ![Earlier chat interface requesting approval to run the add tool.](../../../../../translated_images/en/vscode-agent.d5a0e0b897331060.webp)

    Selecting the tool should produce a numeric result saying "23" if your prompt was like we mentioned previously.

## Troubleshooting

If Copilot can't start the server, check that the server was built and that the
configured absolute path points to `build/index.js`.

## Check your understanding

What does `${workspaceFolder}` refer to in the editor-managed example? It's the
folder you opened in VS Code, so the server path must be relative to that
folder. Native Copilot configuration uses a different format.

## Summary

The current Copilot setup and legacy editor-managed configuration use different
formats for registering a server.

## What's next

Continue with the [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->