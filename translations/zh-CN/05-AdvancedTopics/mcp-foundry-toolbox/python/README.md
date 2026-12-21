# Python 示例：使用 Foundry Toolbox 的托管代理

**可选 – 需要云服务.** 此示例属于
[课程 5.18](../README.md)，该课程不在免费的初学者学习路线中。

> [!WARNING]
> **需要 Azure (付费资源).** 你需要一个 Azure 订阅、一个
> 带有工具箱的 Microsoft Foundry 项目，以及一个已部署的模型。这些
> 资源在使用期间可能会产生费用。完成后请按照
> [清理](#clean-up) 中的说明操作。

<!-- Separate callouts. -->

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**托管端点注意事项:** 该目标适用于本课程的本地代码
和工具，而不适用于托管的 Foundry Toolbox 端点。本示例不
保证该端点使用的是哪个 MCP 修订版。依赖任何
[课程 5.18](../README.md) 中的说明之前，请先阅读注意事项；并在 `2026-07-28` 任何行为之前，并在
中跟踪进度。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 内容概览

| 文件 | 用途 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | 托管代理运行于 `http://localhost:8088`。它从以下工具箱获取工具： `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | 向代理发送问题，并在运行任何需要审批的工具之前征求你的同意。 |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 审批检查：仅使用标准库，因此易于测试。 |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 对审批检查进行离线测试。无需 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 设置模板。将它复制为 `.env`；切勿提交 `.env`. |

## 先决条件

- Python 3.13 或更高版本。
- Azure 订阅、Foundry 项目、已部署的聊天模型，以及一个
  工具箱。对于审批演示，请将一个工具箱工具标记为
  `require_approval=always`。请参阅
  [获取工具箱端点](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已登录的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  已通过 `az login`登录，且有权访问该项目。

## 设置

在此文件夹中运行以下命令： `python` 文件夹：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

编辑 `.env` 并设置：

- `FOUNDRY_PROJECT_ENDPOINT`：你的项目端点，
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`：你的模型部署名称。
- `TOOLBOX_NAME`：你的工具箱名称。代理会使用工具箱的默认
  版本。
- 可选 `TOOLBOX_ENDPOINT`：将其设为带版本号的端点
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 以固定某个
  版本。它优先于 `TOOLBOX_NAME`.

## 运行离线测试

这些测试无需连接 Azure，即可检查审批规则：

```bash
python -m pytest -q
```

## 运行代理和调用方

1. 在一个终端中启动托管代理：

   ```bash
   python main.py
   ```

2. 在第二个终端中 (确保已激活相同的虚拟环境)，提出一个
   需要使用审批工具的问题：

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 当代理想要使用需要审批的工具时，调用方会显示工具
   名称和参数，并询问 `Approve this MCP tool call? (y/N):`。输入 `n`
   (（或按 Enter）) 并确认该工具不会运行。再次运行调用方
   并输入 `y` 以允许其运行。

如果将输入通过管道传给调用方，或在没有终端的情况下运行它，它会拒绝所有
审批请求，而不会询问。调用方绝不会发送 `"store": false`,
，因为主机需要保存状态，才能将你的回答与其请求匹配起来。请参阅
[审批由你的代码负责](../README.md#approval-is-your-codes-job).

## 清理

1. 使用 Ctrl+C 停止代理，删除 `.env`，并
   停用并删除 `.venv` （如果不再需要）。
2. 删除工具箱以及你创建的其他资源。完成后请按照
   [清理中的说明操作](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->