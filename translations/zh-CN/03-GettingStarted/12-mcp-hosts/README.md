# 设置常用的 MCP 主机客户端

本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级；可选。 **预计用时:** 45–90 分钟，不包括
设置时间。 **前置条件:** [你的第一个服务器](../01-first-server/README.md).

**可选路径:** 从 [你的第一个服务器](../01-first-server/README.md);
然后返回 [学习路径](../README.md#your-learning-path).

> [!NOTE]
> 本指南中的 HTTP 示例使用 **Streamable HTTP** 传输方式，服务地址为
> 服务器的 `/mcp` 端点 (例如 `http://localhost:8080/mcp`)。
> 较旧的 HTTP+SSE 传输方式 (`/sse` 端点) 已在 MCP 规范中弃用
> `2025-03-26`；仅将其用于尚未迁移的旧版服务器。
> 这些 `localhost` 示例仅用于本地环境。远程服务器需要 HTTPS 和
> 适当的身份验证与授权。

本指南介绍如何配置和使用常见 AI 主机
应用程序中的 MCP 服务器。每个主机都有自己的配置方式。请查阅其
文档，了解它是否支持服务器的协议版本和功能。

## 你将学到什么

识别主机及其 MCP 客户端，选择本地或 HTTP 连接，并
在连接前检查服务器所需的权限。

## 什么是 MCP 主机？

一个 **MCP 主机** 是一个 AI 应用程序，它会为所连接的每个服务器创建一个 MCP 客户端
。主机是你使用的界面；客户端
与服务器交换消息，而服务器提供工具和数据。

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## 前置条件

- 要连接的 MCP 服务器 (参见 [模块 3.1 - 第一个服务器](../01-first-server/README.md))
- 已安装在系统上的主机应用程序
- 对 JSON 配置文件有基本了解

---

## 1. Claude Desktop

**Claude Desktop** 是 Anthropic 的官方桌面应用程序，原生支持 MCP。

### 安装 Claude Desktop

1. 从以下位置下载 Claude Desktop： [claude.ai/下载](https://claude.ai/download)
2. 安装并使用你的 Anthropic 账户登录

### 配置 Claude Desktop

Claude Desktop 使用 JSON 配置文件来定义 MCP 服务器。
以下路径和示例服务器名称均为占位符；请将其替换为
你已安装服务器对应的命令。运行前请检查每条命令。

**配置文件位置:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**配置示例:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### 配置选项

| 字段 | 说明 | 示例 |
|-------|-------------|---------|
| `command` | 要运行的可执行文件 | `"python"`, `"node"`, `"npx"` |
| `args` | 命令行参数 | `["-m", "my_server"]` |
| `env` | 环境变量 | `{"API_KEY": "xxx"}` |
| `cwd` | 工作目录 | `"/path/to/server"` |

> **远程服务器:** `claude_desktop_config.json` 会启动本地 (stdio)
> 服务器。若要将 Claude Desktop 连接到远程 Streamable HTTP 服务器，请打开
> **设置 → 连接器 → 添加自定义连接器** 并输入服务器的
> `https://.../mcp` URL。参见 [连接到远程 MCP 服务器](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### 测试设置

1. 保存配置文件
2. 完全重启 Claude Desktop (退出并重新打开)
3. 打开新对话
4. 查找表示服务器已连接的 🔌 图标
5. 尝试让 Claude 使用其中一个工具

### Claude Desktop 故障排除

**服务器未显示:**
- 使用 JSON 验证器检查配置文件语法
- 确保命令路径正确
- 查看 Claude Desktop 日志：帮助 → 显示日志

**服务器启动时崩溃:**
- 先在终端中手动测试服务器
- 检查环境变量是否正确设置
- 确保已安装所有依赖项

---

## 2. 使用 GitHub Copilot 的 VS Code

VS Code 通过 GitHub Copilot Chat 扩展支持 MCP。

### VS Code 前置条件

1. 已安装 VS Code 1.99+
2. 已安装 GitHub Copilot 扩展
3. 已安装 GitHub Copilot Chat 扩展

### 配置 VS Code

对于新的 Copilot 会话，请按照 [VS Code 课程](../04-vscode/README.md)
操作，并使用 Copilot 原生配置。以下示例使用较旧的
由编辑器管理的格式（适用于已弃用的 Local harness）；符合条件的现有
条目可以转发给 Copilot。参见 [配置参考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
了解不同的格式和限制。

<strong>旧版工作区配置</strong> (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

对于使用 Streamable HTTP 传输方式的服务器，请使用 `"type": "http"` ；而 `"type": "sse"` 仅用于仍在使用旧版 HTTP+SSE 传输方式的服务器。

**旧版用户配置:** 由编辑器管理的用户条目使用相同的
`servers` 格式，例如：

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

参见 [在 VS Code 中使用 MCP 服务器](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) 了解所有选项。

### 在 VS Code 中使用 MCP

1. 打开聊天会话并选择 **Copilot** 作为会话目标。
2. 在聊天输入框中选择 <strong>配置工具</strong> 以查看 MCP 工具并启用或禁用它们
3. 使用自然语言调用工具：“用计算器计算 25 * 乘以 48”

### VS Code 故障排除

**MCP 服务器未加载:**
- 检查“输出”面板 →“MCP”中的错误日志
- 重新加载窗口：Ctrl+Shift+P →“Developer: Reload Window”
- 先确认服务器可独立运行

---

## 3. Cursor

**Cursor** 是一款以 AI 为先的代码编辑器，内置 MCP 支持。

### 安装 Cursor

1. 从以下位置下载 Cursor： [cursor.com](https://cursor.com)
2. 安装并登录

### 配置 Cursor

Cursor 使用与 Claude Desktop 类似的配置格式。

**配置文件位置:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**配置示例:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

该 `github` 条目使用 GitHub 官方远程 MCP 服务器 ([github/github-mcp-server](https://github.com/github/github-mcp-server))；较旧的 `@modelcontextprotocol/server-github` npm 包已归档且不再维护。 `${env:GITHUB_PAT}` 会从环境中读取 GitHub 个人访问令牌，因此令牌不会存储在文件中。

### 在 Cursor 中使用 MCP

1. 打开 Cursor 的 AI 聊天 (Ctrl+L / Cmd+L)
2. MCP 工具会自动显示在建议中
3. 让 AI 使用已连接的服务器执行任务

---

## 4. Cline

**Cline** 是一款开源编码代理，可作为 VS Code 扩展、JetBrains 插件和命令行工具运行。它们都支持相同的 MCP 功能。以下部分使用 CLI。

### 安装 Cline

```bash
npm install -g cline
```

### 配置 Cline

请先登录或配置模型提供商：

```bash
cline auth
```

使用交互式向导添加 MCP 服务器。对于 stdio 服务器，后面所有内容 `--` 都是命令及其参数；远程服务器则需要指定传输方式和 URL：

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

向导需要交互式终端 (TTY).

### 使用 Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

请参阅 `cline --help` 以及 [cline.bot](https://cline.bot) 了解所有选项。

---

## 5. Windsurf

**Windsurf** 是另一款支持 MCP 的 AI 驱动代码编辑器。

### 配置 Windsurf

Windsurf 现已成为 Devin Desktop 的一部分，其 MCP 设置也有所变化。MCP 服务器配置在一个 `mcp_config.json` 文件中，可以是项目级配置 (并提交到代码库) ，也可以是用户级配置。文件位置和格式详见 [MCP 文档](https://docs.windsurf.com/windsurf/cascade/mcp)。它支持 stdio、Streamable HTTP 和 SSE 传输方式。

---

## 传输类型比较

请查阅主机的最新文档，了解支持的传输方式和协议
版本。MCP 定义了两种标准传输方式：

- **stdio** (标准输入/输出) 将主机连接到由主机启动的本地进程。
- **Streamable HTTP** 可连接到本地或远程服务器 (端点通常
  `/mcp`).

旧版 HTTP+SSE (`/sse`) 已弃用。一些主机仍接受它以兼容旧版
服务器，但新服务器应使用 Streamable HTTP。

---

## 常见故障排除

### 服务器无法启动

1. **先手动测试服务器:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **检查命令路径:**
   - 尽可能使用绝对路径
   - 确保可执行文件位于 PATH 中

3. **检查依赖项:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### 服务器已连接，但工具无法使用

1. <strong>检查服务器日志</strong> - 大多数主机都有日志选项
2. <strong>验证工具注册情况</strong> - 使用 MCP Inspector 进行测试
3. <strong>检查权限</strong> - 有些工具需要文件/和网络访问权限

### 未传递环境变量

- 有些主机会清理环境变量
- 请明确使用 `env` 配置字段
- 避免在配置文件中存储敏感数据 (使用密钥管理)

---

## 安全最佳实践

1. **切勿将 API 密钥提交** 到配置文件中
2. <strong>对敏感数据使用</strong> 环境变量
3. <strong>将服务器权限限制</strong> 在必需范围内
4. <strong>授予系统访问权限前</strong> 请检查服务器代码
5. <strong>使用允许列表</strong> 控制文件系统和网络访问

## 检查你的理解情况

为什么在将服务器添加到主机之前要先检查它？服务器的工具可能会使用
在你的计算机上获准的权限访问文件或网络。

## 总结

MCP 主机通过客户端连接到每个服务器。选择双方都支持的传输方式，
并在连接前检查服务器权限。

---

## 接下来

返回 [学习路径](../README.md#your-learning-path)。相关
资料请参阅 [MCP Inspector](../13-mcp-inspector/README.md),
[你的第一个服务器](../01-first-server/README.md)，或
[高级主题](../../05-AdvancedTopics/README.md).

---

## 其他资源

- [Claude Desktop MCP 文档](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [在 VS Code 中使用 MCP 服务器](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP 规范 - 传输方式](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP 文档](https://cursor.com/docs/context/mcp)
- [官方 MCP 服务器注册表](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->