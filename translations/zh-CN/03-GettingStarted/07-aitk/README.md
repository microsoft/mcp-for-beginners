# 使用 Visual Studio Code 的 Microsoft Foundry Toolkit 使用服务器

本课程针对 [MCP 规范 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级；可选。 **预计时长:** 45–90 分钟，不包括
设置时间。 **先修课程:** [你的第一个服务器](../01-first-server/README.md).

**可选路径:** 从 [你的第一个服务器](../01-first-server/README.md);
然后返回 [学习路径](../README.md#your-learning-path).

构建 AI 代理时，不只是生成智能回复；还要让代理能够采取行动。这正是模型上下文协议 (MCP) 发挥作用的地方。MCP 让代理能够以一致的方式访问外部工具和服务。可以把它想象成将代理接入一个工具箱，供它 <em>实际</em> 使用。
这只是一个比喻，并非 Microsoft Foundry Toolbox 产品；请参阅
[Toolkit、Toolbox 与桥接](#toolkit-vs-toolbox-vs-bridge).

假设你将一个代理连接到计算器 MCP 服务器。这样一来，只需收到“47 乘以 89 是多少？”这样的提示，代理就能执行数学运算——无需硬编码逻辑或构建自定义 API。

## 概述

本课程介绍如何使用
[Visual Studio Code 的 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
将计算器 MCP 服务器连接到代理，使代理能够通过自然语言执行数学运算。

Microsoft Foundry Toolkit 可简化生成式
AI 应用的开发和测试，支持本地和云托管模型。

<em>注意</em>: Toolkit 目前支持 Python 和 TypeScript MCP 模板。

## Toolkit、Toolbox 与桥接

三个相似的名称代表不同的事物
([术语表](../../00-Introduction/glossary.md#foundry-toolkit)).

| 名称 | 定义 | 适用场景 | 了解详情 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | 本课程使用的 VS Code 扩展 | 你在编辑器中开发代理和 MCP 服务器 | [Toolkit 概述](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry 项目中的托管 MCP 终结点，支持多种工具：MCP 服务器、OpenAPI、A2A、网页搜索等 | 多个代理需要共用一个受治理的终结点；需要 Azure (付费资源) | [Toolbox 概述](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP 桥接** | 一种课程模式：宿主代码将 MCP 工具作为函数工具提供给 Foundry 代理 | 你希望由自己的代码批准并执行每次调用 | [课程 5&#46;13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) 和 [函数调用](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit 可以为 toolbox 搭建入门代码。标记为
`require_approval=always` 不会阻止 `tools/call`的 Toolbox 工具意味着代理代码必须
[先询问用户](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **协议说明:** 尚未针对 MCP 2026&#45;07&#45;28 测试 Toolbox 的兼容性；
> 本课程不对兼容性作任何声明。请在
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 学习目标

完成本课程后，你将能够：

- 使用 Microsoft Foundry Toolkit 使用 MCP 服务器。
- 配置代理，使其能够发现并使用 MCP 服务器提供的工具。
- 通过自然语言使用 MCP 工具。

## 方法

下面是总体上的实施方法：

- 创建代理并定义其系统提示。
- 创建包含计算器工具的 MCP 服务器。
- 将 Agent Builder 连接到 MCP 服务器。
- 通过自然语言测试代理的工具调用。

很好，现在我们已了解整个流程，接下来配置 AI 代理，通过 MCP 利用外部工具来增强其功能!

## 先决条件

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code 的 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3&#46;13&#46;17 和一个已部署模型的 Microsoft Foundry 项目。
  模型请求可能会产生费用。

## 练习：使用服务器

在本练习中，你将使用
Visual Studio Code 中 Microsoft Foundry Toolkit 的 MCP 服务器，构建、运行并增强带工具的 AI 代理。

### &#45;0&#45; 预备步骤：添加 Microsoft Foundry GPT&#45;5&#46;1 部署

创建 Microsoft Foundry 资源，部署 **GPT-5.1**, 并将该部署添加
到 <strong>我的模型</strong>. 选择部署时，请查看
[模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
。

1. 打开 **Microsoft Foundry Toolkit** 从 <strong>活动栏</strong>.
1. 在 <strong>目录</strong> 部分中，选择 <strong>模型</strong> 以打开 <strong>模型目录</strong>. 选择 <strong>模型</strong> 会打开 <strong>模型目录</strong> 并在新的编辑器选项卡中显示。
1. 连接 Microsoft Foundry 项目并选择你的 **GPT-5.1** 部署。
1. 单击 **+ 添加** 将该部署添加到你的 <strong>我的模型</strong> 列表中。
1. 在 <strong>活动栏</strong>, 中确认该部署已出现在列表中。

### &#45;1&#45; 创建代理

借助 **代理 (提示) 生成器** 可以创建和自定义由 AI 驱动的代理。本节将创建一个新代理，并为其分配用于对话的模型。

1. 打开 **Microsoft Foundry Toolkit** 从 <strong>活动栏</strong>.
1. 在 <strong>工具</strong> 部分中，选择 **代理 (提示) 生成器**. 选择 **代理 (提示) 生成器** 会打开 **代理 (提示) 生成器** 并在新的编辑器选项卡中显示。
1. 单击 **+ 新建代理** 按钮。扩展会通过 <strong>命令面板</strong>.
1. 输入名称 <strong>计算器代理</strong> 并按 **Enter**.
1. 在 **代理 (提示) 生成器**, 中选择你的 **GPT-5.1** Foundry 部署。

### &#45;2&#45; 为代理创建系统提示

代理框架搭建完成后，就该定义它的个性和用途了。本节将使用 <strong>生成系统提示</strong> 功能来描述代理的预期行为——在本例中是计算器代理——并让模型为你编写系统提示。

1. 对于 <strong>提示</strong> 部分，单击 <strong>生成系统提示</strong> 按钮。此按钮会在提示生成器中打开，该生成器利用 AI 为代理生成系统提示。
1. 在 <strong>生成提示</strong> 窗口中，输入以下内容： `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. 单击 <strong>生成</strong> 按钮。右下角会出现通知，确认正在生成系统提示。提示生成完成后，提示会显示在 <strong>系统提示</strong> 字段中，位于 **代理 (提示) 生成器**.
1. 查看 <strong>系统提示</strong> 并在必要时进行修改。

### &#45;3&#45; 创建 MCP 服务器

现在，你已经定义了代理的系统提示，为其行为和回复提供指导，接下来要为代理配备实用功能。本节将创建一个计算器 MCP 服务器，其中包含执行加、减、乘、除运算的工具。该服务器将使代理能够根据自然语言提示执行实时数学运算。

![Visual Studio Code 的 Microsoft Foundry Toolkit 中“计算器代理”界面下半部分的屏幕截图。](../../../../translated_images/zh-CN/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit 提供了用于创建 MCP 服务器的模板。我们将
使用 Python 模板创建计算器 MCP 服务器。

在本地练习中，请将服务器绑定到环回地址。不要在提示中发送敏感
数据或分享凭据；模型提供商会收到这些提示。

<em>注意</em>: Toolkit 目前支持 Python 和 TypeScript MCP 模板。

1. 在 <strong>工具</strong> 部分的 **代理 (提示) 生成器**, 中，单击 **+ MCP 服务器** 按钮。扩展会通过 <strong>命令面板</strong>.
1. 选择 **+ 添加服务器**.
1. 选择 **创建新的 MCP 服务器**.
1. 选择 **python-weather** 作为模板。
1. 选择 <strong>默认文件夹</strong> 以保存 MCP 服务器模板。
1. 输入服务器的以下名称： <strong>计算器</strong>
1. 将打开一个新的 Visual Studio Code 窗口。选择 **是，我信任作者**.
1. 使用终端 (<strong>终端</strong> > <strong>新建终端</strong>)，创建虚拟环境： `python -m venv .venv`
1. 使用终端激活虚拟环境：
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. 打开 **pyproject.toml** 并确保将 `mcp` 依赖项固定为本课程使用的 2&#46;x Python SDK： `"mcp[cli]>=2.3.0,<3"`.
1. 使用终端安装依赖项： `pip install -e .[dev]`
1. 在 <strong>资源管理器</strong> 视图的 <strong>活动栏</strong>, 中展开 **src** 目录并选择 **server.py** 以在编辑器中打开文件。
1. 将 **server.py** 文件中的代码替换为以下内容并保存：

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

1. 打开 **src/\_\_&#95;&#95;init&#95;&#95;\_\_.py**. 在 mcp 2&#46;x 中， `host` 和 `port` 会传递给 `server.run()` 而不是在 `server.settings`上设置。如果模板包含 `server.settings.port = port` 和 `server.settings.host = "127.0.0.1"`，请删除这两行，并更改同一分支中的 `server.run(...)` 调用，使服务器使用 Streamable HTTP 传输 (终结点 `/mcp`) 而非已弃用的 SSE 传输：

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. 打开 **.aitk/mcp.json**. 如果服务器条目使用 `"type": "sse"` 且 URL 以 `/sse`结尾，请修改该条目，使 Agent Builder 连接到 Streamable HTTP 终结点 (保留模板生成的服务器名称和端口):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### &#45;4&#45; 使用计算器 MCP 服务器运行代理

现在代理已经拥有工具，是时候使用这些工具了! 本节将向代理提交提示，以测试并验证代理是否会使用计算器 MCP 服务器中的适当工具。

![Microsoft Foundry Toolkit 中“计算器代理”调用 MCP 计算器工具的屏幕截图。](../../../../translated_images/zh-CN/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

你将在本地计算机上运行计算器 MCP 服务器。 **代理
生成器** 托管一个连接到该服务器的 MCP 客户端。

1. 按 `F5` 以开始调试 MCP 服务器。 **代理 (提示) 生成器** 会在新的编辑器选项卡中打开。服务器状态会显示在终端中。
1. 在 <strong>用户提示</strong> 字段中，位于 **代理 (提示) 生成器**, 中，输入以下提示： `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. 单击 <strong>运行</strong> 按钮以生成代理的回复。
1. 查看代理输出。正确的算术结果是 **$55**.
1. 查看工具调用详情。模型可能会选择不同的工具，也可能在
   不使用工具的情况下作答。一次基于工具的运行可能会按以下步骤进行：
    - 代理选择 <strong>乘法</strong> 和 <strong>减法</strong> 工具。
    - 相应的 `a` 和 `b` 值会分配给 <strong>乘法</strong> 工具。
    - 相应的 `a` 和 `b` 值会分配给 <strong>减法</strong> 工具。
    - 每个工具的响应会显示在相应的 <strong>工具响应</strong>.
    - 模型的最终输出会显示在最终的 <strong>模型响应</strong>.
1. 提交其他提示以进一步测试代理。你可以在 <strong>用户提示</strong> 字段中单击并替换现有提示，以修改该提示。
1. 测试完代理后，可以通过 <strong>终端</strong> 输入 **CTRL/CMD+C** 来停止服务器。

## 故障排除

如果安装依赖项失败，请检查 Python 版本和终端
输出，然后激活虚拟环境后重试。如果代理
无法连接，请检查生成的端口和服务器的终端输出。

## 作业

尝试向你的 **server.py** 文件中添加一个额外的工具条目 (例如：返回一个数的平方根)。提交需要代理使用新工具 (或现有工具)的其他提示。请务必重启服务器以加载新添加的工具。

## 解决方案

[解决方案](./solution/README.md)

## 要点总结

本章要点如下：

- Microsoft Foundry Toolkit 可以使用 MCP 服务器及其工具。
- 你可以向 MCP 服务器添加新工具，扩展代理的功能以满足不断变化的需求。
- Microsoft Foundry Toolkit 包含用于创建自定义工具的 MCP 服务器模板。

## 检查你的理解

向正在运行的服务器添加工具后，应该怎么做？重启
服务器，然后检查宿主是否发现并调用了新工具。

## 其他资源

- [Microsoft Foundry Toolkit 文档](https://aka.ms/AIToolkit/doc)

## 下一步

返回 [学习路径](../README.md#your-learning-path) 以继续
核心课程和安全阶段。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->