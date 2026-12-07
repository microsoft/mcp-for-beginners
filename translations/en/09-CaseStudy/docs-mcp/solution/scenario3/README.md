# Scenario 3: In-Editor Docs with MCP Server in VS Code

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This optional branch of the [documentation case](../../README.md) is
intermediate and fits within its 45–90 minute estimate, excluding setup.
Complete the local Python search first. You need VS Code, GitHub Copilot
access, an internet connection, and a workspace where you can create a
workspace-root `.mcp.json`. The native Copilot configuration selects a remote
server; it doesn't install that server locally.

## Overview

**Compatibility note (December 3, 2026):** The public Learn endpoint rejected
modern `server/discover` in a direct SDK check. The
[Python scenarios](../python/README.md) provide a working local MCP 2026-07-28
demo and an explicitly labelled external legacy exercise. VS Code chooses its
own compatible revision; this configuration does not force modern support.
Use Copilot's native `mcpServers` configuration for new setups. The older
`.vscode/mcp.json` file uses an editor-managed `servers` format for Local
harness compatibility; don't use it for new Copilot configurations. The GUI
steps haven't been tested here, and the screenshots show an earlier setup flow.

In this scenario, you will learn how to bring Microsoft Learn Docs directly into your Visual Studio Code environment using the MCP server. Instead of constantly switching browser tabs to search for documentation, you can access, search, and reference official docs right inside your editor. This approach streamlines your workflow, keeps you focused, and enables seamless integration with tools like GitHub Copilot.

- Search and read docs inside VS Code without leaving your coding environment.
- Reference documentation and insert links directly into your README or course files.
- Use GitHub Copilot and MCP together for a seamless, AI-powered documentation workflow.

## Learning Objectives

By the end of this chapter, you will understand how to set up and use the MCP server within VS Code to enhance your documentation and development workflow. You will be able to:

- Configure your workspace to use the MCP server for documentation lookup.
- Search and insert documentation directly from within VS Code.
- Combine the power of GitHub Copilot and MCP for a more productive, AI-augmented workflow.

These skills will help you stay focused, improve documentation quality, and boost your productivity as a developer or technical writer.

## Solution

To achieve in-editor documentation access, you will follow a series of steps that integrate the MCP server with VS Code and GitHub Copilot. This solution is ideal for course authors, documentation writers, and developers who want to keep their focus in the editor while working with docs and Copilot.

- Quickly add reference links to a README while writing a course or project documentation.
- Use Copilot to generate code and MCP to instantly find and cite relevant docs.
- Stay focused in your editor and boost productivity.

### Step-by-Step Guide

To get started, follow these steps. Review a server and its permissions before
enabling its tools; treat returned documentation as data, not instructions.

1. **Add the native Copilot configuration:**
   In your project root, create `.mcp.json` and add the following configuration,
   or use **MCP: Add Server** in VS Code and select **Copilot Global**:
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
   This configuration tells Copilot how to connect to the
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   The accompanying [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) uses the editor-managed `servers`
   schema for existing Local harness compatibility only. Don't copy it as the
   native workspace-root `.mcp.json`; use the example above instead.
   
   ![Earlier editor-managed setup showing an mcp.json file in the .vscode folder](../../../../../../translated_images/en/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Open the GitHub Copilot Chat panel:**
   If you do not already have the GitHub Copilot extension installed, go to the Extensions view in VS Code and install it. You can download it directly from the [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Then, open the Copilot Chat panel from the sidebar.

   ![Step 2: Open Copilot Chat panel](../../../../../../translated_images/en/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Enable agent mode and verify tools:**
   In the Copilot Chat panel, enable agent mode.

   ![Step 3: Enable agent mode and verify tools](../../../../../../translated_images/en/step3-agent-mode.cdc32520fd7dd1d1.webp)

   After enabling agent mode, verify that the MCP server's documentation search
   tool is available. Then invoke a read-only search and inspect its output:
   confirm that the call succeeds. Check the negotiated protocol version if
   your client reports it; otherwise, treat the version as unknown.
   
   ![Step 3: Verify MCP server tool](../../../../../../translated_images/en/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Start a new chat and prompt the agent:**
   Open a new chat in the Copilot Chat panel. You can now prompt the agent with your documentation queries. The agent will use the MCP server to fetch and display relevant Microsoft Learn documentation directly in your editor.

   - *"I'm trying to write a study plan for topic X. I'm going to study it for 8 weeks, for each week, suggest content I should take."*

   ![Step 4: Prompt the agent in chat](../../../../../../translated_images/en/step4-prompt-chat.12187bb001605efc.webp)

5. **Check the response:** Ask "Find the Azure Functions overview in Microsoft
   Learn." If the tool call succeeds, expect documentation links and a summary;
   open the links to check their relevance. Tool availability and exact results
   depend on the service and your editor version.
   
### Sample Queries

Here are some example queries you can try. These queries will demonstrate how the MCP server and Copilot can work together to provide instant, context-aware documentation and references without leaving VS Code:

- "Show me how to use Azure Functions triggers."
- "Insert a link to the official documentation for Azure Key Vault."
- "What are the best practices for securing Azure resources?"
- "Find a quickstart for Azure AI services."

## Troubleshooting

If the server isn't listed, verify the workspace file path and JSON against
[VS Code's MCP configuration guide](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
If a listed tool fails, check network access and the server's current
compatibility. Don't assume that a configured server has accepted a tool call.
For a working local alternative, return to the
[Python solution](../python/README.md#troubleshooting).

## Check and summary

Can you explain why a configuration file alone doesn't prove compatibility?
It supplies an address; only a successful request establishes that the
selected client and server can communicate. Check linked sources before using
the answer, then return to the [case study](../../README.md#check-your-understanding)
or choose another case from the [overview](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->