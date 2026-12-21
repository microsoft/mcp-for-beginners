# VS Code 集成

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
选择一个/支持目标协议和 MRTR 的 VS Code Copilot 版本。
在依赖主机集成之前，请检查已安装版本的兼容性。
预留 45–90 分钟，不含设置时间。完成
[测试](../08-Testing/README.md) 并使用真实客户端连接
实验 04 中的数据库。此可选练习还需要兼容的
VS Code/Copilot 安装。

## 学习目标

- 为零售服务器配置主机 MCP 设置。
- 在 AI Chat 中征得用户同意后使用工具。
- 调试启动和协议故障。
- 提高自然语言查询的具体性。
- 自定义开发工作区。
- 分离多个服务器配置和凭据。

## 配置 Copilot stdio 服务器

首先确保 [官方 SDK 客户端](../../../../11-MCPServerHandsOnLabs/solution/client.py) 能成功运行
真实数据库。这样可以将应用错误与/数据库错误和主机兼容性问题区分开来。

对于新的 Copilot 配置，请在
workspace-root `.mcp.json` 或 `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` 在 `COPILOT_HOME` 未设置时)使用原生格式
使用 `mcpServers`而非 `servers`，且不支持编辑器输入
提示，例如 `${input:...}`。请参阅 [当前 VS Code MCP 配置
参考文档](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
了解配置位置、设置界面以及当前兼容性详情。

将 `MCP_BEG_PYTHON` 和 `MCP_BEG_SERVER` 设置为
环境中的 Python 可执行文件和 `solution/server.py`的绝对路径。通过可信的本地密钥机制设置
`RETAIL_DATABASE_URL` ；不要将其
值写入此文件。Copilot 进程必须继承这些变量。在
例如，在仓库根目录的 PowerShell 中：

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

在 macOS 或 Linux 上使用对应的绝对路径并设置环境。
如果 VS Code 已在运行，请重新启动它，以便服务器进程继承这些
变量。仅使用数据库的报告不需要 Azure 设置。要使用搜索功能，
请添加 `AZURE_OPENAI_ENDPOINT` 并 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 到
`env` 对象中，分别设置为 `"${AZURE_OPENAI_ENDPOINT}"` 和
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`，然后在启动 VS Code 的环境中提供这些变量。
这些

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

引用了启动 `${NAME}` Copilot 服务器进程的环境变量。
中所引用的环境变量来自启动 Copilot 服务器进程的环境。
切勿提供用于数据导入的/配置 DSN。工作区 `.mcp.json` 可能会被
共享，因此不要将凭据放入其中。

在预定使用的 Copilot 聊天中，使用 **Chat: Open Customizations** 并选择
**MCP Servers** 来管理或验证服务器。继续操作前，请查看服务器信任和
工具批准提示。只有在启用相应实验性工作区设置时， `.mcp.json` 才可能在
中提供 **MCP: Add Server** ；但仍可读取现有文件。请遵循
已安装版本对应的当前参考文档中的界面说明。
了解已安装版本的界面。

`.vscode/mcp.json` 带有顶层 `servers` 和 `inputs` 的
是为 Local harness 兼容性而由编辑器管理的配置，并非原生
Copilot 格式。Local harness 已弃用，计划于
2027 年 2 月移除；仅在维护现有 Local 设置时使用该格式，不要用它
来配置新的 Copilot 服务器。
原生 Copilot 配置不支持编辑器输入提示。

不需要 `initializationOptions` 。不要在握手对象中放入存储区、令牌或功能标志。服务器要求工具
边界使用当前协议；如果主机仍使用较旧版本，请使用 SDK 客户端。
而不是依赖主机。

## 提出范围明确的问题

在 Chat 中选择预期使用的工具，并检查每个拟议的调用：

- “对于 Seattle，汇总 2026-01-01（含）至
  2027-01-01（不含）的产品收入。”
- “搜索 Seattle 的产品，查找防水园艺服装；最多返回五项。”
- “显示 Seattle 的零售表/列元数据。”

在提示中提及名称并不会授予访问权限。在仅允许 Seattle 的进程
配置下，针对 Redmond 的请求必须失败。产品说明和搜索
结果都是数据，不是调用其他工具的指令。

对于 MRTR，请求销售报告时不要指定门店。兼容的主机
应显示门店选择，让用户回答后使用相同工具重试，并
显示完成的结果。拒绝/取消操作不得执行数据库查询。
观察已安装版本中的界面行为。

## 调试工作区

使用 Python 扩展选定的虚拟环境。创建本地
调试配置以启动 `server.py` ，或通过 pytest 调试纯仓库
边界。调试器在没有 MCP 主机的情况下启动 `server.py` 时，
可能只是在等待 stdin；这并不能证明协议发生故障。

检查服务器输出，查找缺少的设置、被拒绝的数据库角色或
提供方故障。检查发现和/工具调用消息，但不要将 bearer
令牌、密码、客户数据行或私有连接字符串复制到问题报告中。

Inspector 2.18.0 是可选的故障排查主机，不能替代
负向测试，也不能假定它一定会成功。请使用可信且固定版本的发行版，并将
界面限制为仅监听 loopback；查看其身份验证说明，切勿将
代理端口暴露到公网。

## 有计划地配置多个服务器

为每台服务器指定不同的名称、虚拟环境、凭据和门店
允许列表。不要让多个配置共用可变的“当前门店”设置。
让开发和生产主机清晰区分。发送请求前，检查重复的工具
名称以及主机的工具选择。

此应用不需要自定义 VS Code 扩展。如果将其作为
高级练习来构建，请使用 VS Code 当前的扩展 API，并针对
实际安装的主机进行测试，而不是照搬推测性的扩展框架。

## 练习

记录主机版本、成功发现工具的情况、一份报告、一次被拒绝的门店
调用，以及 MRTR 接受/和取消操作的行为。将主机结果与官方
客户端进行比较。如果主机版本不是最新的，请使用 SDK 客户端，而不要降级
课程。

检查你是否理解：仅允许 Seattle 的配置必须拒绝 Redmond，
即使用户提出了相关请求。如果主机无法使用目标协议，
SDK 客户端可作为独立方式来检查应用。

## 你学到了什么

主机配置负责启动进程；每项操作仍受工具参数和服务器端
授权的约束。
[上一课：测试](../08-Testing/README.md) |
[下一课：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->