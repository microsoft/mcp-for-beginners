# Python 中的订阅

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

监听看板变更，在每次事件发生时重新获取，并在服务器
关闭流后恢复。请先阅读 [课程概览](../../README.md) 。

## 先决条件和设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，使用 `source .venv/bin/activate` 激活。
唯一固定的依赖版本是 MCP SDK 2.3.0。

## 运行

```powershell
python -W error client.py
```

客户端会启动 `server.py` 通过 stdio，演示一个订阅生命周期，
并输出一份 JSON 报告。将其与
[预期输出](../../README.md#run-the-lab).

## 验证

```powershell
python -W error -m unittest -v test_subscriptions
```

预计有 14 项测试通过。大多数测试会直接连接到进程内服务器。
传输丢失测试则会通过内存流运行 SDK 的 JSON-RPC 分发器，
关闭服务器的输出而不返回完成结果，然后打开一个
新连接。它会检查 `SubscriptionLost`、重新监听、在错过变更后获取新快照
、不重放事件，以及新事件的传递。
重试测试会通过 `recording_relay` 从
`wire_recorder.py`，丢弃第一个 `add_task` 响应，并分别在有和没有
一个 `operation_key`的情况下重试。文档所述的客户端测试会将 stdio 客户端作为
子进程运行，并使用 `--record`，然后检查记录的跟踪信息。

## 记录线缆跟踪信息

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

要记录任何语言编写的 stdio 服务器，可将记录器放在其
命令前面： `python wire_recorder.py --out trace.jsonl -- <server command>`.
参见 [区分监听流与调用流](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->