# JavaScript and TypeScript protocol checks

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## What you'll learn

Use this optional, intermediate reference with
[Testing and debugging](../../08-testing/README.md).
It's part of that lesson's 45–90 minute estimate, excluding setup.
You'll run the sample tests, then check whether the servers respond correctly
to a real MCP client.

## Prerequisites

Complete the [TypeScript first server](../../01-first-server/solution/typescript/README.md).
For a refresher on tools, resources and prompts, see
[Core concepts](../../../01-CoreConcepts/README.md).
Use Node.js 26.14.0 LTS and npm. The commands below use Bash (Git Bash on
Windows) from the repository root. Read [Module 02](../../../02-Security/README.md)
before working with the authentication samples. The tests don't need real credentials.

## How the checks work

Each sample has its own dependencies. The shared runner imports SDK 2.4.0
from the first-server sample rather than installing another copy. The Node
adapter is 2.1.2; samples that use the MCP Apps extension pin 2.0.4.

## Step 1: Install and build

Install the exact packages in each lockfile before you build. The parent
[MCP Apps](../../15-mcp-apps/README.md) launcher builds `my-app` too, so both
need their packages first. Run this block in Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Step 2: Test the individual samples

Run the samples' own tests from the repository root:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Step 3: Test the servers together

Run the shared protocol suite once, from the repository root:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Look for zero failures in Node's final test summary. If the runner reports
a missing SDK package or `build/index.js`, check which sample the error
names. Finish both loops in step 1 before rerunning step 3.

The runner launches nine servers that use standard input and output (stdio),
three HTTP targets, and a test host for MCP Apps. Its clients use the
`2026-07-28` revision without falling back to an older version. They discover
features, list and call tools, and read resources, templates and prompts
where available. Other checks inspect the messages directly: for example,
an unsupported version returns `-32022` and a missing resource returns `-32602`.

The same suite transpiles and executes the actual standalone
`02-client/client_example_typescript.ts`, as well as running the built basic
client.

HTTP checks cover routing headers, local Host and Origin checks,
authentication failures, and the token checks from
[Simple authentication](../../11-simple-auth/README.md):
scope, user, issuer, audience and expiry. They also check the
absence of protocol session headers and verify that there's no standalone
GET stream.
The JWT exercise uses explicitly supplied filenames, not connection state.
The standalone JWT lab is a token-signing exercise, not an MCP server.

The model-client tests simulate the provider while running the real MCP
server. No cloud credentials, deployment, or billable services are required.
Browser rendering, live provider calls, external editor integrations, and
container/cloud deployment require separate verification.

## Inspector

Use Inspector 2.17.0 with `--protocol-era modern`. If a registry returns 404
for this version, build the
[official release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
instead of substituting an older package. SDK tests aren't Inspector runs.

Inspector simplifies the output it displays. The shared tests also check
fields in the original protocol messages.

## Check your understanding

Does a passing model-client test mean your live provider is configured?
No. The model response is simulated; the client still calls a real local
MCP server.

## Summary and next step

The focused tests check individual samples. The shared suite checks the
messages clients and servers exchange. Return to
[Testing and debugging](../../08-testing/README.md) to plan your own test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->