# Komyuniti and contributions

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 20–40 minutes, no count setup.
Di optional [CSV hands-on exercise](samples/python/README.md) go take
estimated 45–90 minutes, no count setup.

**Before you start:** Complete [Module 05 advanced topics](../05-AdvancedTopics/README.md),
or check di lessons as e need. You suppose sabi how MCP client dey call
server tool and dey comfortable to read Python functions and JSON. For di
optional exercise, you go also need terminal and Python; di sample README
get setup instructions.

[![How to contribute to MCP: tools, docs, code, and more](../../../translated_images/pcm/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Select di image to watch di lesson. Use di versioned source wey dey below when
di video show old SDK syntax or contribution procedures.

## Overview

Contribute to di Model Context Protocol (MCP) through documentation, issue
reports, software development kit (SDK) fixes, and servers wey people dey maintain independently
This lesson join community guidance with tool wey you fit run for
comma-separated values (CSV), na text format for tabular data.

SDK na library wey dey help you implement di protocol. Di sample dey use
Python SDK `mcp==2.3.0` and CPython `3.13.17`. E package version and di
protocol revision na different identifiers.

## Learning objectives

By di time you finish dis lesson, you go fit:

- Find di correct MCP community and contribution channel.
- Know di difference between specification changes and SDK or server contributions.
- Run and explore custom MCP tool.
- Prepare focused contribution wey get evidence wey person fit reproduce.
- Explain how to share server without inventing package API for protocol level.

## Di MCP community ecosystem

Protocol maintainers, SDK maintainers, server authors, integration providers,
and users dey contribute for different repositories. Start with di project
contribution guide instead of assuming say one process dey apply everywhere.
An **issue** dey describe problem or proposal; a **pull request (PR)** dey propose
one specific change make others review am. Server dey expose operations wey dem call
**tools**, and client dey request those operations for e host.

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

Directories wey community dey maintain, like
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) and
[PulseMCP](https://www.pulsemcp.com/) dey help you discover projects. Dem no be
proof say server dey safe, dem dey maintain am, or e dey compatible with your host.
Check e source, release history, permissions e dey request, and test evidence.
Use official communication page to find current discussion channels
instead of depending on invitation or tag wey nobody verify.

## Contributing to MCP

### Choose di correct contribution

A **schema** dey describe how data structure be. A **regression test** dey catch
problem wey don happen before if e come back.

| Contribution | Evidence wey you suppose include |
| --- | --- |
| Specification or schema | Problem, revision, group discussion, prototype |
| SDK bug fix | Exact release, reproduction, failing regression test |
| Documentation | Correction wey source back am, links, examples wey fit run |
| New tool or server | Versions, schemas, limits, tests, installation |
| Community support | Details to reproduce without private data |

Use specification contribution guide for protocol changes, di affected
SDK issue tracker for SDK bugs, and di documentation repository guide
for documentation fixes. New servers fit dey for their own repositories.

Documentation, issue triage, testing, mentoring, and accessibility improvements
na valuable contributions too. Follow each repository code of conduct,
license, contribution requirements, and policy for disclosing AI assistance.

### Specification contribution process

Di [official contribution guide](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
need concrete implementation evidence and dey direct proposals through di
[Specification Enhancement Proposal (SEP) process](https://modelcontextprotocol.io/community/sep-guidelines).
Discuss proposal with di relevant working group before you draft am, and
get sponsorship before you mark SEP pull request ready for review.

For di date wey we check am, na members of di `modelcontextprotocol` GitHub
organization fit open pull requests to specification repository.
People wey no be members suppose use e issue templates or working groups make dem consider
change. Dis restriction no be general rule for SDKs or independent
server repositories; read their own guides.

### Set up di target repository

For specification work, follow di current
[setup instructions](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Use e `.nvmrc` (Node version) and lockfile (dependency versions), no be di
runtime requirements of SDK wey no relate. Dem check di script names wey dey below against
[`package.json` at `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Task | Upstream script |
| --- | --- |
| Validate TypeScript schema source | `npm run check:schema:ts` |
| Regenerate schema artifacts | `npm run generate:schema` |
| Check documentation | `npm run check:docs` |
| Format source and documentation | `npm run format` |
| Preview documentation | `npm run serve:docs` |

Di local CSV exercise no dey run these upstream commands. Some need
POSIX-compatible shell, like Bash; check upstream guide for your
environment. No edit generated schema artifacts by hand.

## Contribution exercise: local CSV server

MCP tool na operation wey server dey expose, e no be subclass from
protocol-defined "standard library." Dis sample wey curriculum create dey use
official Python SDK e `MCPServer` and `@mcp.tool()` APIs.

Open [runnable sample and setup instructions](samples/python/README.md).
Di exercise na optional: you fit read contribution guidance and continue
go Module 07 without installing anything. E dey communicate through standard
input and output (stdio), local channel between processes.
Di complete sources na:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): summarize CSV, filter rows with
  literal substring, or turn rows to JSON-compatible records.
- [Client](../../../06-CommunityContributions/samples/python/client.py): launch server over stdio, send
  discovery, list e tool, and try each operation.
- [Tests](../../../06-CommunityContributions/samples/python/test_csv_server.py): check CSV behavior, bounded
  inputs, errors wey show, and real protocol requests.

Di exercise dey accept CSV text only. E no dey fetch URLs, read local files,
load models, or need pandas. Input limit na 16,384 bytes of UTF-8
(a character encoding), 100 data rows, and 32 columns. E dey reject
headers wey repeat or blank and rows wey no get same number of columns. CSV values remain
strings: conversion no dey guess
numeric types, run formulas, or change files.

### Contribute bug fix

Imagine say CSV filter dey treat user search value wrongly as regular
expression. A literal `.` go match almost every row instead of just one
period. Di sample
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) dey show di intended
behavior with real tool call. Dis na curriculum exercise; e no mean
say official SDK get dat bug.

For contribution to project wey dey already exist:

1. Reproduce di reported behavior with exact release.
2. Add focused regression test wey dey fail before di fix.
3. Make di smallest correction and run di checks wey project prescribe.
4. Explain di cause, expected behavior, and wetin you observe inside your PR.

### Extend di tool

Choose one improvement, like selecting some columns. Define di
input/output contract, keep di current limits, reject columns wey no dey known,
and add real client test before you change di implementation. No return
success message for operation wey nobody don implement.

Di server don already implement summary, filtering, and conversion. E no dey advertise
transform operation on purpose; adding am na extension task,
no be unfinished path wey dey hide behind successful response.

### Understand current protocol behavior

MCP `2026-07-28` dey carry version, identity, and capabilities for each request;
e no dey use initialization handshake or MCP session ID. See
[versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Di sample client dey request `server/discover` to ask server which protocol
versions and capabilities e support. E dey check di reply and choose di
target revision. Di pinned Python client fit otherwise use discovery result wey
dem create locally, so di clear request dey check di real server. E then
dey list di tool and make real stdio calls.

SDK dey generate and check tool input schema (description of
arguments wey e accept) from function signature wey get annotations. Application
validation still dey enforce UTF-8 byte and row limits.
Invalid CSV dey return error tool result, no be fake data or successful
empty reply. Tests dey also check say unsupported protocol revision get rejected.

## Creating and sharing MCP servers

### Use official SDK

Di [SDK overview](https://modelcontextprotocol.io/docs/sdk) dey link language
implementations and their support levels. For another language, start with
e current examples and package manifests instead of translating Python
class names to API guesses.

Dis module runnable example na Python. For another language, follow e
SDK contribution guide and verify di release wey you choose before publishing.

### Share code and installation instructions

Share server repository wey get license, pinned dependencies, executable
source, tests, and README. Document e transport, protocol revisions wey e support
input/output schemas, error cases, permissions, and resource limits.
Make clear di difference between local stdio process and remote service.

If you dey distribute Python package, follow di
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Use e current `pyproject.toml` workflow and test installation of di built
artifact for clean environment. No assume say importing fictional
`mcp_tools` or `mcp_server` package dey implement MCP SDK. Di official SDK
dependency wey dem use here na `mcp`.

Dis exercise no dey publish package, submit registry listing, or deploy
remote service. Publishing need your own package identity, credentials,
and release review. No ever put credentials for source or logs.

### Use di MCP Registry wey already dey

Di [official MCP Registry](https://modelcontextprotocol.io/registry/about)
don already provide server metadata discovery. E dey point to packages or remote
servers; e no be package host or registry for individual tool calls.
Dem dey document am now as preview, so check di current schema and
[publishing guide](https://modelcontextprotocol.io/registry/quickstart)
before you submit metadata.

For community project, think about improving documentation or building
read-only directory with e documented API. No mistake in-memory
CRUD demo for production registry. Publishing and deletion need identity
verification, authorization, durable storage, abuse controls, and
person wey go run am. Registry listing no replace server review.

### Lab: discovery no be the same thing as trust

[Discovery no be the same thing as trust](discover-vs-trust/README.md) (45-60 min,
plus optional elective wey go take 15 minutes) dey compare Registry listing, Server
Card, `server/discover`, and `tools/list`. You go validate local `server.json`
against schema wey dem pin and e package metadata, pin tool definitions so any
change for description need fresh approval, and keep discovery separate from
permission. Di [extensions comparison](discover-vs-trust/extensions-comparison.md)
dey label Skills, Server Cards, and Events with their published lifecycle stage.
Dem no dey publish anything to real registry.

## Collaboration and sharing best practices

Make pull requests focused and respond well to review. Good
review dey check:

- **Clarity:** another contributor fit install and understand di sample?
- **Correctness:** tests dey cover real protocol behavior and failure paths?
- **Compatibility:** SDK, runtime, and protocol revision clear?
- **Permissions:** data access, external calls, and side effects clear?
- **Completeness:** dependencies, limits, and commands documented?

Report security matter privately through di target project security
policy. No put details wey nobody disclose, tokens, private CSV data, or sensitive
reproduction logs for public issue or PR.

## Main lessons

- Choose di correct repository and follow e current contribution process.
- Use official SDK APIs and clearly identify examples wey curriculum create.
- Test successful operations and failures through real transport.
- Share evidence wey person fit reproduce, no be claim say examples wey nobody run dey work.
- Keep package distribution, server discovery, and tool invocation separate.

## Check wetin you don understand

1. One server dey return wrong rows for literal filter. Where you go report
   di problem, and wetin evidence go help maintainer reproduce am?
2. Why listing for registry no be proof say server safe to run?
3. Why sample dey specifically request `server/discover`?

<details>
<summary>Answers wey dem suggest</summary>

1. Use issue tracker for dat server and include im version, one small, non-sensitive
   input, wetin you expect, wetin happen for real, and steps to reproduce am.
2. Listing describe one server; e no independently check im code,
   permissions, maintenance, or compatibility.
3. Di request check di versions and capabilities wey di actual server advertise,
   instead of depending on discovery result wey di client create locally.

</details>

For practice, run di [optional CSV exercise](samples/python/README.md), den
try di enhancement for [Extend the tool](#extend-the-tool). If you share one
change, follow di contribution policy of di project wey you dey contribute to.

## Extra resources

- [Python SDK `v2.3.0` source](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK guide for contributing](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP community projects](https://github.com/topics/model-context-protocol)

## Wetin come next

Previous: [Advanced topics](../05-AdvancedTopics/README.md) |
Optional practice: [Local CSV example](samples/python/README.md) |
Next: [Lessons from early adoption](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->