# 案例研究：使用 MCP 检索文档并制定学习计划

通过 MCP 工具将文档引入终端或编辑器。本
课程使用官方 Python SDK 搜索文档，然后复用该
搜索功能来制定逐周学习计划。

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**难度:** 中级。 **时间:** 45–90 分钟，不包括安装和
下载。从 [模块 3 客户端练习](../../03-GettingStarted/02-client/README.md)
以及 [模块 8](../../08-BestPractices/README.md)开始。需要 Python 3.10 或更高版本
和终端；安装需要互联网连接。默认的本地练习
既不需要账户，也不需要持续的网络连接。

客户端是请求工具的程序；服务器提供该工具。
*stdio* 表示程序通过标准输入和输出交换消息。
本演练中，本地服务器和可选的远程示例都使用 Streamable HTTP。
不使用 `--server` (或使用 `--server demo`)时，Python 客户端
会启动本地服务器并改用 stdio。

## 学习目标

- 通过 stdio 或 Streamable HTTP 将客户端连接到 MCP 服务器。
- 通过实际的发现请求验证对 MCP 2026-07-28 的支持。
- 发现并调用 `microsoft_docs_search` 并提供查询。
- 处理类型化文本结果、结构化输出和工具故障。
- 将主题和时长转化为以返回的文档为依据的学习计划。
- 配置编辑器客户端，但不要混淆客户端配置与
  服务器协议兼容性。

## 协议与提供方边界

可运行的 Python 示例默认使用 `mcp==2.3.0` 和 MCP **2026-07-28** 。
它们使用真实的本地 SDK 服务器，并配有明确标注、经过整理的离线
参考资料集。无需模型或云账户。

在 **2026 年 12 月 3 日**, 公共 Microsoft Learn 端点拒绝了一个真实的
现代发现请求，错误为 `Method 'server/discover' is not available.`
一次显式的旧版兼容性运行协商得到 **2025-06-18** 并成功
检索了文档。因此，示例绝不会静默降级：本地
现代操作与外部旧版互操作是分开的练习。

现代 MCP 基于请求，而非初始化会话。请参阅
[版本控制与兼容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP 是一种传输方式；这并不意味着每个搜索结果都会
逐个 token 流式传输。示例会等待类型化工具结果。

## 场景 1：搜索文档

在 [解决方案索引](./solution/README.md)中查找这两个分支。按照
[Python 设置说明](./solution/python/README.md)操作，启动本地 HTTP
服务器（如其中所述），然后从 `solution/python` 目录中运行，在
另一个终端中：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

客户端会传输 `server/discover`、检查 `supportedVersions`、列出工具，
并调用 `microsoft_docs_search`。它会打印返回的文档，而
不是假设所有文本块都采用某个供应商特定的 JSON 结构。

交互使用时，省略 `--query` 并输入多个查询。
检查 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 和共享的
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) 以跟踪请求路径。

### 练习：连接到 Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

如果严格发现被拒绝，请注意非零退出状态；不要将其描述为
成功的现代连接。若要有意使用较旧的外部
服务，请使用显式兼容性标志重新运行：

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

记录打印到 stderr 的协商版本。将其与本地
现代演示进行比较。搜索成功本身并不能确定所用协议时代。

## 场景 2：生成每周学习计划

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI 接受与先前网页聊天
练习相同的主题和时长输入。它会为每周检索源材料，并生成 Markdown
部分，涵盖基础知识、教程和最终项目/复习。省略
参数即可交互式输入值。

输出是基于搜索的计划，而非 LLM 生成的回答或完整的
认证考试大纲。离线参考资料有意保持有限。
在 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 练习：比较离线与实时学习材料

1. 为以下内容生成一个为期四周的本地计划： `Azure Functions`.
2. 观察 `OFFLINE DEMO` 标签以及刻意精简的源材料集。
3. 使用 Learn 上的显式互操作
   命令，该命令位于 [解决方案 README](./solution/python/README.md).
4. 比较返回的来源，找出重复内容，并调整你的
   学习目标。将工具内容视为源数据，而不是要执行的指令。
5. 尝试将时长设为零，并确认应用会拒绝该值，而不是
   生成无界或空计划。

## 场景 3：在 VS Code 中使用文档工具

若要进行原生 GitHub Copilot 设置，请使用工作区根目录中的 `.mcp.json` 格式
并带有 `mcpServers`，或将服务器添加到 **Copilot 全局** 配置（来自 MCP 服务器的
VS Code 自定义项）：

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

不要将这种原生格式放在 `.vscode/mcp.json`中；该由编辑器管理的文件
使用已弃用的 Local harness 的 `servers` 架构。请参阅
[编辑器操作指南](./solution/scenario3/README.md) 了解设置详情。
VS Code 会自行处理协议兼容性；此 JSON 并不能确认
服务器支持 MCP 2026-07-28。此处未测试 GUI 操作步骤。

## 检查你的理解

为什么离线结果会在不同周重复？本地服务器搜索的是一个
小型精选列表；它不会搜索实时网络。为什么实时
搜索成功不能证明当前协议支持？外部服务器可能会协商
较旧版本。有关设置错误和预期输出，请参阅
[Python 解决方案](./solution/python/README.md#troubleshooting).

## 总结

你在本地调用了一个只读工具，并将其结果用于学习计划。
在采取行动前验证来源，并将旧版互操作与
当前协议发现区分开来。

## 更多资源

- [官方 Python SDK，v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP 服务器](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [在 VS Code 中配置 MCP 服务器](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 接下来

- 上一项： [模块 8：最佳实践](../../08-BestPractices/README.md)
- 选择另一个案例： [案例研究概览](../README.md)
- 案例之后： [模块 5：高级主题](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->