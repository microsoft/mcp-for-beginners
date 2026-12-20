# AGENTS.md

## Projekto apžvalga

**MCP pradedantiesiems** yra atvirojo kodo mokomoji programa, skirta mokytis Model Context Protocol (MCP) – standartizuotos sąveikos tarp DI modelių ir kliento programų sistemos. Šioje saugykloje pateikiama išsami mokomoji medžiaga ir praktiniai kodo pavyzdžiai, parašyti keliomis programavimo kalbomis.

### Pagrindinės technologijos

- **Programavimo kalbos**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Karkasai ir SDK**: 
  - Modulinis MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, anksčiau vadintas FastMCP) skirtas Python
  - LangChain4j (Java)
- **Duomenų bazės**: PostgreSQL su pgvector plėtiniu
- **Debesijos platformos**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Kūrimo įrankiai**: npm, Maven, pip, Cargo
- **Dokumentacija**: Markdown su automatiniu vertimu į kelias kalbas (daugiau nei 48 kalbos)

### Architektūra

- **13 mokymo modulių (00-12)**: Nuoseklus mokymosi kelias nuo pagrindų iki pažangių temų
- **Praktinės laboratorijos**: Praktinės užduotys su visais sprendimų pavyzdžiais keliomis kalbomis
- **Pavyzdiniai projektai**: Veikiančios MCP serverio ir kliento realizacijos
- **Vertimo sistema**: Automatizuota GitHub Actions darbo eiga, skirta palaikyti kelias kalbas
- **Vaizdų ištekliai**: Centralizuotas vaizdų katalogas su išverstomis versijomis

## Dabartinės MCP versijos

Patikrinta **2026-12-04 (UTC)** pagal toliau nurodytus oficialius šaltinius. Tai yra
perkėlimo tikslai, o ne teiginys, kad visi pavyzdžiai jau perkelti.
Specifikacijos pradžios puslapyje ir visoje paskelbtoje leidimų istorijoje
nurodoma, kad **2026-07-28** yra naujausia stabili redakcija. Nesirinkite
juodraščio ar kandidatinės versijos.

| Komponentas | Tikslinė versija | Protokolo palaikymas arba vykdymo aplinkos politika | Oficialus šaltinis |
|---|---|---|---|
| MCP specifikacija | `2026-07-28` | Dabartinė stabili redakcija | [Specifikacija](https://modelcontextprotocol.io/specification/2026-07-28), [leidimai](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Naudokite dabartinę `MCPServer` API ir patikrinkite tikslinį protokolą | [Leidimas](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Naujiems pavyzdžiams naudokite modulinius kliento, serverio ir pagrindinius paketus; nenaudokite pasenusio adapterio | [Leidimas](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node adapteris | `2.1.2` | Adapterio versijos numeruojamos atskirai | [SDK paketų versijos](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Patikrinkite šiuolaikinį aptikimą ir derybas dėl kiekvienos užklausos, o ne tik paketo versiją; 2.4.1 (2026-12-04) ištaiso anotacijomis pažymėto turinio serializavimą, įrašo null naudotojo apibrėžtoms savybėms ir ištaiso dvigubą base64 kodavimą atrankoje; Tasks plėtinys yra atskiras `ModelContextProtocol.Extensions.Tasks` 2.4.1 paketas (tikslios versijos priklausomybė) | [Leidimas](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Naudokite `io.modelcontextprotocol.modern`; pasenusi API nėra tikslas | [Leidimas](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Pasirinkite `MODERN` aiškiai; numatytoji senoji versija nepatvirtina atitikties | [Leidimas](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Perkėlę API patikrinkite, kaip ji veikia su tiksliniu protokolu | [Leidimas](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, jei reikia pakaitalo, parašyto Go kalba | `1.9.0` | Palaiko tikslinę redakciją; nepridėkite kitos kalbos, jei tam nėra konkrečios pamokos priežasties | [Leidimas](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Naudokite šį stabilų leidimą, o ne senesnį numatytąjį paketų veidrodžio variantą | [Leidimas](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Aukštesnio lygio atitikties testų rinkinys | `0.2.0-alpha.12` (įrašas `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Prisegta ties [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); numatomos nesėkmės įtrauktos į pradinę būseną faile [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Prisegta išankstinė versija: npm `latest` žyma (`0.1.16`) išleista anksčiau nei `2026-07-28` ir jai netaikomas reikalavimų rinkinys. Iš naujo prisegkite stabilią versiją, kai ji apims `2026-07-28` | [Atitikties saugykla](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Patikrintas naujausias LTS leidimas; pavyzdžių instrukcijose ir CI naudokite tą patį tikslą | [Leidimų indeksas](https://nodejs.org/dist/index.json) |
| .NET SDK / vykdymo aplinka | `10.0.404` / `10.0.15` | Dabartinis aktyvus LTS kanalas; naudokite `net10.0` | [Leidimo metaduomenys](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Naujausia LTS Java versijų šeima yra 25 | [LTS šeimos](https://api.adoptium.net/v3/info/available_releases), [leidimas](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Palaikoma CPython versija, pasirinkta pakartotiniam pavyzdžių tikrinimui; tai nėra teiginys, kad 3.13 yra naujausia mažoji versija | [Windows leidimai](https://www.python.org/downloads/windows/), [leidimas](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Patikrinta dabartinė stabili kompiliatoriaus versija | [Stabilaus kanalo manifestas](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Kiekvienoje dabartinėje pamokoje ir pavyzdžio README turi būti nurodyta:

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite [redakcijos pakeitimų žurnalą](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
kaip perkėlimo kontrolinį sąrašą. Vien SDK atnaujinimo nepakanka: išbandykite
`server/discover`, užklausų metaduomenis, `resultType`, versijų klaidas ir kiekvieną
pavyzdyje pateikiamą funkciją. Atnaujinkite arba pakeiskite pavyzdžius, o ne pateikite
pasenusį protokolo veikimą kaip dabartinį. Neišvengiamas kliūtis aiškiai nurodykite ir
neatliktus patikrinimus pažymėkite **NEPATIKRINTA** ir nurodykite priežastį.

Sėkmingas iškvietimas MCP Inspector, sėkmingas paketo atkūrimas ir sėkmingas
aukštesnio lygio atitikties scenarijus atsako į tris skirtingus klausimus: „ar
šis lygiavertis mazgas atsako į šį iškvietimą?“, „ar šie paketai išsprendžiami?“ ir „ar ši
realizacija atitinka šio scenarijaus patikras?“. Vieno nelaikykite įrodymu
kitam.

**Audito istorija:** Ankstesni datuoti auditai ir neatitikčių analizės lieka istorijoje
dėl atsekamumo. Jei naujesnis auditas arba ši lentelė nesutampa su senesniu
įrašu, naujesnis datuotas šaltinis turi pirmenybę. Aiškiai tai nurodykite atnaujindami
puslapį, kuriame cituojamas senesnis auditas, o ne ištrinkite ankstesnį įrašą.

## Sąrankos komandos

Šioje saugykloje daugiausia dėmesio skiriama dokumentacijai. Didžioji dalis sąrankos atliekama atskiruose pavyzdiniuose projektuose ir laboratorijose.

### Saugyklos sąranka

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Darbas su pavyzdiniais projektais

Pavyzdiniai projektai yra šiuose kataloguose:
- `03-GettingStarted/samples/` Konkrečioms kalboms skirti pavyzdžiai
- `03-GettingStarted/01-first-server/solution/` Pirmieji serverio realizavimo pavyzdžiai
- `03-GettingStarted/02-client/solution/` Klientų realizavimo pavyzdžiai
- `11-MCPServerHandsOnLabs/` Išsamios duomenų bazių integravimo laboratorijos

Kiekviename pavyzdiniame projekte pateiktos atskiros sąrankos instrukcijos:

#### TypeScript/JavaScript projektai
```bash
cd <project-directory>
npm install
npm start
```

#### Python projektai
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java projektai
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Kūrimo eiga

### Pasirengimas MCP 7-28

#### Saugyklos parengties kontrolinis sąrašas

- [x] **Aiškumas naujiems bendradarbiams**: Šiame faile apibrėžiama saugyklos paskirtis,
  struktūra, prisidėjimo taisyklės ir pavyzdžių sąrankos keliai.
- [x] **Kūrimo/testavimo/ir lint komandos su tiksliais argumentais**:
  - Saugyklos dokumentacijos lint patikra:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Saugyklos dokumentacijoje naudojamų nuorodų šablonų auditas:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript pavyzdžių patikra:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python pavyzdžių patikra:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java pavyzdžių patikra:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Viena realistiška darbo eiga, kurią galima paversti MCP įrankiu**:
  `validate_curriculum_change`
- [x] **Įvestys/ir išvestys aiškiai apibrėžtos** (žr. specifikaciją toliau).
- [x] **Leidimai ir nesėkmių atvejai dokumentuoti** (žr. specifikaciją toliau).
- [x] **CI testavimas aiškiai apibrėžtas** (deterministinės komandos, aiškūs
  išėjimo kodai ir kompiuteriu nuskaitomos išvestys).

#### Siūloma MCP įrankio darbo eiga: `validate_curriculum_change`

##### Tikslas

Patikrinti mokymo programos dokumentacijos pakeitimus ir tipinio pavyzdinio kodo
būseną prieš sujungiant pakeitimus.

##### Įvestys

- `changed_paths: string[]` (būtina) – PR pakeisti santykiniai keliai.
- `run_docs_lint: boolean` (numatytoji `true`)
- `run_links_audit: boolean` (numatytoji `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (numatytoji reikšmė – viskas `false`)

##### Išvestys

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Leidimai

- Skaityti darbo srities failus ir rašyti įrankio sugeneruotus artefaktus (pvz., lint
  ataskaitas, testų žurnalus) tik; nerašyti į `translations/` arba
  `translated_images/`.
- Vykdyti vietines apvalkalo komandas.
- Tinklo prieiga pasirinktinai, tik paketams atkurti (`npm ci`,
  `python -m pip install`, `mvn` priklausomybėms išspręsti).
- Neleidžiama siųsti, sujungti ar keisti `translations/` arba
  `translated_images/`.

##### Nesėkmių atvejai

- `E_NO_INPUT_PATHS`: `changed_paths` tuščias.
- `E_INVALID_PATH`: įvesties kelias yra už saugyklos šakninio katalogo ribų.
- `E_LINT_FAILED`: Markdown lint komanda baigiasi nenuliniu kodu.
- `E_LINK_AUDIT_FAILED`: nuorodų audito komanda baigiasi nenuliniu kodu.
- `E_SAMPLE_TEST_FAILED`: pavyzdžio testas/arba kūrimas baigiasi nenuliniu kodu.
- `E_TIMEOUT`: viršytas komandai nustatytas laiko limitas.

##### Rekomenduojama CI sutartis

Norėdami automatizuoti patikrą, sukonfigūruokite CI užduotį, kuri:

- Paleidžiama gavus pull request, kuriame keičiami `*.md`, pavyzdinis kodas arba šis failas.
- Vykdo tiksliai aukščiau nurodytas komandas.
- Išsaugo žurnalus kaip artefaktus.
- Užduotis nepavyksta, jei grąžinamas bet kuris nenulinis išėjimo kodas.

#### Jei iš šios saugyklos leidžiate MCP serverį

- [ ] Perskaitykite galutinį MCP `2026-07-28` pakeitimų žurnalą:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Patikrinkite, ar pasirinktas SDK leidimas palaiko MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Pašalinkite seanso ir rankos paspaudimo prielaidas; kiekvieną užklausą laikykite
  savarankiška:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Siųskite `Mcp-Method` ir `Mcp-Name` antraštes neapdorotoms HTTP užklausoms:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Grąžinkite Invalid Params (`-32602`) jei trūksta ištekliaus.
- [ ] Perkelkite nebenaudojamus Roots, Sampling, Logging ir Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Vietoj ankstesnės eksperimentinės pagrindinės API naudokite Tasks plėtinį:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Peržiūrėkite OAuth ir OpenID Connect autorizavimo sustiprinimą:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentacijos struktūra

- **Moduliai 00–12**: Pagrindinė mokymo programos medžiaga išdėstyta nuoseklia tvarka (12 modulis yra `12-tooling`)
- **vertimai/**: Kalboms pritaikytos versijos (generuojamos automatiškai, tiesiogiai jų neredaguokite)
- **translated_images/**: Lokalizuotos vaizdų versijos (generuojamos automatiškai)
- **vaizdai/**: Šaltinio vaizdai ir diagramos

### Dokumentacijos pakeitimai

1. Redaguokite tik anglų kalba parašytus Markdown failus šakniniuose modulių kataloguose (00-12)
2. Jei reikia, atnaujinkite vaizdus `images/` kataloge
3. co-op-translator GitHub Action automatiškai sugeneruos vertimus
4. Vertimai sugeneruojami iš naujo, kai pakeitimai išsiunčiami į main šaką

### Darbas su vertimais

- **Automatinis vertimas**: GitHub Actions darbo eiga apdoroja visus vertimus
- **NEKEISKITE rankiniu būdu** failų, esančių kataloge `translations/` katalogas
- Vertimo metaduomenys įterpti į kiekvieną išverstą failą
- Palaikoma daugiau nei 48 kalbos, įskaitant arabų, kinų, prancūzų, vokiečių, hindi, japonų, korėjiečių, portugalų, rusų, ispanų ir daugelį kitų

## Testavimo instrukcijos

### Dokumentacijos tikrinimas

Kadangi tai daugiausia dokumentacijos saugykla, testavimas apima:

1. **Nuorodų šablonų auditas**: Pateikti Markdown nuorodas peržiūrai

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Kodo pavyzdžių tikrinimas**: Patikrinti, ar kodo pavyzdžiai kompiliuojami/vykdyti

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown lint patikra**: Patikrinti formatavimo nuoseklumą

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Pavyzdinių projektų testavimas

Kiekvienas konkrečiai kalbai skirtas pavyzdys turi atskirą testavimo metodą:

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

## Kodo stiliaus gairės

### Dokumentacijos stilius

- Vartokite aiškią, pradedantiesiems suprantamą kalbą
- Jei įmanoma, pateikite kodo pavyzdžių keliomis kalbomis
- Laikykitės geriausios „Markdown“ praktikos:
  - Naudokite ATX stiliaus antraštes (`#` sintaksę)
  - Naudokite aptvertus kodo blokus su kalbos identifikatoriais
  - Pateikite vaizdams aprašomąjį alternatyvųjį tekstą
  - Pasirinkite tinkamą eilučių ilgį (griežto apribojimo nėra, bet vadovaukitės saiku)

### Kodo pavyzdžių stilius

#### TypeScript/JavaScript
- Naudokite ES modulius (`import`/`export`)
- Laikykitės TypeScript griežtojo režimo konvencijų
- Nurodykite tipus
- Taikykite ES2022

#### Python
- Laikykitės PEP 8 stiliaus gairių
- Kai tinka, naudokite tipų užuominas
- Prie funkcijų ir klasių pridėkite docstring komentarus
- Naudokite šiuolaikines Python funkcijas (3.10+ – mažiausia SDK palaikoma versija `mcp` SDK)

#### Java
- Laikykitės Spring Boot konvencijų
- Naudokite Java 21 funkcijas
- Laikykitės standartinės Maven projekto struktūros
- Pridėkite Javadoc komentarus

### Failų tvarkymas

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

## Kūrimas ir diegimas

### Dokumentacijos diegimas

Dokumentacijos prieglobai saugykloje naudojamas GitHub Pages arba panaši paslauga (jei taikoma). Pakeitus pagrindinę šaką, suaktyvinami šie procesai:

1. Vertimo darbo eiga (`.github/workflows/co-op-translator.yml`)
2. Automatinis visų angliškų „Markdown“ failų vertimas
3. Vaizdų lokalizavimas, kai reikia

### Kūrimo proceso nereikia

Šioje saugykloje daugiausia yra „Markdown“ dokumentacijos. Pagrindinės mokymo programos turinio kompiliuoti ar kurti nereikia.

### Pavyzdinių projektų diegimas

Atskiriems pavyzdiniams projektams gali būti pateiktos diegimo instrukcijos:
- Žr. `03-GettingStarted/09-deployment/` MCP serverio diegimo gaires
- „Azure Container Apps“ diegimo pavyzdžius rasite `11-MCPServerHandsOnLabs/`

## Dalyvavimo gairės

### „Pull request“ procesas

1. **Atsisišakokite ir klonuokite**: Atsisišakokite saugyklą ir klonuokite savo šaką į vietinį kompiuterį
2. **Sukurkite šaką**: Rinkitės aprašomuosius šakų pavadinimus (pvz., `fix/typo-module-3`, `add/python-example`)
3. **Atlikite pakeitimus**: Redaguokite tik angliškus „Markdown“ failus (ne vertimus)
4. **Patikrinkite vietoje**: Įsitikinkite, kad „Markdown“ atvaizduojamas tinkamai
5. **Pateikite PR**: Naudokite aiškius PR pavadinimus ir aprašymus
6. **CLA**: Kai būsite paraginti, pasirašykite „Microsoft Contributor License Agreement“

### PR pavadinimo formatas

Naudokite aiškius, aprašomuosius pavadinimus:
- `[Module XX] Brief description` su moduliu susijusiems pakeitimams
- `[Samples] Description` pavyzdinio kodo pakeitimams
- `[Docs] Description` bendriems dokumentacijos atnaujinimams

### Ką galite prisidėti

- Dokumentacijos ar kodo pavyzdžių klaidų taisymai
- Nauji kodo pavyzdžiai kitomis kalbomis
- Esamo turinio paaiškinimai ir patobulinimai
- Naujos atvejų analizės ar praktiniai pavyzdžiai
- Pranešimai apie neaiškų ar neteisingą turinį

### Ko NEDARYTI

- Tiesiogiai neredaguokite failų, esančių `translations/` kataloge
- Neredaguokite `translated_images/` katalogo
- Be išankstinio aptarimo nepridėkite didelių dvejetainių failų
- Be suderinimo nekeiskite vertimo darbo eigos failų

## Papildomos pastabos

### Saugyklos priežiūra

- **Pakeitimų žurnalas**: Visi reikšmingi pakeitimai aprašomi faile `changelog.md`
- **Mokymosi vadovas**: Naudokite `study_guide.md` mokymo programos naršymo apžvalgai
- **Problemų šablonai**: Pranešimams apie klaidas ir funkcijų pasiūlymams naudokite „GitHub“ problemų šablonus
- **Elgesio kodeksas**: Visi bendraautoriai privalo laikytis „Microsoft Open Source Code of Conduct“

### Mokymosi kelias

Modulius atlikite eilės tvarka (00-12) kad mokymasis būtų kuo veiksmingesnis:
1. **00-02**: Pagrindai (Įvadas, pagrindinės sąvokos, sauga)
2. **03**: Darbo pradžia ir praktinis įgyvendinimas
3. **04-05**: Praktinis įgyvendinimas ir išplėstinės temos
4. **06-10**: Bendruomenė, geriausia praktika ir taikymas realiomis sąlygomis
5. **11**: Išsamios duomenų bazių integravimo laboratorinės užduotys (13 nuoseklių laboratorinių užduočių)
6. **12**: MCP kūrimo įrankiai

### Pagalbos ištekliai

- **Dokumentacija**: https://modelcontextprotocol.io/
- **Specifikacija**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Bendruomenė ir diskusijos**: [„Microsoft Foundry“ „Discord“](https://aka.ms/foundry/discord)
- **Susiję kursai**: Kitus „Microsoft“ mokymosi kelius rasite faile README.md

### Dažniausių problemų sprendimas

**K.: Nepraeina mano PR vertimo patikra**
A.: Įsitikinkite, kad redagavote tik angliškus „Markdown“ failus pagrindiniuose modulių kataloguose, o ne išverstus failus.

**K.: Kaip pridėti naują kalbą??**
A.: Kalbų palaikymas tvarkomas naudojant „co-op-translator“ darbo eigą. Norėdami aptarti naujų kalbų pridėjimą, sukurkite problemą.

**K.: Kodo pavyzdžiai neveikia**
A.: Įsitikinkite, kad laikėtės konkretaus pavyzdžio faile README pateiktų sąrankos instrukcijų. Patikrinkite, ar įdiegtos tinkamos priklausomybių versijos.

**K.: Vaizdai nerodomi**
A.: Patikrinkite, ar vaizdų keliai yra santykiniai ir juose naudojami pasvirieji brūkšniai. Vaizdai turi būti kataloge `images/` arba `translated_images/` lokalizuotoms versijoms skirtame kataloge.

### Našumo aspektai

- Vertimo darbo eiga gali trukti kelias minutes
- Prieš įkeliant didelius vaizdus reikėtų juos optimizuoti
- Atskiri „Markdown“ failai turi būti skirti konkrečiai temai ir būti tinkamo dydžio
- Kad būtų lengviau perkelti, naudokite santykines nuorodas

### Projekto valdymas

Šiame projekte laikomasi „Microsoft“ atvirojo kodo praktikos:
- Kodo ir dokumentacijos MIT licencija
- „Microsoft Open Source Code of Conduct“
- Norint prisidėti, būtina pasirašyti CLA
- Saugumo problemos: laikykitės SECURITY.md gairių
- Pagalba: pagalbos išteklius rasite faile SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->