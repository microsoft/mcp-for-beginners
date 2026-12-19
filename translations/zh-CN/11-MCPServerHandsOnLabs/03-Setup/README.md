# 环境设置

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
该 [解决方案设置](../solution/README.md) 是权威运行手册。
实验预留 45–90 分钟，不包括下载和云资源配置时间。
请先阅读 [安全](../02-Security/README.md) ，并准备好 Python、Git 和一款
编辑器。数据库和 Azure 对离线练习而言均为可选项。

## 学习目标

- 安装并配置开发工具。
- 配置可选提供方练习所需的 Azure 资源。
- 设置 PostgreSQL 和可选容器。
- 使用 MCP 前验证连接。
- 排查配置和依赖故障。
- 了解文件结构和开发工作流。

## 从离线模式开始

从以下位置安装受支持的 CPython 版本：
[Python 下载](https://www.python.org/downloads/release/python-31317/).
使用 Git 和编辑器。在 PowerShell 中，从仓库根目录运行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

确认解释器报告 `3.13.17`。离线测试套件使用仅用于测试的
外部依赖，并使用实际的 MCP SDK。它不需要数据库/云
凭据。若未提供
`TEST_DATABASE_URL`，则预期会跳过实时 RLS 测试；这不代表 RLS 测试通过。

在 macOS/和 Linux 上，使用相同的命令，但将 `.venv/bin/python` 替换为
Windows 可执行文件路径，并使用你所在 shell 的目录/环境语法。
不要通过禁用证书验证来修复软件包下载问题。

## 配置实际数据库

使用安装了 pgvector 的 <strong>专用的一次性</strong> PostgreSQL 数据库。
不同提供方和安装方式所支持的 PostgreSQL 与 pgvector 版本可能不同。请使用
数据库实验
[创建架构、填充初始数据，并](../04-Database/README.md) 创建受限登录账号。传输层安全协议
TLS (可保护应用与数据库服务之间的网络) 流量。
将

复制 `.env.example` 到 `.env` ，作为你自己的配置参考。Python
不会自动加载此文件。通过 shell 或主机的
环境变量/密钥管理机制提供相应值。 `.env` 会被 Git 忽略，并从容器构建上下文中排除。
环境变量是提供给进程的命名值；数据源名称
DSN (是用于标识) 数据库和登录账号的连接字符串。
将

设为受限运行时登录账号的 DSN，并在受信任的进程配置中设置 `DATABASE_URL` 。不要将密码
`ALLOWED_STORES=seattle` 放在命令历史记录或已跟踪的文件中。在 VS Code 中，使用
中的基于提示的配置
，即 [实验 09](../09-VS-Code/README.md).

## 仅在需要时添加 Microsoft Foundry

销售/架构/健康检查工具不需要嵌入模型部署。搜索和
数据导入则需要。请使用组织批准的资源配置流程：

1. 选择预期使用的 Azure 订阅、区域、资源组和预算。
1. 在 Microsoft Foundry 中配置 Azure OpenAI 资源，并部署一个
   支持示例所需 1536 维向量的嵌入模型。
1. 向运行时/数据导入身份授予所需的最低权限，例如
   `Cognitive Services OpenAI User`，并将权限范围限定为该资源。
1. 将 `AZURE_OPENAI_ENDPOINT` 设为资源终结点，并将
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 设为 <strong>你的部署名称</strong>.
1. 使用经批准的 Azure CLI 身份在本地登录，或在经批准的 Azure 环境中使用托管
   身份。

资源终结点不是 Foundry 项目 URL。不要根据示例猜测模型
部署的名称、可用性、令牌限制或费用。
请遵循 [当前的嵌入模型指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
云资源配置和计费调用属于可选练习，不是
默认测试命令的一部分。

## 可选的容器工作流

将 [提供的 Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 作为本地 stdio
打包练习。运行前请阅读 [部署限制](../10-Deployment/README.md)
。离线流程无需安装 Docker、启用虚拟化或部署
云基础设施。

## 逐层排查问题

| 症状 | 检查项 |
| --- | --- |
| SDK 导入错误 | 确认所选解释器以及 `mcp==2.3.0` 该环境中的相应内容。 |
| 缺少环境变量 | 提供可信的 `DATABASE_URL` 以及 `ALLOWED_STORES`；不要添加过于宽松的默认值。 |
| 数据库访问失败 | 分别检查密码、TLS、网络路由、角色成员资格、架构和 pgvector 安装情况。 |
| 报告为空 | 检查合成种子数据、日期和获授权的商店。不要禁用 RLS。 |
| 提供方 401/403 | 检查单独的提供方令牌受众，以及身份在资源范围内的角色。 |
| 提供方 404 | 检查资源终结点和实际部署名称。 |
| 向量维度错误 | 确保架构、数据导入向量、查询向量和部署配置一致。更换模型后重新导入数据。 |
| 主机使用旧协议 | 更新主机或使用官方客户端；不要让此示例改回握手方式。 |

## 练习

在全新的虚拟环境中运行离线流程。记录解释器、
SDK 版本、命令结果和明确标记的跳过项。然后决定是否要
配置外部服务；将这些结果与离线证据分开记录。

检查结果：pytest 应在没有失败的情况下结束。若没有
`TEST_DATABASE_URL`，实时数据库测试会被跳过；该跳过并不能证明
PostgreSQL 隔离机制有效。

## 你学到的内容

有效的环境设置应从可复现的本地检查开始，而不是从云部署开始。
[上一节：安全](../02-Security/README.md) |
[下一节：数据库设计](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->