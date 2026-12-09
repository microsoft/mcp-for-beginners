# Lessons from early adoption

[![Video introducing lessons from early MCP adopters](../../../translated_images/en/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Use the versioned source below when the video shows older SDK syntax.

MCP standardizes access to tools, resources, and prompts. It doesn't select a
model, enforce industry compliance, or make a tool's actions safe by itself.
This module separates **illustrative learning scenarios** from **documented
external projects**, then turns the scenarios into a runnable local application.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate, with beginner-friendly guidance. **Time:** 20–40 minutes
for the core lesson and local exercise, excluding setup and downloads. The
optional projects take longer.

## Before you begin

Continue from [Module 06: Community and contributions](../06-CommunityContributions/README.md).
Review its concepts, and know how a host, client, server, tool, resource, and
prompt fit together.
If these are unfamiliar, revisit [Core concepts](../01-CoreConcepts/README.md).
The local exercise needs Python and a terminal; its
[setup instructions](samples/python/README.md) list the versions. No cloud
account or real customer data is needed.

In this lesson, a **fixture** is fixed test data, **model routing** means
choosing which model provider handles a request, and **authorization** means
checking whether an identity is allowed to perform an action.
An **SDK** is a software development kit, a **schema** describes the shape of
data, and a **transport** carries messages between a client and server.
**JSON-RPC** is the message format MCP uses for requests, responses, and
notifications; **metadata** is additional information attached to a message.
A **cache** temporarily stores results for reuse; a **tenant** is an
organization or other isolated customer.

Follow this route: run the local client, read the three scenarios, check your
understanding, and then choose whether to explore the
[Microsoft server guide](microsoft-mcp-servers.md). The guide is an optional
branch before continuing to [Module 10: Build MCP workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Learning objectives

By the end of this module, you'll be able to:

- Analyze customer-support, healthcare, and financial integration requirements.
- Build and exercise an MCP application with tools, resources, and prompts.
- Separate protocol capabilities from host, provider, and authorization policy.
- Evaluate an external implementation using sources and executable evidence.
- Design experiments for routing, prompt management, and reviewed generation.

## Run the learning application

Start with the [Python sample](samples/python/README.md). It uses the official
`mcp==2.3.0` SDK and synthetic data only. No account, API key, model download,
patient record, database, or paid resource is needed.

The [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) exposes three read-only tools, a resource,
and a prompt. The [client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) starts that server over
standard input and output (stdio), discovers its capabilities, and calls each
feature. Follow the sample README to run it once, then keep the JSON output
open while reading the scenarios below. If discovery times out, consult the
sample's troubleshooting section and use the listed expected values to follow
the concepts while you investigate the error.

One runnable language keeps the domain lessons comparable. For other languages,
study the working implementations in the versioned
[C# sample](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
and [Java sample](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Those are separate Module 04 artifacts, not C#/Java implementations of
these Module 07 scenarios.

### What changed in the protocol

The [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
describes the changes that matter for these examples. The SDK handles protocol
messages so application code can focus on its tools and data.

- Modern requests are self-contained; they don't require an
  `initialize`/`notifications/initialized` handshake or protocol-level session.
- `server/discover` advertises supported versions and capabilities.
- Each request carries protocol version and client capabilities in `_meta`.
  Results carry `resultType` to identify their kind. For cacheable results,
  `ttlMs` gives freshness time in milliseconds and `cacheScope` indicates
  whether a response is intended to be public or private.
- Missing resources use JSON-RPC `-32602`; unsupported revisions use `-32022`.
- Streamable HTTP requests require `Mcp-Method` and, where applicable, `Mcp-Name`.
  This sample uses stdio and **doesn't test HTTP headers or remote authorization**.
- New applications shouldn't adopt deprecated Roots, Sampling, or Logging.
  Keep model-provider calls in the application and stdio diagnostics on stderr.

The SDK handles the envelopes. Python `Client(mode="2026-07-28")` alone isn't
evidence of discovery: that mode seeds a local discovery result. The sample
explicitly sends discovery to the subprocess and adopts the validated reply.
The SDK may also support older clients; this is not a legacy-rejection example.

## Three illustrative scenarios

These are **invented training scenarios**, not reports about named or anonymous
customers. There is no measured cost reduction, clinical improvement,
deployment-speed improvement, or compliance certification behind them.

### Scenario 1: Enterprise customer support

**Problem:** Different support teams want consistent answers while experimenting
with different model providers. Shared knowledge shouldn't depend on a model's
training data or give the model permission to update customer accounts.

**Application design:** Put approved support articles behind a read-only tool,
make their revisions visible, and expose a reusable review prompt. The host
chooses the model and presents the proposed response to a reviewer. A separate
ticket-writing tool, if added later, needs its own authorization and confirmation
policy; a prompt asking for approval is not an enforcement mechanism.

**Try it:** In the client output, find `support`. The client calls
`lookup_support_article` with `topic="billing"`.
The result contains article `KB-DEMO-001`, its revision, fixed guidance, and
`requires_human_review=true`. The `account_access` topic warns against asking
for passwords or access tokens. Unknown topics produce explicit tool errors.

The `review_support_response` prompt includes the selected article and revision.
Retrieving a prompt doesn't run a model or send a customer response. The
`training://scenarios` resource describes the fixed dataset and data boundary.

**Lesson:** MCP standardizes the interface to approved context. Model routing,
credential storage, cache isolation, review enforcement, and ticket-system
permissions remain application responsibilities. Tool annotations are hints,
not access controls.

**Design exercise:** Propose a cache key containing tenant, article revision,
authorization context, and model configuration. Explain how revoking access
invalidates cached answers. Don't cache customer text merely because two
requests look similar.

**Measure before claiming improvement:** Use the same synthetic questions and
review rubric for each provider. Record answer correctness, source attribution,
latency, tokens, and actual price inputs separately. The sample makes no model
calls, so it supplies no model-cost or response-quality evidence.

### Scenario 2: Healthcare reference and human review

**Problem:** A clinical team wants to rehearse reviewing AI-generated summaries
without exposing patient data or confusing reference retrieval with diagnosis.

**Application design:** Begin with a fixed fictional case and explicit provenance.
A real deployment would need identity verification, record-level authorization,
minimum-necessary access, retention rules, and appropriately protected audit
events. A healthcare organization must independently assess applicable legal,
clinical, and contractual requirements; an SDK setting cannot certify HIPAA
compliance.

**Try it:** Find `healthcare` in the client output. The client calls
`get_training_case` with `case_id="DEMO-001"` and returns a
fictional workflow and three review steps: confirm the fixture, compare against
an approved source, and seek qualified clinical review for interpretation.
It accepts no symptoms, history, patient identifier, or arbitrary query.
Other case IDs and missing required arguments fail.

**Lesson:** Define the data boundary before adding an electronic health record
(EHR) connector. This example retrieves a training reference; it doesn't
diagnose, recommend treatment, integrate with an EHR, or demonstrate clinical
effectiveness.

**Design exercise:** Draw the authorization boundary between the host, MCP
server, and EHR store. Decide where to verify the requesting professional's
access on **every request**. Describe useful audit events without placing
patient text in diagnostic logs.

**Measure before claiming improvement:** With clinician-approved synthetic
fixtures, evaluate source fidelity and omitted information. The example doesn't
establish clinical safety, real-world efficacy, or legal compliance: no
clinical study, real deployment, or compliance assessment was performed.

### Scenario 3: Financial risk arithmetic

**Problem:** Multiple departments need a reproducible calculation with explicit
inputs and a traceable formula, rather than unreviewed model-generated numbers.

**Application design:** Keep deterministic calculations in application code.
Expose bounded inputs and structured outputs through MCP. Version the formula
independently of the protocol and preserve enough provenance for review.

**Try it:** Find `finance` in the client output. The client calls
`estimate_demo_expected_loss` with these string arguments:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

The demonstration formula is exposure multiplied by default probability,
multiplied by one minus the recovery rate. The expected loss is `"12.00"` USD.
The output includes the input strings, `formula_version="demo-el-v1"`,
`synthetic=true`, and a limitation stating that this isn't a calibrated risk
model or financial advice.

Amounts are decimal strings from zero through `999999999.99`, with at most two
decimal places. Probabilities and recovery rates range from zero to one, with
at most four decimal places. Scientific notation, non-finite values, and
out-of-range inputs are rejected. `Decimal` arithmetic avoids binary
floating-point drift; the final amount uses round-half-up to cents.

**Lesson:** A reproducible formula doesn't establish model calibration,
fairness, regulatory approval, or suitability for lending or investment.
Those require independent evidence and governance.

**Design exercise:** Add a second formula version using synthetic fixtures.
Require explicit version selection and regression cases at rounding boundaries.
Explain how an auditor would distinguish a changed formula from changed inputs.

**Measure before claiming improvement:** Check known outputs, boundary cases,
and rejection behavior. The tests verify arithmetic and transport behavior,
not predictive risk accuracy, fraud detection, or regulatory compliance.

## Learn from documented external projects

Read the [Microsoft MCP servers guide](microsoft-mcp-servers.md) for sources,
setup boundaries, and a per-server compatibility status. A public repository
or an accessible web page doesn't establish `2026-07-28` wire compatibility.

### Browser automation with Playwright MCP

The [Playwright MCP source](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
describes browser tools that use structured accessibility snapshots.
An accessibility snapshot represents the page's accessible elements and
their relationships as structured data.
Use the publisher's implementation rather than reconstructing it with an
invented `createServer` API.

For a learning experiment, use an isolated browser profile and a disposable
local page. Ask for navigation and inspection first, then compare any generated
test against explicit assertions. Treat page content as untrusted input.
Browser access can expose credentials and perform writes; MCP itself doesn't
sandbox a browser or make every interaction auditable.

Before relying on Playwright MCP, check its supported protocol revisions and
browser behavior for the version you use; measure productivity effects
separately.

### Azure MCP and hosting are different concerns

The [Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
describes tools for Azure services and separate remote-hosting options.
Azure MCP Server isn't synonymous with managed hosting for arbitrary MCP
applications. Use documented deployment templates if you choose to deploy;
there is no runnable `mcp.microsoft.com/v1` custom resource in this lesson.

For an experiment, identify one read-only operation and the least-privilege
role it requires before connecting an account. Don't enable write operations
just to explore the catalog.

Check Azure service access, deployment, identity configuration, cloud
permission boundaries, and protocol revisions for your own environment.

### NLWeb and Foundry

The [NLWeb README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
describes conversational website interfaces using structured web content and
an MCP-facing `ask` capability. It presents proof-of-concept implementations,
not a blanket guarantee for every deployment.

The [old experimental Foundry repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
now directs users to a remote Foundry MCP Server preview. Don't follow the
old experimental launch instructions as if they were the current service.

Check protocol support and production readiness for a specific deployment;
don't assume either project has measured customer outcomes.

## Hands-on projects

These are extension assignments, not additional completed or tested samples.
Start locally with synthetic fixtures and mocked providers.

### Project 1: Build multi-provider routing

**Objective:** Keep one MCP interface while comparing three model adapters.

Implement a host-side routing policy with explicit provider and model IDs.
Start with three deterministic local stubs, then test unavailable providers,
timeouts, and differing response formats. Keep provider credentials outside
prompts and source control. Add a tenant-aware cache only after specifying its
invalidation rules. Report routing decisions, latency, and errors without
logging sensitive request bodies.

**Acceptance evidence:** Run the same fixture set through every adapter; show
which provider handled each request, test timeout propagation, and demonstrate
that a cache entry cannot cross tenant or authorization boundaries. A dashboard
is useful only if it reflects these measurements rather than invented savings.

### Project 2: Manage approved prompt versions

**Objective:** Version, review, and retrieve prompts through a consistent API.

Extend the support scenario with a versioned prompt store. Separate draft and
approved versions, enforce approval in application code, and authorize reads
and changes independently. Include the prompt version in evaluation records.
For modern MCP, don't make the tool catalog depend on a connection's prior
requests; enforce access to protected data at execution time.

**Acceptance evidence:** Show that an unauthorized change fails, an unapproved
version cannot be served as approved, and an evaluation can be reproduced
against a specified version. Use only a local test store.

### Project 3: Generate content with review

**Objective:** Build a generation workflow with review, feedback, and provenance.

Use the support tool and prompt to prepare context for a local model stub.
Keep retrieved content separate from trusted instructions. Store source
revision, model configuration, and reviewer decision alongside each draft.
Make publication a separate, explicitly authorized operation; don't add real
email, ticket, or social-media writes for this exercise.

**Acceptance evidence:** Demonstrate draft generation, rejected and approved
review paths, and an input containing misleading embedded instructions.
Measure factual agreement with the fixed articles, not just output fluency.

## Future directions and research

Treat these as questions to investigate, not implemented protocol guarantees:

- How should authorization and cache freshness interact across organizations?
- Which multimodal workflows benefit from MCP resources rather than tool input?
- How can a host compare schema, permission, and version changes before enabling
  an upgraded server?
- What evidence should a registry require beyond a publisher's description?
- How should an edge deployment trade resource limits against response latency?

Compare proposals with the
[current specification](https://modelcontextprotocol.io/specification/2026-07-28/)
and [extensions](https://modelcontextprotocol.io/extensions/overview).
Don't describe a proposed compliance extension or certification process as a
feature that already exists.

## Check your understanding

1. In the client output, which field shows that the healthcare case is
   synthetic? Why doesn't that result establish clinical effectiveness?
2. Verify that `finance.expected_loss_usd` is `"12.00"`. Calculate
   1,000 × 0.02 × (1 − 0.40) and compare it with the result.
3. If a prompt asks for human approval, what else must the application do
   before publishing a response?

**Check:** The healthcare object's `synthetic` field is `true`; a fictional
fixture isn't a clinical study. The calculation is 12 USD. The application
must enforce review and authorization itself: prompt text alone doesn't
prevent a write.

## Further exercises

1. Replace one scenario's application policy while keeping its MCP interface.
   Identify which tests should change and which should remain unchanged.
2. Write a technical specification for one hands-on project, including data
   boundaries, failure behavior, and executable acceptance criteria.
3. Choose an external server from the companion guide. Record its exact release,
   host version, transport, discovery response, and one read-only tool result.
   Record any step you can't run and explain why.
4. Propose an experiment in another industry. Separate illustrative goals from
   measured results, and state what would disprove your hypothesis.

## Additional resources

- [Official Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoft's MCP project directory](https://github.com/microsoft/mcp)

## Summary and next steps

The sample uses MCP to expose synthetic references and deterministic
arithmetic. The application still owns permissions, review, and any model
calls. Source descriptions of external servers don't establish compatibility
or safety.

Optionally explore the [Microsoft server guide](microsoft-mcp-servers.md), or
continue the guided journey to [Module 10: Build MCP workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->