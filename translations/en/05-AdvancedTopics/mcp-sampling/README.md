# Call a model directly

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**, and
`azure-identity` **1.27.0**, pinned in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
A model provider supplies the service that generates model responses.
The Responses API is the provider interface used here to request generation.

## Learning objectives

- Select generation parameters for extraction, explanation, and brainstorming.
- Bound input size, output size, latency, and cost.
- Integrate directly with a provider instead of deprecated MCP Sampling.
- Separate reproducibility goals from guarantees a model service doesn't make.
- Keep human approval and provider credentials outside untrusted model input.

## Architecture

The [generation server](../../../../05-AdvancedTopics/samples/generation_server.py) exposes a `generate`
tool through the official MCP SDK. It calls a configured Microsoft Foundry
model deployment through the OpenAI-compatible Responses API. MCP transports
the tool request and result; it doesn't choose or run the model.

| Task | Temperature | Maximum output tokens |
| --- | --- | --- |
| `extract` | 0.0 | 256 |
| `explain` | 0.3 | 512 |
| `brainstorm` | 0.8 | 768 |

These are application presets, not MCP fields or universally supported model
parameters. Select a deployment that supports `temperature` and the Responses
API. Unsupported parameters must fail visibly; don't silently retry against
another model or remove controls. For reasoning models with different
controls, implement a separately tested provider policy.

Temperature zero reduces variation but **doesn't guarantee deterministic
output**. Provider version changes, infrastructure, and nondeterministic
operations can change responses. Pin a deployment version when supported,
record evaluation inputs and provider identifiers, and compare quality
metrics rather than promising byte-for-byte reproduction.

## Run with your deployment

Invoking the configured model can incur charges; use an authorized deployment
and budget.

From `05-AdvancedTopics`, install the pinned requirements, sign in with
`az login`, and set the endpoint and **your actual deployment name**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

The endpoint must be HTTPS and end in `/openai/v1/`. `DefaultAzureCredential`
obtains a token for the Foundry service; no API key or user access token is
placed in a tool argument. Grant only the required model-invocation role.
Run this stdio process from an MCP host, or configure the host to launch it.
Don't send free-form prompts containing credentials or personal data.

The server validates input length and the task enum, forwards an explicit
deployment and bounded preset, and rejects incomplete or empty provider
responses. Provider failures become MCP tool failures rather than a fabricated
answer. Review the error and retry policy before adding automatic retries to
a paid operation.

## Test without cloud access

```powershell
python -m pytest tests\test_providers.py -q
```

The tests inject a mock provider and assert the actual SDK request parameters,
incomplete-response handling, and error propagation. They don't exercise live
Foundry generation, which requires a configured deployment and credentials.
Mocked tests don't establish regional availability, model support, or live
authorization.

## Human control

Generation settings aren't consent, and a model call isn't free. Keep three
concerns apart:

| Concern | Where it's taught |
| --- | --- |
| **Cost**: bound tokens, latency, concurrency, and provider spend | [Scaling: provider cost limits](../mcp-scaling/README.md) and the presets above |
| **Consent**: approve before a tool sends messages, spends money, or modifies data | [Security practice: assess a tool request](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Missing input**: the server needs a non-sensitive value from the user | [3.18 multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md) |

Use 3.18 only to gather missing input. The server returns
`resultType: "input_required"` with an elicitation request, and the client
retries the original call with the user's answer. That answer is input, not an
approval to spend money, and it isn't MCP Sampling: this lesson calls the model
provider itself.
Use stderr or OpenTelemetry for operational logs; if maintaining protocol
logging, honor the caller's per-request
`io.modelcontextprotocol/logLevel` and emit no protocol log without it.

## Exercise

Add a tested preset for summarization with a smaller output budget. Evaluate
it on the same inputs as `explain`, measure latency and answer quality, and
record the deployment version. Explain why a lower temperature isn't a
correctness or determinism guarantee.

## Legacy note

MCP Sampling is deprecated in `2026-07-28`; new implementations should call
provider APIs directly. During compatibility maintenance, sampling requests
use MRTR rather than unsolicited `sampling/createMessage` calls. Don't add a
sampling capability to the example.

## Check and recap

Does setting temperature to zero guarantee the same answer every time? No.
The deployment and provider can still produce variation. MCP carries the
tool request; the configured provider performs generation and must enforce
its own access and cost controls.

## References

- [Deprecated features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI-compatible endpoint](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## What's next

**Previous:** [routing](../mcp-routing/README.md) ·
**Next:** [scaling](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->