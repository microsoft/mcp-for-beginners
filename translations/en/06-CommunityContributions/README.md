# Community and contributions

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 20–40 minutes, excluding setup.
The optional [CSV hands-on exercise](samples/python/README.md) takes an
estimated 45–90 minutes, excluding setup.

**Before you start:** Complete the [Module 05 advanced topics](../05-AdvancedTopics/README.md),
or review its lessons as needed. You should know how an MCP client calls a
server's tool and be comfortable reading Python functions and JSON. For the
optional exercise, you also need a terminal and Python; the sample README
provides setup instructions.

[![How to contribute to MCP: tools, docs, code, and more](../../../translated_images/en/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Select the image to watch the lesson. Use the versioned source below when
the video shows older SDK syntax or contribution procedures.

## Overview

Contribute to the Model Context Protocol (MCP) through documentation, issue
reports, software development kit (SDK) fixes, and independently maintained
servers. This lesson pairs community guidance with a runnable tool for
comma-separated values (CSV), a text format for tabular data.

An SDK is a library that helps you implement the protocol. The sample uses
Python SDK `mcp==2.3.0` and CPython `3.13.17`. Its package version and the
protocol revision are different identifiers.

## Learning objectives

By the end of this lesson, you'll be able to:

- Find the appropriate MCP community and contribution channel.
- Distinguish specification changes from SDK and server contributions.
- Run and explore a custom MCP tool.
- Prepare a focused contribution with reproducible evidence.
- Explain how to share a server without inventing a protocol-level package API.

## The MCP community ecosystem

Protocol maintainers, SDK maintainers, server authors, integration providers,
and users contribute in different repositories. Start with the project's
contribution guide rather than assuming a single process applies everywhere.
An **issue** describes a problem or proposal; a **pull request (PR)** proposes
a specific change for others to review. A server exposes operations called
**tools**, and a client requests those operations on behalf of its host.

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

A **schema** describes the structure of data. A **regression test** catches a
previously observed problem if it returns.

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
Use its `.nvmrc` (Node version) and lockfile (dependency versions), not the
runtime requirements of an unrelated SDK. The script names below were checked against
[`package.json` at `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Task | Upstream script |
| --- | --- |
| Validate TypeScript schema source | `npm run check:schema:ts` |
| Regenerate schema artifacts | `npm run generate:schema` |
| Check documentation | `npm run check:docs` |
| Format source and documentation | `npm run format` |
| Preview documentation | `npm run serve:docs` |

The local CSV exercise doesn't run these upstream commands. Some require a
POSIX-compatible shell, such as Bash; consult the upstream guide for your
environment. Don't manually edit generated schema artifacts.

## Contribution exercise: a local CSV server

An MCP tool is an operation exposed by a server, not a subclass from a
protocol-defined "standard library." This curriculum-authored sample uses
the official Python SDK's `MCPServer` and `@mcp.tool()` APIs.

Open the [runnable sample and setup instructions](samples/python/README.md).
The exercise is optional: you can read the contribution guidance and continue
to Module 07 without installing anything. It communicates over standard
input and output (stdio), a local process-to-process channel.
The complete sources are:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): summarize CSV, filter rows by a
  literal substring, or convert rows to JSON-compatible records.
- [Client](../../../06-CommunityContributions/samples/python/client.py): launch the server over stdio, send
  discovery, list its tool, and exercise each operation.
- [Tests](../../../06-CommunityContributions/samples/python/test_csv_server.py): verify CSV behavior, bounded
  inputs, visible failures, and actual protocol requests.

The exercise accepts CSV text only. It doesn't fetch URLs, read local files,
load models, or require pandas. Input is limited to 16,384 bytes of UTF-8
(a character encoding), 100 data rows, and 32 columns. It rejects
duplicate or blank headers and inconsistent row widths. CSV values remain
strings: conversion doesn't infer
numeric types, execute formulas, or modify files.

### Contribute a bug fix

Suppose a CSV filter incorrectly treats a user's search value as a regular
expression. A literal `.` would then match almost every row instead of a
period. The sample's
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) captures the intended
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

The sample client requests `server/discover` to ask the server which protocol
versions and capabilities it supports. It validates the reply and selects the
target revision. The pinned Python client can otherwise use a locally created
discovery result, so the explicit request checks the actual server. It then
lists the tool and makes real stdio calls.

The SDK generates and validates the tool's input schema (a description of
accepted arguments) from its annotated function signature. Application
validation still enforces UTF-8 byte and row limits.
Invalid CSV returns an error tool result, not fabricated data or a successful
empty response. Tests also check rejection of an unsupported protocol revision.

## Creating and sharing MCP servers

### Use an official SDK

The [SDK overview](https://modelcontextprotocol.io/docs/sdk) links language
implementations and their support levels. For another language, start with
its current examples and package manifests rather than translating Python
class names into guessed APIs.

This module's runnable example is Python. For another language, follow its
SDK contribution guide and verify the chosen release before publishing.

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

This exercise doesn't publish a package, submit a registry listing, or deploy
a remote service. Publishing requires your own package identity, credentials,
and release review. Never put credentials in source or logs.

### Use the existing MCP Registry

The [official MCP Registry](https://modelcontextprotocol.io/registry/about)
already provides server metadata discovery. It points to packages or remote
servers; it isn't a package host or a registry of individual tool calls.
It is currently documented as a preview, so check the current schema and
[publishing guide](https://modelcontextprotocol.io/registry/quickstart)
before submitting metadata.

For a community project, consider improving documentation or building a
read-only directory based on its documented API. Don't mistake an in-memory
CRUD demo for a production registry. Publishing and deletion require identity
verification, authorization, durable storage, abuse controls, and an
operational owner. A registry listing doesn't replace a server review.

### Lab: discover is not the same as trust

[Discover is not the same as trust](discover-vs-trust/README.md) (45-60 min,
plus a 15-minute optional elective) compares a Registry listing, a Server
Card, `server/discover`, and `tools/list`. You validate a local `server.json`
against a pinned schema and its package metadata, pin tool definitions so a
changed description needs fresh approval, and keep discovery separate from
permission. The [extensions comparison](discover-vs-trust/extensions-comparison.md)
labels Skills, Server Cards, and Events with their published lifecycle stage.
Nothing is published to a real registry.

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

## Check your understanding

1. A server returns the wrong rows for a literal filter. Where would you report
   the issue, and what evidence would help a maintainer reproduce it?
2. Why isn't a registry listing proof that a server is safe to run?
3. Why does the sample explicitly request `server/discover`?

<details>
<summary>Suggested answers</summary>

1. Use that server's issue tracker and include its version, a small non-sensitive
   input, the expected result, the actual result, and reproduction steps.
2. A listing describes a server; it doesn't independently validate its code,
   permissions, maintenance, or compatibility.
3. The request checks the actual server's advertised versions and capabilities,
   instead of relying on the client's locally created discovery result.

</details>

For practice, run the [optional CSV exercise](samples/python/README.md), then
try the enhancement in [Extend the tool](#extend-the-tool). If you share a
change, follow the target project's contribution policy.

## Additional resources

- [Python SDK `v2.3.0` source](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK contribution guide](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP community projects](https://github.com/topics/model-context-protocol)

## What's next

Previous: [Advanced topics](../05-AdvancedTopics/README.md) |
Optional practice: [Local CSV example](samples/python/README.md) |
Next: [Lessons from early adoption](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->