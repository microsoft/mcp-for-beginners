# 企业级身份验证实验：TypeScript 解决方案

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此移植版在进程内运行实验的核心契约，使用相同的本地签发方、
受众和客户端 ID，与 [Python 解决方案](../python/README.md)相同。它
不需要 MCP SDK，因为它涵盖的是令牌签发和检查，而不是
MCP 传输。每次运行都会生成签名密钥，因此仓库中不会存放
任何密钥。

## 先决条件

- Node.js 26.14.0
- 无需云资源、账户或网络访问

## 运行

在此文件夹中运行：

```powershell
npm ci
npm run build
npm test
```

预期 `tests 13`, `pass 13`，以及 `fail 0`。要打印每个场景的
无令牌摘要，请运行 `npm start`.

## 测试证明了什么

每项测试都会以审计结束，并在 `src/audit.ts`中验证每个令牌
的签发或接受情况；如果任何流程扩大了访问权限，就会抛出异常。必须
停止的流程也不会返回令牌或工具结果。

| 判定标准 | 测试 |
| --- | --- |
| ID-JAG 交换中存在三个不同的受众，且 MCP 服务器会拒绝 ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| 客户端凭据令牌没有用户主体，不能调用需要用户委派的工具 | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 拒绝受众错误的令牌，同时使用受众正确的令牌进行对照 | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| 未公布 EMA 时回退到用户委派 | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| 要求 EMA 或没有回退方案时干净地失败 | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` 不匹配会在客户端发出任何令牌请求之前使流程停止 | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 刷新令牌被拒绝后，会使用相同的范围重新授权 | `handles a declined refresh token by re-authorizing with the same scopes` |
| 不发起 `offline_access` 请求（如果 AS 未列出该项） | `doesn't ask for offline_access when the AS doesn't list it` |
| 刷新不会增加范围 | `never lets a refresh add scopes` |
| 按 SEP-2351 顺序排列的带路径元数据 URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 凭据以签发方为键 | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| 使用 PKCE 的用户委派， `resource`以及逐步提升权限 | `user delegation steps up to notes:write and acts for Alice` |

如果移除 `iss` 比较 `checkAuthorizationResponse` 中的
`src/client.ts`，两个 RFC 9207 测试都会失败。

## 此移植版未涵盖的内容

Python 实验还涵盖了以下内容，此移植版则未涵盖：

- 针对测试夹具的 MCP Python SDK 身份验证提供程序
- 服务器迁移后进行 CIMD 和 DCR 注册，以及 DCR `application_type`
- ID-JAG 声明违规和 IdP 组策略的表格
- 发送不匹配的 `Mcp-Method` 或 `Mcp-Name` 标头的测试。
  资源服务器会检查这些标头，但此移植版中没有测试发送不匹配的标头。
- 对话记录与 README 一致性检查

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->