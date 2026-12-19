# 验证证据

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

验证日期： **2026-12-03 UTC**. 环境：Windows x64，隔离环境
**CPython 3.13.17** 虚拟环境中，官方 **mcp 2.3.0**.

## 复现检查

在 `11-MCPServerHandsOnLabs/solution`中，使用：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

虚拟环境使用选定的 CPython 3.13.17 解释器创建。
依赖项通过常规 pip 和证书验证成功安装；
此前 uv 的软件包下载 TLS 握手失败。
未使用全局软件包或绕过 TLS 的标志。

## 观察到的证据

| 检查项 | 结果与边界 |
| --- | --- |
| 恢复依赖项 | 在新的隔离环境中使用固定版本的 requirements 成功 |
| 默认 pytest 测试套件 | 通过： **39 项通过，1 项跳过**, 并将警告视为错误 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；不再有 SDK 弃用警告 |
| 依赖项一致性 | 通过： `python -m pip check` 报告未发现损坏的依赖项 |
| Python 编译 | 通过：运行时源代码和测试均可编译 |
| Markdown lint | 通过：markdownlint-cli2 0.24.2，17 个 Markdown 文件，零问题；长表格/代码行由模块的作用域配置豁免 |
| PowerShell 示例 | 通过：所有 PowerShell 代码围栏均由原生 PowerShell 解析器解析；仅仅因为外部命令可以解析，并不会执行它们 |
| 官方 SDK 工具路由 | 通过：涵盖全部五种工具、两种搜索模式、验证、拒绝存储、取消和依赖错误场景；显式线路发现会验证/采用服务器响应并断言所选版本 |
| Stdio JSON-RPC | 通过：发现、必需的结果类型、不支持的版本错误 `-32022`、缺少资源错误 `-32602`、MRTR、在 stderr 上记录操作日志，以及即使提供 `logLevel` 也不会发送协议日志通知 |
| 数据库边界 | 通过，使用注入的连接池：事务级租户上下文、绑定的 SQL 值、回滚/出错和取消时释放资源 |
| 提供方边界 | 通过，使用真实 HTTP 客户端和注入的传输：部署、范围、请求正文、向量验证以及经脱敏的失败信息 |
| 文档示例 | Python 源代码摘录和 SQL/配置语法/形状检查在默认 pytest 测试套件中运行；这些检查不代表执行了外部服务 |
| Inspector 2.17.0 | 通过：现代 `tools/list` 和 `tools/call` 针对真实 stdio 应用程序中的全部五种工具/路由器，并使用仅供测试的外部依赖项 |

Inspector 从官方 2.17.0 版本的源代码构建，
`2069a1a4d8c777360621f4c90c04017012bd5fae`使用 Node.js **26.14.0**.
这是 **从源代码构建的互操作性证据，**, 并非声称已安装
已发布的 npm 工件。CLI 调用使用了应用程序的 Python
解释器和
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，并且
`--connect-timeout 15000`。随后使用 `--method tools/call`,
其 `--tool-name`调用了各个工具，并进行了显式 `--tool-args-json`.

SDK 将其日志通知辅助函数标记为已弃用 (SEP-2577)。该
应用程序不再调用它：报告工具通过 Python 的
模块将经过净化的行数记录到 stderr。此更改之前，测试套件 `logging` 会通过辅助函数调用
发出四条 `MCPDeprecationWarning` 消息；现在将警告视为错误，测试也能顺利通过。stdio 线路测试会断言，即使请求提供了
，也不会发送
，并且会显示 stderr 行，而且不存在 `notifications/message` 即使请求提供了
`io.modelcontextprotocol/logLevel`，也会显示 stderr 行，并且不存在
持久的日志级别更改。

### 2026-12-04 日志更改重新验证

测试套件于 2026-12-04 UTC 使用 CPython 3.13.17 和固定版本重新运行，
`mcp 2.3.0`. `httpx2` 解析为 **2.16.2** 而非固定版本
**2.17.0**: 可访问的软件包索引最高只提供 2.16.2，而 PyPI 文件
主机从该机器发起的 TLS 握手失败。 `mcp 2.3.0` 只要求
`httpx2>=2.10.0`，但此处 **2.17.0 固定版本尚未验证** 。未使用
绕过 TLS 的标志或全局安装。Inspector <strong>没有</strong> 为此次日志更改重新运行
；上文的 Inspector 证据早于该更改。

## 固定模式下的发现回归

SDK 2.3.0 会预加载合成发现结果，针对 `Client(mode="2026-07-28")`;
`session.discover()` 时可以直接返回该结果，而无需发送请求。示例和
协议测试现在会调用 `send_discover("2026-07-28")`，验证原始响应
是否为 `DiscoverResult`，采用该响应并检查 `session.protocol_version`.

新的示例入口回归测试在原始客户端上失败：
测试发现没有发出发现请求。使用修正后的客户端，通过
真实 SDK 路由后，测试通过。针对协议、stdio 和文档的重点检查结果为
**24 项通过** (当时有四条 SDK 日志辅助函数警告，这些警告现已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

完整测试套件已重新运行，结果如上。此前的 Inspector 证据
仍然独立；此次 Python 客户端修正未重新运行 Inspector。

## 明确标记为未验证

- **实时 PostgreSQL/pgvector/RLS:** 未配置带种子数据的测试数据库。
  `test_live_database.py` 明确跳过，不会 `TEST_DATABASE_URL`.
  不会将模拟对象和 SQL 解析器结果视为 RLS 证明。
- **Foundry:** 没有实时终结点、部署或 Azure 凭据；真实数据导入、
  提供方授权、相似度质量、延迟和配额行为均未验证。
- **VS Code:** 没有桌面交互或针对确切宿主版本的互操作性测试。
- **容器:** 未运行 Docker 构建/或基础映像/平台验证。
- **云:** 没有 Azure 部署、HTTP 授权服务器/网关测试、
  PostgreSQL 高可用/故障转移、Application Insights 接收验证或云成本测量。
- **负载/备份:** 没有生产规模的基准测试或实时备份/还原测试。

这些是具有明确前置条件的外部验收工作，而不是
让可运行的 MCP 应用继续使用旧版协议的理由。
[课程/源代码映射](../README.md) 区分了实现工作与引导式
运维工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->