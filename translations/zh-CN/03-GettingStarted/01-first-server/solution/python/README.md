# Python 中的首个 MCP 服务器

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

构建一个本地服务器，提供算术工具和问候语资源。
服务器使用标准输入和输出 (stdio) 来交换结构化
JSON-RPC 消息并与客户端通信。

## 你将学到什么

启动 stdio 服务器，并将客户端连接到其工具和资源。

## 先决条件

使用 CPython **3.13.17** 和官方 Python SDK **mcp==2.3.0**.

## 设置并运行

在此目录中，创建并激活虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 来替代前述命令。
服务器会等待 stdin 上的 JSON-RPC 消息；终端处于空闲状态是正常的。
按 Ctrl+C 停止它。若要试用示例客户端，请打开第二个终端，
激活同一个虚拟环境，并在此目录中运行：

```sh
python ../../../02-client/client_example_python.py
```

客户端会启动自己的服务器，发现该服务器，并调用 `add` 和 `subtract`,
并读取 `greeting://World`。其输出包括结果 `8` 以及 `6` 和
问候语 `Hello, World!`。它会独立于你的
当前目录解析服务器路径。完成后，单独停止第一个服务器。

## 你将学到什么

`MCPServer` 根据类型提示推导工具模式，并注册动态的
资源模板。模式描述工具预期的输入；资源
模板包含一个变量，例如 `{name}` 在 `greeting://{name}`中
类型提示，例如 `a: int`，声明预期的 Python 值类型。SDK 会处理
发现、请求元数据 (随请求附带的信息)，以及错误。
无需自定义协议流适配器或初始化握手。

从仓库根目录开始，按照
[Python 通用测试说明](../../../tests/python/README.md).
这些测试会实际运行 stdio 服务器、两个工具、资源模板、
无效参数、确定性列表、缓存提示和不支持的版本。

源码模式： [官方 SDK 入门步骤](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## 故障排除

如果客户端无法导入 `mcp`，请激活安装了
相关依赖项的环境。如果服务器看起来处于空闲状态，这是正常的，直到客户端
通过 stdio 发送请求。

## 检查你的理解

示例客户端是否需要你在第一个终端中启动的服务器？
不需要。它会启动自己的服务器进程。

## 总结

该服务器通过 stdio 提供算术工具和问候语资源。

## 下一步

继续学习 [你的第一个客户端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->