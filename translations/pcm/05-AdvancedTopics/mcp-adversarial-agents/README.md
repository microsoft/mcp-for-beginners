# Adversarial multi-agent reasoning with MCP

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, and `openai` **3.44.0**, wey dem pin inside
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, no count setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and prepare di [local test environment](../README.md#run-and-validate).
For dis lesson, adversarial mean say di agents deliberately consider arguments wey dey oppose each other;
e no mean say dem get permission to bypass tool safeguards.
Baseline na approach wey you go compare against, like answering di same questions
with one agent, wey you go use to evaluate di debate.

## Wetin you go learn

- Give independent agents opposing reasoning roles wey use shared MCP evidence.
- Keep provenance while each agent dey use separate conversation.
- Add one limited judge step wey report uncertainty.
- Tell di difference between agreement in debate and correctness, and enforce tool policy centrally.

## Explore di example

Di [debate function](../../../../05-AdvancedTopics/samples/debate.py) dey use di current provider SDK and one
ofishal MCP `Client`. E dey retrieve di same read-only evidence through
`route_query`, then e send am to two independent Responses calls:

| Role | Instruction |
| --- | --- |
| For | Argue for di claim, cite di source and uncertainty |
| Against | Argue against di claim using di same evidence |
| Judge | Compare both arguments with di evidence; agreement no be proof |

`asyncio.TaskGroup` dey limit di two parallel argument tasks and cancel di
sibling if one fail. One third, separate provider call dey judge di results.
Each argument get 400-token output limit; di judge get 500-token limit.
No recursive agent spawning or debate loop wey no get limit.

Di evidence come from di explicit synthetic fixture inside
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Dem no present am as
live weather or as replacement if provider fail. For live research
exercise, deliberately replace am with di
[search server wey dem don test](../web-search-mcp/README.md), while you keep URLs and dates.

## Run am and test am

From `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Di test dey call `debate` with actual modern MCP client and mocked
provider. E dey check di shared evidence, opposing roles, separate calls,
judge input, output limits, and how e handle failure. Di
[Foundry bridge](../mcp-foundry-agent-integration/README.md) dey provide di
deployment and credential pattern for live host application.

To run debate from dat host, provide di provider client wey dem configure,
`Client(..., mode="2026-07-28")`, deployment name, and claim wey get clear limit.
Keep provider credentials outside prompts and tool arguments.
Di local tests no dey test live model debates or prove say quality don
improve, or show how cloud billing go behave. To evaluate those things, you need credentials
and evaluation dataset.

## Limits and safety

Two agents fit share di same false premise. Judge fit prefer smooth writing
over evidence. Test di approach against single-agent baseline using
questions wey get known answers, citation checks, and human review. Measure extra
latency and cost as well as error rate.

Tool access still dey depend on host/server policy decision. Opposing roles no give
permission to run code, browse private resources, or bypass approvals.
Dis example deliberately no provide any arbitrary code-execution tool.
Retrieved text still be untrusted data, even if both agents quote am.

MCP no get protocol session wey dey share agent history automatically. Dis
function dey send explicit evidence bundle to separate provider calls.
If you store debate artifacts, connect handles to di authenticated principal,
limit how long you keep dem, and reauthorize reads.

## Exercise

Create small evaluation set wey get ambiguous and false claims. Compare
single-agent, debate, and human-reviewed results. Add case where provider fail
and confirm say di application report failure instead of making up
argument or declaring consensus.

## Check and recap

If both agents agree, e mean say di claim don prove? No. Dem fit share false premise
or evidence wey mislead. Check sources independently and compare di debate
with baseline; di host still dey enforce di same tool permissions.

## Wetin dey next

**Previous:** [protocol features](../mcp-protocol-features/README.md) ·
**Next:** go back to di [advanced topics index](../README.md) to choose another topic.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->