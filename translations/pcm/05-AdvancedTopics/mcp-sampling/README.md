# Call one model directly

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, and
`azure-identity` **1.27.1**, wey dem pin inside [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated time na 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare di [local test environment](../README.md#run-and-validate).
Model provider na di service wey dey generate model responses.
Responses API na di provider interface wey we dey use here to request generation.

## Wetin you go learn

- Choose generation parameters for extraction, explanation, and brainstorming.
- Set limit for input size, output size, latency, and cost.
- Connect directly to provider instead of deprecated MCP Sampling.
- Separate wetin you want make e dey reproducible from wetin model service no fit guarantee.
- Keep human approval and provider credentials outside untrusted model input.

## Architecture

Di [generation server](../../../../05-AdvancedTopics/samples/generation_server.py) dey expose one `generate`
tool through di official MCP SDK. E dey call one configured Microsoft Foundry
model deployment through di OpenAI-compatible Responses API. MCP dey carry
di tool request and result; e no choose or run di model.

| Task | Reasoning effort | Maximum output tokens |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Na application presets, no be MCP fields or parameters wey every model support.
Dis sample dey use GPT-5 reasoning effort through di Responses API;
choose deployment wey support both. Higher effort fit increase latency and
token use for reasoning. Di `max_output_tokens` limit include reasoning and
visible output, so response fit no complete if di budget too small.
If parameter no dey supported, make di failure show clearly; no quietly retry with another
model or remove controls.

Reasoning effort dey control how much di model dey reason; e no be control for randomness
and e **no guarantee say output go dey deterministic**. Provider version
changes, infrastructure, and operations wey no dey deterministic fit change responses.
Pin one deployment version if e dey supported, record evaluation inputs and provider
identifiers, and compare quality metrics instead of promising say every byte go
come out exactly di same.

## Run am with your deployment

Calling di configured model fit cost money; use deployment wey you get permission to use
and budget.

From `05-AdvancedTopics`, install di requirements wey dem pin, sign in with
`az login`, and set di endpoint and **di real name of your deployment**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Di endpoint must use HTTPS and end with `/openai/v1/`. `DefaultAzureCredential`
dey get token for di Foundry service; no API key or user access token dey
inside any tool argument. Give only di model-invocation role wey e need.
Run dis stdio process from MCP host, or configure di host to launch am.
No send free-form prompts wey get credentials or personal data.

Di server dey validate input length and task enum, forward one clear
deployment and limited preset, and reject provider
responses wey no complete or empty. Provider failures go turn to MCP tool failures instead of fake
answer. Check di error and retry policy before you add automatic retries to
one operation wey cost money.

## Test without cloud access

```powershell
python -m pytest tests\test_providers.py -q
```

Di tests dey put mock provider and check di real SDK request parameters,
how e handle incomplete responses, and how e pass errors through. Dem no test live
Foundry generation, wey need configured deployment and credentials.
Mocked tests no prove say region dey available, model dey supported, or live
authorization dey work.

## Human control

Generation settings no mean say person don agree, and model call no free. Keep three
things separate:

| Concern | Where dem teach am |
| --- | --- |
| **Cost**: set limits for tokens, latency, concurrency, and provider spending | [Scaling: provider cost limits](../mcp-scaling/README.md) and di presets wey dey above |
| **Consent**: approve am before tool send messages, spend money, or change data | [Security practice: check one tool request](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Missing input**: di server need one value from user wey no sensitive | [3.18 multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md) |

Use 3.18 only to collect input wey dey missing. Di server go return
`resultType: "input_required"` with one elicitation request, and di client go
try di original call again with di user's answer. Dat answer na input, e no be
approval to spend money, and e no be MCP Sampling: dis lesson dey call di model
provider itself.
Use stderr or OpenTelemetry for operational logs; if you dey maintain protocol
logging, follow di caller's per-request
`io.modelcontextprotocol/logLevel` and no emit protocol log if e no dey there.

## Practice

Add one tested preset for summarization with smaller output budget. Evaluate
am with di same inputs as `explain`, measure latency and answer quality, and
record di deployment version. Explain why changing reasoning effort no guarantee
correctness or deterministic results.

## Note about old feature

MCP Sampling don deprecated for `2026-07-28`; new implementations suppose call
provider APIs directly. While maintaining compatibility, sampling requests
suppose use MRTR instead of unsolicited `sampling/createMessage` calls. No add one
sampling capability to di example.

## Check and recap

If you set reasoning effort to `none` e go guarantee di same answer every time?
No. Di deployment and provider fit still produce different results. MCP dey carry di
tool request; di configured provider dey generate di response and must enforce
im own access and cost controls.

## References

- [Deprecated features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI-compatible endpoint](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Wetin next

**Previous:** [routing](../mcp-routing/README.md) ·
**Next:** [scaling](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->