# 通过 HTTP 流式传输 MCP 进度

本课程的目标是 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行本地 HTTP 服务器和客户端，在工具调用期间报告进度。

## 你将学到什么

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
在使用相同环境的第二个终端中运行 `python client.py`.
端点为 `http://127.0.0.1:8000/mcp`.
预期会收到不断增加的进度报告 `1.0/3.0`, `2.0/3.0`, `3.0/3.0`，随后是
已处理的文件名和消息 `hello`.

## 你学到的内容

`process_files` 会模拟工作；它不会读取磁盘上的文件。
`ctx.report_progress` 会将通知作为服务器发送事件发送 (SSE) 中
HTTP POST 响应。常规的 FastAPI `/stream` 路由不是 MCP
实现，也不会在此处使用。旧的 `welcome.html` 不会由
此示例提供。

服务器是无状态的：每个请求都携带自己的协议上下文。它
仅绑定到环回地址 (（本地计算机）) 并验证 Host 和 Origin
标头，以限制它所接受的地址和浏览器来源。
客户端使用现代发现机制和每请求元数据。它不会发送
`initialize`，不会使用会话标头，也不会打开独立的 GET 流。
请勿启用 `json_response=True` （如果你需要流式传输进度）。
这个未经身份验证的本地课程并非用于互联网部署；在向其他用户开放端点之前，先继续学习
授权课程。

运行 [共享的 Python 测试](../../../tests/python/README.md) 从
代码库根目录。它们会验证真实的 HTTP 进度、路由标头、版本错误以及被拒绝的 Host
和被拒绝的/Origin 值。

源码示例： [SDK 进度](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
和 [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## 故障排除

如果客户端无法连接，请检查服务器是否仍在第一个终端中运行，以及
端口 8000 是否已被占用。如果导入失败，请激活安装了依赖项的环境。
在安装依赖项的环境中激活。

## 检查你是否理解

会 `process_files` 读取磁盘上的文件吗？不会。它会模拟工作，并报告
所提供名称对应的进度。

## 总结

本地 HTTP 服务器运行时，客户端会收到请求范围内的进度。

## 下一步

继续学习 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->