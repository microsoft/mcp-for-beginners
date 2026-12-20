# AGENTS.md

## Projektöversikt

**MCP for Beginners** är en öppen utbildningskurs för att lära sig Model Context Protocol (MCP) – ett standardiserat ramverk för interaktion mellan AI-modeller och klientapplikationer. Det här arkivet innehåller omfattande utbildningsmaterial med praktiska kodexempel i flera programmeringsspråk.

### Viktig teknik

- **Programmeringsspråk**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Ramverk och SDK:er**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, tidigare FastMCP) för Python
  - LangChain4j (Java)
- **Databaser**: PostgreSQL med pgvector-tillägg
- **Molnplattformar**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Byggverktyg**: npm, Maven, pip, Cargo
- **Dokumentation**: Markdown med automatiserad översättning till flera språk (över 48 språk)

### Arkitektur

- **13 kursmoduler (00-12)**: En stegvis inlärningsväg från grunderna till avancerade ämnen
- **Praktiska labbar**: Praktiska övningar med komplett lösningskod i flera språk
- **Exempelprojekt**: Fungerande MCP-server- och klientimplementationer
- **Översättningssystem**: Automatiserat GitHub Actions-arbetsflöde för stöd för flera språk
- **Bildresurser**: Centraliserad bildkatalog med översatta versioner

## Aktuella MCP-versioner

Kontrollerat **2026-12-04 (UTC)** mot de officiella källorna nedan. Det här är
migreringsmål, inte ett påstående om att alla exempel redan har migrerats.
Specifikationens landningssida och den fullständiga publicerade versionshistoriken
anger båda **2026-07-28** som den senaste stabila versionen. Rikta inte in er på ett
utkast eller en releasekandidat.

| Komponent | Målversion | Protokollstöd eller körningspolicy | Officiell källa |
|---|---|---|---|
| MCP-specifikation | `2026-07-28` | Aktuell stabil version | [Specifikation](https://modelcontextprotocol.io/specification/2026-07-28), [versioner](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Använd det aktuella `MCPServer` API:t och verifiera målprotokollet | [Version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Använd de modulära klient-, server- och kärnpaketen; använd inte den äldre adaptern i nya exempel | [Version](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node-adapter | `2.1.2` | Adapterversionerna följer sin egen versionssekvens | [SDK-paketversioner](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Verifiera modern identifiering och förhandling per begäran, inte bara paketversionen; 2.4.1 (2026-12-04) åtgärdar serialisering av annoterat innehåll, skriver null för användardefinierade egenskaper och åtgärdar dubbel base64 i sampling; Tasks-tillägget är det separata `ModelContextProtocol.Extensions.Tasks` 2.4.1-paketet (beroende med exakt version) | [Version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Använd `io.modelcontextprotocol.modern`; det äldre API:t är inte målet | [Version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Välj `MODERN` uttryckligen; ett äldre standardvärde bevisar inte överensstämmelse | [Version](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Verifiera beteendet för målprotokollet efter migrering av API:t | [Version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, om en ersättning behöver Go | `1.9.0` | Stöder målversionen; lägg inte till ett språk till utan en specifik motivering i lektionen | [Version](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Använd den här stabila versionen, inte ett äldre standardvärde från en paketspegel | [Version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Uppströms testsvit för överensstämmelse | `0.2.0-alpha.12` (incheckning `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Låst i [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml). Förväntade fel har baslinjesatts i [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). En förhandsversionslåsning: npm- `latest` taggen (`0.1.16`) är äldre än `2026-07-28` och har ingen kravuppsättning för den. Lås om till en stabil version när en sådan täcker `2026-07-28` | [Överensstämmelsearkiv](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Senaste LTS-versionen har kontrollerats; använd samma mål i exempelanvisningar och CI | [Versionsindex](https://nodejs.org/dist/index.json) |
| .NET SDK / körmiljö | `10.0.404` / `10.0.15` | Aktuell aktiv LTS-kanal; rikta in er på `net10.0` | [Versionsmetadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Den senaste LTS-generationen av Java är 25 | [LTS-generationer](https://api.adoptium.net/v3/info/available_releases), [version](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | CPython-version som stöds och valts för reproducerbar validering av exempel; detta betyder inte att 3.13 är den senaste mindre versionen | [Windows-versioner](https://www.python.org/downloads/windows/), [version](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Aktuell stabil kompilator har kontrollerats | [Manifest för stabil kanal](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Varje aktuell lektion och README för exempel måste ange:

> Den här lektionen är avsedd för [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd [versionsändringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
som migreringschecklista. En uppgradering av SDK räcker inte: testa
`server/discover`, metadata för begäranden, `resultType`, versionsfel och varje
funktion som exemplet exponerar. Uppgradera eller ersätt exempel i stället för att presentera
äldre protokollbeteende som aktuellt. Håll oundvikliga hinder synliga och
markera kontroller som inte har körts som **OVERIFIERAT** och ange orsaken.

Ett lyckat anrop i MCP Inspector, en lyckad paketåterställning och ett godkänt
scenario i uppströms testsvit för överensstämmelse besvarar tre olika frågor: ”svarar den här
motparten på det här anropet?”, ”kan paketen hämtas?” och ”uppfyller den här
implementeringen kontrollerna för det här scenariot?”. Framställ inte det ena som belägg
för det andra.

**Granskningshistorik:** Tidigare daterade granskningar och gap-analyser finns kvar i historiken
för spårbarhet. Om en nyare granskning eller den här tabellen står i konflikt med en äldre
källa har den nyare daterade källan företräde. Ange det uttryckligen när du uppdaterar en
sida som hänvisar till en äldre granskning, i stället för att ta bort den tidigare posten.

## Installationskommandon

Det här arkivet fokuserar på dokumentation. Det mesta av installationen görs i enskilda exempelprojekt och labbar.

### Konfigurera arkivet

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Arbeta med exempelprojekt

Exempelprojekt finns i:
- `03-GettingStarted/samples/` - Språkspecifika exempel
- `03-GettingStarted/01-first-server/solution/` - De första serverimplementationerna
- `03-GettingStarted/02-client/solution/` - Klientimplementationer
- `11-MCPServerHandsOnLabs/` - Omfattande labbar för databasintegration

Varje exempelprojekt innehåller egna installationsanvisningar:

#### TypeScript/JavaScript-projekt
```bash
cd <project-directory>
npm install
npm start
```

#### Python-projekt
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-projekt
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Utvecklingsarbetsflöde

### Beredskap för MCP 7-28

#### Checklista för arkivets beredskap

- [x] **Tydlighet för nya bidragsgivare**: Den här filen beskriver arkivets syfte,
  struktur, bidragsregler och installationsvägar för exempel.
- [x] **Bygg/testa/lint-kommandon med exakta flaggor**:
  - Lint av arkivets dokumentation:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Granskning av länkmönster i arkivets dokumentation:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validering av TypeScript-exempel:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validering av Python-exempel:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validering av Java-exempel:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Ett realistiskt arbetsflöde som kan bli ett MCP-verktyg**:
  `validate_curriculum_change`
- [x] **Indata/och utdata är tydligt angivna** (se specifikationen nedan).
- [x] **Behörigheter och feltillstånd är dokumenterade** (se specifikationen nedan).
- [x] **CI-testbarhet är tydligt angiven** (deterministiska kommandon, uttryckliga
  avslutskoder och maskinläsbara utdata).

#### Föreslaget arbetsflöde för MCP-verktyg: `validate_curriculum_change`

##### Mål

Validera ändringar i kursdokumentationen och representativ exempelkod
innan sammanslagning.

##### Indata

- `changed_paths: string[]` (obligatoriskt) - relativa sökvägar som ändrats i PR:en.
- `run_docs_lint: boolean` (standardvärde `true`)
- `run_links_audit: boolean` (standardvärde `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (standardvärde, alla `false`)

##### Utdata

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Behörigheter

- Läs arbetsytans filer och skriv verktygsgenererade artefakter (t.ex. lint-
  rapporter, testloggar) endast; inga skrivningar till `translations/` eller
  `translated_images/`.
- Kör lokala skalkommandon.
- Valfri nätverksåtkomst endast för paketåterställning (`npm ci`,
  `python -m pip install`, `mvn` beroendelösning).
- Ingen behörighet att skicka ändringar, slå samman eller ändra `translations/` eller
  `translated_images/`.

##### Feltillstånd

- `E_NO_INPUT_PATHS`: `changed_paths` tom.
- `E_INVALID_PATH`: sökvägen i indata går utanför arkivets rotkatalog.
- `E_LINT_FAILED`: Markdown-lint avslutas med en statuskod som inte är noll.
- `E_LINK_AUDIT_FAILED`: kommandot för länkkontroll avslutas med en statuskod som inte är noll.
- `E_SAMPLE_TEST_FAILED`: testet av exemplet/eller bygget avslutas med en statuskod som inte är noll.
- `E_TIMEOUT`: kommandot överskred den konfigurerade tidsgränsen.

##### Rekommenderat CI-kontrakt

Konfigurera ett CI-jobb för att automatisera valideringen. Jobbet ska:

- Utlösas av pull requests som berör `*.md`, exempelkod eller den här filen.
- Köra de exakta kommandona som anges ovan.
- Spara loggar som artefakter.
- Misslyckas om någon avslutskod inte är noll.

#### Om du levererar en MCP-server från det här arkivet

- [ ] Läs den slutliga MCP- `2026-07-28` ändringsloggen:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifiera att den valda SDK-versionen stöder MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Ta bort antaganden om sessioner och handskakning; behandla varje begäran som
  fristående:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Skicka `Mcp-Method` och `Mcp-Name` headrar för råa HTTP-begäranden:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Returnera Invalid Params (`-32602`) om en resurs saknas.
- [ ] Migrera utfasade Roots, Sampling, Logging och Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Använd Tasks-tillägget i stället för det tidigare experimentella kärn-API:t:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Granska auktoriseringen med avseende på förstärkt OAuth- och OpenID Connect-säkerhet:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentationens struktur

- **Modulerna 00–12**: Kursens kärninnehåll i ordningsföljd (modul 12 är `12-tooling`)
- **översättningar/**: Språkspecifika versioner (genereras automatiskt, redigera inte direkt)
- **translated_images/**: Lokaliserade bildversioner (genereras automatiskt)
- **images/**: Källbilder och diagram

### Ändra dokumentation

1. Redigera endast engelska Markdown-filer i rotens modulmappar (00-12)
2. Uppdatera bilder i katalogen `images/` vid behov
3. GitHub-åtgärden co-op-translator genererar automatiskt översättningar
4. Översättningar genereras på nytt när ändringar skickas till grenen main

### Arbeta med översättningar

- **Automatisk översättning**: GitHub Actions-arbetsflödet hanterar alla översättningar
- **Redigera INTE manuellt** filer i katalogen `translations/` directory
- Översättningsmetadata är inbäddade i varje översatt fil
- Språk som stöds: över 48 språk, däribland arabiska, kinesiska, franska, tyska, hindi, japanska, koreanska, portugisiska, ryska, spanska och många fler

## Testanvisningar

### Validering av dokumentation

Eftersom det här främst är ett dokumentationsarkiv fokuserar testningen på:

1. **Granskning av länkmönster**: Lista Markdown-länkar för granskning

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validering av kodexempel**: Testa att kodexemplen går att kompilera/kör

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-lintning**: Kontrollera konsekvent formatering

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testning av exempelprojekt

Varje språkspecifikt exempel innehåller egna anvisningar för testning:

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

## Riktlinjer för kodstil

### Dokumentationsstil

- Använd ett tydligt språk som är lätt att förstå för nybörjare
- Ta med kodexempel på flera språk där det är tillämpligt
- Följ god praxis för Markdown:
  - Använd rubriker enligt ATX-stil (`#` syntaxen)
  - Använd avgränsade kodblock med språkindikatorer
  - Lägg till beskrivande alternativtext till bilder
  - Håll radlängderna rimliga (ingen fast gräns, men använd sunt förnuft)

### Stil för kodexempel

#### TypeScript/JavaScript
- Använd ES-moduler (`import`/`export`)
- Följ TypeScripts konventioner för strikt läge
- Inkludera typannoteringar
- Använd ES2022 som målversion

#### Python
- Följ stilriktlinjerna i PEP 8
- Använd typtips där det är lämpligt
- Inkludera docstrings för funktioner och klasser
- Använd moderna Python-funktioner (3.10+, den lägsta version som stöds av `mcp` SDK:t)

#### Java
- Följ Spring Boot-konventionerna
- Använd funktioner i Java 21
- Följ standardstrukturen för Maven-projekt
- Inkludera Javadoc-kommentarer

### Filorganisation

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

## Bygg och distribution

### Distribution av dokumentation

Datalagret använder GitHub Pages eller liknande för dokumentationshosting (om tillämpligt). Ändringar i huvudgrenen utlöser:

1. Översättningsarbetsflöde (`.github/workflows/co-op-translator.yml`)
2. Automatisk översättning av alla engelska Markdown-filer
3. Lokalisering av bilder vid behov

### Ingen byggprocess krävs

Det här lagret innehåller främst Markdown-dokumentation. Det krävs inget kompilerings- eller byggsteg för läroplanens kärninnehåll.

### Distribution av exempelprojekt

Enskilda exempelprojekt kan innehålla distributionsinstruktioner:
- Se `03-GettingStarted/09-deployment/` för vägledning om distribution av MCP-servrar
- Exempel på distribution med Azure Container Apps i `11-MCPServerHandsOnLabs/`

## Riktlinjer för bidrag

### Process för pull requests

1. **Forka och klona**: Forka lagret och klona din fork lokalt
2. **Skapa en gren**: Använd beskrivande grennamn (t.ex. `fix/typo-module-3`, `add/python-example`)
3. **Gör ändringar**: Redigera endast engelska Markdown-filer (inte översättningar)
4. **Testa lokalt**: Kontrollera att Markdown återges korrekt
5. **Skicka in en pull request**: Använd tydliga rubriker och beskrivningar för pull requests
6. **CLA**: Skriv under Microsoft Contributor License Agreement när du blir ombedd

### Format för rubrik på pull request

Använd tydliga, beskrivande rubriker:
- `[Module XX] Brief description` för ändringar som gäller en viss modul
- `[Samples] Description` för ändringar i exempelkod
- `[Docs] Description` för allmänna dokumentationsuppdateringar

### Vad du kan bidra med

- Felrättningar i dokumentation eller kodexempel
- Nya kodexempel på fler språk
- Förtydliganden och förbättringar av befintligt innehåll
- Nya fallstudier eller praktiska exempel
- Rapporter om problem med otydligt eller felaktigt innehåll

### Vad du INTE ska göra

- Redigera inte filer direkt i `translations/` katalogen
- Redigera inte `translated_images/` katalogen
- Lägg inte till stora binärfiler utan att först diskutera det
- Ändra inte filer för översättningsarbetsflödet utan samordning

## Ytterligare information

### Underhåll av lagret

- **Ändringslogg**: Alla viktiga ändringar dokumenteras i `changelog.md`
- **Studiehandledning**: Använd `study_guide.md` för en översikt över hur du navigerar i läroplanen
- **Problemformulär**: Använd GitHubs problemformulär för felrapporter och funktionsförfrågningar
- **Uppförandekod**: Alla bidragsgivare måste följa Microsofts uppförandekod för öppen källkod

### Lärväg

Gå igenom modulerna i turordning (00-12) för optimalt lärande:
1. **00-02**: Grunderna (Introduktion, grundläggande begrepp, säkerhet)
2. **03**: Kom igång med praktisk implementering
3. **04-05**: Praktisk implementering och avancerade ämnen
4. **06-10**: Gemenskap, bästa praxis och tillämpningar i verkligheten
5. **11**: Omfattande laborationer för databasintegration (13 laborationer i följd)
6. **12**: Verktyg för MCP-utveckling

### Supportresurser

- **Dokumentation**: https://modelcontextprotocol.io/
- **Specifikation**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Gemenskap och diskussion**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Relaterade kurser**: Se README.md för andra utbildningsvägar från Microsoft

### Vanlig felsökning

**F: Min pull request misslyckas med översättningskontrollen**
S: Se till att du bara har redigerat engelska Markdown-filer i modulernas rotkataloger, inte översatta versioner.

**F: Hur lägger jag till ett nytt språk?**
S: Språkstöd hanteras via arbetsflödet co-op-translator. Öppna ett ärende för att diskutera tillägg av nya språk.

**F: Kodexemplen fungerar inte**
S: Se till att du har följt installationsanvisningarna i det aktuella exemplets README. Kontrollera att rätt versioner av beroendena är installerade.

**F: Bilderna visas inte**
S: Kontrollera att bildsökvägarna är relativa och använder snedstreck. Bilder ska ligga i `images/` katalogen eller `translated_images/` för lokaliserade versioner.

### Prestandaöverväganden

- Översättningsarbetsflödet kan ta flera minuter att slutföra
- Stora bilder bör optimeras innan de checkas in
- Håll enskilda Markdown-filer fokuserade och av rimlig storlek
- Använd relativa länkar för bättre portabilitet

### Projektstyrning

Det här projektet följer Microsofts praxis för öppen källkod:
- MIT-licens för kod och dokumentation
- Microsofts uppförandekod för öppen källkod
- CLA krävs för bidrag
- Säkerhetsproblem: Följ riktlinjerna i SECURITY.md
- Support: Se SUPPORT.md för hjälpresurser

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->