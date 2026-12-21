# 了解已签名的 JWT 声明

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

无需启动 MCP 服务器，即可对本地教学令牌进行签名和验证。

## 你将学到

识别常见的 JWT 声明，并说明签名验证的内容。

## 先决条件

使用 CPython **3.13.17** 和 **PyJWT[crypto]==2.15.1**.
周边的 MCP 示例使用 **mcp==2.3.0**; 此先决条件实验不会
提供 MCP 端点。

## 设置并运行

在此目录中运行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

在 macOS 或 Linux 上，使用以下命令激活 `source .venv/bin/activate`.
程序会生成一个临时 RSA 密钥，对有效期为五分钟的 RS256 JWT 进行签名，
并在打印声明前验证签名、签发者、受众和有效期。
密钥和令牌不会写入磁盘。

输出是一个 Python 字典，其中包含 `iss` (签发者), `aud` (预期
受众), `sub` (主体), `client_id`, `scope`, `iat` (签发时间)以及
`exp` (到期时间)每次运行时，时间都会变化。

## 你将学到的内容

JSON Web Token (JWT) 携带声明：例如谁签发了令牌，以及
令牌面向谁。RS256 是一种签名算法，使用私钥
进行签名，并使用公钥验证。JWKS 是一组公开发布的公钥，
验证方可用它来检查签名。

JWT 签名展示的是完整性，而不是 OAuth 登录或授权服务器。
示例生成的密钥仅供学习使用；请勿使用本实验
为受保护的服务器签发令牌。
该 [基础 MCP 服务器](../../basic/python/README.md) 则信任来自
外部签发者的 JWKS，并要求使用绑定资源的访问令牌。

运行 [共享 Python 测试](../../../../tests/python/README.md) ，从
仓库根目录运行这些测试，以覆盖本实验和真实 HTTP 验证器的失败情况。
本实验未实现交互式登录和 PKCE。

参考： [PyJWT 用法](https://pyjwt.readthedocs.io/en/stable/usage.html).

## 故障排除

如果 Python 无法导入 `jwt` 或 `cryptography`，请激活虚拟环境
并重新运行 `python -m pip install -r requirements.txt` （在此目录中）。

## 检查你的理解

对 JWT 签名是否实现了 OAuth 登录？没有。签名展示的是完整性；
登录和授权还需要其他机制。

## 总结

JWT 签名可防止声明在未被察觉的情况下遭到篡改；它并不
实现登录。

## 下一步

继续学习 [基础 MCP 服务器](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->