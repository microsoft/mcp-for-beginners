# 能力矩阵：各语言能证明什么

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本页展示了本课程在各语言中验证了哪些 MCP `2026-07-28` 行为，以及如何验证。每个单元格属于以下类别之一：
：

- <strong>已测试</strong>: 示例 CI 中有测试覆盖该行为，并且会因正确的原因失败。
  单元格会注明测试名称。
- <strong>预期不支持</strong>: 固定版本的 SDK 不提供此功能。这是
  已知限制，并非故障。
- <strong>未实现</strong>: 课程中没有这一组合的示例。单元格会注明
  原因。
- <strong>未验证</strong>: 有示例或代码片段，但此仓库中没有测试
  执行该行为。单元格会注明原因。

Go 列仅供参考。本课程没有 Go 学习路径，因此 Go 列不
接受评估。请参阅 [Go 和 Ruby 参考说明](cards/reference-go-ruby.md).

上次检查日期：2026-12-05，依据 [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0，TypeScript 2.4.0（Node adapter 2.1.2），C# 2.4.1，Java
2.2.0，Rust `rmcp` 3.12.1。所有“已测试”单元格均在本地示例 CI
运行中通过，运行日期为 2026-12-04 和 2026-12-05。

> [!IMPORTANT]
> 此矩阵不保证覆盖所有单元格。Java 2.2.0 的现代 API 不支持 Tasks，
> 两个托管 Foundry 端点未证明其线协议版本，且课程没有 Go 模块。仅针对已标记的稳定
> MCP 版本重新校准本页。
> 。

## 核心协议

| 行为 | Python | TypeScript | C# | Java | Rust | Go (参考) |
| --- | --- | --- | --- | --- | --- | --- |
| 共享的九步线协议交互记录：发现， `_meta`, `-32022`, `tools/list` 作为首个现代请求，身份信息为可选 | 已测试： [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) 针对 `solution/python` | 已测试： `npm test` 运行 `test_transcript.py` 针对 `solution/typescript` | 已测试： `test_transcript.py` 针对 `solution/dotnet` | 已测试： `test_transcript.py` 针对 `solution/java` | 已测试： `test_transcript.py` 针对 `solution/rust` | 仅供参考 |
| 在多个副本间绑定到调用方的无状态句柄 (M1) | 已测试： [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | 已测试：通过同一脚本 `npm test` | 已测试：用同一脚本针对 `solution/dotnet` | 已测试： `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | 已测试： `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | 仅供参考 |
| stdio 上逐请求进行版本检查 (M2) | 已测试： `17 test_protocol.py` | 已测试，使用了带说明的变通方案：SDK 2.4.0 `serveStdio` 仅检查第一个请求。请参阅 [TypeScript 说明卡](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | 已测试： `17 test_protocol.py` | 已测试： `17 test_protocol.py` | 已测试： `17 test_protocol.py` | 仅供参考 |
| SDK 客户端固定使用指定版本 (`ProtocolVersion`，可为空的结构化输出，带注释的内容) | 已测试： [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | 已测试： [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | 已测试： [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | 未验证：Java 说明卡展示了现代客户端，但只有服务器和 URL 客户端有测试 | 已测试： `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | 仅供参考 |
| 旧版对端回退、静默降级防护、不支持与失败的区分 (课程 3.20) | 已测试： [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)，共 25 项测试，包括带日期的远程证据检查 | 已测试： [`solution/typescript`](solution/typescript/README.md), 30 `node --test` 种情况，包括绝不触发降级的权限错误以及错误的 `structuredContent` | 已测试： [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`，7 项检查；SDK 在 stdio `-32010` 探测错误时会回退，因此实验包装器会拒绝这种行为 | 已测试： [`solution/java`](solution/java/README.md)，在 SDK 2.2.0 现代 API 上运行的 19 项 JUnit 测试；没有自动回退，因此降级必须显式选择，严格客户端会明确报错 | 已测试： [`solution/rust`](solution/rust/README.md), 13 `cargo test` 种情况； `Discover` 拒绝 `-32010`, `Auto` 回退 | 仅供参考 |
| 上游一致性， `0.2.0-alpha.12` 针对 `c37eec8` | 已测试：两种角色各有 32 个必需的 SDK 客户端场景和负向控制，位于 [`conformance.yml`](../../../../.github/workflows/conformance.yml)。参考测试装置通过了 37 项/项必需的服务器场景，且未设置基线；这并不代表认证了规范中的 basket 服务器，该服务器仍保留 29 项标记为 `not implemented in lesson scope`. [一个客户端测试框架 mock 明确属于旧版](../../.github/conformance/README.md#sdk-client-and-negative-client) | 未实现：按设计仅有一种规范语言 | 未实现：按设计仅有一种规范语言 | 未实现：按设计仅有一种规范语言 | 未实现：按设计仅有一种规范语言 | 仅供参考 |

## 交互模式

| 行为 | Python | TypeScript | C# | Java | Rust | Go (参考) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`，使用新的请求 ID 和不透明的绑定状态 (M7) | 已测试： [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | 已测试： `npm test` 运行 `18 test_protocol.py` | 已测试： `18 test_protocol.py` 针对 `solution/dotnet` | 未实现：Java 3.18 示例仅包含 URL 模式客户端 | 未实现：没有 Rust 3.18 示例； [Rust 说明卡](cards/rust.md) 列出了支持 MRTR 的响应类型 | 仅供参考 |
| 未知 `resultType` 已拒绝；对于更早的对端，缺失表示已完成 (M8) | 已测试： [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 未实现 | 未实现 | 已测试： [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) 重写一个 `resultType` | 未实现 | 仅供参考 |
| URL 模式的 elicitation：确切目标地址、同意、无预取、针对结果的重试 (m11) | 已测试： [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 未实现 | 未实现 | 已测试 (客户端一致性): `UrlClientTest` 以及 `parity_check.py` | 未实现 | 仅供参考 |
| `subscriptions/listen`：确认、筛选、重新监听、不重放；在调用流上报告进度 (M4、M9) | 已测试： [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 未实现：要求简述指定使用 TS 或 Python | 未实现 | 未实现 | 未实现 | 仅供参考 |
| 跨授权上下文的私有缓存； `listChanged` 仅失效一次 (m5) | 已测试： [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | 已测试： [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 未实现 | 未实现 | 未实现 | 仅供参考 |

## 扩展

| 行为 | Python | TypeScript | C# | Java | Rust | Go (参考) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (稳定) 并提供文本回退 | 未实现 | 已测试： [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | 未实现 | 未实现 | 未实现 | 仅供参考 |
| Tasks (Beta)：选择启用、轮询、 `tasks/update`、取消、调用方绑定、重启 (M6) | 已测试： [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | 未实现 | 已测试： [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) ，使用 `ModelContextProtocol.Extensions.Tasks` | 预期不支持：Java SDK 2.2.0 的现代 API 不支持 Tasks | 未实现 | 仅供参考 |
| 启用或不启用扩展时的扩展协商 (m1) | 已测试： `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | 未实现 | 已测试： `SelfTest.cs` | 预期不支持：没有 Java 扩展测试覆盖此项 | 未实现 | 仅供参考 |
| 事件 (Beta) 可选 | 已测试： `test_events.py` | 未实现 | 未实现 | 未实现 | 未实现 | 仅供参考 |
| 企业托管授权和客户端凭据 (稳定) | 已测试： [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已测试： [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts)，仅覆盖核心契约 | 未实现 | 未实现 | 未实现 | 仅供参考 |

## 传输、网关和授权

| 行为 | Python | TypeScript | C# | Java | Rust | Go (参考) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` 与正文匹配； `400` 使用 `-32020` (m4) | 已测试： [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | 已测试： [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 未实现 | 未实现 | 未实现 | 仅供参考 |
| 投影的标头从不授予授权；范围拒绝和权限提升 | 已测试： `test_gateway.py` | 已测试： `gateway.test.ts` | 未实现 | 未实现 | 未实现 | 仅供参考 |
| 跨跃点传递 W3C trace context (m2) | 已测试： `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 已测试： `gateway.test.ts` | 未实现 | 未实现 | 未实现 | 仅供参考 |
| RFC 9207 `iss` 在令牌请求前进行检查 (m7) | 已测试： `test_gateway.py` 权限提升测试； `test_enterprise_auth.py` | 已测试： [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | 未实现 | 未实现 | 未实现 | 仅供参考 |
| 优先使用 CIMD，DCR 作为兼容性回退 (D4、m8) | 已测试： `test_enterprise_auth.py` 注册测试 | 已测试： [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | 未实现 | 未实现 | 未实现 | 仅供参考 |

## 远程观察结果

在 **2026-12-05 01:47 UTC**, Python `mcp==2.3.0` 观察了 Microsoft 公共
Learn 端点。 [带日期的捕获记录和复现步骤](remote-observations/README.md)
区分了失败的现代探测与显式选择的旧版连接。

| 远程行为 | 证据和状态 |
| --- | --- |
| July `server/discover` | 观察到不支持：HTTP 200 返回了 `-32601`。严格客户端拒绝降级；未能确认 July 支持此功能。 |
| 旧版初始化和目录列表 | 观察结果：另一个独立连接协商了 **2025-06-18** 并列出了三个公共工具。没有调用任何工具。 |
| 授权、订阅、扩展和工具执行 | 未验证：仅有元数据；未测试已公布的功能。 |
| Foundry Toolbox 托管端点 | 未验证：未使用项目端点或凭据。 [3.16](../16-foundry-toolbox/README.md) 以及 [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) 仍有各自的注意事项；其客户端在 CI 中使用本地测试装置。 |
| Inspector、VS Code 和其他交互式主机 | 此观察未验证这些主机：它使用的是 Python SDK 客户端，而非这些主机。 |

本地 `RemoteObservationTests` 会在不发起联系的情况下检查这些捕获记录
Microsoft Learn，包括一项否定性断言；但两者都不能证明 7 月的
支持。托管端点可能独立于其 SDK 或这些快照发生变化；不要将观察结果提升为协议保证。
快照；不要将观察结果提升为协议保证。

## 如何更新此页面

1. 只有在添加或更改单元格时，才需提供示例 CI 会运行的测试，或说明
   未验证的原因。
2. 记录日期以及你检查过的 SDK 固定版本。
3. 如果某个 SDK 添加了一项原本 <strong>预期不受支持的功能</strong>, 更改单元格
   只有在测试通过后。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->