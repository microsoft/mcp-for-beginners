# 验证范围受限的 OAuth 访问令牌

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个本地 MCP 服务器，该服务器接受来自可信签发者的范围受限令牌。

## 学习内容

验证令牌的签名和声明，并要求特定范围。

## 前提条件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **PyJWT==2.15.1**.
你需要一个可信签发者，它能够为此本地资源签发访问令牌。
关于 JWT、RS256 和 JWKS 术语，请参阅
[JWT 实验](../../code/jwt-lab/python/README.md).

## 设置并运行

在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 以及
`[ -e .env ] || cp .env.example .env`。复制步骤会保留现有的
`.env` 文件。
设置 `OAUTH_ISSUER`, `OAUTH_JWKS_URL`，以及 `MCP_RESOURCE` 你可信任的
授权服务器和本地端点。对于此启动命令，资源必须设为
`http://127.0.0.1:8000/mcp` 才能用于此启动命令。
获取访问令牌，并将该资源用作/受众，并使用精确的范围
`Admin.Write`；设置 `MCP_ACCESS_TOKEN`。验证器要求 `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`，以及以空格分隔的 `scope` 字符串。
令牌中的确切签发者 URL 必须与签发者配置保持一致。
在本地开发环境之外，对签发者和 JWKS 使用 HTTPS。

```powershell
python server.py
```

在另一个使用相同环境的终端中，运行 `python client.py`.
结果包含当前时间，并带有 `+00:00` UTC 偏移量。
切勿提交 `.env`. `util.py` 用于验证令牌；它不再生成
令牌或将凭据写入 `.env`.

## 学习和验证的内容

服务器通过配置的 JWKS URL 验证 RS256 签名、
签发者、受众、有效期、身份声明以及精确的范围成员资格。
SDK `AuthSettings(validate_token_resource=True)` 添加资源绑定。
SDK 提供 RFC 9728 受保护资源元数据和 401 挑战；
RFC 8707 将已签发的令牌绑定到此资源。
服务器不会将访问令牌转发给其他服务。

这个 [基础阶段](../../code/basic/python/README.md) 使用相同的验证器，但
要求 `mcp:read`；此阶段演示另一种授权策略。
这个 [JWT 实验](../../code/jwt-lab/python/README.md) 讲解签名，而非
OAuth 令牌签发。两个阶段都不能替代真正的授权服务器。

运行 [共享的 Python 测试](../../../tests/python/README.md) 从
仓库根目录。它们会运行真正的 HTTP 监听器，并测试仅用于测试的 JWKS
签发者、格式错误的 bearer 标头、无效签名、签发者/受众/有效期
验证失败、精确范围检查、元数据、UTC 时间戳以及 Host/Origin 检查。
这些离线测试无法验证外部签发者集成或交互式
登录/PKCE；这些都需要单独配置授权服务器。

源码模式： [官方 SDK 授权](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 检查你是否理解

此服务器会签发令牌吗？不会。它会验证来自已配置的
授权服务器的访问令牌。

## 故障排除

如果客户端无法连接，请检查服务器是否正在端口 8000 上运行。
如果遇到 401 或 403，请确认令牌的签发者、受众、有效期以及
`Admin.Write` 范围与设置相符。不要分享令牌或包含令牌的
日志。

## 总结

服务器会验证由签发者提供的令牌，并强制要求指定范围。

## 下一步

继续学习 [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->