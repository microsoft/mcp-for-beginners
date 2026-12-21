# 无状态请求与显式句柄

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在服务器 A 上创建购物篮，然后在服务器 B 上添加文档。普通的
轮询网关会在没有粘性路由的情况下交替转发请求。购物篮是
应用数据，而非协议会话。

## 学习目标

- 通过 STDIO 发现服务器并选择受支持的协议版本。
- 发送独立的请求元数据和匹配的 HTTP 路由标头。
- 在调用之间传递服务器签发的句柄，并对每次使用进行授权。
- 用允许列表中的文档参数替代 Roots。
- 观察 `resultType`、私有缓存提示以及线路上的版本错误。

## 前提条件

完成 [你的第一个服务器](../01-first-server/README.md) 和
[你的第一个客户端](../02-client/README.md)。选择一种本地实现：

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模块化软件包 2.4.0；Node 适配器 2.1.2 | [TypeScript 解决方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 集成 2.4.1 | [C# 解决方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2，Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (现代 API) | [Java 解决方案](solution/java/README.md) |
| Rust | Rust 1.100.1，edition 2024 | `rmcp` 3.12.1 | [Rust 解决方案](solution/rust/README.md) |

无需云资源、模型 API 或私有凭据。首批
稳定支持这些功能的 SDK 版本记录在
[支持下限表](../../working/mcp-2026-07-28-migration.md#sdk-support).
这些示例固定使用较新的仓库目标版本，而没有降级到这些
下限版本。五种服务器都通过相同的 `test_protocol.py` 和
`test_transcript.py` 线路检查。Java 和 Rust 移植版只涵盖核心
交互：发现、每个请求的 `_meta`, `-32022`、有序的 `tools/list`,
以及购物篮句柄。它们的 README 列出了未涵盖的内容。

## 运行练习

在所选解决方案文件夹中，按照其设置命令操作。先运行客户端：
它会启动一个真实的 STDIO 服务器并探测发现功能，而不是假定固定的软件包版本就能证明兼容性。在 HTTP 模式下，在一个终端中启动服务器，
并在另一个终端中运行客户端，
并在另一个终端中运行客户端，使用 `--url http://127.0.0.1:8017/mcp` 运行。

HTTP 程序会在一个进程中启动两个独立的 MCP 监听器和一个网关。
两个监听器共享一个有界的应用存储。程序会输出：

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

客户端创建一个购物篮，并传递其不可预测的 `basket_id` 给
`add_document` ，并附上 `document: "guide"`。输出包含 `guide`；Python 还会
输出 `Created on A; continued on B` (可以反转顺序).
协议测试断言，在每种语言中，创建和后续操作都会到达不同的
副本。

每个 HTTP 请求都携带 `Mcp-Method`, `MCP-Protocol-Version`，并且对于
`tools/call`, `Mcp-Name`也会携带。网关会保留这些标头；SDK 会检查它们是否与 JSON-RPC 封装中的信息相符。元数据包含协议版本、客户端
能力和客户端信息，包含于
每个 <strong>每次</strong> 调用中。

## 重要边界

> [!WARNING]
> 公开字符串 `Bearer local-alice` 和 `Bearer local-bob` 只是用于教学的
> 身份标识，并非生产环境中的身份验证信息。任何知道它们的本地用户都可以冒充任一身份。所有监听器都绑定到 loopback，限制 Host，
> 并且只接受
> 标头，用于 `http` 或 `localhost` 。 `127.0.0.1`.
> 空值、格式错误的值以及其他 Origin 都会被拒绝。不要公开或隧道转发这些端点。
> 不要公开或隧道转发这些端点。

STDIO 进程边界提供固定身份 `local-process`.
既不是 `clientInfo` ，也不是工具参数能够确立身份。未知的
HTTP 教学凭据会在 SDK 处理程序运行前被拒绝。

购物篮属于创建者，五分钟后过期，并且只包含允许列表中的文档键。其他身份无法使用它。可以把
看作领取凭证，而不是打开他人购物篮的钥匙：它告诉服务器你指的是哪个购物篮，但并不能证明你有权使用它。
`basket_id` 看作领取凭证，而不是打开他人购物篮的钥匙：它告诉服务器你指的是哪个购物篮，但并不能证明你有权使用它。
服务器每次调用时都会将调用者的身份与购物篮所有者进行核对。
服务器每次调用时都会将调用者的身份与购物篮所有者进行核对。
`../private.txt`
不是可打开的路径，而是一个未知键。重复添加不会产生重复项。存储最多容纳 100 个有效购物篮，并会在重启时清空。
存储最多容纳 100 个有效购物篮，并会在重启时清空。

这 <strong>并非</strong> 分布式持久化示例：不同进程需要使用共享数据库，并以原子方式进行授权和更新。创建句柄
分布式持久化示例：不同进程需要使用共享数据库，并以原子方式进行授权和更新。创建句柄不是幂等的；响应不确定时，不要盲目重试。
不是幂等的；响应不确定时，不要盲目重试。

## 观察兼容性、缓存与故障

常规结果携带 `resultType: "complete"`。发现功能/列表结果会公开
SDK 缓存提示；本练习将工具列表设为 `ttlMs: 0`,
`cacheScope: "private"`。它既未实现缓存，也不声称缓存命中
具有隔离性。不要仅仅因为方法名称相同，就共享特定于调用者的缓存数据。
具有隔离性。不要仅仅因为方法名称相同，就共享特定于调用者的缓存数据。

测试会在一个全新的 STDIO 进程中发送不受支持的版本，并期望得到
`-32022`，然后演示版本拒绝后有效的 HTTP 请求。
此外，Python 客户端还会直接演示这种只读恢复方式。
TypeScript 自动协商仅允许 `2026-07-28`；C# 固定使用该版本。
没有任何实现会静默回退到旧版握手。

相同的测试还会检查稳定的工具顺序、缺失的元数据 (`-32602`),
、名称不匹配的标头 (`-32020`)、私有所有权、不允许的文档键、重复添加，以及实际 SDK 客户端的 HTTP 元数据。
、私有所有权、不允许的文档键、重复添加，以及实际 SDK 客户端的 HTTP 元数据。透明的测试记录器会将请求转发到真实的 SDK 服务器；它并不会
用模拟的 MCP 服务器替代真实服务器。独立的分块请求会绕过记录器，直接通过网关。缓冲请求时，TypeScript
用模拟的 MCP 服务器替代真实服务器。独立的分块请求会绕过记录器，直接通过网关。缓冲请求时，TypeScript
用模拟的 MCP 服务器替代真实服务器。独立的分块请求会绕过记录器，直接通过网关。缓冲请求时，TypeScript
网关会移除收到的分帧标头，以便 `fetch` 为下一跳进行分帧。

## Inspector 与源代码出处

按照语言 README 中的 Inspector 2.18.0 命令操作。显式选择现代模式，
因为 Inspector 默认使用旧版模式。 `tools/list` 应显示
`create_basket` 和 `add_document`; `tools/call create_basket` 返回一个句柄。
Inspector 命令会启动一个新的 STDIO 进程，因此句柄无法在不同的 CLI 调用之间保留。
如需此流程，请使用 SDK 客户端或测试。

有依据的 API 来源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 和
  `src/mcp/server/mcpserver/server.py`
  ([版本发布](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([源代码](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([源代码](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

请参阅 [版本控制规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
以及 [已弃用功能注册表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
记录的运行情况与限制见 [迁移报告](../../working/mcp-2026-07-28-migration.md).

## 接下来

继续学习 [多轮往返用户输入](../18-multi-round-trip/README.md),
，或者返回 [模块学习路径](../README.md#your-learning-path)，或研究
[直接提供商客户端](../03-llm-client/README.md) 以集成模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->