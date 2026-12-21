# AGENTS.md

## Projectoverzicht

**MCP voor beginners** is een open source-educatief curriculum om het Model Context Protocol te leren (MCP) - een gestandaardiseerd raamwerk voor interacties tussen AI-modellen en clienttoepassingen. Deze repository biedt uitgebreide leermaterialen met praktische codevoorbeelden in meerdere programmeertalen.

### Belangrijke technologieën

- **Programmeertalen**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks en SDK's**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, voorheen FastMCP) voor Python
  - LangChain4j (Java)
- **Databases**: PostgreSQL met de pgvector-extensie
- **Cloudplatforms**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Buildtools**: npm, Maven, pip, Cargo
- **Documentatie**: Markdown met geautomatiseerde vertaling naar meerdere talen (meer dan 48 talen)

### Architectuur

- **13 curriculummodules (00-12)**: Een opeenvolgend leertraject van de basis tot geavanceerde onderwerpen
- **Praktijklabs**: Praktische oefeningen met volledige oplossingscode in meerdere talen
- **Voorbeeldprojecten**: Werkende MCP-server- en clientimplementaties
- **Vertaalsysteem**: Geautomatiseerde GitHub Actions-workflow voor ondersteuning van meerdere talen
- **Afbeeldingsbestanden**: Gecentraliseerde map met afbeeldingen en vertaalde versies

## Huidige MCP-versies

Gecontroleerd op **2026-12-04 (UTC)** aan de hand van de onderstaande officiële bronnen. Dit zijn
migratiedoelen; dit betekent niet dat elk voorbeeld al is gemigreerd.
De specificatie-landingspagina en de volledige gepubliceerde releasegeschiedenis
vermelden beide **2026-07-28** als de nieuwste stabiele revisie. Richt je niet op een
conceptversie of releasekandidaat.

| Component | Doelversie | Protocolondersteuning of runtimebeleid | Officiële bron |
|---|---|---|---|
| MCP-specificatie | `2026-07-28` | Huidige stabiele revisie | [Specificatie](https://modelcontextprotocol.io/specification/2026-07-28), [releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [wijzigingslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Gebruik de huidige `MCPServer` API en controleer het doelprotocol | [Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Gebruik de modulaire client-, server- en core-pakketten; gebruik de verouderde adapter niet voor nieuwe voorbeelden | [Release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node-adapter | `2.1.2` | Adapterreleases hebben een eigen versiereeks | [SDK-pakketversies](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Controleer moderne ontdekking en onderhandeling per aanvraag, niet alleen de pakketversie; 2.4.1 (2026-12-04) verhelpt serialisatie van geannoteerde inhoud, schrijft null-eigenschappen die door de gebruiker zijn gedefinieerd en verhelpt dubbele base64 in sampling; de Tasks-extensie is het afzonderlijke `ModelContextProtocol.Extensions.Tasks` 2.4.1-pakket (afhankelijkheid met exacte versie) | [Release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Gebruik `io.modelcontextprotocol.modern`; de verouderde API is niet het doel | [Release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Selecteer `MODERN` expliciet; een verouderde standaardinstelling toont geen conformiteit aan | [Release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Controleer het gedrag van het doelprotocol na de API-migratie | [Release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, als een vervanging Go nodig heeft | `1.9.0` | Ondersteunt de doelrevisie; voeg geen andere taal toe zonder een reden die specifiek is voor de les | [Release](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Gebruik deze stabiele release, niet een oudere standaardversie van een pakketspiegel | [Release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Conformiteitssuite van de upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Vastgezet in [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); verwachte fouten zijn als uitgangspunt vastgelegd in [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Een vastgezette prerelease: de npm `latest` tag (`0.1.16`) dateert van vóór `2026-07-28` en heeft er geen vereisten voor. Zet de versie opnieuw vast op een stabiele release zodra die dit ondersteunt `2026-07-28` | [Conformiteitsrepository](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Nieuwste gecontroleerde LTS-release; gebruik hetzelfde doel in voorbeeldinstructies en CI | [Release-index](https://nodejs.org/dist/index.json) |
| .NET SDK / runtime | `10.0.404` / `10.0.15` | Huidig actief LTS-kanaal; stel in op `net10.0` | [Releasemetadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | De nieuwste LTS-Java-familie is 25 | [LTS-families](https://api.adoptium.net/v3/info/available_releases), [release](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Ondersteunde CPython-release geselecteerd voor reproduceerbare validatie van voorbeelden; dit betekent niet dat 3.13 de nieuwste minor release is | [Windows-releases](https://www.python.org/downloads/windows/), [release](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Huidige stabiele compiler gecontroleerd | [Manifest van stabiel kanaal](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Elke actuele les en README van een voorbeeld moet het volgende vermelden:

> Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik de [wijzigingslog van de revisie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
als migratiechecklist. Alleen een SDK-upgrade is niet voldoende: test
`server/discover`, metagegevens van aanvragen, `resultType`, versiegerelateerde fouten en elke
functie die het voorbeeld beschikbaar stelt. Upgrade of vervang voorbeelden in plaats van
verouderd protocolgedrag als actueel te presenteren. Maak onvermijdelijke belemmeringen zichtbaar en
markeer niet-uitgevoerde controles als **NIET GEVERIFIEERD** met de reden daarvoor.

Een geslaagde aanroep in MCP Inspector, een geslaagde pakketrestore en een geslaagd
upstream-conformiteitsscenario beantwoorden drie verschillende vragen: "reageert deze
peer op deze aanroep?", "kunnen deze pakketten worden opgelost?" en "voldoet deze
implementatie aan de controles van dit scenario?". Presenteer het ene niet als bewijs
voor het andere.

**Auditgeschiedenis:** Eerdere gedateerde audits en gap-analyses blijven in de geschiedenis staan
om de traceerbaarheid te waarborgen. Als een nieuwere audit of deze tabel afwijkt van een oudere,
heeft de nieuwere gedateerde bron voorrang. Vermeld dit expliciet wanneer je een
pagina bijwerkt die naar een oudere audit verwijst, in plaats van het eerdere verslag te verwijderen.

## Installatieopdrachten

Dit is een repository die zich richt op documentatie. Het meeste instellen gebeurt binnen afzonderlijke voorbeeldprojecten en labs.

### Repository instellen

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Werken met voorbeeldprojecten

Voorbeeldprojecten bevinden zich in:
- `03-GettingStarted/samples/` - Taalspecifieke voorbeelden
- `03-GettingStarted/01-first-server/solution/` - Eerste serverimplementaties
- `03-GettingStarted/02-client/solution/` - Clientimplementaties
- `11-MCPServerHandsOnLabs/` - Uitgebreide labs voor database-integratie

Elk voorbeeldproject bevat eigen installatie-instructies:

#### TypeScript/JavaScript-projecten
```bash
cd <project-directory>
npm install
npm start
```

#### Python-projecten
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-projecten
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Ontwikkelworkflow

### MCP 7-28-gereedheid

#### Gereedheidschecklist voor de repository

- [x] **Duidelijkheid voor nieuwe bijdragers**: Dit bestand beschrijft het doel van de repository,
  de structuur, bijdragenregels en installatiepaden voor voorbeelden.
- [x] **Build-,/test- en/lintopdrachten met exacte vlaggen**:
  - Lintcontrole van repositorydocumentatie:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Controle van linkpatronen in repositorydocumentatie:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validatie van TypeScript-voorbeelden:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validatie van Python-voorbeelden:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validatie van Java-voorbeelden:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Eén realistische workflow die een MCP-tool kan worden**:
  `validate_curriculum_change`
- [x] **Invoer/uitvoer zijn expliciet** (zie onderstaande specificatie).
- [x] **Machtigingen en foutscenario's zijn gedocumenteerd** (zie onderstaande specificatie).
- [x] **Testbaarheid in CI is expliciet** (deterministische opdrachten, expliciete
  exitcodes en machineleesbare uitvoer).

#### Voorgestelde MCP-toolworkflow: `validate_curriculum_change`

##### Doel

Documentatiewijzigingen in het curriculum en de status van representatieve voorbeeldcode valideren
vóór samenvoeging.

##### Invoer

- `changed_paths: string[]` (verplicht) - relatieve paden die in de PR zijn gewijzigd.
- `run_docs_lint: boolean` (standaard `true`)
- `run_links_audit: boolean` (standaard `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (standaard alles `false`)

##### Uitvoer

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Machtigingen

- Bestanden in de werkruimte lezen en door tools gegenereerde artefacten schrijven (bijv. lint-
  rapporten, testlogboeken) alleen; geen schrijfbewerkingen naar `translations/` of
  `translated_images/`.
- Lokale shellopdrachten uitvoeren.
- Optionele netwerktoegang, uitsluitend voor het herstellen van pakketten (`npm ci`,
  `python -m pip install`, `mvn` afhankelijkheidsresolutie).
- Geen toestemming om te pushen, samen te voegen of te wijzigen `translations/` of
  `translated_images/`.

##### Foutscenario's

- `E_NO_INPUT_PATHS`: `changed_paths` leeg.
- `E_INVALID_PATH`: invoerpad valt buiten de hoofdmap van de repository.
- `E_LINT_FAILED`: markdown-lint eindigt met een niet-nulstatus.
- `E_LINK_AUDIT_FAILED`: opdracht voor linkcontrole eindigt met een niet-nulstatus.
- `E_SAMPLE_TEST_FAILED`: test van voorbeeld/build eindigt met een niet-nulstatus.
- `E_TIMEOUT`: opdracht overschreed de ingestelde time-out.

##### Aanbevolen CI-contract

Configureer een CI-taak voor geautomatiseerde validatie die:

- wordt geactiveerd bij pull-aanvragen met wijzigingen in `*.md`, voorbeeldcode of dit bestand.
- De exacte bovenstaande opdrachten uitvoert.
- Logboeken als artefacten bewaart.
- De taak laat mislukken bij elke niet-nulstatus.

#### Als je een MCP-server uit deze repository distribueert

- [ ] Lees de definitieve MCP- `2026-07-28` wijzigingslog:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Controleer of de geselecteerde SDK-release MCP ondersteunt `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Verwijder aannames over sessies en handshakes; behandel elke aanvraag als
  zelfstandig:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Verzend `Mcp-Method` en `Mcp-Name` headers voor onbewerkte HTTP-aanvragen:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Retourneer Invalid Params (`-32602`) voor een ontbrekende resource.
- [ ] Migreer verouderde Roots, Sampling, Logging en Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Gebruik de Tasks-extensie in plaats van de voormalige experimentele core-API:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Controleer de autorisatie op verbeteringen voor OAuth en OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Documentatiestructuur

- **Modules 00-12**: Kerninhoud van het curriculum in opeenvolgende volgorde (module 12 is `12-tooling`)
- **vertalingen/**: Taalspecifieke versies (automatisch gegenereerd; niet rechtstreeks bewerken)
- **translated_images/**: Gelokaliseerde afbeeldingsversies (automatisch gegenereerd)
- **afbeeldingen/**: Bronafbeeldingen en diagrammen

### Documentatie wijzigen

1. Bewerk alleen de Engelse markdown-bestanden in de hoofdmap van de modules (00-12)
2. Werk indien nodig afbeeldingen bij in de map `images/` directory
3. De co-op-translator GitHub Action genereert automatisch vertalingen
4. Vertalingen worden opnieuw gegenereerd wanneer naar de main-branch wordt gepusht

### Werken met vertalingen

- **Geautomatiseerde vertaling**: De GitHub Actions-workflow verzorgt alle vertalingen
- **Bewerk** bestanden in de map NIET handmatig `translations/` directory
- Vertaalmetadata zijn opgenomen in elk vertaald bestand
- Ondersteunde talen: meer dan 48 talen, waaronder Arabisch, Chinees, Frans, Duits, Hindi, Japans, Koreaans, Portugees, Russisch, Spaans en nog veel meer

## Testinstructies

### Documentatie valideren

Omdat dit voornamelijk een documentatierepository is, ligt de nadruk bij testen op:

1. **Controle van linkpatronen**: Markdown-links weergeven ter controle

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Codevoorbeelden valideren**: Controleren of codevoorbeelden worden gecompileerd/uitvoeren

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-linting**: Consistentie van de opmaak controleren

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Voorbeeldprojecten testen

Elk taalspecifiek voorbeeld bevat een eigen testmethode:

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

## Richtlijnen voor codestijl

### Documentatiestijl

- Gebruik duidelijke taal die geschikt is voor beginners
- Voeg waar mogelijk codevoorbeelden in meerdere talen toe
- Volg de best practices voor Markdown:
  - Gebruik ATX-stijl voor koppen (`#` syntaxis)
  - Gebruik afgebakende codeblokken met taalaanduidingen
  - Voeg beschrijvende alternatieve tekst toe aan afbeeldingen
  - Houd regels redelijk kort (geen harde limiet, maar gebruik je gezonde verstand)

### Stijl van codevoorbeelden

#### TypeScript/JavaScript
- Gebruik ES-modules (`import`/`export`)
- Volg de conventies van de strikte modus van TypeScript
- Voeg typeannotaties toe
- Richt je op ES2022

#### Python
- Volg de stij richtlijnen van PEP 8
- Gebruik waar nodig typehints
- Voeg docstrings toe aan functies en klassen
- Gebruik moderne Python-functies (3.10+, de minimaal ondersteunde versie van de `mcp` SDK)

#### Java
- Volg de conventies van Spring Boot
- Gebruik functies van Java 21
- Volg de standaardstructuur voor Maven-projecten
- Voeg Javadoc-opmerkingen toe

### Bestandsindeling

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

## Bouwen en implementeren

### Documentatie implementeren

De repository gebruikt GitHub Pages of een vergelijkbare dienst voor het hosten van documentatie (indien van toepassing). Wijzigingen aan de hoofdbranch starten:

1. Vertaalworkflow (`.github/workflows/co-op-translator.yml`)
2. Automatische vertaling van alle Engelstalige Markdown-bestanden
3. Lokalisatie van afbeeldingen indien nodig

### Geen bouwproces vereist

Deze repository bevat voornamelijk Markdown-documentatie. Voor de kerninhoud van het curriculum is geen compilatie- of bouwstap nodig.

### Voorbeeldproject implementeren

Individuele voorbeeldprojecten kunnen implementatie-instructies bevatten:
- Zie `03-GettingStarted/09-deployment/` voor richtlijnen voor het implementeren van MCP-servers
- Voorbeelden van implementatie op Azure Container Apps in `11-MCPServerHandsOnLabs/`

## Richtlijnen voor bijdragen

### Proces voor pull requests

1. **Forken en klonen**: Fork de repository en kloon je fork lokaal
2. **Een branch maken**: Gebruik beschrijvende branchnamen (bijv. `fix/typo-module-3`, `add/python-example`)
3. **Wijzigingen aanbrengen**: Bewerk alleen Engelstalige Markdown-bestanden (geen vertalingen)
4. **Lokaal testen**: Controleer of Markdown correct wordt weergegeven
5. **Een PR indienen**: Gebruik duidelijke PR-titels en -beschrijvingen
6. **CLA**: Onderteken desgevraagd de Microsoft Contributor License Agreement

### Indeling van PR-titels

Gebruik duidelijke, beschrijvende titels:
- `[Module XX] Brief description` voor wijzigingen die specifiek zijn voor een module
- `[Samples] Description` voor wijzigingen in voorbeeldcode
- `[Docs] Description` voor algemene updates van de documentatie

### Waar je aan kunt bijdragen

- Fouten in documentatie of codevoorbeelden oplossen
- Nieuwe codevoorbeelden in aanvullende talen
- Bestaande inhoud verduidelijken en verbeteren
- Nieuwe casestudy's of praktijkvoorbeelden
- Meldingen van onduidelijke of onjuiste inhoud

### Wat je NIET moet doen

- Bewerk bestanden in de `translations/` map niet rechtstreeks
- Bewerk de `translated_images/` map niet
- Voeg geen grote binaire bestanden toe zonder overleg
- Wijzig geen bestanden van de vertaalworkflow zonder afstemming

## Aanvullende opmerkingen

### Repository onderhouden

- **Wijzigingslogboek**: Alle belangrijke wijzigingen worden vastgelegd in `changelog.md`
- **Studiegids**: Gebruik `study_guide.md` voor een overzicht van de navigatie door het curriculum
- **Issuesjablonen**: Gebruik GitHub-issuesjablonen voor bugmeldingen en functieverzoeken
- **Gedragscode**: Alle bijdragers moeten de Microsoft Open Source Code of Conduct volgen

### Leertraject

Doorloop de modules in de aangegeven volgorde (00-12) voor optimaal leren:
1. **00-02**: Basisbeginselen (Inleiding, kernconcepten, beveiliging)
2. **03**: Aan de slag met praktische implementatie
3. **04-05**: Praktische implementatie en geavanceerde onderwerpen
4. **06-10**: Community, best practices en toepassingen uit de praktijk
5. **11**: Uitgebreide labs voor database-integratie (13 opeenvolgende labs)
6. **12**: Tools voor MCP-ontwikkeling

### Hulpbronnen

- **Documentatie**: https://modelcontextprotocol.io/
- **Specificatie**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Community en discussie**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Gerelateerde cursussen**: Bekijk README.md voor andere leertrajecten van Microsoft

### Veelvoorkomende problemen oplossen

**V: Mijn PR slaagt niet voor de vertaalcontrole**
A: Zorg ervoor dat je alleen Engelstalige Markdown-bestanden in de hoofdmodulemappen hebt bewerkt, en geen vertaalde versies.

**V: Hoe voeg ik een nieuwe taal toe?**
A: Taalondersteuning wordt beheerd via de workflow van co-op-translator. Open een issue om het toevoegen van nieuwe talen te bespreken.

**V: Codevoorbeelden werken niet**
A: Zorg ervoor dat je de installatie-instructies in de README van het betreffende voorbeeld hebt gevolgd. Controleer of de juiste versies van de afhankelijkheden zijn geïnstalleerd.

**V: Afbeeldingen worden niet weergegeven**
A: Controleer of de afbeeldingspaden relatief zijn en schuine strepen naar voren gebruiken. Afbeeldingen horen in de `images/` map of `translated_images/` voor gelokaliseerde versies.

### Prestatieoverwegingen

- De vertaalworkflow kan enkele minuten duren
- Optimaliseer grote afbeeldingen voordat je ze commit
- Houd afzonderlijke Markdown-bestanden gericht en redelijk klein
- Gebruik relatieve koppelingen voor betere overdraagbaarheid

### Projectbeheer

Dit project volgt de open-sourcepraktijken van Microsoft:
- MIT-licentie voor code en documentatie
- Microsoft Open Source Code of Conduct
- Voor bijdragen is een CLA vereist
- Beveiligingsproblemen: volg de richtlijnen in SECURITY.md
- Ondersteuning: zie SUPPORT.md voor hulpbronnen

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->