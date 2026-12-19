# 案例研究：通过远程 MCP 服务器从代理发布到社交网络

> **免责声明:** 有几种服务和开源项目可以发布到社交网络，团队也可以直接集成每个网络的 API。以下场景是一个完整示例，说明如何设计并使用一个 **可写入的远程 MCP 服务器** 。Publora 是一项提供免费套餐的商业服务；此处介绍的模式适用于任何代表用户执行不可逆操作的 MCP 服务器。

## 概述

本课程以 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **时长:** 20–40 分钟，不包括账户设置时间。
完成 [文档案例](./docs-mcp/README.md) 并查看
[安全](../02-Security/README.md)。这是一个纸面练习；
不需要 Publora 账户或社交网络访问权限。

可 <em>写入</em> 工具会更改数据或执行外部操作。草稿
并不等同于强制执行的审批关卡。 <em>幂等性</em> 意味着在有文档说明的契约下，重复
相同请求只会产生一次预期效果。
OAuth 是一种让用户授予应用有限访问权限的方式，无需
共享密码。PKCE (代码交换证明) 有助于保护 OAuth
授权码不被截获。

## 学习目标

- 区分草稿与由服务器强制执行的审批边界。
- 识别发布请求结果不确定时的安全行为。

以下产品功能依据供应商的
[README（修订版本 baa17aa7）](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
源代码快照与托管服务并不相同。此处尚未验证托管服务的协议、发布、
重试和测试行为；也未确认
任一版本符合 MCP 2026-07-28。

代理可能会为多个网络起草帖子，每个网络都有自己的 API 和
媒体规则。发布工具可以执行下一步，但错误调用
可能会让内容公开。本案例重点关注这种写入操作的防护措施。

## 场景

一个小型开发者关系团队在代理中起草帖子 (Claude、VS Code、Cursor——客户端并不重要)。他们希望代理能够：

- 查看团队已连接的社交账户，
- 起草帖子并将其保留为草稿，供人工审批，
- 附加图片，
- 在指定时间将帖子安排到多个网络发布，
- 并在之后报告帖子的表现。

关键是，他们希望在试用期间，代理 <em>无法</em> 意外发布内容。

## 使用的工具

- [Publora MCP Server](https://github.com/publora/mcp-server) ——供应商
  文档说明提供托管的 Streamable HTTP 服务，包含发布、排期、
  媒体和账户工具。其当前 README 指出，LinkedIn 分析
  可通过其 REST API 使用， <strong>而非</strong> 托管 MCP。注册表条目和
  工具名称都不能证明其符合协议规范或授权安全。

## 概念工作流

以下顺序描述的是预期工作流，而非经过验证的托管服务
执行流程。依赖任何操作之前，请检查当前工具架构和权限。
在本课程中，请勿连接账户或发布帖子。

1. **连接服务器.** 供应商说明，受支持的
   OAuth 客户端可通过浏览器登录，其他环境可使用 API 密钥。无头执行并
   不意味着 OAuth 必然不受支持。请核实客户端和
   服务器的实际能力；不要将凭据放入已提交的配置中。
2. **列出连接.** 代理调用 `list_connections` ，并收到已连接账户及其标识符。
3. **起草.** 代理调用 `create_post` <em>时不提供</em> 预定时间。帖子将保存为草稿——不会发布任何内容。
4. **附加媒体.** 在同一次调用中传入公开图片 URL；服务器会下载并验证这些图片。
5. **安排发布.** 经人工批准后， `update_post` 将状态设为 scheduled，并指定 ISO 8601 时间。
6. **衡量表现.** 查找适用于该网络的统计工具。
   供应商文档说明 `post_stats` 适用于受支持的 Mastodon 和 Bluesky 账户；
   对于 LinkedIn 分析，请使用其 REST API 文档，而不要假定
   旧版 `linkedin_post_stats` MCP 工具仍存在于托管服务中。

## 示例提示

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid 流程图

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## 技术实现

以下经验教训是评估可写入
集成时应采用的设计要求，并非声称未经执行的供应商行为已得到验证。

### 开放发现，执行需认证

实现可以公开工具架构，同时要求执行时进行授权，
也可以同时保护两者。不要假定 Publora 允许
匿名访问 `tools/list`：已发布的源代码快照会在处理
MCP 请求之前检查 API 密钥
([源代码](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

对于符合当前协议的实现，应使用逐请求元数据和
`server/discover`，而不是 `initialize` 握手。对于受 OAuth 保护的操作，
请遵循当前规范中有关 `401` 质询、受保护资源元数据
和授权服务器发现的要求。开放发现是部署
选择，不代表允许调用工具。

### 注册：动态客户端注册及其替代方式

供应商文档说明支持通过浏览器进行 OAuth 登录，但此处尚未验证托管服务的元数据、PKCE、
刷新令牌行为和注册机制。
在选择注册流程之前，请检查实际的受保护资源元数据以及相关
授权服务器。

动态客户端注册 (DCR) 允许客户端向授权
服务器注册。在 MCP 2026-07-28 中，应将其视为已弃用的兼容行为。
推荐的替代方案是客户端 ID 元数据文档 (CIMD)：客户端
将其元数据托管在一个 HTTPS URL 上，该 URL 用作其 `client_id`。也支持预先注册。
客户端应验证授权响应中的颁发者，使用 PKCE，
并为预期资源请求令牌。不要在未经检查实际服务器的情况下，
假定其支持 CIMD。

### 工具注释不是装饰

在你的实现中，为工具设置实用标题和适用提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`，以及 `openWorldHint`.

客户端可能会在呈现确认选项时使用这些提示。它们是
不可信提示，不是授权或审批执行机制；服务器必须强制执行
自己的规则。请检查每个连接器目录当前的审核要求，
而不要假定存在通用政策。

### 确保标识符无法凭空编造

从 `list_connections` 复制平台标识符，不要猜测。
在你的服务器中，更改或发布帖子之前，应验证这些标识符及其归属。
此处尚未验证供应商端的拒绝行为。

拒绝未知或未获授权的标识符，而不是根据猜测的值执行操作。

### 在发布前失败，并提供可采取行动的提示

有些网络要求包含媒体。在安排发布之前，请验证平台特定要求，
并返回明确指出缺少哪项要求的错误。

例如，“Instagram 要求提供媒体——请附加图片或视频”比
笼统的 `400` 错误更有帮助。

### 确保重试安全

不要假定 `create_post` 或 `update_post` 会接受或强制执行
幂等键：其托管服务行为尚未经过验证。请查阅当前
架构，并阅读提供商的重试契约。如果超时导致发布结果
不确定，请先检查现有帖子，再进行重试，而不是再创建
一个帖子。

对于你控制的服务器，应接受幂等键，将其绑定到调用方和
请求，拒绝冲突的重复使用，并对内容相同的
重试重放已记录的结果。依赖这一保证之前，先通过注入的发布
提供商测试重复请求和并发请求。

### 提供一种不会实际发布内容的测试方式

测试写入路径时，请使用提供商有文档说明的沙盒，或注入的发布器。
虚构的目标字符串并不是安全边界；不要假定它能
阻止发布。

对于你控制的服务器，应将测试凭据和目标与
生产环境隔离，测试审批和重复请求处理，并断言
发布器未收到针对真实账户的请求。不要仅为
查明是否存在未文档说明的空操作而运行修改性探测。

## 练习与检查

根据上述场景，写出一个三步方案：向人工审核者展示草稿和
目标，记录审批，然后安排已批准内容的发布。
现在假设排期调用超时。不要盲目再次写入：
先检查现有帖子和提供商的重试契约。仅靠提示词
无法强制执行审批；必须通过策略层或单独的凭据
来强制执行。

如果只读发现请求失败，请查看提供商的认证和
协议文档。不要通过向真实
账户发布内容来探测权限。没有文档说明的沙盒时，请仅进行纸面练习。

## 总结

- 发布步骤从浏览器转移到了编写内容的同一对话中，而先起草的习惯让人工审核者继续参与其中。要准确理解这意味着什么：草稿是一种约定，而不是一道边界。同一凭据既能安排发布，也能直接发布，因此任何需要真正审批关卡的人，都必须在工具接口之外强制执行——使用单独的凭据，或在服务器前设置策略层。
- 每个网络之间的差异——媒体要求、串帖、回复控制——由服务器统一处理，而不必由每个与之交互的代理分别处理。
- 供应商文档说明支持与多个客户端集成。某个特定
  集成是否支持当前协议的发现或 CIMD，必须
  单独核实；此处两者均未得到验证。

## 参考资料

- [Publora MCP Server (源代码)](https://github.com/publora/mcp-server)
- [Publora API 和 MCP 文档](https://docs.publora.com)
- [MCP 注册表条目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 规范——授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 规范——工具与注释](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 下一步

- 上一个可选案例： [API 管理](./apimsample.md)
- 返回： [案例研究概览](./README.md)
- 案例之后： [高级主题](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->