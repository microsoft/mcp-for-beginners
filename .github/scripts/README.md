# Sample validation infrastructure

The `Sample validation` workflow discovers dependency manifests from tracked,
non-generated files. On each pull request it selects samples whose directory
changed, including deleted files and both sides of renames. Changes to lesson
README files select descendant samples. Changes to the selector, its tests,
the registry, workflow, Dependabot configuration, or root instructions select
the full suite. Pushes to `main` or `leestott-mcp-validation-audit`, and manual
`workflow_dispatch` runs, also run the full suite.

The workflow has read-only repository permissions, does not persist checkout
credentials, and does not use secrets or `pull_request_target`. Official
setup actions are commit-pinned. Runtime versions follow the dated target
table in `AGENTS.md`. Sample tests must not require live credentials or cloud
deployments.

## Inventory is not a passing test result

`.github/samples.json` maps the 77 candidate roots in the public audit at
revision `6a04e2a000f8c536223d3e869b3f1df9b578c6f6`. It deliberately
distinguishes source candidates, a parent lesson aggregating child samples,
a notebook lesson, and documentary lessons or Inspector launch wrappers.
These are not 77 independent applications.

All discovered manifest directories, including documentary dependency files,
receive Dependabot coverage. Documentary dependency directories are explicitly
marked `dependency-only` in the uploaded selection report, not reported as
tested applications. Embedded Markdown snippets are not executed by this
workflow; notebook coverage must come from an explicit native suite contract,
not the inventory classification alone. Source candidates without a manifest
remain visible: ungrouped candidates fail when selected, while suite members
use their explicitly registered shared dependency contract. The orphan lock at
`03-GettingStarted/15-mcp-apps/code/typescript/package-lock.json` is likewise
reported as `orphan-lock`, remains covered by Dependabot, and fails validation
until its owner repairs or removes it. No orphan is silently discarded.

The seven Module 03 .NET projects map to the shared
`03-GettingStarted/tests/dotnet` console smoke suite. The three Module 04 .NET
projects map to `04-PracticalImplementation/samples/csharp/tests`.
Each suite restores and builds its production projects and runner before
executing the assertion-based runner. Production manifest directories remain
visible as `covered-by-suite`; changes to any member trigger its suite.
This avoids executing the same seven-sample harness seven times.

Module 03 npm validation uses `03-GettingStarted/tests/javascript` as a
manifestless coordinator, not as another application. It requires the real
runner and all 14 project manifests before installing every project. It
builds each project, runs six existing project test scripts once, and runs
the central protocol suite once. Plain JavaScript has an explicit
`node --check` syntax-build command; missing build commands elsewhere fail
rather than using `--if-present`. The launcher's setup/test scripts proxy its
child, whose install and tests already run directly, so those proxies are
not duplicated. Both the new assignment app and the formerly orphaned
launcher remain mapped. An unrepaired orphan member still fails preflight.

The 12 Module 03 Python roots map to `03-GettingStarted/tests/python`.
Its shared requirements install and the two exact pytest selectors run from
the repository root. Both the basic-auth utility dependency and the sampling
provider dependency belong to that same suite. Python syntax compilation
covers Module 03 before its offline native tests run.

The standalone `02-client/client_example_*` source files are explicit shared
inputs: TypeScript selects the central npm suite, C# selects the Module 03
.NET suite, Java selects `02-client/solution/java`, and Python selects the
central Python suite. Each existing runner compiles or executes its real
client example. These files live outside manifest directories, so editing
one must select its proof suite without creating another installation/job.

The Module 03 JavaScript/Python suites and both .NET suites retain their
owner-specified repository-root working directory; other commands default
to their sample directory.

The Module 04 Node suite runs from `samples/javascript` in that module.
It restores both JavaScript and TypeScript leaves with
`npm ci --no-audit --no-fund`, checks `index.js` and `protocol.test.mjs`
with `node --check`, builds the TypeScript sibling, then runs `npm test`
once in JavaScript. The test launches both real servers; changes under
either leaf select this suite, and TypeScript is explicitly
`covered-by-suite`.

The Module 04 Python suite runs from `samples/python` in that module.
It installs `requirements-test.txt`, compiles `server.py`, `client.py`,
`tests`, `../../pagination` and `../../caching`, then runs
`python -m pytest -q tests`. The manifestless pagination and caching servers
and clients use this suite's dependencies and native subprocess/SDK tests, not
a separate installation or execution unit. Changes under `samples/python`,
`pagination` or `caching` select the suite.

The lesson 3.19 subscriptions lab runs from
`03-GettingStarted/19-subscriptions/solution/python`. It installs
`requirements.txt`, compiles its server, client and test, then runs
`python -W error -m unittest -v test_subscriptions`. It doesn't use the shared
`modern_wire.py` helper, so changes to that helper don't select it.

The Module 05 Python suite runs from `05-AdvancedTopics`: it installs
`requirements-test.txt`, compiles Python syntax, runs `pytest tests -q`, and
executes `samples/advanced_client.py` and `samples/queue_transport.py`.
Its web-search and Foundry notebook candidates map to this
suite rather than a second missing-manifest job. The original audit's
documentary classification of the module root is preserved as historical
evidence, while the explicit suite registration promotes current validation
to executable. The native tests execute the notebook offline with the sample
owner's provider mocks; this does not establish live provider, deployment or
broker coverage. The nested Java
sample remains a separate Maven job.

Module 06's contribution sample runs from the repository root: install
`06-CommunityContributions/samples/python/requirements-test.txt`, run pytest
against that sample, then execute its real `client.py`. Its build phase is
only Python syntax compilation, not a packaging build. The new manifests
are covered by the `/06-CommunityContributions/**` pip Dependabot pattern.

Module 07's scenario sample also runs from the repository root. It installs
`07-LessonsfromEarlyAdoption/samples/python/requirements-test.txt`, compiles
sample syntax, runs pytest against the sample's `tests` directory, then
executes its real `client.py`. Its manifests have explicit
`/07-LessonsfromEarlyAdoption/**` pip Dependabot coverage.

Module 08's canonical Python suite runs from the repository root. It installs
`08-BestPractices/samples/python/requirements.txt`, compiles syntax in that
sample and `08-BestPractices/reliability-sidecars/python`, and runs native
`unittest discover -p "test_*.py" -v` separately in each subtree. The new
stdio MCP example and preserved standard-library reliability tests share
one job; either subtree selects it. No pytest dependency or separate
manifest is invented for the reliability tests. The new sample manifest
is covered by the existing `/08-BestPractices/**` pip Dependabot pattern.

Module 09's Python sample uses its native standard-library `unittest` suite,
not an added pytest dependency. From the repository root, it installs the
sample's `requirements.txt`, runs `pip check`, compiles sample syntax and
discovers `test_*.py` under `09-CaseStudy/docs-mcp/solution/python`.
Python 3.13's native zero-test exit code is propagated rather than ignored.
These tests use local SDK servers; live Microsoft Learn access is excluded.

Module 10's module-root `pyproject.toml` and `uv.lock` provide one canonical
Python suite for labs 2, 3 and 4. It installs `.[dev]` and Playwright Chromium,
compiles Python syntax, and runs `pytest -q tests` from the module root.
The obsolete Inspector bundle paths stay in the historical audit mapping,
but disappear from live manifest discovery when their files are removed.
An actual remaining lock is still inventoried rather than assumed removed.
The optional Inspector source build is not part of this native test contract.

Module 11 adds one canonical Python app at
`11-MCPServerHandsOnLabs/solution`, discovered when its manifests are present.
The 13 documentary lesson roots retain their audit classifications. Changes
anywhere in Module 11 select the canonical app because its offline tests also
check lesson documentation and SQL. Its explicit command contract installs
`requirements-test.txt`, compiles Python syntax, and runs pytest; live
PostgreSQL validation remains optional and is not claimed by this workflow.

The uploaded `sample-selection.json` records the audit mapping, every
discovered manifest and its classification, and the selected execution roots.
New manifest directories are discovered automatically; a coverage check fails
if their ecosystem/directory is outside `.github/dependabot.yml`.
Generated translations, dependency installations and build output are excluded
from discovery.

## Native command contracts

The runner executes **install**, **build**, then **test**, stopping with a
nonzero exit code on any failure. Missing commands are errors, never
`--if-present` skips.

The standalone Module 02 auth sample follows its owner's exact restore
command, `npm ci --no-audit --no-fund`, then `npm run build` and `npm test`.
That restore command is not a dependency-security audit. Its optional
`test:inspector` script requires a separately verified source-built Inspector
via `INSPECTOR_CLI` and is not included in this native test contract.

| Ecosystem | Default install / build / test |
|---|---|
| npm | `npm ci` / `npm run build` / `npm test` |
| pip | Install local project or requirements and pinned pytest / `compileall` syntax compilation / `pytest -q` |
| Maven | `dependency:go-offline` / `clean package -DskipTests` / `verify -DfailIfNoTests=true` |
| NuGet | Restore and build project / test an actual test project, never a production project |
| Cargo | Locked fetch / locked build / locked test, failing if test discovery finds zero tests |

VSTest commands additionally require fresh TRX results with executed tests.
The configured Python runtime rejects empty `unittest` discovery natively.
The .NET console smoke suites instead exit nonzero on assertion failures.
Java uses Maven 3.9.16 from the official Apache archive, checked against its
pinned [SHA-512 checksum](https://archive.apache.org/dist/maven/maven-3/3.9.16/binaries/apache-maven-3.9.16-bin.tar.gz.sha512).
Splitting dependency restoration, clean packaging and verification preserves
the sample owner's verified `mvn -B -ntp clean verify` lifecycle while making
each phase visible. Java failures upload `target/surefire-reports` when those
reports exist. This is not a dependency-vulnerability scan: an unavailable
NVD feed is not evidence of a clean scan.

Python syntax compilation is not a packaging build. Samples requiring wheel
builds, shared test projects, or other commands must declare them explicitly.
Dependency resolution is governed by each sample's own manifests and locks;
pinning toolchains does not claim that every sample dependency is locked.

Override a source root in the registry's `commands` object with exactly three
nonempty phases, each containing one or more argument arrays:

```json
{
  "install": [["dotnet", "restore", "../../tests/Example.Tests.csproj"]],
  "build": [["dotnet", "build", "../../tests/Example.Tests.csproj", "--no-restore"]],
  "test": [["dotnet", "test", "../../tests/Example.Tests.csproj", "--no-build"]]
}
```

Commands run from that sample's directory unless its suite explicitly sets
`working_directory`. Keep helper dependency edges in
`shared_inputs` synchronized with overrides. In particular,
`03-GettingStarted/tests/dotnet/ProtocolSmoke.cs` affects both modules 03 and 04.
Do not substitute a build or a zero-test invocation for a behavioral test.

## Local checks

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --base <full-base-sha> --head <full-head-sha>
python .github/scripts/samples_ci.py --run 03-GettingStarted/samples/python
```

Keep generated reports outside the checkout when not preparing CI artifacts.
The selector and its regression tests require only the Python standard
library. Running a sample requires its corresponding runtime and package
manager. A successful selector test establishes infrastructure behavior, not
sample conformance or a successful full-suite run.
