# 浏览器代理示例

使用 CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 以及可选的 debugpy **1.8.22**.
本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
服务器直接封装 Playwright，而不是启动未固定版本的外部
MCP 服务器。

这是与以下内容配套的可运行示例： [实验 2](../README.md)。它会启动一个 MCP
服务器，为打包的页面提供服务，并启动一个调用其唯一只读工具的客户端。
请先安装 Python 3.13.17，然后再运行以下命令。

## 安装并运行

在 PowerShell 中从此目录运行：

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

默认配置无需凭据，使用 stdio。它会显式发现服务器，
打印协议 `2026-07-28`，并返回包含标题
`MCP browser lesson` 和三个标题的页面摘要。Chromium 会导航
`https://lesson.invalid/`，但 Playwright 会从
`lesson.html`满足该请求；其他所有网络请求都会被中止。

对于 uv，请将 `UV_PROJECT_ENVIRONMENT` 设置为专用的短路径
`$env:TEMP\mcp10-browser-uv` 然后再进行同步。运行以下命令：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

请参阅
[模块的设置说明和平台说明](../../README.md#install-and-test-the-complete-module).

## 使用 Streamable HTTP

在一个终端中，返回此示例目录并将 `$python` 设置为你创建的环境的
解释器。使用 pip 时：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

使用 uv 时，将项目环境设置为你之前用于 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

启动服务器：

```powershell
& $python .\browser_server.py http
```

在第二个终端中，返回此示例目录并将 `$python` 设置为
你创建的环境的解释器。使用 pip 时：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

使用 uv 时，将项目环境设置为你之前用于 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

然后使用任一环境启动客户端：

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 会同时更改监听地址和 Host/与 Origin 允许列表。也要更新
客户端 URL。服务器仅绑定到环回地址；不要将此
未经身份验证的教学服务器公开到互联网。完成后按 Ctrl+C 停止。

## 可选：Microsoft Foundry 推理

使用现有的、支持工具调用的部署。端点必须是 HTTPS
资源基础 URL，而不是项目 URL，也不能是已以 `/openai/v1/`.
结尾的 URL。请在终端或经批准的机密管理器中设置凭据，切勿写入源
代码。例如：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

这会启用付费推理。客户端会调用
[v1 聊天补全 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
并使用你的部署名称、异步调用、不自动重试推理，
以及有界的工具循环。它不会使用 MCP Sampling，也不会使用已退役的 GitHub Models
端点。请报告提供商错误，不要用硬编码的模型替代缺失的凭据
或不可用的部署。

## 检查、调试和测试

请按照 [共享的 Inspector 说明](../../inspector/README.md) 配合使用
`browser_server.py stdio` 或 HTTP 端点。调用 `inspect_lesson_page`
并传入 `{}`。如果缺少 Chromium，工具会返回错误：请运行浏览器安装
命令，不要假定系统浏览器与之兼容。

要设置 Python 断点，请在 VS Code 中选择此虚拟环境，然后
通过 Python Debugger 启动脚本，或运行：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

将调试器附加到端口 5678，并单独连接客户端。
未附带预配置的 Toolkit 调试配置文件。

对于所有测试，请创建 [模块根目录验证环境](../../README.md#install-and-test-the-complete-module),
然后从模块目录运行：

```powershell
& $python -m pytest -q tests
```

这涵盖了真实浏览器执行、现代 stdio/HTTP 发现和线缆
元数据、类型化的提供商工具消息，以及无效的提供商调用。实时
Foundry 推理和可视化宿主需要单独进行交互式验证。

## 故障排除

- 如果浏览器工具报告缺少 Chromium，请运行
  `& $python -m playwright install chromium` 在同一环境中。
- 如果 HTTP 连接失败，请先启动服务器，检查 URL 和端口，
  并停止正在使用该端口的其他服务器。
- 如果 `server/discover` 超时，请检查所选的 Python 版本和
  环境，并查看服务器错误。超时表示发现过程未能
  完成；不要将其视为成功运行，也不要悄悄改用较旧的
  协议。如果 stdio 仍不可用，请尝试本地的
  [Streamable HTTP 操作步骤](#use-streamable-http) 作为替代方案。
- 如果 `--model` 报告缺少环境变量，请设置上述说明中的三个
  `AZURE_OPENAI_...` 值。请检查部署访问权限和
  提供商错误详情，而不要将凭据写入源文件。

返回到 [实验 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->