# Python 实战服务器与客户端

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython `3.13.17`，官方 `mcp` SDK `2.3.0`和 pytest `9.2.0`.
这是 [实战实现课程](../../README.md):
本课程预计用时 60–120 分钟，不包括设置和下载。你
应该熟悉如何运行 Python，并了解工具和资源。
你将运行客户端、跟踪一次工具调用，并区分提示与
模型响应。
SDK 是用于构建 MCP 应用程序的库。资源模板
描述一组资源地址，例如 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 提供以下功能：

| 类型 | 名称或 URI | 用途 |
| --- | --- | --- |
| 工具 | `completion` | 返回模拟响应，内容来自 `demo-model` |
| 工具 | `add` | 将两个整数相加 |
| 资源 | `models://` | 描述本地演示模型 |
| 资源模板 | `greeting://{name}` | 返回个性化问候语 |
| 提示 | `review_code` | 构造代码审查提示 |

不会联系任何模型提供商。温度和令牌参数只是
示例输入，并不表示实际生成或使用了模型。
令牌是模型使用的文本片段；温度通常会影响
模型响应的多样性。这两个设置都不会改变此模拟。

## 安装和运行

在此目录中，使用目标 Python 解释器：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) 会使用
同一个 Python 解释器启动并关闭其自身的服务器子进程。不要在另一个终端中启动另一个服务器。
它会打印 JSON，其中包含检测到的版本、工具名称、求和 `12`,
模拟补全结果、模型描述、问候语和审查提示。
例如，找到 `"sum": "12"` 以及 `"greeting": "Hello, MCP Explorer!"`.

如果无法激活环境，请运行
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
然后 `.\.venv\Scripts\python.exe client.py` 而不激活环境。请在下面的测试中使用
同一个解释器。如果导入失败，请确认安装是否已针对运行客户端的解释器成功完成。
安装是否已针对运行客户端的解释器成功完成。

**Windows 限制:** 测试期间，使用 Python
`3.13.14` 和 `mcp` `2.3.0`时发现过程超时。上面的设置会取消客户端缓冲，但
SDK 不会将 `PYTHONUNBUFFERED` 转发给服务器子进程。要取消
该进程的缓冲，请显式配置 `env={"PYTHONUNBUFFERED": "1"}` ，或者在
`StdioServerParameters` 中添加 `-u` ，或将其放在服务器脚本之前，作为其 Python 参数的一部分。两种更改都不是已经验证能解决分页超时问题的修复方法。
其参数中。两种更改都不是已经验证能解决分页超时问题的修复方法。

若要让另一个 stdio 客户端启动服务器，请配置 `python server.py`.
直接启动该命令会等待通过标准
输入/输出 (（stdio）)。服务器日志会写入标准错误 (（stderr）)，绝不会写入
标准输出 (（stdout）)，后者承载协议消息。此示例没有远程侦听
器或 OAuth。OAuth 是一种用于授予服务访问权限的框架。
服务。

## 了解当前协议的发现流程

发现流程可让客户端了解服务器支持什么。客户端会选择
`mode="2026-07-28"` ，因此不会悄无声息地使用旧版本。在 SDK
中，选择版本也会预先填入本地发现结果。 `2.3.0`中，选择版本也会预先填入本地发现结果。调用
单独调用 `session.discover()` 可能会直接返回已保存的结果，而
不会向服务器发出请求。要检查实际服务器，客户端会发送
`session.send_discover`，验证响应并检查服务器提供的版本，
然后使用该响应。

后续请求会携带其协议版本和客户端元数据，
即用于标识客户端的信息。此现代流程中没有 `initialize` /
`notifications/initialized` 交换。

## 运行测试

```powershell
python -m pytest -q tests
```

五项检查会启动真实的 SDK 服务器、测试所有功能、拒绝
不受支持的模型和格式错误的参数、运行文档中介绍的两个客户端，
并验证原始 stdio 结果元数据和不受支持的版本错误。
测试套件还涵盖
[分页服务器和客户端](../../pagination/README.md)，包括所有
页面、过期和无效游标，以及缺失的资源。

## 检查服务器

按照 [Inspector CLI 设置说明](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

操作。保持虚拟环境处于激活状态，这样 Inspector 就会启动同一个解释器
并使用已安装的 SDK。

## 检查并继续

找到 `add` 在 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 以及它在 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
中的调用。为什么 `review_code` 本身不算代码审查？它返回的是提示；它不会
调用模型。

客户端会发现服务器，并使用其工具、资源和提示。
补全响应是模拟的，并非由模型生成。返回到
该 [课程练习](../../README.md#exercise) 或尝试
[分页](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->