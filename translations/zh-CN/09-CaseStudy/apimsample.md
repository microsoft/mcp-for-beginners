# 案例研究：在 API Management 中将 REST API 公开为 MCP 服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **时长:** 20–40 分钟，不包括帐户设置和
云资源预配。请先完成 [文档中的案例](./docs-mcp/README.md)
并先查看 [安全](../02-Security/README.md) 部分。下面的免费练习
仅需使用示例场景；可选的门户演练
需要 Azure 订阅、一个 API Management 实例、一个已导入的 REST
API、VS Code 和 Copilot 访问权限。Azure 资源可能会产生费用。

API 终结点是某项操作的地址。网关位于 API 前方，并根据配置的规则处理请求。
JSON Web Token (JWT) 可以携带
用于授权的声明；速率限制会限制一定时间范围内的请求数量。

## 学习目标

- 说明 API 操作如何通过网关成为 MCP 工具。
- 选择一个只读操作，并确定其访问和速率限制需求。

Azure API Management 会在 API 前方设置网关。根据你的
配置，它可以检查凭据、限制请求速率，并将请求路由到后端
终结点。它还提供
[AI 网关功能](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## 为什么选择 MCP + Azure API Management？

MCP 工具可以使用现有的 API 操作。API Management 会通过 MCP 服务器公开选定的
操作，同时应用你配置的网关策略。

## 概述

本案例将探讨如何将选定的 API 操作公开为 MCP 工具。

可选的门户工作流遵循
[API Management 说明](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
必须单独测试你的部署是否支持目标修订版。
若要验证 Streamable HTTP 终结点对 MCP 2026-07-28 的支持，
请使用严格遵循现代规范的 SDK 客户端
来传输 `server/discover`，检查 `supportedVersions`，并测试
`tools/list` 以及一个只读 `tools/call`。
[文档客户端](./docs-mcp/solution/python/README.md) 演示了这一点
发现范围；APIM 部署还需要自行设置身份验证。

## 主要功能

- 选择要公开为工具的操作。
- 为这些操作配置策略，例如速率限制。

## 无需部署即可练习

假设有一个 API，其中包含 `GET /orders/{id}` 和 `DELETE /orders/{id}`。选择
只读 `GET` 操作作为第一个工具。记下其所需的订单 ID、
调用方所需的权限，以及订单
不存在时应如何处理。速率限制可以保护容量，但不能授权访问；除非有明确的业务需求并获得批准，否则不要
公开删除操作。

## 可选：导入 API

如果你的 API Management 实例中没有 API，请按照
[导入并发布后端 API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 可选：将 API 公开为 MCP 服务器

若要公开 API 终结点，请按以下步骤操作：

1. 转到 Azure 门户中的以下地址 <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
转到你的 API Management 实例。

1. 在左侧菜单中，选择“API” > “MCP 服务器” > +“创建 MCP 服务器”。

1. 在“API”中，选择要公开为 MCP 服务器的 REST API。

1. 选择一个或多个要公开为工具的 API 操作。你可以选择所有操作，也可以只选择特定操作。

    ![选择要公开的方法](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. 选择 **“创建”**.

1. 转到菜单选项 **“API”** 和 **“MCP 服务器”**, 你应该会看到以下内容：

    ![在主窗格中查看 MCP 服务器](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP 服务器已创建，API 操作也已公开为工具。该 MCP 服务器会列在“MCP 服务器”窗格中。“URL”列显示 MCP 服务器的终结点，可用于测试或在客户端应用程序中调用。

## 可选：配置策略

策略是应用于请求的 XML 规则。以下示例按客户端 IP 地址
限制调用次数。速率限制不能取代身份验证或授权。

以下是为 MCP 服务器设置速率限制策略的方法：

1. 在门户的“API”下，选择 **“MCP 服务器”**.

1. 选择你创建的 MCP 服务器。

1. 在左侧菜单的“MCP”下，选择 **“策略”**.

1. 在策略编辑器中，添加或编辑要应用于 MCP 服务器工具的策略。策略采用 XML 格式定义。例如，你可以添加策略来限制对 MCP 服务器工具的调用 (在此示例中，每个客户端 IP 地址每 30 秒调用 5 次)。以下 XML 会对调用实施速率限制：

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    以下是策略编辑器的图片：

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## 试试看

下面确认一下 MCP 服务器是否按预期工作。

> [!NOTE]
> Azure API Management 目前通过 Streamable
> HTTP `/mcp` 终结点公开此服务器。较旧的 HTTP+SSE `/sse` 传输方式已弃用，
> 仅应与旧版客户端搭配使用。

VS Code 与 GitHub Copilot 是宿主应用程序；它会为每个配置的服务器创建一个 MCP 客户端。
若要进行原生设置，请使用 **MCP：添加服务器** 并将
该服务器保存到 **Copilot 全局** 或在提供此选项时保存到工作区根目录。 `.mcp.json`.
这些原生目标位置使用 `mcpServers` 架构：

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

新建 Copilot 设置时，请勿使用 `.vscode/mcp.json` 。该由编辑器管理的文件
使用的是 `servers` 已弃用的 Local harness 的架构。请参阅
[VS Code 的 MCP 配置指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
了解当前目标位置和兼容性详情。

如果你的 APIM 产品需要订阅密钥，请配置
**Ocp-Apim-Subscription-Key**. 这种 APIM 专用的访问机制不是
OAuth 持有者令牌。请提供不带 `Bearer` 前缀的密钥，并且不要将
它存储在共享配置文件中。原生配置可以引用环境变量：
：

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

在 Copilot 宿主可用的环境中设置 `APIM_KEY` 。对于受 OAuth 保护的 MCP 部署，请遵循
APIM 的 MCP 安全指南
[。](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
以及 [当前 MCP 授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
订阅密钥不能替代用户授权。

链接中的 APIM 截图展示的是较早版本的编辑器管理设置，可能与当前 Copilot 界面
不一致。本课程未测试 VS Code 界面操作步骤和远程终结点。
。

### 使用 Agent 模式

通过 Copilot 原生目标位置添加服务器后，打开 Agent 模式，
检查是否列出了相应工具。当前界面可能与链接中的截图不同，
因为截图展示的是较早版本的设置流程。

应该会看到类似这样的“工具”图标，其中列出了服务器公开的工具：

![服务器中的工具](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 点击工具图标，你应该会看到类似这样的工具列表：

    ![工具](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. 在聊天中输入提示，以调用工具。例如，如果你选择了一个用于获取订单信息的工具，可以向代理询问某个订单。以下是提示示例：

    ```text
    get information from order 2
    ```

    此时会显示一个工具图标，提示你继续调用工具。选择继续运行该工具后，你应该会看到类似以下内容的输出：

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 检查和排查问题

对于只读订单工具，预期会返回调用方有权读取的订单信息，
或者在订单不存在时返回明确的错误。确切的响应
取决于后端；示例订单 ID 不保证实际存在。
如果 VS Code 中未列出服务器，请根据
[VS Code 的 MCP 配置指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
检查 URL 和配置。如果请求遭到拒绝，请检查 APIM 订阅和授权策略；
切勿将密钥粘贴到受源代码控制的文件中。如果发现失败，请确认已部署
网关支持的协议版本，而不要想当然地认为 HTTP
终结点使用的是最新版本。

## 总结

网关会将选定的 API 操作公开为工具，并应用已配置的
策略。操作选择、授权和速率限制是彼此独立的决策。
不再需要本练习创建的资源时，请根据
组织的清理和保留策略将其移除。


## 参考资料

你可以通过以下资料了解更多信息：

- [Azure API Management 和 MCP 教程](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python 示例：使用 Azure API Management 保护远程 MCP 服务器 (实验性)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP 客户端授权实验室](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [使用适用于 VS Code 的 Azure API Management 扩展导入和管理 API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [在 Azure API Center 中注册和发现远程 MCP 服务器](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI 网关](https://github.com/Azure-Samples/AI-Gateway) 优秀的存储库，展示了 Azure API Management 的众多 AI 功能
- [AI 网关研讨会](https://azure-samples.github.io/AI-Gateway/)  包含使用 Azure 门户的研讨会，是开始评估 AI 功能的好方法。

## 接下来

- 上一个可选案例： [Azure DevOps 和 YouTube](./UpdateADOItemsFromYT.md)
- 下一个可选案例： [社交媒体发布](./publora-social-publishing.md)
- 返回： [案例研究概览](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->