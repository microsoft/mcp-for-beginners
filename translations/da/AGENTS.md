# AGENTS.md

## Projektoversigt

**MCP for Beginners** er et open source-undervisningspensum til at lære Model Context Protocol (MCP) – en standardiseret ramme for interaktioner mellem AI-modeller og klientprogrammer. Dette repository indeholder omfattende undervisningsmateriale med praktiske kodeeksempler på flere programmeringssprog.

### Nøgleteknologier

- **Programmeringssprog**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks og SDK'er**: 
  - Modulært MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, tidligere FastMCP) til Python
  - LangChain4j (Java)
- **Databaser**: PostgreSQL med pgvector-udvidelsen
- **Cloudplatforme**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Buildværktøjer**: npm, Maven, pip, Cargo
- **Dokumentation**: Markdown med automatiseret oversættelse til flere sprog (48+ sprog)

### Arkitektur

- **13 undervisningsmoduler (00-12)**: Sekventiel læringssti fra grundlæggende til avancerede emner
- **Praktiske øvelser**: Praktiske øvelser med komplet løsningskode på flere sprog
- **Eksempelprojekter**: Fungerende MCP-server- og klientimplementeringer
- **Oversættelsessystem**: Automatiseret GitHub Actions-arbejdsgang til understøttelse af flere sprog
- **Billedressourcer**: Centraliseret billedmappe med oversatte versioner

## Aktuelle MCP-versioner

Kontrolleret den **2026-12-04 (UTC)** mod de officielle kilder nedenfor. Disse er
mål for migrering, ikke en påstand om, at alle eksempler allerede er migreret.
Specifikationens landingsside og den komplette offentliggjorte udgivelseshistorik
angiver begge **2026-07-28** som den seneste stabile revision. Sigt ikke efter en
kladde eller en releasekandidat.

| Komponent | Målversion | Protokolunderstøttelse eller runtime-politik | Officiel kilde |
|---|---|---|---|
| MCP-specifikation | `2026-07-28` | Aktuel stabil revision | [Specifikation](https://modelcontextprotocol.io/specification/2026-07-28), [udgivelser](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Brug den aktuelle `MCPServer` API, og kontrollér målprotokollen | [Udgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Brug de modulære klient-, server- og core-pakker; brug ikke den ældre adapter i nye eksempler | [Udgivelse](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node-adapter | `2.1.2` | Adapterudgivelser har deres egen versionssekvens | [SDK-pakkeversioner](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Kontrollér moderne discovery og forhandling for hver anmodning, ikke kun pakkeversionen; 2.4.1 (2026-12-04) retter serialisering af annoteret indhold, skriver null for brugerdefinerede egenskaber og retter dobbelt base64 i sampling; Tasks-udvidelsen er den separate `ModelContextProtocol.Extensions.Tasks` 2.4.1-pakke (afhængighed med præcis version) | [Udgivelse](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Brug `io.modelcontextprotocol.modern`; den ældre API er ikke målet | [Udgivelse](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Vælg `MODERN` udtrykkeligt; en ældre standardindstilling dokumenterer ikke overensstemmelse | [Udgivelse](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Kontrollér målprotokollens adfærd efter migrering af API'et | [Udgivelse](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, hvis en erstatning kræver Go | `1.9.0` | Understøtter målrevisionen; tilføj ikke endnu et sprog uden en grund, der er specifik for lektionen | [Udgivelse](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Brug denne stabile udgivelse, ikke en ældre standardversion fra et pakkespejl | [Udgivelse](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Opstrøms testpakke for overensstemmelse | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fastlåst i [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); forventede fejl er registreret som baseline i [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). En fastlåst forhåndsudgivelse: npm `latest` tag (`0.1.16`) er ældre end `2026-07-28` og har ikke noget kravsæt for den. Fastlås til en stabil udgivelse igen, når en sådan dækker `2026-07-28` | [Repository for overensstemmelsestest](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Seneste LTS-udgivelse kontrolleret; brug samme mål i eksempelinstruktioner og CI | [Udgivelsesoversigt](https://nodejs.org/dist/index.json) |
| .NET SDK / runtime | `10.0.404` / `10.0.15` | Aktuel aktiv LTS-kanal; målret `net10.0` | [Udgivelsesmetadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Den seneste LTS-generation af Java er 25 | [LTS-generationer](https://api.adoptium.net/v3/info/available_releases), [udgivelse](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Understøttet CPython-udgivelse valgt til reproducerbar validering af eksempler; dette er ikke en påstand om, at 3.13 er den nyeste mindre version | [Windows-udgivelser](https://www.python.org/downloads/windows/), [udgivelse](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Aktuel stabil compiler kontrolleret | [Manifest for stabil kanal](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Hver aktuel lektions- og eksempel-README skal angive:

> Denne lektion er målrettet [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug [ændringsloggen for revisionen](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
som migreringstjekliste. En SDK-opgradering alene er ikke tilstrækkelig: afprøv
`server/discover`, metadata for anmodninger, `resultType`, versionsfejl og hver
funktion, som eksemplet eksponerer. Opgrader eller erstat eksempler i stedet for at præsentere
ældre protokoladfærd som aktuel. Sørg for, at uundgåelige blokeringer er synlige, og
markér ikke-afprøvede kontroller som **IKKE VERIFICERET** med en begrundelse.

Et vellykket kald i MCP Inspector, en vellykket pakkegendannelse og et bestået
scenarie fra den opstrøms testpakke for overensstemmelse besvarer tre forskellige spørgsmål: »besvarer denne
modpart dette kald?«, »kan disse pakker findes?« og »opfylder denne
implementering kontrollerne i dette scenarie?«. Fremstil ikke det ene som bevis
for det andet.

**Revisionshistorik:** Tidligere daterede revisioner og gap-analyser bevares i historikken
af hensyn til sporbarheden. Når en nyere revision eller denne tabel er uenig med en ældre
revision, går den nyere daterede kilde forud. Angiv det udtrykkeligt, når du opdaterer en
side, der henviser til en ældre revision, i stedet for at slette den tidligere registrering.

## Opsætningskommandoer

Dette repository fokuserer på dokumentation. Det meste opsætning foregår i de enkelte eksempelprojekter og øvelser.

### Opsætning af repository

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Arbejde med eksempelprojekter

Eksempelprojekter findes i:
- `03-GettingStarted/samples/` - Sprogspecifikke eksempler
- `03-GettingStarted/01-first-server/solution/` - Første serverimplementeringer
- `03-GettingStarted/02-client/solution/` - Klientimplementeringer
- `11-MCPServerHandsOnLabs/` - Omfattende øvelser i databaseintegration

Hvert eksempelprojekt indeholder sine egne opsætningsinstruktioner:

#### TypeScript/JavaScript-projekter
```bash
cd <project-directory>
npm install
npm start
```

#### Python-projekter
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-projekter
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Udviklingsarbejdsgang

### Klar til MCP 7-28

#### Tjekliste for repositoryets klargøring

- [x] **Tydelighed for nye bidragydere**: Denne fil beskriver repositoryets formål,
  struktur, bidragsregler og opsætningsstier for eksempler.
- [x] **Build-/test-/og lint-kommandoer med præcise flag**:
  - Lint af repositorydokumentation:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Revision af linkmønstre i repositorydokumentation:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validering af TypeScript-eksempler:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validering af Python-eksempler:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validering af Java-eksempler:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **En realistisk arbejdsgang, der kan blive til et MCP-værktøj**:
  `validate_curriculum_change`
- [x] **Input/og output er eksplicitte** (se specifikationen nedenfor).
- [x] **Tilladelser og fejltilstande er dokumenteret** (se specifikationen nedenfor).
- [x] **CI-testbarhed er eksplicit** (deterministiske kommandoer, eksplicitte
  afslutningskoder og maskinlæsbare output).

#### Forslag til arbejdsgang for MCP-værktøj: `validate_curriculum_change`

##### Mål

Validér ændringer i pensumdokumentation og repræsentativ eksempelkode
for at sikre, at de er klar til sammenlægning.

##### Input

- `changed_paths: string[]` (påkrævet) - relative stier ændret i PR.
- `run_docs_lint: boolean` (standard `true`)
- `run_links_audit: boolean` (standard `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (standard: alle `false`)

##### Output

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Tilladelser

- Læs arbejdsområdets filer, og skriv værktøjsgenererede artefakter (f.eks. lint-
  rapporter, testlogfiler) kun; skriv ikke til `translations/` eller
  `translated_images/`.
- Kør lokale shell-kommandoer.
- Valgfri netværksadgang kun til gendannelse af pakker (`npm ci`,
  `python -m pip install`, `mvn` afhængighedsopløsning).
- Ingen tilladelse til at pushe, sammenlægge eller ændre `translations/` eller
  `translated_images/`.

##### Fejltilstande

- `E_NO_INPUT_PATHS`: `changed_paths` tom.
- `E_INVALID_PATH`: inputsti går uden for repositoryets rodmappe.
- `E_LINT_FAILED`: Markdown-lint afsluttes med en status forskellig fra nul.
- `E_LINK_AUDIT_FAILED`: kommandoen til linkrevision afsluttes med en status forskellig fra nul.
- `E_SAMPLE_TEST_FAILED`: test af eksempel/build afsluttes med en status forskellig fra nul.
- `E_TIMEOUT`: kommandoen overskrider den konfigurerede timeout.

##### Anbefalet CI-kontrakt

Konfigurér et CI-job til automatisering af validering, der:

- Udløses ved pull requests, der berører `*.md`, eksempelkode eller denne fil.
- Kører de præcise kommandoer ovenfor.
- Gemmer logfiler som artefakter.
- Fejler jobbet ved enhver afslutningskode forskellig fra nul.

#### Hvis du leverer en MCP-server fra dette repository

- [ ] Læs den endelige MCP- `2026-07-28` ændringslog:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Kontrollér, at den valgte SDK-udgivelse understøtter MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Fjern antagelser om sessioner og handshakes; behandl hver anmodning som
  selvstændig:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Send `Mcp-Method` og `Mcp-Name` headere til rå HTTP-anmodninger:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Returnér Invalid Params (`-32602`) for en manglende ressource.
- [ ] Migrér forældede Roots, Sampling, Logging og Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Brug Tasks-udvidelsen i stedet for den tidligere eksperimentelle core-API:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Gennemgå autorisationen med henblik på OAuth- og OpenID Connect-hærdning:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentationsstruktur

- **Moduler 00-12**: Centralt pensumindhold i sekventiel rækkefølge (modul 12 er `12-tooling`)
- **oversættelser/**: Sprogspecifikke versioner (genereres automatisk, rediger dem ikke direkte)
- **translated_images/**: Lokaliserede billedversioner (genereres automatisk)
- **billeder/**: Kildefiler til billeder og diagrammer

### Sådan ændres dokumentationen

1. Redigér kun de engelske Markdown-filer i modulets rodmapper (00-12)
2. Opdatér billeder i mappen `images/` hvis nødvendigt
3. co-op-translator GitHub Action genererer automatisk oversættelser
4. Oversættelser genereres igen ved push til main-grenen

### Arbejde med oversættelser

- **Automatiseret oversættelse**: GitHub Actions-arbejdsgangen håndterer alle oversættelser
- **Redigér IKKE manuelt** filer i mappen `translations/` mappen
- Oversættelsesmetadata er indlejret i hver oversat fil
- Understøttede sprog: 48+ sprog, herunder arabisk, kinesisk, fransk, tysk, hindi, japansk, koreansk, portugisisk, russisk, spansk og mange flere

## Testinstruktioner

### Validering af dokumentation

Da dette primært er et dokumentationsrepository, fokuserer test på:

1. **Revision af linkmønstre**: Vis Markdown-links til gennemgang

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validering af kodeeksempler**: Test, at kodeeksempler kan kompileres/kør

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-lint**: Kontrollér ensartet formatering

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Test af eksempelprojekter

Hvert sprogspecifikt eksempel har sin egen testmetode:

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

## Retningslinjer for kodestil

### Dokumentationsstil

- Brug et klart sprog, der er let at forstå for begyndere
- Inkluder kodeeksempler på flere sprog, hvor det er relevant
- Følg bedste praksis for Markdown:
  - Brug overskrifter i ATX-format (`#` syntaks)
  - Brug indhegnede kodeblokke med sprogidentifikatorer
  - Inkluder beskrivende alternativ tekst til billeder
  - Hold linjelængderne rimelige (ingen fast grænse, men brug sund fornuft)

### Kodestil for kodeeksempler

#### TypeScript/JavaScript
- Brug ES-moduler (`import`/`export`)
- Følg TypeScripts konventioner for strict-tilstand
- Inkluder typeannoteringer
- Brug ES2022 som målversion

#### Python
- Følg stilretningslinjerne i PEP 8
- Brug type hints, hvor det er relevant
- Inkluder docstrings for funktioner og klasser
- Brug moderne Python-funktioner (3.10+, som er den laveste version, der understøttes af `mcp` SDK'et)

#### Java
- Følg Spring Boot-konventionerne
- Brug funktionerne i Java 21
- Følg standardstrukturen for Maven-projekter
- Inkluder Javadoc-kommentarer

### Filorganisering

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

## Build og udrulning

### Udrulning af dokumentation

Lageret bruger GitHub Pages eller en lignende tjeneste til at hoste dokumentationen (hvis det er relevant). Ændringer til hovedgrenen udløser:

1. Oversættelsesarbejdsgang (`.github/workflows/co-op-translator.yml`)
2. Automatisk oversættelse af alle engelske Markdown-filer
3. Lokalisering af billeder efter behov

### Ingen buildproces nødvendig

Dette lager indeholder primært Markdown-dokumentation. Der kræves ingen kompilering eller buildtrin for det grundlæggende kursusindhold.

### Udrulning af eksempelprojekter

Individuelle eksempelprojekter kan have instruktioner til udrulning:
- Se `03-GettingStarted/09-deployment/` for vejledning i udrulning af MCP-servere
- Eksempler på udrulning til Azure Container Apps i `11-MCPServerHandsOnLabs/`

## Retningslinjer for bidrag

### Processen for pull requests

1. **Fork og klon**: Opret en fork af lageret, og klon din fork lokalt
2. **Opret en gren**: Brug beskrivende grennavne (f.eks. `fix/typo-module-3`, `add/python-example`)
3. **Foretag ændringer**: Rediger kun engelske Markdown-filer (ikke oversættelser)
4. **Test lokalt**: Kontrollér, at Markdown gengives korrekt
5. **Indsend en PR**: Brug klare PR-titler og -beskrivelser
6. **CLA**: Underskriv Microsoft Contributor License Agreement, når du bliver bedt om det

### Format for PR-titler

Brug klare, beskrivende titler:
- `[Module XX] Brief description` til ændringer, der er specifikke for et modul
- `[Samples] Description` til ændringer i eksempel­kode
- `[Docs] Description` til generelle opdateringer af dokumentationen

### Hvad du kan bidrage med

- Fejlrettelser i dokumentation eller kodeeksempler
- Nye kodeeksempler på flere sprog
- Præciseringer og forbedringer af eksisterende indhold
- Nye casestudier eller praktiske eksempler
- Fejlrapporter om uklart eller forkert indhold

### Hvad du IKKE skal gøre

- Rediger ikke filer direkte i `translations/` mappen
- Rediger ikke `translated_images/` mappen
- Tilføj ikke store binære filer uden først at drøfte det
- Foretag ikke ændringer i filer til oversættelsesarbejdsgangen uden koordinering

## Yderligere bemærkninger

### Vedligeholdelse af lageret

- **Ændringslog**: Alle væsentlige ændringer dokumenteres i `changelog.md`
- **Studievejledning**: Brug `study_guide.md` for at få et overblik over kursusnavigationen
- **Problemsskabeloner**: Brug GitHubs problemsskabeloner til fejlrapporter og funktionsønsker
- **Adfærdskodeks**: Alle bidragydere skal følge Microsofts adfærdskodeks for open source

### Læringssti

Følg modulerne i rækkefølge (00-12) for at få det optimale læringsudbytte:
1. **00-02**: Grundlæggende (Introduktion, grundlæggende begreber, sikkerhed)
2. **03**: Kom godt i gang med praktisk implementering
3. **04-05**: Praktisk implementering og avancerede emner
4. **06-10**: Fællesskab, bedste praksis og anvendelser fra den virkelige verden
5. **11**: Omfattende øvelser i databaseintegration (13 øvelser i rækkefølge)
6. **12**: Værktøjer til MCP-udvikling

### Supportressourcer

- **Dokumentation**: https://modelcontextprotocol.io/
- **Specifikation**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Fællesskab og diskussion**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Relaterede kurser**: Se README.md for andre læringsforløb fra Microsoft

### Almindelig fejlfinding

**Q: Min PR mislykkes i oversættelseskontrollen**
A: Sørg for, at du kun har redigeret engelske Markdown-filer i rodmodulets mapper og ikke oversatte versioner.

**Q: Hvordan tilføjer jeg et nyt sprog??**
A: Sprogunderstøttelse administreres via co-op-translator-arbejdsgangen. Opret et problem for at drøfte tilføjelse af nye sprog.

**Q: Kodeeksemplerne virker ikke**
A: Sørg for, at du har fulgt installationsvejledningen i den pågældende eksempels README. Kontrollér, at du har installeret de korrekte versioner af afhængighederne.

**Q: Billederne vises ikke**
A: Kontrollér, at billedstierne er relative og bruger skråstreger fremad. Billeder skal være i `images/` mappen eller `translated_images/` til lokaliserede versioner.

### Ydelseshensyn

- Oversættelsesarbejdsgangen kan tage flere minutter at gennemføre
- Store billeder bør optimeres, før de indsendes
- Hold de enkelte Markdown-filer fokuserede og af en rimelig størrelse
- Brug relative links for at gøre indholdet mere portabelt

### Projektstyring

Dette projekt følger Microsofts praksis for open source:
- MIT-licens for kode og dokumentation
- Microsofts adfærdskodeks for open source
- CLA kræves for bidrag
- Sikkerhedsproblemer: Følg retningslinjerne i SECURITY.md
- Support: Se SUPPORT.md for hjælp og supportressourcer

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->