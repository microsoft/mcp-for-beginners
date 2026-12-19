# 实验 3：构建并调试天气服务器

使用 MCP SDK 发布类型化天气工具、资源和提示 **2.3.0**,
然后通过 stdio 和 Streamable HTTP 检查它们的行为。
本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**难度:** 中级。 **时长:** 45–90 分钟（不含设置、下载
和云资源配置）。

## 学习目标

- 声明输入约束和结构化工具输出。
- 区分工具执行错误与 JSON-RPC 协议错误。
- 在工具之外公开资源和提示。
- 在不进行旧版握手的情况下调试当前协议服务器。
- 连接兼容的桌面宿主，而不假设存在生成的 Toolkit 文件。

## 先决条件

完成 [实验 2](../lab2/README.md)。使用 CPython **3.13.17**, 可选的
debugpy **1.8.22**, 以及可选的 Inspector **2.18.0** （需使用 Node.js） **26.14.0 LTS**.
所有安装和/运行命令都在 [天气示例 README](code/weather_mcp/README.md).

## 中。

MCP <strong>工具</strong> 执行一项操作， <strong>资源</strong> 提供由 URI 标识的数据，
而 <strong>提示</strong> 是可重复使用的消息模板。架构描述
客户端在调用工具之前可以检查的字段和约束。

打开 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` 是 SDK 2.x 中的高级服务器类；它取代了 1.x 中的
`FastMCP` 名称。该 `get_weather` 函数接受一个有界且非空的
位置，并返回一个 Pydantic `Weather` 模型。SDK 会生成输入和
输出架构，并生成 `structuredContent`.

该工具返回确定性的教学数据，而非随机天气预报。
它的 `source` 字段说明结果并非实时天气。空白或仅包含空格的
位置会引发错误；错误不会作为成功字符串返回。

该 `weather://guide` 资源说明了这一限制。该 `weather_report`
提示要求模型披露这一点。使用 Inspector 列出并调用这三种能力类型；不要把提示模板误认为会自动运行
工具的指令。
。

## 运行并连接

按照 [示例设置说明](code/weather_mcp/README.md#install-and-run).
操作。入口点支持 `stdio`, `http`，并支持 `streamable-http` 别名。
HTTP 监听地址为 `http://127.0.0.1:3001/mcp`，并显式检查 Host/和 Origin，提供
JSON 响应，并使用无状态请求。

在使用当前协议的 Toolkit Agent Builder 中，将此端点添加为自定义
Streamable HTTP MCP 服务器，并选择一个可用的模型部署。提问：
`What does the Seattle weather fixture say, and is it a live forecast?`
确认回答披露了这些合成数据。

如果没有获批的部署，请跳过 Agent Builder，改用
Inspector 或下面的自动化测试。此示例不提供
自动启动 Agent Builder 的配置文件。

## 调试与验证

使用 [Inspector 源代码设置说明和 CLI 命令](../inspector/README.md).
发现服务器，列出工具、/资源/和提示，调用 `get_weather`，读取
`weather://guide`，并使用位置参数获取 `weather_report` 。
检查结构化工具内容和可用的缓存提示。Inspector 的
CLI 可能会省略线缆封装中的 `resultType: "complete"`.
对于 Seattle，预期会得到 `temperature_c` 21, `condition` `Sunny`以及一个 `source`
，用于表明结果是教学用固定样例。同样的数据并非任何城市的
天气预报。

这些 [示例调试说明](code/weather_mcp/README.md#debug-and-test)
仅在回环地址上启动 debugpy。在 `get_weather`中设置断点，附加
VS Code，然后从客户端调用它。调试器进程启动并不能
证明可视化宿主已连接。

在模块根目录的验证环境中运行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

这些是实际的 SDK 路由，不只是对 Python 函数的调用。测试涵盖
当前元数据和路由标头、资源/和提示、无效输入、
资源缺失错误 `-32602`，以及无需
初始化或会话 ID 的独立 HTTP 请求。

## 检查与故障排除

为什么同时公开工具和资源？工具针对某个位置返回结构化
观测结果；资源则说明如何解读该结果。
提示是一个模板，本身不会调用工具。空白位置属于
错误，而不是天气预报。

如果 HTTP 端口正忙或 Inspector 无法连接，请停止其他监听进程，
并检查
[示例故障排除指南](code/weather_mcp/README.md#troubleshooting).

中的 URL 和传输方式。
[你已探索这三种能力类型及其限制。返回到](../lab2/README.md)上一课：实验 2
[；或者继续学习实验 4：自动化开发工作流](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->