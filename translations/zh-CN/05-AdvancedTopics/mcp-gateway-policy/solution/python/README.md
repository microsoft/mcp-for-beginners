# Python 中的网关策略

> 本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在回环地址上运行策略网关、MCP 服务器和 provider stub，然后
观察 host 客户端如何镜像标头、提升作用域、传递跟踪信息，并安全地重试
丢失的写入。阅读 [课程概览](../../README.md) ，作为第一步。

## 前提条件和设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux 上，使用 `source .venv/bin/activate` 激活。
唯一固定版本的是 MCP SDK 2.3.0。实验还导入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`和 `opentelemetry-api`，
该 SDK 版本会安装它们。

## 运行

```powershell
python -W error client.py
```

客户端会在空闲的回环端口上启动 provider、MCP 服务器和网关，运行一个演示流程，并打印五行 JSON。将它们与
进行比较
预期输出 [要让整个服务栈持续运行，以便发送自己的请求，请运行](../../README.md#run-the-lab).

。它会打印网关 URL 和实验发行方，
`python gateway.py --port 8765`并持续运行，直到按下 Ctrl+C。在此目录的另一个终端中，为该网关签发一个
实验令牌：
将它作为

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

以及课程中所述的路由标头发送。网关会拒绝任何带有 `Authorization: Bearer <token>` 标头的请求，
因此请使用非浏览器客户端，例如 `Origin` 文件
文件 `curl`.

## 包含的内容

| 策略网关、 | 辅助工具和丢弃响应故障。 |
| --- | --- |
| `gateway.py` | 以及 `running_stack()` 和 |
| `server.py` | `MCPServer` 、幂等 `get_forecast` ，以及 `book_slot`：标头镜像、有限度地提升权限、跟踪上下文和安全重试。 `BookingStore`实验发行方：HS256 令牌、作用域层级、同意，以及与 `ProviderStub`. |
| `client.py` | `HostClient`W3C |
| `tokens.py` | 解析、baggage 过滤和内存中的 span 日志。 `iss`. |
| `tracing.py` | 按标准分组的 44 项测试。 `traceparent` 验证 |
| `test_gateway.py` | 预期 44 项测试全部通过。这些测试离线运行，且仅绑定到 |

## 上的

```powershell
python -W error -m unittest -v test_gateway
```

临时端口。 `127.0.0.1` 会运行相同的测试。
测试类 `python -m pytest -q` 标准

| 以及协议版本与请求正文匹配； | 不带 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`时通过。 `tools/list` 有效的 `Mcp-Name` 注解、无效注解以及标头 |
| `McpParamTests` | 与正文不匹配。 `Region` 发行方、受众、过期时间和签名验证失败/与作用域验证失败相互区分 |
| `AuthorizationTests` | ；标头不会授予授权。 (401) 挑战、同意、作用域并集、一次重试、拒绝、有限重试，以及 RFC 9207 (403)相同的跟踪 ID 和父级链接会贯穿 provider，并保留 |
| `StepUpTests` | ，丢弃敏感 baggage。 `iss`. |
| `TraceTests` | 使用相同操作键的新请求 ID 只会创建一次预订。 `tracestate`会打印课程中记录的输出。 |
| `DroppedResponseTests` | 同一跟踪 ID 和父级链接会贯穿 provider，并保留 |
| `DemoTests` | `client.py` 会打印课程中记录的输出。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->