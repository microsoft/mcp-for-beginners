# Module 07 validation evidence

**Checked:** 2026-12-03. **Scope:** English source and di new local Python
sample under `07-LessonsfromEarlyAdoption` only. Dis record no dey certify
other modules, translated copies, external servers, or production deployments.

## Result

Di replacement Python server and client dey run against di official
`mcp==2.3.0` package. **Nine integration tests pass** after dem restore di
pinned direct dependencies enter fresh environment. Dem test real
stdio subprocesses and raw modern requests, no be mocked SDK.

Di three business scenarios na examples. Di customer
results and compliance assurances wey dem claim before no get evidence for di
articles, so dem don remove am. Real customer outcomes still **UNVERIFIED**.

## Evidence for findings and replacements

Original-source links wey dey below pin to di baseline wey dem review,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, no be branch wey dey change.

| Finding | Original evidence | Resolution and evidence |
| --- | --- | --- |
| 07-01: Adopters and number results wey no get source | [Support result](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) claims say cost reduce by 30% and consistency improve by 45%; [finance result](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) claims say deployment quick by 40%. No study, customer attribution, dataset, or measurement method dey with those figures. | **UNVERIFIED**, no be results wey dem measure. [README.md](README.md) now dey identify invented scenarios, keep their domain lessons, and explain how dem fit measure outcomes. Dem no claim replacement performance figures. |
| 07-02: Python fragment no be runnable example for official SDK | [Original imports and handlers](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) dey use `modelcontextprotocol.create_server`, `ServerConfig`, and application handlers wey no dey defined. For clean official-SDK environment, `find_spec("modelcontextprotocol")` returned `None`; `mcp.server.mcpserver.MCPServer` import successfully. | Dem replace am with [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) and [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), based on di [official registration example](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), plus real stdio tests. |
| 07-03: Healthcare fragment and compliance assurance no get runnable basis | [Original C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) dey use `MCPHostClient`, `EncryptionLevel.Medical`, and `HIPAACompliantAuthProvider` without package/project implementation, but e still claim full HIPAA compliance. | Dem replace am with healthcare-reference tool wey dem execute using synthetic data. Clinical usefulness and compliance remain **UNVERIFIED**; nobody do clinical or legal assessment. Nobody claim say dem compile di fragment wey dem remove. |
| 07-04: Finance fragment no get runnable implementation | [Original Java fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) dey reference `org.mcp`, `SOCCompliantAccessControl`, and application-specific providers wey no get source or build manifest. | Dem replace am with decimal arithmetic wey get limits, using MCP. Tests cover known result, zero/full probabilities and recovery, maximum exposure, half-cent rounding, and invalid input. Java compilation of di old fragment dey **UNVERIFIED**; no complete Java project dey for dis module. |
| 07-05: Playwright and Azure examples wey dem rebuild no be executable publisher implementations | [Original browser code](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) dey use `createServer` from `modelcontextprotocol`; [Azure section](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) dey show managed hosting and one `mcp.microsoft.com/v1` custom resource wey no get implementation. | Dem replace am with publisher-source links and clear experiment limits. Di [Playwright source](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) show di actual package e use. Di [Azure source](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) dey separate service tools from remote hosting. Dem no execute any of di two external implementations. |
| 07-06: Setup instructions get packages wey no match and old host guidance | [Original vendor guide](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) send VS Code configuration go `settings.json`; lines 278, 319, and 338 get old MarkItDown, Playwright, and Dev Box package names inside. | [Revised guide](microsoft-mcp-servers.md) link current host guidance and pinned publisher evidence. Correct documented names na Python `markitdown-mcp`, npm `@playwright/mcp`, and di one wey directory list as `@microsoft/devbox-mcp`. Installation still **UNVERIFIED**; dem remove one-click commands wey no get pins, instead of quietly replacing dem. |
| 07-07: Old Foundry command no be guidance for current service | [Original Foundry setup](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) install di experimental Git-based implementation. | Di [publisher notice](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) clearly mark dat information as outdated and direct readers go remote preview. Di guide now keep dat difference clear. Preview availability and protocol support still dey **UNVERIFIED**. |
| 07-08: External-server descriptions overstate compatibility and results | [Original overview](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) claim real-world impact without measurements; [browser anecdote](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) claim say generated test pass on first run without executable artifact. | Every external integration now get clear **UNVERIFIED** protocol/execution limit. Source descriptions no be discovery results, security certifications, or measured productivity evidence. Dem remove di unavailable SQL blog attribution and anecdotes wey no get support. |

Na documentation and sample-reproducibility findings be dis. Dis record
no publish private vulnerability information or claim say e do complete
security assessment.

## Sources and version checks

Di [latest specification URL](https://modelcontextprotocol.io/specification/latest)
redirect go `2026-07-28.md` during dis review. Di
[versioned changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
define stateless requests, discovery, result metadata, cache fields, and
error-code changes wey tests use.

Di official Python SDK tag `v2.3.0` resolve through GitHub Git reference API
go commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Di package wey dem install report version `2.3.0`. Registration, prompt,
discovery, and adoption source links dey inside di [sample README](samples/python/README.md).
Di domain fixtures and formula na original teaching code.

Dem check external capability descriptions against these publisher sources:

| Publisher repository | Revision wey dem review | Source |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) and [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Deprecation notice](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dem attribute Dev Box, SQL, and Microsoft 365 Agents Toolkit descriptions to
Microsoft directory, no be say dem inspect their implementations.
Nobody claim say dem run any of di ten external integrations.

## Reproduce di local checks

From di repository root for PowerShell:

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

For di run wey dem record, dem put virtual environment for session artifact
storage instead of committing am to di repository. Commands use di
absolute Python executable wey dey dat environment; di relative-path version above na
di equivalent contributor workflow.

| Check | Result wey dem observe |
| --- | --- |
| Runtime | Windows x64, CPython `3.13.17` |
| Fresh dependency restore | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Python compilation | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| Documented client | Exit 0; fields wey dem observe dey below |
| Markdown lint | Exit 0; CLI `0.24.2`, engine `0.42.2` |

Client fields wey dem observe (excerpt, no be di complete output):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Di [integration tests](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) show say:

- Server do actual discovery with caching off, then typed
  capability checks, tools, resources, and prompts.
- Both support topics and human-review markers, di fixed healthcare fixture,
  and di `"12.00"` expected-loss result.
- Five financial boundary cases, including zero/full loss limits, maximum
  exposure, and round-half-up behaviour at half a cent.
- Clear errors for unknown/missing fixture arguments and fourteen invalid
  financial values, including non-finite, negative, out-of-range,
  overprecision, wrong-type, scientific-notation, and trailing-newline inputs.
- Missing-resource JSON-RPC `-32602`.
- Di complete documented client as separate process.
- Raw stdio discovery and listings **without initialization**, required result
  and cache fields, server identity metadata, and unsupported-version `-32022`.

Di raw requests no depend on how di high-level client serialize data.
Dis no be exhaustive protocol conformance testing.

## Independent Inspector CLI check

On 2026-12-03, di official Inspector CLI report version `2.17.0` and
successfully list and call di new server tools for **modern** mode.
Dem verify di read-only source checkout for
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js report `v26.14.0`. Dis na evidence for dat **CLI wey dem build from source**,
no be di published npm package, browser UI, or audit of di Inspector tree.

Both commands exit zero. `tools/list` return three tools:
`lookup_support_article`, `get_training_case`, and `estimate_demo_expected_loss`.
Calling `estimate_demo_expected_loss` return `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, and `formula_version="demo-el-v1"`.

Commands wey dey below use di same Python environment as above. Set `$node` to di
Node executable, `$inspector` to di source build
`clients\cli\build\index.js`, and `$artifacts` to existing private scratch
directory wey contain `inspector-client.json` with `{}`. Config and state stay
inside dat scratch directory, no be for another user Inspector configuration.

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

`--tool-args-json` keep decimal inputs as strings instead of relying on
key/value coercion. Each command start its own stdio server process.
Di recorded run save complete result JSON files plus their matching
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, and
`module07-inspector-loss.stderr.log` for session artifact storage. Dem check di parsed
results to confirm exactly three tools and successful synthetic
expected-loss result of `"12.00"`.

Dis add cross-client evidence for di local server only. E no verify
external integrations, HTTP, UI workflows, or full protocol conformance.

## Limits and validation wey still dey go on

**UNVERIFIED:** HTTP transport and headers, remote OAuth/authorization, cloud
deployment, browser workflows, EHR/database integrations, provider calls,
clinical effectiveness, risk-model validity, compliance, external-server
revisions, non-Windows execution, and runtime versions apart from CPython
`3.13.17`. Local fixture tests no require or test any of dem.

Dependencies get direct-version pins, no be complete transitive lockfile.
Future package availability and future clean restores need fresh evidence.
Passing these checks no establish say things go remain fresh or safe for future.

Di validation contract na `requirements-test.txt`, di pytest
command above, and di documented client command. Dem give am to di
root-CI owner wey dey coordinate; dis module-only change no edit root workflows
or claim say those workflows don run.

English changes wey need normal automated retranslation:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, and
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
No files inside `translations/` or `translated_images/` change.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->