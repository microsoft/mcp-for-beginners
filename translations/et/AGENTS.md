# AGENTS.md

## Projekti ülevaade

**MCP algajatele** on avatud lähtekoodiga õppematerjal Model Context Protocoli õppimiseks (MCP) – standardiseeritud raamistik tehisintellekti mudelite ja klientrakenduste vaheliseks suhtluseks. See hoidla pakub põhjalikke õppematerjale koos praktiliste koodinäidetega mitmes programmeerimiskeeles.

### Põhitehnoloogiad

- **Programmeerimiskeeled**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Raamistikud ja SDK-d**: 
  - Modulaarne MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, varem FastMCP) Pythoni jaoks
  - LangChain4j (Java)
- **Andmebaasid**: PostgreSQL koos pgvector-laiendusega
- **Pilveplatvormid**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Järgutööriistad**: npm, Maven, pip, Cargo
- **Dokumentatsioon**: Markdown koos automaatse mitmekeelse tõlkimisega (üle 48 keele)

### Arhitektuur

- **13 õppekava moodulit (00-12)**: Järjestikune õpitee põhialustest edasijõudnud teemadeni
- **Praktilised laborid**: Praktilised harjutused koos täieliku lahenduskoodiga mitmes keeles
- **Näidisprojektid**: Töötavad MCP-serveri ja -kliendi teostused
- **Tõlkesüsteem**: Automaatne GitHub Actionsi töövoog mitmekeelse toe jaoks
- **Pildifailid**: Ühtne piltide kataloog koos tõlgitud versioonidega

## MCP praegused versioonid

Kontrollitud **2026-12-04 (UTC)** allpool toodud ametlike allikate põhjal. Need on
üleviimise sihtversioonid, mitte väide, et kõik näited on juba üle viidud.
Spetsifikatsiooni avaleht ja täielik avaldatud versiooniajalugu
osutavad mõlemad versioonile **2026-07-28** kui uusimale stabiilsele redaktsioonile. Ärge kasutage sihtversioonina
mustandit ega väljalaskekandidaati.

| Komponent | Sihtversioon | Protokolli tugi või käitusaja poliitika | Ametlik allikas |
|---|---|---|---|
| MCP spetsifikatsioon | `2026-07-28` | Praegune stabiilne redaktsioon | [Spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28), [väljalasked](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Pythoni SDK (`mcp`) | `2.3.0` | Kasutage praegust `MCPServer` API-t ja kontrollige sihtprotokolli | [Väljalase](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScripti/JavaScripti SDK | `2.4.0` | Kasutage modulaarseid kliendi-, serveri- ja põhikomplekte; ärge kasutage uutes näidetes pärandadapterit | [Väljalase](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScripti/JavaScripti Node-adapter | `2.1.2` | Adapteri väljalasetel on oma versioonijada | [SDK pakettide versioonid](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Kontrollige tänapäevast avastamist ja päringupõhist läbirääkimist, mitte ainult paketi versiooni; 2.4.1 (2026-12-04) parandab annoteeritud sisu serialiseerimist, kirjutab kasutaja määratud atribuutide väärtuseks nulli ning parandab sampling'u puhul kahekordse base64-kodeerimise; Tasks-laiendus on eraldi `ModelContextProtocol.Extensions.Tasks` 2.4.1 pakett (täpse versiooniga sõltuvus) | [Väljalase](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Kasutage `io.modelcontextprotocol.modern`; pärand-API ei ole sihtversioon | [Väljalase](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Valige `MODERN` selgesõnaliselt; pärandversiooni vaikevalik ei tõenda vastavust | [Väljalase](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Kontrollige pärast API üleviimist sihtprotokolli käitumist | [Väljalase](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, kui asendus vajab Go keelt | `1.9.0` | Toetab sihtredaktsiooni; ärge lisage uut keelt, kui selleks pole õppetunnipõhist põhjust | [Väljalase](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Kasutage seda stabiilset väljalaset, mitte vanemat paketihoidla vaikeversiooni | [Väljalase](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Ülesvoolu vastavustestide komplekt | `0.2.0-alpha.12` (sissekanne `c37eec888e1c6ff140af79987a40008548b7cc5f`) | fikseeritud failis [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); eeldatavad tõrked on baasjoonena määratletud failis [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Eelväljalaske fikseering: npm-i `latest` silt (`0.1.16`) on varasem kui `2026-07-28` ja selle jaoks puudub nõuete komplekt. Fikseerige versioon uuesti stabiilsele väljalaskele, kui mõni neist hõlmab `2026-07-28` | [Vastavuskatsete hoidla](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Kontrolliti uusimat LTS-väljalaset; kasutage sama sihtversiooni näidisjuhistes ja CI-s | [Väljalasete register](https://nodejs.org/dist/index.json) |
| .NET SDK / käituskeskkond | `10.0.404` / `10.0.15` | Praegune aktiivne LTS-kanal; sihtige versiooni `net10.0` | [Väljalaske metaandmed](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Uusim LTS-Java versiooniperekond on 25 | [LTS-versiooniperekonnad](https://api.adoptium.net/v3/info/available_releases), [väljalase](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Korratava näidisvalideerimise jaoks valitud toetatud CPythoni väljalase; see ei tähenda, et 3.13 oleks uusim alamversioon | [Windowsi väljalasked](https://www.python.org/downloads/windows/), [väljalase](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Kontrolliti praegust stabiilset kompilaatorit | [Stabiilse kanali manifest](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Igas praeguses õppetunnis ja näidisprojekti README-failis peab olema kirjas:

> See õppetund kasutab sihtversioonina [MCP spetsifikatsiooni 2026-07-28 redaktsiooni](https://modelcontextprotocol.io/specification/2026-07-28).

Kasutage [redaktsiooni muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
üleviimise kontrollnimekirjana. Pelgast SDK uuendamisest ei piisa: katsetage
`server/discover`i, päringu metaandmeid, `resultType`i, versioonivigu ja kõiki
näidises kasutatavaid funktsioone. Uuendage või asendage näidised, selle asemel et esitada
pärandprotokolli käitumist tänapäevasena. Hoidke vältimatud takistused nähtaval ja
märkige käivitamata kontrollid **KONTROLLIMATA** koos põhjendusega.

MCP Inspectoris õnnestunud päring, edukalt taastatud paketid ja edukalt läbitud
ülesvoolu vastavuskatse annavad vastuse kolmele eri küsimusele: „kas see
partner vastab sellele päringule?“, „kas neid pakette saab lahendada?“ ja „kas see
teostus läbib selle stsenaariumi kontrollid?“. Ärge esitage üht neist tõendina
teiste kohta.

**Auditi ajalugu:** Varasemad dateeritud auditid ja puudujääkide analüüsid jäävad jälgitavuse huvides
ajalukku. Kui uuem audit või see tabel on varasema allikaga vastuolus, on uuem
dateeritud allikas ülimuslik. Öelge see selgesõnaliselt välja, kui uuendate lehte,
mis viitab vanemale auditile, selle asemel et varasem kirje kustutada.

## Seadistuskäsud

See hoidla keskendub dokumentatsioonile. Suurem osa seadistamisest toimub üksikutes näidisprojektides ja laborites.

### Hoidla seadistamine

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Näidisprojektidega töötamine

Näidisprojektid asuvad järgmistes kataloogides:
- `03-GettingStarted/samples/` - keelespetsiifilised näited
- `03-GettingStarted/01-first-server/solution/` - esimese serveri teostused
- `03-GettingStarted/02-client/solution/` - kliendi teostused
- `11-MCPServerHandsOnLabs/` - põhjalikud andmebaasiintegratsiooni laborid

Igal näidisprojektil on oma seadistusjuhised:

#### TypeScripti/JavaScripti projektid
```bash
cd <project-directory>
npm install
npm start
```

#### Pythoni projektid
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java projektid
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Arenduse töövoog

### MCP 7-28 valmidus

#### Hoidla valmiduse kontrollnimekiri

- [x] **Uue kaastöölise jaoks selgus**: See fail määratleb hoidla eesmärgi,
  struktuuri, kaastöö reeglid ja näidiste seadistamise teed.
- [x] **Ehitamise/testimise/ja lintimise käsud täpsete lippudega**:
  - Hoidla dokumentatsiooni lintimine:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Hoidla dokumentatsiooni linkide mustri audit:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScripti näidiste valideerimine:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Pythoni näidiste valideerimine:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java näidiste valideerimine:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Üks realistlik töövoog, millest võib saada MCP-tööriist**:
  `validate_curriculum_change`
- [x] **Sisendid ja/väljundid on selgesõnalised** (vt allpool toodud spetsifikatsiooni).
- [x] **Õigused ja tõrkerežiimid on dokumenteeritud** (vt allpool toodud spetsifikatsiooni).
- [x] **CI-s testitavus on selgesõnaline** (deterministlikud käsud, selgesõnalised
  väljumiskoodid ja masinloetavad väljundid).

#### MCP-tööriista töövoo kandidaat: `validate_curriculum_change`

##### Eesmärk

Kontrollida õppekava dokumentatsiooni muudatusi ja näidiskoodi
seisundit enne ühendamist.

##### Sisendid

- `changed_paths: string[]` (kohustuslik) - PR-is muudetud suhtelised teed.
- `run_docs_lint: boolean` (vaikimisi `true`)
- `run_links_audit: boolean` (vaikimisi `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (vaikimisi kõik `false`)

##### Väljundid

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Õigused

- Tööruumi failide lugemine ja tööriista loodud väljundfailide kirjutamine (nt lintimise
  aruanded, testilogid) ainult; kirjutamisõigust pole failidele `translations/` ega
  `translated_images/`.
- Kohalike shellikäskude käivitamine.
- Võrgule juurdepääs on valikuline ja lubatud ainult pakettide taastamiseks (`npm ci`,
  `python -m pip install`, `mvn` sõltuvuste lahendamisel).
- Puudub õigus lükata muudatusi üles, ühendada neid või muuta faile `translations/` ega
  `translated_images/`.

##### Tõrkerežiimid

- `E_NO_INPUT_PATHS`: `changed_paths` tühi.
- `E_INVALID_PATH`: sisendtee väljub hoidla juurkataloogist.
- `E_LINT_FAILED`: Markdowni lintimine lõpeb nullist erineva koodiga.
- `E_LINK_AUDIT_FAILED`: linkide auditi käsk lõpeb nullist erineva koodiga.
- `E_SAMPLE_TEST_FAILED`: näidise testimine/või ehitamine lõpeb nullist erineva koodiga.
- `E_TIMEOUT`: käsk ületas seadistatud ajalimiidi.

##### Soovitatav CI-leping

Valideerimise automatiseerimiseks seadistage CI-töö, mis:

- käivitub tõmbetaotluste puhul, mis muudavad `*.md`i, näidiskoodi või seda faili.
- Käivitab täpselt ülaltoodud käsud.
- Salvestab logid artefaktidena.
- Märgib töö nurjunuks mis tahes nullist erineva väljumiskoodi korral.

#### Kui avaldate sellest hoidlast MCP-serveri

- [ ] Lugege läbi MCP lõplik `2026-07-28` muudatuste logi:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Kontrollige, kas valitud SDK väljalase toetab MCP-d `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Eemaldage seansside ja käepigistuse eeldused; käsitlege iga päringut
  iseseisvana:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Lisage tooretele HTTP-päringutele `Mcp-Method` ja `Mcp-Name` päised:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Tagastage puuduva ressursi korral Invalid Params (`-32602`) viga.
- [ ] Viige aegunud Roots, Sampling, Logging ja Dynamic Client
  Registration üle:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Kasutage endise eksperimentaalse põhiosa API asemel Tasks-laiendust:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Vaadake üle OAuthi ja OpenID Connecti turbetugevdusega seotud autoriseerimine:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentatsiooni struktuur

- **Moodulid 00–12**: Põhiõppematerjal järjestikuses järjekorras (moodul 12 on `12-tooling`)
- **tõlked/**: keelespetsiifilised versioonid (automaatselt loodud, ärge muutke otse)
- **translated_images/**: lokaliseeritud pildiversioonid (automaatselt loodud)
- **pildid/**: lähtepildid ja diagrammid

### Dokumentatsioonimuudatuste tegemine

1. Muutke ainult juurmoodulite kataloogides asuvaid ingliskeelseid Markdown-faile (00-12)
2. Vajaduse korral uuendage pilte kataloogis `images/` directory
3. co-op-translatori GitHub Action loob tõlked automaatselt
4. Tõlked luuakse uuesti pärast muudatuste üleslükkamist harusse main

### Tõlgetega töötamine

- **Automaatne tõlkimine**: GitHub Actionsi töövoog haldab kõiki tõlkeid
- **ÄRGE muutke käsitsi** faile kataloogis `translations/` directory
- Tõlkemetaandmed on lisatud igasse tõlgitud faili
- Toetatud keeled: üle 48 keele, sealhulgas araabia, hiina, prantsuse, saksa, hindi, jaapani, korea, portugali, vene, hispaania ja paljud teised

## Testimisjuhised

### Dokumentatsiooni valideerimine

Kuna see hoidla keskendub peamiselt dokumentatsioonile, hõlmavad testid järgmist:

1. **Linkide mustri audit**: Loetlege Markdowni lingid ülevaatamiseks

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Koodinäidete valideerimine**: Kontrollige, et koodinäited kompileeruvad/käivitage

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdowni lintimine**: Kontrollige vorminduse järjepidevust

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Näidisprojektide testimine

Igal keelespetsiifilisel näidisprojektil on oma testimisviis:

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

## Koodistiili juhised

### Dokumentatsiooni stiil

- Kasuta selget ja algajasõbralikku keelt
- Lisa võimaluse korral koodinäiteid mitmes keeles
- Järgi Markdowni häid tavasid:
  - Kasuta ATX-stiilis pealkirju (`#` süntaks)
  - Kasuta keele määratlusega piiratud koodiplokke
  - Lisa piltidele kirjeldav alternatiivtekst
  - Hoia read mõistliku pikkusega (Kindlat piirangut pole, aga kasuta tervet mõistust)

### Koodinäidete stiil

#### TypeScript/JavaScript
- Kasuta ES-mooduleid (`import`/`export`)
- Järgi TypeScripti range režiimi tavasid
- Lisa tüübimääratlused
- Kasuta sihtversioonina ES2022

#### Python
- Järgi PEP 8 stiilijuhiseid
- Kasuta vajaduse korral tüübiannotatsioone
- Lisa funktsioonidele ja klassidele dokumendistringid
- Kasuta tänapäevaseid Pythoni võimalusi (3.10+, mis on minimaalne versioon, mida toetab `mcp` SDK)

#### Java
- Järgi Spring Booti tavasid
- Kasuta Java 21 võimalusi
- Järgi standardset Maveni projekti struktuuri
- Lisa Javadoc-kommentaarid

### Failide korraldus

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

## Ehitamine ja juurutamine

### Dokumentatsiooni juurutamine

Andmehoidla kasutab dokumentatsiooni majutamiseks GitHub Pagesi või sarnast teenust (kui see on asjakohane). Põhiharus tehtud muudatused käivitavad:

1. Tõlketöövoog (`.github/workflows/co-op-translator.yml`)
2. Kõigi ingliskeelsete Markdown-failide automaatne tõlkimine
3. Piltide lokaliseerimine vajaduse korral

### Ehitamisprotsessi pole vaja

See andmehoidla sisaldab peamiselt Markdown-dokumentatsiooni. Põhiõppekava sisu ei vaja kompileerimist ega ehitamist.

### Näidisprojektide juurutamine

Üksikutel näidisprojektidel võivad olla juurutamisjuhised:
- Vaata `03-GettingStarted/09-deployment/` MCP-serveri juurutamisjuhiseid
- Azure Container Appsi juurutamise näiteid leiad failist `11-MCPServerHandsOnLabs/`

## Kaastöö juhised

### Tõmbetaotluse esitamise protsess

1. **Tee kahvel ja klooni andmehoidla**: Tee andmehoidlast kahvel ja klooni see enda arvutisse
2. **Loo haru**: Kasuta kirjeldavaid harunimesid (nt `fix/typo-module-3`, `add/python-example`)
3. **Tee muudatused**: Muuda ainult ingliskeelseid Markdown-faile (mitte tõlkeid)
4. **Testi lokaalselt**: Kontrolli, kas Markdown kuvatakse õigesti
5. **Esita PR**: Kasuta selgeid PR-i pealkirju ja kirjeldusi
6. **CLA**: Allkirjasta Microsofti kaastöölise litsentsileping, kui seda küsitakse

### PR-i pealkirja vorming

Kasuta selgeid ja kirjeldavaid pealkirju:
- `[Module XX] Brief description` moodulipõhiste muudatuste jaoks
- `[Samples] Description` näidiskoodi muudatuste jaoks
- `[Docs] Description` üldiste dokumentatsiooniuuenduste jaoks

### Mida panustada

- Dokumentatsiooni või koodinäidete veaparandused
- Uued koodinäited täiendavates keeltes
- Olemasoleva sisu täpsustused ja parandused
- Uued juhtumiuuringud või praktilised näited
- Teated ebaselge või vale sisu kohta

### Mida MITTE teha

- Ära muuda otse faile kataloogis `translations/` kataloog
- Ära muuda kataloogi `translated_images/` kataloog
- Ära lisa arutelu pidamata suuri binaarfaile
- Ära muuda tõlketöövoo faile ilma eelneva kooskõlastuseta

## Lisateave

### Andmehoidla haldamine

- **Muudatuste logi**: Kõik olulised muudatused dokumenteeritakse failis `changelog.md`
- **Õppejuhend**: Kasuta `study_guide.md` õppekava ülevaate leidmiseks
- **Probleemimallid**: Kasuta veateadete ja funktsioonisoovide jaoks GitHubi probleemimalle
- **Käitumiskoodeks**: Kõik kaastöölised peavad järgima Microsofti avatud lähtekoodi käitumiskoodeksit

### Õpiteekond

Läbi moodulid järjestikku (00-12) parima õpitulemuse saavutamiseks:
1. **00-02**: Põhialused (Sissejuhatus, põhimõisted, turvalisus)
2. **03**: Alustamine praktilise teostusega
3. **04-05**: Praktiline teostus ja edasijõudnute teemad
4. **06-10**: Kogukond, parimad tavad ja tegelikud rakendused
5. **11**: Põhjalikud andmebaasi integreerimise laborid (13 järjestikust laboritööd)
6. **12**: MCP arenduse tööriistad

### Tugiressursid

- **Dokumentatsioon**: https://modelcontextprotocol.io/
- **Spetsifikatsioon**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Kogukond ja arutelud**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Seotud kursused**: Teiste Microsofti õpiteekondade kohta vaata faili README.md

### Levinud tõrkeotsing

**K: Tõlke kontroll ebaõnnestub minu PR-is**
V: Veendu, et muutsid ainult juurmoodulite kataloogides olevaid ingliskeelseid Markdown-faile, mitte tõlgitud versioone.

**K: Kuidas lisada uut keelt?**
V: Keeletuge hallatakse töövoo co-op-translator kaudu. Uute keelte lisamise arutamiseks ava probleem.

**K: Koodinäited ei tööta**
V: Veendu, et järgisid konkreetse näidise README-failis olevaid seadistusjuhiseid. Kontrolli, kas vajalikud sõltuvuste versioonid on installitud.

**K: Pilte ei kuvata**
V: Kontrolli, et piltide asukohad on suhtelised ja kasutavad kaldkriipse. Pildid peaksid asuma kataloogis `images/` kataloogis või `translated_images/` lokaliseeritud versioonide jaoks.

### Jõudlusega seotud kaalutlused

- Tõlketöövoo lõpuleviimine võib võtta mitu minutit
- Suured pildid tuleks enne sissekandmist optimeerida
- Hoia Markdown-failid temaatiliselt piiritletud ja mõistliku suurusega
- Parema ülekantavuse huvides kasuta suhtelisi linke

### Projekti juhtimine

See projekt järgib Microsofti avatud lähtekoodi tavasid:
- Koodile ja dokumentatsioonile kehtib MIT-litsents
- Microsofti avatud lähtekoodi käitumiskoodeks
- Kaastöö tegemiseks on vaja CLA-d
- Turbeprobleemid: järgi faili SECURITY.md juhiseid
- Tugi: abimaterjalid leiad failist SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->