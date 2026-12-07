# Deploying MCP servers

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Planning estimate:** 60–120 minutes, excluding setup
and provisioning. **Prerequisite:** [Testing](../08-testing/README.md) and the
security stage described in [the learning path](../README.md#your-learning-path).

**Journey:** [Previous: Testing](../08-testing/README.md) |
[Next: Practical implementation](../../04-PracticalImplementation/README.md).

Package a current MCP server before choosing a hosting platform. A package
upgrade alone isn't enough: deployed clients must use modern discovery and
send request metadata and HTTP routing headers on every call.

## Learning objectives

- Choose between a local subprocess and a network service.
- Package a checked-in current server in a container.
- Identify the authorization and network controls needed before cloud deployment.

## Local subprocesses

A stdio host starts the server itself. Build the
[TypeScript first server](../01-first-server/solution/typescript/README.md)
with Node.js 26.14.0 LTS:
Run these commands from `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configure the host to launch `node` with the absolute path to `build/index.js`.
Use a host supporting `2026-07-28`; custom clients must pin that revision.
Don't put startup diagnostics on stdout.

## Local HTTP containers

Use the checked-in [Java calculator](../samples/java/calculator/README.md),
which implements modern MCP rather than an unrelated legacy weather server.
Its Dockerfile builds on Java 25 with Maven 3.9.16.

From `03-GettingStarted/samples/java/calculator`, run:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

The address override lets the service receive traffic **inside the container**.
The host port remains loopback-only. Don't change the host port binding to
`0.0.0.0` or publish it to the internet: this local calculator isn't an
authenticated remote service.

Connect Inspector 2.17.0:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modern Streamable HTTP uses self-contained POST requests, not `/sse`,
`initialize`, session IDs, or a standalone GET notification stream. The SDK
sets `MCP-Protocol-Version`, `Mcp-Method`, and, for named operations,
`Mcp-Name`, consistently with the JSON-RPC body.

## Cloud deployment

Container services, Kubernetes, and suitable serverless platforms can host
the same protocol. Before exposing this local example, implement and verify:

1. HTTPS and authorization following the
   [current authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Exact trusted Host and Origin policies for the deployed endpoint.
1. Secret storage, token audience validation, and authorization on every operation.
1. Request limits, cancellation, timeouts, health probes, and stderr or telemetry logging.
1. Shared durable storage for explicit application handles when needed, with
   caller binding, expiry, and per-operation authorization.

Don't use protocol sessions as identity or authorization. Configure the
client for the deployed `/mcp` endpoint and verify discovery, every exposed
tool, routing-header rejection, and unsupported-version error `-32022`.

**Validation limits:** local Java protocol tests run without cloud resources.
Docker image building, platform provisioning, public ingress, and live cloud
authorization still need to be checked in your environment.
No cloud deployment or billable resource creation is part of this exercise.

## Troubleshooting

If the local container can't start, check Docker's output and whether port
8080 is already in use. If Inspector can't connect, check that the container
is running and that the host port is bound to loopback.

## Check your understanding

1. Why does the container example bind the host port to `127.0.0.1`?
2. Is an MCP protocol session an authentication mechanism?

The loopback binding limits access from other hosts. Protocol sessions aren't
an authentication mechanism; apply authorization to every operation instead.

## Summary

Run local servers with limited exposure, and verify transport and authorization
controls before deploying a server for remote access.

## Additional resources

- [Azure Container Apps overview](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP transport requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## What's next

Continue to [practical implementation](../../04-PracticalImplementation/README.md).
For an optional deeper dive, explore [advanced server topics](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->