# .NET 示例：使用 Foundry Toolbox 的托管代理

**可选——需要云服务.** 此示例属于
[第 5.18 课](../README.md)，不属于免费的初学者课程。

> [!WARNING]
> **需要 Azure (付费资源).** 你需要 Azure 订阅、一个
> 包含工具箱的 Microsoft Foundry 项目，以及一个已部署的模型。这些
> 资源在存续期间可能会产生费用。完成后请按照
> [清理](#clean-up) 中的说明操作。

<!-- Separate callouts. -->

> 本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**托管端点注意事项:** 此目标适用于本课程的本地代码
和工具链，而不适用于托管的 Foundry Toolbox 端点。此示例不会
证明该端点使用的是哪个 MCP 修订版本。依赖任何行为之前，请阅读
[第 5.18 课](../README.md) 中的注意事项，并 `2026-07-28` 在
中跟踪进度 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 内容一览

| 项目 | 用途 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 托管代理运行于 `http://localhost:8088`。它从包含以下内容的工具箱获取工具： `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 向代理发送问题，并在运行任何需要批准的工具之前征求你的同意。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 批准检查。不依赖任何软件包，便于测试。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 对批准检查进行离线冒烟测试。无需 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 你的设置模板。将其复制到 `.env`；切勿提交 `.env`. |

`HostedAgent` 使用 `Microsoft.Agents.AI.Foundry` 和
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`，它们是
预发布软件包。

## 先决条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 订阅、Foundry 项目、已部署的聊天模型，以及一个
  工具箱。要演示批准流程，请将一个工具箱工具标记为
  `require_approval=always`。请参阅
  [获取工具箱端点](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已登录的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ，并且拥有对该项目的访问权限。 `az login`。

## 设置

在此 `dotnet` 文件夹中运行以下命令：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

编辑 `.env` 并设置：

- `FOUNDRY_PROJECT_ENDPOINT`：你的项目端点，
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：你的模型部署名称。
- `TOOLBOX_NAME`：你的工具箱名称。

如果缺少其中任何一项，代理都会报错并停止。 `AddFoundryToolboxes`
会连接到工具箱的使用者端点，因此此示例始终使用
工具箱的默认版本。若要使用新版本，请将其提升；请参阅
[固定工具箱版本](../README.md#pin-a-toolbox-version).

## 运行离线测试

```bash
dotnet run --project tests
```

运行结果会为每项检查打印 `PASS` ，如果任何
检查失败，则会以非零代码退出。

## 运行代理和调用方

1. 在一个终端中启动托管代理：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 在第二个终端中，提出一个需要使用你批准的工具的问题：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 当代理要调用需要批准的工具时，调用方会显示工具名称
   和参数，并询问你是否批准 `Approve this MCP tool call? (y/N):`。输入 `n`
   (或按 Enter) ，并确认工具不会运行。再次运行调用方
   并输入 `y` 以允许工具运行。

如果将输入重定向到调用方，它会拒绝所有批准请求
，而不会询问。调用方绝不会发送 `"store": false`，因为主机需要
保存的状态，才能将你的回答与其请求相匹配。请参阅
[批准与否由你的代码负责](../README.md#approval-is-your-codes-job).

## 清理

1. 按 Ctrl+C 停止代理，然后删除 `.env`.
2. 删除工具箱以及你创建的其他所有资源。完成后请按照
   [清理](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->