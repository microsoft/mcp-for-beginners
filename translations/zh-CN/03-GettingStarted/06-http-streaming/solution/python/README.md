# 通过 HTTP 流式传输 MCP 进度

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行本地 HTTP 服务器和客户端，在工具调用期间报告进度。

## 你将学到

通过 Streamable HTTP 接收请求范围内的进度通知。
这些通知属于触发它们的工具请求。

## 先决条件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 设置并运行

在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下命令激活 `source .venv/bin/activate`.
在使用相同环境的另一个终端中，运行 `python client.py`.
端点为 `http://127.0.0.1:8000/mcp`.
你会看到进度报告不断增加 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`，随后是
已处理的文件名以及消息 `hello`.

## 你将学到什么

`process_files` 会模拟工作；不会从磁盘读取文件。
`ctx.report_progress` 会以服务器发送事件的形式发送通知 (SSE) 在
HTTP POST 响应中。普通的 FastAPI `/stream` 路由并不是 MCP
实现，也不会在此处使用。旧版 `welcome.html` 不会由
此示例提供。

服务器是无状态的：每个请求都携带自己的协议上下文。它
仅绑定到环回地址 (本地计算机) 并会验证 Host 和 Origin
标头，以限制它接受的地址和浏览器来源。
客户端使用现代发现机制和每个请求的元数据。它不会发送
`initialize`，不会使用会话标头，也不会打开独立的 GET 流。
需要流式传输进度时，不要启用 `json_response=True` 。
本地课程未进行身份验证，不适合部署到互联网；在向其他用户公开端点之前，请先学习
授权课程。

运行 [共享 Python 测试](../../../tests/python/README.md) ，位置在
仓库根目录。这些测试会验证实际的 HTTP 进度、路由标头、版本
错误，以及被拒绝的 Host/和 Origin 值。

源码模式： [SDK 进度](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
和 [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 故障排除

如果客户端无法连接，请检查第一个终端中的服务器是否仍在运行，
并确认端口 8000 未被占用。如果导入失败，
请激活安装了依赖项的环境。

## 检查你的理解

会 `process_files` 从磁盘读取文件吗？不会。它会模拟工作，并针对所提供的名称报告
进度。

## 总结

本地 HTTP 服务器运行期间，客户端会收到请求范围内的进度。

## 接下来

继续学习 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->