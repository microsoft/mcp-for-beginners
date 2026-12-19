# 保护 MCP 端点

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

将本地 MCP 客户端连接到由颁发方提供的令牌保护的服务器。

## 你将学到什么

配置令牌验证，并区分身份验证与令牌颁发。

## 先决条件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **PyJWT==2.15.1**.
你需要一个可信的颁发方，它能够为此本地资源颁发访问令牌。
有关 JWT、RS256 和 JWKS 术语，请参阅 [JWT 实验](../../jwt-lab/python/README.md).

## 设置并运行

在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。复制步骤会保留已有的
`.env` 文件。
将 `OAUTH_ISSUER` 和 `OAUTH_JWKS_URL` 设置为可信颁发方及其公开
密钥集 URL，并设置
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
从该颁发方获取 RS256 访问令牌，其受众/资源等于
，且范围 `MCP_RESOURCE` 必须精确为 `mcp:read`。将其放入 `MCP_ACCESS_TOKEN`.
在本地开发环境之外，请对颁发方和 JWKS 使用 HTTPS。

```powershell
python server.py
```

运行 `python client.py` 并在第二个终端中使用相同的环境。
客户端会发现现代服务器并调用 `get_time`，它会返回
带时区的 UTC 时间戳。切勿提交 `.env` ，也不要将提供商 API 密钥用作
MCP 访问令牌。

## 你将学到什么

官方 SDK 的 `TokenVerifier` 和 `AuthSettings` 会强制实施身份验证、
精确范围和资源绑定。本阶段使用共享的
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)，它会根据 JWKS 检查 RS256
签名、颁发方、受众、必需的身份声明以及
解决方案阶段要求使用 `Admin.Write` 而不是 `mcp:read`.
不再保留固定令牌或自定义标头解析中间件。

SDK 会发布 `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
未进行身份验证的调用会收到 401 响应，其中包含 `WWW-Authenticate` 以及指向元数据的
指针。令牌有效但缺少所需范围时，会收到 403 响应。
为精确的资源请求令牌遵循 RFC 8707。
此示例使用现有令牌；它不演示交互式
登录、同意或 PKCE。

从以下位置运行 [共享 Python 测试](../../../../tests/python/README.md) （位于
仓库根目录）。测试使用仅供本地测试的 JWKS 颁发方和真实 RSA
签名，而不是绕过验证的验证器。与外部颁发方集成需要
凭据和可信颁发方。

源代码模式： [官方 SDK 授权](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 检查你是否理解

此示例会颁发访问令牌吗？不会。它会验证可信
颁发方提供的令牌。

## 故障排除

如果客户端无法连接，请检查服务器是否正在 8000 端口上运行。
如果收到 401 或 403，请确认令牌的颁发方、受众、有效期和 `mcp:read`
范围与设置相符。不要分享令牌或包含令牌的日志。

## 总结

服务器会先验证颁发方提供的令牌，然后再处理请求。

## 下一步

继续学习 [身份验证解决方案](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->