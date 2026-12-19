# 内容安全计算器

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2 和
LangChain4j 1.24.1。MCP 客户端会显式选择 `2026-07-28`，不会使用
旧版回退机制。

这是
[实践实现课程](../../../README.md)的高级可选分支，预计需要 60–120
分钟（不包括环境设置、下载和云资源配置）。你应该
熟悉 Java、运行 HTTP MCP 服务器以及环境变量。
离线测试不需要 Azure 资源；Web 练习需要 Microsoft
Foundry 模型部署、Azure 内容安全资源，以及正在运行的
计算器服务器。云服务可能会产生费用。

你将跟踪提示词经过筛查、模型和计算器工具的过程，并
了解哪些检查不能替代身份验证或授权。
LangChain4j 是一个 Java 库，可将模型连接到 MCP 客户端。
端点是应用程序用来访问服务的地址。模型
部署是指在服务端点提供的模型。

## 系统架构

本项目演示一个 Web 应用程序：它会先进行内容安全检查，然后通过模型上下文协议将用户提示词传递给计算器服务 (MCP).

![提示词筛查、计算器调用和响应筛查的时序图。](../../../../../../translated_images/zh-CN/plant.b079fed84e945b7c.webp)

对于不安全的响应，图中的“显示警告”步骤并不完整：
显示的安全分析还包含被标记的响应文本。

### 工作原理

1. <strong>用户输入</strong>: 用户在 Web 界面中输入计算提示词
2. **内容安全筛查 (输入)**: 通过 Azure Content Safety API 分析提示词
3. **安全判定 (输入)**:
   - 如果内容安全（所有类别的 (严重性 < 都小于 2)），则继续发送给计算器
   - 如果内容被标记为可能有害，流程将停止并返回警告
4. <strong>计算器集成</strong>: 安全内容由 LangChain4j 处理，LangChain4j 会与 MCP 计算器服务器通信
5. **内容安全筛查 (输出)**: 通过 Azure Content Safety API 分析机器人的响应
6. **安全判定 (输出)**:
   - 如果机器人的响应安全，则显示给用户
   - 如果机器人的响应被标记为可能有害，响应字段
     会显示警告，但显示的安全分析仍包含
     被标记的响应文本
7. <strong>响应</strong>: 结果 (如果安全) 则连同两项安全分析一起显示给用户

## 通过模型上下文协议使用计算器服务

本项目演示如何使用模型上下文协议 (MCP) 通过 LangChain4j 调用计算器 MCP 服务。此实现使用在端口 8080 上运行的本地 MCP 服务器来提供计算器操作。

### 设置 Azure Content Safety

使用内容安全功能之前，你需要创建一个 Azure Content Safety 服务资源：

1. 登录 [Azure Portal](https://portal.azure.com)
2. 点击“创建资源”并搜索“Content Safety”
3. 选择“Content Safety”，然后点击“创建”
4. 为资源输入一个唯一名称
5. 选择订阅和资源组 (或者创建一个新的资源组)
6. 选择受支持的区域 (查看 [区域可用性](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) 了解详情)
7. 选择合适的定价层
8. 点击“创建”以部署资源
9. 部署完成后，点击“转到资源”
10. 在左侧窗格的“资源管理”下，选择“密钥和终结点”
11. 复制任意一个密钥和终结点 URL，以供下一步使用

### 配置环境变量

在用于启动应用的终端中，设置 Microsoft Foundry 模型端点、API 密钥以及现有的
部署名称。以下
示例适用于 PowerShell；请在本地替换占位符，切勿提交密钥：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

在 POSIX shell 中，请使用 `export` 作为替代：

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

要使用内容安全功能，请设置：
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

应用程序需要有效凭据。缺少 Content Safety 设置时，
会使用占位值，这些值无法通过身份验证；缺少
模型端点也会导致应用无法启动。不要将机密粘贴到提示词中，也不要
分享包含机密的终端输出。

### 启动计算器 MCP 服务器

在另一个终端中，按照
[Java 计算器服务器说明](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
构建服务器并在 localhost:8080 上运行。使用应用期间请保持服务器运行。
应用会通过 Streamable `http://127.0.0.1:8080/mcp` 连接到
HTTP。

## 项目说明

本项目演示如何将模型上下文协议 (MCP) 与 LangChain4j 集成以调用计算器服务。主要功能包括：

- 使用 MCP 连接计算器服务，执行基本数学运算
- 对用户提示词和机器人响应进行双层内容安全检查
- 通过 LangChain4j 集成已部署的 Microsoft Foundry 模型
- 为 MCP 使用 Streamable HTTP 传输 (LangChain4j `StreamableHttpMcpTransport`)
- 使用 Java 25 LTS、Spring Boot 4.1.2 和 LangChain4j 1.24.1 构建

## 构建和测试

```powershell
mvn clean verify
```

从 `04-PracticalImplementation/samples/java/containerapp` 运行此命令，并
预期 Maven 会 `BUILD SUCCESS`。如果找不到 Maven 或 Java，请检查
已安装的版本和终端 `PATH`；如果依赖项下载失败，请检查
注册表连接，并在排查错误后重试。

离线测试会启动本地测试服务器，并检查 MCP 客户端能否使用所需的版本和 HTTP 标头
发现、列出并调用工具。
其他测试会用测试替身替代模型和 Content Safety 服务，
因此可以在不使用 Azure 的情况下检查输入和输出筛查。计算器
工具列表是固定的；客户端不会订阅工具列表变更。

Microsoft Entra ID 是 Microsoft 的身份与访问管理服务。
实时 Content Safety、Microsoft Foundry 模型调用、Entra ID 和 Azure
部署需要各自独立的凭据，必须分别检查。
Web 应用默认绑定到 `127.0.0.1` ；在将其暴露到本机以外之前，请检查身份验证和
HTTP 防护措施。

## Content Safety 集成

项目会同时筛查用户输入和系统响应：

1. <strong>输入筛查</strong>: 在处理之前，会分析所有用户提示词是否包含仇恨言论、暴力、自残和色情内容等有害内容类别。

2. <strong>输出筛查</strong>: 系统会通过
   相同的内容安全过滤器检查生成的响应。分析会显示经过检查的文本，
   包括被标记的响应。

筛查可以降低风险，但不能保证检测到所有有害内容。
请根据你的使用场景检查服务的类别和阈值。

## Web 客户端

应用程序提供了一个简单易用的 Web 界面，让用户能够与内容安全计算器系统交互：

### Web 界面功能

- 用于输入计算提示词的简洁直观表单
- 双层内容安全验证 (输入和输出)
- 实时反馈提示词和响应的安全性
- 通过颜色标示安全状态，便于理解
- 简洁、响应式的设计，适用于各种设备
- 提供安全提示词示例，帮助引导用户

### 使用 Web 客户端

1. 启动应用程序：
   ```sh
   mvn spring-boot:run
   ```

2. 打开浏览器并访问 `http://localhost:8087`

3. 在提供的文本区域中输入计算提示词 (例如：“计算 24.5 和 17.3 的和”)

4. 点击“提交”以处理请求

5. 查看结果，其中包括：
   - 对提示词进行的内容安全分析
   - 计算结果 (前提是提示词安全)
   - 对机器人响应进行的内容安全分析
   - 如果输入或输出被标记，还会显示相应的安全警告

对于上面的示例，成功的响应应显示结果 `41.8`
以及两项安全分析。模型的措辞可能会有所不同。如果启动失败，
请检查环境变量，并确认计算器正在监听端口
8080。如果筛查或模型调用失败，请检查相应的端点、
部署、凭据和服务访问权限；分享错误信息时，不要公开凭据。
在每个终端中按 Ctrl+C，即可停止这两个本地进程。
练习结束后，请删除仅为本练习创建的任何云资源。

## 检查并继续

**检查:** 通过输入筛查是否意味着生成的响应是安全的，
或意味着用户已获准调用工具？不是。应用会单独筛查
响应，而筛查既不会授予权限，也不能保证
安全。

应用会筛查提示词，对通过筛查的输入调用模型和计算器，
然后筛查响应。此示例是本地演示，并非
生产环境中的安全边界。
返回 [课程练习](../../../README.md#exercise) 或继续学习
[最佳实践](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->