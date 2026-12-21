# Scenario 3: Docs inside editor with MCP Server for VS Code

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis optional branch of di [documentation case](../../README.md) na
intermediate level, and e fit inside di 45–90 minutes wey dem estimate, setup no dey inside.
First complete di local Python search. You need VS Code, GitHub Copilot
access, internet connection, and workspace wey you fit create
workspace-root `.mcp.json`. Di native Copilot configuration dey choose remote
server; e no dey install dat server for your local machine.

## Overview

**Compatibility note (December 3, 2026):** Di public Learn endpoint reject
modern `server/discover` for direct SDK check. Di
[Python scenarios](../python/README.md) provide working local MCP 2026-07-28
demo and external legacy exercise wey dem label clear. VS Code dey choose im
own compatible version; dis configuration no force support for modern version.
Use Copilot native `mcpServers` configuration for new setup. Di older
`.vscode/mcp.json` file dey use editor-managed `servers` format for Local
harness compatibility; no use am for new Copilot configuration. Dem never test di GUI
steps here, and di screenshots show earlier setup process.

For dis scenario, you go learn how to bring Microsoft Learn Docs straight inside your Visual Studio Code environment by using di MCP server. Instead of always switching browser tabs to search for documentation, you fit access, search, and refer to official docs right inside your editor. Dis method dey make your work easier, help you focus, and allow smooth integration with tools like GitHub Copilot.

- Search and read docs inside VS Code without comot from your coding environment.
- Refer to documentation and insert links straight inside your README or course files.
- Use GitHub Copilot and MCP together for smooth documentation workflow wey AI dey power.

## Learning Objectives

By di time you finish dis chapter, you go understand how to set up and use di MCP server inside VS Code to improve your documentation and development workflow. You go fit:

- Configure your workspace to use di MCP server to find documentation.
- Search and insert documentation straight from inside VS Code.
- Combine di power of GitHub Copilot and MCP for workflow wey go help you produce more, with AI support.

Dis skills go help you stay focused, improve documentation quality, and increase your productivity as developer or technical writer.

## Solution

To get documentation access inside your editor, you go follow some steps wey connect di MCP server with VS Code and GitHub Copilot. Dis solution good for course authors, documentation writers, and developers wey want keep their focus inside di editor as dem dey work with docs and Copilot.

- Quickly add reference links to README as you dey write course or project documentation.
- Use Copilot to generate code and MCP to find and cite relevant docs sharp-sharp.
- Stay focused inside your editor and increase productivity.

### Step-by-Step Guide

To start, follow dis steps. Check server and im permissions before
you enable im tools; treat documentation wey e return as data, no be instructions.

1. **Add di native Copilot configuration:**
   For your project root, create `.mcp.json` and add dis configuration,
   or use **MCP: Add Server** inside VS Code and select **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Dis configuration dey tell Copilot how to connect to di
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Di one wey come with am [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) dey use di editor-managed `servers`
   schema only for compatibility with existing Local harness. No copy am as di
   native workspace-root `.mcp.json`; use di example above instead.
   
   ![Earlier editor-managed setup wey show an mcp.json file inside .vscode folder](../../../../../../translated_images/pcm/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Open di GitHub Copilot Chat panel:**
   If you never install di GitHub Copilot extension, go to di Extensions view inside VS Code and install am. You fit download am straight from di [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). After dat, open di Copilot Chat panel from di sidebar.

   ![Step 2: Open Copilot Chat panel](../../../../../../translated_images/pcm/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Enable agent mode and check di tools:**
   For di Copilot Chat panel, enable agent mode.

   ![Step 3: Enable agent mode and check di tools](../../../../../../translated_images/pcm/step3-agent-mode.cdc32520fd7dd1d1.webp)

   After you enable agent mode, check say di MCP server documentation search
   tool dey available. Then run read-only search and inspect wetin e return:
   confirm say di call succeed. Check di protocol version wey una negotiate if
   your client report am; if e no report am, treat di version as unknown.
   
   ![Step 3: Check MCP server tool](../../../../../../translated_images/pcm/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Start new chat and prompt di agent:**
   Open new chat for di Copilot Chat panel. You fit now prompt di agent with your documentation questions. Di agent go use di MCP server to fetch and show relevant Microsoft Learn documentation straight inside your editor.

   - *"I dey try write study plan for topic X. I go study am for 8 weeks; for each week, suggest content wey I suppose cover."*

   ![Step 4: Prompt di agent for chat](../../../../../../translated_images/pcm/step4-prompt-chat.12187bb001605efc.webp)

5. **Check di response:** Ask "Find di Azure Functions overview for Microsoft
   Learn." If di tool call succeed, expect documentation links and summary;
   open di links to check whether dem relevant. Di tools wey dey available and di exact results
   depend on di service and your editor version.
   
### Sample Queries

Na some example questions be dis wey you fit try. Dem go show how di MCP server and Copilot fit work together to provide documentation and references sharp-sharp, with context, without you comot from VS Code:

- "Show me how to use Azure Functions triggers."
- "Insert link to official documentation for Azure Key Vault."
- "Wetin be di best practices for securing Azure resources?"
- "Find quickstart for Azure AI services."

## Troubleshooting

If di server no dey listed, check di workspace file path and JSON against
[VS Code MCP configuration guide](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
If any listed tool fail, check network access and di server current
compatibility. No assume say server wey dem configure don accept tool call.
For working local alternative, go back to di
[Python solution](../python/README.md#troubleshooting).

## Check and summary

You fit explain why configuration file alone no prove compatibility?
E provide address; na only successful request go show say di
client and server wey dem select fit communicate. Check linked sources before you use
di answer, then go back to di [case study](../../README.md#check-your-understanding)
or choose another case from di [overview](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->