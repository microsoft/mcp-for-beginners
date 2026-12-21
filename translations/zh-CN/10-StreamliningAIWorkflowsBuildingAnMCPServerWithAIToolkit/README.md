# 使用 Microsoft Foundry Toolkit 构建 MCP 工作流

上一课： [模块 07：早期采用经验](../07-LessonsfromEarlyAdoption/README.md).
将 MCP 概念应用于浏览器代理、天气服务器以及
经过授权的 Git/编辑器工作流。
本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这是面向初学者路径的 <strong>中级</strong> 扩展课程。请先完成
关于 MCP 客户端、服务器和工具的前置课程。每个实验约需
**45–90 分钟**, 不包括软件设置、下载以及任何云资源
的配置。这些实验循序渐进；Inspector 页面是
实验 2–4 使用的可选参考资料。

一个 <strong>代理</strong> 是使用模型和工具来执行
任务的应用程序。 <strong>主机</strong> 运行代理，MCP <strong>客户端</strong> 将其连接到
**服务器，**, 而服务器会提供工具等功能。工具执行
操作；资源提供数据；提示提供可重复使用的消息
模板。 <strong>部署</strong> 是模型提供商为模型实例指定的名称。
例如，浏览器实验中的 Python 代理是主机， `mcp.Client` 是
客户端，而浏览器适配器是服务器。
**stdio** 通过标准输入和标准输出连接本地客户端与服务器。
Streamable HTTP 则使用 HTTP 请求； `127.0.0.1` 是当前
计算机的环回地址，而不是公共网络地址。

## 学习路径

| 实验 | 你将学到什么 | 可运行示例 |
| --- | --- | --- |
| [1：探索模型和代理](lab1/README.md) | 比较部署、设计提示，并识别主机/客户端/服务器边界 | 此仅使用 UI 的练习不涉及 MCP 服务器 |
| [2：连接浏览器代理](lab2/README.md) | 发现工具、自动化 Chromium，并将工具调用转换为模型提供商可用的形式 | [浏览器适配器和代理](lab2/code/README.md) |
| [3：构建天气服务器](lab3/README.md) | 发布类型化工具、资源和提示；调试 stdio 和 HTTP | [天气示例](lab3/code/weather_mcp/README.md) |
| [4：自动化开发工作流](lab4/README.md) | 授权 GitHub 克隆和启动编辑器；在不产生外部写入的情况下进行测试 | [Git/编辑器示例](lab4/code/github_mcp_server/README.md) |

原始 [研讨会视频](https://youtu.be/r34Csn3rkeQ) 和屏幕截图
早于本次迁移。请使用仓库中已有的代码和命令，而不要
尝试还原旧版 Toolkit 模板文件。

## 版本和前置条件

可复现的基准版本为 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 以及可选的 Inspector **2.18.0** 和 Node.js **26.14.0 LTS**.
模型提供商和浏览器库的固定版本是经过测试可用的版本，
并不表示它们是最新发布的软件包。

请先安装 Python 和 Git。若要进行可视化练习，请安装 VS Code、
Python 和 Python Debugger 扩展，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 为可选项。默认的浏览器和
天气/流程及自动化测试都不需要 Azure 资源或凭据。

**Microsoft Foundry** 是当前的产品名称。Toolkit UI 标签和
提供商可用性取决于扩展版本和帐户。模型
部署名称属于你的资源；不要用旧屏幕截图中的模型名称替代。可选代理使用
Azure OpenAI in Microsoft Foundry Models 的 v1 API
[Azure OpenAI in Microsoft Foundry Models 的 v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
通过 `/openai/v1/`，而不是已停用的 GitHub Models 端点或过时的预览版 API。

## 安装并测试完整模块

在此目录中运行这些 PowerShell 命令。较短的虚拟环境
路径可避免触及 Windows 的旧版最大路径长度限制 `pywin32` 依赖项。
请使用新环境，而不要复用其他项目的解释器。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

测试应有非零数量且全部通过。代理默认运行时会启动
Chromium，导航到捆绑页面，并输出 `resultType: "complete"` ，其值为
`structuredContent.title` 。它不会调用模型。 `MCP browser lesson`。它不会调用模型。
在 macOS/和 Linux 上，请使用 `python3`，使用较短的路径，例如 `/tmp/mcp10-env`，并使用该
环境的 `bin/python`；Playwright 的 Linux 系统前置依赖可能需要
`python -m playwright install --with-deps chromium`.

已提交的锁文件记录了精确的依赖版本和哈希值。也可以不使用 pip，改为
安装 uv， **0.13.10** 然后运行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

这些是直接运行源代码的课程，并非已安装的 Python 发行版。如果
软件包托管站点无法访问，请使用获准的镜像源或解决 TLS
问题；不要禁用证书验证。请参阅
[Inspector 设置](inspector/README.md) 了解可选的源码构建方式。

### 更改依赖项

保持 `pyproject.toml`, `uv.lock`、 `requirements.lock` 保持同步。进行
有意的依赖项变更后，请使用文档指定的 uv 版本，从此目录重新生成
两个锁文件：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

必要时更新上方的版本基准。示例验证工作流
会检查清单是否与 `uv.lock` 一致，并检查带哈希校验的
requirements 是否与冻结导出相符。随后，它会在各自独立的干净环境中测试文档所述的两种安装
方式，包括本地 HTTP 客户端/服务器
测试以及浏览器代理默认的本地页面流程。这些检查不会
验证可选的实时模型访问、Azure 登录或对外部 GitHub 的写入。

## 了解连接方式

在这些示例中，发现机制让客户端了解服务器的身份、
支持的版本和功能。客户端使用
`Client(..., mode="2026-07-28")` 然后
`client.session.send_discover("2026-07-28")`，验证类型化响应，
并采用该响应。这会绕过由显式版本模式填充的合成发现缓存。
它会检查所公布的版本，且绝不会
回退到 `initialize`。SDK 2.3.0 支持每个请求的版本、客户端功能，
以及身份元数据、HTTP `Mcp-Method`/`Mcp-Name` 标头、服务器身份、
缓存提示，以及 `resultType`。每个 HTTP 请求都是自包含的；这些
示例不使用 `Mcp-Session-Id`、可恢复的 SSE 或隐式连接状态。

这些测试会调用 SDK 中处理工具、资源和提示的路由。测试使用
模拟天气、临时本地 Git 仓库、捕获的编辑器调用，
以及模拟的提供商响应。它们不会创建 GitHub
仓库、打开编辑器、部署到 Azure 或产生模型费用。

## 安全地连接和部署

桌面工具优先使用 stdio。HTTP 仅绑定到 `127.0.0.1`；其 Host/Origin
允许列表已启用。托管在云端的代理无法访问本地环回
地址。这些实验中的 HTTP 服务器没有身份验证，不是生产
服务。不要通过公共隧道暴露它们，也不要将绑定地址
改为 `0.0.0.0` 来图省事。

对于生产环境，请实现 TLS、使用受众绑定令牌进行 MCP 授权、
按用户设置工具权限、明确配置来源允许列表、设置配额和超时，
并使用隔离的工作进程。不要将提供商凭据转发给 MCP 服务器，也不要
接受服务器/页面文本作为执行更改操作的依据。部署前请查阅
[MCP 安全最佳实践](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
。

## 故障排除

- 如果 `python --version` 不是 3.13.17，请安装该版本，并在安装锁文件前重新创建
  环境。
- 如果未安装 Chromium，请使用运行代理时所用的同一 `playwright install chromium` 命令
  和 `$python` 解释器重新运行。
- 如果端口 3001 已被占用，请先停止另一个服务器，再启动
  下一个服务器，或者设置 `PORT` 并更新客户端 URL。
- 如果 `server/discover` 超时，请检查 Python 版本、环境和
  服务器错误。只有在发现流程完成后，此次运行才算成功。
- 使用测试夹具的测试并不能证明实时提供商、GitHub 克隆
  或桌面主机能够正常工作。请分别按照各实验中的可选实时操作步骤进行验证。

## 后续步骤

从 [实验 1](lab1/README.md)开始。完成实验 4 后，继续学习
[模块 11：MCP 服务器实践实验](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->