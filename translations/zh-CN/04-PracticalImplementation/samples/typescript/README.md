# TypeScript 实用服务器

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`和 Zod
`4.6.7`。这是
[实用实现课程](../../README.md)中的一个选项，预计需要 60–120
分钟（不包括安装和下载时间）。请具备 TypeScript 和 MCP 工具的基础知识。
你将构建并运行服务器，使用其类型化工具和资源，并
识别哪些响应是模拟的。
SDK 是用于构建服务器的库。资源模板定义
包含可变部分的地址，而验证会检查工具参数的类型。
监控事件是程序发出的消息，用于记录发生了什么。

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 演示了类型化工具注册、验证、
监控事件和 `test://{query}` 资源模板。其 `demo-model`
补全和搜索结果均为模拟内容；无需
提供提供商凭据。补全选项不构成真实的流式处理或模型
生成实现。

## 安装、构建并运行

在此目录中执行：

```powershell
npm ci
npm run build
npm start
```

服务器通过标准输入/输出 (stdio)。它使用
`serveStdio` 来启动当前协议并拒绝较旧的连接握手。
打开 (stderr)，而不是标准输出 (stdout),
；标准输出用于传输协议消息。
按 Ctrl+C 停止服务器。若要在不使用 Inspector 的情况下进行测试，请先停止服务器，然后运行下面的共享测试；测试会启动各自的服务器。
；测试会启动各自的服务器。

## 测试两种 Node 实现

共享测试套件位于
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
还要安装其客户端依赖：

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

发现机制让客户端了解服务器支持的功能。四项检查会启动
两个服务器，并涵盖发现、工具和资源操作、无效模型
以及不受支持的版本。它们还会检查
结果和缓存元数据：缓存元数据用于描述结果是否可以
存储并重复使用。
预期四项测试全部通过且无失败。如果缺少依赖，请检查
是否已在两个目录中 `npm ci` 成功完成。如果缺少构建产物，请在此目录中重新运行
`npm run build` 。

## 检查编译后的服务器

先完成 [Inspector CLI 设置](../../README.md#inspector-cli-setup) ：

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

此示例没有 HTTP 监听器或 OAuth 实现。OAuth 是一种
用于向服务授予访问权限的框架。不要将此子进程
传输方式暴露为未经身份验证的远程服务。

## 检查并继续

找到类型化的 `completion` 注册代码，位于 [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
它在不联系模型的情况下会返回什么？

服务器使用类型化工具注册并验证输入。其补全
和资源结果均为模拟内容；不会联系任何提供商。返回
[课程练习](../../README.md#exercise) 或尝试
[分页](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->