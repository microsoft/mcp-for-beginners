# AGENTS.md

## Projektübersicht

**MCP for Beginners** ist ein quelloffener Lehrplan zum Erlernen des Model Context Protocol (MCP) – eines standardisierten Frameworks für Interaktionen zwischen KI-Modellen und Clientanwendungen. Dieses Repository bietet umfassendes Lernmaterial mit praktischen Codebeispielen in mehreren Programmiersprachen.

### Wichtige Technologien

- **Programmiersprachen**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks und SDKs**: 
  - Modulares MCP-SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, früher FastMCP) für Python
  - LangChain4j (Java)
- **Datenbanken**: PostgreSQL mit pgvector-Erweiterung
- **Cloud-Plattformen**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Build-Tools**: npm, Maven, pip, Cargo
- **Dokumentation**: Markdown mit automatisierter Übersetzung in mehrere Sprachen (über 48 Sprachen)

### Architektur

- **13 Lehrplanmodule (00-12)**: Schrittweiser Lernpfad von den Grundlagen bis zu fortgeschrittenen Themen
- **Praktische Übungen**: Praktische Übungen mit vollständigem Lösungscode in mehreren Sprachen
- **Beispielprojekte**: Funktionsfähige MCP-Server- und Client-Implementierungen
- **Übersetzungssystem**: Automatisierter GitHub-Actions-Workflow für mehrsprachige Unterstützung
- **Bildmaterial**: Zentralisiertes Bildverzeichnis mit übersetzten Versionen

## Aktuelle MCP-Versionen

Überprüft am **2026-12-04 (UTC)** anhand der nachstehenden offiziellen Quellen. Dies sind
Migrationsziele und keine Aussage, dass bereits jedes Beispiel migriert wurde.
Die Spezifikationsübersichtsseite und der vollständige veröffentlichte Versionsverlauf
weisen beide **2026-07-28** als neueste stabile Revision aus. Verwende keine
Entwurfsversion und keinen Release Candidate als Ziel.

| Komponente | Zielversion | Protokollunterstützung oder Laufzeitrichtlinie | Offizielle Quelle |
|---|---|---|---|
| MCP-Spezifikation | `2026-07-28` | Aktuelle stabile Revision | [Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28), [Versionen](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python-SDK (`mcp`) | `2.3.0` | Verwende die aktuelle `MCPServer` API und überprüfe das Zielprotokoll | [Version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript-SDK | `2.4.0` | Verwende die modularen Client-, Server- und Core-Pakete; verwende für neue Beispiele nicht den Legacy-Adapter | [Version](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript-Node-Adapter | `2.1.2` | Für Adapter gilt eine eigene Versionsfolge | [SDK-Paketversionen](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Überprüfe moderne Erkennung und Aushandlung pro Anfrage, nicht nur die Paketversion; 2.4.1 (2026-12-04) behebt die Serialisierung annotierter Inhalte, schreibt benutzerdefinierte Eigenschaften mit dem Wert null und behebt doppelte Base64-Kodierung beim Sampling; die Tasks-Erweiterung ist das separate `ModelContextProtocol.Extensions.Tasks` Paket 2.4.1 (Abhängigkeit mit exakter Version) | [Version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java-SDK | `2.2.0` | Verwende `io.modelcontextprotocol.modern`; die Legacy-API ist nicht das Ziel | [Version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Wähle `MODERN` explizit aus; ein Legacy-Standardwert weist keine Konformität nach | [Version](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust-SDK (`rmcp`) | `3.12.1` | Überprüfe das Verhalten mit dem Zielprotokoll nach der Migration der API | [Version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go-SDK, falls ein Ersatz Go benötigt | `1.9.0` | Unterstützt die Zielrevision; füge keine weitere Sprache ohne einen lektionsspezifischen Grund hinzu | [Version](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Verwende diese stabile Version, nicht den älteren Standardwert des Paketspiegels | [Version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Upstream-Konformitätstestsuite | `0.2.0-alpha.12` (Commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fixiert in [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); erwartete Fehler werden als Baseline festgehalten in [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Ein Pin auf eine Vorabversion: Der npm `latest` Tag (`0.1.16`) liegt vor `2026-07-28` und enthält dafür keine Anforderungsliste. Fixiere die Version erneut auf eine stabile Version, sobald eine solche dies abdeckt `2026-07-28` | [Konformitäts-Repository](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Zuletzt überprüftes LTS-Release; verwende dasselbe Ziel in Beispielanweisungen und CI | [Release-Index](https://nodejs.org/dist/index.json) |
| .NET-SDK / Laufzeit | `10.0.404` / `10.0.15` | Aktueller aktiver LTS-Zweig; Ziel ist `net10.0` | [Release-Metadaten](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Die neueste LTS-Java-Version ist 25 | [LTS-Versionen](https://api.adoptium.net/v3/info/available_releases), [Version](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Unterstütztes CPython-Release, ausgewählt für die reproduzierbare Validierung der Beispiele; keine Aussage, dass 3.13 die neueste Nebenversion ist | [Windows-Versionen](https://www.python.org/downloads/windows/), [Version](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Aktuell überprüfter stabiler Compiler | [Manifest des Stable-Zweigs](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Jede aktuelle Lektion und jede README-Datei zu Beispielen muss Folgendes angeben:

> Diese Lektion zielt auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwende das [Änderungsprotokoll der Revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
als Migrations-Checkliste. Ein SDK-Upgrade allein reicht nicht aus: Teste
`server/discover`, Anfragemetadaten, `resultType`, Versionsfehler und alle
vom Beispiel bereitgestellten Funktionen. Aktualisiere oder ersetze Beispiele, statt
veraltetes Protokollverhalten als aktuell darzustellen. Mache unvermeidbare Hindernisse sichtbar und
kennzeichne nicht ausgeführte Prüfungen als **NICHT VERIFIZIERT** und gib den Grund dafür an.

Ein erfolgreicher Aufruf im MCP Inspector, eine erfolgreiche Paketwiederherstellung und ein erfolgreicher
Upstream-Konformitätstest beantworten drei verschiedene Fragen: „Beantwortet dieser
Peer diesen Aufruf?“, „Lassen sich diese Pakete auflösen?“ und „Erfüllt diese
Implementierung die Prüfungen für dieses Szenario?“ Stelle eines nicht als Nachweis
für ein anderes dar.

**Prüfungsverlauf:** Frühere datierte Prüfungen und Lückenanalysen bleiben aus Gründen der Nachvollziehbarkeit
im Verlauf erhalten. Widerspricht eine neuere Prüfung oder diese Tabelle einer älteren,
hat die neuere datierte Quelle Vorrang. Weise ausdrücklich darauf hin, wenn du eine
Seite aktualisierst, die auf eine ältere Prüfung verweist, statt den früheren Eintrag zu löschen.

## Einrichtungsbefehle

Dies ist ein Repository mit Schwerpunkt auf Dokumentation. Die meisten Einrichtungsschritte erfolgen in einzelnen Beispielprojekten und praktischen Übungen.

### Repository einrichten

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Mit Beispielprojekten arbeiten

Beispielprojekte befinden sich in:
- `03-GettingStarted/samples/` - Sprachspezifischen Beispielen
- `03-GettingStarted/01-first-server/solution/` - Ersten Serverimplementierungen
- `03-GettingStarted/02-client/solution/` - Clientimplementierungen
- `11-MCPServerHandsOnLabs/` - Umfassenden Übungen zur Datenbankintegration

Jedes Beispielprojekt enthält eigene Einrichtungsanweisungen:

#### TypeScript/JavaScript-Projekte
```bash
cd <project-directory>
npm install
npm start
```

#### Python-Projekte
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-Projekte
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Entwicklungsworkflow

### MCP-7-28-Bereitschaft

#### Checkliste zur Repository-Bereitschaft

- [x] **Übersichtlichkeit für neue Mitwirkende**: Diese Datei beschreibt Zweck und
  Struktur des Repositorys, Beitragsregeln und Einrichtungspfade für Beispiele.
- [x] **Build-/Test-/und Lint-Befehle mit exakten Flags**:
  - Lint-Prüfung der Repository-Dokumentation:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Musterprüfung für Links in der Repository-Dokumentation:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validierung von TypeScript-Beispielen:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validierung von Python-Beispielen:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validierung von Java-Beispielen:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Ein realistischer Workflow, der zu einem MCP-Tool werden kann**:
  `validate_curriculum_change`
- [x] **Eingaben/und Ausgaben sind eindeutig festgelegt** (siehe Spezifikation unten).
- [x] **Berechtigungen und Fehlersituationen sind dokumentiert** (siehe Spezifikation unten).
- [x] **Die Testbarkeit in CI ist eindeutig festgelegt** (deterministische Befehle, explizite
  Exit-Codes und maschinenlesbare Ausgaben).

#### Vorgeschlagener MCP-Tool-Workflow: `validate_curriculum_change`

##### Ziel

Änderungen an der Lehrplandokumentation und den repräsentativen Beispielcode validieren, um den
Zustand vor dem Zusammenführen zu überprüfen.

##### Eingaben

- `changed_paths: string[]` (erforderlich) – Im PR geänderte relative Pfade.
- `run_docs_lint: boolean` (Standard `true`)
- `run_links_audit: boolean` (Standard `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (standardmäßig alle `false`)

##### Ausgaben

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Berechtigungen

- Workspace-Dateien lesen und vom Tool erzeugte Artefakte schreiben (z. B. Lint-
  Berichte, Testprotokolle) nur; keine Schreibzugriffe auf `translations/` oder
  `translated_images/`.
- Lokale Shell-Befehle ausführen.
- Optionaler Netzwerkzugriff nur für die Paketwiederherstellung (`npm ci`,
  `python -m pip install`, `mvn` und die Auflösung von Abhängigkeiten).
- Keine Berechtigung zum Pushen, Zusammenführen oder Ändern von `translations/` oder
  `translated_images/`.

##### Fehlersituationen

- `E_NO_INPUT_PATHS`: `changed_paths` leer.
- `E_INVALID_PATH`: Eingabepfad verlässt das Stammverzeichnis des Repositorys.
- `E_LINT_FAILED`: Markdown-Lint-Prüfung endet mit einem Fehlercode.
- `E_LINK_AUDIT_FAILED`: Link-Prüfbefehl endet mit einem Fehlercode.
- `E_SAMPLE_TEST_FAILED`: Beispieltest oder/Build endet mit einem Fehlercode.
- `E_TIMEOUT`: Befehl überschreitet das konfigurierte Zeitlimit.

##### Empfohlene CI-Vereinbarung

Konfiguriere zur Automatisierung der Validierung einen CI-Job, der:

- bei Pull Requests ausgelöst wird, die `*.md`, Beispielcode oder diese Datei betreffen.
- Die oben aufgeführten exakten Befehle ausführt.
- Protokolle als Artefakte speichert.
- Den Job bei jedem Exit-Code ungleich null fehlschlagen lässt.

#### Wenn du einen MCP-Server aus diesem Repository veröffentlichst

- [ ] Lies das endgültige MCP- `2026-07-28` Änderungsprotokoll:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Überprüfe, ob das ausgewählte SDK-Release MCP unterstützt `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Entferne Annahmen zu Sitzungen und Handshakes; behandle jede Anfrage als
  in sich abgeschlossen:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Sende `Mcp-Method` und `Mcp-Name` Header für rohe HTTP-Anfragen:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Gib Invalid Params (`-32602`) für eine fehlende Ressource zurück.
- [ ] Migriere veraltete Roots, Sampling, Logging und Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Verwende die Tasks-Erweiterung anstelle der früheren experimentellen Core-API:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Überprüfe die Autorisierung im Hinblick auf die Härtung von OAuth und OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Dokumentationsstruktur

- **Module 00–12**: Kerninhalte des Lehrplans in sequenzieller Reihenfolge (Modul 12 ist `12-tooling`)
- **Übersetzungen/**: Sprachspezifische Versionen (automatisch generiert, nicht direkt bearbeiten)
- **translated_images/**: Lokalisierte Bildversionen (automatisch generiert)
- **Bilder/**: Quellbilder und Diagramme

### Dokumentation ändern

1. Bearbeite nur die englischen Markdown-Dateien in den Stammverzeichnissen der Module (00-12)
2. Aktualisiere Bilder im `images/` Verzeichnis, falls erforderlich
3. Die GitHub Action co-op-translator erstellt automatisch Übersetzungen
4. Übersetzungen werden bei jedem Push in den main-Branch neu erstellt

### Mit Übersetzungen arbeiten

- **Automatische Übersetzung**: Der GitHub-Actions-Workflow verarbeitet alle Übersetzungen
- **Bearbeite NICHT manuell** Dateien im `translations/` Verzeichnis
- Übersetzungsmetadaten sind in jede übersetzte Datei eingebettet
- Unterstützte Sprachen: über 48 Sprachen, darunter Arabisch, Chinesisch, Französisch, Deutsch, Hindi, Japanisch, Koreanisch, Portugiesisch, Russisch, Spanisch und viele weitere

## Testanweisungen

### Dokumentationsvalidierung

Da es sich hauptsächlich um ein Dokumentations-Repository handelt, konzentrieren sich die Tests auf:

1. **Musterprüfung für Links**: Markdown-Links zur Überprüfung auflisten

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validierung von Codebeispielen**: Überprüfen, ob Codebeispiele kompiliert werden/ausführen

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-Linting**: Einheitliche Formatierung überprüfen

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Tests für Beispielprojekte

Jedes sprachspezifische Beispiel enthält einen eigenen Testansatz:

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

## Richtlinien für den Codestil

### Dokumentationsstil

- Verwende eine klare, einsteigerfreundliche Sprache
- Füge gegebenenfalls Codebeispiele in mehreren Sprachen hinzu
- Halte dich an bewährte Markdown-Praktiken:
  - Verwende Überschriften im ATX-Stil (`#` Syntax)
  - Verwende umschließende Codeblöcke mit Sprachkennungen
  - Füge für Bilder aussagekräftige Alternativtexte hinzu
  - Achte auf angemessene Zeilenlängen (Keine feste Grenze, aber mit Augenmaß)

### Stil für Codebeispiele

#### TypeScript/JavaScript
- Verwende ES-Module (`import`/`export`)
- Halte dich an die Konventionen des strikten TypeScript-Modus
- Füge Typannotationen hinzu
- Richte dich nach ES2022

#### Python
- Halte dich an die Stilrichtlinien von PEP 8
- Verwende Typannotationen, wo sie sinnvoll sind
- Füge Docstrings für Funktionen und Klassen hinzu
- Verwende moderne Python-Funktionen (3.10 oder höher, die Mindestversion, die vom `mcp` SDK unterstützt wird)

#### Java
- Halte dich an die Spring-Boot-Konventionen
- Verwende Funktionen von Java 21
- Halte dich an die standardmäßige Maven-Projektstruktur
- Füge Javadoc-Kommentare hinzu

### Dateiorganisation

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

## Build und Bereitstellung

### Bereitstellung der Dokumentation

Das Repository verwendet GitHub Pages oder einen ähnlichen Dienst zum Hosten der Dokumentation (falls zutreffend). Änderungen am main-Branch lösen Folgendes aus:

1. Übersetzungsworkflow (`.github/workflows/co-op-translator.yml`)
2. Automatische Übersetzung aller englischen Markdown-Dateien
3. Lokalisierung von Bildern nach Bedarf

### Kein Build-Prozess erforderlich

Dieses Repository enthält hauptsächlich Markdown-Dokumentation. Für die Inhalte des Kernlehrplans sind weder Kompilierung noch ein Build-Schritt erforderlich.

### Bereitstellung von Beispielprojekten

Einzelne Beispielprojekte enthalten möglicherweise Bereitstellungsanweisungen:
- Siehe `03-GettingStarted/09-deployment/` für Anleitungen zur Bereitstellung von MCP-Servern
- Beispiele für die Bereitstellung mit Azure Container Apps in `11-MCPServerHandsOnLabs/`

## Richtlinien für Beiträge

### Ablauf für Pull Requests

1. **Forken und klonen**: Forke das Repository und klone deinen Fork lokal
2. **Branch erstellen**: Verwende aussagekräftige Branch-Namen (z. B. `fix/typo-module-3`, `add/python-example`)
3. **Änderungen vornehmen**: Bearbeite ausschließlich englische Markdown-Dateien (keine Übersetzungen)
4. **Lokal testen**: Prüfe, ob das Markdown korrekt dargestellt wird
5. **Pull Request einreichen**: Verwende klare Titel und Beschreibungen für Pull Requests
6. **CLA**: Unterzeichne bei entsprechender Aufforderung die Microsoft Contributor License Agreement

### Format für Pull-Request-Titel

Verwende klare, aussagekräftige Titel:
- `[Module XX] Brief description` für Änderungen an bestimmten Modulen
- `[Samples] Description` für Änderungen an Beispielcode
- `[Docs] Description` für allgemeine Aktualisierungen der Dokumentation

### Wozu du beitragen kannst

- Fehlerbehebungen in der Dokumentation oder in Codebeispielen
- Neue Codebeispiele in zusätzlichen Sprachen
- Klarstellungen und Verbesserungen bestehender Inhalte
- Neue Fallstudien oder praktische Beispiele
- Fehlermeldungen zu unklaren oder falschen Inhalten

### Was du NICHT tun solltest

- Bearbeite Dateien im Verzeichnis `translations/` nicht direkt
- Bearbeite nicht das Verzeichnis `translated_images/` Verzeichnis
- Füge ohne vorherige Diskussion keine großen Binärdateien hinzu
- Ändere ohne Abstimmung keine Dateien des Übersetzungsworkflows

## Weitere Hinweise

### Wartung des Repositorys

- **Änderungsprotokoll**: Alle wesentlichen Änderungen werden dokumentiert in `changelog.md`
- **Studienleitfaden**: Verwende `study_guide.md` für einen Überblick zur Navigation durch den Lehrplan
- **Issue-Vorlagen**: Verwende die GitHub-Issue-Vorlagen für Fehlermeldungen und Funktionswünsche
- **Verhaltenskodex**: Alle Mitwirkenden müssen den Microsoft Open Source Code of Conduct einhalten

### Lernpfad

Bearbeite die Module der Reihe nach (00-12) für optimales Lernen:
1. **00-02**: Grundlagen (Einführung, Kernkonzepte, Sicherheit)
2. **03**: Erste Schritte mit praktischer Umsetzung
3. **04-05**: Praktische Umsetzung und fortgeschrittene Themen
4. **06-10**: Community, bewährte Vorgehensweisen und Anwendungen in der Praxis
5. **11**: Umfassende Labs zur Datenbankintegration (13 aufeinanderfolgende Labs)
6. **12**: Tools für die MCP-Entwicklung

### Supportressourcen

- **Dokumentation**: https://modelcontextprotocol.io/
- **Spezifikation**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Community und Diskussion**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Verwandte Kurse**: Weitere Microsoft-Lernpfade findest du in der README.md

### Häufige Fehlerbehebung

**F: Die Übersetzungsprüfung schlägt für meinen Pull Request fehl**
A: Stelle sicher, dass du nur englische Markdown-Dateien in den Stammverzeichnissen der Module bearbeitet hast, nicht die übersetzten Versionen.

**F: Wie füge ich eine neue Sprache hinzu?**
A: Die Sprachunterstützung wird über den co-op-translator-Workflow verwaltet. Eröffne ein Issue, um das Hinzufügen neuer Sprachen zu besprechen.

**F: Die Codebeispiele funktionieren nicht**
A: Stelle sicher, dass du die Einrichtungsanweisungen in der README des jeweiligen Beispiels befolgt hast. Prüfe, ob die richtigen Versionen der Abhängigkeiten installiert sind.

**F: Bilder werden nicht angezeigt**
A: Prüfe, ob die Bildpfade relativ sind und Schrägstriche verwenden. Bilder sollten sich im Verzeichnis `images/` befinden oder `translated_images/` für lokalisierte Versionen verwendet werden.

### Überlegungen zur Leistung

- Der Übersetzungsworkflow kann mehrere Minuten dauern
- Große Bilder sollten vor dem Commit optimiert werden
- Halte einzelne Markdown-Dateien thematisch fokussiert und in angemessener Größe
- Verwende relative Links, damit Inhalte besser portierbar sind

### Projektverwaltung

Dieses Projekt folgt den Open-Source-Praktiken von Microsoft:
- MIT-Lizenz für Code und Dokumentation
- Microsoft Open Source Code of Conduct
- Für Beiträge ist eine CLA erforderlich
- Sicherheitsprobleme: Befolge die Richtlinien in SECURITY.md
- Support: Hilfe findest du in SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->