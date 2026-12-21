# Practical implementation

[![Build, test, and deploy MCP applications](../../../translated_images/pcm/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Use di versioned source wey dey below when di video show older SDK syntax.

Dis chapter go turn MCP concepts to tools, resources, prompts, and
clients wey dey work. Start wit local example, test how e dey behave for protocol, den
think about di extra controls wey remote deployment need.

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated practice time:** 60–120 minutes,
no include setup, downloads, and cloud provisioning.

## Before you start

Complete di [testing](../03-GettingStarted/08-testing/README.md) and
[deployment](../03-GettingStarted/09-deployment/README.md) lessons first.
You suppose fit run local server, use client call tool, and
explain why remote access need authentication and authorization. Choose
one language wey you fit read; no need install every runtime.

An **SDK** (software development kit) na set of libraries wey dem dey use build
software. **stdio** (standard input/output) dey allow client exchange messages
wit process wey e start. A **cache** dey store result wey dem fit use again;
cache metadata dey tell client whether and how long e fit use am again. A
**gateway** dey between client and server, and e fit check or route network
requests.

## Learning objectives

By di time you finish dis lesson, you go fit:

- Use official SDK build MCP features.
- Debug and test real client-server interactions.
- Build tools, resources, and prompts wey people fit reuse.
- Design workflow wey combine several tools.
- Explain pagination, how to handle failure, and limits for remote deployment.

## Practice: choose one sample

1. Choose one row and follow im setup and test instructions. Python na
   good place to start if you wan see server and client together.
2. Find one registered tool and follow im inputs through di client call
   and result. Den find resource or prompt, if di sample get one.
3. Run test for invalid input inside di sample tests. Find out whether di
   failure na validation error, tool error, or connection problem.
4. Come back here for di exercise and knowledge check wey dey below.

Di sample READMEs get PowerShell commands; run dem from di directories dem mention.
Setup and dependencies dey different for each language.

| Sample | SDK target | Runtime target | Focus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP server and local Aspire orchestration |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring integration and provider boundaries |
| [JavaScript](samples/javascript/README.md) | Modular server/client `2.4.0` | Node.js `26.14.0` | Completion tool, resource template, events |
| [TypeScript](samples/typescript/README.md) | Modular server/client `2.4.0` | Node.js `26.14.0` | Typed counterpart and shared protocol tests |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tools, resources, prompts, complete client |
| [Pagination](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Bounded catalog pages and validated cursors |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` and `cacheScope` hints, cache modes, shared stores |

Dis na targets for validation, e no mean say every external host or
service support dis revision. SDK releases and protocol revisions get
different version numbers. Follow di setup and evidence for each sample.

Di Node and Python completion tools dey use `demo-model` and simulated responses.
Dem no dey call provider or prove real model quality, latency, or token
usage. Tests dey inject provider boundaries where e apply; live cloud calls
remain separate checks.

Official references:

- [SDK overview](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Current specification](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implement di server primitives

**Resources** dey provide context through URIs. List resources or resource templates,
den read one specific URI. Di Python example dey provide `models://` and one
`greeting://{name}` template. Resource access still need authorization when
di data no be public.

**Prompts** dey provide messages wey people fit reuse and application fit show to
model. Di Python `review_code` prompt dey put di code wey person provide inside review
request; e no run di code or do di review by itself.

**Tools** dey provide operations wey person fit call, wit input schemas. Model fit suggest one
call, but host dey control execution, user approval, and access. Check
arguments, authorize di operation wey dem request, and return error wey person fit see if
e fail. Schema validation by itself no authorize action.

Read di source wey dem link instead of copying older `.tool(...)`, initialization,
or server-to-client callback fragments. Di Node examples dey use modular SDK
registration and di modern `serveStdio` entrypoint. Di Python client dey pin
di revision and dey send discovery by itself, to avoid di synthetic
pinned-discovery cache wey im SDK get.

## Test protocol behavior

Di modern protocol no dey use `initialize`,
`notifications/initialized`, or `Mcp-Session-Id`. Each request get im
version and client metadata. Servers dey implement `server/discover`, return
server metadata, and reject revisions wey dem no support.

Di tests dey start real clients and servers. Some dey exchange messages between
processes over stdio; others dey send HTTP requests to loopback address, wey
stay for your own machine. Some tests dey also check di original messages,
including result type and cache metadata, instead of only Inspector formatted
display.

Di Node shared suite dey install both language versions, build TypeScript,
and run once from JavaScript. Di Python suite dey also start di pagination
and caching programs. Follow their READMEs for exact commands.

No put logs for stdout for stdio servers. Find out why failure happen before retrying;
retrying write without application operation key and reconciliation fit
repeat di side effect. Operation key na identifier wey application
dey use recognize retries for di same write; server must check and record
am for di protection to work. Reconciliation mean check whether di
write don already take effect before you decide wetin to do next. For bigger
listings, follow di [pagination exercise](pagination/README.md).

## Inspector CLI setup

Inspector na optional tool wey you fit use send requests to MCP server; di
sample tests no need am. Follow di [source-build instructions](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
to build Inspector `2.18.0`, den set di CLI path for PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Go back to di sample directory wey you choose and run di CLI commands wey dem document.
Always specify `--protocol-era modern`: ad-hoc commands go otherwise default to
legacy. `--connect-timeout 15000` dey take milliseconds. Use one variadic
`--tool-arg` option for several `key=value` arguments.

Dis one dey build di CLI, no be interactive web application. Use only
sample data wey no sensitive, and check dependencies before you use private data.

## Secure remote deployment

Local stdio examples dey rely on trusted process launch. If you put one behind
network listener, e no automatically add authentication or authorization.
For Streamable HTTP, every request need matching `Mcp-Method` and, where
e dey `Mcp-Name` needed,
headers. Gateway must keep di body and required
metadata, validate or pass on di correct authentication challenge, and `/sse` no bring back session-ID or legacy

flow wey dem don remove.
Azure API Management na one gateway example. E fit apply policies and
limit how many times person fit request, but di server still must check say dem issue token
for am and say caller fit do di operation dem request. No pass token wey
dem intend for another resource straight to downstream service.

Remove credentials and sensitive request bodies from logs.

1. Do dis deployment exercise after di local sample pass:
2. Choose di HTTP sample and write down im real port, endpoint, and runtime.
   Package di current source, no be old external template wey you assume say
3. e dey compatible wit di protocol. Keep secrets for platform secret store.
   Set up HTTPS and authorization before you open public access. Check say
   dem intend di token for dis server and say e only grant di permissions wey
4. caller need./Set up gateway request
   header handling and request sizes wey get limit,
5. execution time, and rates.
   From real SDK client, check discovery and permitted operation through
   gateway. Also check say missing tokens, wrong audiences, permissions wey no enough,/and conflicting method
6. name headers dey fail.
   Test cleanup, credential rotation, and observability without logging

tokens or raw private content.
Di local examples no dey configure remote deployment, identity provider,
or gateway policy. Check each one separately before you expose service.
Provisioning resources fit cost money; use test subscription and clean up

resources. [See di](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
authorization specification [and](../02-Security/README.md) security lessons

## before deployment.

Exercise

1. Design workflow for problem wey dey your own area:
2. Identify three or four useful operations and di permissions dem need.
3. Draw how host, model provider, MCP client, and server dey interact.
4. Implement one operation using di real SDK pattern from runnable sample.
5. Add prompt wey explain how to use am without giving extra authority.
6. Test successful execution, invalid input, denial, and repeated request.

## Decide which state need explicit handle, expiry, or operation key.

1. Check wetin you understand
2. Wetin be di difference between tool, resource, and prompt?
3. Why schema validation by itself no authorize tool call?

**Wetin client suppose do wit pagination cursor?:** Check
Tool dey do operation, resource dey provide context, and
prompt dey provide messages wey people fit reuse. Authorization separately dey decide whether
caller fit do di operation. Send di cursor back without changing am until

## server return no next cursor.

Summary and next steps
You don follow one local MCP operation and think about wetin change for network [boundary. Continue wit](pagination/README.md) pagination
[and](caching/README.md) caching
for focused optional exercises, den use wetin
[you don learn for](../08-BestPractices/README.md) best practices
[and](../09-CaseStudy/README.md)case studies
[. For one deeper optional path, see](../05-AdvancedTopics/README.md).

**advanced topics:** [Previous lesson](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->