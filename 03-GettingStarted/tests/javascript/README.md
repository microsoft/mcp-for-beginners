# JavaScript and TypeScript protocol checks

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use Node.js 26.14.0 LTS. The samples pin modular SDK server/client/core 2.4.0,
Node adapter 2.1.2, and MCP Apps extension 2.0.4 where used. No test-only
manifest is needed: the central runner resolves the first server's installed
SDK with `createRequire`.

## Install and build

Run `npm ci` in each directory below, relative to `03-GettingStarted`.
Then run `npm run build` in every directory except `samples/javascript`,
which uses `node --check index.js`.

```text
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
```

The `15-mcp-apps/code/typescript` launcher delegates to `my-app`; its
`npm run setup` installs the child. When installing the entire list, the
child's own `npm ci` already performs that step.

## Run focused tests

Run `npm test` in these six directories:

```text
03-llm-client/solution/typescript
10-advanced/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
```

Run the shared protocol suite **once**, from the repository root:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

The runner launches nine stdio targets, three MCP HTTP targets, and a
host/sandbox regression fixture. It uses
official SDK clients pinned to `2026-07-28`, discovery without downgrade,
and raw JSON-RPC requests. It exercises every exposed tool and resource,
resource templates and prompts where supported, repeated deterministic
lists, wire `resultType` and cache fields, unsupported-version error
`-32022`, and missing-resource error `-32602`.

The same suite transpiles and executes the actual standalone
`02-client/client_example_typescript.ts`, as well as running the built basic
client. Changes to that aggregate source must select this suite in CI.

HTTP checks cover routing headers, loopback Host and Origin guards,
authentication failures, JWT scope/user/issuer/audience/expiry rejection,
absence of protocol session headers, and no standalone GET stream.
The JWT exercise uses explicitly supplied filenames, not connection state.
The standalone JWT lab is a token-signing exercise, not an MCP server.

Focused LLM tests mock the provider endpoint while running the real MCP
server. No cloud credentials, deployment, or billable services are required.
Browser rendering, live provider calls, external editor integrations, and
container/cloud deployment require separate verification. The migration
also manually rendered the time-tool App in the real browser host; that
isn't a claim that every browser interaction is automated here.

## Inspector

Use Inspector 2.17.0 with `--protocol-era modern`. Validation used the
official source tag at commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. If a registry returns 404
for this version, build the
[official release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
instead of substituting an older package. SDK tests aren't Inspector runs.

Inspector's normalized output omits some wire metadata; raw protocol tests
verify that metadata independently.
