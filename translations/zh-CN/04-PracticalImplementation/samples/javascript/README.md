# JavaScript 实战服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` 和测试客户端 `2.4.0`,
以及 Zod `4.6.7`。这是以下内容中的一个选项：
[实战实现课程](../../README.md)，预计用时 60–120
分钟（不包括设置和下载时间）。请具备 JavaScript 和 MCP 工具的基础知识。
你将运行服务器、调用一个工具和资源，并识别哪些
响应是模拟的。
SDK 是用于构建服务器的库。资源模板定义了
带有变量部分的地址；架构验证会检查工具参数
是否符合预期格式。监控事件是程序发出的消息，
用于记录发生的情况。

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) 演示了一个补全工具、一个模板化
`search://{query}` 资源、架构验证和本地监控事件。
模型标识符为 `demo-model`：响应、令牌计数和延迟都是
模拟的。不会联系任何 AI 或搜索服务提供商，这也不是流式
生成示例。令牌是模型使用的文本片段；此示例中的
令牌计数是模拟值，并非模型使用情况的测量结果。

## 安装并运行

在此目录中运行：

```powershell
npm ci
npm start
```

服务器会等待客户端通过标准输入/输出 (stdio)。不要在其中输入
shell 命令。日志会写入标准错误 (stderr)；标准输出
(stdout) 专用于 MCP 消息。
按 Ctrl+C 停止服务器。若要在不使用 Inspector 的情况下调用它，请先停止服务器，
然后运行下面的共享测试套件；该套件会启动自己的服务器。

此实现使用 SDK 的 `registerTool` 和 `registerResource`
方法。 `serveStdio` 会使用当前协议开始通信，并
拒绝较旧的连接启动方式。仅列出受支持的版本
并不能确定消息的发送方式。

## 运行共享协议测试

该套件会同时启动此服务器和构建好的 TypeScript 变体：

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

发现机制让客户端了解服务器支持的功能。这四项测试
会实际测试发现机制、补全工具、无效模型
输入、资源模板和读取、一致的工具列表、请求和
缓存元数据、不受支持的版本，以及旧版握手的缺失。缓存
元数据用于说明结果是否可以存储和重复使用。
这些测试使用真实的官方 SDK 和原始 stdio 消息，而非模拟协议。
预期四项测试全部通过且没有失败。如果 `npm ci` 失败，请检查 Node 的
版本以及与包注册表的连接。如果套件找不到
TypeScript 构建产物，请先重复安装和构建步骤，然后再运行 `npm test`.

## 检查服务器

请先按照 [Inspector CLI 设置说明](../../README.md#inspector-cli-setup) 进行操作。
在此目录中运行：

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

否则，临时执行的 Inspector 命令默认会使用旧版协议时期的协议。
此示例没有远程监听器或 OAuth 实现。OAuth 是一种
用于授予服务访问权限的框架；在这里，信任边界是
启动服务器的本地进程。

## 检查并继续

找到 `completion` 中注册的内容 [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)。它在不联系模型的情况下会
返回什么？

服务器会验证工具输入并提供资源模板；其
补全和搜索响应都是模拟的。返回
[课程练习](../../README.md#exercise) 或试试
[分页](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->