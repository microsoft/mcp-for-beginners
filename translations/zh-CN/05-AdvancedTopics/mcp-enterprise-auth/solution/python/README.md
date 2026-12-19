# Python 中的企业身份验证

> 本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行用户委托、客户端凭据扩展和企业托管
授权，并使用本地 IdP、本地 MCP 授权服务器和两个
本地 MCP 服务器。请先阅读 [课程概览](../../README.md) 。

> [!CAUTION]
> 这些是教学用样例，不是生产代码。它们使用在内存中生成的临时 ES256 密钥
> 签署令牌，使用固定时钟，并通过函数调用来模拟
> “HTTP”请求。它们不会发布 JWKS、轮换
> 密钥、安全存储机密或打开套接字。在实际部署中，请使用你的身份提供商和
> MCP SDK 的 OAuth 支持。

## 先决条件与设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，使用以下方式激活 `source .venv/bin/activate` 代替。
唯一固定的依赖版本是 MCP SDK 2.3.0。它还会安装 PyJWT 和 `cryptography`，
样例会用它们来签署令牌。若要使用 pytest 运行测试，还需安装
`"pytest>=9.2.0,<10"`。标准库的 `unittest` 运行器也可以使用。

## 运行

```powershell
python -W error demo.py
```

演示会运行八个场景，并输出一份 JSON 报告。报告中绝不会
包含令牌。请将其与
[预期输出](../../README.md#expected-output).

要重新生成 HTTP 交互记录 `../../transcripts`，请运行：

```powershell
python -W error demo.py --write-transcripts
```

测试会将已提交的交互记录与新生成的输出进行比较，因此每当你更改样例时，
都要重新生成这些记录。

## 验证

```powershell
python -W error -m pytest -q
```

或者，不使用 pytest：

```powershell
python -W error -m unittest -v test_enterprise_auth
```

预期会有 33 项测试通过。测试无需联网：其中一项测试会禁用套接字并
运行每个场景。每项测试结束时都会执行审计，根据配置中的限制检查每个已签发或
已接受的令牌，因此，任何扩大
访问权限的流程都会导致相应测试失败。请参阅
[验证行为](../../README.md#verify-the-behavior) ，了解测试与各项标准
的对应关系。

## 此目录中的内容

| 文件 | 用途 |
| --- | --- |
| `idp.py` | 企业 IdP。为用户登录，然后将 ID 令牌交换为 ID-JAG (RFC 8693) ，并遵循组策略。 |
| `authorization_server.py` | 使用带路径的发行者的 MCP 授权服务器。支持 `authorization_code` 基于 PKCE 的 `refresh_token`, `client_credentials`，以及用于 ID-JAG 的 JWT bearer 授权类型。除非经过配置，否则不会接受刷新令牌。 |
| `resource_server.py` | MCP 服务器 HTTP 层。检查 `typ`, `iss`, `aud`、作用域和 `Mcp-Method` 以及 `Mcp-Name` 标头，并提供受保护资源元数据。 |
| `discovery.py` | 按照 SEP-2351 的顺序构建元数据 URL，并检查元数据 `issuer`. |
| `client.py` | 三个客户端：用户委托、服务和 EMA 代理。还包括 RFC 9207 检查、扩展协商、回退，以及按发行者索引的凭据。 |
| `world.py` | 将各方连接到一个内存中的环境中，按主机和路径路由请求，并拒绝任何不归其管理的主机。 |
| `tokens.py` | 仅供教学使用的 JWT 签名和验证辅助工具。 |
| `wire.py` | 小型类 HTTP 请求和响应类型。 |
| `asgi.py` | 一个 ASGI 适配器，使 MCP SDK 的 OAuth 提供程序能够在进程内调用这些样例。 |
| `demo.py` | 运行场景、输出报告并生成交互记录。 |
| `test_enterprise_auth.py` | 测试。 |

## 尝试不同的样例设置

`world.build_world()` 接受关键字参数，每次只更改一项设置。
例如，关闭授权服务器元数据中的 ID-JAG 配置
并为 EMA 代理提供一个回退客户端。在此目录中运行：

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

预期输出：

```text
200 ['fallback:authorization_code']
```

如果没有 `fallback=`，代理会在发送任何令牌请求之前 `ExtensionUnavailable` 引发异常。
请阅读 `build_world` 中的 `world.py` 其他设置，例如
和 `metadata_location`, `issue_refresh_tokens`, `include_iss`。
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->