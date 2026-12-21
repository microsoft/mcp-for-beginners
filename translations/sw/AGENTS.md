# AGENTS.md

## Muhtasari wa Mradi

**MCP kwa Wanaoanza** ni mtaala wa elimu wa chanzo huria wa kujifunza Model Context Protocol (MCP) - mfumo sanifu wa mwingiliano kati ya modeli za AI na programu za mteja. Hifadhi hii inatoa nyenzo kamili za kujifunzia zenye mifano ya msimbo ya vitendo katika lugha mbalimbali za programu.

### Teknolojia Muhimu

- **Lugha za Programu**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Mifumo na SDK**: 
  - SDK ya MCP ya moduli (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, iliyokuwa ikiitwa FastMCP) kwa Python
  - LangChain4j (Java)
- **Hifadhidata**: PostgreSQL yenye kiendelezi cha pgvector
- **Majukwaa ya Wingu**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Zana za Kuunda**: npm, Maven, pip, Cargo
- **Nyaraka**: Markdown yenye tafsiri ya kiotomatiki kwa lugha nyingi (zaidi ya lugha 48)

### Usanifu

- **Moduli 13 za mtaala (00-12)**: Njia ya kujifunza kwa mfuatano kutoka misingi hadi mada za juu
- **Maabara za Vitendo**: Mazoezi ya vitendo yenye msimbo kamili wa suluhisho katika lugha nyingi
- **Miradi ya Mifano**: Utekelezaji unaofanya kazi wa seva na mteja wa MCP
- **Mfumo wa Tafsiri**: Mtiririko wa kazi wa kiotomatiki wa GitHub Actions kwa usaidizi wa lugha nyingi
- **Rasilimali za Picha**: Saraka kuu ya picha yenye matoleo yaliyotafsiriwa

## Matoleo ya sasa ya MCP

Yamekaguliwa tarehe **2026-12-04 (UTC)** kwa kulinganisha na vyanzo rasmi vilivyo hapa chini. Haya ni
malengo ya uhamishaji, si madai kwamba kila mfano tayari umehamishwa.
Ukurasa mkuu wa vipimo na historia kamili ya matoleo yaliyochapishwa
yote yanatambua **2026-07-28** kuwa marekebisho thabiti ya hivi karibuni. Usilenge
rasimu au toleo tarajiwa.

| Kipengele | Toleo lengwa | Usaidizi wa itifaki au sera ya mazingira ya utekelezaji | Chanzo rasmi |
|---|---|---|---|
| Vipimo vya MCP | `2026-07-28` | Marekebisho thabiti ya sasa | [Vipimo](https://modelcontextprotocol.io/specification/2026-07-28), [matoleo](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [orodha ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK ya Python (`mcp`) | `2.3.0` | Tumia `MCPServer` API ya sasa na uthibitishe itifaki lengwa | [Toleo](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK ya JavaScript | `2.4.0` | Tumia vifurushi vya moduli vya mteja, seva na msingi; usitumie adapta ya zamani kwa mifano mipya | [Toleo](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/adapta ya Node ya JavaScript | `2.1.2` | Matoleo ya adapta yana mfuatano wake wa nambari za matoleo | [Matoleo ya vifurushi vya SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Thibitisha ugunduzi wa kisasa na makubaliano kwa kila ombi, si toleo la kifurushi pekee; 2.4.1 (2026-12-04) inarekesha ufululishaji wa maudhui yenye maelezo, huandika sifa zilizobainishwa na mtumiaji zenye thamani ya null, na kurekebisha usimbaji wa base64 mara mbili katika sampling; kiendelezi cha Tasks ni kifurushi tofauti cha `ModelContextProtocol.Extensions.Tasks` 2.4.1 (tegemezi la toleo halisi) | [Toleo](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK ya Java | `2.2.0` | Tumia `io.modelcontextprotocol.modern`; API ya zamani si lengwa | [Toleo](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Chagua `MODERN` waziwazi; chaguo-msingi la zamani halithibitishi ulinganifu | [Toleo](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK ya Rust (`rmcp`) | `3.12.1` | Thibitisha tabia ya itifaki lengwa baada ya kuhamisha API | [Toleo](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK ya Go, ikiwa mbadala unahitaji Go | `1.9.0` | Inaauni marekebisho lengwa; usiongeze lugha nyingine bila sababu mahususi ya somo | [Toleo](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Tumia toleo hili thabiti, si chaguo-msingi la zamani la kioo cha vifurushi | [Toleo](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Seti ya majaribio ya ulinganifu ya chanzo | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Imefungwa kwa toleo maalumu katika [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); kushindwa kunakotarajiwa kumewekwa kama msingi katika [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Kufunga toleo la kabla ya kutolewa: lebo ya npm `latest` ya (`0.1.16`) ilitangulia `2026-07-28` na haina seti ya mahitaji yake. Funga tena kwa toleo thabiti litakapopatikana linaloshughulikia `2026-07-28` | [Hifadhi ya ulinganifu](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Toleo la hivi karibuni la LTS limekaguliwa; tumia lengwa lilelile katika maelekezo ya mifano na CI | [Orodha ya matoleo](https://nodejs.org/dist/index.json) |
| SDK ya .NET / mazingira ya utekelezaji | `10.0.404` / `10.0.15` | Mkondo wa sasa unaotumika wa LTS; lenga `net10.0` | [Metadata ya toleo](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Familia ya hivi karibuni ya Java yenye LTS ni 25 | [Familia za LTS](https://api.adoptium.net/v3/info/available_releases), [toleo](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Toleo la CPython linalotumika limechaguliwa kwa uthibitishaji wa mifano unaoweza kurudiwa; hili si dai kwamba 3.13 ndilo toleo dogo jipya zaidi | [Matoleo ya Windows](https://www.python.org/downloads/windows/), [toleo](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Kompaila thabiti ya sasa imekaguliwa | [Manifesti ya mkondo thabiti](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Kila somo la sasa na README ya mfano lazima ieleze:

> Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia [orodha ya mabadiliko ya marekebisho](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
kama orodha ya ukaguzi wa uhamishaji. Kuboresha SDK pekee hakutoshi: jaribu
`server/discover`, metadata ya maombi, `resultType`, makosa ya toleo, na kila
kipengele ambacho mfano unatoa. Boresha au badilisha mifano badala ya kuwasilisha
tabia ya itifaki ya zamani kama ya sasa. Weka vizuizi visivyoweza kuepukika wazi na
weka alama kwa ukaguzi ambao haujatekelezwa **UNVERIFIED** pamoja na sababu yake.

Mwito unaofaulu katika MCP Inspector, urejeshaji wa vifurushi unaofaulu, na
jaribio la ulinganifu la chanzo linalofaulu hujibu maswali matatu tofauti: "je,
mwenzake anajibu mwito huu?", "je, vifurushi hivi vinapatikana?", na "je,
utekelezaji huu unatimiza ukaguzi wa jaribio hili?". Usiwasilishe moja kama ushahidi
wa jingine.

**Historia ya ukaguzi:** Ukaguzi wa awali wenye tarehe na uchambuzi wa mapungufu unabaki katika historia
kwa madhumuni ya ufuatiliaji. Ukaguzi mpya zaidi au jedwali hili linapotofautiana na la
zamani, chanzo chenye tarehe mpya zaidi ndicho kinachotumika. Eleza hivyo wazi unaposasisha
ukurasa unaotaja ukaguzi wa zamani, badala ya kufuta rekodi ya awali.

## Amri za Usanidi

Hii ni hifadhi inayolenga nyaraka. Usanidi mwingi hufanyika ndani ya miradi ya mifano na maabara husika.

### Usanidi wa Hifadhi

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Kufanya Kazi na Miradi ya Mifano

Miradi ya mifano inapatikana katika:
- `03-GettingStarted/samples/` - Mifano mahususi ya lugha
- `03-GettingStarted/01-first-server/solution/` - Utekelezaji wa kwanza wa seva
- `03-GettingStarted/02-client/solution/` - Utekelezaji wa mteja
- `11-MCPServerHandsOnLabs/` - Maabara kamili za ujumuishaji wa hifadhidata

Kila mradi wa mfano una maelekezo yake ya usanidi:

#### TypeScript/Miradi ya JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Miradi ya Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Miradi ya Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Mtiririko wa Kazi wa Maendeleo

### Utayari wa MCP 7-28

#### Orodha ya ukaguzi wa utayari wa hifadhi

- [x] **Uwazi kwa wachangiaji wapya**: Faili hili linafafanua madhumuni ya hifadhi,
  muundo, kanuni za uchangiaji, na njia za usanidi wa mifano.
- [x] **Amri za kuunda/kupima/na kukagua lint zenye flags kamili**:
  - Lint ya nyaraka za hifadhi:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Ukaguzi wa mifumo ya viungo vya nyaraka za hifadhi:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Uthibitishaji wa mifano ya TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Uthibitishaji wa mifano ya Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Uthibitishaji wa mifano ya Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Mtiririko mmoja halisi wa kazi unaoweza kuwa zana ya MCP**:
  `validate_curriculum_change`
- [x] **Ingizo/matokeo yameelezwa wazi** (tazama vipimo hapa chini).
- [x] **Ruhusa na namna za kushindwa zimeandikwa** (tazama vipimo hapa chini).
- [x] **Uwezo wa kupimwa katika CI umeelezwa wazi** (amri zenye matokeo yanayotabirika,
  misimbo ya kuondoka iliyoelezwa wazi, na matokeo yanayosomeka na mashine).

#### Mtiririko wa kazi unaopendekezwa kwa zana ya MCP: `validate_curriculum_change`

##### Lengo

Thibitisha mabadiliko ya nyaraka za mtaala na hali ya msimbo
wa mifano wakilishi kabla ya kuunganisha.

##### Ingizo

- `changed_paths: string[]` (linahitajika) - njia linganifu zilizobadilishwa katika PR.
- `run_docs_lint: boolean` (chaguo-msingi `true`)
- `run_links_audit: boolean` (chaguo-msingi `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (chaguo-msingi ni zote `false`)

##### Matokeo

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Ruhusa

- Soma faili za eneo la kazi na uandike tu matokeo yaliyotengenezwa na zana (kwa mfano, ripoti
  za lint, kumbukumbu za majaribio) ; usiandike katika `translations/` au
  `translated_images/`.
- Tekeleza amri za shell za ndani.
- Ufikiaji wa mtandao wa hiari kwa urejeshaji wa vifurushi pekee (`npm ci`,
  `python -m pip install`, `mvn` utatuzi wa vitegemezi).
- Hakuna ruhusa ya kusukuma, kuunganisha, au kubadilisha `translations/` au
  `translated_images/`.

##### Namna za kushindwa

- `E_NO_INPUT_PATHS`: `changed_paths` tupu.
- `E_INVALID_PATH`: njia ya ingizo inatoka nje ya mzizi wa hifadhi.
- `E_LINT_FAILED`: lint ya Markdown inaishia na msimbo usio sifuri.
- `E_LINK_AUDIT_FAILED`: amri ya ukaguzi wa viungo inaishia na msimbo usio sifuri.
- `E_SAMPLE_TEST_FAILED`: jaribio la mfano/uundaji unaishia na msimbo usio sifuri.
- `E_TIMEOUT`: amri imezidi muda wa kusubiri uliosanidiwa.

##### Mkataba unaopendekezwa wa CI

Ili kufanya uthibitishaji kiotomatiki, sanidi kazi ya CI ambayo:

- Inaanzishwa na maombi ya kuvuta yanayogusa `*.md`, msimbo wa mifano, au faili hili.
- Inatekeleza amri kamili zilizoorodheshwa hapo juu.
- Inahifadhi kumbukumbu kama matokeo ya kazi.
- Inashindwa kwa msimbo wowote wa kuondoka usio sifuri.

#### Ikiwa unasambaza seva ya MCP kutoka hifadhi hii

- [ ] Soma orodha ya mwisho ya mabadiliko ya MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Thibitisha kwamba toleo lililochaguliwa la SDK linaunga mkono MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Ondoa dhana kuhusu vipindi na handshake; lichukulie kila ombi kama
  linalojitosheleza:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Tuma vichwa vya `Mcp-Method` na `Mcp-Name` kwa maombi ghafi ya HTTP:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Rudisha Invalid Params (`-32602`) kwa rasilimali inayokosekana.
- [ ] Hamisha Roots, Sampling, Logging, na Dynamic Client
  Registration zilizopitwa na wakati:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Tumia kiendelezi cha Tasks badala ya API ya msingi ya majaribio ya zamani:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Kagua uidhinishaji kwa ajili ya kuimarisha usalama wa OAuth na OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Muundo wa Nyaraka

- **Moduli 00-12**: Maudhui ya msingi ya mtaala kwa mpangilio wa mfuatano (moduli ya 12 ni `12-tooling`)
- **translations/**: Matoleo mahususi ya lugha (yanatengenezwa kiotomatiki, usiyahariri moja kwa moja)
- **translated_images/**: Matoleo ya picha yaliyotafsiriwa (yanatengenezwa kiotomatiki)
- **images/**: Picha za asili na michoro

### Kufanya Mabadiliko kwenye Nyaraka

1. Hariri faili za Markdown za Kiingereza pekee katika saraka kuu za moduli (00-12)
2. Sasisha picha katika saraka ya `images/` ikihitajika
3. GitHub Action ya co-op-translator itatengeneza tafsiri kiotomatiki
4. Tafsiri zinatengenezwa upya mabadiliko yanaposukumwa kwenye tawi kuu

### Kufanya Kazi na Tafsiri

- **Tafsiri ya Kiotomatiki**: Mtiririko wa kazi wa GitHub Actions unashughulikia tafsiri zote
- **USIHARIRI mwenyewe** faili zilizo katika saraka ya `translations/` hiyo
- Metadata ya tafsiri imepachikwa katika kila faili lililotafsiriwa
- Lugha zinazoungwa mkono: zaidi ya lugha 48 zikiwemo Kiarabu, Kichina, Kifaransa, Kijerumani, Kihindi, Kijapani, Kikorea, Kireno, Kirusi, Kihispania, na nyingine nyingi

## Maelekezo ya Upimaji

### Uthibitishaji wa Nyaraka

Kwa kuwa hii kimsingi ni hifadhi ya nyaraka, upimaji unalenga:

1. **Ukaguzi wa Mifumo ya Viungo**: Orodhesha viungo vya Markdown kwa ajili ya mapitio

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Uthibitishaji wa Mifano ya Msimbo**: Jaribu kama mifano ya msimbo inakompailiwa/inatekelezwa

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Ukaguzi wa Lint wa Markdown**: Kagua uthabiti wa uumbizaji

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Upimaji wa Miradi ya Mifano

Kila mfano mahususi wa lugha una mbinu yake ya upimaji:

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

## Miongozo ya Mtindo wa Msimbo

### Mtindo wa Nyaraka

- Tumia lugha iliyo wazi na rahisi kwa wanaoanza
- Jumuisha mifano ya msimbo katika lugha nyingi inapofaa
- Fuata mbinu bora za Markdown:
  - Tumia vichwa vya mtindo wa ATX (`#` sintaksia)
  - Tumia vizuizi vya msimbo vilivyotenganishwa kwa alama za nyuma na vitambulishi vya lugha
  - Jumuisha maandishi mbadala yanayoeleza picha
  - Dumisha urefu unaofaa wa mistari (hakuna kikomo kisichobadilika, lakini tumia busara)

### Mtindo wa Sampuli za Msimbo

#### TypeScript/JavaScript
- Tumia moduli za ES (`import`/`export`)
- Fuata kanuni za hali kali za TypeScript
- Jumuisha vidokezo vya aina
- Lenga ES2022

#### Python
- Fuata miongozo ya mtindo ya PEP 8
- Tumia vidokezo vya aina inapofaa
- Jumuisha nyaraka za docstring kwa vitendaji na madarasa
- Tumia vipengele vya kisasa vya Python (3.10+, kiwango cha chini kinachoungwa mkono na `mcp` SDK)

#### Java
- Fuata kanuni za Spring Boot
- Tumia vipengele vya Java 21
- Fuata muundo wa kawaida wa mradi wa Maven
- Jumuisha maoni ya Javadoc

### Upangaji wa Faili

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

## Ujenzi na Usambazaji

### Usambazaji wa Nyaraka

Hifadhi hii hutumia GitHub Pages au huduma inayofanana kupangisha nyaraka (ikiwa inatumika). Mabadiliko kwenye tawi kuu huanzisha:

1. Mtiririko wa kazi wa tafsiri (`.github/workflows/co-op-translator.yml`)
2. Tafsiri otomatiki ya faili zote za Markdown za Kiingereza
3. Ujanibishaji wa picha inapohitajika

### Hakuna Mchakato wa Ujenzi Unaohitajika

Hifadhi hii ina nyaraka za Markdown hasa. Hakuna hatua ya uundaji au ujenzi inayohitajika kwa maudhui ya msingi ya mtaala.

### Usambazaji wa Miradi ya Mfano

Miradi mahususi ya mfano inaweza kuwa na maelekezo ya usambazaji:
- Tazama `03-GettingStarted/09-deployment/` kwa mwongozo wa usambazaji wa seva ya MCP
- Mifano ya usambazaji wa Azure Container Apps katika `11-MCPServerHandsOnLabs/`

## Miongozo ya Kuchangia

### Mchakato wa Ombi la Kuvuta (PR)

1. **Nakili Fork na Hifadhi Nakala**: Tengeneza fork ya hifadhi na unakili nakala yake kwenye kompyuta yako
2. **Unda Tawi**: Tumia majina ya matawi yanayoeleweka (k.m., `fix/typo-module-3`, `add/python-example`)
3. **Fanya Mabadiliko**: Hariri faili za Markdown za Kiingereza pekee (si tafsiri)
4. **Jaribu Kwenye Kompyuta Yako**: Thibitisha kuwa Markdown inaonyeshwa ipasavyo
5. **Wasilisha PR**: Tumia mada na maelezo ya PR yaliyo wazi
6. **CLA**: Saini Mkataba wa Leseni ya Wachangiaji wa Microsoft utakapoombwa

### Muundo wa Kichwa cha PR

Tumia vichwa vilivyo wazi na vinavyoeleza:
- `[Module XX] Brief description` kwa mabadiliko mahususi ya moduli
- `[Samples] Description` kwa mabadiliko ya msimbo wa mfano
- `[Docs] Description` kwa masasisho ya nyaraka kwa jumla

### Mambo ya Kuchangia

- Marekebisho ya hitilafu kwenye nyaraka au sampuli za msimbo
- Mifano mipya ya msimbo katika lugha za ziada
- Ufafanuzi na maboresho ya maudhui yaliyopo
- Uchunguzi kifani mpya au mifano ya vitendo
- Ripoti za matatizo kuhusu maudhui yasiyo wazi au yasiyo sahihi

### Mambo USIYOPASWA Kufanya

- Usihariri faili moja kwa moja katika `translations/` saraka
- Usihariri `translated_images/` saraka
- Usiongeze faili kubwa za mfumo wa jozi bila kujadiliana
- Usibadilishe faili za mtiririko wa kazi wa tafsiri bila uratibu

## Maelezo ya Ziada

### Matengenezo ya Hifadhi

- **Rekodi ya Mabadiliko**: Mabadiliko yote muhimu yameandikwa katika `changelog.md`
- **Mwongozo wa Masomo**: Tumia `study_guide.md` kwa muhtasari wa urambazaji wa mtaala
- **Violezo vya Matatizo**: Tumia violezo vya matatizo vya GitHub kuripoti hitilafu na kuomba vipengele
- **Kanuni za Maadili**: Wachangiaji wote lazima wafuate Kanuni za Maadili ya Microsoft Open Source

### Njia ya Kujifunza

Fuata moduli kwa mpangilio (00-12) kwa matokeo bora ya kujifunza:
1. **00-02**: Misingi (Utangulizi, Dhana Kuu, Usalama)
2. **03**: Kuanza kwa utekelezaji wa vitendo
3. **04-05**: Utekelezaji wa vitendo na mada za kina
4. **06-10**: Jumuiya, mbinu bora na matumizi halisi
5. **11**: Mafunzo ya kina ya maabara kuhusu ujumuishaji wa hifadhidata (maabara 13 zinazofuatana)
6. **12**: Zana za uundaji wa MCP

### Nyenzo za Usaidizi

- **Nyaraka**: https://modelcontextprotocol.io/
- **Vipimo Sanifu**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Jumuiya na majadiliano**: [Discord ya Microsoft Foundry](https://aka.ms/foundry/discord)
- **Kozi Zinazohusiana**: Tazama README.md kwa njia nyingine za kujifunza za Microsoft

### Utatuzi wa Matatizo ya Kawaida

**Swali: PR yangu inashindwa ukaguzi wa tafsiri**
Jibu: Hakikisha umehariri faili za Markdown za Kiingereza pekee katika saraka za moduli za msingi, si matoleo yaliyotafsiriwa.

**Swali: Ninawezaje kuongeza lugha mpya?**
Jibu: Usaidizi wa lugha unasimamiwa kupitia mtiririko wa kazi wa co-op-translator. Fungua tatizo ili kujadili kuongeza lugha mpya.

**Swali: Sampuli za msimbo hazifanyi kazi**
Jibu: Hakikisha umefuata maelekezo ya usanidi katika README ya sampuli husika. Hakikisha kuwa umesakinisha matoleo sahihi ya vitegemezi.

**Swali: Picha hazionekani**
Jibu: Thibitisha kuwa njia za picha ni za uhusiano na zinatumia mikwaju ya mbele. Picha zinapaswa kuwa katika saraka ya `images/` au `translated_images/` kwa matoleo yaliyowekwa katika lugha nyingine.

### Mazingatio ya Utendaji

- Mtiririko wa kazi wa tafsiri unaweza kuchukua dakika kadhaa kukamilika
- Picha kubwa zinapaswa kuboreshwa kabla ya kuwasilisha mabadiliko
- Zingatia mada moja na uwe na ukubwa unaofaa kwa kila faili ya Markdown
- Tumia viungo vya uhusiano ili kuboresha uwezo wa kuhamishika

### Utawala wa Mradi

Mradi huu unafuata mbinu za Microsoft za programu huria:
- Leseni ya MIT kwa msimbo na nyaraka
- Kanuni za Maadili ya Microsoft Open Source
- CLA inahitajika kwa michango
- Masuala ya usalama: Fuata miongozo ya SECURITY.md
- Usaidizi: Tazama SUPPORT.md kwa nyenzo za usaidizi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->