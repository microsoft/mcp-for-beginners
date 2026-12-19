# 在 TypeScript 中缓存目录

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这个 [缓存课程](../README.md) 使用 TypeScript SDK 提供相同的目录
其测试会统计每种
场景中
[请求计数表](../README.md#count-the-requests-that-reach-the-server),
到达服务器的请求数，因此请先完成 Python 课程。

## 前提条件和设置

使用 Node.js 26.14.0。在此目录中：

```powershell
npm ci
npm run build
```

模块化的 client、server 和 core 软件包固定为 2.4.0，Zod 固定为
4.6.7, `@types/node` 固定为 26.0.0，TypeScript 固定为 6.0.3。

该 `cross-spawn` override 固定了上游 7.1.1 版本的提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循仓库约定
以使用经过修补的 Windows 进程生成依赖项。npm 会验证
锁文件中的归档完整性；无需绕过 TLS。

## 运行

```powershell
npm run client
```

客户端通过 stdio 启动服务器，并打印每次读取返回的内容。
与 Python 课程一样，重复出现的响应编号表示客户端从缓存中
提供了该次读取：

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

实际输出会缩进并跨越更多行。每次报告读取会产生两个
请求：一个 `input_required` 轮次，然后是携带答案的重试。
两者都不会被缓存，因此编号会跳过。

`npm start` 通过 stdio 为任何 MCP 客户端提供相同的目录。

## 了解这些文件

| 文件 | 功能 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | 目录服务器、一个 `RequestLog` 记录所有到达该服务器的请求的计数器，以及一个位于进程内、由固定装置 bearer token 保护的 Streamable HTTP 端点。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 用于授权上下文的 `createCatalogClient()`，以及 `readWithInput()` 用于 MRTR 轮次的 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) 和 [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 上面的 stdio 演示。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 每种请求计数场景对应一个测试。 |

服务器使用低级别的 `Server` 因为目录会自行控制其
分页。它使用 `cacheHints` 在服务器范围内设置列表提示，并在每次读取时返回
`ttlMs` 和 `cacheScope` ，与 Python 服务器一样。

`createCatalogClient()` 固定 `2026-07-28`，传入 `cachePartition` 和一个
可选的共享 `responseCacheStore`，并关闭 MRTR 自动履行。
下一节会解释原因。

## TypeScript 客户端如何缓存

TypeScript 客户端默认会缓存，每个客户端都有自己的内存存储。
它与 Python 客户端的差异会在测试中体现出来：

| 行为 | Python `mcp` 2.3.0 | TypeScript 客户端 2.4.0 |
| --- | --- | --- |
| 不带游标的列表 | 只缓存第一页。 | 遍历所有页面，并将聚合结果以第一页的提示为键缓存。此处冷启动列表会发送两个请求。 |
| 带游标的列表，包括 `""` | 始终访问服务器。一个 `-32602` 错误会使缓存的第一页失效。 | 始终访问服务器。一个 `-32602` 错误不会清除任何缓存，因此实验要通过 `cacheMode: 'refresh'` 才能重新开始。 |
| 私有分区 | `CacheConfig(partition=...)` | 该 `cachePartition` 选项。 |
| 时钟 | `CacheConfig(clock=...)` | `Date.now`，在构造客户端时读取。测试会模拟 `Date` 第一个。 |
| 在 `subscriptions/listen` 流 | 上的列表变更或资源更新 | SDK 会自动清除缓存条目。 |
| SDK 会自动清除缓存条目。 `input_required`通过 | 获得的结果，或通过种子重试获得的结果 | `readResource()` 从不缓存。 |

会缓存自动履行交换的最终结果，仅以 URI 为键，并在之后的种子重试中提供该条目。 `inputResponses` 规范规定，来自携带
`requestState` <strong>或</strong> 的重试的结果 <strong>不得</strong> 被缓存。规范还规定，客户端
不得
为方法或参数与生成该缓存响应的请求不同的请求提供缓存响应。最后一行违反了这两条规则。金丝雀测试
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` 证明了这一点：种子 `json` 重试会获得缓存的 `csv` 报告。

因此，实验客户端会设置 `inputRequired: { autoFulfill: false }`。然后
`readResource()` 会拒绝带有 `input_required` 的结果
`UNSUPPORTED_RESULT_TYPE`，并且 `readWithInput()` 会通过
`client.request()`驱动每一轮，该方式不会读取或写入响应缓存。如果
SDK 升级后金丝雀测试开始失败，请先查看发行说明，
再移除此保护措施。

规范将每一页描述为可独立缓存的响应。
聚合是 SDK 的设计选择；它在这里仍然安全，因为
服务器对每一页应用相同的 `cacheScope` ，正如规范
所要求的那样。

## 验证

```powershell
npm test
```

预期 `pass 8` 和 `fail 0`。测试会通过
在进程内运行服务器，并使用自定义的 `fetch`Streamable HTTP，因此不会有任何进程监听端口。
固定装置令牌 `Bearer local-alice` 和 `Bearer local-bob` 用来代替
已验证的凭据；它们不是真正的身份验证。

作为练习检查，请让 `cachePartition()` 返回一个常量，然后重新运行
测试。调用方切换测试会失败，因为 Bob 收到了 Alice 的缓存个人资料：
。

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

继续之前，请恢复哈希。

## 源代码出处

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` 和
  `ClientResponseCache` 在发布的 `dist` 包中。
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` 和 `acceptedContent()`.
- [缓存规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  和 [分页规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->