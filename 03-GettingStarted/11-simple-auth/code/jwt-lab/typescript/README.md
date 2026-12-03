# Learn signed JWT claims in TypeScript

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This local exercise signs and verifies a JSON Web Token (JWT) using a fixed
teaching secret. It doesn't start an MCP server or implement OAuth. Don't use
the secret or generated tokens for real authentication.

Use Node.js 26.14.0 LTS. From this directory, install the locked dependencies:

```sh
npm ci
```

## Run code

```sh
npm run build
```

```sh
npm start
```

The output contains a generated token and decoded claims. The issued and expiry
times vary. If verification fails, check the error printed by the program; don't
share real credentials or tokens when asking for help.

Next, explore the [local JWT authorization solution](../../../solution/typescript/README.md),
which uses a generated secret and checks authorization scope.

## Check your understanding

Should you use this lab's fixed secret for real authentication? No. It's
only a teaching value.
