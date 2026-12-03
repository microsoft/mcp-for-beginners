# Practical implementation

[![Build, test, and deploy MCP applications](../images/video-thumbnails/05.png)](https://youtu.be/vCN9-mKBDfQ)

Use the versioned source below when the video shows older SDK syntax.

This chapter turns MCP concepts into working tools, resources, prompts, and
clients. Start with a local example, exercise its protocol behavior, then
consider the additional controls required for a remote deployment.

**Protocol target, checked 2026-12-03:** MCP `2026-07-28`.

## Learning objectives

By the end of this lesson, you'll be able to:

- Implement MCP features with an official SDK.
- Debug and test actual client-server interactions.
- Build reusable tools, resources, and prompts.
- Design a workflow that composes several tools.
- Explain pagination, failure handling, and remote deployment boundaries.

## Choose a runnable sample

| Sample | SDK target | Runtime target | Focus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.0` | .NET SDK `10.0.404` | HTTP server and local Aspire orchestration |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring integration and provider boundaries |
| [JavaScript](samples/javascript/README.md) | Modular server/client `2.4.0` | Node.js `26.14.0` | Completion tool, resource template, events |
| [TypeScript](samples/typescript/README.md) | Modular server/client `2.4.0` | Node.js `26.14.0` | Typed counterpart and shared protocol tests |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tools, resources, prompts, complete client |
| [Pagination](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Bounded catalog pages and validated cursors |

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

The sample suites exercise actual SDK clients and real subprocess or
loopback HTTP transports. Raw-message checks cover details an Inspector view
can normalize away, including result types and cache metadata.

The Node shared suite installs both language variants, builds TypeScript,
and runs once from JavaScript. The Python suite also launches both pagination
programs. Follow their READMEs for exact commands.

Keep logs off stdout for stdio servers. Diagnose a failure before retrying;
retrying a write without an application operation key and reconciliation can
repeat its side effect. For larger listings, follow the
[pagination exercise](pagination/README.md).

## Inspector CLI setup

Validation used Inspector `2.17.0` built from official source commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Published npm version metadata
returned `404` during this validation, so a successful published-package
installation isn't claimed. Don't silently substitute an older Inspector.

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

This builds the CLI, not the interactive web application. CLI operation
success doesn't prove the upstream tool dependency tree is free of
vulnerabilities. Audit that separate tool installation before using private
content; don't treat a failed advisory request as a clean audit.

## Secure a remote deployment

Local stdio examples rely on trusted process launch. Moving one behind a
network listener doesn't automatically add authentication or authorization.
For Streamable HTTP, every request needs matching `Mcp-Method` and, where
required, `Mcp-Name` headers. A gateway must preserve the body and required
metadata, validate or forward the appropriate authentication challenge, and
not reintroduce the removed session-ID or legacy `/sse` flow.

Azure API Management can add policy enforcement, rate limiting, and
observability, but it doesn't replace the backend's resource-audience
validation and per-operation authorization. Don't pass a token intended for
another resource straight through to a downstream service. Redact credentials
and sensitive request bodies from logs.

Use this deployment exercise after the local sample passes:

1. Select the HTTP sample and document its actual port, endpoint, and runtime.
2. Package the current source, not a legacy external template assumed to be
   protocol-compatible. Keep secrets in the platform's secret store.
3. Configure HTTPS, the authorization server, resource audience, least-privilege
   scopes, and backend validation before opening public access.
4. Configure gateway request/header handling and bounded request sizes,
   execution time, and rates.
5. From a real SDK client, verify discovery and a permitted operation through
   the gateway. Also verify missing tokens, wrong audiences, insufficient
   permissions, and conflicting method/name headers fail.
6. Exercise cleanup, credential rotation, and observability without logging
   tokens or raw private content.

**UNVERIFIED:** This chapter's local execution evidence doesn't establish an
Azure deployment, production identity-provider integration, gateway policy,
or interactive editor/Inspector UI result. Provisioning resources can incur
cost and requires separate operator approval and acceptance evidence.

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

Next: [Advanced topics](../05-AdvancedTopics/README.md).
