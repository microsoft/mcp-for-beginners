# 在 Python 中，发现并不等同于信任

> 本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

验证本地注册表列表，固定经某人批准的工具定义，
并将工具输出保留为带引号的数据。请先阅读 [实验概览](../../README.md)
。

## 先决条件和设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，使用以下命令激活 `source .venv/bin/activate` 而不是
固定版本只有 MCP SDK 2.3.0。架构检查使用 `jsonschema`，SDK
已经安装了。

## 运行

```powershell
python -W error client.py
```

客户端会验证 `fixtures`中的三个列表，启动 `server.py` 三次
stdio，并打印 JSON 报告。将其与
[预期输出](../../README.md#run-the-lab).

选修部分是 Beta，且为可选。每次运行都会在空闲
`127.0.0.1` 端口上启动 fixture，然后将其停止：

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## 文件

| 文件 | 用途 |
| --- | --- |
| `trust_gate.py` | 列表验证、包协调、按来源键控的 allow-list、定义哈希、工具门控，以及带引号的输出 |
| `server.py` | 该 `MCPServer` 使用它运行 `--variant trusted` 或 `--variant changed` 通过 stdio。对于选修部分， `loopback_http` 会在 `127.0.0.1` 上提供服务，并配有 AI Catalog 和 Server Card。 |
| `client.py` | 三次运行的演练 |
| `server_card.py` | Beta 选修部分的卡片检索、验证，以及与 `server/discover` |
| `server_card_elective.py` | 针对一种卡片变体运行选修部分 |
| `skill_gate.py` | Skills 选修部分的主机端门控：清单检查、绑定来源的批准、延迟验证读取，以及 `allowed-tools` 授权 |
| `fixtures/skills.json` | 三个已记录的 `skills/list` 快照：可信状态、添加了一个文件，以及描述发生更改 |
| `test_discover_vs_trust.py` | 37 个离线测试 |
| `fixtures/` | 一个有效列表、一个无效列表、一个命名空间错误的列表，以及带有其 `mcp-name` 标记 |
| `schema/` | 固定版本的注册表和 Server Card 架构、其许可证，以及 [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) 包含 URL、提交哈希和 SHA-256 哈希的 |

## 验证

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

预期有 37 项测试通过。也可以使用
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

测试除 `127.0.0.1` 外不使用网络，也不需要凭据，并且 fixture
从不写入任何位置。大多数测试连接到进程内服务器。选修部分的
测试会在空闲的 loopback 端口启动 HTTP fixture，而文档中所述脚本的
测试会运行 `client.py` 和 `server_card_elective.py` 作为子进程，并将
警告视为错误。

| 测试类 | 验证内容 |
| --- | --- |
| `ListingTests` | 有效列表通过验证。无效列表未通过固定架构的验证，而命名空间错误的列表则因命名空间和所有权问题未通过验证。类似的命名空间、包不匹配、错误的 npm 或 OCI 标记、版本范围以及更改过的架构字节都会被拒绝。 |
| `DiscoveryIsNotPermissionTests` | 发现的工具不会自动变得可调用，必须先加入 allow-list。 `readOnlyHint` 不会授予批准。批准取决于配置的来源，而非 `serverInfo`. |
| `ToolPoisoningTests` | 未更改的定义会通过验证。描述发生更改、新增工具或仅注释发生更改时，都会被阻止，直到有人批准为止。更改后的输出和注入文本会保留为带有其来源的引用数据。 |
| `ServerCardElectiveTests` | Beta 选修部分：准确的卡片与 `server/discover` 匹配且不授予任何权限，发生漂移的卡片则不如 `server/discover`，无效卡片无法通过架构验证，非 loopback 的普通 HTTP 会被拒绝，并且目录条目必须且只能包含以下其中一项： `url` 或 `data`. |
| `DocumentedScriptsTests` | 两个脚本都能通过 `-W error`，不会向 stderr 写入任何内容，并会打印关键结果。 |

返回到 [实验概览](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->