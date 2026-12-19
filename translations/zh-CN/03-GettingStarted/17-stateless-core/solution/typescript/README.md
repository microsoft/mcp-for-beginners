# TypeScript 中的无状态核心

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解现代协商、每次调用的元数据、显式句柄和轮询
路由。运行前请阅读 [课程以及仅限本地的身份警告](../../README.md)
然后再运行 HTTP 模式。

## 先决条件和设置

标准库测试运行器使用 Node.js 26.14.0 和 Python 3.13.17。
在此目录中：

```powershell
npm ci
npm run build
```

模块化客户端/服务器/核心软件包固定为 2.4.0，Node 适配器固定为
2.1.2，Zod 固定为 4.6.7，TypeScript 固定为 6.0.3。模块化 SDK 的最低支持版本
为 2.0.0；此示例使用仓库中较新的目标版本。

该 `cross-spawn` 覆盖项固定使用上游 7.1.1 发布提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循仓库惯例
以使用经过修补的 Windows 进程生成依赖项。npm 会验证
锁文件中的归档完整性；无需绕过 TLS。

## 运行

```powershell
npm run client
```

客户端使用仅支持现代协议的自动协商，探测一个真实的 STDIO 服务器。
预期会发现工具、显示两个工具名称，并获得包含以下内容的结果 `guide`.

对于 HTTP，请保持此服务器运行：

```powershell
npm start -- --http
```

在另一个终端中：

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

预期结果中会包含 `guide` 。测试会验证返回的副本与创建时的副本不同。使用 Ctrl+C 停止服务器。
。使用 Ctrl+C 停止服务器。

## 验证

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

预期有五个测试通过，来自 `test_protocol.py`，然后有一个测试通过，来自
共享的 `test_transcript.py`，并列出两个工具。测试会启动并停止
各自的服务器。API 来源和证据限制详见 [课程](../../README.md#inspector-and-source-provenance).

## 为什么服务器要包装 STDIO 传输层

规范规定，服务器 <strong>必须</strong> 回应其不支持的协议版本请求
时以 `UnsupportedProtocolVersionError` (`-32022`)，并且
它会独立地接受或拒绝每个请求
([协议版本协商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 的 `serveStdio` 仅在连接打开时检查版本。
首个现代请求之后，它会将后续请求直接传递，不再检查。

`server.ts` 因此会传递一个小型的 `VersionCheckedStdio` 传输层给
`serveStdio`。它会对 `-32022` 任何声明了不受支持的版本的请求返回
，并转发其他所有内容。没有它，共享转录中的
`unsupported-version` 步骤就会失败。HTTP 处理程序已经会检查每个
请求，因此不需要包装器。
[TypeScript 迁移卡片](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
中有详细说明。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->