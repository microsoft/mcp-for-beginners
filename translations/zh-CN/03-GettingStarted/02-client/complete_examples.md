# 独立 MCP 客户端示例

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这些独立示例补充了 [客户端教程](./README.md).
选择一种语言，了解客户端如何发现服务器并调用其工具。
这些示例提供的操作并不完全相同。

## 你将学到什么

识别传输方式、启动客户端并检查其工具结果。

## 先决条件

完成 [第一个服务器](../01-first-server/README.md) 和
[第一个客户端](./README.md) 课程。安装所选示例所需的语言运行时和
依赖项。Java 连接到一个已经
运行的服务器；其他示例通过标准输入和
输出 (stdio).

## 可用的客户端

### 1. Java 客户端 (`client_example_java.java`)

- <strong>传输方式</strong>: Streamable HTTP
- <strong>目标服务器</strong>: `http://127.0.0.1:8080/mcp`
- <strong>功能</strong>:
  - 现代发现机制和服务器功能
  - 工具列表
  - 计算器操作 (加、减、乘、除、帮助)
  - 打印工具结果

**运行方法:**

该文件声明了 `SDKClient` 并使用官方现代 Java SDK 2.2.0。
启动 Java 第一个服务器，然后在此目录中使用 Java 25
和 Maven 3.9.16 编译这份独立副本。此 PowerShell 示例会使用一个临时
输出目录，而不会替换解决方案源文件：

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

完成后，删除该特定临时目录。
输出包含可用工具以及计算器
操作和帮助工具的结果。

### 2. C# 客户端 (`client_example_csharp.cs`)

- <strong>传输方式</strong>: Stdio (标准输入/输出)
- <strong>目标服务器</strong>: 已编译的 .NET 第一个服务器，使用以下命令启动： `dotnet`
- <strong>功能</strong>:
  - 通过 stdio 传输自动启动服务器
  - 工具列表
  - 该 `add` 工具 (C# SDK 将该方法发布为 `Add` 形式 `add`)
  - 从中提取文本结果 `CallToolResult`

**运行方法:** 使用 .NET SDK 10.0.404。在此目录中构建服务器，
然后在示例旁边创建一个控制台项目：

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

工具列表和 `Add 5 + 3 = Sum 8` 会显示在输出中。
选择一个新的 `csharp-example` 目录，以免覆盖现有文件。

### 3. TypeScript 客户端 (`client_example_typescript.ts`)

- <strong>传输方式</strong>: Stdio (标准输入/输出)
- <strong>目标服务器</strong>: 来自 `01-first-server/solution/typescript`
- **的 TypeScript 服务器**:
  - 工具列表和 `add` 工具
  - 资源模板列表和读取 `greeting://World`
  - 提示列表和 `review-code` 提示
  - 关闭连接，使进程退出

**运行方法:** 使用 Node.js 26.14.0 时，客户端会通过以下方式启动服务器：
`node build/index.js`，因此请在 first-server TypeScript 项目中运行。
复制前请确认 `src/client_example_typescript.ts` 不存在：

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

输出包含 `Add 5 + 3 = 8`、问候语资源和审阅提示。
副本保留在 first-server 项目的 `src` 目录中。

### 4. Python 客户端 (`client_example_python.py`)

- <strong>传输方式</strong>: Stdio (标准输入/输出)  
- <strong>目标服务器</strong>: 来自 `01-first-server/solution/python`
- **的 Python 服务器**:
  - 异步/用于操作的 await 模式
  - 工具发现以及 `add` 和 `subtract` 工具
  - 资源模板列表和读取 `greeting://World`

**运行方法:** 在此目录中，使用 CPython 3.13.17 和虚拟环境
并安装 MCP Python SDK。请参阅
[Python 第一个服务器指南](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

输出会列出工具、加法和减法的结果以及一条问候语。
结构化结果的具体表示形式取决于 SDK。

## 实现之间的主要差异

| 语言 | 传输方式 | 服务器启动方式 | 执行方式 | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | 外部 | 同步 | Java MCP SDK |
| C# | Stdio | 自动 | 异步/await | .NET MCP SDK |
| TypeScript | Stdio | 自动 | 异步/await | Node MCP SDK |
| Python | Stdio | 自动 | AsyncIO | Python MCP SDK |

## 检查理解情况

哪个示例需要单独启动服务器？Java 客户端；stdio
客户端会启动自己的服务器。

## 总结

这些客户端演示了如何通过 HTTP 或 stdio 进行发现和工具调用。

## 接下来

继续学习 [LLM 客户端课程](../03-llm-client/README.md).

## 故障排除

### 常见问题

1. <strong>连接被拒绝</strong>: 对于 Java，请检查服务器和端点。
2. <strong>找不到模块</strong>: 为你的语言安装所需的 MCP SDK
3. <strong>权限被拒绝</strong>: 检查 stdio 传输所需的文件权限
4. <strong>找不到工具</strong>: 确认服务器实现了预期的工具

### 调试提示

1. <strong>启用详细日志记录</strong> 在你的 MCP SDK 中
2. <strong>检查服务器日志</strong> 查找错误消息
3. <strong>确认工具名称和签名</strong> 在客户端和服务器之间保持一致
4. **先使用 MCP Inspector 测试** 以验证服务器功能

## 相关文档

- [主要客户端教程](./README.md)
- [MCP 服务器示例](../01-first-server/README.md)
- [MCP 与 LLM 集成](../03-llm-client/README.md)
- [MCP 官方文档](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->