# 示例：基础主机

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

一个本地参考主机，可连接到当前的 MCP 服务器，并通过独立源的 iframe 沙箱呈现
工具界面。它并不是针对任意不可信应用的生产级安全边界。
。

此基础主机也可用于在本地开发期间测试 MCP Apps。

## 你将学习

将主机连接到本地应用服务器，并检查它如何呈现工具界面。

## 先决条件

使用 Node.js 26.14.0 LTS 和浏览器。从完整的仓库克隆开始，并
查看 [MCP Apps 课程](../../../README.md).

## 关键文件

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React 主机
  用于工具选择、参数设置和 iframe 管理。
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - 外层
  iframe 代理，带有验证和双向消息中继功能。
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - 服务器连接、
  工具调用和 AppBridge 设置。

## 开始使用

运行 `npm test` 以使用 Vitest 4 进行主题回归检查，并
`npm run build` 以对两个主机页面进行类型检查和打包。
首先构建并启动 [应用服务器](../../../code/typescript/README.md).
然后，在此目录中启动主机：

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

默认情况下，主机会连接到 `http://127.0.0.1:3001/mcp` 使用固定的
`2026-07-28` 发现机制，不启用 SSE 或旧版回退。两个主机端口
8080 和 8081 都必须空闲。服务器仅绑定到 `127.0.0.1` 并拒绝
未列出的 Host 和 Origin。使用 JSON 数组配置不同的 MCP 端点，数组放在
中 `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

在浏览器中，选择服务器和 `get-time` 工具，然后选择 **调用
工具**. 检查返回的时间戳和呈现的界面；时间戳会
变化。

## 架构

此示例使用双 iframe 沙箱模式来隔离界面：

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**为什么要用两个 iframe?**

- 外层 iframe 在独立源上运行 (端口 8081)，以防止直接
  访问主机。
- 内层 iframe 通过 `srcdoc` 接收 HTML，并受到沙箱
  属性的限制。
- 消息通过外层 iframe 传递，由其验证并中继。

源隔离和沙箱限制可减少对主机 DOM 的访问。
在信任外部应用内容之前，请检查消息验证、CSP、允许的资源域、授权
和部署配置。

## 故障排除

如果主机无法连接，请检查应用服务器是否正在
`http://127.0.0.1:3001/mcp` 运行，并确认端口 8080 和 8081 空闲。
如果界面未显示，请检查工具结果并重新构建应用服务器的
界面。

## 检查你是否理解

iframe 限制能否取代对应用安全控制的审查？不能。
还要检查消息验证、权限和部署设置。

## 总结

主机连接到 MCP 服务器，并呈现其链接的应用资源。

## 接下来

返回 [MCP Apps 课程](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->