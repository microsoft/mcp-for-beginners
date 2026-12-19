# 测试与调试

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计时长:** 45–90 分钟，不包括设置时间。
**先修课程:** [Inspector](../13-mcp-inspector/README.md) 以及安全
阶段（如 [学习路径](../README.md#your-learning-path).

**学习路径:**
[上一步：Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[下一步：部署](../09-deployment/README.md).

在开始测试 MCP 服务器之前，了解可用的工具和调试最佳实践非常重要。有效的测试可确保服务器按预期运行，并帮助你快速发现和解决问题。以下部分将介绍验证 MCP 实现的推荐方法。

## 概述

本课程介绍如何选择合适的测试方法和最有效的测试工具。

固定版本的 [上游门禁](../../.github/conformance/README.md) 现在涵盖
两种角色：37 个必需的服务器场景和 32 个必需的 Python SDK 客户端
场景，并包含负向控制和保留的线路证据。通过
基线感知服务器作业仍会报告已知故障；这并不意味着通过了干净的
一致性测试。客户端门禁没有故障基线，其文档中说明的
旧版 mock 例外也不能作为 7 月的线路证据。

## 学习目标

完成本课程后，你将能够：

- 描述各种测试方法。
- 使用不同的工具有效地测试代码。


## 测试 MCP 服务器

MCP 提供了一些可用于测试和调试服务器的工具：

- **MCP Inspector**: 一个命令行工具，既可作为 CLI 工具运行，也可作为可视化工具运行。
- <strong>手动测试</strong>: 你可以使用 curl 等工具发送 Web 请求，但任何能够发送 HTTP 请求的工具都可以。
- <strong>单元测试</strong>: 你可以使用自己偏好的测试框架来测试服务器和客户端的功能。

### 使用 MCP Inspector

Inspector 基于 Node.js 构建。 `npx` 命令可在软件包尚未存在于本地时下载该软件包
；npm 可能会缓存下载的软件包。

借助 [MCP Inspector](https://github.com/modelcontextprotocol/inspector) 你可以：

- <strong>发现服务器功能</strong>: 自动检测可用的资源、工具和提示
- <strong>测试工具执行</strong>: 尝试不同的参数并实时查看响应
- <strong>查看服务器元数据</strong>: 检查服务器信息、架构和配置

构建 [TypeScript first server](../01-first-server/solution/typescript/README.md)
并在其目录中运行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

该命令会启动 Inspector 和所选的本地服务器。按照
显示的链接打开 Web 界面，选择现代协议时代，随后
连接以检查服务器的工具、资源和提示。

下图展示了尚未连接本地服务器时的 Inspector 0.10.2；
当前界面可能有所不同。

![较早版本的 Inspector，显示一个尚未连接的 Node stdio 服务器。](../../../../translated_images/zh-CN/connect.141db0b2bd05f096.webp)

你也可以在 CLI 模式下运行此工具，此时需要添加 `--cli` 属性。下面是一个以“CLI”模式运行该工具并列出服务器上所有工具的示例：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

如果你的 npm 注册表中找不到 Inspector 2.18.0，请使用
[从源代码构建的说明](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
以采用仅限 CLI 的替代方案。

### 手动测试

除了运行 Inspector 工具来测试服务器功能之外，还可以采用类似的方法：运行能够使用 HTTP 的客户端，例如 curl。

现代 HTTP 请求彼此独立。无需初始化握手，也没有
协议会话 ID。启动 [基本身份验证的 TypeScript 服务器](../11-simple-auth/code/basic/typescript/README.md)
，并在 `http://127.0.0.1:8000/mcp`中设置 `MCP_TOKEN` 两边 shell 中都生成的本地
密钥。以下 Bash 示例使用 curl；在 PowerShell 中，
请使用 `curl.exe` 以及相应的环境变量语法。

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

成功的线路结果包含 `resultType: "complete"`。发现和列表
还包含缓存元数据，例如 `ttlMs` 和 `cacheScope`。Inspector 和 SDK
的便捷方法可能会将这些字段规范化并移除：验证线路契约时，
请检查原始响应。不支持的版本会返回错误
`-32022`。缺少凭据时会返回 HTTP 401；被拒绝的 Host 和 Origin
会返回 403。此示例不会公开独立的 GET 流。

使用 [自动化 JS/TS 协议测试套件](../tests/javascript/README.md) 来
无需云凭据即可重复验证这些契约。

### 单元测试

为工具和资源创建单元测试，确保它们按预期运行。以下是一些测试代码示例。
安装 [共享的 Python 测试依赖](../tests/python/README.md),
将此示例保存为 `test_example.py`，并在相同的环境中运行：

```sh
python -m pytest -q test_example.py
```

运行成功时会报告一个测试。

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

前面的代码执行以下操作：

- 使用 pytest 框架，让你可以将测试编写为函数并使用 assert 语句。
- 创建一个带有 `add` 工具的 MCP 服务器。
- 使用 `assert` 语句检查特定条件是否满足。

更多示例请参阅 [Python SDK 列表方法测试](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

有了上述文件，你就可以测试自己的服务器，确保它按预期创建功能。

所有主要 SDK 都有类似的测试部分，你可以根据所选的运行时环境进行调整。

### 三个工具，三个问题

某个工具的绿色结果，并不能回答另一个工具要解决的问题：

| 证据 | 它能回答的问题 | 它无法证明的内容 |
| --- | --- | --- |
| 在 Inspector 2.18.0 中成功调用 | 此客户端能否连接到此服务器并成功获取一次结果？ | 运行了哪个协议版本，或服务器如何处理无效输入 |
| 软件包还原 | 固定版本的 SDK 是否安装成功？ | 代码是否使用现代 API 或进行协商 `2026-07-28` |
| 上游一致性测试场景通过 | 服务器是否符合某一项明确指定的规范要求？ | 你的工具是否正确，或未运行的场景是否通过 |

此代码库在 CI 中运行固定版本的上游一致性测试门禁。
[一致性测试门禁指南](../../.github/conformance/README.md) 列出了确切的
软件包版本、提交和测试场景，还包含一个必须导致作业失败的故意损坏的
服务器。将其作为自己 CI 的范例：固定测试套件版本，记录运行了哪些
场景，并保留一个负向测试样例。

## 检查你的理解

为什么要测试无效的工具参数？这是为了确认无效输入会产生
错误，而不会被误认为成功结果。

## 总结

使用 Inspector 进行交互式探索，使用原始 HTTP 查看线路细节，并使用
自动化测试进行可重复的检查。

## 示例 

- [Java 计算器](../samples/java/calculator/README.md)
- [.NET 计算器](../samples/csharp/README.md)
- [JavaScript 计算器](../samples/javascript/README.md)
- [TypeScript 计算器](../samples/typescript/README.md)
- [Python 计算器](../samples/python/README.md)

## 其他资源

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 下一步

- 下一步： [部署](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->