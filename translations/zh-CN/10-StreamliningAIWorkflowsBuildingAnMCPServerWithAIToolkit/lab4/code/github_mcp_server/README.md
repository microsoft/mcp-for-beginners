# GitHub 工作流 MCP 服务器

了解如何明确授权 Git 克隆和启动编辑器。
本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可选的 debugpy **1.8.22**,
以及可选的 Inspector **2.18.0**. 这些本地教学工具并非
经过身份验证的生产服务。

这是 [Lab 4](../../README.md)的可运行配套内容。服务器提供
两个工具，但操作员必须明确授权其副作用。
允许列表是操作员许可使用的仓库 URL 集合。

## 安装和运行

在 PowerShell 中从此目录运行：

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

端点为 `http://127.0.0.1:3001/mcp`。对于 stdio 客户端，请使用相同的
解释器，并搭配 `src\__init__.py stdio`。两个工具会立即列出，
但在操作员配置权限之前，系统会拒绝执行副作用。
完成后，按 Ctrl+C 停止 HTTP 服务器。

对于 uv，请将 `UV_PROJECT_ENVIRONMENT` 设置为简短的专用路径，例如
`$env:TEMP\mcp10-github-uv`。若要使用已提交的传递依赖解析结果，请运行
`uv sync --frozen --extra dev
--python 3.13.17`，然后运行 `uv run --frozen python src/__init__.py http`.
请参阅 [模块的设置和平台说明](../../../README.md#install-and-test-the-complete-module).

## 授权特定工作流

更改环境之前，请停止监听程序。在自己的终端中，
选择一个专用的现有工作区，而不是课程代码库。
使用你有权读取的 HTTPS GitHub 仓库：

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

请先自行创建 `C:\mcp-workshop` ；服务器不会替你选择工作区
在 macOS/Linux 上，请使用绝对路径指定原生 VS Code 可执行文件，而不要使用
shell 包装脚本。Insiders 使用 `MCP_VSCODE_INSIDERS_EXE` 和
`use_insiders: true` 工具参数。

| 工具 | 参数 | 成功时的结构化结果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | 文件夹和 URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | 文件夹和编辑器 |

克隆时请使用允许列表中的确切 URL 和新的相对目标文件夹。
启动编辑器时需要一个现有的相对文件夹，以及可选的 `use_insiders`.
多个获准的仓库 URL 可以用逗号分隔。不接受通配符、
URL 中的凭据、本地 Git URL 或任意主机。
不会递归克隆子模块。文件夹路径必须严格解析为
位于工作区内部。不要授予不受信任的本地用户对该
工作区的写入权限：路径检查无法防范并发文件系统更改，因此并非沙盒。

请先使用
[共享的 Inspector 说明](../../../inspector/README.md)测试工具发现和拒绝行为。实际克隆
需要操作员批准和网络访问权限。工具结果确认编辑器已启动，
并不能证明其图形界面已正确显示，也不能证明项目可信。
请检查克隆的代码，并在启用扩展、任务
或项目脚本之前使用 VS Code 工作区信任功能。

## 调试和测试

停止监听程序，然后在 debugpy 下启动：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

在 VS Code 中选择环境，并将 Python Debugger 附加到端口 5678。
请单独连接 MCP 客户端；没有自动的 Toolkit 启动配置文件。

若要在不执行外部 GitHub 操作或桌面操作的情况下测试这些工具，请使用
[模块根目录验证环境](../../../README.md#install-and-test-the-complete-module).
在模块目录中运行：

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

测试会使用临时 Git 仓库、捕获的编辑器进程以及真实的 MCP
工具调用分发。它们不会从 GitHub 克隆、修改课程代码库，
也不会启动实际的编辑器。

## 部署边界

HTTP 绑定到环回地址，并使用精确的 Host/Origin 允许列表。设置 `PORT` 以更改
此设置，并更新所有客户端 URL。不要公开未经身份验证的监听程序。
桌面应用优先使用 stdio。生产环境使用需要具备
[授权和隔离控制措施](../../../README.md#connect-and-deploy-safely)
，详见模块概述。

## 故障排除

- 如果克隆被拒绝，请检查 URL 是否与
  `MCP_ALLOWED_REPOSITORIES`中的某个条目完全匹配，以及 `MCP_WORKSPACE` 是否存在。更改环境变量后，请重启
  服务器。
- 如果目标已存在，请选择另一个相对文件夹。发生
  超时后，请检查任何部分克隆的目标，然后再重试。
- 如果启动编辑器被拒绝，请确认你已批准操作， `MCP_ALLOW_EDITOR`,
  并检查原生可执行文件路径和现有文件夹。尝试启动
  并不能证明编辑器窗口已打开。
- 如果端口 3001 正被占用，请停止另一个监听程序，或设置 `PORT` 并更新
  客户端 URL。

返回 [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->