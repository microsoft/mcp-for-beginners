# 使用 MCP 搜索文档并制定学习计划

使用官方 MCP Python SDK 搜索文档并制定
逐周学习计划。默认情况下，两个命令行场景都连接到真实的本地
MCP 服务器，安装后无需凭据或网络访问。
相同的客户端也支持远程 Streamable HTTP 端点。

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此解决方案支持 [文档案例](../../README.md)，这是一项
中级练习，预计耗时 45–90 分钟，不包括设置时间。请先完成
以下 [客户端入门教程](../../../../03-GettingStarted/02-client/README.md)
。客户端发起搜索请求；本地服务器提供一小组
精选参考资料。下面的演练使用 Streamable HTTP 连接到
本地服务器，使用 `--server`。如果不使用 `--server` (或使用
`--server demo`)，客户端则会启动本地服务器并通过
标准输入和输出 (stdio) 进行通信。

## 先决条件与安装

使用 Python 3.10 或更高版本。本示例使用 Python 3.13.17 和
`mcp==2.3.0`进行了测试。在此目录中执行：

```shell
python -m venv .venv
```

激活环境：

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

无需 Azure OpenAI 模型、Azure 凭据或付费部署。

## 启动离线服务器

在此目录中，于已激活环境的终端中启动监听环回地址的演示服务器：

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

在练习期间保持服务器运行，并在同一目录下的
第二个已激活环境的终端中运行下面的客户端命令。完成后按 Ctrl+C
停止服务器。环回地址仅接受来自本机的连接；此演示
没有身份验证，不适用于生产部署。

## 场景 1：搜索文档

运行交互式搜索：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

输入 `Azure Functions`, `Key Vault`或 `MCP`；输入 `exit` 或 `quit` 以停止。
要执行可复现的单次查询：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

该 `demo_server.py` 服务器通过 `microsoft_docs_search` 提供
`MCPServer`工具。它搜索一小组精选参考资料，并将
每条响应标记为 `OFFLINE DEMO`；它不会假装检索实时 Learn 内容。
如果主题不匹配，将明确显示“没有匹配的本地参考资料”消息。
对于单次查询命令，预期会看到 `MCP 2026-07-28: server discovery verified.`
以及一个包含 Azure Functions 概述 URL 的 `OFFLINE DEMO` 结果。

## 场景 2：生成学习计划

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

省略参数即可交互式输入主题和时长。时长
限定为 1–12 周，以限制远程请求。客户端会搜索
第 1 周的基础知识、中间几周的教程，以及/项目复习内容，用于
最后一周。为期一周的计划从基础知识开始。

输出中每周有一个章节，并包含工具返回的文档内容，
包括所有来源 URL。这是一个基于搜索的确定性计划， <strong>不是</strong>
LLM 生成的答案，也不是经过验证的认证考试大纲。不同周的结果可能
有所重叠；离线演示刻意只提供少量参考资料。请查看
来源，并根据自己的学习目标调整练习。
对于上述命令，请检查是否有 `# Study plan: Azure Functions` 以及从
`## Week 1` 到 `## Week 4`的章节。连接前会拒绝零周的值。

## 故障排除

- **`No module named mcp`:** 激活虚拟环境，并使用相同的
  可执行文件重新运行上面的 `python` 安装命令。
- **PowerShell 阻止激活:** 在上面的安装命令以及服务器
  和客户端命令中，使用 `-m pip` 直接运行虚拟环境的解释器，
  将 `python` 替换为 `.\.venv\Scripts\python.exe`.
- **没有匹配的本地参考资料:** 尝试 `Azure Functions`, `Key Vault`或 `MCP`.
  离线演示不会搜索任意主题。
- **远程发现失败:** 检查 URL 和提供方支持的修订版本。
  仅在有意连接较旧端点时使用 `--legacy-server` ；这并不能
  证明其支持当前协议。
- **缺少搜索工具:** 确认所选服务器提供
  `microsoft_docs_search`；并非所有 MCP 服务器都提供该工具。
- **本地 stdio 发现超时:** 在一套使用 Python 3.13.14 和
  `mcp==2.3.0`的 Windows 环境中，默认演示在 `server/discover` 期间
  超时。在 PowerShell 中设置 `$env:PYTHONUNBUFFERED = "1"` 后，
  该环境中的部分 stdio 调用得以成功，但并未消除所有
  超时。如果调用仍然失败，请改用 [环回 HTTP 服务器](#start-the-offline-server) 。
  其他配置下的结果可能不同。

## 现代远程服务器

使用以下命令选择自己的现代端点： `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

上面的 [离线服务器](#start-the-offline-server) 就是一个示例。请保持其
绑定到环回地址；它没有身份验证。

客户端明确使用 **MCP 2026-07-28** 。它发送 `server/discover`,
，验证服务器的 `supportedVersions`，采用该结果，列出工具，
然后调用 `microsoft_docs_search`。仅靠 SDK 的日期模式就可能在本地启动发现，
因此在检查服务器时，明确的 `send_discover` 很重要。
现代协议中没有 `initialize` 握手。SDK 提供每次请求的元数据
和 HTTP 路由标头，包括 `Mcp-Method` 以及用于工具调用的 `Mcp-Name` 。

发现请求被拒绝时，进程会以非零退出码结束。客户端绝不会
自动降级。文本内容不会被假定为 JSON；仅含结构化内容的
结果会被序列化，而工具错误、空结果和不支持的非文本
内容会明确导致失败，而不会被当作成功生成的学习计划。

## Microsoft Learn：显式旧版互操作性

在 **2026 年 12 月 3 日**, ，对
`https://learn.microsoft.com/api/mcp` 发出的真实 SDK 请求返回了
`Method 'server/discover' is not available.` 。实时搜索和为期两周的计划
仅在明确启用旧版互操作性并协商为以下版本时才成功： **2025-06-18**.
这并不能证明外部服务支持 MCP 2026-07-28。

以下 [12 月 5 日的通信观测记录](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
保留了现代发现错误以及单独的旧版握手/目录
列表。它们再次观测到 2025-06-18，但没有调用任何工具。这些带日期的
记录是对 12 月 3 日观测结果的补充，而非替代。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

这些都是只读网络调用。 `--legacy-server` 会将实际协商的
修订版本输出到 stderr，并要求明确选择端点。仅在
打算测试较旧的外部服务器时使用它，不要用它来证明对现代协议的支持。
提供方升级后，请移除该标志并重新运行严格发现检查。
这些 Learn 查询不需要 API 密钥或 Azure 账户。

## 可复现的离线验证

安装本示例的依赖后，在仓库根目录中执行：

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

测试会启动真实的 `MCPServer` 实例，使用已安装的 `Client`，并
仅注入文档提供方的输出。HTTP 测试会检查实际
通过环回地址发送的请求：发现、工具列出/与调用、版本元数据、
`Mcp-Method`, `Mcp-Name`，以及是否不存在初始化握手或会话
标头。测试还会验证 CLI 子进程、默认 stdio 模式、每周
内容、输入限制和错误传播。它们不会连接云服务。

离线测试不能证明 VS Code、需要身份验证的提供方或
第三方云部署支持目标修订版本。

## 场景 3：编辑器内文档

有关 Copilot 原生设置，请参阅 `mcpServers` 示例，位于
[编辑器内演练](../scenario3/README.md)中。随附的
[配置文件](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 使用编辑器管理的 `servers`
格式，仅用于兼容现有的 Local harness；不要将其用作原生
工作区根目录下的 `.mcp.json`。VS Code 自行处理协议兼容性，因此
仅凭该配置无法确认是否支持目标修订版本。

## 参考资料

- [v2.3.0 版本的官方 Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [客户端实现](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [会话发现实现](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP 服务器](https://github.com/MicrosoftDocs/mcp)

## 后续步骤

返回 [案例研究](../../README.md#check-your-understanding) ，比较
本地和远程搜索，或尝试可选的 [VS Code 分支](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->