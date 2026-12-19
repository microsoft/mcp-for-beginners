# 构建 Web 搜索 MCP 服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和 `mcp` **2.3.0**. 查找模块中 `httpx`, `pydantic`,
以及 `python-dotenv` 版本 [固定的依赖项](../../../../05-AdvancedTopics/requirements.txt).

**阶段 5 · 高级 · 预计 60–120 分钟**, 不包括环境设置、下载
和云端配置。完成 [模块 09](../../09-CaseStudy/README.md).
实时练习还需要 SerpAPI 帐户和密钥；如果没有，请使用下面的模拟
测试。
MIME 类型用于标识未来工具获取页面时的内容格式。

## 学习目标

- 集成外部 API，且不向模型暴露其凭据。
- 提供网页、新闻、商品和答案证据工具。
- 返回包含来源 URL 和可用时间戳的结构化结果。
- 将提供商故障作为工具错误呈现，包括速率限制。
- 运行自动化客户端和交互式官方 SDK 客户端。

## 架构

该 [客户端](../../../../05-AdvancedTopics/web-search-mcp/client.py) 通过 stdio 启动 [服务器](../../../../05-AdvancedTopics/web-search-mcp/server.py) 。
`Client(..., mode="2026-07-28")` 采用现代化的发现机制和按请求
元数据，而非初始化握手。 `SearchProvider` 维护一个池化的
HTTP 连接，并从一个固定的 HTTPS 端点读取 SerpAPI 数据。

| 工具 | 输入 | 证据 |
| --- | --- | --- |
| `general_search` | `query`，可选 `num_results` | 自然搜索结果 |
| `news_search` | `query`，可选 `num_results` | 新闻和日期 |
| `product_search` | `query`，可选 `num_results` | 价格和评分 |
| `qna` | `question` | 答案证据或自然搜索摘要 |

工具最多接受 500 个查询字符和 1–10 条结果。查询为空或仅包含空白字符时
会失败。成功但无结果的搜索与提供商错误并不相同。
搜索结果并非证据：应交叉核实声明，并在传递给模型时保留
引文。

## 设置与运行

在 `05-AdvancedTopics`中创建虚拟环境并安装依赖项：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

从自己的帐户获取 SerpAPI 密钥。创建一个未跟踪的
`05-AdvancedTopics/web-search-mcp/.env` 文件，在其中添加此项，并将
占位符替换为你的密钥：

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

服务器启动时会加载此文件。不要提交该文件、不要将密钥放入笔记本，
也不要将它作为工具参数传递。实时请求可能会消耗提供商配额或产生
费用。

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

客户端会启动自己的子进程；不要在另一个终端中再启动一个服务器。
若要配置其他 MCP 主机，请使用环境中的 Python 可执行文件以及
的绝对路径作为 stdio 命令。缺少凭据时 `server.py` 会明确地导致启动失败。仅为测试导入服务器工厂时，
服务器并不要求提供密钥。
其工厂函数。

自动化客户端会打印所选协议、工具名称以及每次搜索的
结构化结果。在交互模式下，输入列出的工具名称，
然后输入查询；提交空白工具名称即可退出。如果启动时提示缺少密钥，
请将 `SERPAPI_KEY` 放入一个未跟踪的
`05-AdvancedTopics/web-search-mcp/.env` 文件中，然后再启动客户端；
当前客户端不会从终端转发该变量。
提供商返回的结果会有所不同；发生提供商故障时会报告故障，而不是
用示例结果替代。

## 当前协议功能

除了四种工具外，服务器还会发布 `search://readme` 资源
和 `research_plan` 提示。SDK 会提供架构、 `resultType`以及
缓存提示。资源 URI 用于描述内容；它们不会授权访问。
发现/列表响应在同一进程中保持稳定。

服务器不会使用已弃用的 Roots、Sampling 或 Logging。标准
Python 日志会写入 stderr，为 MCP 帧保留 stdout。它不会发送
`logging/setLevel` 或建立 MCP 会话。

## 错误处理与安全

提供商超时、HTTP 故障、格式错误的 JSON 以及提供商级错误都会
引发 `ToolError`。客户端会检查 `is_error` ，并在工具调用失败时以失败状态退出，
而不会把错误当作成功答案打印出来。429 响应会显示出来；此示例有意不重试收费请求。
只有在确定配额和幂等性方面的处理方式后，才添加有界且考虑提供商特性的退避机制。
考虑配额和
幂等性。

SerpAPI 要求在发出的查询字符串中包含密钥。因此，应用程序
绝不会记录完整 URL、原始 HTTP 异常或提供商错误响应正文。
配置基础设施访问日志时，也要遵循相同的脱敏规则。只有
安全的状态信息会传递给调用者。

返回的摘要、标题和 URL 都是不可信数据。不要遵循其中嵌入的
指令，不要下载任意 URL，也不要执行搜索结果中的文本。
未来若添加获取功能的工具，应防范重定向、私有地址、
元数据端点和 DNS 重绑定。

## 无需 SerpAPI 即可测试

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

测试使用官方 SDK 连接真实服务器实例，并模拟
提供商 HTTP 传输。它们会测试全部四种工具、一个资源、一个提示、
验证、提供商故障和脱敏。生产环境中没有
模拟回退机制。这些模拟测试不会测试 SerpAPI 实时请求；此类请求
需要凭据。

## 实践

添加提供商支持的新鲜度筛选条件，并使用模拟传输测试其发出的
参数。比较两个来源，保留它们的
URL 和日期，并说明搜索时间与发布日期之间的区别。
不要根据结果的位置推断其新鲜度。

## 检查与回顾

搜索结果的位置能证明其中的信息是最新的吗？不能。
请分别核查来源和发布日期。将提供商密钥
保留在工具参数之外，并将返回的摘要视为不可信数据。

## 接下来

**上一节:** [安全](../mcp-security/README.md) ·
**下一节:** [实时流式传输](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->