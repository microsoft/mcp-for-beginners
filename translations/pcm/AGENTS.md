# AGENTS.md

## Overview bilong Project

**MCP for Beginners** na open-source educational curriculum wey dey teach Model Context Protocol (MCP) - framework wey dem standardize for interaction between AI models and client applications. Dis repository get complete learning materials wey include practical code examples for plenty programming languages.

### Key Technologies

- **Programming Languages**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks & SDKs**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, wey dem bin dey call FastMCP before) for Python
  - LangChain4j (Java)
- **Databases**: PostgreSQL with pgvector extension
- **Cloud Platforms**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Build Tools**: npm, Maven, pip, Cargo
- **Documentation**: Markdown wey automated multi-language translation dey use (48+ languages)

### Architecture

- **13 curriculum modules (00-12)**: Learning path wey dey go from fundamentals reach advanced topics
- **Hands-on Labs**: Practical exercises wey get complete solution code for plenty languages
- **Sample Projects**: Working MCP server and client implementations
- **Translation System**: Automated GitHub Actions workflow for support of plenty languages
- **Image Assets**: Centralized images directory wey get translated versions

## Current MCP versions

Dem check am on **2026-12-04 (UTC)** according to the official sources wey dey below. Dis na
migration targets, e no mean say dem don already migrate every sample.
The specification landing page and the complete published release history
both show say **2026-07-28** na the latest stable revision. No target
draft or release candidate.

| Component | Target version | Protocol support or runtime policy | Official source |
|---|---|---|---|
| MCP specification | `2026-07-28` | Current stable revision | [Specification](https://modelcontextprotocol.io/specification/2026-07-28), [releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Use the current `MCPServer` API and confirm the target protocol | [Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Use the modular client, server, and core packages; no use the legacy adapter for new samples | [Release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node adapter | `2.1.2` | Adapter releases get their own version sequence | [SDK package versions](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Confirm modern discovery and per-request negotiation, no be package version alone; 2.4.1 (2026-12-04) dey fix annotated-content serialization, dey write null user-defined properties, and dey fix double base64 for sampling; the Tasks extension na separate `ModelContextProtocol.Extensions.Tasks` 2.4.1 package (exact-version dependency) | [Release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Use `io.modelcontextprotocol.modern`; the legacy API no be the target | [Release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Choose `MODERN` explicitly; legacy default no dey show say e conform | [Release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Confirm how the target protocol dey work after you migrate the API | [Release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, if replacement need Go | `1.9.0` | E support the target revision; no add another language unless the lesson get specific reason | [Release](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Use dis stable release, no use older package-mirror default | [Release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Upstream conformance suite | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Pinned inside [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); expected failures dey baselined for [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Na pre-release pin: the npm `latest` tag (`0.1.16`) come before `2026-07-28` and e no get requirement set for am. Pin am again to stable release wen one dey cover `2026-07-28` | [Conformance repository](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Latest LTS release wey dem check; use the same target for sample instructions and CI | [Release index](https://nodejs.org/dist/index.json) |
| .NET SDK / runtime | `10.0.404` / `10.0.15` | Current active LTS channel; target `net10.0` | [Release metadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Latest LTS Java family na 25 | [LTS families](https://api.adoptium.net/v3/info/available_releases), [release](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Supported CPython release wey dem choose for reproducible sample validation; dis no mean say 3.13 na the newest minor release | [Windows releases](https://www.python.org/downloads/windows/), [release](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Current stable compiler wey dem check | [Stable channel manifest](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Every current lesson and sample README must talk say:

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use the [revision changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
as migration checklist. SDK upgrade by itself no do: test
`server/discover`, request metadata, `resultType`, version errors, and every
feature wey the sample dey expose. Upgrade or replace samples instead of showing
legacy protocol behavior as current. Make unavoidable blockers clear and
mark checks wey dem never run as **UNVERIFIED** and explain why.

A successful call for MCP Inspector, successful package restore, and successful
upstream conformance scenario dey answer three different questions: "this
peer fit answer dis call?", "these packages fit resolve?", and "this
implementation meet the checks for dis scenario?" No use one as evidence
for another.

**Audit history:** Earlier dated audits and gap analyses still dey in the history
so people fit trace dem. If newer audit or dis table disagree with older
one, the newer dated source dey replace am. Talk am clearly wen you update a
page wey cite older audit, instead of deleting the earlier record.

## Setup Commands

Na repository wey focus on documentation. Most setup dey happen inside individual sample projects and labs.

### Repository Setup

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### How to Work with Sample Projects

Sample projects dey inside:
- `03-GettingStarted/samples/` - Examples for each language
- `03-GettingStarted/01-first-server/solution/` - First server implementations
- `03-GettingStarted/02-client/solution/` - Client implementations
- `11-MCPServerHandsOnLabs/` - Full database integration labs

Every sample project get its own setup instructions:

#### TypeScript/JavaScript Projects
```bash
cd <project-directory>
npm install
npm start
```

#### Python Projects
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java Projects
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Development Workflow

### MCP 7-28 Readiness

#### Repository readiness checklist

- [x] **Clear information for new contributors**: Dis file dey define the purpose of the repository,
  structure, contribution rules, and sample setup paths.
- [x] **Build/test/lint commands with exact flags**:
  - Repository docs lint:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Repository docs link pattern audit:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript sample validation:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python sample validation:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java sample validation:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **One realistic workflow wey fit turn to MCP tool**:
  `validate_curriculum_change`
- [x] **Inputs/and outputs dey clear** (see specification below).
- [x] **Permissions and failure modes dey documented** (see specification below).
- [x] **CI testing dey clear** (commands wey give same result, clear
  exit codes, and outputs wey machine fit read).

#### Candidate MCP tool workflow: `validate_curriculum_change`

##### Goal

Validate curriculum documentation changes and representative sample code
health before merge.

##### Inputs

- `changed_paths: string[]` (required) - relative paths wey change for PR.
- `run_docs_lint: boolean` (default `true`)
- `run_links_audit: boolean` (default `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (default all `false`)

##### Outputs

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permissions

- Read workspace files and write tool-generated artifacts (for example, lint
  reports, test logs) only; e no fit write to `translations/` or
  `translated_images/`.
- Run local shell commands.
- Optional network access only for package restore (`npm ci`,
  `python -m pip install`, `mvn` dependency resolution).
- No permission to push, merge, or modify `translations/` or
  `translated_images/`.

##### Failure modes

- `E_NO_INPUT_PATHS`: `changed_paths` empty.
- `E_INVALID_PATH`: input path comot from repository root.
- `E_LINT_FAILED`: markdown lint dey exit non-zero.
- `E_LINK_AUDIT_FAILED`: link audit command dey exit non-zero.
- `E_SAMPLE_TEST_FAILED`: sample test/build dey exit non-zero.
- `E_TIMEOUT`: command pass configured timeout.

##### CI contract wey we recommend

To automate validation, set up CI job wey go:

- Run wen pull request touch `*.md`, sample code, or dis file.
- Run the exact commands wey dey listed above.
- Save logs as artifacts.
- Fail the job if any exit code no be zero.

#### If you dey ship MCP server from dis repo

- [ ] Read the final MCP `2026-07-28` changelog:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Confirm say the selected SDK release support MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Remove session and handshake assumptions; treat every request as
  self-contained:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Send `Mcp-Method` and `Mcp-Name` headers for raw HTTP requests:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Return Invalid Params (`-32602`) if resource no dey.
- [ ] Migrate deprecated Roots, Sampling, Logging, and Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Use the Tasks extension instead of the former experimental core API:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Review authorization for OAuth and OpenID Connect hardening:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Documentation Structure

- **Modules 00-12**: Core curriculum content in order (module 12 na `12-tooling`)
- **translations/**: Versions for each language (dem generate am automatically, no edit am directly)
- **translated_images/**: Localized image versions (dem generate am automatically)
- **images/**: Source images and diagrams

### How to Make Documentation Changes

1. Edit only the English markdown files inside the root module directories (00-12)
2. Update images for the `images/` directory if e need am
3. The co-op-translator GitHub Action go generate translations automatically
4. Dem go generate translations again when dem push to main branch

### How to Work with Translations

- **Automated Translation**: GitHub Actions workflow dey handle all translations
- **NO edit by hand** files inside `translations/` directory
- Translation metadata dey inside every translated file
- Languages wey dem support: 48+ languages, including Arabic, Chinese, French, German, Hindi, Japanese, Korean, Portuguese, Russian, Spanish, and plenty more

## Testing Instructions

### Documentation Validation

As dis na mainly documentation repository, testing dey focus on:

1. **Link Pattern Audit**: List Markdown links for review

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Code Sample Validation**: Test whether code examples fit compile/run

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown Linting**: Check whether formatting dey consistent

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Sample Project Testing

Every sample for each language get its own testing method:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Guidelines for code style

### Style for documentation

- Use clear language wey beginners fit understand
- Add code examples for different languages where e fit apply
- Follow markdown best practices:
  - Use ATX-style headers (`#` syntax)
  - Use fenced code blocks wey get language identifiers
  - Add descriptive alt text for images
  - Make line lengths reasonable (No strict limit, but use your judgment)

### Style for code samples

#### TypeScript/JavaScript
- Use ES modules (`import`/`export`)
- Follow TypeScript strict mode conventions
- Add type annotations
- Target ES2022

#### Python
- Follow PEP 8 style guidelines
- Use type hints where e make sense
- Add docstrings for functions and classes
- Use modern Python features (3.10+, wey be the minimum version wey `mcp` SDK)

#### Java
- Follow Spring Boot conventions
- Use Java 21 features
- Follow standard Maven project structure
- Add Javadoc comments

### How to arrange files

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Build and Deployment

### How to deploy documentation

The repository dey use GitHub Pages or similar service to host documentation (if e apply). Changes to the main branch go trigger:

1. Translation workflow (`.github/workflows/co-op-translator.yml`)
2. Automatic translation of all English markdown files
3. Localize images when e need

### No build process dey required

This repository mostly get markdown documentation. You no need compile am or run build step for the core curriculum content.

### How to deploy sample projects

Each sample project fit get deployment instructions:
- Check `03-GettingStarted/09-deployment/` for guide on how to deploy MCP server
- Examples for deploying Azure Container Apps dey inside `11-MCPServerHandsOnLabs/`

## Guidelines for contributing

### How pull requests dey work

1. **Fork and clone**: Fork the repository and clone your own fork to your computer
2. **Create a branch**: Use branch names wey describe the work (for example, `fix/typo-module-3`, `add/python-example`)
3. **Make changes**: Edit English markdown files only (no be translations)
4. **Test am locally**: Check say markdown dey render correctly
5. **Submit PR**: Use clear PR titles and descriptions
6. **CLA**: Sign the Microsoft Contributor License Agreement when dem ask you

### PR title format

Use clear titles wey describe the work:
- `[Module XX] Brief description` for changes wey affect one module
- `[Samples] Description` for sample code changes
- `[Docs] Description` for general documentation updates

### Wetin you fit contribute

- Fix bugs for documentation or code samples
- Add new code examples in more languages
- Make existing content clearer and better
- Add new case studies or practical examples
- Report issues about content wey no clear or get mistake

### Wetin you no suppose do

- No edit files directly inside `translations/` directory
- No edit `translated_images/` directory
- No add large binary files without discussion
- No change translation workflow files without coordinating with others

## Extra notes

### How to maintain the repository

- **Changelog**: All important changes dey documented inside `changelog.md`
- **Study Guide**: Use `study_guide.md` to see overview of how to navigate the curriculum
- **Issue templates**: Use GitHub issue templates to report bugs and request features
- **Code of Conduct**: All contributors must follow the Microsoft Open Source Code of Conduct

### Learning path

Follow the modules one after the other (00-12) so you go learn well:
1. **00-02**: Fundamentals (Introduction, Core Concepts, Security)
2. **03**: Start learning with practical implementation
3. **04-05**: Practical implementation and advanced topics
4. **06-10**: Community, best practices, and real-world applications
5. **11**: Full database integration labs (13 labs wey you go do one after the other)
6. **12**: Tools for MCP development

### Support resources

- **Documentation**: https://modelcontextprotocol.io/
- **Specification**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Community and discussion**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Related courses**: Check README.md for other Microsoft learning paths

### Common troubleshooting

**Q: My PR dey fail the translation check**
A: Make sure say na only English markdown files for the root module directories you edit, no be translated versions.

**Q: How I fit add a new language?**
A: The co-op-translator workflow dey manage language support. Open an issue to discuss adding new languages.

**Q: Code samples no dey work**
A: Make sure say you follow the setup instructions for the sample's README. Check say you install the correct versions of the dependencies.

**Q: Images no dey show**
A: Check say image paths dey relative and use forward slashes. Images suppose dey inside the `images/` directory or `translated_images/` for localized versions.

### Things to consider for performance

- Translation workflow fit take some minutes to finish
- Optimize large images before you commit them
- Make each markdown file focus on one thing and keep e size reasonable
- Use relative links so e go work for more places

### How the project dey governed

This project dey follow Microsoft open source practices:
- MIT License for code and documentation
- Microsoft Open Source Code of Conduct
- Contributors must sign CLA
- For security issues: Follow SECURITY.md guidelines
- Support: Check SUPPORT.md for help resources

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->