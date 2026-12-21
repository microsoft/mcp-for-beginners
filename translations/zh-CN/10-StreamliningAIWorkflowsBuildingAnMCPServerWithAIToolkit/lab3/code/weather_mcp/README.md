# 天气 MCP 服务器

了解类型化工具、资源和提示词。
本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可选的 debugpy **1.8.22**,
以及可选的 Inspector **2.18.0**. 天气数据是确定性的固定测试数据，
并非实时预报；无需外部天气账户。

这是 [实验 3](../../README.md)的可运行配套内容。工具会执行
天气查询，资源会说明固定测试数据，而提示词会提供
可重复使用的模型请求。

## 安装并运行

在 PowerShell 中从此目录运行：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

保持服务器运行。其端点为 `http://127.0.0.1:3001/mcp`.
若改用 stdio，请运行 `& $python .\src\__init__.py stdio` 通过 MCP
客户端；stdout 专用于协议消息。完成后，使用
Ctrl+C 停止 HTTP 服务器。

对于 uv，请将 `UV_PROJECT_ENVIRONMENT` 设置为较短的专用路径，例如
`$env:TEMP\mcp10-weather-uv`。若要使用仓库中提交的传递依赖解析结果，请运行
`uv sync --frozen --extra dev
--python 3.13.17`，然后 `uv run --frozen python src/__init__.py http`.
请参阅 [模块的设置和平台说明](../../../README.md#install-and-test-the-complete-module).

## 体验所有功能

按照 [Inspector 的通用设置说明](../../../inspector/README.md) 操作，而不是
安装旧版 Inspector 2.0 依赖包。它是可选的，并非
服务器运行时依赖的一部分。

| 操作 | 输入 | 预期结果 |
| --- | --- | --- |
| `server/discover` | 无参数 | 包含 `2026-07-28` 和服务器标识 |
| `tools/list` | 无参数 | `get_weather` 包含输入和输出架构 |
| `tools/call` | `get_weather`，西雅图 | `temperature_c: 21`, `condition: Sunny`，以及合成数据源 |
| `resources/read` | `weather://guide` | 说明固定测试数据 |
| `prompts/get` | `weather_report`，西雅图 | 合成数据注意事项 |

读取资源前，请先列出资源和提示词。空位置会产生一个
工具结果，其中包含 `isError: true`；缺失资源会返回 JSON-RPC 错误
`-32602`。SDK 会提供所需的 `resultType`、身份元数据以及
缓存提示，无需自定义协议序列化。

对于 Agent Builder，请手动添加本地 Streamable HTTP 端点，并
选择你自己可用的部署。未提供 `.aitk` 连接。云托管的智能体无法访问你的环回服务器。
不提供配置或自动连接。云托管的智能体无法访问你的环回服务器。

## 调试和测试

停止现有监听器，在 VS Code 中选择此环境，然后启动：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

将 Python Debugger 附加到 `127.0.0.1:5678`，在 `get_weather`,
中设置断点，并单独连接 Inspector。这里没有预先配置的复合启动配置。若要进行自动化验证，请安装
模块根目录的测试环境
[模块根目录的测试环境](../../../README.md#install-and-test-the-complete-module),
然后从模块目录运行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

测试会通过真实 SDK 覆盖天气工具、资源和提示词。
可视化调试和 Agent Builder 连接需要交互式检查。

## 安全配置 HTTP

设置 `PORT` 以便在启动前选择其他端口，并更新客户端 URL。
服务器只接受相应环回地址的 Host/和 Origin。它没有
身份验证：不要通过隧道公开它，也不要将其绑定到公网地址。
有关生产环境中的授权、TLS、隔离和按用户权限控制，请参阅
相关的 [部署边界](../../../README.md#connect-and-deploy-safely).

## 故障排除

- 如果由于端口 3001 被占用而无法启动监听器，请停止另一个
  服务器，或设置 `PORT` 并更新客户端 URL。
- 如果 Inspector 无法连接，请检查服务器是否正在运行，并确认你
  为环回 URL 选择了 HTTP，或为 Python 命令选择了 stdio。
- 如果工具报告位置无效，请提供不为空且长度不超过
  120 个字符的字符串。资源缺失属于协议错误，并非天气数据。

返回 [实验 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->