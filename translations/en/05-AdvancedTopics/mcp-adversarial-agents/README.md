# Adversarial multi-agent reasoning with MCP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, and `openai` **3.44.0**, pinned in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare the [local test environment](../README.md#run-and-validate).
Here, adversarial means the agents deliberately consider opposing arguments;
it doesn't give them permission to bypass tool safeguards.
A baseline is a comparison approach, such as answering the same questions
with one agent, against which you evaluate the debate.

## Learning objectives

- Give independent agents opposing reasoning roles over shared MCP evidence.
- Preserve provenance while keeping each agent's conversation separate.
- Add a bounded judge step that reports uncertainty.
- Distinguish debate agreement from correctness and enforce tool policy centrally.

## Explore the example

The [debate function](../../../../05-AdvancedTopics/samples/debate.py) uses the current provider SDK and an
official MCP `Client`. It retrieves the same read-only evidence through
`route_query`, then sends it to two independent Responses calls:

| Role | Instruction |
| --- | --- |
| For | Argue for the claim, citing the source and uncertainty |
| Against | Argue against the claim using the same evidence |
| Judge | Compare both arguments with the evidence; agreement isn't proof |

`asyncio.TaskGroup` bounds the two parallel argument tasks and cancels the
sibling if one fails. A third, separate provider call judges the results.
Each argument has a 400-token output cap; the judge has a 500-token cap.
There is no recursive agent spawning or unbounded debate loop.

The evidence comes from the explicit synthetic fixture in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). It isn't presented as
live weather or as a substitute after a provider failure. For a live research
exercise, replace it deliberately with the
[tested search server](../web-search-mcp/README.md), retaining URLs and dates.

## Run and test

From `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

The test calls `debate` with an actual modern MCP client and a mocked
provider. It checks the shared evidence, opposing roles, distinct calls,
judge input, output budgets, and failure handling. The
[Foundry bridge](../mcp-foundry-agent-integration/README.md) provides the
deployment and credential pattern for a live host application.

To invoke debate from that host, supply its configured provider client,
`Client(..., mode="2026-07-28")`, deployment name, and a bounded claim.
Keep provider credentials outside prompts and tool arguments.
The local tests don't exercise live model debates or establish quality
improvements and cloud billing behavior. Evaluating those requires credentials
and an evaluation dataset.

## Limits and safety

Two agents can share the same false premise. A judge can prefer fluent prose
over evidence. Evaluate the pattern against a single-agent baseline using
known-answer questions, citation checks, and human review. Measure additional
latency and cost as well as error rate.

Tool access remains a host/server policy decision. Opposing roles don't grant
permission to execute code, browse private resources, or bypass approvals.
This example deliberately exposes no arbitrary code-execution tool.
Retrieved text stays untrusted data, even when both agents quote it.

MCP has no protocol session that implicitly shares agent history. This
function sends an explicit evidence bundle to separate provider calls.
If you persist debate artifacts, bind handles to the authenticated principal,
limit retention, and reauthorize reads.

## Exercise

Create a small evaluation set containing ambiguous and false claims. Compare
single-agent, debate, and human-reviewed results. Add a failed-provider case
and confirm the application reports failure instead of manufacturing an
argument or declaring consensus.

## Check and recap

If both agents agree, is the claim proven? No. They can share a false premise
or misleading evidence. Check sources independently and compare the debate
with a baseline; the host still enforces the same tool permissions.

## What's next

**Previous:** [protocol features](../mcp-protocol-features/README.md) ·
**Next:** return to the [advanced topics index](../README.md) to choose another topic.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->