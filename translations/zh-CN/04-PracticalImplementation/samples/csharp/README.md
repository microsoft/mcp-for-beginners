# C# 通过 HTTP 提供计算器服务

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 和官方 C# SDK 2.4.1。

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(运行时 10.0.15) 并完整克隆仓库。SDK 是一组工具和
用于构建软件的库。自动化测试与
模块 03 共用一个辅助程序，因此仅复制此目录是不够的。

这是 [实践实现课程](../../README.md),
预计需 60–120 分钟（不含设置和下载）。首先完成
[第一个服务器](../../../03-GettingStarted/01-first-server/README.md) 课程
并学习如何运行 .NET 项目。
你将通过 HTTP 运行计算器、调用其工具，并确定
远程访问所需的其他控制措施。

与通过标准输入/输出启动的服务器不同 (`stdio`)，本示例
在本地通过 HTTP 侦听。网络传输本身并不会使服务器
可以安全地向远程公开。

该 `src/Calculator` 项目重用了前一个示例中的算术工具
并添加 `next_five_prime_numbers`。它使用 `ModelContextProtocol.AspNetCore`
来处理 HTTP 请求。其质数检查辅助方法是私有的，而不是
公开为工具。质数工具接受最大为 1,000,000 的起始数字；
更大的值会返回工具错误。负数输入会从 2 开始搜索。
每个请求最多检查 1,000 个候选数，并支持取消，因此
极端输入不会导致无界搜索。

这些 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 项目
负责协调本地服务器并提供仪表板。运行计算器本身并不需要
Aspire。

发现机制让客户端了解服务器支持的功能。SDK 会处理
发现和独立请求：每个请求都携带协议细节和
所需的 HTTP `Mcp-Method`/`Mcp-Name` 标头。标头是
附加到 HTTP 请求的信息。当前协议不会建立
连接级会话。

## 不依赖 Azure 进行构建和测试

在仓库根目录中运行：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

测试会检查算术功能，并通过回环 HTTP 使用官方 SDK 客户端，
该连接仅在你的计算机上运行。测试会发现服务器、列出并调用每个
工具，还会检查错误和 HTTP 标头。它们也会检查缓存字段，用于
描述客户端是否可以重复使用结果。服务器不会公开
资源或提示。

测试套件会直接启动 `Calculator` ，然后启动 Aspire AppHost 并
通过其分配的 HTTP 地址重复这些检查。

如果你使用便携式 SDK，请将 `DOTNET_HOST_PATH` 设置为其可执行文件， `DOTNET_ROOT` 设置为其安装目录，并将该目录置于当前进程的 `PATH`PATH 前面。Aspire 的子进程会调用 `dotnet`; `DOTNET_ROOT` 仅设置此项并不会选择 SDK 可执行文件。不要更改系统范围的 `PATH`.

预期摘要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

若只运行计算器而不使用 Aspire，请在此目录中运行以下命令：

```shell
dotnet run --project src/Calculator --launch-profile http
```

默认地址为 `http://127.0.0.1:5058/mcp`。服务器仅接受
配置的本地主机名和地址。一个 `Origin` 标头用于标识发起浏览器请求的页面的
协议、主机和端口。请求
可以省略 `Origin`；如果提供，则必须与请求的协议和
地址匹配。这是一个未经身份验证的本地演示。在远程部署前，请添加
身份验证和
适当的来源策略。将 `AllowedHosts` 设置为你的部署主机名
而不是 `*`.

测试时请保持终端打开，并按 Ctrl+C 停止服务器。如果
端口被占用，请停止其他进程或配置不同的
回环端口，然后在客户端中使用相同端口。如果构建报告
SDK 错误，请检查 `dotnet --list-sdks` 是否安装了所需 SDK。

## 在本地启动服务器

1. 在终端中，导航到 `04-PracticalImplementation/samples/csharp` 目录。
1. 执行以下命令以启动服务器：

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   该 `http` 配置文件不需要 HTTPS 证书。若要改用默认的 `https` 配置文件，请先使用以下命令信任 .NET 开发证书 `dotnet dev-certs https --trust`.

1. 使用终端中打印的登录链接打开 Aspire 仪表板。
   在 <strong>资源</strong> 列表中，记下 `calc-mcp`的端点 URL。端口
   可能与独立服务器的端口不同。

   ![Aspire 仪表板截图，显示正在运行的计算器及其端点。](../../../../../translated_images/zh-CN/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## 使用 MCP Inspector 测试 Streamable HTTP

使用 [Node.js 26.14.0](https://nodejs.org/) 和
[源码构建的 Inspector CLI](../../README.md#inspector-cli-setup)。在
独立计算器运行时，打开第二个 PowerShell 终端，按所述设置
`INSPECTOR_CLI` ，然后运行：

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

列表中包含五个工具；质数调用会返回 `[11,13,17,19,23]`.
使用实际的仪表板端点，并追加 `/mcp` （若测试 Aspire）
。如果连接失败，请确认服务器正在运行，并且
端口匹配。

## 在 VS Code 中使用 GitHub Copilot Chat 进行测试

在独立服务器运行时，在 VS Code 中选择 Copilot harness。
运行 **聊天：打开自定义项**, 选择 **MCP 服务器**, ，然后选择 <strong>添加服务器</strong>.
选择 HTTP 服务器并输入 `http://127.0.0.1:5058/mcp`。选择
工作区根目录 `.mcp.json` （如果出现目标选项），或 <strong>全局</strong> >
**Copilot 全局** 作为个人配置。

也可以将此条目添加到 `mcpServers` 工作区根目录中的
`.mcp.json` 对象或 Copilot 用户配置中。保留任何现有条目；
请参阅 [配置参考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
，了解文件位置和设置说明：

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

较旧的 `.vscode/mcp.json` 使用编辑器管理的 `servers` 格式用于
本地兼容；符合条件的定义可能会转发给 Copilot，但
Copilot harness 不会直接读取该文件。

在聊天中询问“6780 之后的 3 个质数”，并在
出现提示时批准工具调用。检查返回值：该工具会返回五个质数，因此
助手必须选择前三个。如果工具不可用，请确认
服务器正在运行，并检查服务器在 **MCP 服务器**.
中的状态。仅添加配置并不能确认工具调用有效。
你还可以询问 111 之后的七个质数，或询问如何将 24 根棒棒糖
平均分给三个孩子，并查看助手使用了哪些工具。

## 考虑部署到 Azure

本地测试不会部署到 Azure，也不会执行实时云调用。部署
可能会产生费用。在公开访问此演示之前，请配置身份验证，
并单独验证云端行为。

随附的 `azure.yaml` 描述了 Azure Container Apps 部署，但
本地示例不提供远程身份验证或授权。
不要原样发布，也不要把示例部署 URL 当作自己的 URL。请遵循
这份 [远程部署检查清单](../../README.md#secure-a-remote-deployment),
配置并验证访问控制，并在
预配资源前安排资源清理。

## 接下来是什么？

**检查:** HTTP 地址是否授权调用者使用这些工具？不。
HTTP 负责传递请求；可远程访问的服务器还需要
对调用者进行身份验证，并授权其操作。

HTTP 服务器在本地公开算术工具；仅有 HTTP 并不能保护
这些工具免受远程用户访问。返回到 [课程练习](../../README.md#exercise)
或继续阅读 [最佳实践](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->