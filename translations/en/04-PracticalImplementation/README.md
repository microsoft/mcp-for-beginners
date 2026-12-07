# Practical implementation

[![Build, test, and deploy MCP applications](../../../translated_images/en/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Use the versioned source below when the video shows older SDK syntax.

This chapter turns MCP concepts into working tools, resources, prompts, and
clients. Start with a local example, exercise its protocol behavior, then
consider the additional controls required for a remote deployment.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated practice time:** 60–120 minutes,
excluding setup, downloads, and cloud provisioning.

## Before you start

Complete the [testing](../03-GettingStarted/08-testing/README.md) and
[deployment](../03-GettingStarted/09-deployment/README.md) lessons first.
You should be able to run a local server, use a client to call a tool, and
explain why remote access needs authentication and authorization. Choose
one language you can read; you don't need to install every runtime.

An **SDK** (software development kit) is a set of libraries for building
software. **stdio** (standard input/output) lets a client exchange messages
with a process it starts. A **cache** stores a result for possible reuse;
cache metadata tells a client whether and for how long it may reuse it. A
**gateway** sits between a client and a server and can check or route network
requests.

## Learning objectives

By the end of this lesson, you'll be able to:

- Implement MCP features with an official SDK.
- Debug and test actual client-server interactions.
- Build reusable tools, resources, and prompts.
- Design a workflow that composes several tools.
- Explain pagination, failure handling, and remote deployment boundaries.

## Practice: choose one sample

1. Select one row and follow its setup and test instructions. Python is a
   useful starting point if you want to see a server and client together.
2. Locate one registered tool and follow its inputs through the client call
   and result. Then find a resource or prompt, if that sample exposes one.
3. Run an invalid-input check in the sample's tests. Identify whether the
   failure is a validation error, a tool error, or a connection problem.
4. Return here for the exercise and the knowledge check below.

The sample READMEs use PowerShell commands; run them from their stated
directories. Setup and dependencies vary by language.

| Sample | SDK target | Runtime target | Focus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP server and local Aspire orchestration |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring integration and provider boundaries |
| [JavaScript](samples/javascript/README.md) | Modular server/client `2.4.0` | Node.js `26.14.0` | Completion tool, resource template, events |
| [TypeScript](samples/typescript/README.md) | Modular server/client `2.4.0` | Node.js `26.14.0` | Typed counterpart and shared protocol tests |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tools, resources, prompts, complete client |
| [Pagination](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Bounded catalog pages and validated cursors |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` and `cacheScope` hints, cache modes, shared stores |

These are validation targets, not a promise that every external host or
service supports this revision. SDK releases and protocol revisions are
different version numbers. Follow each sample's own setup and evidence.

The Node and Python completion tools use `demo-model` and simulated responses.
They don't call a provider or prove real model quality, latency, or token
usage. Tests inject provider boundaries where applicable; live cloud calls
remain separate checks.

Official references:

- [SDK overview](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Current specification](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implement the server primitives

**Resources** expose context through URIs. List resources or resource templates,
then read a specific URI. The Python example exposes `models://` and a
`greeting://{name}` template. Resource access still needs authorization when
the data isn't public.

**Prompts** provide reusable messages that an application can present to a
model. The Python `review_code` prompt inserts the supplied code into a review
request; it doesn't run the code or perform the review itself.

**Tools** expose callable operations with input schemas. A model can propose a
call, but the host controls execution, user approval, and access. Validate
arguments, authorize the requested operation, and return a visible error on
failure. Schema validation alone doesn't authorize an action.

Read the linked source rather than copying older `.tool(...)`, initialization,
or server-to-client callback fragments. The Node examples use modular SDK
registration and the modern `serveStdio` entrypoint. The Python client pins
the revision and explicitly sends discovery, avoiding its SDK's synthetic
pinned-discovery cache.

## Test protocol behavior

The modern protocol doesn't use `initialize`,
`notifications/initialized`, or `Mcp-Session-Id`. Each request carries its
version and client metadata. Servers implement `server/discover`, return
server metadata, and reject unsupported revisions.

The tests start real clients and servers. Some exchange messages between
processes over stdio; others send HTTP requests to a loopback address, which
stays on your own machine. Some tests also inspect the original messages,
including the result type and cache metadata, rather than only Inspector's
formatted display.

The Node shared suite installs both language variants, builds TypeScript,
and runs once from JavaScript. The Python suite also launches the pagination
and caching programs. Follow their READMEs for exact commands.

Keep logs off stdout for stdio servers. Diagnose a failure before retrying;
retrying a write without an application operation key and reconciliation can
repeat its side effect. An operation key is an identifier the application
uses to recognize retries of the same write; the server must check and record
it for that protection to work. Reconciliation means checking whether the
write already took effect before deciding what to do next. For larger
listings, follow the [pagination exercise](pagination/README.md).

## Inspector CLI setup

Inspector is an optional tool for sending requests to an MCP server. These
commands build its command-line interface (CLI) from the official `2.17.0`
source; the sample tests don't require it.

In a separate tools directory, using Node.js `26.14.0`:

```powershell
git clone https://github.com/modelcontextprotocol/inspector.git inspector-source
Set-Location inspector-source
git checkout --detach 2069a1a4d8c777360621f4c90c04017012bd5fae
npm ci --ignore-scripts --no-audit --no-fund
Push-Location clients\cli
npm ci --ignore-scripts --no-audit --no-fund
npm run build
$env:INSPECTOR_CLI = (Resolve-Path .\build\index.js).Path
node $env:INSPECTOR_CLI --version
Pop-Location
```

Return to the chosen sample directory and run its documented CLI commands.
Always specify `--protocol-era modern`: ad-hoc commands otherwise default to
legacy. `--connect-timeout 15000` takes milliseconds. Use one variadic
`--tool-arg` option for several `key=value` arguments.

This builds the CLI, not the interactive web application. Use only
non-sensitive sample data, and review dependencies before using private data.

## Secure a remote deployment

Local stdio examples rely on trusted process launch. Moving one behind a
network listener doesn't automatically add authentication or authorization.
For Streamable HTTP, every request needs matching `Mcp-Method` and, where
required, `Mcp-Name` headers. A gateway must preserve the body and required
metadata, validate or forward the appropriate authentication challenge, and
not reintroduce the removed session-ID or legacy `/sse` flow.

Azure API Management is one example of a gateway. It can apply policies and
limit request rates, but the server must still check that a token was issued
for it and that the caller may perform the requested operation. Don't pass a
token intended for another resource straight through to a downstream service.
Remove credentials and sensitive request bodies from logs.

Use this deployment exercise after the local sample passes:

1. Select the HTTP sample and document its actual port, endpoint, and runtime.
2. Package the current source, not a legacy external template assumed to be
   protocol-compatible. Keep secrets in the platform's secret store.
3. Configure HTTPS and authorization before opening public access. Check that
   the token is intended for this server and grants only the permissions the
   caller needs.
4. Configure gateway request/header handling and bounded request sizes,
   execution time, and rates.
5. From a real SDK client, verify discovery and a permitted operation through
   the gateway. Also verify missing tokens, wrong audiences, insufficient
   permissions, and conflicting method/name headers fail.
6. Exercise cleanup, credential rotation, and observability without logging
   tokens or raw private content.

The local examples don't configure a remote deployment, identity provider,
or gateway policy. Verify each separately before exposing a service.
Provisioning resources can incur costs; use a test subscription and clean up
resources.

See the [authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security lessons](../02-Security/README.md) before deploying.

## Exercise

Design a workflow for a problem in your domain:

1. Identify three or four useful operations and their required permissions.
2. Draw how the host, model provider, MCP client, and server interact.
3. Implement one operation using a runnable sample's actual SDK pattern.
4. Add a prompt that describes how to use it without granting extra authority.
5. Test successful execution, invalid input, denial, and a repeated request.
6. Decide which state needs an explicit handle, expiry, or operation key.

## Check your understanding

1. What is the difference between a tool, a resource, and a prompt?
2. Why does schema validation alone not authorize a tool call?
3. What must a client do with a pagination cursor?

**Check:** A tool performs an operation, a resource supplies context, and a
prompt supplies reusable messages. Authorization separately decides whether
the caller may perform the operation. Pass the cursor back unchanged until
the server returns no next cursor.

## Summary and next steps

You've traced a local MCP operation and considered what changes at a network
boundary. Continue with [pagination](pagination/README.md) and
[caching](caching/README.md) for focused optional exercises, then apply what
you've learned in
[best practices](../08-BestPractices/README.md) and
[case studies](../09-CaseStudy/README.md). For a deeper optional branch, see
[advanced topics](../05-AdvancedTopics/README.md).

**Previous lesson:** [Deploying MCP servers](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->