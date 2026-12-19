# 将 MCP 与企业 AI 服务集成

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 和
`azure-ai-ml` **1.35.2**, 固定在 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**阶段 5 · 高级 · 预计 60–120 分钟**, 不包括环境设置、下载，
以及云资源配置。请先完成 [模块 09](../../09-CaseStudy/README.md)
再返回本课程。若要设置本地测试环境，请按照
[模块设置](../README.md#run-and-validate).
基于角色的访问控制 (RBAC) 通过分配的角色授予权限。
Microsoft Foundry 提供用于构建 AI 应用程序的服务。Azure
Machine Learning (Azure ML) 提供用于管理 ML 作业和模型的服务。

## 学习目标

- 从 MCP 工具调用已配置的 Azure OpenAI/Foundry 模型。
- 通过官方 MCP 客户端将 Microsoft Foundry 代理连接到工具。
- 提交由操作员配置的 Azure ML 管道，并公开模型元数据。
- 将云凭据和资源选择排除在模型控制的输入之外。

## 选择一个示例

这些源文件使用当前 SDK。其测试使用模拟的提供程序和
官方 MCP 客户端：

| 集成 | 源文件 | 边界 |
| --- | --- | --- |
| 直接模型生成 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP 工具调用已配置的 Responses API 部署 |
| Foundry 代理编排 | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 宿主将获准的函数调用映射到现代 MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 本地服务器公开经过审核的作业和确切的已注册模型版本 |

MCP 负责传输请求、架构和结果。模型推理、代理
对话状态和 ML 计算仍是协议之外的服务。
发现功能和工具注解都不会授予使用这些服务的权限。

## 直接模型和代理设置

按照 [直接提供程序生成](../mcp-sampling/README.md) 进行设置，适用于
兼容 OpenAI 的终结点；Foundry 集成则按照 [Foundry 集成](../mcp-foundry-agent-integration/README.md)
进行设置，适用于项目终结点。请使用资源中的实际部署名称，
不要照搬教程中的模型名称。不同类型的终结点不能互换。

`DefaultAzureCredential` 使用你获授权的开发身份，或使用
部署的托管身份。仅授予每项服务所需的角色。
模型服务的承载令牌不是 MCP 访问令牌；不要将其传递
给其他资源。

## Azure ML 配置

ML 示例不会在工具参数中接受任意订阅、模型、文件系统路径
或可执行作业。由操作员设置：

| 变量 | 值 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | 包含该工作区的订阅 |
| `AZURE_RESOURCE_GROUP` | 工作区资源组 |
| `AZURE_ML_WORKSPACE` | 现有工作区 |
| `AZURE_ML_JOB_FILE` | 经过审核的作业的绝对路径/管道 YAML |
| `AZURE_ML_MODEL_NAME` | 现有的已注册模型名称 |
| `AZURE_ML_MODEL_VERSION` | 确切的已注册模型版本 |

从 `05-AdvancedTopics`启动，并安装固定版本的依赖项，且使用经过
授权的身份：

```powershell
python samples\ml_server.py
```

将 MCP 宿主配置为启动该 stdio 命令。 `model_metadata` 读取
已配置模型的标识和版本。 `submit_pipeline` 调用
`MLClient.jobs.create_or_update` 并使用从 `load_job`加载的作业；该工具
返回提交的名称、ID 和状态，而不会声称作业已完成。
经过审核的 YAML 必须引用获准使用的计算资源、环境和输入。

**提交管道会产生副作用，并可能产生费用.** 执行前应要求宿主
批准，并确保具备 Azure RBAC 权限。具有破坏性的/非幂等
注解只是提示，不是强制执行机制。不要将此本地
进程作为未经身份验证的远程服务公开，也不要自动重试
状态不确定的提交。部署新的在线模型终结点是有意保留给
操作员的任务，不应成为模型发现过程中隐藏的副作用。

## 验证和练习

```powershell
python -m pytest tests\test_providers.py -q
```

测试使用当前 SDK 模型类型，并模拟收费的/云操作。
测试不会涵盖实时 Foundry 生成、代理创建、Azure ML
提交、模型访问或部署。请使用凭据和已配置的资源进行测试；
模拟行为并不能证明实时权限有效或模型
可用。

选择一种集成，划定其身份、同意、数据保留和
成本边界。在进行实时练习之前，先测试提供程序故障和操作被拒绝的情况。
保留返回的作业 ID，以便操作员检查或
取消作业，而无需再次提交。

## 检查与回顾

如果 `submit_pipeline` 返回了作业 ID，是否表示训练已完成？不是。该 ID
只确认已提交，而非已完成；请另行检查作业状态。
宿主必须批准该副作用，云凭据也必须与
MCP 授权保持分离。

## 参考资料

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry 函数调用](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK 支持](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 下一步

**上一页:** [模块 09 案例研究](../../09-CaseStudy/README.md) ·
**下一页:** [多模态内容](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->