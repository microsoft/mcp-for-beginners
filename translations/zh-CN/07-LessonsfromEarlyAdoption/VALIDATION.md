# 模块 07 验证证据

**检查日期:** 2026-12-03. **范围:** 英文源文件和新的本地 Python
仅在 `07-LessonsfromEarlyAdoption` 下的示例。此记录不证明
其他模块、翻译副本、外部服务器或生产部署的情况。

## 结果

替换后的 Python 服务器和客户端使用官方
`mcp==2.3.0` 包运行。 <strong>九项集成测试通过</strong> 在将固定版本的直接依赖恢复到全新环境后。测试实际运行
stdio 子进程和原始现代请求，而不是模拟的 SDK。
三个业务场景仅作示例。此前声称的客户

成果和合规保证没有证据支持，相关说法已从
文章中删除。真实客户成果仍为
未验证 <strong>未验证</strong>.

## 发现问题及替代方案的证据

以下原始来源链接固定到已审阅的基线，
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`而非不断变动的分支。

| 发现项 | 原始证据 | 解决方案和证据 |
| --- | --- | --- |
| 07-01：采用情况和数值成果缺乏来源 | [支持结果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) 声称成本降低 30%、一致性提高 45%； [财务结果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 声称部署速度提高 40%。这些数字没有附带研究、客户归属、数据集或测量方法。 | <strong>未验证</strong>, 并非经过测量的结果。 [README.md](README.md) 现已说明这些场景为虚构场景，保留其领域经验，并规定了如何测量成果。未声称任何替代性性能数据。 |
| 07-02：Python 代码片段并非可运行的官方 SDK 示例 | [原始导入语句和处理程序](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) 使用 `modelcontextprotocol.create_server`, `ServerConfig`，并包含未定义的应用处理程序。在干净的官方 SDK 环境中， `find_spec("modelcontextprotocol")` 已成功 `None`; `mcp.server.mcpserver.MCPServer` 导入。 | 已替换为 [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 和 [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)，其内容以 [官方注册示例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)为依据，并配有实际 stdio 测试。 |
| 07-03：医疗保健代码片段和合规保证缺乏可运行依据 | [原始 C# 代码片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) 使用 `MCPHostClient`, `EncryptionLevel.Medical`，并且 `HIPAACompliantAuthProvider` 没有包/项目实现，却声称完全符合 HIPAA。 | 已替换为经过执行的合成医疗保健参考工具。临床实用性和合规性仍为 <strong>未验证</strong>; 未进行临床或法律评估。未声称已编译被删除的代码片段。 |
| 07-04：金融代码片段缺少可运行实现 | [原始 Java 代码片段](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) 引用 `org.mcp`, `SOCCompliantAccessControl`以及缺少源码或构建清单的应用专用提供程序。 | 已替换为通过 MCP 执行的有限范围十进制算术。测试涵盖已知结果、零值/和满额概率及恢复、最大风险敞口、半分舍入和无效输入。旧代码片段的 Java 编译情况 <strong>未验证</strong>; 因为本模块中没有完整的 Java 项目。 |
| 07-05：重构的 Playwright 和 Azure 示例并非可执行的发布方实现 | [原始浏览器代码](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) 使用 `createServer` ，来自 `modelcontextprotocol`; [Azure 部分](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) 介绍托管式托管和一个 `mcp.microsoft.com/v1` 没有实现的自定义资源。 | 已替换为发布方来源链接和具体的实验边界。 [Playwright 来源](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) 指出了其实际包名。 [Azure 来源](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 区分服务工具与远程托管。两个外部实现都未执行。 |
| 07-06：设置说明包含不匹配的包和过时的主机指引 | [原始供应商指南](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) 将 VS Code 配置指向 `settings.json`；第 278、319 和 338 行内嵌了旧版 MarkItDown、Playwright 和 Dev Box 包名。 | [修订后的指南](microsoft-mcp-servers.md) 链接到当前主机指引和固定版本的发布方证据。正确记录的标识分别是 Python `markitdown-mcp`、npm `@playwright/mcp`以及目录中列出的 `@microsoft/devbox-mcp`。安装情况仍为 <strong>未验证</strong>; 已删除未固定版本的一键命令，而非悄然替换。 |
| 07-07：旧版 Foundry 命令并非当前服务指引 | [原始 Foundry 设置](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) 安装了实验性的基于 Git 的实现。 | 该 [发布方通知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 明确标注这些信息已过时，并引导读者查看远程预览。指南现保留这一区别。预览可用性和协议支持仍为 <strong>未验证</strong>. |
| 07-08：外部服务器说明夸大了兼容性和成果 | [原始概述](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) 在没有测量数据的情况下声称产生了现实影响； [浏览器轶事](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) 声称生成的测试首次运行即通过，但没有可执行产物。 | 现在，每项外部集成都明确标注了 <strong>未验证</strong> 协议/执行边界。来源说明并不代表发现结果、安全认证或生产力测量证据。已删除无法获取的 SQL 博客归属信息和缺乏支持的轶事。 |

这些是文档和示例可复现性方面的发现。本记录
不公开私有漏洞信息，也不声称进行了全面的
安全评估。

## 来源和版本检查

该 [最新规范 URL](https://modelcontextprotocol.io/specification/latest)
在本次审查期间重定向到了 `2026-07-28.md` 。
[版本化变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
定义了测试所用的无状态请求、发现、结果元数据、缓存字段和
错误代码变更。

官方 Python SDK 标签 `v2.3.0` 通过 GitHub 的 Git 引用 API
解析为提交 `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
已安装的包报告的版本为 `2.3.0`。注册、提示、
发现和采用情况的来源链接位于 [示例 README](samples/python/README.md).
。领域测试数据和公式是原创教学代码。

外部能力说明依据以下发布方来源进行了核查：

| 发布方仓库 | 审阅的修订版本 | 来源 |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [目录](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) 和 [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [弃用通知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL 和 Microsoft 365 Agents Toolkit 的说明归因于
Microsoft 目录，而非对其实现的审查。
未声称运行过这十项外部集成中的任何一项。

## 复现本地检查

在 PowerShell 中从仓库根目录执行：

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

在记录的运行中，虚拟环境存放在会话产物
存储区，而未提交到仓库。命令使用该环境的
Python 绝对路径；上面的相对路径版本是
等效的贡献者工作流。

| 检查项 | 观察到的结果 |
| --- | --- |
| 运行时 | Windows x64，CPython `3.13.17` |
| 全新依赖恢复 | 退出代码 0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 退出代码 0； `No broken requirements found.` |
| Python 编译 | 退出代码 0 |
| Pytest | 退出代码 0； `9 passed` |
| 文档所述客户端 | 退出代码 0；观察到的字段见下文 |
| Markdown lint | 退出代码 0；CLI `0.24.2`，引擎 `0.42.2` |

观察到的客户端字段 (摘录，并非完整输出):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

这些 [集成测试](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 证明了：

- 在禁用缓存的情况下从服务器实际发现内容，随后进行类型化
  能力检查，并检查工具、资源和提示。
- 两类支持主题和人工审核标记、固定的医疗保健测试数据，
  以及 `"12.00"` 预期损失结果。
- 五种金融边界情况，包括零值/和全额损失限额、最大
  风险敞口，以及半分时的四舍五入行为。
- 对未知/项、缺失的测试数据参数和十四个无效
  金融数值的明确错误，包括非有限值、负值、超出范围、
  精度过高、类型错误、科学计数法和尾随换行符输入。
- 缺少资源时的 JSON-RPC `-32602`.
- 作为独立进程运行的完整文档所述客户端。
- 原始 stdio 发现和列表查询 <strong>无需初始化</strong>, 即可获得必需的结果
  和缓存字段、服务器身份元数据，以及不受支持版本的 `-32022`.

原始请求独立于高级客户端的序列化过程。
这并非全面的协议一致性测试。

## 独立 Inspector CLI 检查

2026-12-03，官方 Inspector CLI 报告的版本为 `2.17.0` ，并
在 <strong>现代</strong> 模式下成功列出并调用了新服务器的工具。
经验证，只读源码检出位于
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
。Node.js 报告的版本为 `v26.14.0`。这是对该 **从源码构建的 CLI**,
的证据，而非已发布的 npm 包、浏览器 UI 或对 Inspector 源码树的审计。

两次调用均以零退出。 `tools/list` 返回了三个工具：
`lookup_support_article`, `get_training_case`，以及 `estimate_demo_expected_loss`.
调用 `estimate_demo_expected_loss` 返回了 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`，以及 `formula_version="demo-el-v1"`.

以下命令使用与上文相同的 Python 环境。设置 `$node` 为
Node 可执行文件， `$inspector` 为源码构建的
`clients\cli\build\index.js`，并设置 `$artifacts` 为现有的私有临时
目录，其中包含 `inspector-client.json` ，并配有 `{}`。配置和状态都保留在该临时目录中，不会写入其他用户的 Inspector 配置。
保留十进制输入为字符串，而非依赖

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` 键
值强制转换。每条命令都会启动各自的 stdio 服务器进程。/记录的运行将完整结果 JSON 文件及相应的
和
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`保存在会话产物存储区。解析后的
`module07-inspector-loss.stderr.log` 结果已检查，确认恰有三个工具，且成功返回合成的
预期损失结果，其值为
。 `"12.00"`.

这为本地服务器增加了跨客户端证据，但并未验证
外部集成、HTTP、UI 工作流或完整的协议一致性。

## 限制和持续验证

**未验证:** HTTP 传输和标头、远程 OAuth/授权、云端
部署、浏览器工作流、EHR/数据库集成、提供程序调用、
临床有效性、风险模型有效性、合规性、外部服务器
修订版本、非 Windows 执行，以及除 CPython 以外的运行时
`3.13.17`。本地测试数据测试不要求也未测试这些项目。

依赖项采用直接依赖版本固定，并非完整的传递依赖锁定文件。
未来的软件包可用性和未来的全新恢复需要新的证据。
这些检查通过并不能证明未来版本仍然最新或安全。

验证约定包括 `requirements-test.txt`、上文的 pytest
命令以及文档所述的客户端命令。该约定已提交给
协调根级 CI 的负责人；本模块范围内的更改不会编辑根工作流，
也不声称这些工作流已运行。

需要常规自动重新翻译的英文更改：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`，以及
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
下的文件 `translations/` 或 `translated_images/` 均未更改。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->