# 实验 2：将浏览器代理连接到现代 MCP 工具

构建一个浏览器自动化代理，使其能够发现工具，并使用
Playwright 导航页面，还可以选择将工具结果发送到 Microsoft Foundry 模型。
本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**级别:** 中级。 **时长:** 45–90 分钟，不包括设置、下载
和云资源配置。

## 学习目标

- 区分代理宿主、MCP 客户端、服务器和模型提供商 API。
- 无需使用旧版初始化握手即可发现服务器功能。
- 使用真实的无头浏览器导航页面并提取可见内容。
- 将类型化的 MCP 工具架构和结果转换为模型提供商消息。
- 限制权限、成本和工具调用循环。

## 先决条件

完成 [实验 1](../lab1/README.md)，然后安装 CPython **3.13.17**.
示例固定使用 MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
以及可选的 debugpy **1.8.22**. 安装命令、两种传输方式和测试
位于 [可运行示例](code/README.md).

## 浏览器工具的工作方式

这个 [浏览器服务器](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) 使用 Python SDK 封装
Playwright 的 Chromium API。Playwright 可通过 Python 控制浏览器。该
服务器唯一的工具， `inspect_lesson_page`会通过 Playwright 请求拦截加载捆绑页面
；所有其他浏览器请求都会被
中止。无需账号、抓取网站、上传文件或修改真实网站。
这是一个有意限定范围的浏览器适配器，并非要取代
外部 Playwright MCP 项目中的所有工具。

## 运行并检查代理

1. 按照 [示例设置](code/README.md#install-and-run) 并运行 `agent.py`
   而不使用 `--model`.
2. 在输出中 `MCP 2026-07-28` 和 `"resultType": "complete"` 中查找。
   结构化结果包含标题 `MCP browser lesson` 和三个
   标题： `Browser automation with MCP`, `Discover`，以及 `Inspect`.
3. 将返回的文本与 [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)进行比较。修改
   本地副本中的文本，重新运行代理，并观察输出的变化。
   之后恢复原始文本。

打开 [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py)。连接会固定使用
`mode="2026-07-28"` 并显式发送 `client.session.send_discover("2026-07-28")`
，然后验证并采用响应。缓存或合成的
发现结果不足以证明服务器确实作出了响应。
SDK 会为每个请求附加协议版本和客户端功能；
没有初始化握手，也没有隐式协议会话。

模型集成会列出工具，并将每个工具 `input_schema` 传递给提供商，
记录助手工具调用 ID，调用选定的工具，然后在匹配的工具消息中返回
完整的结构化结果。遇到未知工具和格式错误的参数时会明确报错。
模型循环最多运行八轮。

## 连接模型或可视化宿主

这个 [可选的模型路径](code/README.md#optional-microsoft-foundry-inference)
使用 Microsoft Foundry Models 中 Azure OpenAI 的 `/openai/v1/` API。提供你
自己的部署名称，方法是 `AZURE_OPENAI_DEPLOYMENT`。使用 `--model`
即表示选择承担推理费用；默认运行不会产生这些费用。

对于桌面可视化宿主，请启动 `browser_server.py http` 并添加一个自定义的
Streamable HTTP 服务器，地址为 `http://127.0.0.1:3001/mcp`。使用
[Inspector 2.18.0](../inspector/README.md) 或支持当前协议版本的 Toolkit 版本。不要仅仅为了让连接成功，
就选中外部目录中的所有工具。请验证工具发现结果，并仅启用
本练习所需的工具。
。

如果宿主仍然发送 `initialize`，就不能证明它使用了本实验当前的
协议路径。请使用固定版本的 Python 客户端，而不要默默降级。
由 Foundry 托管的远程代理无法访问此环回端点。

## 测试与思考

在模块目录中运行 [完整测试命令](../README.md#install-and-test-the-complete-module).
浏览器测试会在捆绑的测试页面上运行真实的 Chromium；提供商测试
使用实际的 OpenAI SDK、类型化 HTTP 响应和真实的 MCP 工具路由。
不会使用云凭据。

说明哪个边界能防止页面内容变成指令，
为什么此工具没有任意 URL 参数，以及
`resultType`/`structuredContent` 字段与提供商聊天消息有何不同。

**检查:** 模型会将页面文本作为不可信的工具数据接收，而
服务器会将导航限制在其捆绑的页面内。MCP 结果描述的是
工具调用；提供商消息则承载对话和工具响应。
仅靠模型指令无法构成执行边界。

如果缺少 Chromium，请在示例环境中重新运行浏览器安装命令。
如果遇到连接或提供商错误，请参阅
[示例故障排除指南](code/README.md#troubleshooting).

你已发现服务器并检查了受限页面。返回
到 [上一课：实验 1](../lab1/README.md)，或继续学习
[实验 3：构建和调试天气服务器](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->