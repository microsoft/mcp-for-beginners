# TypeScript 迁移卡片

> 本课程针对 [MCP 规范 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本卡片将 TypeScript MCP 服务器和客户端从 v1
`@modelcontextprotocol/sdk` 包 (2025&#45;11&#45;25 及更早版本) 迁移到 v2&#46;4&#46;0
模块化包 (2026-07-28)。此处的每个 API 名称均已对照
[v2&#46;4&#46;0 标签](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
中的 SDK 源码进行核验。

> [!IMPORTANT]
> 步骤 5 使用 Node&#46;js 26&#46;14&#46;0 和 Python 3&#46;13&#46;14 运行 (2026-12-04)。其余
> 代码片段未单独运行。它们的 API 名称和引用的行为
> 来自各节链接的标签版本源码和文档。

两份官方指南是：

- [从 v1&#46;x 升级到 v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  包的迁移。
- [支持 2026&#45;07&#45;28 修订版](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  协议的迁移。除非另有说明，下面的行号均指本文件。

## 步骤 1：离开 v1 单体包

v1 将所有内容都打包在 `@modelcontextprotocol/sdk`中。v2 将其拆分为：

| 包 | 版本 | 从中导入的内容 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdio 位于 `./stdio` 子路径： `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdio 位于 `./stdio` 子路径： `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 常量。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Node 适配器采用独立的版本序列。 |

在包根目录运行 codemod，而不是在 `./src`中运行，因为它还会重写
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod 会处理大多数重命名。你会注意到的有：

- **Stdio 导入移至子路径**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 变为
  `@modelcontextprotocol/client/stdio`.
- **可变参数的 `server.tool()` 已移除**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。请使用 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 现在是 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5&#45;9、L33&#45;35)。本地故障是 `SdkError`，HTTP 故障是
  `SdkHttpError` ，并带有类型化的 `.status`.

## 步骤 2：仅升级仍使用 2025&#45;11&#45;25 协议

迁移包并不会改变线上协议。升级指南在步骤 7 中说明了这一点
(`SKILL.md` L38-44)：仍调用
`server.connect(new StdioServerTransport())` 的服务器只服务于 2025 年时代的客户端，而
“固定使用 2026&#45;07&#45;28 的客户端无法连接到它”。在客户端一侧，
“默认情况下 `Client.connect()` 执行相同的 2025 年时代 `initialize` 握手
与 v1&#46;x 完全一致，逐字节相同” (L43-44).

因此，手工构建的默认客户端仍是旧版客户端：

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 步骤 3：在客户端选择启用

添加 `versionNegotiation` 到客户端选项中 (L47&#45;58；
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` 位于 `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
以及 `getNegotiatedProtocolVersion()` 位于 `client.ts` L1397 和 L1386。

| `mode` | 对端仅支持 2025 年时代时的行为 |
| --- | --- |
| 缺失或 `'legacy'` (默认) | 不进行探测。 `initialize`，与 v1 中一样。 |
| `'auto'` | 进行探测 `server/discover`，然后回退到 `initialize`. `getProtocolEra()` 返回 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 不回退。 `connect()` 拒绝，并返回 `SdkError(EraNegotiationFailed)` (L57&#45;58；“固定模式下不回退”见 `versionNegotiation.ts` L528-530). |

固定模式这一行就是本实验的“静默降级失败”规则，已内置于 SDK 中。

### 将 `'auto'` 视为时代证据的内容

指南中的探测策略 (L68-89) 与规范的
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
和
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
向后兼容规则相符，并且在身份验证方面比 Python SDK 2&#46;3&#46;0 更严格：

- **身份验证永远不会决定协议时代.** “HTTP `401` 或 `403` 拒绝探测都
  绝不是时代证据”。 `connect()` 拒绝，并返回一个 `SdkHttpError` 其代码为
  `ClientHttpAuthentication` 或 `ClientHttpForbidden`的错误，且不会回退
  (L75-82)。在源码中，探测会将其归类为 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx 也不是时代证据.** 拒绝，并返回
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **超时行为取决于传输方式.** 对于 stdio，在 `timeoutMs`
  内没有收到答复就意味着旧版，因此客户端会回退。对于 HTTP，它会拒绝并返回
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` 位于
  `versionNegotiation.ts` L53。
- **stdio 探测在同级进程中运行.** 对于 `StdioClientTransport`，SDK 会从一个短暂运行的第二个进程进行探测。会话自己的进程
  绝不会看到
  L91&#45;98 `server/discover` (。指南给出的原因是：rmcp 服务器会在收到任何早于)的请求时退出。因此，TypeScript 的线上
  回退记录不会像本实验的 Python 跟踪记录那样显示探测过程。记录同级进程，或查看 `initialize`指南还指出，不应默认启用
  ：每次调用都新建进程的 CLI
  和调试工具，因为探测会改变记录的交互内容 `getProtocolEra()`.

L118&#45;123 `'auto'`步骤 4：在服务器上同时服务两个时代
基于 (构建的服务器不需要改变，入口点才需要改变。).

## Stdio

将 `McpServer` 替换为

**来自.** L197&#45;213 `await server.connect(new StdioServerTransport())` 。传入
`serveStdio(() => buildServer())` 以拒绝 2025 年时代的连接请求。该 `@modelcontextprotocol/server/stdio`
(选项声明为)，见 `{ legacy: 'reject' }` L98；而
位于 L375。 `legacy?: 'serve' | 'reject'` HTTP
`packages/server/src/server/serveStdio.ts` 使用 `serveStdio` 来自

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**L138&#45;155；.** L682 `createMcpHandler(factory)` 。其默认行为是 `@modelcontextprotocol/server`
(在没有会话的情况下处理 2025 年时代的请求，而 `createMcpHandler.ts` 拒绝这些请求)L168 `legacy: 'stateless'`
。在 Node 上，用 `'reject'` 包装一次，来自
(`createMcpHandler.ts` L176；)L129 `toNodeHandler(handler)`
。如果你有一个有会话状态的 v1 HTTP 服务器，就在 `@modelcontextprotocol/node` (前面放置一个 `packages/middleware/node/src/toNodeHandler.ts`
处理器，将 2025 年时代的流量路由到它)L157&#45;174
`isLegacyRequest(request)` SDK 自己的 `{ legacy: 'reject' }` 双时代示例
(展示了两种方式：).

L47
[以及](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L50 `serveStdio(buildServer)` (`server.ts` ，客户端分别) 一次使用
`createMcpHandler(buildServer)` (`server.ts` 连接，另一次使用)L24&#45;43
步骤 5：运行共享交互记录 `mode: 'legacy'` 这份 `mode: 'auto'` (`client.ts` 无状态核心课程的 TypeScript 解决方案).

## 已经使用

和 [，软件包固定为 2&#46;4&#46;0](../../17-stateless-core/solution/typescript/README.md)
，Node 适配器为 2&#46;1&#46;2。使用 Node&#46;js 26&#46;14&#46;0 和 Python 3&#46;13&#46;17。从 `serveStdio(..., { legacy: 'reject' })` 预期
`createMcpHandler(..., { legacy: 'reject' })` 和
会在课程自身的
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

之后运行此交互记录 `Ran 1 test` ，示例 CI 运行 `OK`. `npm test` 。测试
会重放共享的 `test_protocol.py`线上交互记录 `npm test`，即
其他语言都会重放的同一份记录。
[已知问题：SDK 2&#46;4&#46;0 的 stdio 仅在打开连接时检查版本](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)规范规定，如果服务器未实现请求的版本，它
必须

### 以

响应，并且“服务器
**独立地接受或拒绝每个请求”** 协议版本协商 `UnsupportedProtocolVersionError`在 SDK 2&#46;4&#46;0 中，
只对打开连接的消息进行分类。在首个不是
([的现代请求之后，连接就会被固定](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

后续请求会直接传给服务器，不再检查版本。交互 `serveStdio` 记录中的
步骤捕捉到了这一点：在 `server/discover`于
之后，一个
声称 `unsupported-version` 的请求却返回了结果，而不是 `tools/list` 。HTTP 处理器不受影响，因为它会检查每个请求。
`2026-07-28`课程中的服务器通过一个小型 `tools/list` 传输层解决了这个问题，并通过 `1900-01-01` 的
选项传入。该传输层 `-32022`会对任何声称使用不受支持版本的请求返回

，并将 `VersionCheckedStdio`
和 `serveStdio`值传递给下游，其余内容也照常传递。移除 `transport` 它，待某个 SDK 版本开始检查每个 stdio 请求后再说。
未经验证 `-32022` 后续 SDK 版本是否修复了此问题。尚未从本课程提交上游问题。
`supported` 步骤 6：运行旧版对端练习 `requested` 这份
TypeScript 旧版对端解决方案 **使用:** 2&#46;4&#46;0 对照与 Python 解决方案相同的冻结 Python 对端运行
，并记录线上传输的每条消息。使用 Node&#46;js
26&#46;14&#46;0 和 Python 3&#46;10 或更高版本。从

## 预期

和 [。测试确认了步骤 3 中的模式表：](../solution/typescript/README.md) 对 2026&#45;07&#45;28 对端保持现代模式，对
`@modelcontextprotocol/client` 每种旧版探测答复均回退到
，并在
之前拒绝。它们还观察到以下细节，
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

这些细节没有在步骤 3 的项目符号中说明： `tests 30` 同级进程的探测不会在你自己的跟踪记录中显示协议时代 `pass 30`使用
`'auto'` 时，会话的跟踪记录中没有 `initialize`
，因此无法证明 `{ pin: '2026-07-28' }` 这一点。
`EraNegotiationFailed` 的空子类会在会话自己的进程中进行探测，你可以在那里 `initialize`记录探测过程。
403 可能会以

- **的形式逸出.** 单独的 403 会给出
  `StdioClientTransport`，但带有 `server/discover`且没有 OAuth 提供程序的 403 会给出
  ，这不是一个 `2026-07-28` 。两者都不会发送验证器。
  `StdioClientTransport` &#45;
  &#45;
- **&#45; `InsufficientScopeError`.** &#45;
  `SdkHttpError(ClientHttpForbidden)`&#45;
  `error="insufficient_scope"` &#45;
  `InsufficientScopeError`&#45; `SdkError`&#45;
  `initialize`.
- **在 stdio 模式下，探测时遇到权限错误确实会选择一个版本代际.** 如果
  探测收到 `-32010`, `'auto'` 会将其视为旧版并发送 `initialize`.
  使用固定模式，或者像解决方案的
  `refusePermissionFallback()` 那样做。这个防护是本实验的做法，而不是
  规范规则。
- **输出验证要求 `listTools()` 优先.** `callTool()` 会拒绝
  违反工具的 `outputSchema`，在两个版本中均如此，但
  仅当更早的 `listTools()` 缓存了该架构。

返回 [课程概览](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->