# Learn signed JWT claims in TypeScript

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This local exercise signs and verifies a JSON Web Token (JWT) using a fixed
teaching secret. It doesn't start an MCP server or implement OAuth. Don't use
the secret or generated tokens for real authentication.

## What you'll learn

Sign a JWT and inspect the claims returned by verification.

## Prerequisites

Use Node.js 26.14.0 LTS and review the
[authentication lesson](../../../README.md) first. From this directory,
install the locked dependencies:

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

## Concepts

A JWT carries claims, such as a subject and expiry. Its signature helps detect
changes to those claims; signing a token doesn't implement OAuth login.

## Check your understanding

Should you use this lab's fixed secret for real authentication? No. It's
only a teaching value.

## Summary

The example signs and verifies a teaching token with a shared secret.

## What's next

Explore the [local JWT authorization solution](../../../solution/typescript/README.md),
which uses a generated secret and checks authorization scope.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->