# Ways to deploy

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Dis stage dey package di [shared local app](../solution/README.md), den
e define separate remote-deployment acceptance exercise.
Give am 45–90 minutes, no count setup and provisioning. Read
[testing](../08-Testing/README.md) first. To build di optional image, you need
Docker; real database access need lab 04. Remote deployment na design
exercise wey need extra implementation and approved Azure resources.

## Wetin you go learn

- Package di server wit multi-stage container build.
- Plan Azure Container Apps deployment wit secure networking.
- Configure PostgreSQL availability and recovery.
- Design deployment pipelines and promotion gates.
- Scale based on measured resource limits.
- Monitor deployments and practise rollback.

## Package di stdio app

Read [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) and
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Di build dey use CPython 3.13.17,
e install pinned direct dependencies inside virtual environment for di build stage,
and e copy only runtime source go inside final image wey no dey run as root. E no include `.env`,
test files, caches, and di local virtual environment.

From `solution`, for machine wey you choose to install Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Di second command na stdio process wey dey wait for MCP client. E no
publish any port or create HTTP service. Make compatible host launch am
`docker run --rm --interactive` wit environment forwarding, or send requests give am
through test client. No use pseudo-TTY, e fit spoil stdio framing.

Di database route gatz dey reachable **from di container**; container
`localhost` no be di host PostgreSQL listener. Use approved private
connection and correct TLS configuration. No expose shared database for
all interfaces just to make dis example connect.

Di sales/schema/health tools no need provider credentials. Container
search still need approved noninteractive Entra credential or
managed identity for suitable host. Azure CLI login for developer host
no dey automatically inside di image. No ever bake credentials inside layers.

Build, run, and scan di container for your environment. Dockerfile wey syntax correct
no prove say di base image, binary wheels, or container network
go work for every platform.

## Design remote Container Apps deployment

Azure Container Apps dey expect ingress/listener workload; stdio process
no be network server. No deploy dis image behind public ingress and
call am working MCP endpoint. **Ingress** na di route wey network
requests dey use to enter service; a **listener** dey accept those requests for one port.

For di remote extension exercise, first implement and test di
[HTTP authorization boundary](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Use di current stateless Streamable HTTP app from official SDK wit request-scoped
identity. Make authorization metadata public as required, protect tool routes,
and validate Host/Origin for di correct layer. No use connection
affinity, session cookie, or instance-global tenant to carry authority.

Use Azure tools wey get approval and infrastructure template wey people review:

1. Choose di subscription/resource group, region, private network,
   registry, and budget wey you intend to use. Review di proposed changes before you create resources.
1. Build/scan image for authenticated HTTP extension; record di immutable
   digest, dependency resolution, source revision, and protocol evidence.
1. Provision PostgreSQL Flexible Server wit private connectivity and TLS,
   enable approved pgvector extension version, and separate provisioning,
   ingestion, and read-only runtime identities.
1. Configure managed identity for Azure OpenAI access and secret references for
   any remaining credentials. No store connection strings for source control.
1. Configure di Container Apps listener/target port, clear ingress policy,
   request timeouts, resource limits, and authorization-server metadata.
1. Deploy am to restricted staging environment and run protocol, token,
   Origin/Host, tenant-isolation, cancellation, and dependency-failure tests.
1. Promote am only after dem checks pass; keep di previous image/configuration
   for rollback. Remove exercise resources wey you no dey use with approved process.

Na operator-guided tasks be dis, no be provisioning commands wey don run or
production-ready infrastructure template. Default lab tests no create Azure resource or billable
deployment.

## Set limits for scaling and availability

Size total possible connections as **replica count times pool maximum**,
and leave extra room for administration, migrations, and ingestion. Scale based
on measured concurrent work, pool wait, latency, and provider quota, no be CPU
count alone. Avoid retry storms after provider throttling or database failover.

Enable PostgreSQL high availability wey di organisation require (HA),
point-in-time recovery,
maintenance window, and backup retention. Test restore and failover against
di real service tier; HA availability no guarantee say application dey
correct. Read-only application transactions still need safe retry and
cancellation policies.

## Define deployment pipeline

Use CI to install/test di app, parse SQL/configuration, build and scan di
image, and publish immutable artifact. Keep deployment inside protected stage
wit clear environment approval, scoped identity, and rollback criteria.
No pass protected secrets to jobs wey dey run untrusted code.

After deployment, monitor tool error rate, p95 latency, database pool wait,
provider throttling, and store-isolation denials. Check protocol revision
again for di actual ingress; local SDK test no prove gateway behavior.

## Try am

Write acceptance record for staging deployment: source revision, image
digest, service settings, auth issuer/audience/scopes, database role, replica
and connection limits, negative tests wey you run, restore evidence, and rollback
owner. No describe di deployment as production-ready until all required
checks don finish.

Check wetin you understand: di supplied image dey speak stdio and e no get HTTP
listener. Public ingress by itself no fit turn am to authenticated MCP server.

## Optional: run di same call on two real replicas

[Run di same call on two real replicas](two-replicas/README.md) (45-60 min)
starts two separate server processes behind round-robin proxy wit one
shared store. You recycle one replica for middle of sequence, retry safely wit
operation key, follow one W3C trace across both replicas, and turn measured
counts to cost inputs. Azure Container Apps template na optional and
budget-capped; di assessed checks dey run locally.

## Wetin you don learn

Packaging, serving over network, authentication, and cloud operations na different
tasks. [Previous: VS Code integration](../09-VS-Code/README.md) |
[Next: monitoring](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->