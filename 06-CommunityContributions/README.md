# Community and contributions

[![How to contribute to MCP: tools, docs, code, and more](../images/video-thumbnails/07.png)](https://youtu.be/v1pvCYAWpRE)

Select the image to watch the lesson. Use the versioned source below when
the video shows older SDK syntax or contribution procedures.

## Overview

Contribute to the Model Context Protocol (MCP) through documentation, issue
reports, SDK fixes, and independently maintained servers. This lesson pairs
community guidance with a runnable, local CSV tool contribution.

**Checked 2026-12-03:** the sample targets MCP `2026-07-28`, Python SDK
`mcp==2.3.0`, and CPython `3.13.17`. SDK package versions and protocol revisions
are different identifiers. These targets don't imply compatibility with every
host, SDK, or community server.

## Learning objectives

By the end of this lesson, you'll be able to:

- Find the appropriate MCP community and contribution channel.
- Distinguish specification changes from SDK and server contributions.
- Create, test, and document a custom MCP tool.
- Prepare a focused contribution with reproducible evidence.
- Explain how to share a server without inventing a protocol-level package API.

## The MCP community ecosystem

Protocol maintainers, SDK maintainers, server authors, integration providers,
and users contribute in different repositories. Start with the project's
contribution guide rather than assuming a single process applies everywhere.

### Official channels and resources

- [MCP GitHub organization](https://github.com/modelcontextprotocol)
- [MCP documentation](https://modelcontextprotocol.io/)
- [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP communication channels](https://modelcontextprotocol.io/community/communication)
- [Working and interest groups](https://modelcontextprotocol.io/community/working-interest-groups)
- [Reference servers](https://github.com/modelcontextprotocol/servers)
- [Official SDK overview](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Community resources

Community-maintained directories such as
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) and
[PulseMCP](https://www.pulsemcp.com/) help you discover projects. They aren't
evidence that a server is safe, maintained, or compatible with your host.
Review its source, release history, requested permissions, and test evidence.
Use the official communication page to find current discussion channels
instead of relying on an unverified invitation or tag.

## Contributing to MCP

### Choose the right contribution

| Contribution | Evidence to include |
| --- | --- |
| Specification or schema | Problem, revision, group discussion, prototype |
| SDK bug fix | Exact release, reproduction, failing regression test |
| Documentation | Source-backed correction, links, runnable examples |
| New tool or server | Versions, schemas, bounds, tests, installation |
| Community support | Reproduction details without private data |

Use the specification contribution guide for protocol changes, the affected
SDK's issue tracker for SDK bugs, and the documentation repository's guide
for documentation fixes. New servers can live in their own repositories.

Documentation, issue triage, testing, mentoring, and accessibility improvements
are valuable contributions too. Follow each repository's code of conduct,
license, contribution requirements, and policy for disclosing AI assistance.

### Specification contribution process

The [official contribution guide](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
requires concrete implementation evidence and directs proposals through the
[Specification Enhancement Proposal (SEP) process](https://modelcontextprotocol.io/community/sep-guidelines).
Discuss a proposal with the relevant working group before drafting it, and
obtain sponsorship before marking a SEP pull request ready for review.

At the checked date, only members of the `modelcontextprotocol` GitHub
organization can open pull requests to the specification repository.
Nonmembers should use its issue templates or working groups to have a change
considered. This restriction isn't a blanket rule for SDKs or independent
server repositories; read their own guides.

### Set up the target repository

For specification work, follow the current
[setup instructions](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Use its `.nvmrc` and lockfile, not the runtime requirements of an unrelated
SDK. The following script names were checked against
[`package.json` at `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Task | Upstream script |
| --- | --- |
| Validate TypeScript schema source | `npm run check:schema:ts` |
| Regenerate schema artifacts | `npm run generate:schema` |
| Check documentation | `npm run check:docs` |
| Format source and documentation | `npm run format` |
| Preview documentation | `npm run serve:docs` |

These are source-verified upstream commands, **UNVERIFIED** as executions in
this lesson: the specification project's dependency installation, schema
generation, and preview server aren't run by the local CSV tests. Some
upstream scripts require a POSIX-compatible shell; consult the upstream guide
for your environment. Don't manually edit generated schema artifacts.

## Contribution exercise: a local CSV server

An MCP tool is an operation exposed by a server, not a subclass from a
protocol-defined "standard library." This curriculum-authored sample uses
the official Python SDK's `MCPServer` and `@mcp.tool()` APIs.

Open the [runnable sample and setup instructions](samples/python/README.md).
The complete sources are:

- [Server](samples/python/csv_server.py): summarize CSV, filter rows by a
  literal substring, or convert rows to JSON-compatible records.
- [Client](samples/python/client.py): launch the server over stdio, send
  discovery, list its tool, and exercise each operation.
- [Tests](samples/python/test_csv_server.py): verify CSV behavior, bounded
  inputs, visible failures, and actual protocol requests.

The exercise accepts CSV text only. It doesn't fetch URLs, read local files,
load models, or require pandas. Input is limited to 16,384 UTF-8 bytes,
100 data rows, and 32 columns. It rejects duplicate or blank headers and
inconsistent row widths. CSV values remain strings: conversion doesn't infer
numeric types, execute formulas, or modify files.

### Contribute a bug fix

Suppose a CSV filter incorrectly treats a user's search value as a regular
expression. A literal `.` would then match almost every row instead of a
period. The sample's
[`test_literal_filter`](samples/python/test_csv_server.py) captures the intended
behavior with a real tool call. This is a curriculum exercise, not a claim
that an official SDK contains that bug.

For a contribution to an existing project:

1. Reproduce the reported behavior against an exact release.
2. Add a focused regression test that fails before the fix.
3. Make the smallest correction and run the project's prescribed checks.
4. Describe the cause, expected behavior, and observed results in your PR.

### Extend the tool

Choose one enhancement, such as selecting a subset of columns. Define the
input/output contract, preserve the existing bounds, reject unknown columns,
and add a real client test before changing the implementation. Don't return
a success message for an operation that hasn't been implemented.

The server already implements summary, filtering, and conversion. A transform
operation is intentionally not advertised; adding one is an extension task,
not an unfinished path hidden behind a successful response.

### Understand current protocol behavior

MCP `2026-07-28` carries version, identity, and capabilities on each request;
it doesn't use an initialization handshake or an MCP session ID. See
[versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

The sample client pins that revision and explicitly sends `server/discover`,
validates the typed result, checks the offered versions, and adopts the
result. This matters because the pinned Python client can otherwise seed a
synthetic discovery cache. Listing the tool and making real stdio calls then
checks the actual server rather than merely testing a local function.

The SDK generates and validates the tool's input schema from its annotated
signature. Application validation still enforces UTF-8 byte and row limits.
Invalid CSV returns an error tool result, not fabricated data or a successful
empty response. Tests also check rejection of an unsupported protocol revision.

## Creating and sharing MCP servers

### Use an official SDK

The [SDK overview](https://modelcontextprotocol.io/docs/sdk) links language
implementations and their support levels. For another language, start with
its current examples and package manifests rather than translating Python
class names into guessed APIs.

This lesson implements and tests only the linked Python sample. C#, Java,
TypeScript, and third-party frameworks aren't additional runnable examples
in this module. Their compatibility is **UNVERIFIED** by this module's tests.
Follow the corresponding SDK contribution guide and verify a chosen release
before publishing a language-specific package.

### Share code and installation instructions

Share a server repository with a license, pinned dependencies, executable
source, tests, and a README. Document its transport, supported protocol
revisions, input/output schemas, error cases, permissions, and resource limits.
Distinguish a local stdio process from a remote service.

If distributing a Python package, follow the
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Use its current `pyproject.toml` workflow and test installation of the built
artifact in a clean environment. Don't assume that importing a fictional
`mcp_tools` or `mcp_server` package implements the MCP SDK. The official SDK
dependency used here is `mcp`.

Package publication, registry submission, and hosted deployment are
**UNVERIFIED** in this lesson; the sample isn't published to PyPI or operated
as a remote service. Publishing requires your own package identity,
credentials, and release review. Never put credentials in source or logs.

### Use the existing MCP Registry

The [official MCP Registry](https://modelcontextprotocol.io/registry/about)
already provides server metadata discovery. It points to packages or remote
servers; it isn't a package host or a registry of individual tool calls.
It is currently documented as a preview, so check the current schema and
[publishing guide](https://modelcontextprotocol.io/registry/quickstart)
before submitting metadata.

For a community project, consider improving documentation or building a
read-only directory against its documented API. Don't mistake an in-memory
CRUD demo for a production registry. Publishing and deletion need identity
verification, authorization, durable storage, abuse controls, and an
operational owner. A registry listing doesn't replace a server review.

## Collaboration and sharing best practices

Keep pull requests focused and respond constructively to review. A useful
review checks:

- **Clarity:** can another contributor install and understand the sample?
- **Correctness:** do tests cover real protocol behavior and failure paths?
- **Compatibility:** are the SDK, runtime, and protocol revision explicit?
- **Permissions:** are data access, external calls, and side effects clear?
- **Completeness:** are dependencies, limitations, and commands documented?

Report security concerns privately through the target project's security
policy. Don't put undisclosed details, tokens, private CSV data, or sensitive
reproduction logs in a public issue or PR.

## Key takeaways

- Choose the right repository and follow its current contribution process.
- Use official SDK APIs and identify curriculum examples honestly.
- Test successful operations and failures over the real transport.
- Share reproducible evidence, not claims that unexecuted examples work.
- Separate package distribution, server discovery, and tool invocation.

## Exercise

1. Run the linked CSV sample and its tests.
2. Select one improvement or documentation correction.
3. Write a failing test, implement the change, and rerun the documented checks.
4. Prepare a focused PR with exact commands, results, and remaining limitations.
5. Submit it only where the project's contribution policy permits.

## Additional resources

- [Python SDK `v2.3.0` source](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK contribution guide](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP community projects](https://github.com/topics/model-context-protocol)

## What's next

Next: [Lessons from early adoption](../07-LessonsfromEarlyAdoption/README.md)
