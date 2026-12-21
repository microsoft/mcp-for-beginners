# JavaScript and TypeScript protocol checks

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Wetin you go learn

Use dis optional, intermediate reference together wit
[Testing and debugging](../../08-testing/README.md).
E dey inside dat lesson 45–90 minutes estimate, setup no dey inside.
You go run di sample tests, den check whether di servers dey respond well
to real MCP client.

## Wetin you need know first

Complete di [TypeScript first server](../../01-first-server/solution/typescript/README.md).
If you wan refresh your mind about tools, resources and prompts, see
[Core concepts](../../../01-CoreConcepts/README.md).
Use Node.js 26.14.0 LTS and npm. Di commands wey dey below use Bash (Git Bash for
Windows) from di repository root. Read [Module 02](../../../02-Security/README.md)
before you work wit di authentication samples. Di tests no need real credentials.

## How di checks dey work

Each sample get e own dependencies. Di shared runner dey import SDK 2.4.0
from di first-server sample instead of installing another copy. Di Node
adapter na 2.1.2; samples wey dey use di MCP Apps extension pin 2.0.4.

## Step 1: Install and build

Install di exact packages wey dey each lockfile before you build. Di parent
[MCP Apps](../../15-mcp-apps/README.md) launcher dey build `my-app` too, so both of dem
need their packages first. Run dis block for Bash:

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

## Step 2: Test di individual samples

Run di samples own tests from di repository root:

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

## Step 3: Test di servers together

Run di shared protocol suite one time, from di repository root:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Look for zero failures for Node final test summary. If di runner report
say SDK package dey missing or `build/index.js`, check which sample di error
name. Finish both loops for step 1 before you run step 3 again.

Di runner dey launch nine servers wey dey use standard input and output (stdio),
three HTTP targets, and one test host for MCP Apps. E clients dey use di
`2026-07-28` revision witout falling back to older version. Dem dey discover
features, list and call tools, and read resources, templates and prompts
where e dey available. Other checks dey inspect di messages directly: for example,
if version no dey supported, e go return `-32022` and if resource dey missing, e go return `-32602`.

Di same suite dey transpile and run di actual standalone
`02-client/client_example_typescript.ts`, and e dey run di built basic
client too.

HTTP checks cover routing headers, local Host and Origin checks,
authentication failures, and di token checks from
[Simple authentication](../../11-simple-auth/README.md):
scope, user, issuer, audience and expiry. Dem also check say protocol session headers no dey
and verify say no standalone
GET stream dey.
Di JWT exercise dey use filenames wey person supply directly, no be connection state.
Di standalone JWT lab na token-signing exercise, no be MCP server.

Di model-client tests dey simulate di provider while dem dey run di real MCP
server. You no need cloud credentials, deployment, or services wey you go pay for.
Browser rendering, live provider calls, external editor integrations, and
container/cloud deployment need separate verification.

## Inspector

Use Inspector 2.18.0 wit `--protocol-era modern`. If registry return 404
for dis version, build di
[official release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
instead of using older package. SDK tests no be Inspector runs.

Inspector dey simplify di output wey e display. Di shared tests dey also check
fields wey dey inside di original protocol messages.

## Check wetin you don understand

If model-client test pass, e mean say your live provider don configure?
No. Dem dey simulate di model response; di client still dey call real local
MCP server.

## Summary and wetin to do next

Di focused tests dey check individual samples. Di shared suite dey check di
messages wey clients and servers dey exchange. Go back to
[Testing and debugging](../../08-testing/README.md) to plan your own test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->