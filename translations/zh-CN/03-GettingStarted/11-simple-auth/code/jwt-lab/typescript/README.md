# 在 TypeScript 中学习签名 JWT 声明

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本地练习会对 JSON Web Token 进行签名和验证 (JWT) ，使用一个固定的
教学用密钥。它不会启动 MCP 服务器，也不会实现 OAuth。请勿将
该密钥或生成的令牌用于真实身份验证。

## 你将学到什么

对 JWT 签名，并检查验证返回的声明。

## 先决条件

使用 Node.js 26.14.0 LTS，并先阅读
[身份验证课程](../../../README.md) 。然后在此目录中
安装锁定版本的依赖项：

```sh
npm ci
```

## 运行代码

```sh
npm run build
```

```sh
npm start
```

输出包含一个生成的令牌和解码后的声明。签发时间和过期时间
会有所不同。如果验证失败，请检查程序打印的错误；寻求帮助时，请勿
分享真实凭据或令牌。

## 概念

JWT 携带声明，例如主题和过期时间。它的签名有助于检测这些声明是否
被更改；对令牌签名并不等于实现了 OAuth 登录。

## 检查你是否理解

你应该在真实身份验证中使用本实验的固定密钥吗？不应该。它
仅用于教学。

## 总结

此示例使用共享密钥对教学用令牌进行签名和验证。

## 接下来

探索 [本地 JWT 授权解决方案](../../../solution/typescript/README.md),
，它使用生成的密钥并检查授权范围。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->