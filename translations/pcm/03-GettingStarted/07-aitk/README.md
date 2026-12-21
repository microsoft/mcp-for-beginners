# Yusim server wit Microsoft Foundry Toolkit for Visual Studio Code

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner; e no compulsory. **Time wey you fit plan:** 45–90 minutes, no include
setup. **Wetin you need know before:** [Your first server](../01-first-server/README.md).

**Optional way:** Start from [your first server](../01-first-server/README.md);
den come back to [the learning path](../README.md#your-learning-path).

Wen you dey build AI agent, no be only to generate smart answers; na still to give your agent ability to take action. Na so Model Context Protocol (MCP) come enter. MCP make am easy for agents to access external tools and services for one consistent way. Think am like say you plug your agent enter toolbox wey e fit *really* use.
Na only example, e no be Microsoft Foundry Toolbox product; see
[Toolkit vs Toolbox vs bridge](#toolkit-vs-toolbox-vs-bridge).

Make we talk say you connect agent to your calculator MCP server. Suddenly, your agent fit do maths just by receiving prompt like “Wetin be 47 times 89?”—no need to hardcode logic or build custom APIs.

## Overview

Dis lesson cover how to connect calculator MCP server to agent wit
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
so your agent fit do maths through natural language.

Microsoft Foundry Toolkit dey make development and testing of generative
AI applications wit local and cloud-hosted models easier.

*Note*: For now, Toolkit dey support Python and TypeScript MCP templates.

## Toolkit vs Toolbox vs bridge

Three similar names, but each one mean different thing
([glossary](../../00-Introduction/glossary.md#foundry-toolkit)).

| Name | Wetin e be | Use am wen | Learn more |
| --- | --- | --- | --- |
| **Foundry Toolkit** | VS Code extension wey dem use for dis lesson | You dey develop agents and MCP servers for your editor | [Toolkit overview](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | MCP endpoint wey dem manage for Foundry project for plenty tools: MCP servers, OpenAPI, A2A, web search, and more | Several agents need one endpoint wey get governance; e need Azure (paid resources) | [Toolbox overview](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Course pattern: your host code dey offer MCP tools to Foundry agent as function tools | You want your code to approve and run every call | [Lesson 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) and [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit fit scaffold starter code for toolbox. If dem mark Toolbox tool
`require_approval=always` no dey block `tools/call`, so your agent code must
[ask the user first](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protocol note:** Dem never
> test compatibility wit MCP 2026-07-28; dis course no claim say dem compatible. Follow am for
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Learning Objectives

By di time you finish dis lesson, you go fit:

- Use MCP server wit Microsoft Foundry Toolkit.
- Configure agent settings so e fit discover and use tools wey MCP server provide.
- Use MCP tools through natural language.

## Approach

Na so we go take handle am for high level:

- Create agent and define im system prompt.
- Create MCP server wit calculator tools.
- Connect Agent Builder to MCP server.
- Test how agent dey call tools through natural language.

Good, now wey we understand how e go work, make we configure AI agent to use external tools through MCP, so e go fit do more things!

## Wetin You Need Before You Start

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 and Microsoft Foundry project wey get model deployment. Model requests fit cost money.
  Model requests fit cost money.

## Exercise: Yusim server

For dis exercise, you go build, run, and improve AI agent wit tools from
MCP server inside Visual Studio Code, using Microsoft Foundry Toolkit.

### -0- Step before start: add Microsoft Foundry GPT-5.1 deployment

Create Microsoft Foundry resource, deploy **GPT-5.1**, and add the deployment
go **My Models**. Check the
[model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
wen you dey choose deployment.

1. Open **Microsoft Foundry Toolkit** from di **Activity Bar**.
1. For di **Catalog** section, choose **Models** to open di **Model Catalog**. If you choose **Models** e go open di **Model Catalog** inside new editor tab.
1. Connect your Microsoft Foundry project and choose your **GPT-5.1** deployment.
1. Click **+ Add** to add deployment to your **My Models** list.
1. For di **Activity Bar**, check say deployment dey show for di list.

### -1- Create agent

Di **Agent (Prompt) Builder** dey help you create and customize your own AI-powered agents. For dis section, you go create new agent and assign model wey go power the conversation.

1. Open **Microsoft Foundry Toolkit** from di **Activity Bar**.
1. For di **Tools** section, choose **Agent (Prompt) Builder**. If you choose **Agent (Prompt) Builder** e go open di **Agent (Prompt) Builder** inside new editor tab.
1. Click di **+ New Agent** button. The extension go start setup wizard through di **Command Palette**.
1. Enter the name **Calculator Agent** and press **Enter**.
1. For di **Agent (Prompt) Builder**, choose your **GPT-5.1** Foundry deployment.

### -2- Create system prompt for the agent

Now wey the agent scaffold don ready, na time to define im personality and purpose. For dis section, you go use di **Generate system prompt** feature to describe how you want the agent to behave—in dis case, calculator agent—and make the model write the system prompt for you.

1. For di **Prompts** section, click di **Generate system prompt** button. Dis button dey open prompt builder wey dey use AI to generate system prompt for the agent.
1. For di **Generate a prompt** window, enter dis: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Click di **Generate** button. Notification go show for bottom-right corner to confirm say e dey generate system prompt. Wen e finish, prompt go show for di **System prompt** field for di **Agent (Prompt) Builder**.
1. Check di **System prompt** and change am if e need.

### -3- Create MCP server

Now wey you don define system prompt for your agent—to guide how e dey behave and answer—na time to give am useful abilities. For dis section, you go create calculator MCP server wit tools wey fit do addition, subtraction, multiplication, and division. Dis server go let your agent do real-time maths wen e receive prompts for natural language.

![Screenshot of the lower section of the Calculator Agent interface in Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/pcm/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit get templates wey you fit use create MCP servers. We go
use Python template for calculator MCP server.

Make the server dey listen only for loopback for dis local exercise. No send sensitive
data for prompts or share credentials; the model provider dey receive the prompts.

*Note*: For now, Toolkit dey support Python and TypeScript MCP templates.

1. For di **Tools** section of di **Agent (Prompt) Builder**, click di **+ MCP Server** button. The extension go start setup wizard through di **Command Palette**.
1. Choose **+ Add Server**.
1. Choose **Create a New MCP Server**.
1. Choose **python-weather** as the template.
1. Choose **Default folder** to save MCP server template.
1. Enter dis name for the server: **Calculator**
1. New Visual Studio Code window go open. Choose **Yes, I trust the authors**.
1. Use terminal (**Terminal** > **New Terminal**), create virtual environment: `python -m venv .venv`
1. Use terminal to activate the virtual environment:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Open **pyproject.toml** and make sure say the `mcp` dependency get pin to the 2.x Python SDK wey dis lesson dey use: `"mcp[cli]>=2.3.0,<3"`.
1. Use terminal to install the dependencies: `pip install -e .[dev]`
1. For di **Explorer** view for di **Activity Bar**, expand di **src** directory and choose **server.py** to open the file for editor.
1. Replace the code wey dey inside di **server.py** file wit the one wey follow, den save am:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Open **src/\_\_init\_\_.py**. For mcp 2.x, `host` and `port` dem dey pass to `server.run()` instead of setting dem for `server.settings`. If the template get `server.settings.port = port` and `server.settings.host = "127.0.0.1"`, remove those two lines and change di `server.run(...)` call for the same branch so the server go use Streamable HTTP transport (endpoint `/mcp`) instead of the old SSE transport:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Open **.aitk/mcp.json**. If the server entry dey use `"type": "sse"` wit URL wey end in `/sse`, change am so Agent Builder go connect to Streamable HTTP endpoint (keep the server name and port wey the template generate):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Run agent wit calculator MCP server

Now wey your agent get tools, na time to use dem! For dis section, you go send prompts to the agent to test and check whether e dey use the correct tool from calculator MCP server.

![Screenshot of the Calculator Agent invoking MCP calculator tools in Microsoft Foundry Toolkit.](../../../../translated_images/pcm/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

You go run calculator MCP server for your local machine. Di **Agent
Builder** get MCP client wey go connect to am.

1. Press `F5` to start debugging MCP server. Di **Agent (Prompt) Builder** go open inside new editor tab. You fit see server status for terminal.
1. For di **User prompt** field for di **Agent (Prompt) Builder**, enter dis prompt: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Click di **Run** button to generate the agent answer.
1. Check the agent output. The correct maths answer na **$55**.
1. Check the tool-call details. The model fit choose different tools or answer
   without using tool. One run wey use tools fit follow these steps:
    - The agent choose di **multiply** and **subtract** tools.
    - The matching `a` and `b` values go enter di **multiply** tool.
    - The matching `a` and `b` values go enter di **subtract** tool.
    - The answer from each tool go show for the matching **Tool Response**.
    - The model final answer go show for the final **Model Response**.
1. Send more prompts to test the agent well-well. You fit change the prompt wey dey inside di **User prompt** field by clicking inside am and replacing the prompt wey dey there.
1. Wen you don finish testing the agent, you fit stop the server through di **terminal** by entering **CTRL/CMD+C** to quit.

## Troubleshooting

If dependency installation no work, check Python version and wetin terminal
output show, then try again after you don activate the virtual environment. If the agent
no fit connect, check the port wey dem generate and wetin the server terminal dey show.

## Assignment

Try add another tool entry to your **server.py** file (for example, return the square root of number). Send more prompts wey go make the agent use your new tool (or tools wey already dey). Make sure say you restart the server so e go load the new tools.

## Solution

[Solution](./solution/README.md)

## Main Things to Remember

Na dis be the main things to remember from dis chapter:

- Microsoft Foundry Toolkit fit use MCP servers and their tools.
- You fit add new tools to MCP servers, so the agent go fit handle new requirements.
- Microsoft Foundry Toolkit get MCP server templates wey you fit use create custom tools.

## Check Wetin You Understand

After you add tool to server wey dey run, wetin you suppose do? Restart the
server, then check say the host don discover and call the new tool.

## More Resources

- [Microsoft Foundry Toolkit documentation](https://aka.ms/AIToolkit/doc)

## Wetin Next

Go back to [the learning path](../README.md#your-learning-path) to continue the
di main lessons and security stage.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->