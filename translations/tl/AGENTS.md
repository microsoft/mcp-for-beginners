# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

**MCP para sa mga Nagsisimula** ay isang open-source na kurikulum pang-edukasyon para matutuhan ang Model Context Protocol (MCP) - isang istandardisadong balangkas para sa mga ugnayan sa pagitan ng mga modelo ng AI at mga client application. Nagbibigay ang repositoryong ito ng komprehensibong materyales sa pag-aaral na may mga praktikal na halimbawa ng code sa maraming programming language.

### Mga Pangunahing Teknolohiya

- **Mga Programming Language**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Mga Framework at SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, dating FastMCP) para sa Python
  - LangChain4j (Java)
- **Mga Database**: PostgreSQL na may extension na pgvector
- **Mga Cloud Platform**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Mga Build Tool**: npm, Maven, pip, Cargo
- **Dokumentasyon**: Markdown na may awtomatikong pagsasalin sa maraming wika (mahigit 48 wika)

### Arkitektura

- **13 module ng kurikulum (00-12)**: Sunud-sunod na landas sa pag-aaral mula sa mga batayan hanggang sa mga advanced na paksa
- **Mga Praktikal na Lab**: Mga praktikal na ehersisyo na may kumpletong solution code sa maraming wika
- **Mga Halimbawang Proyekto**: Gumaganang mga implementasyon ng MCP server at client
- **Sistema ng Pagsasalin**: Awtomatikong workflow ng GitHub Actions para sa suporta sa maraming wika
- **Mga Asset ng Larawan**: Sentralisadong direktoryo ng mga larawan na may mga isinaling bersyon

## Mga kasalukuyang bersyon ng MCP

Sinuri noong **2026-12-04 (UTC)** batay sa mga opisyal na mapagkukunan sa ibaba. Mga target ito sa
paglipat, hindi pahayag na nailipat na ang bawat halimbawa.
Parehong tinutukoy ng pahina ng detalye at kumpletong inilathalang kasaysayan ng mga release
na **2026-07-28** ang pinakabagong matatag na rebisyon. Huwag mag-target ng
draft o release candidate.

| Bahagi | Target na bersyon | Suporta sa protocol o patakaran sa runtime | Opisyal na mapagkukunan |
|---|---|---|---|
| Espesipikasyon ng MCP | `2026-07-28` | Kasalukuyang matatag na rebisyon | [Espesipikasyon](https://modelcontextprotocol.io/specification/2026-07-28), [mga release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [talaan ng mga pagbabago](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Gamitin ang kasalukuyang `MCPServer` API at tiyakin ang target na protocol | [Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Gamitin ang mga modular na client, server, at core package; huwag gamitin ang lumang adapter para sa mga bagong halimbawa | [Release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node adapter | `2.1.2` | May sarili nitong pagkakasunod-sunod ng bersyon ang mga release ng adapter | [Mga bersyon ng SDK package](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Tiyakin ang modernong discovery at negosasyon sa bawat request, hindi lang ang bersyon ng package; inaayos ng 2.4.1 (2026-12-04) ang serialization ng annotated-content, isinusulat ang mga property na tinukoy ng user na null, at inaayos ang dobleng base64 sa sampling; hiwalay na `ModelContextProtocol.Extensions.Tasks` 2.4.1 package (dependency na may eksaktong bersyon) | [Release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Gamitin ang `io.modelcontextprotocol.modern`; hindi target ang lumang API | [Release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Tahasan piliin ang `MODERN` ; hindi patunay ng pagsunod ang lumang default | [Release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Tiyakin ang gawi sa target na protocol pagkatapos ilipat ang API | [Release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, kung kailangan ng pamalit na Go | `1.9.0` | Sumusuporta sa target na rebisyon; huwag magdagdag ng ibang wika nang walang partikular na dahilan sa aralin | [Release](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Gamitin ang matatag na release na ito, hindi ang mas lumang default ng package mirror | [Release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Upstream conformance suite | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Naka-pin sa [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); itinatala bilang baseline ang mga inaasahang pagkabigo sa [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Pre-release pin ito: ang npm `latest` tag (`0.1.16`) ay nauna sa `2026-07-28` at wala itong requirement set para rito. I-pin muli sa matatag na release kapag may sumaklaw na rito `2026-07-28` | [Conformance repository](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Sinuri ang pinakabagong LTS release; gamitin ang parehong target sa mga tagubilin ng halimbawa at sa CI | [Indeks ng mga release](https://nodejs.org/dist/index.json) |
| .NET SDK / runtime | `10.0.404` / `10.0.15` | Kasalukuyang aktibong LTS channel; i-target ang `net10.0` | [Metadata ng release](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | 25 ang pinakabagong pamilya ng LTS Java | [Mga pamilya ng LTS](https://api.adoptium.net/v3/info/available_releases), [release](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Sinusuportahang release ng CPython na pinili para sa reproducible na validation ng halimbawa; hindi ito pahayag na 3.13 ang pinakabagong minor release | [Mga release ng Windows](https://www.python.org/downloads/windows/), [release](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Sinuri ang kasalukuyang matatag na compiler | [Manifest ng stable channel](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Dapat nakasaad sa bawat kasalukuyang aralin at README ng halimbawa ang:

> Ang araling ito ay para sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang [talaan ng mga pagbabago sa rebisyon](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
bilang checklist sa paglipat. Hindi sapat ang pag-upgrade lang ng SDK: subukan ang
`server/discover`, metadata ng request, `resultType`, mga error sa bersyon, at bawat
feature na inilalantad ng halimbawa. I-upgrade o palitan ang mga halimbawa sa halip na ipakita ang
lumang gawi ng protocol bilang kasalukuyan. Panatilihing nakikita ang mga hindi maiiwasang hadlang at
markahang HINDI NASURI **UNVERIFIED** kasama ang dahilan.

Magkakaibang tanong ang sinasagot ng matagumpay na tawag sa MCP Inspector, matagumpay na package restore, at pumasa na upstream conformance scenario: “sumasagot ba ang kapantay sa tawag na ito?”, “nalulutas ba ang mga package na ito?”, at “natutugunan ba ng implementasyong ito ang mga pagsusuri sa sitwasyong ito?” Huwag ituring ang isa bilang ebidensiya para sa iba.
Magkakaibang tanong ang sinasagot ng matagumpay na tawag sa MCP Inspector, matagumpay na package restore, at pumasa na upstream conformance scenario: “sumasagot ba ang kapantay sa tawag na ito?”, “nalulutas ba ang mga package na ito?”, at “natutugunan ba ng implementasyong ito ang mga pagsusuri sa sitwasyong ito?” Huwag ituring ang isa bilang ebidensiya para sa iba.
Magkakaibang tanong ang sinasagot ng matagumpay na tawag sa MCP Inspector, matagumpay na package restore, at pumasa na upstream conformance scenario: “sumasagot ba ang kapantay sa tawag na ito?”, “nalulutas ba ang mga package na ito?”, at “natutugunan ba ng implementasyong ito ang mga pagsusuri sa sitwasyong ito?” Huwag ituring ang isa bilang ebidensiya para sa iba.
Huwag ipakitang ebidensiya ang isa para sa iba.
Huwag ipakitang ebidensiya ang isa para sa iba.

**Kasaysayan ng pag-audit:** Nananatili sa kasaysayan ang mga naunang audit at pagsusuri sa kakulangan na may petsa para sa traceability.
Kung hindi magkatugma ang mas bagong audit o talahanayang ito at ang mas luma, mananaig ang mas bagong pinagmulan na may petsa. Tahasang sabihin ito kapag ina-update ang
pahina na bumabanggit ng mas lumang audit, sa halip na burahin ang naunang tala.
pahina na bumabanggit ng mas lumang audit, sa halip na burahin ang naunang tala.

## Mga Utos sa Pag-setup

Nakatuon ang repositoryong ito sa dokumentasyon. Karamihan sa pag-setup ay nagaganap sa loob ng mga indibidwal na halimbawang proyekto at lab.

### Pag-setup ng Repositoryo

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Paggawa sa mga Halimbawang Proyekto

Matatagpuan ang mga halimbawang proyekto sa:
- `03-GettingStarted/samples/` Mga halimbawang para sa partikular na wika
- `03-GettingStarted/01-first-server/solution/` Mga unang implementasyon ng server
- `03-GettingStarted/02-client/solution/` Mga implementasyon ng client
- `11-MCPServerHandsOnLabs/` Mga komprehensibong lab para sa integrasyon ng database

May sariling mga tagubilin sa pag-setup ang bawat halimbawang proyekto:

#### TypeScript/Mga Proyektong JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Mga Proyektong Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Mga Proyektong Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Workflow sa Pag-develop

### Kahandaan sa MCP 7-28

#### Checklist ng kahandaan ng repositoryo

- [x] **Kalinawan para sa mga bagong contributor**: Tinutukoy ng file na ito ang layunin ng repositoryo,
  istruktura, mga tuntunin sa kontribusyon, at mga landas sa pag-setup ng halimbawa.
- [x] **Mga utos sa build/test/at lint kasama ang eksaktong mga flag**:
  - Lint ng dokumentasyon ng repositoryo:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit ng pattern ng link sa dokumentasyon ng repositoryo:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validation ng halimbawa ng TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validation ng halimbawa ng Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validation ng halimbawa ng Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Isang makatotohanang workflow na maaaring gawing MCP tool**:
  `validate_curriculum_change`
- [x] **Tahasan ang mga input/at output** (tingnan ang espesipikasyon sa ibaba).
- [x] **Nakadokumento ang mga pahintulot at paraan ng pagpalya** (tingnan ang espesipikasyon sa ibaba).
- [x] **Tahasan ang pagiging masusubukan sa CI** (mga deterministikong utos, tahasang
  mga exit code, at output na nababasa ng makina).

#### Kandidatong workflow ng MCP tool: `validate_curriculum_change`

##### Layunin

I-validate ang mga pagbabago sa dokumentasyon ng kurikulum at ang kalusugan ng kinatawang sample code
bago ang merge.

##### Mga Input

- `changed_paths: string[]` (kinakailangan) - mga relatibong path na binago sa PR.
- `run_docs_lint: boolean` (default `true`)
- `run_links_audit: boolean` (default `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (lahat bilang default `false`)

##### Mga Output

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Mga Pahintulot

- Magbasa ng mga file sa workspace at magsulat ng mga artifact na ginawa ng tool (hal., mga ulat ng lint
  mga log ng test) lamang; walang pagsusulat sa `translations/` o
  `translated_images/`.
- Magpatakbo ng mga lokal na shell command.
- Opsyonal na access sa network para lang sa package restore (`npm ci`,
  `python -m pip install`, `mvn` paglutas ng dependency).
- Walang pahintulot na mag-push, mag-merge, o magbago ng `translations/` o
  `translated_images/`.

##### Mga paraan ng pagpalya

- `E_NO_INPUT_PATHS`: `changed_paths` walang laman.
- `E_INVALID_PATH`: lumalabas sa root ng repositoryo ang input path.
- `E_LINT_FAILED`: nagbalik ng non-zero ang markdown lint.
- `E_LINK_AUDIT_FAILED`: nagbalik ng non-zero ang link audit command.
- `E_SAMPLE_TEST_FAILED`: ang sample test/o build ay nagbalik ng non-zero.
- `E_TIMEOUT`: lumampas ang command sa itinakdang timeout.

##### Inirerekomendang kontrata ng CI

Para i-automate ang validation, mag-configure ng CI job na:

- Tumatakbo kapag may pull request na bumabago sa `*.md`, sample code, o file na ito.
- Nagpapatakbo ng eksaktong mga utos na nakalista sa itaas.
- Nagtatabi ng mga log bilang artifact.
- Nagpapabigo sa job kapag non-zero ang anumang exit code.

#### Kung maglalabas ka ng MCP server mula sa repositoryong ito

- [ ] Basahin ang panghuling MCP `2026-07-28` talaan ng mga pagbabago:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Tiyaking sinusuportahan ng napiling SDK release ang MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Alisin ang mga palagay tungkol sa session at handshake; ituring na
  sariling-sapat ang bawat request:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Ipadala ang `Mcp-Method` at `Mcp-Name` mga header para sa mga raw HTTP request:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Ibalik ang Invalid Params (`-32602`) kapag walang resource.
- [ ] Ilipat ang mga hindi na ginagamit na Roots, Sampling, Logging, at Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Gamitin ang extension na Tasks sa halip na ang dating eksperimental na core API:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Suriin ang awtorisasyon para sa pagpapatibay ng OAuth at OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Istruktura ng Dokumentasyon

- **Mga Module 00-12**: Pangunahing nilalaman ng kurikulum ayon sa pagkakasunod-sunod (ang module 12 ay `12-tooling`)
- **mga pagsasalin/**: Mga bersyong para sa partikular na wika (awtomatikong binubuo, huwag direktang i-edit)
- **translated_images/**: Mga lokal na bersyon ng larawan (awtomatikong binubuo)
- **images//**: Mga pinagmulang larawan at diagram

### Paggawa ng mga Pagbabago sa Dokumentasyon

1. I-edit lamang ang mga English markdown file sa mga root module directory (00-12)
2. I-update ang mga larawan sa direktoryong `images/` kung kinakailangan
3. Awtomatikong bubuo ng mga pagsasalin ang co-op-translator GitHub Action
4. Muling binubuo ang mga pagsasalin kapag nag-push sa main branch

### Paggawa sa mga Pagsasalin

- **Awtomatikong Pagsasalin**: Pinangangasiwaan ng workflow ng GitHub Actions ang lahat ng pagsasalin
- **HUWAG manu-manong i-edit ang** mga file sa direktoryong `translations/` ito
- Naka-embed sa bawat isinaling file ang metadata ng pagsasalin
- Mga sinusuportahang wika: mahigit 48 wika, kabilang ang Arabic, Chinese, French, German, Hindi, Japanese, Korean, Portuguese, Russian, Spanish, at marami pang iba

## Mga Tagubilin sa Pagsubok

### Validation ng Dokumentasyon

Dahil pangunahing repositoryo ito ng dokumentasyon, nakatuon ang pagsubok sa:

1. **Audit ng Pattern ng Link**: Ilista ang mga Markdown link para masuri

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validation ng Halimbawang Code**: Subukan kung nako-compile ang mga halimbawa ng code/at patakbuhin ang

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint ng Markdown**: Suriin ang pagkakapare-pareho ng format

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Pagsubok sa Halimbawang Proyekto

May sariling paraan ng pagsubok ang bawat halimbawang partikular sa wika:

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

## Mga Alituntunin sa Estilo ng Code

### Estilo ng Dokumentasyon

- Gumamit ng malinaw at madaling maunawaang wika para sa mga baguhan
- Magsama ng mga halimbawa ng code sa maraming wika kung naaangkop
- Sundin ang pinakamahuhusay na kasanayan sa Markdown:
  - Gumamit ng mga header na istilong ATX (`#` sintaks)
  - Gumamit ng mga code block na may bakod at mga identifier ng wika
  - Magsama ng mapaglarawang alt text para sa mga larawan
  - Panatilihing makatwiran ang haba ng mga linya (walang mahigpit na limitasyon, pero gumamit ng mabuting pagpapasya)

### Estilo ng mga Halimbawa ng Code

#### TypeScript/JavaScript
- Gumamit ng ES modules (`import`/`export`)
- Sundin ang mga kumbensiyon ng strict mode ng TypeScript
- Magsama ng mga type annotation
- Itakda ang target sa ES2022

#### Python
- Sundin ang mga alituntunin sa estilo ng PEP 8
- Gumamit ng mga type hint kung naaangkop
- Magsama ng mga docstring para sa mga function at class
- Gumamit ng mga makabagong feature ng Python (3.10+, ang minimum na sinusuportahan ng `mcp` SDK)

#### Java
- Sundin ang mga kumbensiyon ng Spring Boot
- Gumamit ng mga feature ng Java 21
- Sundin ang karaniwang istruktura ng proyekto ng Maven
- Magsama ng mga komento sa Javadoc

### Organisasyon ng mga File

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

## Pagbuo at Pag-deploy

### Pag-deploy ng Dokumentasyon

Gumagamit ang repository ng GitHub Pages o katulad nito para sa pagho-host ng dokumentasyon (kung naaangkop). Magti-trigger ang mga pagbabago sa main branch ng:

1. Daloy ng trabaho sa pagsasalin (`.github/workflows/co-op-translator.yml`)
2. Awtomatikong pagsasalin ng lahat ng English markdown file
3. Lokalisasyon ng mga larawan kung kinakailangan

### Hindi Kinakailangan ang Proseso ng Pagbuo

Pangunahing naglalaman ang repository na ito ng dokumentasyong Markdown. Hindi kailangan ng compilation o hakbang sa pagbuo para sa pangunahing nilalaman ng kurikulum.

### Pag-de-deploy ng mga Halimbawang Proyekto

Maaaring may mga tagubilin sa pag-deploy ang mga indibidwal na halimbawang proyekto:
- Tingnan ang `03-GettingStarted/09-deployment/` para sa gabay sa pag-deploy ng MCP server
- Mga halimbawa ng pag-de-deploy ng Azure Container Apps sa `11-MCPServerHandsOnLabs/`

## Mga Alituntunin sa Pag-aambag

### Proseso ng Pull Request

1. **I-fork at I-clone**: I-fork ang repository at i-clone ang iyong fork sa iyong lokal na makina
2. **Gumawa ng Branch**: Gumamit ng mga mapaglarawang pangalan ng branch (hal., `fix/typo-module-3`, `add/python-example`)
3. **Gumawa ng mga Pagbabago**: I-edit lamang ang mga English markdown file (hindi ang mga salin)
4. **Subukan nang Lokal**: Tiyaking tama ang pag-render ng Markdown
5. **Magsumite ng PR**: Gumamit ng malinaw na mga pamagat at paglalarawan ng PR
6. **CLA**: Lagdaan ang Microsoft Contributor License Agreement kapag hiniling

### Format ng Pamagat ng PR

Gumamit ng malinaw at mapaglarawang mga pamagat:
- `[Module XX] Brief description` para sa mga pagbabagong partikular sa module
- `[Samples] Description` para sa mga pagbabago sa halimbawang code
- `[Docs] Description` para sa mga pangkalahatang update sa dokumentasyon

### Mga Maaaring Ambagan

- Mga pag-aayos ng bug sa dokumentasyon o mga halimbawa ng code
- Mga bagong halimbawa ng code sa iba pang wika
- Mga paglilinaw at pagpapahusay sa umiiral na nilalaman
- Mga bagong case study o praktikal na halimbawa
- Mga ulat ng isyu tungkol sa malabo o maling nilalaman

### Mga Hindi Dapat Gawin

- Huwag direktang mag-edit ng mga file sa `translations/` direktoryo
- Huwag i-edit ang `translated_images/` direktoryo
- Huwag magdagdag ng malalaking binary file nang walang talakayan
- Huwag baguhin ang mga file ng daloy ng trabaho sa pagsasalin nang walang pakikipag-ugnayan

## Mga Karagdagang Tala

### Pagpapanatili ng Repository

- **Talaan ng mga Pagbabago**: Nakadokumento ang lahat ng mahahalagang pagbabago sa `changelog.md`
- **Gabay sa Pag-aaral**: Gamitin ang `study_guide.md` para sa pangkalahatang-ideya ng nabigasyon sa kurikulum
- **Mga Template ng Isyu**: Gumamit ng mga template ng isyu ng GitHub para sa mga ulat ng bug at kahilingan ng feature
- **Kodigo ng Asal**: Dapat sundin ng lahat ng contributor ang Microsoft Open Source Code of Conduct

### Landas ng Pag-aaral

Sundin ang mga module nang sunod-sunod (00-12) para sa pinakamainam na pag-aaral:
1. **00-02**: Mga Pangunahing Kaalaman (Panimula, Mga Pangunahing Konsepto, Seguridad)
2. **03**: Pagsisimula sa pamamagitan ng praktikal na implementasyon
3. **04-05**: Praktikal na implementasyon at mga advanced na paksa
4. **06-10**: Komunidad, pinakamahuhusay na kasanayan, at mga aplikasyon sa totoong mundo
5. **11**: Mga komprehensibong lab para sa integrasyon ng database (13 magkakasunod na lab)
6. **12**: Mga tool para sa pagbuo ng MCP

### Mga Mapagkukunan ng Suporta

- **Dokumentasyon**: https://modelcontextprotocol.io/
- **Espesipikasyon**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Komunidad at talakayan**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Mga Kaugnay na Kurso**: Tingnan ang README.md para sa iba pang landas ng pag-aaral ng Microsoft

### Karaniwang Pag-troubleshoot

**T: Hindi pumapasa sa pagsusuri ng pagsasalin ang PR ko**
S: Tiyaking mga English markdown file lamang sa mga direktoryo ng root module ang in-edit mo, hindi ang mga isinaling bersyon.

**T: Paano ako magdaragdag ng bagong wika?**
S: Pinamamahalaan ang suporta sa wika sa pamamagitan ng daloy ng trabaho ng co-op-translator. Magbukas ng isyu para talakayin ang pagdaragdag ng mga bagong wika.

**T: Hindi gumagana ang mga halimbawa ng code**
S: Tiyaking sinunod mo ang mga tagubilin sa pag-set up sa README ng partikular na halimbawa. Suriin kung naka-install ang mga tamang bersyon ng mga dependency.

**T: Hindi lumalabas ang mga larawan**
S: Tiyaking relative ang mga path ng larawan at gumagamit ang mga ito ng forward slash. Dapat nasa `images/` direktoryo o `translated_images/` para sa mga isinaling bersyon.

### Mga Pagsasaalang-alang sa Pagganap

- Maaaring abutin ng ilang minuto bago makumpleto ang daloy ng trabaho sa pagsasalin
- Dapat i-optimize ang malalaking larawan bago mag-commit
- Panatilihing nakatuon at makatwiran ang laki ng bawat markdown file
- Gumamit ng mga relative link para mas madaling mailipat

### Pamamahala ng Proyekto

Sinusunod ng proyektong ito ang mga kasanayan ng Microsoft sa open source:
- Lisensyang MIT para sa code at dokumentasyon
- Microsoft Open Source Code of Conduct
- Kinakailangan ang CLA para sa mga kontribusyon
- Mga isyung pangseguridad: Sundin ang mga alituntunin sa SECURITY.md
- Suporta: Tingnan ang SUPPORT.md para sa mga mapagkukunan ng tulong

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->