# 无状态 MCP 应用中的协议功能

本课针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
所有可执行 Python 示例均使用 **3.13.17** 以及官方 `mcp` SDK
**2.3.0**. 安装 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 以获取
`pytest` **9.2.0** 以及固定的依赖集。

**阶段 5 · 高级 · 预计 60–120 分钟**, 不包括设置、下载、
以及云资源配置。完成 [模块 09](../../09-CaseStudy/README.md),
然后准备 [本地测试环境](../README.md#run-and-validate).
生存时间 (TTL) 表示缓存结果可以重复使用多长时间。
JSON-RPC 是请求、响应和错误所用的消息格式。
服务器发送事件 (SSE) 通过 HTTP 传递服务器事件。

## 学习目标

- 无需初始化握手即可发现服务器功能。
- 使用工具、资源、资源模板和提示。
- 报告请求范围内的进度，并清理已取消的工作。
- 完成多轮往返请求 (MRTR).
- 区分协议错误与工具执行失败。
- 应用当前的缓存提示、日志记录规则和扩展边界。

## 运行实际示例

从 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

该 [服务器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[客户端](../../../../05-AdvancedTopics/samples/advanced_client.py) 是本
课的可执行源代码。客户端会通过真实的 stdio 子进程启动服务， `sys.executable`,
使用 `Client(..., mode="2026-07-28")`，并调用发现、工具列表、
资源读取、提示检索以及一个 elicitation 工具。它不会调用
`initialize()` 或公布 Roots、Sampling 或 Logging。

客户端会打印 `Protocol: 2026-07-28 complete`、工具列表、资源，
以及简报和观察工具的结果。测试命令会报告
通过/失败摘要。如果 `mcp` 导入失败，请从
该 [模块设置](../README.md#run-and-validate) 中激活环境，然后重新运行这些命令。

## 发现和请求元数据

`server/discover` 会公布支持的版本、功能以及服务器
身份。每个请求都会独立携带自己的版本和客户端
功能，位于 `_meta`中；建议提供客户端身份标识。SDK
会填入这些字段。发现操作不是经过身份验证的会话，也不代表授予权限。
不要把客户端身份元数据当作调用方身份的证明。

客户端会显式调用 `client.session.send_discover("2026-07-28")`,
验证返回的 `DiscoverResult`，并采用该结果。在 SDK 2.3.0 中，强制使用
现代模式可能会预先填入合成的发现信息；之后仅仅调用
`session.discover()` 并不能证明实际进行过线路探测。
采用真实结果会更新本地元数据，而不会创建协议
会话。

成功的普通结果会携带 `resultType: "complete"`。发现操作、
列表查询、资源读取和资源模板列表查询也会携带 `ttlMs`
和 `cacheScope`。TTL 为零表示不复用新鲜度。私有缓存数据
必须始终限于获授权的调用方，即使资源 URI 匹配也不例外。
返回确定性的工具顺序；不必按字母排序。

## MRTR

该 `prepare_brief` 工具需要一个非敏感的受众选项：

1. 客户端使用某个主题调用该工具。
2. 服务器会检查客户端的 elicitation 功能，并返回一个
   `InputRequiredResult` 其中包含一个 `elicitation/create` 请求和对象架构。
3. 客户端收集受众信息，并使用
   `inputResponses`重试同一个工具，同时采用新的 JSON-RPC 请求 ID。
4. 服务器读取 `ctx.input_responses`，验证答案，并返回
   已完成的简报。

高级 `Client` 会通过其回调处理重试。测试还
使用 `client.session.call_tool(..., allow_input_required=True)` 来检查
中间结果并显式提供响应。SDK 2.3.0 的旧版
`ctx.elicit()` 反向通道辅助工具会被刻意 <strong>不</strong> 被现代
服务器使用。答案得到验证之前，不会执行任何有副作用的工作。

不透明的 `requestState`（若存在）必须原样回传。请通过完整性、主体、
请求参数和过期时间绑定，保护会影响访问或业务逻辑的服务器状态。一次性操作还需要服务器端
重放保护。这个只读受众示例不需要延续
状态，也不会把 elicitation 当作身份验证或操作批准。
后续状态。

## 进度和取消

`stream_observations` 会处理一个有界的合成批次。每完成一条
记录就会生成 `ctx.report_progress(...)`；只有批次全部完成后才返回结果。
客户端提供进度回调，以接收这些请求范围内的通知。
。

使用可响应取消的 await、有界批次、截止时间和 `finally`
清理操作。不要捕获 `BaseException` 或抑制取消。取消一个
MCP 请求不会回滚下游写入。重试失败的请求前，
请判断应用是否需要幂等键。

长期运行的变更通知属于 `subscriptions/listen`一种选择启用的
POST 响应流，而不是独立 GET 或会话范围内的 SSE 通道。
某项操作的进度会保留在该操作自己的响应流中。

## 资源、提示和错误

服务器提供 `lesson://catalog`、模板
`lesson://documents/{document}`以及 `review_evidence`。文档参数
采用允许列表，而不是被解释为文件系统路径。提示
会生成建议的模型输入；它不是可执行的授权策略。

| 失败情况 | 当前处理方式 |
| --- | --- |
| 不支持的版本 | JSON-RPC `-32022`，并附带支持的版本 |
| HTTP 路由/标头不匹配 | JSON-RPC `-32020` |
| 缺少必需的功能 | JSON-RPC `-32021` |
| 缺少资源或参数无效 | JSON-RPC `-32602` |
| 未知方法 | JSON-RPC `-32601` |
| 工具验证/提供方失败 | 带有 `isError: true` |

的工具结果。在 Streamable HTTP 上，状态码承载了部分响应信息：

- 不支持的方法（例如已移除的 `ping`）会返回 HTTP `404` 以及
  `-32601`。这与不支持 `404` MCP 的端点仅返回一个简单的
  有所不同。
- 已接受的通知 POST 会返回 `202 Accepted` 且不带正文。七月版核心规范
  未定义客户端必须发送的通知；要取消 HTTP 请求，
  请关闭其响应。
- 如果调用在完成前发送了进度，服务器会提交一个
  `text/event-stream` 响应。服务器应发送 `X-Accel-Buffering: no` 以便
  代理不会缓冲响应，定期发送的 SSE 注释也能保持连接活动。没有
  输出内容的调用会返回普通 JSON。

`test_http_request_contract_and_boundary` 以及
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
在 [/test_advanced/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 中检查每种情况。

对于预期的工具失败，应抛出 SDK 的 `ToolError` ；不要返回一个
看似成功、却以“Error”开头的字符串。不要暴露包含密钥、令牌或原始异常负载的提供方 URL。
。

## 日志记录和扩展

stdio 的运行日志应写入 stderr，绝不能写入 stdout。对于已部署的遥测，优先使用
OpenTelemetry。协议 Logging 已弃用；如果
仍在维护，请为 `io.modelcontextprotocol/logLevel` 设置 <strong>每个</strong> 请求该功能的
调用，并且对于未请求该功能的调用不发送协议消息。 `logging/setLevel`
和 `ping` 已移除。

长期运行的 Tasks 已从核心规范移至
[Tasks 扩展](https://modelcontextprotocol.io/extensions/tasks).
。请明确协商扩展支持。不要把以前的实验性
`tasks/result` 或 `tasks/list` 示例照搬到当前实现中。这个
有界核心示例不会公布 Tasks。

## 练习

检查测试中的原始 MRTR 结果。拒绝 elicitation，并确认不会返回简报。
针对你能控制的提供方操作添加取消测试，包括资源清理；不要假定取消
会撤销外部操作。
。

## 检查与回顾

一个 `input_required` 结果会授权执行副作用吗？不会。它只是请求
提供额外输入；授权以及任何所需的批准仍需单独处理。
发现操作用于描述功能，而当前的每个请求都携带自己的
元数据，而不是依赖协议会话。

## 参考资料

- [修订历史](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [v2.3.0 Python SDK 源码](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 下一步

**上一节:** [自定义传输](../mcp-transport/README.md) ·
**下一节:** [对抗式多智能体推理](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->