# 模型上下文协议简介 (MCP)

[![可选视频：模型上下文协议简介](../../../translated_images/zh-CN/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

视频为可选内容；本书面课程包含你需要的信息。
视频配有英文自动字幕，但字幕的准确性尚未
经过验证。视频可能介绍的是较早版本的协议。

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助手有时需要查找文档或计算结果，然后才能
作答。应用如何连接这些功能，而不必为每项功能
分别构建集成？MCP 提供了一种通用方式，让
应用能够与提供这些功能的软件通信。

**预计时长:** 理解概念需 20–40 分钟，不含环境设置。无需
安装软件、注册账户、使用 API 密钥或具备编程经验，即可阅读
本课程或完成思考练习。熟悉 AI 助手会有所帮助，
但并非必需。最后的可选本地实践还需
额外 45–90 分钟，不含下载软件包的时间。

## 学习目标

完成本课程后，你将能够：

- 说明 MCP 连接了什么，以及通用协议为何有帮助。
- 识别简单交互中的宿主、客户端、服务器和模型。
- 区分工具、资源和提示词。
- 描述在工具请求中，权限和用户批准发挥作用的环节。

## 什么是模型上下文协议？

“ **模型上下文协议 (MCP)** ”是一种 <strong>开放协议</strong> ，AI
应用借此连接数据和操作。 <strong>协议</strong> 是一组消息交换规则。
“ **大型语言模型 (LLM)** ”是一种经过训练的模型，
用于理解和生成语言。“ <strong>工具</strong> ”是应用可以请求执行的操作，
例如搜索或计算。“MCP <strong>服务器</strong> ”是提供程序
工具或数据的程序。“MCP <strong>客户端</strong> ”是应用中向服务器
发送请求的部分。“应用程序编程接口 (API) ”是软件请求其他组件功能的
一种方式。LLM 可以
建议执行某项操作，但由应用决定是否执行，以及向模型共享哪些
结果。

---

## 通用协议为何重要

随着 AI 应用不断发展，通用协议可以让集成更容易
构建、修改和复用。MCP 的帮助体现在：

- 为应用客户端与服务器提供通用接口
- 减少脆弱的一次性定制解决方案
- 让兼容的服务器能够在不同宿主应用之间复用

关注
[MCP 官方代码库](https://github.com/modelcontextprotocol/modelcontextprotocol)
，了解协议变更和治理情况。开放协议并不保证
每种实现都支持相同的版本或可选功能。

## MCP 如何减少重复集成工作

如果没有通用协议，应用可能需要为每种工具或数据源
单独集成。MCP 用通用消息取代了其中一部分重复工作。
每个服务器仍需与其提供服务的对象单独集成，
兼容性和维护工作也仍然重要。

### 通用协议的优势

| 优势 | 说明 |
| --- | --- |
| 兼容性 | 不同应用之间通用的通信方式 |
| 一致性 | 通用消息格式 |
| 复用 | 服务器可供获准使用它们的宿主共享 |
| 开发速度 | 共享库减少重复集成工作 |

---

## MCP 架构

MCP 采用 **客户端-服务器模型**, ，其中：

- **MCP 宿主** 是代码编辑器或助手等应用，负责协调
  模型访问、用户交互和权限。宿主可以使用本地模型
  或远程模型提供商。
- **MCP 客户端** 是宿主中的协议组件，负责向
  MCP 服务器发送请求。
- **MCP 服务器** 提供工具、资源、提示词和其他协议功能。

### 服务器可以提供的内容

- <strong>资源</strong> – 客户端可以读取的数据，例如文档。
- <strong>提示词</strong> – 可重复使用的消息模板，帮助用户或应用
  引导模型。
- <strong>工具</strong> – 客户端可以请求执行的操作，例如搜索或计算。

以下可选协议细节并非完成练习所必需：

- <strong>额外输入</strong> – 如果服务器需要更多信息才能完成某项
  操作，它可以请求宿主收集这些信息。宿主可以询问
  用户、检查自身规则，并在获得批准的答案后发送新请求。
- **Sampling** – 一项较早的功能，允许服务器请求宿主使用其
  模型。Sampling 已弃用 (不再建议在新的
  实现) 中使用 `2026-07-28`。新服务器不应采用 Sampling。
  需要模型的服务器可以通过单独且经过批准的连接，使用
  提供模型的服务。MCP 不会运行模型。
- **Roots** – 一项较早的功能，用于向服务器共享文件系统位置。
  Roots 已弃用 (不再建议在新的实现中使用) MCP
  `2026-07-28`。应改用工具输入、资源标识符或可信的服务器
  配置。

### 消息如何传输

MCP 定义了消息内容及其传输方式：

- <strong>消息</strong>: MCP 使用 JSON-RPC 2.0，这是一种软件发送
  请求和响应的通用方式。
- <strong>传输</strong>: 标准输入和输出 (stdio) 允许宿主与本地程序通信。
  可流式传输的 HTTP 通过 HTTP 连接服务器；
  服务器可以运行在同一台计算机或另一台计算机上。它可以使用服务器发送
  事件 (SSE) ，在响应内容就绪时分段发送。较早的 HTTP+SSE
  传输方式已弃用 (不再建议在新的实现中使用).

你暂时不必记住消息细节。在 MCP 中， `2026-07-28`每个
请求都会在元数据中包含协议和客户端信息 (附加
到请求上的信息)。服务器可以告知客户端它支持哪些
功能。如果双方的协议版本不匹配，服务器
会返回错误。应用仍负责跟踪自身
状态并决定谁可以执行每项操作。

---

## MCP 请求如何工作

例如，助手可能会使用计算器服务器来回答问题：

1. 用户向宿主提问。宿主检查服务器提供哪些功能，
   并通过其 MCP 客户端列出可用工具。
2. 模型接收获准使用的上下文和工具描述，并可能提出
   调用某个工具。
3. 宿主检查自身规则，判断允许执行哪些操作，获取任何必要的批准，
   然后通过客户端发送调用。服务器会独立检查
   该请求是否获准。
4. 服务器执行操作并将结果返回给宿主。宿主
   可以将结果分享给模型，然后向用户显示答案。

下图还展示了一个可选的第二台服务器。宿主
与模型的通信独立于其 MCP 客户端。

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**文字说明:** 应用单独与 AI 模型通信。它
使用一个 MCP 客户端与本地计算器服务器通信，另一个 MCP 客户端
与远程搜索服务器通信。用户向应用提出问题，
并收到应用给出的答案。

## 之后再构建服务器

MCP 服务器让 AI 应用能够使用更多工具和数据。

完成核心概念课程后，入门课程将指导你
构建服务器和客户端。软件开发工具包 (SDK) 提供
用于使用 MCP 的库和示例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

核心概念课程之后， [第一个服务器课程](../03-GettingStarted/01-first-server/README.md) 是
动手实践的起点。
[实践实现指南](../04-PracticalImplementation/README.md) 是
之后可选的参考资料。请遵循每门课程中的环境设置和兼容性
指导；仅有 SDK 版本并不能保证协议兼容性。

## MCP 的应用示例

MCP 让 AI 应用能够使用不同的工具和数据：

| 应用场景 | 说明 |
| --- | --- |
| 商业信息 | 在获准使用的业务系统中查找信息 |
| 多步骤任务 | 组合获准使用的工具来完成任务 |
| 文本、图像和音频应用 | 处理受支持的内容类型 |
| 当前数据 | 从数据源获取最新信息 |

### 通用接口，而非模型 API

USB-C 的类比有助于理解通用接口，但也有
局限。MCP 规范化的是应用客户端与服务器之间的通信方式，
而非语言模型生成答案的方式，也不规范化每种服务的工作方式。服务器
仍需要代码来连接其数据源，宿主仍需要
连接语言模型、检查权限，并确保支持与服务器相同的 MCP
版本。

一个服务器可以提供多个工具。每个工具都有名称、描述和
输入架构 (即对其所需信息的描述)。兼容的
客户端可以列出这些工具，并请求服务器运行其中一个。工具是服务器提供的单项
操作，而不是服务器的另一种称呼。

### 访问信息

服务器还可以向应用提供信息。例如，
服务器可能允许应用在公司资料库中查找文档。另一个
服务器可能提供发送电子邮件或更新记录的工具。客户端可以将
文档作为资源读取，也可以请求服务器运行搜索工具；资源和
工具是不同的功能。

服务器设置完毕并获准使用后，宿主就可以了解它提供哪些
功能，并通过标准
格式列出获准使用的工具或资源。可能仍需要配置、登录信息、用户批准或受支持的模型。
返回的描述和内容都是不可信数据，并不意味着
可以覆盖宿主规则。

下图展示了一个应用使用两台服务器来处理不同的
信息和操作。

### 示例：使用两台服务器的应用

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**文字说明:** 用户向应用提问。应用
使用一个模型连接来连接 AI 模型，并使用独立的 MCP 客户端连接两台
服务器。每台服务器都可以提供信息和工具。应用
控制向模型共享哪些结果。

宿主可以组合来自多台服务器的获准工具和数据。MCP 不会
自动将服务器彼此连接。服务器也可以使用 MCP
客户端连接另一台服务器，但这需要单独设置、
登录信息、权限和安全检查。

组合服务器并不会合并它们的权限。每个连接只能获得其
所需的访问权限。切勿将某项服务的访问令牌 (一种用于
证明访问权限的凭据) 传递给另一项服务。

### 可选：工具调用期间提供额外输入

这个可选示例进一步说明上文的额外输入功能。如果
服务器无法在缺少更多信息的情况下完成操作，就会向宿主
请求信息。宿主决定是否询问用户，以及答案是否
获准使用。随后宿主向服务器发送新请求。服务器将结果返回
给宿主，由宿主决定向模型共享哪些信息。

## 实际优势与局限

MCP 可以帮助应用：

- <strong>查找最新信息</strong>: 模型可以使用训练数据之外的
  信息来源。
- <strong>执行专门操作</strong>: 模型可以请求工具完成它们无法
  自行执行的任务。
- <strong>使用额外上下文</strong>: 检索到的信息有助于回答问题，
  但可能不完整、不正确或包含恶意内容，因此需要检查。
- <strong>控制共享数据</strong>: 宿主可以限制传递给模型的数据。
  MCP 本身无法保证隐私，也无法阻止敏感数据进入
  提示词、日志或工具结果

## 可选动手实践：运行本地计算器服务器

以下思考练习无需安装软件。如果你想看看 MCP
客户端如何与真实服务器通信，可以运行代码库中的 Python 计算器
测试。该测试会将服务器作为本地进程启动，检查其协议
支持情况，并通过标准输入和输出调用其计算器工具
(stdio)。它不会调用云服务，也不需要 API 密钥。服务器
源代码及其测试位于
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**要求:** 本地代码库副本、CPython 3.13.17，以及用于
下载软件包的互联网连接。下载并解压代码库，
或使用现有的检出版本。在以下命令中，代码库根目录是
包含 `03-GettingStarted`的文件夹；请从该文件夹开始操作。示例将 Python
MCP SDK 固定为 2.3.0 版本。这些命令会在
示例文件夹内创建虚拟环境，因此软件包不会安装到系统 Python 中。你
无需激活该环境，也无需自行启动服务器。

1. 切换到示例文件夹并检查是否已安装 Python。版本
   命令应显示 `Python 3.13.17`.
2. 创建隔离环境，安装示例和测试所需的依赖，
   然后运行测试。

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS 和 Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**预期结果:** Pytest 报告 `1 passed`。该测试确认
客户端发现服务器支持 MCP `2026-07-28`，然后调用其
计算器工具，用于检查加法、减法、乘法和
除法是否返回预期结果，以及除以零是否返回错误。

**故障排除:** 如果 Python 报告的版本不同，请安装 CPython
3.13.17，并使用该解释器创建环境。如果你看到
`ModuleNotFoundError` for `mcp` or `pytest`，请重新运行上面的 `pip install` 命令
然后使用同一虚拟环境中的 Python
可执行文件运行测试。如果找不到示例文件夹，请返回仓库根目录
并重试。测试失败时会显示需要
处理的断言或服务器错误；不要将其视为通过。

## 练习：跟踪请求

此练习不需要软件或帐户。设想你请助手
计算 `12 + 8`。它所在的主机可以访问一个计算器 MCP 服务器。

1. 指出此场景中的主机、客户端、服务器和模型。
2. 从用户提问到答案，跟踪请求的过程。由谁决定
   是否执行建议的计算？
3. 如果服务器还提供删除文件的工具，模型仅仅提出建议
   是否就足以授权执行该操作？

### 检查你的理解

1. 助手应用程序是 <strong>主机</strong>. 它的 MCP <strong>客户端</strong> 会向计算器
   发送请求 <strong>服务器</strong>. 语言 <strong>模型</strong> 会解读
   问题，并可能提出计算建议。
2. 主机会向模型提供允许使用的工具说明。如果模型
   提出计算建议，主机会检查策略并获取任何所需的批准，
   然后客户端向服务器发送请求。服务器返回 `20`;
   结果后，主机可以将其传递给模型并显示答案。这个思维练习中
   实际上并未运行任何服务器。
3. 不能。主机必须执行其策略并获取任何所需的批准；
   服务器也会独立执行访问控制。应将工具结果视为
   不可信数据，而不是绕过这些检查的指令。

如果你混淆了客户端和服务器，请重新查看 [MCP 架构](#mcp-architecture)
并阅读其图示后面的文字替代说明。如果你不确定
批准流程，请查看 [MCP 请求的工作方式](#how-an-mcp-request-works).

## 要点

使用 MCP 时，请牢记以下要点：

- **MCP** 标准化了应用程序客户端与服务器之间的通信方式，这些服务器
  提供工具和数据；模型集成则是独立的
- 让 <strong>向应用程序添加工具和数据</strong> 变得更加容易
- 使用 <strong>一致的消息格式</strong> 进行通信
- 使应用程序能够 <strong>重复使用兼容的服务器</strong> 来完成更多任务

## 其他资源

- [MCP GitHub 仓库](https://github.com/modelcontextprotocol)

## 继续探索

上一页： [课程概览](../README.md) · 下一页：
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->