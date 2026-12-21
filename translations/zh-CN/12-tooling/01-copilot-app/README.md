# 在 GitHub Copilot 应用中使用 MCP 服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**上一个:** [模块 12 概览](../README.md)

**级别:** 中级。 **时长:** 45–90 分钟，不包括安装、
依赖项下载和云资源配置。

将文档服务器和本地计算器连接到
[GitHub Copilot 应用](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
该应用是 <strong>宿主</strong>: 其 MCP 客户端会连接到每个服务器，并向代理提供选定的
工具。 <strong>工具</strong> 是服务器提供的一项操作，例如
将两个数字相加。仅凭提示无法证明工具已运行；请检查
工具调用及其结果。

练习会使用两种通信方式，称为 <strong>传输方式</strong>. HTTP 连接
到网络端点或 URL。使用 **stdio**, 时，应用会启动本地服务器
进程，并通过其标准输入和输出交换消息。

## 学习目标

- 在应用中查找和管理 MCP 服务器。
- 连接托管的文档服务器并检查其工具结果。
- 使用可执行文件和参数注册本地 stdio 服务器。
- 区分传输设置、身份验证和协议兼容性。

## 开始之前

你需要 [GitHub Copilot 应用](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
一个已登录且获准使用该应用的帐户，以及添加 MCP 服务器的权限。
Microsoft Learn 练习需要互联网连接。计算器练习
需要本地会话、此存储库的克隆副本以及 CPython 3.13.17。
不需要云资源或 API 密钥。

对于本地练习，请创建虚拟环境并安装
[计算器示例的依赖项](../../03-GettingStarted/samples/python/README.md).
该应用可能无法继承你在终端中激活的环境或工作
目录，因此请记录 Python 可执行文件以及以下文件的绝对路径：
`mcp_calculator_server.py`.

步骤参考了 [应用自定义说明](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
屏幕截图显示的是旧版布局。此处尚未测试当前应用界面及其与这些服务器的连接，
因此标签和提示可能有所不同。如果受到组织策略限制，请联系管理员。
如果遇到组织策略限制，请联系管理员。

## 步骤 1：查找 MCP 控件

1. 在应用侧边栏中，选择 <strong>自定义</strong>, 然后选择 **MCP**.
2. 浏览可用服务器，或选择添加自定义服务器的选项。
3. 若要管理已安装的服务器，请打开 <strong>已安装</strong>.

根据官方说明，通过存储库和 CLI 配置的 MCP 服务器也可供应用使用。
更改配置前请检查其适用范围：个人安装和存储库定义的服务器并非
同一设置。不要将 VS Code 设置复制到应用中，也不要假定所有客户端
使用相同的配置架构。
安装前，请检查服务器的发布者、来源、请求的访问权限和启动命令。

本地服务器会在启动它的计算机上运行代码。
仅启用练习所需的工具，并在允许执行前检查工具权限。不要假设添加服务器就会授予不受限制的访问权限，
也不要假定每个应用版本都需要重启；请检查其状态以及任何重新加载
说明。
说明。
说明。

## 步骤 2：连接 Microsoft Learn

此 [Microsoft Learn MCP 服务器](https://learn.microsoft.com/en-us/training/support/mcp)
可搜索官方文档并检索文章和代码示例。其
已发布的端点使用 Streamable HTTP，且无需身份验证。
Streamable HTTP 可以将响应作为事件流返回。服务器发送事件
(SSE) 是此类流使用的格式；较旧的 SSE 传输方式是
另一个独立选项。

1. 在 <strong>自定义</strong> > **MCP**, 中搜索 Microsoft Learn。如果列表中有它，请选择
   该服务器并查看安装提示。如果没有，请使用以下值添加
   自定义服务器：

   | 设置 | 值 |
   | --- | --- |
   | 名称 | `Microsoft Learn` |
   | 传输方式 | HTTP (Streamable HTTP)，而不是旧版 SSE 传输方式 |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | 身份验证 | 无；不要添加凭据 |

2. 确认端点并完成安装。在 <strong>已安装</strong>, 中检查
   连接状态和报告的任何错误。
3. 在可使用此服务器的聊天中，提交：

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. 检查工具调用、参数以及返回的文档
   链接。模型给出的回答并不能证明产生了工具结果。
   如果工具不可用，请检查服务器状态、策略限制和错误，不要将回答视为成功。
   如果工具不可用，请检查服务器状态、策略限制和错误，不要将回答视为成功。

该端点曾使用旧版 `2025-03-26` 修订版返回结果。
对 `2026-07-28` 的支持尚未确定；搜索成功
并不能确定应用使用了哪个修订版。

在浏览器中打开端点并不能算作 MCP 测试。Learn 文档
指出，通过浏览器访问可能会返回 HTTP 405。连接失败也不是禁用 TLS 验证或向此公共端点添加凭据的理由。
连接失败也不是禁用 TLS 验证或向此公共端点添加凭据的理由。

## 步骤 3：连接自己的 stdio 服务器

使用 [Python 计算器](../../03-GettingStarted/samples/python/README.md).
它提供 `add`, `subtract`, `multiply`，并且 `divide`，无需 API 密钥
或数据库。

1. 在终端中，切换到克隆副本中的 `03-GettingStarted/samples/python` 目录，
   按照示例 README 中的说明激活虚拟环境，然后运行：

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   激活环境后，相同命令也适用于 macOS 和 Linux。
   预期结果为 `1 passed`。此测试会使用 Python 的 `-u` 选项
   以无缓冲输出方式启动计算器。它会通过 stdio 测试计算器，而不会测试它与应用的连接。
   继续之前，请解决任何依赖项或测试失败问题。
2. 在 <strong>自定义</strong> > **MCP**, 中，使用以下设置添加自定义服务器。
   具体字段名称取决于应用版本；下面的旧版屏幕截图
   将 stdio 传输方式称为 <strong>本地</strong>.

   | 设置 | 值 |
   | --- | --- |
   | 名称 | `Calculator` |
   | 传输方式 | stdio (本地)，而不是 HTTP 或旧版 SSE |
   | 命令 | 虚拟环境中 Python 可执行文件的绝对路径 |
   | 参数 | `-u`，然后是 `mcp_calculator_server.py`的绝对路径，作为两个参数 |
   | 环境变量 | 此示例不需要 |

   例如，在 Windows 上，命令可能是
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   脚本参数可能是
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   请替换为你自己的实际路径。如果路径中包含空格，请将可执行文件与其参数
   分开。输入 `-u` 然后输入脚本路径，
   并按照表单的参数输入规则，将脚本路径保留为一个参数。
   这会单独配置应用的服务器进程，与测试配置相互独立。

   ![旧版自定义服务器表单的屏幕截图，显示本地传输方式、命令、参数和环境变量。](../../../../translated_images/zh-CN/config-stdio.7f605ca4d41a23a1.webp)

   屏幕截图中的文件系统服务器占位内容并非此
   计算器练习的配置值。宿主会启动 stdio 进程；不要启动单独的
   HTTP 监听器，也不要输入 URL。在 Windows 以外的系统上，请选择适用于
   该操作系统的虚拟环境中的 Python 可执行文件。

3. 保存配置，并检查服务器状态及其公开的工具。
4. 在可使用此服务器的聊天中，提交：

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. 确认 `add` 调用确实使用这些参数运行，并
   返回了 `8`。也可以使用 `divide`再次测试，使用 `a=10` 和 `b=0`，以便
   检查工具错误，而不是将其误认为有效结果。

对于 stdio，stdout 承载 MCP 消息。服务器诊断信息应写入 stderr，
而非 stdout。在终端中等待 MCP 输入的进程并不能证明成功或失败；
请使用 MCP 客户端检查发现、列表和调用。

此处尚未测试应用与计算器之间的连接及其错误显示方式。
独立测试无法确定你已安装的应用会使用哪个修订版。
独立测试无法确定你已安装的应用会使用哪个修订版。

## 步骤 4：配置身份验证和环境变量

对于需要身份验证的 HTTP 服务器，请遵循其提供商的
说明。如果提供商要求 OAuth，优先使用宿主支持的 OAuth 登录流程。OAuth
是一种向服务授予有限访问权限的协议。OAuth
客户端 ID 用于标识客户端；它不是访问
令牌，单独输入它也无法完成授权。

如果提供商明确要求 API 密钥标头，只在
指定的服务器配置中输入，并确认宿主如何存储它。不要将
令牌粘贴到提示、屏幕截图、源代码或共享配置中。远程端点请使用
HTTPS；开发用 HTTP 监听器应绑定到
运行客户端的计算机上的环回地址。

![旧版 HTTP 服务器表单的屏幕截图，显示 URL、标头和可选的 OAuth 客户端 ID 字段。](../../../../translated_images/zh-CN/config-http.b30537274d2c549a.webp)

此旧版表单展示了特定于传输方式的字段，并不代表已验证
对所有提供商的 OAuth 流程的支持。此处尚未测试凭据存储、OAuth 注册、
令牌刷新和经过身份验证的连接。

对于 stdio，请向子进程提供所需的环境变量，
不要将机密放入命令参数中。不要假定交互式 shell 中的任意变量都会被继承。
计算器不需要任何机密。
即使服务器不需要凭据，也请检查其权限。

## 单独检查协议兼容性

此处的 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
是基准，并不意味着所有宿主和外部服务都兼容。

- [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  每个现代请求都携带协议元数据；不存在 `initialize`
  握手。服务器会实现 `server/discover`，客户端可能会借此
  了解支持的版本和功能。
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  请求使用 POST、版本和方法标头，以及匹配的请求元数据。
  `tools/call` 还要求 `Mcp-Name`。协议会话和旧版 GET SSE
  流已移除。请求的响应仍可能是 SSE 流。
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  本地子进程通过 stdin 和 stdout 通信。选择 stdio
  本身并不会选择现代协议。

旧版 **SSE** 传输选项不同于 Streamable HTTP
请求的 SSE 响应。只有在有意连接兼容客户端支持的旧版
服务时才使用它。请将任何旧版连接记录为旧版，
不要将其视为现代协议兼容性的证据。

计算器的独立测试会检查现代协议的发现和调用；它不能
证明应用选择了哪个修订版。对于你自己的连接，请记录宿主
版本、服务器版本、传输方式、观察到的协议修订版、工具参数，
以及结果或错误。SDK 版本和绿色的连接指示灯都不是线上的
通信证据。

## 故障排除

| 症状 | 检查内容 |
| --- | --- |
| 列表中没有 Microsoft Learn | 使用上面的 URL 将其添加为自定义 HTTP 服务器；检查组织策略和网络访问。 |
| 计算器无法启动 | 检查 Python 和脚本的绝对路径、所选的 stdio 传输方式，以及依赖项是否安装在该 Python 环境中。再次运行 pytest 命令。 |
| 计算器测试在 `server/discover` | 时超时。检查 Python 和 SDK 版本并重新运行测试。该测试会使用 `-u`启动服务器；如果仍然失败，请记录错误，不要假定连接有效。 |
| 应用连接计算器时超时 | 检查 `-u` 是否位于应用服务器参数中的脚本路径之前。如果连接仍然失败，请检查服务器状态和错误。 |
| 聊天中无法使用该工具 | 在 <strong>已安装</strong>, 中检查服务器状态和已启用的工具，然后查看任何权限提示或错误。确认聊天使用的是可用该服务器的环境。 |
| 回答中没有工具调用 | 明确要求使用指定工具并检查调用。不要将未经工具辅助的回答视为连接成功。 |
| 除以零时返回错误 | 这是预期行为：示例会拒绝除数为零的情况。请尝试非零除数以获得成功结果。 |

不要通过禁用 TLS 验证或分享凭据来绕过错误。

## 总结

你已经学会如何配置托管的 HTTP 服务器和本地 stdio 服务器，
并区分真实的工具调用与未经验证的回答。连接自己的服务时，
请分别检查身份验证、工具权限和协议兼容性。
连接自己的服务时，请分别检查身份验证、工具权限和协议兼容性。

最后，请说明为什么成功的 `add` 结果不能证明应用
使用了 `2026-07-28`：兼容的旧版连接也可能产生相同结果。
完成后，如果不再需要计算器服务器，请在 <strong>自定义</strong> >
<strong>已安装</strong> 中将其禁用或移除。

返回 [模块概览](../README.md#finish-the-journey) 以选择
下一个项目，或分享你的学习成果。

## 其他资源

- [自定义 GitHub Copilot 应用](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [应用存储库配置参考](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  使用 `.github/github-app.yml` 来配置应用存储库设置；不要假定它是
  MCP 服务器配置架构。
- [Microsoft Learn MCP 服务器](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP 社区交流渠道](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->