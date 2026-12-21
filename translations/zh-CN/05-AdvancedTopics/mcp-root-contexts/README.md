# 显式上下文与服务器签发的句柄

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
示例使用 Python **3.13.17** 以及官方 `mcp` SDK **2.3.0**.

**阶段 5 · 高级 · 预计用时 60–120 分钟**, 不包括环境配置、下载，
以及云资源配置。请先完成 [模块 09](../../09-CaseStudy/README.md)
并准备好 [本地测试环境](../README.md#run-and-validate).
句柄是一种不透明标识符，用于引用服务器持有的状态。OS 指
操作系统。

## 学习目标

- 通过工具参数和资源 URI 显式传递上下文。
- 区分上下文选择与访问数据的权限。
- 创建、使用、过期并撤销不透明的上下文句柄。
- 在不使用协议会话的情况下设计跨调用状态。

## 为何它取代 Roots

应用通常需要多个调用引用同一份文档。这
并不需要客户端公布文件系统根目录，也不需要服务器记住
已初始化的连接。请选择以下三种当前模式之一：

| 需求 | 模式 |
| --- | --- |
| 少量上下文 | 将允许列表中的文档名称作为参数传递 |
| 可寻址内容 | 读取 `lesson://documents/weather` |
| 跨调用状态 | 将服务器签发的不透明句柄作为参数传递 |

URI 和句柄都不是授权决定。提供一个文件系统
路径并不意味着获准读取该路径。

## 运行示例

在 `05-AdvancedTopics`中，安装 [固定版本的依赖项](../../../../05-AdvancedTopics/requirements.txt)
到虚拟环境中，然后运行：

```powershell
python samples\advanced_client.py
```

该 [服务器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用一个小型的公开文档
允许列表，而不是接受任意文件系统路径。
[客户端](../../../../05-AdvancedTopics/samples/advanced_client.py) 打开 `weather`，传递返回的
句柄给 `read_context`，并在 `finally` 代码块中关闭它。它使用
`Client(..., mode="2026-07-28")`；没有初始化握手。

该 `ContextStore` 将每个句柄绑定到本地操作系统主体，并在
60 秒后使其过期，且每次读取时都会重新检查文档允许列表。撤销操作会
移除句柄。未知、过期、所有者不匹配和已撤销的句柄都会返回
相同的错误，因此调用方无法辨别其他用户的句柄。

这是一个 **仅使用 stdio 的上下文示例**. 它与操作系统用户的绑定适用于
本地启动的子进程，不适用于共享的远程 HTTP 服务器。已部署的
版本必须从经过验证的身份验证中间件获取主体，
而不是从工具参数、客户端元数据或任意请求标头中获取。
如果多个副本需要使用句柄，请将其存储在经过授权的共享后端中。
即使句柄在密码学上不可预测，仍要保留过期机制和
逐操作授权检查。

## 证明调用方 A 的句柄会被拒绝给调用方 B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 在
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 中运行两个进程内
客户端，它们共享同一个 `ContextStore`，主体分别为 `alice` 和 `bob`,
，并协商 `2026-07-28`。Alice 打开一个上下文并获得一个句柄。Bob
重放该确切句柄，并收到与 `Context unavailable` 相同的
错误，因此该错误不会泄露句柄是否存在。Bob 的
`close_context` 也会失败，而 Alice 之后仍然可以读取。移除
`entry.principal != principal` 中的检查 `ContextStore.read` 会导致此测试
失败。句柄用于标识状态；它绝不会授权调用方。

## MRTR 不是会话

当工具需要更多非敏感输入时，返回一个 `InputRequiredResult`
并让客户端使用它重试原始操作， `inputResponses`.
《 [协议课程](../mcp-protocol-features/README.md) 》会演练这一流程。
如果使用 `requestState`，请将受完整性保护的状态绑定到主体、
操作、参数和较短的过期时间；如果操作需要单次使用，则在服务器端强制执行。
此示例无需 `requestState` ，因为它的
受众选择只会影响只读简报。

## 练习

运行上下文测试，然后将第三份文档添加到服务器的允许列表中。
验证未知名称、路径遍历字符串、所有者不匹配、过期句柄
和已关闭句柄都会失败。说明在远程部署中，
身份验证会在哪里提供身份。

```powershell
python -m pytest tests\test_advanced.py -q
```

## 历史：Roots 过去的工作方式

> [!NOTE]
> 在 `2026-07-28`之前，服务器可以发送一个未经请求的 `roots/list` 请求
> 来了解客户端公开了哪些目录。Roots 已弃用，
> `2026-07-28` 并且从 2027-07-28 起符合移除条件；该
> 日期并不意味着一定会移除。仍需支持 roots 的服务器为了
> 兼容性，会在 MRTR `input_required` 结果中请求它们，而不是发送由
> 服务器主动发起的请求。Roots 从来不是访问控制边界：
> 客户端不会强制执行它们，因此服务器仍须对每个路径进行授权。
> 应改为教授显式参数、资源 URI 和服务器签发的句柄，
> 正如本课程所做的那样。

## 检查与回顾

持有句柄能证明调用方可以读取文档吗？不能。
服务器必须在每次读取时检查调用方和过期时间。此本地示例会将句柄绑定
到操作系统用户；共享服务则需要经过身份验证的
主体和适当的共享存储。

## 参考资料

- [已弃用的功能及其替代方案](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [无状态生命周期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [多轮往返请求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 接下来

**上一节:** [多模态内容](../mcp-multi-modality/README.md) ·
**下一节:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->