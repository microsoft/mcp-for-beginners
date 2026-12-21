# 运行示例场景

此本地应用通过官方 MCP Python SDK 演示客户支持参考资料检索、
医疗培训案例检索和金融算术。
所有示例数据均为虚构。它不会调用模型、
发送工单、访问电子健康记录 (EHR)，做出财务
决策，也不会使用外部服务。

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这是以下内容的本地练习： [早期采用的经验教训](../../README.md).
运行并检查示例需要 10–15 分钟，不包括安装 Python 和
下载依赖项的时间。

上级课程介绍了 stdio、JSON-RPC、架构及其他 MCP 术语。
在 Python 中，装饰器用于向服务器注册函数，Pydantic
模型用于描述和验证结构化数据。

## 学习目标

- 运行客户端，并识别其三个合成工具的结果。
- 说明为什么检索到的提示本身并不能强制执行人工审核。

## 要求

- Python 3.10 或更高版本；示例基线版本为 CPython `3.13.17`.
- `mcp==2.3.0`，并在 `requirements.txt`.
- `pytest==9.2.0` 中为测试固定了版本； `requirements-test.txt`.

SDK 和协议版本是分开的。

## 安装并运行

在仓库根目录打开终端，然后切换到示例目录：

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

在 Windows 的 PowerShell 中：

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

在 macOS 或 Linux 上，切换到 `07-LessonsfromEarlyAdoption/samples/python`,
使用 `python3` 创建环境，运行 `export PYTHONUNBUFFERED=1`，然后
将 `.\.venv\Scripts\python.exe` 替换为 `./.venv/bin/python`.
无需凭据。客户端会启动并关闭一个 stdio
子进程；它不会留下正在侦听的网络服务。

成功运行后，客户端会输出包含以下值的 JSON，以及
其他字段：

| 字段 | 预期值 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

测试命令应以非零数量的测试通过结束，且没有
失败。客户端会在一次运行中调用这三个工具、读取资源并检索
审核提示；它不会调用模型。

只有在连接 stdio MCP 客户端时才直接运行 `server.py` 。它会等待 stdin 上的
JSON-RPC；它不是交互式终端应用程序。切勿将诊断信息打印到 stdout，因为该流承载协议消息。
。

## 故障排除

- **找不到 Python:** 安装 Python 并重新打开终端；使用
  `python --version` (或 `python3 --version` （macOS）/（Linux）) 检查版本。
- **无法安装依赖项:** 检查网络连接和软件包
  是否可用，然后在示例目录中重新运行安装命令。requirements 文件固定了直接依赖项的版本，但并未固定所有传递依赖项的版本。
  。
- **找不到模块:** 安装和客户端命令都要使用
  虚拟环境中的 Python，而不是系统解释器。
- **服务器似乎一直在等待:** 停止直接启动的 `server.py` ，使用
  按 Ctrl+C，然后改为运行 `client.py` 。服务器期望从
  stdin 接收协议消息，而不是接收键入的命令。
- **`server/discover` 超时:** 确认 `PYTHONUNBUFFERED=1` 已在
  终端中设置，然后重试客户端。是否有帮助尚不确定：SDK 不会将该变量传递给服务器子进程，而且即使设置了该变量，仍然发生过超时。
  如果问题仍然存在，请记录完整错误、Python 版本
  和已安装的软件包版本。未固定版本的传递依赖项在不同安装之间可能
  有所差异。
  。
- **测试失败或输出不符:** 检查 Python 和已安装的 SDK
  版本，并查看报告的错误。

## 阅读实现代码

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 使用装饰器注册工具、资源和提示。
`MCPServer` Pydantic 模型会生成结构化的工具输出架构。
Python `Literal` 类型将客户支持和医疗保健输入限制为特定
值；十进制字符串架构则限制金融输入。服务器会针对无效输入返回
明确的工具错误。工具注释用于描述行为，
但不会授予或强制执行权限。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 使用环境自身的 `sys.executable` 来启动
子进程。只有在此 SDK 中使用固定版本的客户端模式才会提供合成发现，
因此客户端会显式发送 `server/discover`，验证返回的版本，
并采用实际结果。不接受缓存的发现结果作为证据。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 涵盖两个客户支持主题、
医疗保健案例、所有公布的基本类型、精确的损失和舍入
边界、无效参数、缺失资源 `-32602`、文档中提到的
客户端、原始现代结果元数据以及不支持的版本 `-32022`.

## 来源与局限

注册方式遵循以下官方来源：
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [工具和资源示例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [提示示例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [客户端实现](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [发现与采用实现](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

领域示例数据和算术是原创教学示例，并非复制自
客户实现或临床/金融模型。仅测试了本地 stdio。
未测试 HTTP、身份验证、部署、模型路由、合规性、外部
服务器和非 Windows 执行。SDK 的旧版
兼容性未被禁用，也未纳入这些测试。

## 总结与后续步骤

返回 [三个场景](../../README.md#three-illustrative-scenarios)
并将其描述与输出进行比较。示例会检索合成数据和审核提示；它不会强制执行审批，也不会调用模型。然后
尝试上级课程中的知识测验。
。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->