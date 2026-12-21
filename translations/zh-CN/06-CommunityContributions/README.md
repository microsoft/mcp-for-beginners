# 社区与贡献

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计用时:** 20–40 分钟，不包括设置时间。
可选的 [CSV 实操练习](samples/python/README.md) 预计需要
45–90 分钟，不包括设置时间。

**开始之前:** 请完成 [模块 05 进阶主题](../05-AdvancedTopics/README.md),
，或按需复习相关课程。你应了解 MCP 客户端如何调用
服务器的工具，并能熟练阅读 Python 函数和 JSON。要完成
可选练习，你还需要终端和 Python；示例 README
中提供了设置说明。

[![如何为 MCP 做贡献：工具、文档、代码等](../../../translated_images/zh-CN/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

选择图片观看课程。如果视频中展示的是较旧的 SDK 语法或贡献流程，请使用
下方带版本号的源文件。

## 概述

通过文档、问题报告、软件开发工具包 (MCP) 修复和独立维护的服务器，为模型上下文协议
（SDK） (（SDK）) 等方面做出贡献
。本课程将社区指南与一个可运行的工具相结合，用于处理
逗号分隔值 (CSV)，这是一种表格数据的文本格式。

SDK 是帮助你实现该协议的库。此示例使用
Python SDK `mcp==2.3.0` 和 CPython `3.13.17`。其软件包版本与
协议修订版本是不同的标识符。

## 学习目标

完成本课程后，你将能够：

- 找到合适的 MCP 社区和贡献渠道。
- 区分规范变更与 SDK 和服务器方面的贡献。
- 运行并探索自定义 MCP 工具。
- 准备有明确范围且包含可复现证据的贡献。
- 说明如何分享服务器，而不虚构协议层面的软件包 API。

## MCP 社区生态系统

协议维护者、SDK 维护者、服务器作者、集成提供方
和用户会在不同的代码仓库中做出贡献。请先查看项目的
贡献指南，而不要假设所有地方都适用同一套流程。
一个 <strong>问题</strong> 描述问题或提议；一个 **拉取请求 (（PR）)** 则是
供他人审查的具体变更。服务器会公开称为
<strong>工具</strong>, 的操作，客户端则代表其宿主请求这些操作。

### 官方渠道和资源

- [MCP GitHub 组织](https://github.com/modelcontextprotocol)
- [MCP 文档](https://modelcontextprotocol.io/)
- [MCP 规范](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 沟通渠道](https://modelcontextprotocol.io/community/communication)
- [工作组和兴趣小组](https://modelcontextprotocol.io/community/working-interest-groups)
- [参考服务器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概览](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社区资源

由社区维护的目录，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 和
[PulseMCP](https://www.pulsemcp.com/) ，可以帮助你发现项目。但它们并不能
证明服务器安全、仍在维护或与你的宿主兼容。
请检查其源代码、发布历史、所请求的权限和测试证据。
请通过官方沟通页面查找当前讨论渠道，
不要依赖未经验证的邀请或标签。

## 为 MCP 做贡献

### 选择合适的贡献类型

一个 <strong>架构</strong> 描述数据的结构。一个 <strong>回归测试</strong> 可在
先前发现的问题再次出现时捕获它。

| 贡献类型 | 应包含的证据 |
| --- | --- |
| 规范或架构 | 问题、修订版本、工作组讨论、原型 |
| SDK 错误修复 | 准确的版本、复现步骤、失败的回归测试 |
| 文档 | 有源代码支持的更正、链接、可运行示例 |
| 新工具或服务器 | 版本、架构、限制、测试、安装说明 |
| 社区支持 | 不含私人数据的复现详情 |

协议变更请使用规范贡献指南；SDK 错误请使用受影响
SDK 的问题跟踪器；文档修复请使用文档代码仓库的指南。
新服务器可以放在自己的代码仓库中。

文档编写、问题分类、测试、指导和无障碍改进
也都是有价值的贡献。请遵循各代码仓库的行为准则、
许可证、贡献要求以及 AI 协助披露政策。

### 规范贡献流程

这份 [官方贡献指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
要求提供具体的实现证据，并要求提案通过
[规范增强提案 (（SEP）) 流程](https://modelcontextprotocol.io/community/sep-guidelines).
起草提案前，请与相关工作组讨论，并在将 SEP 拉取请求标记为待审查之前
获得提案发起人的支持。

截至核查日期，只有 `modelcontextprotocol` GitHub
组织成员才能向规范代码仓库提交拉取请求。
非成员应使用其问题模板或联系工作组来推动变更
进入考虑范围。这项限制并不适用于所有 SDK 或独立
服务器代码仓库；请阅读各自的指南。

### 设置目标代码仓库

对于规范相关工作，请遵循当前的
[设置说明](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
使用其中指定的 `.nvmrc` (Node 版本) 和锁定文件中的 (依赖版本)，而不是
无关 SDK 的运行时要求。以下脚本名称已对照
[`package.json` 进行核查，网址为 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 任务 | 上游脚本 |
| --- | --- |
| 验证 TypeScript 架构源文件 | `npm run check:schema:ts` |
| 重新生成架构工件 | `npm run generate:schema` |
| 检查文档 | `npm run check:docs` |
| 格式化源文件和文档 | `npm run format` |
| 预览文档 | `npm run serve:docs` |

本地 CSV 练习不会运行这些上游命令。其中一些命令需要
兼容 POSIX 的 shell，例如 Bash；请参阅上游指南了解你的
环境。不要手动编辑生成的架构工件。

## 贡献练习：本地 CSV 服务器

MCP 工具是服务器公开的一种操作，并不是某个
协议定义的“标准库”子类。本课程编写的示例使用
官方 Python SDK 的 `MCPServer` 和 `@mcp.tool()` API。

打开 [可运行示例和设置说明](samples/python/README.md).
本练习是可选的：你可以阅读贡献指南，然后直接继续
学习模块 07，无需安装任何内容。它通过标准
输入和输出 (（stdio）)进行通信，这是一种本地进程间通信通道。
完整源代码包括：

- [服务器](../../../06-CommunityContributions/samples/python/csv_server.py)：汇总 CSV、按
  字面子字符串筛选行，或将行转换为兼容 JSON 的记录。
- [客户端](../../../06-CommunityContributions/samples/python/client.py)：通过 stdio 启动服务器，发送
  发现请求，列出其工具，并测试每种操作。
- [测试](../../../06-CommunityContributions/samples/python/test_csv_server.py)：验证 CSV 行为、输入限制、可见错误以及实际协议请求。
  本练习只接受 CSV 文本。它不会获取 URL、读取本地文件、

加载模型，也不需要 pandas。输入限制为 16,384 字节的 UTF-8
编码文本、100 行数据和 32 列。它会拒绝
(这种字符编码)中重复或空白的表头以及列数不一致的行。CSV 值仍为
字符串：转换不会推断
数值类型、执行公式或修改文件。
（保留）

### 贡献错误修复

假设 CSV 筛选器错误地将用户的搜索值视为正则
表达式。此时，字面字符串 `.` 就会匹配几乎所有行，而不是只匹配一个
句点。示例中的
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 展示了通过真实工具调用实现预期
行为的方式。这是一个课程练习，并不表示
官方 SDK 存在这个错误。

为现有项目做贡献时：

1. 针对准确的版本复现所报告的行为。
2. 添加范围明确的回归测试，确保修复前测试会失败。
3. 进行最小限度的修正，并运行项目规定的检查。
4. 在 PR 中说明原因、预期行为和观察到的结果。

### 扩展工具

选择一项改进，例如选择部分列。定义
输入/和输出约定，保留现有的限制，拒绝未知列，
并在修改实现前添加真实的客户端测试。不要为尚未实现的操作
返回成功消息。

服务器已实现汇总、筛选和转换。它并未公开 transform
操作；添加该操作属于扩展任务，
而不是某条被成功响应掩盖的未完成路径。

### 了解当前协议行为

MCP `2026-07-28` 会在每个请求中携带版本、身份和能力；
它不使用初始化握手或 MCP 会话 ID。请参阅
[版本控制与兼容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

示例客户端会请求 `server/discover` 以询问服务器支持哪些协议
版本和能力。它会验证回复并选择
目标修订版本。否则，固定版本的 Python 客户端可以使用本地创建的
发现结果，因此显式请求可检查实际服务器。随后客户端会
列出工具并通过真实的 stdio 调用进行操作。

SDK 会根据带注释的函数签名生成并验证工具的输入架构， (即对
所接受参数的描述。应用层) 验证仍会强制执行 UTF-8 字节数和行数限制。
（保留）
无效 CSV 会返回错误工具结果，而不是伪造数据或成功的
空响应。测试还会检查是否拒绝不支持的协议修订版本。

## 创建和分享 MCP 服务器

### 使用官方 SDK

这份 [SDK 概览](https://modelcontextprotocol.io/docs/sdk) 提供了各语言实现的链接
及其支持级别。对于其他语言，请从其当前示例
和软件包清单入手，不要将 Python
类名照搬后猜测 API。

本模块的可运行示例使用 Python。对于其他语言，请遵循相应
SDK 的贡献指南，并在发布前核实所选版本。

### 分享代码和安装说明

分享服务器代码仓库时，应包含许可证、固定版本的依赖、可执行
源代码、测试和 README。请说明其传输方式、支持的协议
修订版本、输入/输出架构、错误情况、权限和资源限制。
区分本地 stdio 进程和远程服务。

如果要分发 Python 软件包，请遵循
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
使用其中当前的 `pyproject.toml` 工作流，并在干净的环境中测试安装构建好的
工件。不要假设导入虚构的
`mcp_tools` 或 `mcp_server` 软件包就实现了 MCP SDK。此处使用的官方 SDK
依赖项是 `mcp`.

本练习不会发布软件包、提交 Registry 条目或部署
远程服务。发布需要你自己的软件包标识、凭据
和发布审核。切勿将凭据放入源代码或日志中。

### 使用现有的 MCP Registry

这个 [官方 MCP Registry](https://modelcontextprotocol.io/registry/about)
已经提供服务器元数据发现功能。它指向软件包或远程
服务器；它不是软件包托管平台，也不是单个工具调用的注册表。
目前文档将其标记为预览版，因此提交元数据前请查看当前架构和
[发布指南](https://modelcontextprotocol.io/registry/quickstart)
。

对于社区项目，可以考虑改进文档，或基于其文档化 API 构建
只读目录。不要把内存中的 CRUD 演示误当成生产级注册表。发布和删除需要身份
验证、授权、持久化存储、滥用防护以及
负责运营的所有者。注册表条目不能替代服务器审查。
（保留）

### 实验：发现不等于信任

[发现不等于信任](discover-vs-trust/README.md) (45–60 分钟，
另加 15 分钟的可选拓展练习) 对比 Registry 条目、Server
Card、 `server/discover`和 `tools/list`。你会根据固定版本的架构及其软件包元数据验证本地 `server.json`
内容；固定工具定义，以便在描述发生变化时要求重新批准；并将发现与
权限分开处理。
这份 [扩展比较](discover-vs-trust/extensions-comparison.md)
将 Skills、Server Cards 和 Events 标注为其已发布的生命周期阶段。
不会向真实注册表发布任何内容。

## 协作与分享最佳实践

让拉取请求保持范围明确，并以建设性的方式回应审查意见。有效的
审查会检查：

- **清晰度:** 其他贡献者能否安装并理解示例？
- **正确性:** 测试是否涵盖真实协议行为和失败路径？
- **兼容性:** 是否明确说明 SDK、运行时和协议修订版本？
- **权限:** 数据访问、外部调用和副作用是否清楚？
- **完整性:** 是否记录依赖项、限制和命令？

安全问题请按照目标项目的安全
政策私下报告。不要在公开的问题或 PR 中透露未公开的详情、令牌、私人
CSV 数据或敏感的复现日志。

## 要点回顾

- 选择合适的代码仓库，并遵循其当前的贡献流程。
- 使用官方 SDK API，并如实说明课程示例的性质。
- 通过真实传输方式测试成功操作和失败情况。
- 分享可复现的证据，不要声称未经执行的示例能够正常运行。
- 区分软件包分发、服务器发现和工具调用。

## 检查你对内容的理解

1. 服务器对字面值筛选器返回了错误的行。你会在哪里报告
   这个问题，哪些证据有助于维护者复现它？
2. 为什么注册表中的列表不能证明服务器可以安全运行？
3. 为什么示例会明确请求 `server/discover`?

<details>
<summary>参考答案</summary>

1. 请在该服务器的问题跟踪器中报告，并附上它的版本、一个不含敏感信息的小型
   输入、预期结果、实际结果以及复现步骤。
2. 列表介绍的是服务器；它不会独立验证服务器的代码、
   权限、维护状况或兼容性。
3. 该请求会检查服务器实际公布的版本和功能，
   而不是依赖客户端在本地创建的发现结果。

</details>

练习时，请运行 [可选的 CSV 练习](samples/python/README.md)，然后
试试在 [扩展工具](#extend-the-tool)中实现增强功能。如果你分享一项
更改，请遵循目标项目的贡献政策。

## 更多资源

- [Python SDK `v2.3.0` 源代码](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 贡献指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社区项目](https://github.com/topics/model-context-protocol)

## 接下来

上一节： [高级主题](../05-AdvancedTopics/README.md) |
可选练习： [本地 CSV 示例](samples/python/README.md) |
下一节： [早期采用经验](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->