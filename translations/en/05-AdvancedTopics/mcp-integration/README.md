# Integrate MCP with enterprise AI services

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, and
`azure-ai-ml` **1.35.2**, pinned in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
before returning to this lesson. For the local test environment, follow the
[module setup](../README.md#run-and-validate).
Role-based access control (RBAC) grants permissions through assigned roles.
Microsoft Foundry provides services for building AI applications. Azure
Machine Learning (Azure ML) provides services for managing ML jobs and models.

## Learning objectives

- Invoke a configured Azure OpenAI/Foundry model from an MCP tool.
- Connect a Microsoft Foundry agent to tools through the official MCP client.
- Submit an operator-configured Azure ML pipeline and expose model metadata.
- Keep cloud credentials and resource selection outside model-controlled input.

## Choose an example

These source files use current SDKs. Their tests use mocked providers and
official MCP clients:

| Integration | Source | Boundary |
| --- | --- | --- |
| Direct model generation | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP tool invokes a configured Responses API deployment |
| Foundry agent orchestration | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Host maps approved function calls to modern MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Local server exposes a reviewed job and exact registered model version |

MCP transports requests, schemas, and results. Model inference, agent
conversation state, and ML compute remain services outside the protocol.
Neither discovery nor a tool annotation grants permission to use them.

## Direct model and agent setup

Follow [direct-provider generation](../mcp-sampling/README.md) for the
OpenAI-compatible endpoint and [Foundry integration](../mcp-foundry-agent-integration/README.md)
for the project endpoint. Use the actual deployment name from your resource,
not a model name copied from a tutorial. Endpoint types aren't interchangeable.

`DefaultAzureCredential` uses your authorized development identity or a
deployment's managed identity. Grant only the roles each service requires.
The model service's bearer token isn't an MCP access token; don't pass it
through to another resource.

## Azure ML configuration

The ML example accepts no arbitrary subscription, model, filesystem path,
or executable job in its tool arguments. The operator sets:

| Variable | Value |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscription containing the workspace |
| `AZURE_RESOURCE_GROUP` | Workspace resource group |
| `AZURE_ML_WORKSPACE` | Existing workspace |
| `AZURE_ML_JOB_FILE` | Absolute path to reviewed job/pipeline YAML |
| `AZURE_ML_MODEL_NAME` | Existing registered model name |
| `AZURE_ML_MODEL_VERSION` | Exact registered model version |

From `05-AdvancedTopics`, with the pinned requirements installed and an
authorized identity:

```powershell
python samples\ml_server.py
```

Configure your MCP host to launch that stdio command. `model_metadata` reads
the configured model's identity and version. `submit_pipeline` calls
`MLClient.jobs.create_or_update` with the job loaded by `load_job`; the tool
returns the submission's name, ID, and status rather than claiming completion.
The reviewed YAML must refer to authorized compute, environments, and inputs.

**Pipeline submission is a side effect and can incur charges.** Require host
approval and Azure RBAC before execution. The destructive/non-idempotent
annotations are hints, not an enforcement mechanism. Don't expose this local
process as an unauthenticated remote service or automatically retry an
uncertain submission. Deploying a new online model endpoint is deliberately
an operator task, not a side effect hidden inside model discovery.

## Validation and exercise

```powershell
python -m pytest tests\test_providers.py -q
```

Tests use current SDK model types and mocks for paid/cloud operations.
They don't exercise live Foundry generation, agent creation, Azure ML
submission, model access, or deployment. Test those with credentials and
provisioned resources; mock behavior isn't proof of live permissions or model
availability.

Choose one integration and draw its identity, consent, data-retention, and
cost boundaries. Test a provider failure and denied operation before running
the live exercise. Preserve returned job IDs so an operator can inspect or
cancel work without submitting it again.

## Check and recap

If `submit_pipeline` returns a job ID, has training completed? No. The ID
confirms submission, not completion; inspect the job status separately. The
host must approve the side effect, and cloud credentials remain separate from
MCP authorization.

## References

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK support](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## What's next

**Previous:** [Module 09 case study](../../09-CaseStudy/README.md) ·
**Next:** [multimodal content](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->