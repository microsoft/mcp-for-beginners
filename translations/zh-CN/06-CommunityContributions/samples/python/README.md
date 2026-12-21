# 本地 CSV 贡献示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**难度:** 中级。 **预计用时:** 45–90 分钟，不包括环境设置和
依赖项下载。

本课程编写的服务器使用官方 Python SDK，演示
一种实用的贡献方式，无需数据库、模型、API 密钥或网络服务。
它使用 `mcp==2.3.0` 和 CPython `3.13.17`。SDK 要求的最低 Python 版本
为 3.10；此示例尚未在其他运行时上经过全面验证。

## 你将要做什么

运行一个客户端，由它启动本地服务器、发现服务器的工具，并请它
汇总、筛选和转换 CSV (逗号分隔值) 文本。然后更改
客户端的筛选条件，并预测结果。你需要具备基本的 Python、JSON、
终端和 MCP 工具调用知识，可参考
[社区课程](../../README.md).

你需要本仓库的本地副本、CPython `3.13.17`、终端，
以及安装固定版本软件包所需的网络访问权限。无需帐户或 API 密钥。
请使用合成数据：不要将个人或机密 CSV 数据放入示例代码、公开议题
或日志中。

## 设置并运行

在仓库根目录中进入示例目录，并创建一个隔离的
Python 环境。安装软件包需要网络访问权限；运行此示例则不需要。
。

在 Windows PowerShell 中，所选 CPython 位于 `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

在 macOS 或 Linux 上：

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

继续之前请检查版本输出。测试和客户端已在
Linux 上使用 CPython `3.13.17`运行。macOS 和 Windows 上全新虚拟环境的具体步骤以及
CPython `3.13.17` 尚未经过 <strong>验证</strong> ，因为尚未实际运行过。在 Windows 上使用 CPython
时 `3.13.14`，曾间歇性地遇到工具发现和
关闭超时；这不一定表示设置有误。
如果只用于运行，请改为安装 `requirements.txt` ；测试命令
则需要 `requirements-test.txt`.

。客户端会使用同一个解释器启动 `csv_server.py` ，发送实际的
`server/discover`，检查并采用其结果，列出工具，并调用全部
三项操作。它固定使用较新的修订版，不会回退到
旧版初始化握手。错误会向上传播，而不会被打印成成功结果。服务器只将协议消息写入标准输出；
SDK 诊断信息则写入标准错误。
。

JSON 输出包含 `protocol: "2026-07-28"`，一个名为
`csv_processor`的工具，以及包含 `rowCount: 2`的摘要；筛选结果会返回
纽约的 Grace，并包含两条转换后的记录。 `supported_versions` 是实际的
服务器公布的列表，而不是硬编码假定其仅支持一个修订版。
。

## 尝试其他筛选条件

1. 在文本编辑器中 `client.py` 打开文件。找到 `filter_value="York"` 并将其更改为
   `York` 。保存文件。 `London`。
2. 在示例目录中，使用同一个解释器重新运行客户端：
   `.\.venv\Scripts\python.exe client.py` 在 PowerShell 中，或
   `.venv/bin/python client.py` 在 macOS/和 Linux 上。
3. 在 `results.filter`中，预期 `filteredRowCount` 将为 `1` ，并且 `data` 将
   包含伦敦的 Ada，而不是纽约的 Grace。摘要和
   转换结果仍会包含两条记录。
4. 将 `London` 改回 `York` 并保存。重新运行客户端和测试，以
   还原并验证原始示例。

为什么筛选结果匹配了伦敦？这是因为它会检查筛选值是否作为区分大小写的字面子字符串出现在
字段中。 `city` 。

## 故障排除

- **Python 版本不匹配或找不到命令:** 安装 CPython
  `3.13.17` 并确保终端的路径中包含带版本号的解释器。
  使用该解释器重新创建虚拟环境。
- **软件包安装失败:** 请检查网络访问权限，并从此目录重新运行安装
  命令。测试所需的软件包也会安装 SDK。
- **`No module named mcp` 或 `pytest`:** 使用虚拟环境中的 Python
  ，并在该环境中安装 `requirements-test.txt` 。
- **`server/discover` 超时:** 请确认虚拟环境使用了
  文档指定的 Python 版本和依赖项，然后重试。客户端最多等待十秒以获取响应；服务器启动较慢时可能会超过此限制。
  。
- **出现有关 CSV 标头或行宽的错误:** 请提供非空且不重复的标头
  ，并确保每行的字段数量相同。请参阅下方的限制。
- **更改筛选条件后客户端或测试失败:** 请将 `York` 恢复到
  `client.py`；文档所述的客户端测试要求使用原始示例。

## 工具约定

所有调用都需要 `csv_data` (CSV 文本) 以及 `operation`.

| 操作 | 其他参数 | 结构化结果 |
| --- | --- | --- |
| `summary` | 无 | 列、计数和前五条示例行 |
| `filter` | `filter_column`, `filter_value` | 计数和匹配的记录 |
| `convert` | 无 | `columns`, `rowCount`，即 `data` |

中的所有行。摘要字段包括 `columns`, `columnCount`, `rowCount`和 `sampleRows`.
。筛选字段包括 `originalRowCount`, `filteredRowCount`和 `data`.

。 <strong>字面子字符串</strong> 匹配，而不是正则表达式。
空筛选值会匹配所有行。对其他操作传入筛选参数会导致错误。转换会将值保留为字符串，
包括诸如
这样的标识符。只有标头的 CSV 也是有效输入，并会返回 `"001"`无数据行。
。

服务器最多接受 16,384 个 UTF-8 字节、100 条数据行和 32 列。
标头必须非空且不重复，并且每条记录的字段数必须与标头
宽度一致。支持带引号的逗号和换行符。不含字段的空记录会因宽度不匹配而被拒绝。缺少输入、不支持的操作、CSV 格式错误以及超出限制，都会产生可见的工具错误结果。
。
。

服务器不接受 URL，不打开文件，不计算公式，也不推断
数值数据类型。转换会返回与 JSON 兼容的记录；它不会
导出电子表格。这些是应用层限制，而非传输层的
消息大小或速率限制。主机仍应限制传入消息、并发数和进程的总资源。此本地练习不
演示远程 HTTP 部署、身份验证、注册表发布
或主机 UI 集成。
。

## 测试

`python -m pytest -q` 会通过真实的子进程标准输入/输出，
而非模拟传输，来测试已安装的官方 SDK。测试涵盖工具发现、生成的输入
架构、全部三项操作、字面筛选、带引号的字段、保留字符串值、
空结果、格式错误的输入、精确限制及超限情况，以及文档所述的客户端。原始
线路测试会验证新版元数据、完整结果封套以及对不支持版本的拒绝，
且不会发送
。 `initialize`.

这些 Python 源文件无需编译/或构建步骤。安装、
导入、测试以及端到端客户端运行才是相关的可执行
检查；这并非打包发行版构建。

## 参考资料

CSV 行为是课程代码，并非 MCP 内置标准库的一部分。
若要了解此处使用的 SDK API，请参阅：

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、基于类型生成的架构以及官方软件包名称。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  工具注册和标准输入/输出服务。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` ，用于显示应用程序错误。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  固定版本的客户端模式和类型化发现/列表/调用结果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` 和 `adopt`.

协议参考：
[MCP 版本控制与兼容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 要点

客户端会发现本地工具，并使用 CSV 文本调用它。服务器会
返回结构化结果、保留字符串并拒绝无效输入。

## 接下来

返回 [社区课程](../../README.md)，或继续学习
[早期采用经验](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->