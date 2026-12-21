# Deploy MCP servers

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time to plan:** 60–120 minutes, setup no dey inside
and provisioning. **Wetin you need sabi before:** [Testing](../08-testing/README.md) and di
security stage wey dem describe for [di learning path](../README.md#your-learning-path).

**Journey:** [Previous: Testing](../08-testing/README.md) |
[Next: Practical implementation](../../04-PracticalImplementation/README.md).

Package one current MCP server before you choose hosting platform. To package am
and upgrade no dey enough: clients wey you deploy must use modern discovery and
send request metadata and HTTP routing headers for every call.

## Wetin you go learn

- Choose between local subprocess and network service.
- Package one current server wey dey checked in inside container.
- Identify authorization and network controls wey you need before cloud deployment.

## Local subprocesses

One stdio host dey start di server by itself. Build di
[TypeScript first server](../01-first-server/solution/typescript/README.md)
with Node.js 26.14.0 LTS:
Run dese commands from `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Set di host make e launch `node` with di absolute path to `build/index.js`.
Use host wey dey support `2026-07-28`; custom clients must pin dat revision.
No put startup diagnostics for stdout.

## Local HTTP containers

Use di checked-in [Java calculator](../samples/java/calculator/README.md),
wey dey implement modern MCP instead of one unrelated old weather server.
E Dockerfile dey build on Java 25 with Maven 3.9.16.

From `03-GettingStarted/samples/java/calculator`, run:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Di address override dey allow di service to receive traffic **inside di container**.
Di host port go remain loopback-only. No change di host port binding to
`0.0.0.0` or publish am to internet: dis local calculator no be
authenticated remote service.

Connect Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modern Streamable HTTP dey use self-contained POST requests, no be `/sse`,
`initialize`, session IDs, or one standalone GET notification stream. Di SDK
dey set `MCP-Protocol-Version`, `Mcp-Method`, and, for named operations,
`Mcp-Name`, to match di JSON-RPC body.

## Cloud deployment

Container services, Kubernetes, and suitable serverless platforms fit host
di same protocol. Before you expose dis local example, implement and verify:

1. HTTPS and authorization wey follow di
   [current authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Exact trusted Host and Origin policies for di endpoint wey you deploy.
1. Secret storage, token audience validation, and authorization for every operation.
1. Request limits, cancellation, timeouts, health probes, and stderr or telemetry logging.
1. Shared durable storage for explicit application handles when you need am, with
   caller binding, expiry, and authorization for each operation.

No use protocol sessions as identity or authorization. Set di
client for di deployed `/mcp` endpoint and verify discovery, every exposed
tool, rejection of routing headers, and unsupported-version error `-32022`.

**Wetin validation cover:** local Java protocol tests wey no need cloud resources.
Docker image building, platform provisioning, public ingress, and live cloud
authorization still need make you check am for your environment.
Dis exercise no include cloud deployment or creation of resources wey cost money.

## How to troubleshoot

If di local container no fit start, check Docker output and whether port
8080 don already dey use. If Inspector no fit connect, check say di container
dey run and say di host port dey bind to loopback.

## Check wetin you don understand

1. Why di container example dey bind di host port to `127.0.0.1`?
2. MCP protocol session na authentication method?

Di loopback binding dey limit access from other hosts. Protocol sessions no be
authentication method; apply authorization to every operation instead.

## Summary

Run local servers with limited exposure, and verify transport and authorization
controls before you deploy server for remote access.

## Extra resources

- [Azure Container Apps overview](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP transport requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Wetin next

Continue go [practical implementation](../../04-PracticalImplementation/README.md).
If you want learn more, explore [advanced server topics](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->