# TypeScript 中的网关策略

> 本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这个移植版本的 [Python 测试夹具](../python/README.md) 使用模块化的
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` 以及
`@modelcontextprotocol/server`)。它只有测试，没有演练
脚本。请先阅读 [课程概述](../../README.md) 。

## 先决条件与设置

使用 Node.js 26.14.0。在此目录中：

```powershell
npm ci
```

`npm ci` 会安装其中指定的确切版本 `package-lock.json`。SDK 包
固定为 2.4.0。此实验还使用 `jose` 来签名和验证实验令牌
以及 `zod` 来定义工具输入架构。

## 验证

```powershell
npm test
npm run build
```

预期有 27 项测试通过：摘要显示 `tests 27`, `pass 27`，并且
`fail 0`. `npm run build`
会以严格模式对源代码和测试进行类型检查，并写入 `dist/`.

这些测试均离线运行。只有网关会监听一个环回端口，该端口由
操作系统选择。网关会在进程内调用 MCP 服务器和提供方存根
因此，此端口没有单独的服务器或提供方监听器。

| 测试组 | 判定标准 |
| --- | --- |
| “路由标头必须与请求正文一致” | `Mcp-Method`, `Mcp-Name`，且协议版本与请求正文一致； `tools/list` 不包含 `Mcp-Name` 即通过。 |
| “Mcp-Param-Region 与带注释的 region 参数一致” | SDK 客户端会镜像 `Region`；无效注释和标头/正文不匹配会被拒绝。 |
| “授权来自令牌，而非标头” | 发行方、受众和过期时间错误 (401) 与范围错误分别处理 (403)；身份仅来自令牌。 |
| “升级授权” | 质询、同意、范围并集、一次重试、拒绝、有限重试以及 RFC 9207 `iss`. |
| “W3C 跟踪上下文跨越 MCP 跳转” | 跟踪 ID 相同，跨度 ID 不同，保留 `tracestate`，并丢弃敏感行李数据。 |
| “丢弃的响应会重试，且不会产生第二次副作用” | 使用新的请求 ID 和相同的操作键，只会创建一笔预订。 |

课程中的 [验证行为](../../README.md#verify-the-behavior) 表格
将每个测试名称映射到其判定标准。

## 文件

| 文件 | 内容 |
| --- | --- |
| `src/gateway.ts` | 策略网关、 `startStack()`以及丢弃响应故障。 |
| `src/mcpParams.ts` | `x-mcp-header` 扫描、 `Mcp-Param-*` 编码和标头/正文验证。 |
| `src/server.ts` | `McpServer` 包含 `get_forecast` 以及 `book_slot`、幂等 `BookingStore`以及 `ProviderStub`. |
| `src/client.ts` | `HostClient`：标头镜像、有界升级授权、跟踪上下文和安全重试。 |
| `src/tokens.ts` | 实验发行方：HS256 令牌、范围层级、同意，以及与 `iss`. |
| `src/tracing.ts` | W3C `traceparent` 解析、行李数据过滤和内存中的跨度日志。 |
| `test/gateway.test.ts` | 27 `node:test` 通过以下方式运行的测试 `tsx`. |

## 与 Python 测试夹具的差异

- TypeScript SDK 2.4.0 会针对无效的 `x-mcp-header`
  注释记录警告，但仍会注册该工具。Python 则会引发 `InvalidSignature`.
  因此， `src/mcpParams.ts` 会自行扫描注释，而网关会使用该
  扫描结果。
- SDK 将路由标头检查保留在内部，因此 `src/gateway.ts` 会检查
  `Mcp-Method`, `Mcp-Name`，以及协议版本本身。
- 只有 Python 测试会覆盖 `resources/read` URI 检查、 `Origin`
  以及 GET 请求的拒绝和使用新键导致重复预订的演示。
  TypeScript 网关也会拒绝 `Origin` 标头和非 POST 请求，但
  没有 TypeScript 测试会运行这些路径。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->