# 部署 MCP 服务器

本课程基于 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计时长:** 60–120 分钟，不包括环境设置
和资源配置。 **先修要求:** [测试](../08-testing/README.md) 以及学习路径中所述的
安全阶段 [学习路径](../README.md#your-learning-path).

**学习路线:** [上一课：测试](../08-testing/README.md) |
[下一课：实践实现](../../04-PracticalImplementation/README.md).

在选择托管平台之前，先打包一个当前版本的 MCP 服务器。仅仅
升级软件包还不够：部署的客户端必须使用现代发现机制，并在每次调用时
发送请求元数据和 HTTP 路由标头。

## 学习目标

- 在本地子进程和网络服务之间做出选择。
- 将已检入代码库的当前版本服务器打包为容器。
- 确定云部署前所需的授权和网络控制措施。

## 本地子进程

stdio 主机自行启动服务器。先构建
[TypeScript 第一个服务器](../01-first-server/solution/typescript/README.md)
，使用 Node.js 26.14.0 LTS：
从以下位置运行这些命令 `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

配置主机以启动 `node` ，并使用的绝对路径为 `build/index.js`.
使用支持 `2026-07-28`的主机；自定义客户端必须固定到该修订版本。
不要将启动诊断信息写入 stdout。

## 本地 HTTP 容器

使用已检入代码库的 [Java 计算器](../samples/java/calculator/README.md),
，它实现的是现代 MCP，而非无关的旧版天气服务器。
其 Dockerfile 使用 Java 25 和 Maven 3.9.16 构建。

从 `03-GettingStarted/samples/java/calculator`运行：

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

地址覆盖设置可让服务接收流量 **（在容器内）**.
主机端口仍仅绑定到环回地址。不要将主机端口绑定更改为
`0.0.0.0` ，也不要将其发布到互联网：这个本地计算器不是经过
身份验证的远程服务。

连接 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

现代 Streamable HTTP 使用自包含的 POST 请求，而不是 `/sse`,
`initialize`、会话 ID 或独立的 GET 通知流。SDK
会设置 `MCP-Protocol-Version`, `Mcp-Method`，并且对于命名操作，
`Mcp-Name`也会与 JSON-RPC 正文保持一致。

## 云部署

容器服务、Kubernetes 和适用的无服务器平台都可以托管
相同的协议。在公开此本地示例之前，请实现并验证：

1. 遵循
   [当前授权要求的 HTTPS 和授权机制](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. 针对已部署端点的精确可信 Host 和 Origin 策略。
1. 机密信息存储、令牌受众验证，以及对每项操作进行授权。
1. 请求限制、取消、超时、健康探测，以及 stderr 或遥测日志记录。
1. 必要时为明确的应用程序句柄提供共享的持久化存储，并确保
   调用方绑定、过期机制和逐操作授权。

不要将协议会话用作身份标识或授权机制。为已部署的
客户端配置 `/mcp` 端点，并验证发现机制、每个已公开的
工具、路由标头拒绝机制以及不支持的版本错误 `-32022`.

**验证限制:** 本地 Java 协议测试无需云资源即可运行。
Docker 镜像构建、平台配置、公共入口和实时云端
授权仍需在你的环境中进行检查。
本练习不包含云部署或创建计费资源。

## 故障排除

如果本地容器无法启动，请检查 Docker 输出，并确认端口
8080 未被占用。如果 Inspector 无法连接，请检查容器是否
正在运行，以及主机端口是否绑定到了环回地址。

## 检查你是否理解

1. 为什么容器示例会将主机端口绑定到 `127.0.0.1`?
2. MCP 协议会话是身份验证机制吗？

环回绑定限制了其他主机的访问。协议会话不是
身份验证机制；应改为对每项操作应用授权。

## 总结

运行本地服务器时应限制其暴露范围，并在部署供远程访问的服务器之前
验证传输和授权控制措施。

## 其他资源

- [Azure Container Apps 概述](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP 传输要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 接下来

继续学习 [实践实现](../../04-PracticalImplementation/README.md).
如需可选的深入学习，请探索 [高级服务器主题](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->