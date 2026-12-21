# 缓存目录，同时不共享租户数据

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计用时:** 45–60 分钟，不包括设置
和下载。使用 CPython `3.13.17` 以及官方 `mcp` SDK `2.3.0`.

开始之前，请先完成 [分页课程](../pagination/README.md).
本课程使用相同的目录概念和命令。

了解服务器如何告知客户端结果在多长时间内保持新鲜，以及谁可以
复用它。然后观察 SDK 客户端如何从缓存中提供重复读取的结果。可运行的
服务器 [服务器](../../../../04-PracticalImplementation/caching/server.py) 和 [客户端](../../../../04-PracticalImplementation/caching/client.py) 使用官方 SDK。
一个 [TypeScript 移植版](typescript/README.md) 使用
TypeScript SDK 运行相同的场景。

## 学习目标

- 为结果设置 `ttlMs` 和 `cacheScope` ，或从服务器级提示中填入这些值。
- 预测哪些客户端调用会到达服务器，哪些会从缓存中提供，
  并通过统计请求次数来验证。
- 为单次调用选择 `cache_mode` 值： `use`, `refresh`，或 `bypass`.
- 当缓存存储由多个用户共享时，将私有结果限制在同一授权上下文内
  。
- 收到更改通知时，使仍然新鲜的条目失效；绝不缓存
  多轮往返 (MRTR) 重试。
- 分别衡量提示前缀稳定性和目录缓存命中率。

## 为什么要缓存？

客户端常常会多次请求相同的列表或资源：每次模型轮次之前、
重新连接之后，或者用户打开面板时。如果答案
没有变化，每次请求都会浪费时间和服务器容量。
[缓存规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) 允许服务器为完整结果附加两个提示：

| 字段 | 含义 | 本课程中的示例 |
| --- | --- | --- |
| `ttlMs` | 客户端可以将结果视为新鲜状态的毫秒数。 `0` 表示立即过期。 | 目录列表： `60000`。实时状态： `0`. |
| `cacheScope` | `"public"` 如果结果不含特定用户的数据， `"private"` 如果包含，则为。 | 目录项： `public`。个人资料： `private`. |

服务器 <strong>必须</strong> 在来自以下方法的完整结果中包含这些提示：
`server/discover`、四种列表方法，以及 `resources/read`。
`input_required` 来自
[多轮往返交换](../../03-GettingStarted/18-multi-round-trip/README.md)
的结果不可缓存。

### TTL 不是轮询间隔

将 `ttlMs` 视为最佳食用日期，而不是闹钟。客户端在需要数据时检查
新鲜度，只有副本过期时才重新获取。
规范规定，客户端 <strong>不应</strong> 将 TTL 视为触发自动后台重新获取的轮询间隔
。选择
轮询 **时，必须** 应用抖动和退避。

冷、热和过期测试会验证这一点：条目过期后，
在代码再次读取条目之前，请求次数不会变化。

## 运行完整示例

在此目录中，使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

客户端会将服务器作为子进程启动，多次读取一些资源，
并打印返回内容。每个服务器响应都带有一个数字，
每当读取请求到达服务器时，该数字就会递增。数字重复表示
客户端从缓存中提供了该次读取结果：

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

实际输出会缩进并分成更多行。可以这样理解：

- 第二次读取目录项命中缓存，因此重复了响应 1。
- 实时状态的 `ttlMs: 0`为 0，因此两次读取都会到达服务器。
- 第三次读取个人资料时使用 `cache_mode="refresh"`。它获取响应 5
  并将其存储，因此第四次读取会复用响应 5。

如果 PowerShell 阻止激活，请对每条命令运行 `.\.venv\Scripts\python.exe` 代替
。 `python` 。

## 了解服务器

[server.py](../../../../04-PracticalImplementation/caching/server.py) 使用底层 SDK `Server` 并以两种
方式设置提示：

- **服务器级提示.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  会在每个 `resources/list` 页面填充这两个字段。规范要求
  同一列表的每个页面使用相同的 `cacheScope`，服务器级提示
  可以确保这一点。
- **单结果值.** 处理程序会在每个 `resources/read` 处理程序返回 `ttl_ms` 和
  `cache_scope` ，因为每个 `ReadResourceResult`都需要
  不同的值。处理程序设置的字段始终优先于服务器级
  提示。

| 资源 | `ttlMs` | `cacheScope` | 原因 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 对所有人都相同，而且很少变化。 |
| `account://profile` | `30000` | `private` | 内容取决于请求者。 |
| `status://live` | `0` | `private` | 每次读取都会变化。 |
| `report://export` | `30000` | `private` | 先通过多轮往返交换请求一种格式。无论提示如何设置，客户端都不会缓存它。 |

`resources/list` 会每次返回这六个资源中的三个，因此第二个
页面带有游标 `catalog-v1:3`。个人资料和报告文本会注明
接收结果的 `build_server(caller=...)` 调用者。此参数代表身份验证中间件解析出的
身份；默认为“已登录用户”。
。

只有当结果不包含任何特定于调用者的内容时，才选择 `public` 。
即使原始请求经过身份验证，共享网关或代理也可以向任何用户提供公共结果。
。

## 了解客户端

SDK `Client` 默认会缓存。 `Client(server, mode="2026-07-28")` 使用
该客户端的私有内存存储，并遵循服务器的提示。即使没有共享存储，
也要在客户端的整个生命周期内保持其授权上下文固定。传入
即可关闭缓存。 `cache=None` 。

客户端只缓存：

- 的 <strong>第一页</strong> ，即 `tools/list`, `prompts/list`, `resources/list`，以及
  `resources/templates/list`。带游标的后续页面始终会到达服务器。
  空字符串游标也算游标，而不是第一页。
  。
- `resources/read` 结果，按 URI 为键。

传入 `meta` 的调用始终会到达服务器，然后替换
缓存条目。

### 绝不缓存 MRTR 重试

一次 [多轮往返交换](../../03-GettingStarted/18-multi-round-trip/README.md)
会先以 `resultType: "input_required"`响应请求，然后客户端使用
重试 `inputResponses` 并返回 `requestState`。规范规定，中间
结果（带有 `resultType: "input_required"` ）不可缓存，也不包含
缓存提示。规范还规定，通过多轮往返请求机制重试请求所产生的结果——也就是携带
或
`inputResponses` 的请求—— `requestState`—<strong>不得</strong> 缓存，因为这些结果依赖于
不属于缓存键的输入。

`report://export` 说明了原因。其最终结果带有 `ttlMs: 30000` 和
`cacheScope: "private"`，但文本取决于用户选择的格式。
如果客户端仅按 URI 缓存，那么下一次读取就会复用
之前的答案，而不会再次询问。

Python SDK 客户端会替你遵循这条规则。它绝不会缓存通过
获得的结果 `input_required`，而使用
`input_responses` 或 `request_state` 预置的调用始终会到达服务器，不会
读取或写入缓存。每一轮都算作实际请求：读取
两次会 `report://export` 四次到达服务器。

### 选择缓存模式

每个可缓存调用都接受一个 `cache_mode`:

| `cache_mode` | 读取缓存？ | 写入缓存？ | 适用场景 |
| --- | --- | --- | --- |
| `"use"` (默认) | 是 | 是 | 常规读取。 |
| `"refresh"` | 否 | 是 | 你知道数据已更改，例如在你自己的写入操作之后。 |
| `"bypass"` | 否 | 否 | 你需要一次性获取最新答案，但不想影响缓存。 |

### 条目被逐出时

TTL 并非条目变旧的唯一原因。客户端还会逐出：

- 当续页游标返回 `-32602`
  (`Invalid Params`)时，逐出列表的第一页。规范规定，如果游标变得
  无效，客户端 <strong>应</strong> 丢弃所有已缓存页面，并从
  开头重新获取。
- 在
  `subscriptions/listen` 流上收到匹配的更改事件时，逐出列表或资源。
  [订阅课程](../../03-GettingStarted/19-subscriptions/README.md)
  会介绍该数据流本身。

### 收到更改通知时失效

规范规定，如果收到相关通知时缓存响应仍然新鲜，
该通知 <strong>会使</strong> 缓存的
响应失效，并应将其视为立即过期。在 `2026-07-28`中，更改
通知会通过 `subscriptions/listen` 流送达，因此只有在
块打开时，才会收到这些通知。 `client.listen(...)` 。

在 Python SDK 中，此失效操作会 <strong>自动</strong>. 完成。你无需编写任何
逐出代码。监听流打开时，客户端会在循环接收到事件之前逐出匹配的
条目：

| 事件 | SDK 逐出的条目 |
| --- | --- |
| 工具列表已更改 | 缓存的 `tools/list` 第一页。 |
| 提示列表已更改 | 缓存的 `prompts/list` 第一页。 |
| 资源列表已更改 | 缓存的 `resources/list` 和 `resources/templates/list` 第一页。列表更改不会逐出 `resources/read` 条目。 |
| 资源已更新 | 仅缓存的 `resources/read` 该 URI 对应的条目。 |

因此，事件之后的下一次读取恰好会到达服务器一次，而
再之后的读取又会命中热缓存。如果你通过其他方式（例如
Webhook）得知更改，可以在下一次读取时自行传入 `cache_mode="refresh"` 。

`build_server(bus=...)` 会将 `subscriptions/listen` 处理程序连接到
内存事件总线，因此测试可以在条目仍然新鲜时发布更改。
。

## 安全地共享缓存存储

共享存储的网关或多用户主机必须区分 **授权
上下文，**, 而不仅仅是用户。同一主体可能具有不同的范围、
租户、凭据或有效权限。规范规定，私有
缓存 <strong>不得</strong> 跨授权上下文共享，包括
不同的访问令牌。

中的 `AuthorizationContext` 辅助函数 [client.py](../../../../04-PracticalImplementation/caching/client.py) 会创建一个分区，依据包括颁发者、主体、租户、受众、有效范围、凭据
标识以及授权策略版本。它会在对字段进行哈希处理前排序范围，
因此范围顺序不会改变分区。
。

此可运行的配置示例使用 **测试装置，**, 而非真实的
身份验证。在应用程序中，应在验证凭据并解析有效权限后，
从可信的身份验证和授权中间件填充每个字段：
：

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` 使用自定义存储时必须提供。切勿只使用主体
  ID，也不要信任 `clientInfo`、工具参数或未经验证的令牌声明来
  选择它。对字段进行哈希处理并不能验证凭据或授予权限。
- `credential_id` 是由可信中间件分配给
  一个已验证凭据的不透明标识符。即使主体和范围未变，令牌轮换时也要更改它。
  不要将承载令牌放入缓存键或日志中。
- `policy_revision` 会在有效授权发生变化时改变，例如
  权限被撤销但没有更换令牌。本示例使用基于范围的
  策略；请纳入策略所依赖的任何其他角色或声明，或者在无法可靠识别等效
  上下文时禁用缓存复用。
- 每当 `Client` 出现新的分区时，都要构造一个新的 **，当这些** 上下文
  字段中任意一个发生变化时都如此，包括同一主体的范围缩减。
  授权发生变化后，不要复用旧客户端。
- `target_id` 标识服务器。使用自定义存储时，如果
  服务器不是 URL（例如 stdio 子进程），则必须提供此项。

查找缓存的私有数据前，请先进行身份验证和授权。TTL
不会延长凭据的有效期，也 `cacheScope` 不能取代
按资源实施的访问控制。本实验中的配置文件文本和上下文值都是
测试夹具；本实验不会实现令牌验证器或权限服务。

> [!WARNING]
> `share_public=True` 会提供服务器标记为 `"public"` 的条目给每个
> 同样启用此功能的分区。只有在你信任服务器会正确
> 标记结果时才启用此功能。错误标记的私有结果会在用户之间
> 泄露。无论此设置如何，私有条目都不会共享。

## 统计到达服务器的请求

如果缓存测试只检查客户端状态，即使客户端仍然
调用服务器，或者将一个调用方的数据提供给另一个调用方，测试也可能通过。本实验的
服务器会记录其处理程序收到的每个请求，记录形式为 `(method, cursor or
URI)` 对，位于 `Counters.requests`中。TypeScript 移植版也会在
中 `RequestLog`保留相同的记录。每个测试都会检查该记录，并使用测试时钟，
而不是等待 TTL 到期。

| 场景 | 到达服务器的请求 | Python 测试 | TypeScript 测试 |
| --- | --- | --- | --- |
| 冷读 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 内的热读 | 额外 0 次 | 相同测试 | 相同测试 |
| 过期读取 | 下一次读取时多 1 次。仅发生过期不会发送请求。 | 相同测试 | 相同测试 |
| 不同游标 | 第一页请求 1 次，之后每次继续调用都请求 1 次，即使游标重复也一样 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游标 `""` | 1 次，以游标形式发送。不会提供缓存的第一页。 | 相同的 Python 测试，以及 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共享存储上的调用方切换 | 私有配置文件会针对每个授权上下文请求 1 次，因此两个调用方共请求 2 次。双方都不会看到对方的条目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 列表仍然新鲜时资源列表发生变化 | 额外 1 次，仅一次。之后的读取会再次命中缓存，已读取的条目仍保留在缓存中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 资源已更新 | 仅针对该 URI 额外请求 1 次 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交换或种子重试 | 每一轮、每次都如此：每次完成读取请求 2 次，每次种子重试请求 1 次 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

这个 [TypeScript 移植版](typescript/README.md) 有一些差异，你可以
从计数中看出来。它的客户端在不带游标的
`listResources()` 调用中会遍历所有页面并缓存合并后的列表，因此冷读列表会发送两次
请求。它不会在发生 `-32602`时逐出缓存页面，因此本实验会自行刷新
这些页面。它的 `readResource()` 也会缓存通过
`input_required`获得的结果，因此 TypeScript 实验会在缓存之外驱动 MRTR 轮次。

### 单独衡量提示前缀的稳定性

目录缓存命中可节省一次 MCP 请求。模型提供商的提示缓存
节省的是其他资源：只有当提示开头与上次完全
逐字节相同时，它才会复用已完成的工作。这是两个不同的指标，
因此要分别衡量。

[client.py](../../../../04-PracticalImplementation/caching/client.py) 会将目录呈现为模型提示文本，并使用
`catalog_prompt_prefix()`。它保留服务器的顺序，并排除
每次获取时都会变化的内容。在五轮模型交互中， (依次为冷读、热读、过期读取、
列表发生变化后读取，然后再次热读),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
记录这两个指标：

| 衡量指标 | 五轮中的结果 | 原因 |
| --- | --- | --- |
| 目录缓存命中率 | 5 次第一页读取中命中 2 次 | 过期和列表变更都会导致重新获取。 |
| 稳定的提示前缀 | 1 个不同的前缀 | 目录内容没有变化，因此重新获取后呈现的字节内容相同。 |
| 带有获取时间戳的前缀 | 5 个不同的前缀 | 一个易变值就会破坏提示缓存复用，即使缓存命中也一样。 |

目录命中率低并不一定会让你无法复用提示缓存，而
命中率高也不保证能够复用。实践中：根据目录内容
按稳定顺序生成面向模型的文本，并将时间戳和请求
ID 排除在提示前缀之外。提示缓存属于模型提供商，
而非 MCP；本实验不会调用模型或衡量提供商的缓存。

### 验证隔离测试确实能发现问题

实践中：编写隔离测试后，破坏它所保护的代码，
并确认测试因预期原因失败。在
[client.py](../../../../04-PracticalImplementation/caching/client.py)中，将 `cache_partition()` 改为对
所有上下文都返回同一个字符串，然后运行：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

这样 Bob 就会收到 Alice 缓存的配置文件，测试也会失败。输出
包括：

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

继续之前，请撤销更改并再次运行测试。如果分区值为常量时测试仍然
通过，就不能证明调用方之间相互隔离。

## 验证行为

这些 [缓存测试](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 会使用真实 SDK
客户端连接此服务器。测试使用测试时钟，而不是等待。它们
会验证以下内容：

- 列表提示在恰好经过 `ttlMs` 后一直有效，然后重新获取。
- 继续页面始终会请求服务器，过期游标会逐出
  缓存的第一页。
- `ttlMs: 0`, `refresh`和 `bypass` 的行为符合上表所述。
- 在共享存储中，第二个主体会重新获取私有结果。如果两个客户端都启用了
  `share_public` ，则会复用公共结果，但
  不会复用私有结果。
- 只有在授权上下文相同的情况下，同一主体才会复用私有条目。
  权限范围缩小、凭据轮换、策略版本
  更改或租户不同，都会强制重新读取，即使启用了 `share_public=True`.
- 冷读、热读和过期读取、不同游标、调用方切换、列表
  变更、资源更新和 MRTR 轮次，发送的请求数都与
  [请求计数表](#count-the-requests-that-reach-the-server).
- 所列完全一致。
  提示前缀稳定性与目录缓存命中
- 率分开衡量：五轮中前缀相同，只有其中两轮命中缓存。

文档中的客户端会打印前面所示的输出。 [分页测试](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 会检查
空游标和省略游标是否分别处理。

在此目录中运行 Python 测试套件：

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

如需在 TypeScript 中运行相同场景，请参阅
[TypeScript 移植版](typescript/README.md).

## 继续学习

**检查:** 服务器返回 `ttlMs: 300000` 有效期为 `tools/list`。你的
客户端应该每五分钟 `tools/list` 调用一次吗？不应该。TTL 告诉客户端其副本
会保持新鲜多长时间。下次需要列表时，如果副本已过期，再重新获取。
。

接下来，学习变更事件如何在
[订阅课程](../../03-GettingStarted/19-subscriptions/README.md)中取代轮询，或者
返回 [实践实现](../README.md).

## 源材料

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`和 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 以及 `@modelcontextprotocol/server@2.4.0`
  请参阅 [TypeScript 移植版](typescript/README.md).
- [缓存规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  以及 [2026-07-28 更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分页规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->