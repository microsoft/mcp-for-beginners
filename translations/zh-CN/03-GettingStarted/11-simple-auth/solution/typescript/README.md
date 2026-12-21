# 本地 JWT 授权

本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行本地服务器，检查已签名的教学令牌及其范围。

## 你将学到

生成令牌、调用受保护的工具，并了解被拒绝的范围。

## 先决条件

使用 Node.js 26.14.0 LTS。本地 HS256 练习旨在讲解令牌验证和
范围检查，而非生产环境中的 OAuth。请勿将其公开，也不要重复使用其中的
教学令牌。
请先阅读 [身份验证课程](../../README.md) 。

## 设置并运行

在此目录中安装依赖项并构建：

```sh
npm ci
npm run build
```

在 PowerShell 中生成签名密钥，然后生成一个短期令牌：

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

生成器会将令牌存储在被忽略的 `.env.token` 文件中，且不会
打印令牌或更改 `.env`。再次生成令牌会替换 `.env.token`.
请勿分享令牌或提交该文件。请使用操作系统的权限设置限制对此文件的访问。
令牌将在一小时后过期。
在 POSIX 系统上，生成器会在写入前设置仅所有者可访问的权限，
即使是替换现有文件时也如此。在 Windows 上，请自行配置文件的 ACL；
POSIX 模式位无法提供 Windows ACL 保护。
在此目录下的另一个终端中，运行 `npm run client`。客户端会读取
此令牌，并固定 `2026-07-28`;
服务器会在每个请求中验证 HS256、过期时间、颁发者、受众、用户和 `User.Read` 范围
。重启服务器时，请设置相同的 `JWT_SECRET` 。

服务器绑定到 `127.0.0.1:8000/mcp`，拒绝不受信任的 Host/和 Origin 值，
并且不会维护会话传输。 `process-files` 会显式接收其文件
列表，而不是持久保存隐藏的每会话状态。客户端
会报告 `Files processed: 3`：此示例只统计提供的名称，不会
读取这些文件。在 `src/server.ts`中，将所需范围从 `User.Read`
更改为 `User.Write`，重新构建并重启，以观察 `403`。完成后，恢复原来的
范围并重新构建。

## 概念

JSON Web Token (JWT) 包含颁发者和受众等声明。
HS256 使用共享密钥对令牌签名；范围用于标识权限。
此本地练习并不是 OAuth 授权服务器。

## 故障排除

如果客户端或令牌检查脚本报告 `Run npm run generate first`,
，请运行 `npm run generate` ，以便在此目录中创建 `.env.token`，然后重试。

如果客户端收到 `401`，请使用与运行中的服务器相同的 `JWT_SECRET`
生成新令牌。如果连接被拒绝，请检查服务器是否正在运行。
。

## 运行回归测试

在此目录中运行 `npm test` ，以测试令牌生成和令牌文件
回归问题。共享的 JavaScript 验证套件也会运行这些测试。
Windows 上会跳过 POSIX 权限测试，且该测试不会验证 Windows ACL。

## 检查你是否理解

有效签名本身就能授予访问权限吗？不能。此服务器还会检查
令牌的声明和所需范围。

## 总结

服务器会检查令牌的签名、声明和所需范围。

## 接下来

继续学习 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->