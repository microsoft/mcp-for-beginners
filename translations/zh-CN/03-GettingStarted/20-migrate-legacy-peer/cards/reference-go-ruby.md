# Go 和 Ruby 参考说明

> 本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这些是参考说明，不是课程轨道。本课程没有 Go 或 Ruby
解决方案，因此这里没有可用于对照共享转录的内容。每条
说明都回答迁移团队通常会提出的一个问题，并附有指向相应
版本的链接。

> [!NOTE]
> **未经验证:** 本实验未安装或运行 Go 和 Ruby。以下所有
> 陈述均摘自或转述自所链接的带标签源码和版本
> 说明。

## Go 1.9.0：有状态 HTTP 会悄然协商降级

Go SDK 1.9.0 是一个修复和强化版本。其
[版本说明](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
称其“没有新增协议修订： `2026-07-28` 仍是最新版本
SDK 会协商该版本”。对 2026-07-28 的支持是在
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
中加入的，该版本说明指出了需要检查的设置：

> 可流式 HTTP 传输仅在协议版本为
> `2026-07-28` 时接受请求。如果你想 `StreamableHTTPOptions.Stateless = true`通过 HTTP 暴露新协议，请将
> 设为；如果你想 `Stateless = true`保留有状态会话，客户端将协商降级到
> 。 `2025-11-25`.

该字段是 `Stateless bool` ，位于 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 中的 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
其注释将此字段与无会话 MCP 联系起来
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。在
无状态模式下，处理程序仅接受 `POST`，而 `GET` 和 `DELETE` 会获得
`405 Method Not Allowed` (L157、L414-423).

**这对本实验为何重要.** 有状态的 Go 服务器不会让现代
客户端失败。它会作出响应，而客户端最终使用 2025-11-25。Python SDK 2.3.0 甚至
为这种情况添加了一条注释：服务器作出响应， `server/discover` 但
没有声明任何较新的版本 (“go-sdk 的有状态流式默认行为就是
如此”) ，会导致 `initialize` 回退 (`mcp/client/_probe.py` L104-111)。这正是本实验的
防护所捕获的静默降级。如果你 `require_modern()` 迁移 Go HTTP 服务器，请设置
并检查跟踪记录，而不只是 `Stateless = true` 检查构建结果。
Ruby 1.13.0：支持多个进程的订阅总线

## Ruby SDK

新增了可插拔订阅总线
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
PR
([。它解决的是扩展性问题： #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))流存在于
接受它的进程中，因此由另一工作进程或 `subscriptions/listen` 副本发布的更改永远无法到达它。该 PR 称这是“现代生命周期中
最后一处跨进程状态”。
将总线传递给可流式 HTTP 传输，并使用
关键字参数

- v1.13.0 中的 L262 `subscription_bus:`
  它必须响应
  ([`streamable_http_transport.rb` 和](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  ，否则传输会抛出 `publish` L380-382 `subscribe`。
  `ArgumentError` (默认值).
- 是进程内总线 `MCP::Server::SubscriptionBus` L30-50
  ([`subscription_bus.rb` 。](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 订阅指南 [展示了一个基于 Redis 的总线示例。SDK 不附带任何代理适配器。](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  与 Python 进行比较

**订阅课程.** 使用 Python 的
[，并指出负载均衡器后方的副本需要](../../19-subscriptions/README.md) 一个
`InMemorySubscriptionBus` 由共享发布-订阅服务支持的总线。Ruby PR
称它移植了与 Python 的 `SubscriptionBus` 以及 TypeScript 的
相同的接口。三者的设计问题都相同：哪个 `SubscriptionBus` 进程持有该流，以及如何将其他地方发生的更改传递给它？
`ServerEventBus`层级不代表功能承诺
在

## SDK 列表

中，Go 和 Ruby [都属于 Tier 1。](https://modelcontextprotocol.io/docs/sdk)SDK 层级页面
指出，Tasks 等协议扩展“并非任何层级的必备要求”。请查看 [各版本的说明，确认是否包含所需功能。](https://modelcontextprotocol.io/community/sdk-tiers)
返回
课程概览

。 [课程概览](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->