# Python 中的任务

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

选择启用 `io.modelcontextprotocol/tasks` 扩展，保存任务句柄，
重启，然后轮询同一个句柄，直到获得结果。请先阅读
[课程概览](../../README.md) 。

## 前置条件和设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用 `source .venv/bin/activate` 激活。
唯一锁定的依赖项是 MCP SDK 2.3.0。SQLite 随 Python 一起提供。

## 文件

| 文件 | 用途 |
| --- | --- |
| `server.py` | 报告服务器。 `TasksExtension` 提供 Tasks 通信协议，并将任务存储在 SQLite 中。 |
| `client.py` | Tasks 模型、 `TaskClient`, `TasksClientExtension`，以及一个会在任务进行中重启的 stdio 演示。 |
| `wire_trace.py` | 通过内存中的 Streamable HTTP 运行服务器，使用两个演示调用方并记录通信内容。 |
| `fixtures/wire-trace-2026-07-28.json` | 已提交的通信记录。 |
| `test_tasks.py` | 21 个测试，每个测试对应本 [课程](../../README.md#verify-the-behavior). |

## 运行

```powershell
python -W error client.py
```

客户端通过 stdio 启动 `server.py` 三次。每个服务器进程
都共享同一个 SQLite 文件，因此第三个进程可以恢复第二个进程创建的
任务。客户端会输出一份 JSON 报告。请将其与
[预期输出](../../README.md#run-the-lab).

客户端的状态目录 (`.task-state`) 会在退出时被删除。若要保留
`tasks.db` 和 `handle.json` 以便检查，请运行
`python -W error client.py --keep-state`.

## 检查通信记录

```powershell
python -W error wire_trace.py --check
```

预期会有一行以 `Checked 8 exchanges` 开头并以
`every request sent 2026-07-28.` 该检查还会确认每个
`tasks/*` 请求都通过 `Mcp-Name` 头传递了任务 ID。

该测试数据记录了 SDK 自身的客户端名称和版本。升级
SDK 后，使用 `python -W error wire_trace.py` 重新生成，并在提交前检查
差异。

## 验证

```powershell
python -W error -m unittest -v test_tasks
```

预期有 21 个测试通过。大多数测试使用模拟时钟，在内存中的 Streamable HTTP 服务器上运行，
因此不会休眠，也不会监听任何端口。
重启测试会关闭一个服务器和客户端，然后在同一个 SQLite 文件上启动新的服务器和客户端。文档客户端测试会以
子进程的形式运行。 `client.py` 作为
子进程。

你也可以使用 pytest 运行相同的测试：

```powershell
python -m pytest -q -p no:cacheprovider
```

预期 `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->