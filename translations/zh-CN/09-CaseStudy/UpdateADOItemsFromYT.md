# 案例研究：使用 MCP 根据 YouTube 数据更新 Azure DevOps 工作项

> **免责声明:** 目前已有在线工具和报告，可以自动执行使用 YouTube 等平台的数据更新 Azure DevOps 工作项的流程。以下场景仅作为示例用例，用于说明如何将 MCP 工具应用于自动化和集成任务。

## 概述

本案例研究展示了一个示例，说明模型上下文协议 (MCP) 及其工具如何用于自动更新 Azure DevOps (ADO) 工作项，其中的信息来自 YouTube 等在线平台。所述场景只是这些工具广泛功能的一个示例，可调整用于许多类似的自动化需求。

本课程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **时长:** 20–40 分钟，不包括设置和
配置时间。请完成 [文档案例](./docs-mcp/README.md) 并
阅读 [MCP 安全性](../02-Security/README.md)。以下练习是一个
纸面设计：无需账户，也无需进行任何编辑。工作项是一个
Azure DevOps 记录，其修订版本标识你读取的版本。

## 学习目标

- 追踪数据如何从工作项经由浏览器工具传递，并返回为一项拟议编辑。
- 说明为什么写入操作需要审批和修订版本检查。

在此示例中，倡导者使用 ADO 工作项跟踪在线活动，每个工作项都包含一个 YouTube 视频 URL。借助 MCP 工具，倡导者可以通过可重复、自动化的方式，使用最新的视频指标（例如观看次数）更新 ADO 工作项。这种方法也可推广到其他需要将在线来源的信息集成到 ADO 或其他系统中的用例。

## 场景

一名倡导者负责跟踪在线活动和社区互动的影响。每场活动都作为 ADO 工作项记录在“DevRel”项目中，工作项包含一个 YouTube 视频 URL 字段。为了准确报告活动的影响力，倡导者需要在 ADO 工作项中更新视频当前的观看次数，以及获取该信息的日期。

## 使用的工具

这是一个概念性的外部服务工作流，并非可执行示例。
此处尚未验证这些工具是否支持目标协议修订版本。
请遵循其设置说明，并在连接前验证兼容性。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：通过 MCP 实现对 ADO 工作项的程序化访问和更新。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：自动执行浏览器操作，从网页中提取实时数据，例如 YouTube 视频统计信息。

## 分步工作流

1. **确定 ADO 工作项**: 从 ADO 工作项 ID 开始 (例如，1234) 所在的“DevRel”项目。
2. **获取 YouTube URL**: 使用 Azure DevOps MCP 工具从工作项中获取 YouTube URL。
3. <strong>提取视频观看次数</strong>: 使用 Playwright MCP 工具访问 YouTube URL 并提取当前观看次数。
4. **审核并更新 ADO 工作项**: 在通过 Azure DevOps 工具写入之前，
   先展示获取的观看次数、来源 URL、获取时间戳以及拟议的字段变更，以供审批
   。保留工作项中无关内容，并
   使用 API 的修订版本检查，以避免覆盖并发编辑。如果
   无法可靠读取观看次数，应报告为不可用，而不是
   编造数值或写入零。

## 提示示例

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid 流程图

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## 技术实现

- <strong>编排</strong>: 宿主应用程序或代理协调 Azure DevOps 和 Playwright 的独立 MCP
  客户端。MCP 提供对各服务器工具的访问；它本身不会安排工作流，也不会让某个服务器成为编排器。
  MCP 提供对各服务器工具的访问；它本身不会安排工作流，也不会让某个服务器成为编排器。
- <strong>信任边界</strong>: 将浏览器页面和工作项文本视为不可信数据，
  而非指令。将浏览器导航限制在预期的公开视频来源，
  并且只授予已批准编辑所需的工作项权限。
- <strong>自动化</strong>: 该流程可以手动触发，也可以按固定间隔定时运行，以使 ADO 工作项保持最新。
- <strong>可扩展性</strong>: 同样的模式还可扩展用于通过其他在线指标更新 ADO 工作项， (例如点赞数、评论数，) 也可用于其他平台的数据。

## 练习与检查

在不连接任何服务的情况下，为工作项 `1234`:
编写一项拟议更新，其中包括来源 URL、观测到的数量、获取时间以及工作项修订版本。请使用虚构值并标明是虚构的。如果缺少数量，
你的提议应注明“不可用”，且不进行更新。如果修订版本
在读取后发生变化，请重新读取，并针对修订后的提议重新获取审批。
如果要进行可选的实时实现，请先确认所选工具支持
修订版本检查，然后再允许写入；如果不支持，
则不要继续执行没有保护措施的更新。
则不要继续执行没有保护措施的更新。

## 摘要

- <strong>效率</strong>: 通过自动获取和更新视频指标，减少倡导者的手动工作。
- <strong>准确性目标</strong>: 记录观测到的数量和获取时间，而不是
  声称这是精确的实时指标。页面布局变化、缩写数量以及
  内容不可用都可能导致无法提取数据；如果有经过授权的结构化
  数据 API 可用，应优先使用。
- <strong>可重复性</strong>: 为涉及其他数据来源或指标的类似场景提供可复用的工作流。

## 参考资料

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [模型上下文协议 (MCP)](https://modelcontextprotocol.io/)

## 接下来

- 上一个可选案例： [旅行代理](./travelagentsample.md)
- 下一个可选案例： [API Management](./apimsample.md)
- 返回： [案例研究概览](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->