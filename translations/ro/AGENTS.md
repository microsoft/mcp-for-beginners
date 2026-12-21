# AGENTS.md

## Prezentarea proiectului

**MCP pentru începători** este un curriculum educațional open-source pentru învățarea Model Context Protocol (MCP) - un cadru standardizat pentru interacțiunile dintre modelele AI și aplicațiile client. Acest depozit oferă materiale de învățare cuprinzătoare, cu exemple practice de cod în mai multe limbaje de programare.

### Tehnologii cheie

- **Limbaje de programare**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Cadre și SDK-uri**: 
  - SDK-ul MCP modular (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, denumit anterior FastMCP) pentru Python
  - LangChain4j (Java)
- **Baze de date**: PostgreSQL cu extensia pgvector
- **Platforme cloud**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Instrumente de compilare**: npm, Maven, pip, Cargo
- **Documentație**: Markdown cu traducere automată în mai multe limbi (peste 48 de limbi)

### Arhitectură

- **13 module de curriculum (00-12)**: Parcurs de învățare secvențial, de la noțiuni fundamentale la subiecte avansate
- **Laboratoare practice**: Exerciții practice cu cod complet de soluție în mai multe limbaje
- **Proiecte demonstrative**: Implementări funcționale de servere și clienți MCP
- **Sistem de traducere**: Flux de lucru GitHub Actions automatizat pentru suport multilingv
- **Resurse de imagine**: Director centralizat de imagini cu versiuni traduse

## Versiunile MCP curente

Verificat la **2026-12-04 (UTC)** în raport cu sursele oficiale de mai jos. Acestea sunt
ținte de migrare, nu o afirmație că toate exemplele au fost deja migrate.
Pagina principală a specificației și istoricul complet al versiunilor publicate
identifică ambele **2026-07-28** drept cea mai recentă revizie stabilă. Nu vizați o
versiune draft sau o versiune candidat.

| Componentă | Versiune țintă | Suportul protocolului sau politica de execuție | Sursă oficială |
|---|---|---|---|
| Specificația MCP | `2026-07-28` | Revizia stabilă curentă | [Specificație](https://modelcontextprotocol.io/specification/2026-07-28), [versiuni](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Folosiți API-ul `MCPServer` curent și verificați protocolul țintă | [Versiune](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK JavaScript | `2.4.0` | Folosiți pachetele modulare client, server și core; nu utilizați adaptorul vechi pentru exemple noi | [Versiune](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptor Node JavaScript | `2.1.2` | Versiunile adaptorului au propria secvență de versiuni | [Versiuni ale pachetelor SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK-ul# C (`ModelContextProtocol`) | `2.4.1` | Verificați descoperirea modernă și negocierea pentru fiecare solicitare, nu doar versiunea pachetului; versiunea 2.4.1 (2026-12-04) remediază serializarea conținutului adnotat, scrie proprietățile definite de utilizator cu valoarea null și remediază codificarea base64 dublă la eșantionare; extensia Tasks este un pachet separat `ModelContextProtocol.Extensions.Tasks` 2.4.1 (dependență cu versiunea exactă) | [Versiune](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Folosiți `io.modelcontextprotocol.modern`; API-ul vechi nu este ținta | [Versiune](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Selectați `MODERN` în mod explicit; o valoare implicită veche nu demonstrează conformitatea | [Versiune](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Verificați comportamentul pentru protocolul țintă după migrarea API-ului | [Versiune](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, dacă este nevoie de un înlocuitor în Go | `1.9.0` | Suportă revizia țintă; nu adăugați alt limbaj fără un motiv specific lecției | [Versiune](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Folosiți această versiune stabilă, nu o valoare implicită mai veche dintr-o oglindă de pachete | [Versiune](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suita de conformitate din amonte | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fixat în [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); eșecurile așteptate sunt consemnate ca bază de referință în [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). O versiune pre-lansare fixată: eticheta npm `latest` tag (`0.1.16`) este anterioară versiunii `2026-07-28` și nu are un set de cerințe pentru aceasta. Fixați din nou la o versiune stabilă când una va acoperi `2026-07-28` | [Depozitul de conformitate](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Cea mai recentă versiune LTS verificată; folosiți aceeași țintă în instrucțiunile exemplelor și în CI | [Indexul versiunilor](https://nodejs.org/dist/index.json) |
| SDK .NET / runtime | `10.0.404` / `10.0.15` | Canalul LTS activ curent; vizați `net10.0` | [Metadatele versiunii](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Cea mai recentă generație Java LTS este 25 | [Generații LTS](https://api.adoptium.net/v3/info/available_releases), [versiune](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versiune CPython acceptată, selectată pentru validarea reproductibilă a exemplelor; nu înseamnă că 3.13 este cea mai nouă versiune minoră | [Versiuni Windows](https://www.python.org/downloads/windows/), [versiune](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilatorul stabil curent verificat | [Manifestul canalului stabil](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Fiecare lecție curentă și fișier README al exemplului trebuie să precizeze:

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți [jurnalul modificărilor reviziei](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ca listă de verificare pentru migrare. Actualizarea unui SDK nu este suficientă: testați
`server/discover`, metadatele solicitării, `resultType`, erorile de versiune și fiecare
caracteristică expusă de exemplu. Actualizați sau înlocuiți exemplele în loc să prezentați
comportamentul vechi al protocolului drept actual. Faceți vizibile blocajele inevitabile și
marcați verificările neexecutate cu **NEVERIFICAT** și precizați motivul.

Un apel reușit în MCP Inspector, o restaurare reușită a pachetelor și un scenariu de
conformitate din amonte trecut cu succes răspund la trei întrebări diferite: „răspunde
acest partener la acest apel?”, „se rezolvă aceste pachete?” și „îndeplinește această
implementare verificările acestui scenariu?”. Nu prezentați unul drept dovadă
pentru altul.

**Istoricul auditurilor:** Auditurile anterioare datate și analizele lacunelor rămân în istoric
pentru trasabilitate. Când un audit mai nou sau acest tabel nu este de acord cu unul
mai vechi, sursa datată mai recentă o înlocuiește pe cea anterioară. Menționați explicit acest lucru când actualizați o
pagină care citează un audit mai vechi, în loc să ștergeți înregistrarea anterioară.

## Comenzi de configurare

Acesta este un depozit axat pe documentație. Cea mai mare parte a configurării se desfășoară în cadrul proiectelor demonstrative și al laboratoarelor individuale.

### Configurarea depozitului

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Lucrul cu proiectele demonstrative

Proiectele demonstrative se găsesc în:
- `03-GettingStarted/samples/` - Exemple specifice fiecărui limbaj
- `03-GettingStarted/01-first-server/solution/` - Primele implementări de server
- `03-GettingStarted/02-client/solution/` - Implementări de client
- `11-MCPServerHandsOnLabs/` - Laboratoare cuprinzătoare de integrare a bazelor de date

Fiecare proiect demonstrativ conține propriile instrucțiuni de configurare:

#### Proiecte/TypeScript/JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Proiecte Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Proiecte Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Flux de lucru pentru dezvoltare

### Pregătire pentru MCP 7-28

#### Listă de verificare a pregătirii depozitului

- [x] **Claritate pentru noii colaboratori**: Acest fișier definește scopul depozitului,
  structura, regulile de contribuție și căile de configurare a exemplelor.
- [x] **Comenzi de compilare,/testare și/lint, cu opțiunile exacte**:
  - Lint pentru documentația depozitului:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Auditul tiparelor de linkuri din documentația depozitului:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validarea exemplelor TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validarea exemplelor Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validarea exemplelor Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un flux de lucru realist care poate deveni un instrument MCP**:
  `validate_curriculum_change`
- [x] **Intrările și/ieșirile sunt explicite** (consultați specificația de mai jos).
- [x] **Permisiunile și modurile de eșec sunt documentate** (consultați specificația de mai jos).
- [x] **Testabilitatea CI este explicită** (comenzi deterministe,
  coduri de ieșire explicite și ieșiri care pot fi citite automat).

#### Flux de lucru candidat pentru un instrument MCP: `validate_curriculum_change`

##### Obiectiv

Validarea modificărilor documentației curriculumului și a stării de sănătate a codului reprezentativ din exemple
înainte de integrare.

##### Intrări

- `changed_paths: string[]` (obligatoriu) - căi relative modificate în PR.
- `run_docs_lint: boolean` (implicit `true`)
- `run_links_audit: boolean` (implicit `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (toate implicit `false`)

##### Ieșiri

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permisiuni

- Citirea fișierelor din spațiul de lucru și scrierea artefactelor generate de instrument (de exemplu, rapoarte de lint
  și jurnale de testare) numai; fără scrieri în `translations/` sau în
  `translated_images/`.
- Executarea comenzilor shell locale.
- Acces opțional la rețea doar pentru restaurarea pachetelor (`npm ci`,
  `python -m pip install`, `mvn` și rezolvarea dependențelor).
- Fără permisiunea de a publica, integra sau modifica `translations/` sau
  `translated_images/`.

##### Moduri de eșec

- `E_NO_INPUT_PATHS`: `changed_paths` gol.
- `E_INVALID_PATH`: calea de intrare iese din rădăcina depozitului.
- `E_LINT_FAILED`: lint-ul Markdown se încheie cu un cod diferit de zero.
- `E_LINK_AUDIT_FAILED`: comanda de audit al linkurilor se încheie cu un cod diferit de zero.
- `E_SAMPLE_TEST_FAILED`: testul sau compilarea exemplului/se încheie cu un cod diferit de zero.
- `E_TIMEOUT`: comanda a depășit limita de timp configurată.

##### Contract CI recomandat

Pentru a automatiza validarea, configurați o sarcină CI care:

- Se declanșează la solicitările de integrare care modifică `*.md`, codul exemplelor sau acest fișier.
- Execută comenzile exacte enumerate mai sus.
- Păstrează jurnalele ca artefacte.
- Eșuează sarcina la orice cod de ieșire diferit de zero.

#### Dacă distribuiți un server MCP din acest depozit

- [ ] Citiți jurnalul final al modificărilor MCP `2026-07-28` al versiunii:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verificați dacă versiunea SDK selectată acceptă MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Eliminați presupunerile privind sesiunile și handshake-ul; tratați fiecare solicitare ca fiind
  autonomă:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Trimiteți anteturile `Mcp-Method` și `Mcp-Name` pentru solicitările HTTP brute:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Returnați Invalid Params (`-32602`) pentru o resursă lipsă.
- [ ] Migrați Roots, Sampling, Logging și Dynamic Client Registration, care sunt depreciate:
  Migrate:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Folosiți extensia Tasks în locul fostului API experimental din nucleu:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Revizuiți autorizarea pentru consolidarea OAuth și OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Structura documentației

- **Modulele 00-12**: Conținutul curriculumului de bază, în ordine secvențială (modulul 12 este `12-tooling`)
- **traduceri/**: Versiuni specifice fiecărei limbi (generate automat; nu le editați direct)
- **translated_images/**: Versiuni localizate ale imaginilor (generate automat)
- **imagini/**: Imagini și diagrame sursă

### Efectuarea modificărilor în documentație

1. Editați numai fișierele Markdown în limba engleză din directoarele modulelor din rădăcină (00-12)
2. Actualizați imaginile din directorul `images/` dacă este necesar
3. Acțiunea GitHub co-op-translator va genera automat traducerile
4. Traducerile sunt regenerate la publicarea pe ramura main

### Lucrul cu traducerile

- **Traducere automată**: Fluxul de lucru GitHub Actions gestionează toate traducerile
- **NU editați manual fișierele** din directorul `translations/` files
- Metadatele traducerii sunt încorporate în fiecare fișier tradus
- Limbi acceptate: peste 48 de limbi, inclusiv arabă, chineză, franceză, germană, hindi, japoneză, coreeană, portugheză, rusă, spaniolă și multe altele

## Instrucțiuni de testare

### Validarea documentației

Deoarece acesta este în principal un depozit de documentație, testarea se concentrează pe:

1. **Auditul tiparelor de linkuri**: Listarea linkurilor Markdown pentru revizuire

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validarea exemplelor de cod**: Testarea compilării exemplelor de cod și rularea/testelor

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown**: Verificarea consecvenței formatării

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testarea proiectelor demonstrative

Fiecare exemplu specific unui limbaj include propria abordare de testare:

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

## Recomandări privind stilul codului

### Stilul documentației

- Folosiți un limbaj clar, accesibil începătorilor
- Includeți exemple de cod în mai multe limbaje, dacă este cazul
- Respectați bunele practici Markdown:
  - Folosiți antete în stil ATX (`#` sintaxă)
  - Folosiți blocuri de cod delimitate cu identificatori de limbaj
  - Includeți text alternativ descriptiv pentru imagini
  - Păstrați lungimea liniilor la un nivel rezonabil (nu există o limită strictă, dar folosiți-vă discernământul)

### Stilul exemplelor de cod

#### TypeScript/JavaScript
- Folosiți module ES (`import`/`export`)
- Respectați convențiile modului strict TypeScript
- Includeți adnotări de tip
- Vizați ES2022

#### Python
- Respectați recomandările de stil PEP 8
- Folosiți indicații de tip acolo unde este cazul
- Includeți docstring-uri pentru funcții și clase
- Folosiți funcționalitățile moderne Python (3.10+, versiunea minimă acceptată de `mcp` SDK)

#### Java
- Respectați convențiile Spring Boot
- Folosiți funcționalitățile Java 21
- Respectați structura standard a proiectelor Maven
- Includeți comentarii Javadoc

### Organizarea fișierelor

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

## Compilare și implementare

### Implementarea documentației

Depozitul folosește GitHub Pages sau un serviciu similar pentru găzduirea documentației (dacă este cazul). Modificările aduse ramurii principale declanșează:

1. Fluxul de lucru pentru traducere (`.github/workflows/co-op-translator.yml`)
2. Traducerea automată a tuturor fișierelor Markdown în limba engleză
3. Localizarea imaginilor, după caz

### Nu este necesar niciun proces de compilare

Acest depozit conține în principal documentație Markdown. Pentru conținutul de bază al programei nu este necesară nicio etapă de compilare sau construire.

### Implementarea proiectelor-exemplu

Proiectele-exemplu individuale pot include instrucțiuni de implementare:
- Consultați `03-GettingStarted/09-deployment/` pentru recomandări privind implementarea serverelor MCP
- Exemple de implementare în Azure Container Apps în `11-MCPServerHandsOnLabs/`

## Recomandări privind contribuțiile

### Procesul de creare a cererilor de extragere

1. **Creați un fork și clonați depozitul**: Creați un fork al depozitului și clonați local fork-ul
2. **Creați o ramură**: Folosiți nume descriptive pentru ramuri (de ex., `fix/typo-module-3`, `add/python-example`)
3. **Efectuați modificările**: Editați numai fișierele Markdown în limba engleză (nu traducerile)
4. **Testați local**: Verificați dacă Markdown-ul este redat corect
5. **Trimiteți o cerere de extragere**: Folosiți titluri și descrieri clare pentru cererile de extragere
6. **CLA**: Semnați Acordul de licență pentru contribuitorii Microsoft când vi se solicită

### Formatul titlului cererii de extragere

Folosiți titluri clare și descriptive:
- `[Module XX] Brief description` pentru modificări specifice unui modul
- `[Samples] Description` pentru modificări ale codului-exemplu
- `[Docs] Description` pentru actualizări generale ale documentației

### Ce puteți contribui

- Corecturi ale erorilor din documentație sau din exemplele de cod
- Exemple de cod noi în limbaje suplimentare
- Clarificări și îmbunătățiri ale conținutului existent
- Studii de caz sau exemple practice noi
- Rapoarte privind probleme legate de conținut neclar sau incorect

### Ce să NU faceți

- Nu editați direct fișierele din `translations/` director
- Nu editați directorul `translated_images/` director
- Nu adăugați fișiere binare mari fără o discuție prealabilă
- Nu modificați fișierele fluxului de lucru pentru traducere fără coordonare

## Note suplimentare

### Întreținerea depozitului

- **Jurnalul modificărilor**: Toate modificările semnificative sunt documentate în `changelog.md`
- **Ghid de studiu**: Folosiți `study_guide.md` pentru o prezentare generală a navigării în programa de studiu
- **Șabloane pentru probleme**: Folosiți șabloanele GitHub pentru probleme pentru a raporta erori și a solicita funcționalități
- **Codul de conduită**: Toți contribuitorii trebuie să respecte Codul de conduită Microsoft Open Source

### Parcursul de învățare

Parcurgeți modulele în ordine (00-12) pentru o învățare optimă:
1. **00-02**: Noțiuni fundamentale (Introducere, concepte de bază, securitate)
2. **03**: Noțiuni introductive cu implementare practică
3. **04-05**: Implementare practică și subiecte avansate
4. **06-10**: Comunitate, bune practici și aplicații din lumea reală
5. **11**: Laboratoare complete de integrare a bazelor de date (13 laboratoare consecutive)
6. **12**: Instrumente pentru dezvoltarea MCP

### Resurse de asistență

- **Documentație**: https://modelcontextprotocol.io/
- **Specificație**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunitate și discuții**: [Discord Microsoft Foundry](https://aka.ms/foundry/discord)
- **Cursuri conexe**: Consultați README.md pentru alte parcursuri de învățare Microsoft

### Depanare frecventă

**Î: Cererea mea de extragere nu trece verificarea traducerii**
R: Asigurați-vă că ați editat doar fișierele Markdown în limba engleză din directoarele modulelor rădăcină, nu versiunile traduse.

**Î: Cum adaug o limbă nouă?**
R: Asistența lingvistică este gestionată prin fluxul de lucru co-op-translator. Deschideți o problemă pentru a discuta adăugarea de limbi noi.

**Î: Exemplele de cod nu funcționează**
R: Asigurați-vă că ați urmat instrucțiunile de configurare din fișierul README al exemplului respectiv. Verificați dacă aveți instalate versiunile corecte ale dependențelor.

**Î: Imaginile nu se afișează**
R: Verificați dacă sunt folosite căi relative pentru imagini și bare oblice. Imaginile trebuie să se afle în directorul `images/` sau `translated_images/` pentru versiunile localizate.

### Considerații privind performanța

- Fluxul de lucru pentru traducere poate dura câteva minute
- Imaginile mari trebuie optimizate înainte de a fi trimise
- Păstrați fișierele Markdown individuale bine delimitate și de dimensiuni rezonabile
- Folosiți linkuri relative pentru o portabilitate mai bună

### Guvernanța proiectului

Acest proiect respectă practicile Microsoft privind proiectele open source:
- Licența MIT pentru cod și documentație
- Codul de conduită Microsoft Open Source
- Este necesar CLA pentru contribuții
- Probleme de securitate: urmați recomandările din SECURITY.md
- Asistență: consultați SUPPORT.md pentru resurse de ajutor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->