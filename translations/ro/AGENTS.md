# AGENTS.md

## Prezentarea proiectului

**MCP for Beginners** este un curriculum educațional open-source pentru învățarea Model Context Protocol (MCP) - un cadru standardizat pentru interacțiunile dintre modelele AI și aplicațiile client. Acest depozit oferă materiale de învățare cuprinzătoare și exemple practice de cod în mai multe limbaje de programare.

### Tehnologii-cheie

- **Limbaje de programare**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Cadre și SDK-uri**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, cunoscut anterior ca FastMCP) pentru Python
  - LangChain4j (Java)
- **Baze de date**: PostgreSQL cu extensia pgvector
- **Platforme cloud**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Instrumente de compilare**: npm, Maven, pip, Cargo
- **Documentație**: Markdown cu traducere automată în mai multe limbi (peste 48 de limbi)

### Arhitectură

- **13 module de curriculum (00-12)**: Parcurs de învățare secvențial, de la concepte fundamentale la subiecte avansate
- **Laboratoare practice**: Exerciții practice cu cod complet pentru soluții în mai multe limbaje
- **Proiecte demonstrative**: Implementări funcționale de servere și clienți MCP
- **Sistem de traducere**: Flux de lucru GitHub Actions automatizat pentru suport multilingv
- **Resurse de imagine**: Director centralizat de imagini cu versiuni traduse

## Versiuni MCP actuale

Verificat la **2026-12-04 (UTC)** în raport cu sursele oficiale de mai jos. Acestea sunt
ținte de migrare, nu o afirmație că toate exemplele au fost deja migrate.
Pagina principală a specificației și istoricul complet al versiunilor publicate
indică ambele **2026-07-28** ca fiind cea mai recentă revizie stabilă. Nu vizați o
versiune preliminară sau un candidat pentru lansare.

| Componentă | Versiune vizată | Suport pentru protocol sau politică de execuție | Sursă oficială |
|---|---|---|---|
| Specificația MCP | `2026-07-28` | Revizia stabilă actuală | [Specificație](https://modelcontextprotocol.io/specification/2026-07-28), [versiuni](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [jurnal de modificări](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Folosiți API-ul `MCPServer` actual și verificați protocolul vizat | [Versiune](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK JavaScript | `2.4.0` | Folosiți pachetele modulare pentru client, server și nucleu; nu folosiți adaptorul vechi pentru exemplele noi | [Versiune](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptor Node pentru JavaScript | `2.1.2` | Versiunile adaptorului au propria secvență de versiuni | [Versiuni ale pachetelor SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK# C (`ModelContextProtocol`) | `2.4.1` | Verificați descoperirea modernă și negocierea pentru fiecare solicitare, nu doar versiunea pachetului; 2.4.1 (2026-12-04) remediază serializarea conținutului cu adnotări, scrie proprietățile definite de utilizator cu valoarea null și corectează codificarea base64 dublă în sampling; extensia Tasks este pachetul separat `ModelContextProtocol.Extensions.Tasks` 2.4.1 (dependență cu versiunea exactă) | [Versiune](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Folosiți `io.modelcontextprotocol.modern`; API-ul vechi nu este ținta | [Versiune](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Selectați `MODERN` în mod explicit; o valoare implicită veche nu demonstrează conformitatea | [Versiune](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Verificați comportamentul față de protocolul vizat după migrarea API-ului | [Versiune](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, dacă este nevoie de un înlocuitor în Go | `1.9.0` | Acceptă revizia vizată; nu adăugați un alt limbaj fără un motiv specific lecției | [Versiune](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Folosiți această versiune stabilă, nu o valoare implicită mai veche din oglinda de pachete | [Versiune](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suită de conformitate din proiectul upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fixată în [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); eșecurile așteptate sunt înregistrate ca bază de referință în [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). O versiune preliminară fixată: eticheta npm `latest` precede (`0.1.16`) și nu are un set de cerințe pentru aceasta. Fixați din nou la o versiune stabilă când va exista una care include `2026-07-28` aceasta `2026-07-28` | [Depozit de conformitate](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Cea mai recentă versiune LTS verificată; folosiți aceeași țintă în instrucțiunile exemplelor și în CI | [Indexul versiunilor](https://nodejs.org/dist/index.json) |
| SDK .NET / runtime | `10.0.404` / `10.0.15` | Canalul LTS activ în prezent; vizați `net10.0` | [Metadate despre versiuni](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Cea mai recentă familie Java LTS este 25 | [Familii LTS](https://api.adoptium.net/v3/info/available_releases), [versiuni](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versiune CPython acceptată, selectată pentru validarea reproductibilă a exemplelor; nu afirmăm că 3.13 este cea mai nouă versiune minoră | [Versiuni Windows](https://www.python.org/downloads/windows/), [versiune](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilatorul stabil actual, verificat | [Manifestul canalului stabil](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Fiecare lecție actuală și fiecare fișier README al exemplelor trebuie să precizeze:

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți [jurnalul de modificări al reviziei](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
drept listă de verificare pentru migrare. O simplă actualizare a SDK-ului nu este suficientă: testați
`server/discover`, metadatele solicitării, `resultType`, erorile de versiune și fiecare
funcționalitate expusă de exemplu. Actualizați sau înlocuiți exemplele în loc să prezentați
comportamentul vechi al protocolului drept actual. Păstrați vizibile blocajele inevitabile și
marcați verificările neexecutate cu **NEVERIFICAT** și precizați motivul.

Un apel reușit în MCP Inspector, restaurarea reușită a unui pachet și un
scenariu de conformitate upstream trecut răspund la trei întrebări diferite: „răspunde acest
interlocutor la acest apel?”, „se rezolvă aceste pachete?” și „îndeplinește această
implementare verificările scenariului?”. Nu prezentați una drept dovadă
pentru alta.

**Istoricul auditurilor:** Auditurile datate anterior și analizele lacunelor rămân în istoric
pentru trasabilitate. Dacă un audit mai nou sau acest tabel contrazice o versiune mai veche,
sursa datată mai recent prevalează. Menționați explicit acest lucru când actualizați o
pagină care citează un audit mai vechi, în loc să ștergeți înregistrarea anterioară.

## Comenzi de configurare

Acesta este un depozit axat pe documentație. Cea mai mare parte a configurării se face în cadrul proiectelor demonstrative și al laboratoarelor individuale.

### Configurarea depozitului

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Lucrul cu proiectele demonstrative

Proiectele demonstrative se găsesc în:
- `03-GettingStarted/samples/` Exemple specifice limbajului
- `03-GettingStarted/01-first-server/solution/` Primele implementări de server
- `03-GettingStarted/02-client/solution/` Implementări de client
- `11-MCPServerHandsOnLabs/` Laboratoare complete de integrare a bazelor de date

Fiecare proiect demonstrativ conține propriile instrucțiuni de configurare:

#### TypeScript/Proiecte JavaScript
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
- [x] **Comenzi de compilare/testare/și lint cu argumentele exacte**:
  - Lint pentru documentația depozitului:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Auditarea modelului de legături din documentația depozitului:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validarea exemplelor TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validarea exemplelor Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validarea exemplelor Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un flux de lucru realist care poate deveni un instrument MCP**:
  `validate_curriculum_change`
- [x] **Intrările/și ieșirile sunt explicite** (consultați specificația de mai jos).
- [x] **Permisiunile și modurile de eșec sunt documentate** (consultați specificația de mai jos).
- [x] **Testabilitatea în CI este explicită** (comenzi deterministe,
  coduri de ieșire și ieșiri lizibile automat).

#### Flux de lucru candidat pentru un instrument MCP: `validate_curriculum_change`

##### Obiectiv

Validarea modificărilor documentației curriculumului și a stării de
sănătate a codului reprezentativ din exemple înainte de integrare.

##### Intrări

- `changed_paths: string[]` (necesare) - căi relative modificate în PR.
- `run_docs_lint: boolean` (implicit `true`)
- `run_links_audit: boolean` (implicit `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (toate în mod implicit `false`)

##### Ieșiri

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permisiuni

- Citirea fișierelor din spațiul de lucru și scrierea artefactelor generate de instrument (de exemplu, rapoarte
  lint și jurnale de testare) numai; fără scrieri în `translations/` sau
  `translated_images/`.
- Executarea comenzilor shell locale.
- Acces opțional la rețea numai pentru restaurarea pachetelor (`npm ci`,
  `python -m pip install`, `mvn` rezolvarea dependențelor).
- Fără permisiunea de a trimite modificări, de a face merge sau de a modifica `translations/` sau
  `translated_images/`.

##### Moduri de eșec

- `E_NO_INPUT_PATHS`: `changed_paths` gol.
- `E_INVALID_PATH`: calea de intrare iese din rădăcina depozitului.
- `E_LINT_FAILED`: lintul Markdown se încheie cu un cod diferit de zero.
- `E_LINK_AUDIT_FAILED`: comanda de auditare a legăturilor se încheie cu un cod diferit de zero.
- `E_SAMPLE_TEST_FAILED`: testarea exemplului sau/compilarea se încheie cu un cod diferit de zero.
- `E_TIMEOUT`: comanda a depășit limita de timp configurată.

##### Contract CI recomandat

Pentru a automatiza validarea, configurați o sarcină CI care:

- Se declanșează la solicitările de integrare care modifică `*.md`, codul exemplelor sau acest fișier.
- Execută comenzile exacte enumerate mai sus.
- Păstrează jurnalele ca artefacte.
- Eșuează sarcina la orice cod de ieșire diferit de zero.

#### Dacă livrați un server MCP din acest depozit

- [ ] Citiți jurnalul de modificări MCP `2026-07-28` final:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verificați dacă versiunea SDK selectată acceptă MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Eliminați presupunerile despre sesiune și handshake; tratați fiecare solicitare ca
  fiind independentă:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Trimiteți `Mcp-Method` și `Mcp-Name` antete pentru solicitările HTTP brute:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Returnați Invalid Params (`-32602`) pentru o resursă lipsă.
- [ ] Migrați Roots, Sampling, Logging și Dynamic Client Registration, care sunt
  învechite:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Folosiți extensia Tasks în locul fostului API experimental din nucleu:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Revizuiți autorizarea pentru consolidarea OAuth și OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Structura documentației

- **Modulele 00-12**: Conținutul curriculumului de bază, în ordine secvențială (modulul 12 este `12-tooling`)
- **traduceri/**: Versiuni specifice fiecărei limbi (generate automat; nu le editați direct)
- **translated_images/**: Versiuni localizate ale imaginilor (generate automat)
- **images/**: Imagini și diagrame sursă

### Modificarea documentației

1. Editați numai fișierele Markdown în engleză din directoarele modulelor din rădăcină (00-12)
2. Actualizați imaginile din directorul `images/` dacă este necesar
3. Acțiunea GitHub co-op-translator va genera automat traducerile
4. Traducerile sunt regenerate la trimiterea modificărilor în ramura main

### Lucrul cu traducerile

- **Traducere automată**: Fluxul de lucru GitHub Actions gestionează toate traducerile
- **NU editați manual fișierele** din directorul `translations/` directory
- Metadatele traducerii sunt încorporate în fiecare fișier tradus
- Limbi acceptate: peste 48 de limbi, inclusiv arabă, chineză, franceză, germană, hindi, japoneză, coreeană, portugheză, rusă, spaniolă și multe altele

## Instrucțiuni de testare

### Validarea documentației

Deoarece acesta este în principal un depozit de documentație, testarea se concentrează pe:

1. **Auditarea modelului de legături**: Enumerarea legăturilor Markdown pentru verificare

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validarea exemplelor de cod**: Testați dacă exemplele de cod se compilează/rulați

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown**: Verificați consecvența formatării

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

## Instrucțiuni privind stilul codului

### Stilul documentației

- Folosiți un limbaj clar, ușor de înțeles pentru începători
- Includeți exemple de cod în mai multe limbaje, acolo unde este cazul
- Respectați bunele practici Markdown:
  - Folosiți antete în stil ATX (`#` sintaxă)
  - Folosiți blocuri de cod delimitate cu identificatori de limbaj
  - Includeți text alternativ descriptiv pentru imagini
  - Păstrați lungimea liniilor rezonabilă (nu există o limită strictă, dar păstrați măsura)

### Stilul exemplelor de cod

#### TypeScript/JavaScript
- Folosiți module ES (`import`/`export`)
- Respectați convențiile modului strict din TypeScript
- Includeți adnotări de tip
- Vizați ES2022

#### Python
- Respectați regulile de stil PEP 8
- Folosiți indicii de tip acolo unde este cazul
- Includeți docstring-uri pentru funcții și clase
- Folosiți funcționalitățile moderne din Python (3.10+, versiunea minimă acceptată de `mcp` SDK)

#### Java
- Respectați convențiile Spring Boot
- Folosiți funcționalitățile din Java 21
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

### Nu este necesar un proces de compilare

Acest depozit conține în principal documentație Markdown. Pentru conținutul de bază al programei nu sunt necesare compilarea sau pași de construire.

### Implementarea proiectelor-exemplu

Proiectele-exemplu individuale pot include instrucțiuni de implementare:
- Consultați `03-GettingStarted/09-deployment/` pentru îndrumări privind implementarea serverelor MCP
- exemple de implementare în Azure Container Apps în `11-MCPServerHandsOnLabs/`

## Instrucțiuni privind contribuțiile

### Procesul de creare a unei cereri de extragere

1. **Creați un fork și clonați depozitul**: Creați un fork al depozitului și clonați-l local
2. **Creați o ramură**: Folosiți nume descriptive pentru ramuri (de exemplu, `fix/typo-module-3`, `add/python-example`)
3. **Faceți modificări**: Editați numai fișierele Markdown în limba engleză (nu traducerile)
4. **Testați local**: Verificați dacă Markdown se afișează corect
5. **Trimiteți o cerere de extragere**: Folosiți titluri și descrieri clare pentru cererile de extragere
6. **CLA**: Semnați Acordul de licență pentru colaboratorii Microsoft când vi se solicită

### Formatul titlului cererii de extragere

Folosiți titluri clare și descriptive:
- `[Module XX] Brief description` pentru modificări specifice modulului
- `[Samples] Description` pentru modificări ale codului de exemplu
- `[Docs] Description` pentru actualizări generale ale documentației

### Ce să contribuiți

- Corectări de erori în documentație sau exemple de cod
- Exemple noi de cod în limbaje suplimentare
- Clarificări și îmbunătățiri ale conținutului existent
- Studii de caz sau exemple practice noi
- Raportări de probleme privind conținut neclar sau incorect

### Ce să NU faceți

- Nu editați direct fișierele din `translations/` director
- Nu editați directorul `translated_images/` director
- Nu adăugați fișiere binare mari fără o discuție prealabilă
- Nu modificați fișierele fluxului de lucru pentru traducere fără coordonare

## Note suplimentare

### Întreținerea depozitului

- **Jurnal de modificări**: Toate modificările semnificative sunt documentate în `changelog.md`
- **Ghid de studiu**: Folosiți `study_guide.md` pentru o prezentare generală a navigării prin programă
- **Șabloane pentru probleme**: Folosiți șabloanele GitHub pentru raportarea erorilor și solicitarea de funcționalități
- **Cod de conduită**: Toți colaboratorii trebuie să respecte Codul de conduită Microsoft pentru Open Source

### Parcurs de învățare

Parcurgeți modulele în ordine succesivă (00-12) pentru o învățare optimă:
1. **00-02**: Noțiuni fundamentale (Introducere, concepte de bază, securitate)
2. **03**: Noțiuni introductive și implementare practică
3. **04-05**: Implementare practică și subiecte avansate
4. **06-10**: Comunitate, bune practici și aplicații din lumea reală
5. **11**: Laboratoare cuprinzătoare de integrare a bazelor de date (13 laboratoare succesive)
6. **12**: Instrumente pentru dezvoltarea MCP

### Resurse de asistență

- **Documentație**: https://modelcontextprotocol.io/
- **Specificație**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunitate și discuții**: [Discord Microsoft Foundry](https://aka.ms/foundry/discord)
- **Cursuri asociate**: Consultați README.md pentru alte parcursuri de învățare Microsoft

### Depanare frecventă

**Î: Cererea mea de extragere eșuează verificarea traducerii**
R: Asigurați-vă că ați editat doar fișierele Markdown în limba engleză din directoarele modulelor rădăcină, nu versiunile traduse.

**Î: Cum adaug o limbă nouă??**
R: Asistența lingvistică este gestionată prin fluxul de lucru co-op-translator. Deschideți o problemă pentru a discuta despre adăugarea unor limbi noi.

**Î: Exemplele de cod nu funcționează**
R: Asigurați-vă că ați urmat instrucțiunile de configurare din README-ul exemplului respectiv. Verificați dacă aveți instalate versiunile corecte ale dependențelor.

**Î: Imaginile nu se afișează**
R: Verificați dacă căile imaginilor sunt relative și folosesc bare oblice. Imaginile ar trebui să se afle în directorul `images/` sau `translated_images/` pentru versiunile localizate.

### Considerații privind performanța

- Finalizarea fluxului de lucru pentru traducere poate dura câteva minute
- Imaginile mari ar trebui optimizate înainte de a fi trimise
- Păstrați fișierele Markdown individuale concentrate pe un subiect și de dimensiuni rezonabile
- Folosiți linkuri relative pentru o portabilitate mai bună

### Guvernanța proiectului

Acest proiect respectă practicile Microsoft pentru open source:
- Licența MIT pentru cod și documentație
- Codul de conduită Microsoft pentru Open Source
- Contribuțiile necesită CLA
- Probleme de securitate: respectați îndrumările din SECURITY.md
- Asistență: consultați SUPPORT.md pentru resurse de ajutor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->