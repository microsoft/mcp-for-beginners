# 零售数据库与检索解决方案

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及可选的 **Inspector 2.18.0**.
这是供以下内容共用的可运行应用：
[第 11 模块的全部 13 个实验](../README.md)。请先阅读
[简介](../00-Introduction/README.md)，然后使用本指南进行设置。
每个实验需要 45–90 分钟，不包括设置、下载和资源配置的时间。

## 你将构建的内容

该应用提供只读的健康检查、架构、销售摘要、语义/混合搜索，
以及推荐工具。服务器使用官方的 `MCPServer` 路由器。
客户端会显式发现 `mode="2026-07-28"`。如果未选择商店，
则会使用多轮往返请求 (MRTR)：服务器会请求输入，客户端
再根据响应重试。测试会检查实际 stdio 通信中的已完成结果和需要输入的结果
。

生产环境使用 PostgreSQL/pgvector 和 Microsoft Foundry 中的 Azure OpenAI。
测试仅通过构造函数注入替换这些外部边界。
生产环境没有模拟开关、伪造的向量回退机制或任意 SQL 工具，
也没有未经身份验证的 HTTP 监听器。

## 无需外部服务即可运行

在 PowerShell 中，从仓库根目录执行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

确认 Python 报告的版本为 `3.13.17`。在 macOS/和 Linux 上，请替换为
`.venv/bin/python` 及相应的 shell 语法。

测试依赖包含运行时依赖。所有直接运行时依赖
均已在 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)中锁定版本。测试依赖
还会安装用于 SQL 语法检查的 PostgreSQL 解析器。无需云端登录、
数据库、Docker 守护进程、付费服务或桌面主机。

如果未提供 `TEST_DATABASE_URL` ，会明确跳过一次实时数据库测试。
离线运行成功时不会有失败的测试；但跳过测试并不能验证 RLS。
离线模拟代码仅用于测试，位于 `tests/fakes.py` 和
`tests/stdio_server.py`中；不要将其作为生产服务器启动。

## 配置真实应用

查看 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要，可在本地复制一份，但请注意，
Python 不会自动加载 `.env` 。请通过 shell
或主机提供这些值。切勿提交已填入内容的连接字符串或令牌。

| 设置项 | 含义 |
| --- | --- |
| `DATABASE_URL` | 受限且受密码保护的 asyncpg PostgreSQL DSN；不是配置用的/超级用户登录凭据 |
| `ALLOWED_STORES` | 由受信任的本地操作员选择的逗号分隔商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 可选，直到搜索/数据导入时才需要：不含项目路径的 HTTPS 资源端点 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 与你实际使用的兼容嵌入部署相对应的名称 |
| `EMBEDDING_DIMENSIONS` | `1536`，并与架构和适配器相匹配 |
| `INGEST_DATABASE_URL` | 仅供操作员使用的数据导入 DSN；绝不可提供给 MCP 主机 |
| `TEST_DATABASE_URL` | 选择启用的临时数据库，使用受限的运行时登录凭据进行播种 |

这是一个 **本地 stdio 信任边界**. 不要接受 `ALLOWED_STORES` 来自
工具调用方、客户端元数据或未经验证的 HTTP 标头的内容。对于远程/多用户
服务，请先完成 [额外的授权设计](../02-Security/README.md)
再公开监听器。

## 配置 PostgreSQL

使用一个全新的专用临时数据库，确保已提供 pgvector，并配置适当的
密码、/TLS 和/网络设置。以配置操作员身份，应用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，然后应用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
请按照 [数据库实验](../04-Database/README.md) 中的角色/密码设置步骤操作。

该架构会创建一个仅限 SELECT 的 `mcp_reader` 角色，并对所有租户
表强制启用 RLS。为应用配置一个独立的非所有者登录，并使其继承此角色。切勿
授予其超级用户权限、 `BYPASSRLS`、写入权限或任意创建架构的权限。
启动时会拒绝明显可绕过限制的角色；数据库授权/和所有权仍需经过
操作员审核并在实时环境中验证。

种子数据为合成数据，且总额已知：西雅图雨衣收入为
`"160.00"` ，两件；雷德蒙德园艺手套收入为 `"36.00"` ，三件。
种子脚本不会伪造嵌入向量。

## 使用真实依赖运行

提供 `DATABASE_URL` 和 `ALLOWED_STORES=seattle` 后，运行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在带遮蔽的提示符中输入完整的运行时 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 使用你实际的
密码和主机。按照 PostgreSQL 连接 URI 的要求，对密码中的保留字符进行百分号编码。不要将凭据粘贴到受版本控制的
文件或问题中。
由此设置的环境变量可被此进程及其
子进程读取；请使用可信任的终端，并在完成后清除该变量。
使用
`Remove-Item Env:DATABASE_URL`.

此环境中的 Python 启动 `server.py`，显式
发现工具，并请求西雅图销售报告。服务器本身的主机命令为
，使用此虚拟环境运行。 `python server.py` 服务器会等待 MCP stdio 输入；它不是浏览器 URL。
只有搜索和数据导入需要 Foundry 配置。请使用

搜索实验
[为单独的提供方](../07-Semantic-Search/README.md) 身份授予访问权限，使用
生成真实向量，并比较 `python ingest.py`结果：
语义搜索、/混合搜索和/推荐。更换模型需要重新导入数据，并确保兼容，
而不是混用不同的向量空间。

## 验证真实 PostgreSQL 隔离

将 `TEST_DATABASE_URL` 设置为已完成播种的专用数据库所用的受限运行时登录凭据。然后从
运行 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

首先在上方的遮蔽提示符中设置 `DATABASE_URL` 。实时测试需要
有权访问两个已播种的商店，因此请使用实验 04 中的受限数据库登录凭据，
而不要使用配置用登录凭据。完成实时练习后，清除这两个环境变量。
完成后请清除这两个环境变量。

该测试不会配置/或删除数据库、创建角色，也不会部署任何内容。
它会检查未提供上下文时真实 RLS 的拒绝行为、复用连接时对两个商店的隔离、
并发操作、回滚清理以及对写入的拒绝。未提供 DSN 时，
pytest 会跳过这些检查；模拟无法证明真实的 RLS 行为。

## 你学到的内容

一个连贯的应用就能讲解协议路由、安全的数据库访问、检索
和运维边界，无需重复使用不完整的代码片段。
返回 [课程地图](../README.md) ，或开始阅读
[简介](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->