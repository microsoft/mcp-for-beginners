# TypeScript 中的多轮往返输入

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解类型化引导辅助函数、签名状态、显式用户输入，以及使用新 ID 重试
。阅读 [身份与重放边界](../../README.md#protect-continuation-state).

## 前提条件和设置

标准库测试运行器使用 Node.js 26.14.0 和 Python 3.13.17。
在此目录中：

```powershell
npm ci
npm run build
```

模块化客户端/服务器/核心软件包固定为 2.4.0，Node 适配器固定为
2.1.2，Zod 固定为 4.6.7，TypeScript 固定为 6.0.3。模块化 SDK 的最低支持版本
为 2.0.0；此示例使用更新的仓库目标版本。

此 `cross-spawn` 覆盖项固定到上游 7.1.1 发布提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循仓库中
修补后的 Windows 进程生成依赖项的约定。npm 会验证
锁文件归档的完整性；无需绕过 TLS。

## 运行

```powershell
npm run client
```

预期 `input_required: original request has ended`。在 `brief` 提示时输入
。 `complete:` 内容数组包含 `brief note about MCP`.
分别使用 `decline` 或 `cancel`重复操作；预期得到不含备注的错误结果。

对于 HTTP，请保持此服务器运行：

```powershell
npm start -- --http
```

在另一个终端中：

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

交互过程相同。使用 Ctrl+C 停止服务器。

## 验证

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

预期五项测试全部通过，并且包含 `preview_note` 工具。测试会启动并停止
各自的服务器。Inspector 会检查发现功能；SDK 客户端测试会验证
完整的往返过程。请参阅 [API 源码和证据](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->