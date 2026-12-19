# 基础计算器 MCP 服务

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 并使用官方 C# SDK 2.4.1。

此服务通过模型上下文协议提供基本计算器操作 (MCP)。它是一个简单示例，供初学者了解 MCP 实现。

有关更多信息，请参阅 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 学习内容

将主机连接到本地计算器并检查工具结果。

## 前置条件和自动化测试

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15)。从完整的仓库克隆开始，请按照 [.NET 测试说明](../../tests/dotnet/README.md) 构建示例，并运行算术单元测试和严格的 `2026-07-28` stdio 冒烟测试。
查看 [第一个服务器课程](../../01-first-server/README.md).

SDK 会处理发现、每个请求的元数据和结果封装。冒烟测试会调用每个工具，并验证除以零会返回工具错误。

## 功能

此计算器服务提供以下功能：

1. <strong>基本算术运算</strong>:
   - 两个数相加
   - 一个数减去另一个数
   - 两个数相乘
   - 一个数除以另一个数 (并检查除数是否为零)

## 配置

对于新的 Copilot 会话，请按照 [VS Code 课程](../../04-vscode/README.md)
添加一个 **命令 (stdio)** 服务器。使用 `dotnet run --project` 后接
位于检出目录中的绝对路径 `03-GettingStarted/samples/csharp/src/calculator.csproj`
。如果路径中包含空格，请将路径用引号括起来。

以下由编辑器管理的配置适用于已弃用的 Local
测试框架。其输入提示无法转发到 Copilot。请参阅
[配置参考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
后再复用。

1. **配置旧版 MCP 服务器**:
   - 在 VS Code 中打开你的工作区。
   - 在工作区文件夹中创建一个 `.vscode/mcp.json` 文件，以配置 MCP 服务器。配置示例：

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - 系统会要求你输入 GitHub 仓库根目录，你可以通过命令获取该目录， `git rev-parse --show-toplevel`.

## 使用此服务

此服务通过 MCP 协议公开以下 API 端点：

- `add(numberA, numberB)`：将两个数字相加
- `subtract(numberA, numberB)`：用第一个数减去第二个数
- `multiply(numberA, numberB)`：将两个数字相乘
- `divide(numberA, numberB)`：用第一个数除以第二个数 (并检查除数是否为零)
- `is_prime(number)`：检查一个数字是否为素数

## 在 VS Code 中使用 GitHub Copilot Chat 进行测试

1. 尝试通过 MCP 协议向服务发送请求。例如，你可以这样询问：
   - “5 加 3”
   - “用 4 减去 10”
   - “6 乘以 7”
   - “8 除以 2”
   - “37854 是素数吗？”
2. 在 Copilot 中选择已配置的计算器服务器工具。查看
   工具调用详情和结果，以确认工具已运行。


## 容器化版本

如果已安装 .NET SDK 且所有依赖项都已就绪，前面的解决方案就很不错。不过，如果你想分享此解决方案或在其他环境中运行它，可以使用容器化版本。

1. 启动 Docker 并确保其正在运行。
1. 在终端中，切换到文件夹 `03-GettingStarted\samples\csharp\src` 
1. 要为计算器服务构建本地 Docker 镜像，请运行：
   ```bash
   docker build -t mcp-calculator .
   ``` 

发布镜像是可选的，但需要有镜像仓库和相应的访问权限。
本地示例无需上传。

## 通过旧版配置使用 Docker 化版本

以下 `servers` 和 `envFile` 示例由编辑器管理，并非
原生 Copilot 配置。对于新的 Copilot 会话，请添加命令
`docker run --rm -i mcp-calculator` 并使用 **MCP: Add Server** 而不是此配置。

1. 在 `.vscode/mcp.json` 文件中，将服务器配置替换为以下内容：
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   该 `--rm` 标志会在容器停止后将其移除，而 `-i` 则会保持
   标准输入处于打开状态，以接收 MCP 消息。最后一个参数是本地镜像。

## 测试 Docker 化版本

在旧版编辑器管理的配置中，使用其
<strong>启动</strong> 操作启动服务器。在 Copilot 会话中，请改用已配置的命令。
然后让计算器执行一个运算，并检查工具结果。

## 故障排除

如果服务器无法启动，请检查项目路径和所选的 .NET SDK。
对于容器选项，请确认 Docker 正在运行，并且本地镜像
已成功构建。

## 检查你的理解

为什么 Docker 命令要使用 `-i`？这样可以保持标准输入处于打开状态，以接收 MCP
消息。

## 总结

本地计算器通过 stdio 提供算术和素数检查工具。

## 接下来

继续学习 [你的第一个客户端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->