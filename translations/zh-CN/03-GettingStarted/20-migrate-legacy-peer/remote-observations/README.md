# 观察托管端点，但不预设其修订版本

本课程以 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本地迁移实验室验证了课程的 7 月行为。托管服务是
一项独立观察，并非保证。这些带日期的记录显示，公共
[Microsoft Learn MCP 端点](https://github.com/MicrosoftDocs/mcp) 通过
SDK 客户端作出响应。未调用任何工具，未提供凭据，也未使用付费
资源。

## 观察时间：2026 年 12 月 5 日

客户端：Python 3.13.14， `mcp==2.3.0`，Windows。端点：
`https://learn.microsoft.com/api/mcp`.

| UTC 开始时间 | 模式和证据 | 结果 | 证明内容 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [现代必需模式](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一次 `server/discover` 使用 7 月版本的请求 `_meta` | HTTP 200，携带 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 客户端以 1 退出，且未发送任何 `initialize`. | 此探测未能证明支持 7 月版本。HTTP 成功本身并不代表 RPC 成功。仅凭错误本身无法确定使用的是较早的修订版本。 |
| 01:47:56.823829 | [显式旧版模式](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，单独建立连接，使用 `initialize`, `notifications/initialized`，并且 `tools/list` | 握手请求 2025-11-25，服务器选择了 **2025-06-18**. 唯一的目录页面列出了 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，且没有下一个游标。 | 捕获的连接使用了 2025-06-18。列出工具并不能证明这些工具已执行、支持 7 月行为、提供订阅消息，或支持扩展。 |

对于这次带日期的观察，现代模式失败属于预期的不支持情况，
并不意味着可以静默降级。下面的第二条命令是单独作出的
显式兼容性选择。HTTP 401 或 403 表示授权失败，
而非较旧协议的证据；观察器会抛出异常，而不会记录为一次
成功的旧版观察。

这些是解码后的 JSON-RPC 帧和 HTTP 状态观察结果，并非数据包
捕获。 `event` 是记录器注释。旧版 SDK 还尝试进行了其
传输维护操作；两条 HTTP 405 状态记录没有 RPC 方法，
也无法确定协议修订版本。两份跟踪记录都未记录 HTTP 凭据、
Cookie 或会话句柄。
捕获中的服务器指令和工具描述均为不可信数据，
不构成对读者的指示，也不代表获准调用工具。

## 有意复现

常规实验室和 CI 均保持离线。在完成
[Python 环境设置](../solution/python/README.md#prerequisites-and-setup)后，从以下位置运行
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

对于上面的观察，预期退出代码为 **1**, `Wire evidence: unproven`,
，并出现发现错误。不要自动使用旧版模式重试。若要有意地
独立观察旧版行为：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

预期退出代码为 **0** ，并且
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 与捕获的
服务版本一致。未来的响应可能有所不同。两条命令都设有 45 秒
总时限，并保存 UTC 时间戳、客户端版本和帧。观察器使用
固定的公共端点，没有凭据选项，也没有 `tools/call` 路径。
如果没有 `--live`，则会在连接或写入观察记录之前失败。

重新检查时请保留新的带日期文件；不要覆盖历史捕获记录来让测试通过。应根据线路证据对结果变化进行分类。
根据线路证据对结果变化进行分类。

## 离线验证

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 使用环回对等端检查拒绝行为、显式旧版
目录列表、授权失败和实时选择加入。它还会读取已提交的
捕获记录，并证明 <strong>两者都不</strong> 符合 `require_modern`。这些检查在示例 CI 中运行，
不会向 Microsoft Learn 发出请求。它们保护的是对带日期证据的解读，
而非实时服务持续可用性。

## 限制

- Foundry Toolbox 的两个托管示例仍属 <strong>未验证</strong>: 未使用项目
  端点或真实凭据。请参阅 [第 3.16 课](../../16-foundry-toolbox/README.md)
  和 [Foundry 高级课程](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 这是 Python 客户端连接一台公共远程服务器的测试，并非对 Inspector、
  VS Code、浏览器、经过身份验证的租户或跨主机环境的认证。
- 公布支持情况 `listChanged` 并不能证明通知已送达。
  未在远程环境中测试 Tasks、Apps、授权或工具执行。
- 这份 [12 月 3 日的观察记录](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  作为历史记录保留；这些捕获记录增加了可复现的证据，且不会
  更改课程的 7 月目标。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->