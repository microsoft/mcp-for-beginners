# Deployment strategies

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
This stage packages the [shared local app](../solution/README.md), then
defines a separate remote-deployment acceptance exercise.
Allow 45–90 minutes, excluding setup and provisioning. Read
[testing](../08-Testing/README.md) first. Building the optional image needs
Docker; real database access needs lab 04. Remote deployment is a design
exercise requiring additional implementation and approved Azure resources.

## Learning objectives

- Package the server with a multi-stage container build.
- Plan Azure Container Apps deployment with secure networking.
- Configure PostgreSQL availability and recovery.
- Design deployment pipelines and promotion gates.
- Scale from measured resource limits.
- Monitor deployments and practice rollback.

## Package the stdio app

Read [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) and
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). The build uses CPython 3.13.17,
installs pinned direct dependencies in a build-stage virtual environment,
and copies only runtime source to a non-root final image. It excludes `.env`,
test files, caches, and the local virtual environment.

From `solution`, on a machine where you chose to install Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

The second command is a stdio process waiting for an MCP client. It doesn't
publish a port or create an HTTP service. Have a compatible host launch
`docker run --rm --interactive` with environment forwarding, or feed it requests
through a test client. Don't use a pseudo-TTY, which can corrupt stdio framing.

The database route must be reachable **from the container**; container
`localhost` isn't the host's PostgreSQL listener. Use an approved private
connection and proper TLS configuration. Don't expose a shared database on
all interfaces just to make the example connect.

The sales/schema/health tools don't need provider credentials. Container
search additionally needs an approved noninteractive Entra credential or a
managed identity on a suitable host. A developer's host-side Azure CLI login
doesn't automatically exist in the image. Never bake credentials into layers.

Build, run, and scan the container in your environment. A syntactically valid
Dockerfile isn't proof that the base image, binary wheels, or container network
work on every platform.

## Design a remote Container Apps deployment

Azure Container Apps expects an ingress/listener workload; a stdio process
isn't a network server. Don't deploy this image behind public ingress and
call it a working MCP endpoint. **Ingress** is the route by which network
requests enter a service; a **listener** accepts those requests on a port.

For the remote extension exercise, first implement and test the
[HTTP authorization boundary](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Use the official SDK's current stateless Streamable HTTP app with request-scoped
identity. Keep authorization metadata public as required, protect tool routes,
and validate Host/Origin at the appropriate layer. Don't use connection
affinity, a session cookie, or an instance-global tenant to carry authority.

Using approved Azure tooling and a reviewed infrastructure template:

1. Select the intended subscription/resource group, region, private network,
   registry, and budget. Review the proposed changes before creating resources.
1. Build/scan an image for the authenticated HTTP extension; record its immutable
   digest, dependency resolution, source revision, and protocol evidence.
1. Provision PostgreSQL Flexible Server using private connectivity and TLS,
   enable an approved pgvector extension version, and separate provisioning,
   ingestion, and read-only runtime identities.
1. Configure managed identity for Azure OpenAI access and secret references for
   any remaining credentials. Don't store connection strings in source control.
1. Configure the Container Apps listener/target port, explicit ingress policy,
   request timeouts, resource limits, and authorization-server metadata.
1. Deploy to a restricted staging environment and execute protocol, token,
   Origin/Host, tenant-isolation, cancellation, and dependency-failure tests.
1. Promote only after those checks pass; retain the previous image/configuration
   for rollback. Remove unused exercise resources using the approved process.

These are operator-guided tasks, not executed provisioning commands or a
production-ready infrastructure template. No Azure resource or billable
deployment is created by the default lab tests.

## Bound scaling and availability

Size total potential connections as **replica count times pool maximum**,
leaving headroom for administration, migrations, and ingestion. Scale based
on measured concurrent work, pool wait, latency, and provider quota, not CPU
count alone. Avoid retry storms after provider throttling or database failover.

Enable the organization's required PostgreSQL high availability (HA),
point-in-time recovery,
maintenance window, and backup retention. Test restore and failover against
the actual service tier; HA availability isn't a guarantee of application
correctness. Read-only application transactions still need safe retry and
cancellation policies.

## Define a deployment pipeline

Use CI to install/test the app, parse SQL/configuration, build and scan the
image, and publish an immutable artifact. Keep deployment in a protected stage
with explicit environment approval, scoped identity, and rollback criteria.
Don't pass protected secrets to jobs running untrusted code.

After deployment, monitor tool error rate, p95 latency, database pool wait,
provider throttling, and store-isolation denials. Verify the protocol revision
again at the actual ingress; a local SDK test doesn't prove gateway behavior.

## Exercise

Write an acceptance record for a staging deployment: source revision, image
digest, service settings, auth issuer/audience/scopes, database role, replica
and connection limits, executed negative tests, restore evidence, and rollback
owner. Don't describe the deployment as production-ready until the required
checks have been completed.

Check your understanding: the supplied image speaks stdio and has no HTTP
listener. A public ingress alone can't turn it into an authenticated MCP server.

## Elective: run the same call on two real replicas

[Run the same call on two real replicas](two-replicas/README.md) (45-60 min)
starts two separate server processes behind a round-robin proxy with one
shared store. You recycle a replica mid-sequence, retry safely with an
operation key, follow one W3C trace across both replicas, and turn measured
counts into cost inputs. The Azure Container Apps template is optional and
budget-capped; the assessed checks run locally.

## What you learned

Packaging, network serving, authentication, and cloud operations are different
tasks. [Previous: VS Code integration](../09-VS-Code/README.md) |
[Next: monitoring](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->