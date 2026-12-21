# Learn about signed JWT claims for TypeScript

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis local exercise dey sign and verify one JSON Web Token (JWT) wey use one fixed
teaching secret. E no start MCP server or implement OAuth. No use
di secret or tokens wey e generate for real authentication.

## Wetin you go learn

Sign one JWT and check the claims wey verification return.

## Wetin you need before you start

Use Node.js 26.14.0 LTS and read the
[authentication lesson](../../../README.md) first. From dis directory,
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

The output get one generated token and decoded claims. The issued and expiry
times fit change. If verification fail, check the error wey the program print; no
share real credentials or tokens when you dey ask for help.

## Concepts

One JWT carry claims, like subject and expiry. Its signature dey help detect
changes to those claims; signing one token no implement OAuth login.

## Check wetin you understand

You suppose use this lab fixed secret for real authentication? No. Na
only teaching value.

## Summary

The example dey sign and verify one teaching token with shared secret.

## Wetin next

Explore the [local JWT authorization solution](../../../solution/typescript/README.md),
wey dey use generated secret and check authorization scope.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->