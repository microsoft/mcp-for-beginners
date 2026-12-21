# 检查 workshop 服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector 是一个可选客户端，可用于列出和调用服务器的
功能。请将其用于 [实验 2–4](../README.md#learning-path) 在
安装模块的 Python 环境后。你需要 Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git，以及对源代码仓库和 npm 的访问权限。
请将 Inspector 与 Python 服务器的运行时依赖分开。
本流程使用官方源代码中不可变的版本
`20660ba5501e9a2637f46301782fdb4c595cad7e`，标记为 `2.18.0`.

此源代码构建可避免依赖注册表中是否提供匹配版本的
Inspector 软件包。如果依赖项审查或安装失败，请先解决该
问题，再继续操作；不要改用较旧版本的 Inspector。

## 构建官方 CLI

在 PowerShell 中从 Module 10 目录运行。如果你的 Windows 检出路径
接近最大路径长度限制，请改用较短的检出路径：

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

预期 `2.18.0`。源代码版本保持固定。显式的本地
依赖项覆盖会保留 workshop 中不可变的官方 cross-spawn
7.1.1 源代码固定版本和 shell-quote 固定版本，并更新 minimatch。范围严格受限的
锁文件更新会记录这些构件的完整性信息，之后再 `npm ci`；请保留
生成的本地锁文件。安装时会禁用生命周期脚本；构建是
一个经过明确审查的步骤。不要运行 `npm audit fix` 或放宽完整性检查
来让设置通过。审计失败或不可用时必须进行审查，不能宣称结果正常。
如果无法访问官方注册表，请使用获准的 npm 注册表。
。

## 通过 stdio 运行全部三个实验

设置 `$python` 为 [模块验证环境](../README.md#install-and-test-the-complete-module).
请从 Module 10 目录运行，而不是从此 `inspector` 文档目录运行：

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

新版使用 `server/discover`，而非 `initialize`。预期浏览器
结果会包含 `MCP browser lesson`，天气结果会指出这是西雅图的
合成天气数据。Inspector 会规范化 CLI 结果，可能会省略线上封装中的
`resultType: "complete"`；真实 SDK 测试会验证该原始字段。
Git/编辑器示例
有意只列出工具，不授予副作用权限。其
[隔离测试](../lab4/code/github_mcp_server/README.md#debug-and-test)
会实际克隆一个临时样例，并捕获编辑器的启动过程。

## 通过 Streamable HTTP 运行

每次只启动一个服务器，并使用其文档中列出的 `http` 命令。在另一个
终端中，返回 Module 10 并设置 `$inspector` 和 `$modern` ，然后再次
运行：

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

对浏览器、天气和 Git/编辑器服务器重复此操作。重新使用端口前，请先停止相应的监听器。
在
[真实 SDK HTTP 测试](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)中检查路由标头和元数据；仅有 HTTP 200 响应
并不能证明符合协议规范。

## 可选 Web UI 和可视化调试

上面的 CLI 专用构建不包含 Web UI 或启动器。若要从同一经过验证的源代码
构建这些组件，请安装它们的子项目并运行上游
构建脚本：

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

打开 Inspector 打印的完整本地 URL，包括任何令牌。请妥善保管
令牌和代理，将其连接到环回
端点，列出功能并调用样例工具。不要禁用
Inspector 身份验证，也不要将代理公开到公共网络。

Web 覆盖配置与根目录覆盖配置相互独立，因为 npm 会将
该目录视为单独的项目。如果可选 UI 不可用，
请使用上面的 CLI 命令。完成后停止启动器和服务器。

## 故障排除

- 如果源代码版本不一致，请停止操作并检查标签和网络源。
- 如果安装或审计失败，请检查报告中指出的依赖项或注册表
  错误；不要绕过检查。
- 如果客户端无法通过 HTTP 连接，请确认服务器正在显示的
  URL 上运行，并且没有其他进程占用该端口。

返回到 [实验 2](../lab2/README.md), [实验 3](../lab3/README.md)，或
[实验 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->