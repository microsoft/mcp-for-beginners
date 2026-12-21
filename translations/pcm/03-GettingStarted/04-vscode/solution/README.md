# Example configuration for VS Code

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Set up local server for Copilot for VS Code, then compare di old
format wey editor dey manage.

## Wetín you go learn

Add stdio server and check di result of one tool call.

## Wetín you need before you start

Use VS Code with Copilot and di [TypeScript first server](../../01-first-server/solution/typescript/README.md)
wey you build inside one full repository clone.

## Current Copilot setup

Build di [TypeScript first server](../../01-first-server/solution/typescript/README.md).
For one Copilot session, run **MCP: Add Server**, choose **Command (stdio)**,
and enter `node` followed by di absolute path to di built `build/index.js`.
Name am `hello-mcp` and choose **Global** > **Copilot Global**. Ask Copilot
to use im `add` tool and check di tool result. See di [lesson](../README.md)
for all di steps.

## Example of old configuration

Di configuration below na old example wey editor dey manage for di deprecated
Local harness. Eligible entries fit forward to Copilot, but di
Local-specific input prompt for di .NET example no fit. See di
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
before you use am again.

### Old editor-managed mcp.json

Na file wey you fit use as reference, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copy am go one `.vscode` folder for di workspace wey you open for VS Code.

Change di server entry as e need be to point to your server, including di full command to run am. Use an absolute path or `${workspaceFolder}`: one relative path like `build/index.js` go work only when di workspace wey you open na di server own folder.

For di example file wey we mention above, di server entry look like this. E assume say you open this repository as di workspace and e start di TypeScript server from [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), so build dat server first:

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

You fit need to enter di GitHub repository root, wey you fit get from di command, `git rev-parse --show-toplevel`.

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

Di node.js entry match when you run `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Di .NET entry still work with `${workspaceFolder}` instead of `${input:repository-root}` when you don open di repository as di workspace.

- Change this server entry to match where your server file dey or wetín you need to start your server, depending on di runtime wey you choose and where di server dey.

## Use di features for di old server

- Click di `play` icon, after you don add *mcp.json* to di *.vscode* folder,

    Notice say di tooling icon change to show say di number of available tools don increase. Di tooling icon dey just above di chat field for GitHub Copilot.

## Run one tool for di old interface

- Type one prompt for your chat window wey match di description of your tool. For example, to trigger di tool `add` type something like "add 3 to 20".

    You suppose see one tool wey dey show above di chat text box, wey tell you to select am so you fit run di tool like for this picture:

    ![Old chat interface wey dey ask for approval to run di add tool.](../../../../../translated_images/pcm/vscode-agent.d5a0e0b897331060.webp)

    If you select di tool, e suppose give one number result wey talk say "23" if your prompt be like di one wey we mention before.

## How to fix problems

If Copilot no fit start di server, check say you don build di server and say di
absolute path wey you set point to `build/index.js`.

## Check wetín you understand

Wetín `${workspaceFolder}` mean for di editor-managed example? Na di
folder wey you open for VS Code, so di server path must dey relative to dat
folder. Native Copilot configuration dey use another format.

## Summary

Di current Copilot setup and di old editor-managed configuration dey use different
formats to register one server.

## Wetin next

Continue with di [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->