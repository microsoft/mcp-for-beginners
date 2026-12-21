# 使用 MCP Inspector 进行调试

本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计时间:** 30–45 分钟，不包括设置时间。
**先决条件:** [你的第一个服务器](../01-first-server/README.md) 和
[Streamable HTTP](../06-http-streaming/README.md).

**学习路径:** [上一步：Streamable HTTP](../06-http-streaming/README.md) |
[下一步：MCP 安全](../../02-Security/README.md).

> [!NOTE]
> 本指南中的网络示例使用 **Streamable HTTP** 传输方式
> (`--transport http`) 以及服务器的 `/mcp` 端点。较旧的 HTTP+SSE
> 传输方式 (`/sse` 端点) 已在 MCP 规范中弃用 `2025-03-26`；仅将
> `--transport sse` 用于测试尚未迁移的旧版服务器。

该 **MCP Inspector** 是一款不可或缺的调试工具，可让你以交互方式测试和排查 MCP 服务器问题，而无需完整的 AI 宿主应用程序。可以把它看作“MCP 版 Postman”——它提供可视化界面来发送请求、查看响应并了解服务器的行为。

## 你将学到什么

将 Inspector 连接到服务器，检查其工具和响应，并使用错误
详情排查请求问题。

## 为什么使用 MCP Inspector？

构建 MCP 服务器时，你经常会遇到以下问题：

- **"我的服务器到底在运行吗?"** - Inspector 会显示连接状态
- **"我的工具是否已正确注册?"** - Inspector 会列出所有可用工具
- **"响应格式是什么?"** - Inspector 会显示完整的 JSON 响应
- **"这个工具为什么无法正常工作?"** - Inspector 会显示详细的错误消息

## 先决条件

- Node.js 26.14.0 LTS (用于命令行检查)
- npm (随 Node.js 一起提供)
- 要测试的 MCP 服务器 (参见 [模块 3.1 - 第一个服务器](../01-first-server/README.md))

## 安装

Inspector 2.17.0 受到一项 [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
的影响。请改用已修复问题的 2.18.0 版本。

这些命令要求你的 npm 注册表中提供 Inspector 2.18.0。
如果注册表中找不到该版本，请使用
[从源代码构建的说明](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
来采用仅限 CLI 的替代方案，而不要换用较旧版本。

### 选项 1：使用 npx 运行 (推荐用于快速测试)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 选项 2：全局安装

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 选项 3：添加到项目

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

添加到 `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## 连接到你的服务器

在界面中选择协议时代 **modern** 。CLI 命令必须包含
`--protocol-era modern`；临时目标的默认值可能是 legacy。
上面的源代码构建替代方案适用于 CLI，不适用于 Web UI。

如需完整的本地示例，请按照
[TypeScript 第一个服务器指南](../01-first-server/solution/typescript/README.md):
安装并构建它，然后使用其 Inspector CLI 命令列出 `add`
工具。以下命令使用服务器路径占位符；请替换为
你自己的服务器路径。

### stdio 服务器 (本地进程)

对于通过标准输入/输出进行通信的服务器：

Inspector 使用精简环境启动服务器，因此不会自动传递 Shell 变量。请仅将
用于 `-e` 非敏感值。
对于需要凭据的服务器，请使用适合你环境的安全凭据机制，
不要将机密信息放在参数中。

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

命令参数可能会出现在进程列表和 Shell 历史记录中。不要
在命令行中放入真实凭据。

### Streamable HTTP 服务器 (网络)

对于作为 HTTP 服务运行的服务器：

1. 先启动服务器：
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. 启动 Inspector 并连接：
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector 界面概览

以下概念图展示了一个 Inspector 会话；它并非
当前 UI 的精确截图：

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 测试工具

### 列出可用工具

输入架构描述工具接受的参数。

1. 点击 <strong>工具</strong> 选项卡
2. Inspector 会自动调用 `tools/list`
3. 你将看到所有已注册的工具及其：
   - 工具名称
   - 描述
   - 输入架构 (参数)

### 调用工具

1. 从列表中选择一个工具
2. 在表单中填写必需参数
3. 点击 <strong>运行工具</strong>
4. 在结果面板中查看响应

**示例：测试计算器工具**

这是一个示意性结果；具体文本取决于服务器。

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### 调试工具错误

工具发生故障时，Inspector 会显示：

以下是一个示意性的协议错误。有些工具故障则会
返回包含 `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

的工具结果。常见错误代码：
| 代码 | 含义 |
|------|---------|
| -32700 | 解析错误 (无效 JSON) |
| -32600 | 无效请求 |
| -32601 | 找不到方法 |
| -32602 | 参数无效 |
| -32603 | 内部错误 |

---

## 测试资源

### 列出资源

URI 用于标识资源；MIME 类型用于描述其内容类型，资源会
返回相应内容，例如 `application/json`.

1. 点击 <strong>资源</strong> 选项卡
2. Inspector 会调用 `resources/list`
3. 你将看到：
   - 资源 URI
   - 名称和描述
   - MIME 类型

### 读取资源

1. 选择一个资源
2. 点击 <strong>读取资源</strong>
3. 查看返回的内容

**示意性输出:** 你的服务器资源及其内容会有所不同。

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## 测试提示

### 列出提示

1. 点击 <strong>提示</strong> 选项卡
2. Inspector 会调用 `prompts/list`
3. 查看可用的提示模板

### 获取提示

1. 选择一个提示
2. 填写所有必需的参数
3. 点击 <strong>获取提示</strong>
4. 查看呈现后的提示消息

---

## 消息日志分析

消息日志显示 MCP 协议消息。 `2026-07-28` 没有
`initialize` 握手，而且不要求先发送请求。每个服务器都必须
实现 `server/discover`；客户端可以调用它，也可以先发送普通
请求，因为每个请求都携带自己的版本和能力信息
。 `_meta`.

以下两段通信记录是 <strong>两种有效顺序的示例</strong>, ，而非
Inspector 或任何其他客户端遵循的规则。它们经过了删节：为便于阅读，省略了
必需的请求元数据和内容。请使用完整的
[手动 HTTP 示例](../08-testing/README.md#manual-testing) 来发送原始请求。

**示例 A：客户端先进行发现.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**示例 B：客户端跳过发现.** `tools/list` 是第一个现代
请求，并且成功：

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

共享 `first-request-without-discovery` 步骤中的
[3.17 线路通信记录](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 会检查
示例 B 是否能与真实服务器正常工作。使用以下命令运行：
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### 需要关注的内容

- **请求/响应对**: 每个 `→` 都应有匹配项 `←`
- <strong>错误消息</strong>: 查找 `"error"` 响应中的内容
- <strong>耗时</strong>: 较大的间隔可能表示存在性能问题
- <strong>协议版本</strong>: 每个请求的 `_meta` 都会声明一个来自服务器 `supportedVersions`的版本；不受支持的版本会返回错误 `-32022`

---

## VS Code 集成

你可以直接在 VS Code 中运行 Inspector：

### 使用 launch.json

打开构建好的 [TypeScript 第一个服务器示例](../01-first-server/solution/typescript/README.md)
作为 VS Code 工作区。以下配置使用其
`build/index.js`；请先构建该示例。

首先，生成一个全新的随机 `MCP_INSPECTOR_API_TOKEN` ，并将其放入环境变量
中，再从该环境启动 VS Code。例如，在可使用 Node.js 的 Shell 中：

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

从该环境启动 VS Code，使其任务和启动配置
继承同一个值。不要共享此令牌。

添加到 `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### 使用任务

添加到 `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

任务和浏览器使用同一个由环境提供的令牌。该任务会关闭
Inspector 自带的浏览器窗口；其 `endsPattern` 会等待 Web
服务的就绪消息。请对令牌和本地 URL 保密。

---

## 常见调试场景

### 场景 1：服务器无法连接

**症状:** Inspector 显示“已断开连接”或一直停留在“正在连接……”

**检查清单:**
1. ✅ 服务器命令是否正确？
2. ✅ 是否已安装所有依赖项？
3. ✅ 服务器路径是绝对路径，或相对于当前目录的路径吗？
4. ✅ 是否设置了所需的环境变量？

**调试步骤:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### 场景 2：工具未显示

**症状:** “工具”选项卡显示空列表

**可能的原因:**
1. 服务器初始化期间未注册工具
2. 服务器启动后崩溃
3. `tools/list` 处理程序返回了空数组

**调试步骤:**
1. 检查消息日志中的 `tools/list` 响应
2. 在工具注册代码中添加日志记录
3. 确认 `@mcp.tool()` 装饰器存在 (Python)

### 场景 3：工具返回错误

**症状:** 工具调用返回错误响应

**调试方法:**
1. 仔细阅读错误消息
2. 检查参数类型是否与架构匹配
3. 添加 try/catch 并提供详细的错误消息
4. 检查服务器日志中的堆栈跟踪

**改进错误处理的示例:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### 场景 4：资源内容为空

**症状:** 资源调用有返回，但内容为空或为 null

**检查清单:**
1. ✅ 文件路径或 URI 是否正确
2. ✅ 服务器是否有权限读取该资源
3. ✅ 是否正确返回了资源内容

---

## Inspector 高级功能

### 自定义标头 (HTTP 和 SSE)

这些命令使用占位令牌。避免在命令行中传递真实凭据，
否则其他进程或 Shell 历史记录可能会泄露这些凭据。

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector 错误的堆栈跟踪

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (或 `DEBUG`) 会在 Inspector 发生故障时打印完整的堆栈跟踪。要了解服务器的运行情况，请查看其 stderr 输出；Inspector 会在 Web UI 中显示该输出，以及历史记录面板中的消息。

### 录制会话

Inspector 可以导出消息日志以供后续分析：
1. 点击 <strong>导出日志</strong> （位于消息面板中）
2. 保存 JSON 文件
3. 分享之前，请从日志中删除凭据、令牌、个人数据及其他
   敏感信息。

---

## 最佳实践

1. <strong>尽早并经常测试</strong> - 在开发过程中使用 Inspector，而不只是在出问题时使用
2. <strong>从简单开始</strong> - 在进行复杂的工具调用之前，先测试基本连接
3. <strong>检查架构</strong> - 许多错误都源于参数类型不匹配
4. <strong>阅读错误消息</strong> - MCP 错误通常会提供清楚的说明
5. **保持 Inspector 开启** - 它有助于你在开发过程中及时发现问题

---

## 总结

Inspector 可帮助你发现并调用服务器功能，以及检查
响应。在本课程的示例中，请使用现代协议模式。

## 检查你是否理解

1. 列出工具时，Inspector 会显示什么？
2. 本地工具调用成功，是否能证明远程部署是安全的？

工具列表描述了服务器提供的可用工具。调用成功有助于
检查其行为，但无法证明远程部署是安全的。

## 接下来

继续学习 [MCP 安全](../../02-Security/README.md)。然后学习
[简单身份验证](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)和
[Microsoft Entra 安全](../../05-AdvancedTopics/mcp-security-entra/README.md).
之后，返回到 [测试](../08-testing/README.md) 和
[部署](../09-deployment/README.md).

---

## 其他资源

- [MCP Inspector GitHub 存储库](https://github.com/modelcontextprotocol/inspector)
- [MCP 规范 - 协议消息](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 规范](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->