# 本地持有者令牌身份验证

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行受持有者凭据保护的本地服务器。

## 你将学到

在请求中发送教学令牌，并观察无效令牌被拒绝。

## 先决条件

使用 Node.js 26.14.0 LTS。这是用于教学的本地凭据，不是 OAuth
授权服务器，也不是生产环境中的身份验证设计。远程部署
需要使用 HTTPS，并遵循规范中的授权流程。
请先阅读 [身份验证课程](../../../README.md) 。

## 设置并运行

在此目录中安装依赖项并构建示例：

```sh
npm ci
npm run build
```

在 PowerShell 中生成随机教学令牌并启动服务器：

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

私下复制显示的令牌；不要提交它，也不要分享终端输出。
在此目录中打开第二个 PowerShell 终端，设置
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` 并运行
`npm run client`.
固定版本的客户端会发现服务器并调用 `get-current-time`.
输出会列出该工具，并包含当前的 UTC 时间；时间会有所不同。
服务器仅绑定到 `127.0.0.1:8000`，检查 Host 和 Origin，并在每个请求中验证
持有者凭据。它不会创建 MCP 会话。

更改客户端的环境变量值，以验证 `401 Unauthorized`。缺少
凭据，以及不带 `Bearer` 前缀的凭据也会被拒绝。

## 概念

持有者凭据会向出示它的任何人授予访问权限。请妥善保密。
此示例会比对本地令牌；它不会签发或验证 OAuth 令牌。

## 故障排除

如果客户端无法连接，请检查服务器是否仍在运行、两个
终端是否使用相同的令牌，以及端口 8000 是否未被其他进程占用。

## 检查你是否理解

这个教学令牌是生产环境中的 OAuth 实现吗？不是。此示例
使用本地持有者凭据，并未实现授权服务器。

## 总结

客户端会在每个请求中向服务器发送本地教学令牌。

## 下一步

继续学习 [身份验证解决方案](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->