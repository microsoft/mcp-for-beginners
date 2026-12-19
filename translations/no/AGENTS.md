# AGENTS.md

## Prosjektoversikt

**MCP for nybegynnere** er et åpen kildekode-læreplan for å lære Model Context Protocol (MCP) – et standardisert rammeverk for samhandling mellom AI-modeller og klientprogrammer. Dette repositoriet inneholder omfattende læringsmateriell med praktiske kodeeksempler i flere programmeringsspråk.

### Nøkkelteknologier

- **Programmeringsspråk**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Rammeverk og SDK-er**: 
  - Modulær MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, tidligere FastMCP) for Python
  - LangChain4j (Java)
- **Databaser**: PostgreSQL med pgvector-utvidelsen
- **Skyplattformer**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Byggverktøy**: npm, Maven, pip, Cargo
- **Dokumentasjon**: Markdown med automatisert oversettelse til flere språk (over 48 språk)

### Arkitektur

- **13 kursmoduler (00-12)**: Trinnvis læringsløp fra grunnleggende til avanserte emner
- **Praktiske laboratorieoppgaver**: Praktiske øvelser med komplett løsningskode på flere språk
- **Eksempelprosjekter**: Fungerende implementasjoner av MCP-servere og -klienter
- **Oversettelsessystem**: Automatisert GitHub Actions-arbeidsflyt for støtte for flere språk
- **Bildefiler**: Sentralisert bildemappe med oversatte versjoner

## Gjeldende MCP-versjoner

Kontrollert **2026-12-04 (UTC)** mot de offisielle kildene nedenfor. Dette er
mål for migrering, ikke en påstand om at alle eksemplene allerede er migrert.
Spesifikasjonens landingsside og den fullstendige publiserte utgivelseshistorikken
identifiserer begge **2026-07-28** som den nyeste stabile revisjonen. Ikke bruk en
kladd eller utgivelseskandidat som mål.

| Komponent | Målversjon | Protokollstøtte eller kjøretidspolicy | Offisiell kilde |
|---|---|---|---|
| MCP-spesifikasjon | `2026-07-28` | Gjeldende stabile revisjon | [Spesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28), [utgivelser](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [endringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Bruk den gjeldende `MCPServer` API-en og kontroller målprotokollen | [Utgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Bruk de modulære klient-, server- og kjernepakkene; ikke bruk den eldre adapteren i nye eksempler | [Utgivelse](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node-adapter | `2.1.2` | Adapterutgivelser har sin egen versjonsrekke | [SDK-pakkeversjoner](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Kontroller moderne oppdagelse og forhandling for hver forespørsel, ikke bare pakkeversjonen; 2.4.1 (2026-12-04) retter serialisering av merket innhold, skriver null for brukerdefinerte egenskaper og retter dobbel base64-koding i sampling; Tasks-utvidelsen er den separate `ModelContextProtocol.Extensions.Tasks` 2.4.1-pakken (avhengighet med eksakt versjon) | [Utgivelse](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Bruk `io.modelcontextprotocol.modern`; det eldre API-et er ikke målet | [Utgivelse](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Velg `MODERN` uttrykkelig; en eldre standardinnstilling dokumenterer ikke samsvar | [Utgivelse](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Kontroller atferden for målprotokollen etter migrering av API-et | [Utgivelse](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, hvis en erstatning trenger Go | `1.9.0` | Støtter målrevisjonen; ikke legg til et nytt språk uten en grunn knyttet til den aktuelle leksjonen | [Utgivelse](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Bruk denne stabile utgivelsen, ikke en eldre standardversjon fra et pakkespeil | [Utgivelse](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Oppstrøms samsvarstestpakke | `0.2.0-alpha.12` (innsending `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Festet i [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml). Forventede feil er etablert som grunnlinje i [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). En forhåndsutgivelse er festet: npm `latest` taggen (`0.1.16`) er eldre enn `2026-07-28` og har ikke noe kravsett for den. Fest på nytt til en stabil utgivelse når en slik dekker `2026-07-28` | [Samsvarsrepo](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Nyeste LTS-utgivelse som er kontrollert; bruk samme mål i eksempelinstruksjoner og CI | [Utgivelsesindeks](https://nodejs.org/dist/index.json) |
| .NET SDK / kjøretid | `10.0.404` / `10.0.15` | Gjeldende aktive LTS-kanal; bruk `net10.0` | [Utgivelsesmetadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Nyeste LTS-familie for Java er 25 | [LTS-familier](https://api.adoptium.net/v3/info/available_releases), [utgivelse](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Støttet CPython-utgivelse valgt for reproduserbar validering av eksempler; dette er ikke en påstand om at 3.13 er den nyeste mindre versjonen | [Windows-utgivelser](https://www.python.org/downloads/windows/), [utgivelse](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Gjeldende stabile kompilator som er kontrollert | [Manifest for stabil kanal](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Hver gjeldende leksjon og README for eksempelprosjekter må angi:

> Denne leksjonen retter seg mot [MCP-spesifikasjon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk [revisjonens endringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
som sjekkliste for migreringen. Det er ikke nok å oppgradere SDK-en: test
`server/discover`, forespørselsmetadata, `resultType`, versjonsfeil og hver
funksjon som eksemplet eksponerer. Oppgrader eller erstatt eksempler i stedet for å presentere
eldre protokollatferd som gjeldende. Gjør uunngåelige hindringer synlige, og
merk kontroller som ikke er kjørt, **IKKE VERIFISERT** med begrunnelsen.

Et vellykket kall i MCP Inspector, en vellykket gjenoppretting av pakker og en bestått
oppstrøms samsvarstest besvarer tre ulike spørsmål: «svarer denne
motparten på dette kallet?», «kan disse pakkene løses?», og «består denne
implementasjonen kontrollene for dette scenarioet?». Ikke framstill ett av dem som bevis
for et annet.

**Revisjonshistorikk:** Tidligere daterte revisjoner og gap-analyser beholdes i historikken
for sporbarhet. Når en nyere revisjon eller denne tabellen er uenig med en eldre
revisjon, erstatter den nyere daterte kilden den eldre. Oppgi dette uttrykkelig når du oppdaterer en
side som viser til en eldre revisjon, i stedet for å slette den tidligere oppføringen.

## Oppsettskommandoer

Dette er et dokumentasjonsfokusert repositorium. Det meste av oppsettet skjer i de enkelte eksempelprosjektene og laboratorieoppgavene.

### Oppsett av repositoriet

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Arbeid med eksempelprosjekter

Eksempelprosjektene finnes i:
- `03-GettingStarted/samples/` - Språkspesifikke eksempler
- `03-GettingStarted/01-first-server/solution/` - Første serverimplementasjoner
- `03-GettingStarted/02-client/solution/` - Klientimplementasjoner
- `11-MCPServerHandsOnLabs/` - Omfattende laboratorieoppgaver for databaseintegrasjon

Hvert eksempelprosjekt har egne oppsettsinstruksjoner:

#### TypeScript/JavaScript-prosjekter
```bash
cd <project-directory>
npm install
npm start
```

#### Python-prosjekter
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-prosjekter
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Utviklingsarbeidsflyt

### Klar for MCP 7-28

#### Sjekkliste for klargjøring av repoet

- [x] **Tydelighet for nye bidragsytere**: Denne filen beskriver repositoriets formål,
  struktur, bidragsregler og oppsettsbaner for eksempler.
- [x] **Bygg/test/lint-kommandoer med nøyaktige flagg**:
  - Linting av dokumentasjon i repositoriet:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Kontroll av lenkemønstre i dokumentasjonen:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validering av TypeScript-eksempler:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validering av Python-eksempler:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validering av Java-eksempler:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Én realistisk arbeidsflyt som kan bli et MCP-verktøy**:
  `validate_curriculum_change`
- [x] **Inndata/og utdata er tydelig angitt** (se spesifikasjonen nedenfor).
- [x] **Tillatelser og feilmoduser er dokumentert** (se spesifikasjonen nedenfor).
- [x] **CI-testbarhet er tydelig angitt** (deterministiske kommandoer, eksplisitte
  returkoder og maskinlesbare utdata).

#### Kandidat til MCP-verktøyarbeidsflyt: `validate_curriculum_change`

##### Mål

Valider dokumentasjonsendringer i læreplanen og helsen til representativ eksempelkode
før sammenslåing.

##### Inndata

- `changed_paths: string[]` (obligatorisk) - relative baner til filer som er endret i PR-en.
- `run_docs_lint: boolean` (standard `true`)
- `run_links_audit: boolean` (standard `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (alle som standard `false`)

##### Utdata

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Tillatelser

- Les filer i arbeidsområdet og skriv artefakter generert av verktøyet (f.eks. lint-
  rapporter og testlogger) bare; ingen skriving til `translations/` eller
  `translated_images/`.
- Kjør lokale skallkommandoer.
- Valgfri nettverkstilgang kun for gjenoppretting av pakker (`npm ci`,
  `python -m pip install`, `mvn` avhengighetsoppløsning).
- Ingen tillatelse til å pushe, slå sammen eller endre `translations/` eller
  `translated_images/`.

##### Feilmoduser

- `E_NO_INPUT_PATHS`: `changed_paths` tom.
- `E_INVALID_PATH`: inndatabane går utenfor roten av repositoriet.
- `E_LINT_FAILED`: Markdown-linting avsluttes med en feilkode.
- `E_LINK_AUDIT_FAILED`: kommandoen for lenkekontroll avsluttes med en feilkode.
- `E_SAMPLE_TEST_FAILED`: eksempeltest/bygging avsluttes med en feilkode.
- `E_TIMEOUT`: kommandoen overskred den konfigurerte tidsgrensen.

##### Anbefalt CI-kontrakt

For å automatisere validering konfigurerer du en CI-jobb som:

- Kjøres ved pull requests som berører `*.md`, eksempelkode eller denne filen.
- Kjører de nøyaktige kommandoene som er oppført ovenfor.
- Lagrer logger som artefakter.
- Feiler jobben ved enhver returkode som ikke er null.

#### Hvis du leverer en MCP-server fra dette repoet

- [ ] Les den endelige MCP- `2026-07-28` endringsloggen:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Kontroller at den valgte SDK-utgivelsen støtter MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Fjern antakelser om økter og håndtrykk; behandle hver forespørsel som
  selvstendig:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Send `Mcp-Method` og `Mcp-Name` headere for rå HTTP-forespørsler:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Returner Invalid Params (`-32602`) når en ressurs mangler.
- [ ] Migrer utfaset Roots, Sampling, Logging og Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Bruk Tasks-utvidelsen i stedet for det tidligere eksperimentelle kjerne-API-et:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Gjennomgå autorisasjon med tanke på sikkerhetsforbedringer for OAuth og OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentasjonsstruktur

- **Moduler 00–12**: Kjerneinnhold i læreplanen i kronologisk rekkefølge (modul 12 er `12-tooling`)
- **oversettelser/**: Språkspesifikke versjoner (genereres automatisk; ikke rediger direkte)
- **translated_images/**: Lokaliserte bildeversjoner (genereres automatisk)
- **bilder/**: Kildefiler for bilder og diagrammer

### Gjøre endringer i dokumentasjonen

1. Rediger bare de engelske Markdown-filene i rotkatalogene for modulene (00-12)
2. Oppdater bilder i `images/` katalogen ved behov
3. GitHub-handlingen co-op-translator genererer oversettelser automatisk
4. Oversettelser genereres på nytt når det pushes til hovedgrenen

### Arbeid med oversettelser

- **Automatisk oversettelse**: Arbeidsflyten i GitHub Actions håndterer alle oversettelser
- **IKKE rediger manuelt** filer i `translations/` katalogen
- Oversettelsesmetadata er innebygd i hver oversatte fil
- Støttede språk: over 48 språk, inkludert arabisk, kinesisk, fransk, tysk, hindi, japansk, koreansk, portugisisk, russisk, spansk og mange flere

## Testinstruksjoner

### Validering av dokumentasjon

Siden dette hovedsakelig er et dokumentasjonsrepo, fokuserer testingen på:

1. **Kontroll av lenkemønstre**: List opp Markdown-lenker for gjennomgang

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validering av kodeeksempler**: Kontroller at kodeeksemplene kompilerer/kjør

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-linting**: Kontroller at formateringen er konsekvent

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testing av eksempelprosjekter

Hvert språkspesifikke eksempel har sin egen testmetode:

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

### Dokumentasjonsstil

- Bruk et tydelig språk som er lett å forstå for nybegynnere
- Ta med kodeeksempler på flere språk der det er relevant
- Følg beste praksis for Markdown:
  - Bruk overskrifter i ATX-stil (`#` syntaks)
  - Bruk kodeblokker avgrenset med språkidentifikatorer
  - Legg til beskrivende alternativ tekst for bilder
  - Hold linjene passe korte (ingen fast grense, men bruk sunn fornuft)

### Stil for kodeeksempler

#### TypeScript/JavaScript
- Bruk ES-moduler (`import`/`export`)
- Følg konvensjonene for streng modus i TypeScript
- Inkluder typeannotasjoner
- Bruk ES2022 som målversjon

#### Python
- Følg stilretningslinjene i PEP 8
- Bruk typehint der det er hensiktsmessig
- Inkluder docstrings for funksjoner og klasser
- Bruk moderne Python-funksjoner (3.10+, som er minimumsversjonen som støttes av `mcp` SDK)

#### Java
- Følg konvensjonene for Spring Boot
- Bruk funksjonene i Java 21
- Følg standard Maven-prosjektstruktur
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

## Bygging og distribusjon

### Distribusjon av dokumentasjon

Lagringsstedet bruker GitHub Pages eller en lignende tjeneste til å være vert for dokumentasjon (hvis relevant). Endringer i hovedgrenen utløser:

1. Oversettelsesarbeidsflyt (`.github/workflows/co-op-translator.yml`)
2. Automatisk oversettelse av alle engelske Markdown-filer
3. Lokalisering av bilder etter behov

### Ingen byggeprosess nødvendig

Dette lagringsstedet inneholder hovedsakelig Markdown-dokumentasjon. Det er ikke nødvendig med kompilering eller bygging av kjerneinnholdet i læreplanen.

### Distribusjon av eksempelprosjekter

Enkelte eksempelprosjekter kan ha distribusjonsinstruksjoner:
- Se `03-GettingStarted/09-deployment/` for veiledning om distribusjon av MCP-servere
- eksempler på distribusjon med Azure Container Apps i `11-MCPServerHandsOnLabs/`

## Retningslinjer for bidrag

### Prosess for pull requests

1. **Fork og klon**: Fork lagringsstedet og klon din egen fork lokalt
2. **Opprett en gren**: Bruk beskrivende grennavn (f.eks. `fix/typo-module-3`, `add/python-example`)
3. **Gjør endringer**: Rediger bare engelske Markdown-filer (ikke oversettelsene)
4. **Test lokalt**: Kontroller at Markdown vises riktig
5. **Send inn en PR**: Bruk tydelige PR-titler og -beskrivelser
6. **CLA**: Signer Microsoft Contributor License Agreement når du blir bedt om det

### Format for PR-tittel

Bruk tydelige, beskrivende titler:
- `[Module XX] Brief description` for endringer som gjelder bestemte moduler
- `[Samples] Description` for endringer i eksempelkode
- `[Docs] Description` for generelle oppdateringer av dokumentasjonen

### Hva du kan bidra med

- Feilrettinger i dokumentasjon eller kodeeksempler
- Nye kodeeksempler på flere språk
- Presiseringer og forbedringer av eksisterende innhold
- Nye casestudier eller praktiske eksempler
- Feilrapporter om uklart eller feilaktig innhold

### Hva du IKKE skal gjøre

- Ikke rediger filer direkte i `translations/` katalogen
- Ikke rediger `translated_images/` katalogen
- Ikke legg til store binærfiler uten å diskutere det først
- Ikke endre filer for oversettelsesarbeidsflyten uten samordning

## Ytterligere merknader

### Vedlikehold av lagringsstedet

- **Endringslogg**: Alle vesentlige endringer er dokumentert i `changelog.md`
- **Studieveiledning**: Bruk `study_guide.md` for en oversikt over navigeringen i læreplanen
- **Mal for saker**: Bruk GitHub-maler for saker til feilrapporter og funksjonsforespørsler
- **Atferdsregler**: Alle bidragsytere må følge Microsofts atferdsregler for åpen kildekode

### Læringsløp

Følg modulene i rekkefølge (00-12) for best mulig læringsutbytte:
1. **00-02**: Grunnleggende (Introduksjon, kjernebegreper, sikkerhet)
2. **03**: Kom i gang med praktisk implementering
3. **04-05**: Praktisk implementering og avanserte emner
4. **06-10**: Fellesskap, beste praksis og anvendelser fra virkeligheten
5. **11**: Omfattende laboratorieøvelser for databaseintegrasjon (13 laboratorieøvelser i rekkefølge)
6. **12**: Verktøy for MCP-utvikling

### Støtteressurser

- **Dokumentasjon**: https://modelcontextprotocol.io/
- **Spesifikasjon**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Fellesskap og diskusjon**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Relaterte kurs**: Se README.md for andre læringsløp fra Microsoft

### Vanlig feilsøking

**Spm.: PR-en min mislykkes i oversettelseskontrollen**
Svar: Kontroller at du bare har redigert engelske Markdown-filer i rotkatalogene for moduler, ikke oversatte versjoner.

**Spm.: Hvordan legger jeg til et nytt språk?**
Svar: Språkstøtte administreres gjennom arbeidsflyten for co-op-translator. Opprett en sak for å diskutere støtte for nye språk.

**Spm.: Kodeeksemplene fungerer ikke**
Svar: Kontroller at du har fulgt oppsettsinstruksjonene i README-filen for det aktuelle eksemplet. Sjekk at du har installert riktige versjoner av avhengighetene.

**Spm.: Bilder vises ikke**
Svar: Kontroller at bildestiene er relative og bruker skråstreker (/). Bilder skal ligge i `images/` katalogen eller `translated_images/` for lokaliserte versjoner.

### Ytelseshensyn

- Oversettelsesarbeidsflyten kan ta flere minutter å fullføre
- Store bilder bør optimaliseres før de legges inn
- Hold de enkelte Markdown-filene avgrensede og passe korte
- Bruk relative lenker for bedre portabilitet

### Prosjektstyring

Dette prosjektet følger Microsofts praksis for åpen kildekode:
- MIT-lisens for kode og dokumentasjon
- Microsofts atferdsregler for åpen kildekode
- CLA kreves for bidrag
- Sikkerhetsproblemer: Følg retningslinjene i SECURITY.md
- Støtte: Se SUPPORT.md for hjelpressurser

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->