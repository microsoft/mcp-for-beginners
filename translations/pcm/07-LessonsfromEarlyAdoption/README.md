# Lessons wey people learn from early adoption

[![Video wey dey introduce lessons from early MCP adopters](../../../translated_images/pcm/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Use the versioned source wey dey below when the video show older SDK syntax.

MCP dey standardize access to tools, resources, and prompts. E no dey choose
model, enforce industry compliance, or make a tool actions safe by itself.
This module separate **learning scenarios wey dey show examples** from **external projects wey dem don document
external projects**, then turn the scenarios to local application wey you fit run.

This lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate, with guidance wey beginners fit follow. **Time:** 20–40 minutes
for the main lesson and local exercise, no include setup and downloads. The
optional projects go take more time.

## Before you start

Continue from [Module 06: Community and contributions](../06-CommunityContributions/README.md).
Review the ideas there, and sabi how host, client, server, tool, resource, and
prompt dey work together.
If these things no familiar to you, go back check [Core concepts](../01-CoreConcepts/README.md).
The local exercise need Python and terminal; the
[setup instructions](samples/python/README.md) list the versions. You no need cloud
account or real customer data.

For this lesson, **fixture** na fixed test data, **model routing** mean
choosing which model provider go handle request, and **authorization** mean
checking whether dem allow one identity to perform action.
An **SDK** na software development kit, while **schema** dey describe the shape of
data, and **transport** dey carry messages between client and server.
**JSON-RPC** na the message format wey MCP dey use for requests, responses, and
notifications; **metadata** na extra information wey dem attach to message.
A **cache** dey store results for short time make dem fit use am again; **tenant** na an
organization or another separate customer.

Follow this route: run the local client, read the three scenarios, check wetin you
understand, then choose whether you wan explore the
[Microsoft server guide](microsoft-mcp-servers.md). The guide na optional
branch before you continue to [Module 10: Build MCP workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Learning objectives

By the end of this module, you go fit:

- Analyze requirements for customer support, healthcare, and financial integration.
- Build and test MCP application wey get tools, resources, and prompts.
- Separate protocol capabilities from host, provider, and authorization policy.
- Evaluate external implementation with sources and evidence wey you fit run.
- Design experiments for routing, prompt management, and generation wey person review.

## Run the learning application

Start with the [Python sample](samples/python/README.md). E dey use the official
`mcp==2.3.0` SDK and synthetic data only. You no need account, API key, model download,
patient record, database, or paid resource.

The [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dey expose three tools wey na read-only, one resource,
and one prompt. The [client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) dey start that server through
standard input and output (stdio), discover the things wey e fit do, then call each
feature. Follow the sample README run am once, then keep the JSON output
open as you read the scenarios below. If discovery time out, check the
troubleshooting section for the sample and use the expected values wey dem list to follow
the ideas as you dey investigate the error.

One language wey you fit run dey make the subject lessons easy to compare. For other languages,
study the working implementations inside the versioned
[C# sample](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
and [Java sample](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Those na separate Module 04 artifacts, no be C#/Java implementations of
these Module 07 scenarios.

### Wetin change for the protocol

The [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
dey explain the changes wey matter for these examples. The SDK dey handle protocol
messages so application code fit focus on the tools and data.

- Modern requests dey stand by themselves; dem no need
  `initialize`/`notifications/initialized` handshake or session for protocol level.
- `server/discover` dey advertise supported versions and capabilities.
- Each request dey carry protocol version and client capabilities inside `_meta`.
  Results dey carry `resultType` to show the kind of result. For results wey fit cache,
  `ttlMs` dey give freshness time for milliseconds and `cacheScope` dey show
  whether dem intend the response to be public or private.
- Resources wey no dey use JSON-RPC `-32602`; revisions wey dem no support dey use `-32022`.
- Streamable HTTP requests need `Mcp-Method` and, where e apply, `Mcp-Name`.
  This sample dey use stdio and **e no test HTTP headers or remote authorization**.
- New applications no suppose adopt Roots, Sampling, or Logging wey dem don deprecate.
  Keep calls to model providers inside the application and stdio diagnostics for stderr.

The SDK dey handle the envelopes. Python `Client(mode="2026-07-28")` by itself no be
proof say discovery happen: that mode dey seed local discovery result. The sample
dey send discovery to the subprocess directly and use the reply wey e validate.
The SDK fit also support older clients; this no be example of rejecting old versions.

## Three scenarios to show how e fit work

These na **made-up training scenarios**, no be reports about named or unnamed
customers. No measured cost reduction, clinical improvement,
faster deployment, or compliance certification dey behind them.

### Scenario 1: Enterprise customer support

**Problem:** Different support teams want answers wey dey consistent as dem dey test
different model providers. Shared knowledge no suppose depend on model training
data or give the model permission to update customer accounts.

**Application design:** Put approved support articles behind read-only tool,
make their revisions clear, and provide reusable review prompt. The host
chooses the model and show the proposed response to reviewer. If dem add
separate ticket-writing tool later, e need its own authorization and confirmation
policy; prompt wey dey ask for approval no be enforcement method.

**Try am:** For the client output, find `support`. The client dey call
`lookup_support_article` with `topic="billing"`.
The result get article `KB-DEMO-001`, its revision, fixed guidance, and
`requires_human_review=true`. The `account_access` topic warn say make nobody ask for
passwords or access tokens. Unknown topics dey produce clear tool errors.

The `review_support_response` prompt dey include the selected article and revision.
To retrieve prompt no mean say model don run or customer response don send. The
`training://scenarios` resource dey describe the fixed dataset and data boundary.

**Lesson:** MCP dey standardize the interface to approved context. Model routing,
credential storage, cache separation, review enforcement, and ticket-system
permissions remain application responsibilities. Tool annotations na hints,
no be access controls.

**Design exercise:** Suggest cache key wey get tenant, article revision,
authorization context, and model configuration. Explain how access removal
go make cached answers invalid. No cache customer text just because two
requests look alike.

**Measure before you claim say e improve:** Use the same synthetic questions and
review rubric for each provider. Record answer correctness, source attribution,
latency, tokens, and actual price inputs separately. The sample no dey make model
calls, so e no provide evidence about model cost or response quality.

### Scenario 2: Healthcare reference and human review

**Problem:** Clinical team want practice how to review AI-generated summaries
without showing patient data or mixing up reference retrieval with diagnosis.

**Application design:** Start with one fixed fictional case and clear information about where e come from.
Real deployment go need identity verification, authorization for each record,
access to only the information wey dem need, retention rules, and audit
events wey get proper protection. Healthcare organization must check the legal,
clinical, and contract requirements wey apply by itself; SDK setting no fit certify
HIPAA compliance.

**Try am:** Find `healthcare` inside the client output. The client dey call
`get_training_case` with `case_id="DEMO-001"` and e return
fictional workflow and three review steps: confirm the fixture, compare am with
approved source, and ask qualified clinical expert to review the interpretation.
E no accept symptoms, history, patient ID, or any query wey person choose.
Other case IDs and missing required arguments go fail.

**Lesson:** Set the data boundary before you add electronic health record
(EHR) connector. This example dey retrieve training reference; e no
diagnose, recommend treatment, connect to EHR, or show say e work clinically.
effectiveness.

**Design exercise:** Draw the authorization boundary between the host, MCP
server, and EHR store. Decide where dem go verify the requesting professional
get access for **every request**. Describe useful audit events without putting
patient text inside diagnostic logs.

**Measure before you claim say e improve:** Use synthetic
fixtures wey clinician approve, then check source accuracy and missing information. The example no
prove clinical safety, real-world effectiveness, or legal compliance: dem no do
clinical study, real deployment, or compliance assessment.

### Scenario 3: Financial risk arithmetic

**Problem:** Different departments need calculation wey dem fit reproduce, with clear
inputs and formula wey person fit trace, instead of numbers from model wey nobody review.

**Application design:** Keep calculations wey always give the same result inside application code.
Expose limited inputs and structured outputs through MCP. Version the formula
separately from the protocol and keep enough information about its source for review.

**Try am:** Find `finance` inside the client output. The client dey call
`estimate_demo_expected_loss` with these string arguments:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

The demo formula na exposure multiply default probability,
then multiply by one minus the recovery rate. The expected loss na `"12.00"` USD.
The output dey include the input strings, `formula_version="demo-el-v1"`,
`synthetic=true`, and limitation wey talk say this no be calibrated risk
model or financial advice.

Amounts na decimal strings from zero to `999999999.99`, with no more than two
decimal places. Probabilities and recovery rates dey between zero and one, with
no more than four decimal places. E go reject scientific notation, non-finite values, and
values wey pass the allowed range. `Decimal` arithmetic dey avoid binary
floating-point drift; the final amount dey use round-half-up to cents.

**Lesson:** Formula wey person fit reproduce no prove say model calibration
fair, get regulatory approval, or fit lending or investment.
Those things need separate evidence and proper governance.

**Design exercise:** Add second formula version wey use synthetic fixtures.
Require clear version selection and regression test cases for rounding boundaries.
Explain how auditor fit tell formula change apart from input change.

**Measure before you claim say e improve:** Check known outputs, boundary cases,
and how e dey reject bad inputs. The tests dey verify arithmetic and transport behavior,
no be predictive risk accuracy, fraud detection, or regulatory compliance.

## Learn from external projects wey dem don document

Read the [Microsoft MCP servers guide](microsoft-mcp-servers.md) for sources,
setup limits, and compatibility status for each server. Public repository
or web page wey person fit open no prove `2026-07-28` wire compatibility.

### Browser automation with Playwright MCP

The [Playwright MCP source](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
dey describe browser tools wey use structured accessibility snapshots.
Accessibility snapshot dey represent the accessible parts of the page and
how dem relate to each other as structured data.
Use the publisher implementation instead of recreating am with
made-up `createServer` API.

For learning experiment, use browser profile wey you separate and local page wey
you fit throw away. First ask am to navigate and inspect, then compare any generated
test with clear assertions. Treat page content as untrusted input.
Browser access fit expose credentials and perform writes; MCP itself no dey
sandbox browser or make every interaction auditable.

Before you depend on Playwright MCP, check the protocol versions and
browser behavior wey e support for the version you dey use; measure productivity effects
separately.

### Azure MCP and hosting na different matters

The [Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
dey describe tools for Azure services and separate options for remote hosting.
Azure MCP Server no mean the same thing as managed hosting for any MCP
applications. Use deployment templates wey dem don document if you choose to deploy;
no runnable `mcp.microsoft.com/v1` custom resource dey inside this lesson.

For experiment, identify one read-only operation and the least-privilege
role wey e need before you connect account. No enable write operations
just to explore the catalog.

Check Azure service access, deployment, identity setup, cloud
permission boundaries, and protocol versions for your environment.

### NLWeb and Foundry

The [NLWeb README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
dey describe conversational website interfaces wey use structured web content and
one MCP-facing `ask` capability. E dey present proof-of-concept implementations,
no be general guarantee for every deployment.

The [old experimental Foundry repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
now dey direct users go remote Foundry MCP Server preview. No follow the
old experimental launch instructions as if na the current service.

Check protocol support and readiness for production for the deployment wey you choose;
no assume say either project don measure customer outcomes.

## Hands-on projects

These na assignments to extend the work, no be extra samples wey dem don finish or test.
Start locally with synthetic fixtures and mocked providers.

### Project 1: Build multi-provider routing

**Wetin we wan achieve:** Make one MCP interface dey, as we dey compare three model adapters.

Make host-side routing policy wey get clear provider and model IDs.
Start wit three local stubs wey dey give same result every time, then test providers wey no dey available,
timeouts, and different response formats. No put provider credentials for
prompts or source control. Add cache wey sabi tenant only after you don define the
rules wey go clear am. Report routing decisions, latency, and errors without
logging sensitive request bodies.

**Evidence wey go show say e pass:** Run the same fixture set through every adapter; show
which provider handle each request, test how timeout dey pass through, and show
say cache entry no fit cross tenant or authorization boundaries. Dashboard
go useful only if e show these measurements, no be savings wey person make up.

### Project 2: Manage prompt versions wey dem approve

**Wetin we wan achieve:** Make prompts get versions, review am, and retrieve am through one consistent API.

Extend the support scenario wit prompt store wey get versions. Keep draft and
approved versions separate, make application code enforce approval, and authorize reads
and changes separately. Put the prompt version for evaluation records.
For modern MCP, no make tool catalog depend on requests wey connection don make before;
enforce access to protected data when dem dey execute am.

**Evidence wey go show say e pass:** Show say change wey unauthorized no go work, and say unapproved
version no fit serve as approved, and say person fit repeat evaluation
against one version wey dem specify. Use local test store only.

### Project 3: Generate content wit review

**Wetin we wan achieve:** Build generation workflow wey get review, feedback, and provenance.

Use support tool and prompt to prepare context for local model stub.
Keep retrieved content separate from trusted instructions. Store source
revision, model configuration, and reviewer decision alongside every draft.
Make publishing a separate operation wey dem authorize clearly; no add real
email, ticket, or social-media writes for this exercise.

**Evidence wey go show say e pass:** Show how draft generation work, rejected and approved
review paths, and input wey get misleading instructions wey dem hide inside.
Measure how factual e agree wit the fixed articles, no be output fluency only.

## Wetin fit come next and research

Treat these as questions wey you need investigate, no be protocol guarantees wey dem don implement:

- How authorization and cache freshness suppose work together across organizations?
- Which multimodal workflows go gain from MCP resources instead of tool input?
- How host fit compare changes to schema, permission, and version before turning on
  upgraded server?
- Wetin evidence suppose registry ask for besides publisher description?
- How edge deployment suppose balance resource limits against response latency?

Compare proposals wit the
[current specification](https://modelcontextprotocol.io/specification/2026-07-28/)
and [extensions](https://modelcontextprotocol.io/extensions/overview).
No describe proposed compliance extension or certification process as
feature wey don already dey.

## Check wetin you don understand

1. For client output, which field show say the healthcare case na
   fictional? Why that result no prove say e effective for clinical use?
2. Check say `finance.expected_loss_usd` na `"12.00"`. Calculate
   1,000 × 0.02 × (1 − 0.40) and compare am wit the result.
3. If prompt ask for human approval, wetin else application need do
   before e publish response?

**Check:** The field wey dey inside healthcare object `synthetic` field na `true`; fixture wey dem make up
no be clinical study. The calculation na 12 USD. Application
must enforce review and authorization by itself: prompt text alone no
go stop a write.

## More exercises

1. Change application policy for one scenario, but keep the MCP interface the same.
   Identify which tests suppose change and which ones suppose remain the same.
2. Write technical specification for one hands-on project, including data
   boundaries, failure behavior, and acceptance criteria wey person fit run.
3. Choose external server from the companion guide. Record the exact release,
   host version, transport, discovery response, and one result from a read-only tool.
   Record any step wey you no fit run and explain why.
4. Propose experiment for another industry. Separate goals wey na examples from
   measured results, and talk wetin go show say your hypothesis no correct.

## Extra resources

- [Official Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoft MCP project directory](https://github.com/microsoft/mcp)

## Summary and wetin to do next

The sample use MCP to show synthetic references and arithmetic wey dey give the same result
every time. Application still dey handle permissions, review, and any model
calls. Source descriptions of external servers no prove say dem compatible
or safe.

If you like, explore the [Microsoft server guide](microsoft-mcp-servers.md), or
continue the guided journey go [Module 10: Build MCP workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->