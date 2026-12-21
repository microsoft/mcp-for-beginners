# Integrate MCP wit enterprise AI services

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, and
`azure-ai-ml` **1.35.2**, wey dey pin for [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
before you come back to dis lesson. For di local test environment, follow di
[module setup](../README.md#run-and-validate).
Role-based access control (RBAC) dey give permissions through roles wey dem assign.
Microsoft Foundry dey provide services to build AI applications. Azure
Machine Learning (Azure ML) dey provide services to manage ML jobs and models.

## Learning objectives

- Call one configured Azure OpenAI/Foundry model from MCP tool.
- Connect Microsoft Foundry agent to tools through di official MCP client.
- Submit Azure ML pipeline wey operator configure, and show model metadata.
- Keep cloud credentials and resource selection outside input wey model control.

## Choose one example

Dis source files dey use current SDKs. Di tests dey use mocked providers and
official MCP clients:

| Integration | Source | Boundary |
| --- | --- | --- |
| Direct model generation | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP tool dey call configured Responses API deployment |
| Foundry agent orchestration | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Host dey map approved function calls to modern MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Local server dey show job wey dem review and exact registered model version |

MCP dey carry requests, schemas, and results. Model inference, agent
conversation state, and ML compute dey remain as services outside di protocol.
Discovery or tool annotation no dey give permission to use dem.

## Direct model and agent setup

Follow [direct-provider generation](../mcp-sampling/README.md) for di
OpenAI-compatible endpoint and [Foundry integration](../mcp-foundry-agent-integration/README.md)
for di project endpoint. Use di actual deployment name from your resource,
no be model name wey you copy from tutorial. Endpoint types no be interchangeable.

`DefaultAzureCredential` dey use your authorized development identity or one
deployment managed identity. Give only di roles wey each service need.
Di bearer token for di model service no be MCP access token; no pass am
go through to another resource.

## Azure ML configuration

Di ML example no dey accept any subscription, model, filesystem path,
or executable job inside its tool arguments. Di operator dey set:

| Variable | Value |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscription wey get di workspace |
| `AZURE_RESOURCE_GROUP` | Workspace resource group |
| `AZURE_ML_WORKSPACE` | Existing workspace |
| `AZURE_ML_JOB_FILE` | Absolute path to job wey dem review/pipeline YAML |
| `AZURE_ML_MODEL_NAME` | Existing registered model name |
| `AZURE_ML_MODEL_VERSION` | Exact registered model version |

From `05-AdvancedTopics`, wit pinned requirements installed and one
authorized identity:

```powershell
python samples\ml_server.py
```

Configure your MCP host to start dat stdio command. `model_metadata` dey read
di configured model identity and version. `submit_pipeline` dey call
`MLClient.jobs.create_or_update` wit di job wey `load_job`load; di tool
dey return di submission name, ID, and status instead of claiming say e don complete.
Di YAML wey dem review must refer to authorized compute, environments, and inputs.

**Pipeline submission na side effect and fit cost money.** Require host
approval and Azure RBAC before execution. Di destructive/non-idempotent
annotations na hints, dem no dey enforce anything. No expose dis local
process as remote service wey no get authentication or automatically retry
submission wey no clear. Deploying new online model endpoint na purposely
operator task, no be side effect wey dem hide inside model discovery.

## Validation and exercise

```powershell
python -m pytest tests\test_providers.py -q
```

Tests dey use current SDK model types and mocks for paid/cloud operations.
Dem no dey test live Foundry generation, agent creation, Azure ML
submission, model access, or deployment. Test dem wit credentials and
provisioned resources; mock behavior no prove live permissions or model
availability.

Choose one integration and map its identity, consent, data-retention, and
cost boundaries. Test provider failure and denied operation before you run
di live exercise. Keep returned job IDs make operator fit inspect or
cancel work without submitting am again.

## Check and recap

If `submit_pipeline` dey return job ID, training don complete? No. Di ID
dey confirm submission, no be completion; check di job status separately. Di
host must approve di side effect, and cloud credentials must remain separate from
MCP authorization.

## References

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK support](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Wetin dey next

**Previous:** [Module 09 case study](../../09-CaseStudy/README.md) ·
**Next:** [multimodal content](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->