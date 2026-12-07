# Module 07 validation evidence

**Checked:** 2026-12-03. **Scope:** English source and the new local Python
sample under `07-LessonsfromEarlyAdoption` only. This record doesn't certify
other modules, translated copies, external servers, or production deployments.

## Result

The replacement Python server and client run against the official
`mcp==2.3.0` package. **Nine integration tests passed** after restoring the
pinned direct dependencies into a fresh environment. They exercise actual
stdio subprocesses and raw modern requests, not a mocked SDK.

The three business scenarios are illustrative. Previously asserted customer
results and compliance assurances weren't supported by evidence in the
articles and have been removed. Real customer outcomes remain **UNVERIFIED**.

## Evidence for findings and replacements

Original-source links below are pinned to the reviewed baseline,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, not to a moving branch.

| Finding | Original evidence | Resolution and evidence |
| --- | --- | --- |
| 07-01: Unsourced adopters and numerical outcomes | [Support result](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) claims 30% cost reduction and 45% consistency improvement; [finance result](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) claims 40% faster deployments. No study, customer attribution, dataset, or measurement method accompanies those figures. | **UNVERIFIED**, not measured results. [README.md](README.md) now identifies invented scenarios, preserves their domain lessons, and specifies how outcomes could be measured. No substitute performance figures are asserted. |
| 07-02: Python fragment isn't a runnable official-SDK example | [Original imports and handlers](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) use `modelcontextprotocol.create_server`, `ServerConfig`, and undefined application handlers. In the clean official-SDK environment, `find_spec("modelcontextprotocol")` returned `None`; `mcp.server.mcpserver.MCPServer` imported successfully. | Replaced with [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) and [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), grounded in the [official registration example](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), plus real stdio tests. |
| 07-03: Healthcare fragment and compliance assurance lack a runnable basis | [Original C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) uses `MCPHostClient`, `EncryptionLevel.Medical`, and `HIPAACompliantAuthProvider` without a package/project implementation, then claims full HIPAA compliance. | Replaced with an executed synthetic healthcare-reference tool. Clinical usefulness and compliance remain **UNVERIFIED**; no clinical or legal assessment was performed. No claim is made that the removed fragment was compiled. |
| 07-04: Finance fragment lacks a runnable implementation | [Original Java fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) references `org.mcp`, `SOCCompliantAccessControl`, and application-specific providers without source or a build manifest. | Replaced with bounded decimal arithmetic over MCP. Tests cover a known result, zero/full probabilities and recovery, maximum exposure, half-cent rounding, and invalid input. Java compilation of the old fragment is **UNVERIFIED**; no complete Java project existed in this module. |
| 07-05: Reconstructed Playwright and Azure examples aren't executable publisher implementations | [Original browser code](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) uses `createServer` from `modelcontextprotocol`; [Azure section](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) presents managed hosting and a `mcp.microsoft.com/v1` custom resource without an implementation. | Replaced with publisher-source links and concrete experiment boundaries. The [Playwright source](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifies its actual package. The [Azure source](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) distinguishes service tools from remote hosting. Neither external implementation was executed. |
| 07-06: Setup instructions include mismatched packages and stale host guidance | [Original vendor guide](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) sends VS Code configuration to `settings.json`; lines 278, 319, and 338 embed old MarkItDown, Playwright, and Dev Box package names. | [Revised guide](microsoft-mcp-servers.md) links current host guidance and pinned publisher evidence. Correct documented identities are Python `markitdown-mcp`, npm `@playwright/mcp`, and directory-listed `@microsoft/devbox-mcp`. Installation remains **UNVERIFIED**; unpinned one-click commands were removed rather than silently substituted. |
| 07-07: Old Foundry command isn't current-service guidance | [Original Foundry setup](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installs the experimental Git-based implementation. | The [publisher notice](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) explicitly marks that information outdated and directs readers to a remote preview. The guide now preserves that distinction. Preview availability and protocol support remain **UNVERIFIED**. |
| 07-08: External-server descriptions overstate compatibility and outcomes | [Original overview](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) asserts real-world impact without measurements; [browser anecdote](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) claims a generated test passed on its first run without an executable artifact. | Every external integration now has an explicit **UNVERIFIED** protocol/execution boundary. Source descriptions aren't discovery results, security certifications, or measured productivity evidence. The unavailable SQL blog attribution and unsupported anecdotes were removed. |

These are documentation and sample-reproducibility findings. This record
doesn't publish private vulnerability information or claim an exhaustive
security assessment.

## Sources and version checks

The [latest specification URL](https://modelcontextprotocol.io/specification/latest)
redirected to `2026-07-28.md` during this review. The
[versioned changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
defines stateless requests, discovery, result metadata, cache fields, and
error-code changes used by the tests.

The official Python SDK tag `v2.3.0` resolved through GitHub's Git reference API
to commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
The installed package reported version `2.3.0`. Registration, prompt,
discovery, and adoption source links are in the [sample README](samples/python/README.md).
The domain fixtures and formula are original teaching code.

External capability descriptions were checked against these publisher sources:

| Publisher repository | Reviewed revision | Source |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) and [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Deprecation notice](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL, and Microsoft 365 Agents Toolkit descriptions are attributed to
the Microsoft directory, not an examination of their implementations.
No claim of having run any of the ten external integrations is made.

## Reproduce the local checks

From the repository root in PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

In the recorded run, the virtual environment was placed in session artifact
storage rather than committed to the repository. Commands used that
environment's absolute Python executable; the relative-path version above is
the equivalent contributor workflow.

| Check | Observed result |
| --- | --- |
| Runtime | Windows x64, CPython `3.13.17` |
| Fresh dependency restore | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Python compilation | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| Documented client | Exit 0; observed fields below |
| Markdown lint | Exit 0; CLI `0.24.2`, engine `0.42.2` |

Observed client fields (excerpt, not the complete output):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

The [integration tests](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) establish:

- Actual discovery from the server with caching disabled, followed by typed
  capability checks, tools, resources, and prompts.
- Both support topics and human-review markers, the fixed healthcare fixture,
  and the `"12.00"` expected-loss result.
- Five financial boundary cases, including zero/full loss bounds, maximum
  exposure, and round-half-up behavior at half a cent.
- Explicit errors for unknown/missing fixture arguments and fourteen invalid
  financial values, including non-finite, negative, out-of-range,
  overprecision, wrong-type, scientific-notation, and trailing-newline inputs.
- Missing-resource JSON-RPC `-32602`.
- The complete documented client as a separate process.
- Raw stdio discovery and listings **without initialization**, required result
  and cache fields, server identity metadata, and unsupported-version `-32022`.

The raw requests are independent of the high-level client's serialization.
This isn't exhaustive protocol conformance testing.

## Independent Inspector CLI check

On 2026-12-03, the official Inspector CLI reported version `2.17.0` and
successfully listed and called the new server's tools in **modern** mode.
The read-only source checkout was verified at
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js reported `v26.14.0`. This is evidence for that **source-built CLI**,
not the published npm package, browser UI, or an audit of the Inspector tree.

Both invocations exited zero. `tools/list` returned three tools:
`lookup_support_article`, `get_training_case`, and `estimate_demo_expected_loss`.
Calling `estimate_demo_expected_loss` returned `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, and `formula_version="demo-el-v1"`.

Commands below use the same Python environment as above. Set `$node` to the
Node executable, `$inspector` to the source build's
`clients\cli\build\index.js`, and `$artifacts` to an existing private scratch
directory containing `inspector-client.json` with `{}`. Config and state stay
in that scratch directory, not in another user's Inspector configuration.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` preserves decimal inputs as strings rather than relying on
key/value coercion. Each command launches its own stdio server process.
The recorded run persisted the complete result JSON files plus corresponding
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, and
`module07-inspector-loss.stderr.log` in session artifact storage. The parsed
results were checked for exactly three tools and a successful, synthetic
expected-loss result of `"12.00"`.

This adds cross-client evidence for the local server only. It doesn't verify
external integrations, HTTP, UI workflows, or full protocol conformance.

## Limits and ongoing validation

**UNVERIFIED:** HTTP transport and headers, remote OAuth/authorization, cloud
deployment, browser workflows, EHR/database integrations, provider calls,
clinical effectiveness, risk-model validity, compliance, external-server
revisions, non-Windows execution, and runtime versions other than CPython
`3.13.17`. None was required by or exercised in the local fixture tests.

Dependencies are direct-version pins, not a complete transitive lockfile.
Future package availability and future clean restores need new evidence.
Passing these checks doesn't establish future freshness or safety.

The validation contract consists of `requirements-test.txt`, the pytest
command above, and the documented client command. It was supplied to the
coordinating root-CI owner; this module-only change doesn't edit root workflows
or claim those workflows have run.

English changes requiring normal automated retranslation:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, and
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
No files under `translations/` or `translated_images/` were changed.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->