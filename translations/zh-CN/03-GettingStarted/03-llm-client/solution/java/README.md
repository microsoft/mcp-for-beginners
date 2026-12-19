# 计算器 LLM 客户端

> [!NOTE]
> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 它使用 LangChain4j 1.24.1 和 Spring Boot 4.1.2。客户端会显式选择
> `2026-07-28`，因此绝不会悄悄回退到旧版握手方式。
> 使用 Spring AI 2.1.0 的 `MODERN` 传输方式启动第 1 章服务器。

一个 Java 应用程序，演示如何使用 LangChain4j 连接到 MCP (模型上下文协议) 计算器服务，并通过兼容 OpenAI 的 MiniMax API 调用该服务。
LLM 是大型语言模型。工具定义会告知模型有哪些
可用操作，以及这些操作接受哪些参数。

## 你将学到什么

将模型连接到计算器服务器并检查其响应。

## 先决条件

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (或使用附带的 Maven 包装器)
- MiniMax API 密钥
- 正在运行的 [计算器服务器](../../../01-first-server/solution/java/README.md)
  地址为 `http://127.0.0.1:8080/mcp`

请在此目录中运行命令。向服务提供方发送请求可能会产生费用。
示例提示和工具定义会发送到 MiniMax；如果要修改它们，请使用
非敏感示例。

对于模型建议的每次工具调用，请检查显示的名称和参数。
输入 `y` 以批准调用；输入其他内容或在非交互式
控制台中运行都会拒绝调用。批准并不能证明工具是安全的。

## 获取 API 密钥

此应用程序使用兼容 OpenAI 的 MiniMax API。按照以下步骤获取密钥和端点：

### 1. 选择端点
1. 使用 `https://api.minimax.io/v1` 作为全球端点
2. 使用 `https://api.minimaxi.com/v1` 作为中国端点

### 2. 创建 API 密钥
1. 从你的 MiniMax 账户创建 MiniMax API 密钥
2. 将密钥妥善保存在安全的位置

### 3. 设置环境变量

#### 在 Windows 上 (命令提示符):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### 在 Windows 上 (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### 在 macOS/Linux 上：
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## 设置和安装

1. <strong>克隆项目或切换到项目目录</strong>

2. <strong>安装依赖项</strong>:
   ```cmd
   mvnw clean install
   ```
   在 macOS/Linux 上：
   ```bash
   ./mvnw clean install
   ```
   或者，如果你已全局安装 Maven：
   ```cmd
   mvn clean install
   ```

3. <strong>设置环境变量</strong> (请参阅上文“获取 API 密钥”部分)

4. **启动 MCP 计算器服务**:
   在启动客户端之前，先启动关联的计算器服务器。其 Streamable HTTP
   端点为 `http://127.0.0.1:8080/mcp`.

## 运行应用程序

在 Windows 上：

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

在 macOS/Linux 上：

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## 应用程序的功能

该应用程序演示了与计算器服务交互的三个主要示例：

1. <strong>加法</strong>: 计算 24.5 与 17.3 的和
2. <strong>平方根</strong>: 计算 144 的平方根
3. <strong>帮助</strong>: 显示可用的计算器函数

## 预期输出

成功运行后，你应该会看到类似以下的输出：
模型的措辞和工具选择可能有所不同。

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## 故障排除

### 常见问题

1. **"OPENAI_API_KEY 环境变量未设置"**
   - 请在运行应用程序的同一个终端中设置 `OPENAI_API_KEY` 。
   - 如果打开了新的终端，请在运行应用程序前重新设置。

2. **连接被拒绝： `127.0.0.1:8080`**
   - 确保 MCP 计算器服务正在 8080 端口上运行
   - 检查是否有其他服务正在使用 8080 端口

3. **"身份验证失败"**
   - 确认你的 API 密钥有效
   - 检查 `OPENAI_BASE_URL` 是否与预期使用的端点相匹配

4. **Maven 构建错误**
   - 确保使用的是 Java 25 LTS： `java -version`
   - 尝试清理构建： `mvnw clean`

### 调试

若要启用调试日志，请在运行时添加以下 JVM 参数：
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

日志可能包含请求数据；请使用非敏感示例，并在
分享前检查日志。

## 配置

应用程序配置为：

- 默认使用 `MiniMax-M3.1-Flash` ；设置 `MINIMAX_MODEL_ID=MiniMax-M3` 以使用
  其他当前模型
- 保留显式配置的旧版或自定义 `MINIMAX_MODEL_ID` 值；
  是否可用取决于你的端点
- 连接到 `OPENAI_BASE_URL` （如果已设置）；否则使用 `https://api.minimaxi.com/v1` （如果 `MINIMAX_REGION=cn_zh`，或 `https://api.minimax.io/v1` 默认使用
- 连接到位于以下地址的 MCP 服务： `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- 请求超时时间设为 60 秒

## 依赖项

此项目中使用的主要依赖项：
- **LangChain4j**: 用于 AI 集成和工具管理
- **LangChain4j MCP**: 用于支持模型上下文协议
- **LangChain4j OpenAI official**: 用于集成兼容 OpenAI 的 MiniMax API
- **Spring Boot**: 用于应用程序框架和依赖注入

## 无需云凭据即可测试

运行 `mvn clean verify` 以针对本地模拟对象执行模型请求测试，
以及一个当前协议 MCP 测试夹具测试，用于验证生产客户端
工厂。不会发送任何 MiniMax 或 Azure 请求。实时模型调用需要你自己的
凭据，离线测试套件也无法验证这些调用。

## 许可证

有关详情，请参阅仓库中的 [许可证](../../../../../../LICENSE) 。

## 检查你是否理解

离线测试能证明你的服务提供方凭据有效吗？不能。实时调用
需要你自己的凭据以及可用的部署。

## 总结

客户端将模型连接到 MCP 服务器公开的计算器工具。

## 接下来

继续学习 [，了解如何在 VS Code 中使用服务器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->