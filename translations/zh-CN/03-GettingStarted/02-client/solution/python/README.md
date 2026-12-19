# Python MCP 客户端

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个启动本地 MCP 服务器并与其通信的客户端。

## 你将学到什么

发现服务器功能、读取资源并调用工具。

## 先决条件

使用 CPython **3.13.17** 以及 **mcp==2.3.0**.

## 设置并运行

在此目录中运行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

在 macOS 或 Linux 上，使用以下命令激活 `source .venv/bin/activate`.
客户端启动 `server.py` 通过 stdio 使用 `sys.executable`，并发现
服务器，列出工具和资源，读取 `greeting://World`，并调用
`add(1, 7)`。工具结果为 `{"result": 8}`.
Stdio 表示进程通过标准输入和标准输出交换消息；
`sys.executable` 用于指定运行客户端的 Python 解释器。

## 你将学到什么

`Client(..., mode="2026-07-28")` 可防止自动回退到旧版
握手 (一次初始的协议协商交互)。固定模式会缓存一个
合成的发现结果：一个生成的值
在本地生成，而非从服务器接收。因此，
`session.discover()` 可以在不联系服务器的情况下返回。客户端
明确使用 `send_discover("2026-07-28")`，验证 `DiscoverResult`，并
采用返回的结果供后续请求使用。
类型化结果对象会提供 `.tools`, `.resources`，并且 `.resource_templates`;
它们不是普通列表。

在代码仓库根目录中，运行
[共享的 Python 测试](../../../tests/python/README.md).
它们还会从不同的工作目录执行客户端。

如需进行可选的本地代码查找练习，请参阅
[通过 stdio 查找代码](./code-lookup/README.md)。其中探讨了以下方面的区别
文件夹选择、进程权限和模型数据暴露。

源代码模式： [官方 SDK 客户端传输方式](https://py.sdk.modelcontextprotocol.io/client/transports/).

## 故障排除

如果客户端无法导入 `mcp`，请激活安装了
依赖项的环境。如果发现过程失败，请检查错误输出，并确认
客户端和服务器文件位于此解决方案目录中。

## 检查你是否理解

为什么此客户端要发送显式发现请求？仅使用固定模式时，可能会
返回缓存的合成结果，而不联系服务器。

## 总结

客户端会启动服务器、发现其功能并调用工具。

## 接下来

继续学习 [LLM 客户端课程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->