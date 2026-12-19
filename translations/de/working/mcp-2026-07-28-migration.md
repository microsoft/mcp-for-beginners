# MCP-Migrationsinventar 2026-07-28

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventardatum:** 2026-12-04.
**Baseline:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** Inventar mit Migrationsergebnissen für Ebene 1, Entfernung für Ebene 2 und Beispielergebnissen für Ebene 3;
kein repositoryweites Abschlusszertifikat.
Ergebnisse von Ebene 1 (Migration) sind dokumentiert in
[Ergebnisse von Ebene 1](#layer-1-outcomes-migration-pr). Tatsächliche Löschungen sind dokumentiert
im [Entfernungsprotokoll](#removal-ledger) und
[Ergebnisse von Ebene 2](#layer-2-outcomes-removal-pr). Neue ausführbare Beispiele und
verbleibende Lücken sind dokumentiert in [Ergebnisse von Ebene 3](#layer-3-outcomes-feature-pr).

## Umfang und Methode

Bevor eine Datei im Repository bearbeitet wurde, wurden alle 13.887 erfassten Pfade aufgelistet.
Textdateien, einschließlich aller erfassten Übersetzungen, wurden nach den angeforderten
Mustern für Version, Lebenszyklus, Roots, Sampling, Logging, Transport, Tasks und Fortschritt
durchsucht. Abhängigkeitsmanifeste wurden unabhängig von den Keyword-Treffern inventarisiert.
Das Inventar ergab 77 Manifeste, 160 englische Beispiel-README- oder Modul-/Markdown-Einträge, 156 englische Dateien, die alten oder neuen Protokollbegriffen entsprechen, sowie
2.896 passende übersetzte Dateien in 55 Sprachverzeichnissen.
Dies sind Dateizahlen, keine Anzahl fehlerhafter Beispiele.
Die Suchläufe umfassten

und Sitzungsstores, `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, Sticky Routing,
, Roots-Callbacks, `roots/list`, `list_roots`, `listRoots`Änderungsbenachrichtigungen,/, Ressourcenabonnements,
und Fortschritt vom Client zum Server. `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`Zu den Erweiterungsdateien gehörten außerdem Notebooks, Skripte, Manifeste und Sperrdateien. `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`Die meisten Beispiele wurden bereits in früheren Änderungen portiert. Ein passendes Wort ist kein
Beweis für veraltetes Wire-Verhalten. Negativtests bestätigen beispielsweise, dass ein entfernter Header fehlt; die Apps-Lektion enthält ein gewöhnliches Tool namens

; und Java
verwendet
als Schlüsselgenerator. Nichts davon ist ein Protokoll-Keep-Alive. `ping`Maßgebliche Quellen und Abweichungen von der Anforderung
Vor der Klassifizierung der Beispiele lesen: `initialize` Abschließendes Änderungsprotokoll

## Register veralteter Funktionen

Blog zum Release Candidate

- [Einstellungen des Python-SDKs](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Bestehende Migrationslektion](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Abschließende Versionsregeln](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Abschließende MRTR-Regeln](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Tasks-Erweiterung](../01-CoreConcepts/mcp-2026-07-28.md)
- [Angeforderte Funktionsgruppe](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Bestätigter Status und Auswirkungen auf die Implementierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Handshake, Protokollsitzungs-Header, Protokoll-Keep-Alive](https://modelcontextprotocol.io/extensions/tasks)

| Aus dem modernen Kern entfernt; Negativtests und bewusst beibehaltene Kompatibilitätsdokumentation erhalten, nicht die aktive empfohlene Verwendung. | Roots-, Sampling- und Logging-Funktionen |
| --- | --- |
| Veraltet, nicht entfernt; eine Entfernung ist frühestens mit einer Revision am oder nach dem 2027-07-28 zulässig. Nicht in neuen Beispielen einführen. | Sampling-Ersatz |
| Das maßgebliche Register empfiehlt direkte Provider-APIs. MRTR ändert die Zustellung des weiterhin veralteten Sampling-Payloads; dadurch wird Sampling nicht zu einer aktiven, nicht veralteten Funktion. Bestehende Beispiele mit direktem Provider bevorzugen. | Elicitation |
| MRTR verwenden. Die endgültigen | Werte enthalten |
| und | ; das veraltete `inputRequests` Format `method` aus dem RC-Blog nicht übernehmen. `params`Roots-Ersatz `type`/`schema` Explizite Tool-Argumente, Ressourcen-URIs oder Serverkonfiguration verwenden. Eine eingebettete Roots-Anfrage dient der Kompatibilität und ist nicht das bevorzugte neue Design. |
| Anfrage-Metadaten | Protokollversion und Client-Funktionen sind erforderlich; die Client-Identität ist SHOULD, nicht MUST. In diesen Beispielen die Identität mitsenden. Sie dient nicht der Authentifizierung. |
| Erkennung und HTTP-Routing | Erkennung implementieren; Methode und Protokollversion in den HTTP-Headern spiegeln. |
| gilt für benannte Operationen, nicht unterschiedslos für jeden RPC. | Ergebnisse und Cache-Hinweise `Mcp-Name` Gewöhnliche Ergebnisse des Kernprotokolls verwenden |
| ; MRTR verwendet | . Für zwischenspeicherbare, abgeschlossene Erkennungs- `complete`listen `input_required`und Leseergebnisse ist/erforderlich/und `ttlMs` ; nicht jedes Ergebnis ist zwischenspeicherbar. `cacheScope`Tasks |
| Die Erweiterung führt | ein. Das beibehalten, statt jede Antwort auf `resultType: "task"`zu erzwingen. get `complete`update/cancel; entfernte Ergebnisoperationen von list/sind kein Ersatz./Benachrichtigungen und Streaming |
| Für Änderungen POST-Antwort-Abonnements mit vorheriger Aktivierung verwenden. Fortschritt erfolgt vom Server zum Client und ist an die Anfrage gebunden. Kein eigenständiges GET und keine Wiederaufnahme der Ereigniswiedergabe | ./Protokollierung |
| Sprachspezifisches Logging auf stderr und OpenTelemetry bevorzugen. Protokoll-Logging je Anfrage bleibt ein veraltetes Kompatibilitätsverhalten und ist kein neues Beispiel für Observability. | Autorisierung und Schemas |
| Einen vorhandenen Aussteller vor dem Einlösen des Codes validieren; Anmeldedaten an den Aussteller binden; CIMD | anstelle von DCR bevorzugen. Tatsächliche Unterstützung für JSON Schema 2020-12 verwenden, einschließlich lokaler Referenzen und begrenzter Validierung./Audit mit buchstäblich null Treffern |
| Unvereinbar mit beibehaltenen Übersetzungen, dem erforderlichen historischen Migrationsbericht, | Hinweisen, Negativtests und gültigen eingebetteten Kompatibilitäts-Payloads. Roh-Treffer melden und jede Ausnahme klassifizieren; nützliche Tests nicht löschen und die Historie nicht umschreiben, um künstlich null Treffer zu erzeugen./Die Aussage im Register veralteter Funktionen, dass keine Funktionen entfernt wurden, |

laut *der Lebenszyklusrichtlinie
hebt die inkompatiblen Änderungen durch die Entfernung im Änderungsprotokoll nicht auf.* Maßgeblich ist die endgültige Spezifikation, nicht der historische Blog zum Release Candidate.
SDK-Unterstützung

## Die Versionshinweise wurden geprüft, statt die Protokollunterstützung aus einer Hauptversion

abzuleiten. Die Mindestversion für Unterstützung und das getestete, im Repository
festgelegte Ziel sind voneinander unabhängig./Die aktuellen, von
AGENTS.md [vorgeschriebenen Ziele beibehalten, statt bereits migrierte Beispiele auf eine erste unterstützende Version](../AGENTS.md)zurückzustufen.
Ein Beispiel ist nicht LEGACY, nur weil ein lokaler Compiler oder Paketspiegel fehlt.
SDK

| Erste durch Versionshinweise belegte stabile Unterstützung | Bestehendes Repository-Ziel | Einschränkungen | Python |
| --- | --- | --- | --- |
| TypeScript | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | JavaScript-Modular-SDK `MCPServer` Core 2.0.0 `Client`und passende modulare Pakete |
| 2.4.0; Node-Adapter 2.1.2/Das alte monolithische | [Legacy-Adapter ist nicht das Ziel. Die Adapter-Versionen der Pakete unterscheiden sich.](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) C | 2.4.0, net10.0 | Erkennung und/Aushandlung pro Anfrage prüfen, nicht nur Paketverweise. |
| Java# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | Verwenden | . In den Versionshinweisen steht ausdrücklich, dass moderne Client-Erweiterungen noch nicht unterstützt werden./Spring AI |
| 2.1.0 als unterstützende Version bestätigt | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Explizites `io.modelcontextprotocol.modern`ist in den Serverkonfigurationen vorhanden. Die erste unterstützende Version wurde nicht unabhängig ermittelt. |
| Rust | [rmcp 3.0.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | allein wählt weiterhin den veralteten Lebenszyklus; expliziten Erkennungslebenszyklus verwenden. `MODERN` Inspector |
| 2.17.0, aktuelle stabile Version | [Die Version enthält Sicherheitskorrekturen. Nicht durch eine ältere Standardversion eines Spiegelservers ersetzen.](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` Beispielinventar und Entscheidungen |
| Pfade mit geschweiften Klammern führen Schwesterverzeichnisse auf, keine zusätzlichen ungeprüften Projekte. | [bedeutet, dass bei der statischen Inventarisierung keine aktive unzulässige Verwendung festgestellt wurde; die Ausführung](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | bleibt |

## UNVERIFIED

bis sie unten dokumentiert ist. Eine unterstützende SDK-Version belegt nicht, dass jede optionale Erweiterung implementiert ist. Gemeinsame Testmanifeste übernehmen das SDK des zugehörigen Beispiels; Beispiele, die ausschließlich ein Cloud-SDK verwenden, sind keine MCP-Server-SDKs.
`ok` Datei
Ordner **Lektion** Sprache
SDK
verwendete Funktionen

| Status/entfernt | veraltet | OK/Unterstützt das SDK 2026-07-28? | Ja | Nein + Version (Entscheidung/MIGRATE/REMOVE) | LEGACY (KEEP/Sicherheit) | TypeScript-Modular-SDK (Modernes HTTP, CIMD, Ausstellerprüfungen, explizite DCR-Kompatibilität / OK / Ja, 2.4.0 / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Erster Server | C | , Spring AI, Python, Rust, TypeScript | Erkennung, Tools, stdio | HTTP, Metadaten | OK |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Ja, 2.4.0 | 2.1.0 mit Java 2.2.0#KEEP | Client/C | , Java, Python, Rust, TypeScript | Moderne Erkennung und Rechneraufrufe / OK / 2.3.0 / 3.12.1 / 2.4.0 | Ja, 2.4.0 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | KEEP | Client-Auflistungen#C | , Java, Python, TypeScript | Moderne Client-Beispiele, durch Test-Suites abgedeckt | OK / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | Ja, durch die zugehörige Test-Suite festgelegt |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | KEEP | Verwaiste Client-Auflistung#Rust | Veraltet | und nicht vorhandener Pfad zum Rechner-Schwesterprojekt | entfernt | Ja, rmcp 3.12.1 unterstützt den Ersatz |
| `03-GettingStarted/02-client/client_example_rust.rs` | REMOVE: in Ebene 2 erledigt; Duplikat der ausführbaren Rust-Lösung | Modell-Client | C `serve()` , Java, Python, Rust, TypeScript | Direkte Provider-Integration und Tool-Aufruf | OK | Ja, die zugehörigen Manifeste verwenden aktuelle Ziele |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | KEEP | VS Code#Host-Konfiguration | Lokalen Rechner starten | OK | Ja, Verweise auf moderne Server; Host-Unterstützung separat | KEEP |
| `03-GettingStarted/04-vscode/solution` | Stdio | C | , Python | Moderner lokaler Transport | OK | Ja, 2.4.0 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | KEEP | Stdio#TypeScript | Aktueller modularer Server, aber veraltete Paketbeschreibung | OK | Ja, 2.4.0 / 2.3.0 | MIGRATE: Spezifikationsbezeichnung korrigieren und ausführbare Datei überprüfen. |
| `03-GettingStarted/05-stdio-server/solution/typescript` | In Ebene 1 erledigt | Die Beschreibung nennt jetzt 2026-07-28; Build, unverändertes stdio-Wire-Protokoll und Inspector 2.17.0 überprüft | siehe Ergebnisse | Streamable HTTP | C | , Python **Anfragegebundener Fortschritt und zustandslose Aufrufe:** `package.json` OK (Ja, 2.4.0) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | KEEP | Streamable HTTP#Java | Spring AI | Moderner Client, MODERN-Server, Fortschritt | OK / 2.3.0 | Ja, 2.2.0 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Spring AI 2.1.0 | KEEP/Streamable HTTP | Rust | Explizite Erkennung, zustandsloses HTTP | OK / Ja, 3.12.1 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Toolkit-Aufgabe | Python-Auflistung | Rechner-Tool zum Ziehen der Quadratwurzel | OK | Ja, referenzierte Python-Lösung 2.3.0 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Erweiterter Server | Python | TypeScript | Schemas und Handler für Low-Level-Tools | OK | Ja, 2.3.0 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | KEEP | Lokale Bearer-Authentifizierung/Python | TypeScript | Geschützter moderner Endpunkt | OK / 2.4.0 | Ja, 2.3.0 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | KEEP | JWT-Lab/JWT-Bibliotheken, kein MCP-SDK | Übungen zur Token-Verifizierung | OK | Ja, über die begleitenden modernen Auth-Beispiele; keine eigenständige MCP-Abhängigkeit / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Authentifizierung mit Berechtigungsumfang | Python | TypeScript | JWT-Zugriffstoken und moderne Tools | OK | Ja, 2.3.0 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | KEEP | Vom Client bereitgestellte Modellanfragen/Python | MRTR-Einbettung des veralteten Sampling, Provider-Callback, Vergleich mit direktem LLM-Aufruf | veraltet | Ja, 2.3.0; keine Ausnahme wegen eines nicht unterstützten SDK / 2.4.0 | REMOVE: in Ebene 2 erledigt; Ersatz durch direkten Provider und Elicitation verlinkt. |
| `03-GettingStarted/14-sampling/code/python` | Client-eigene Modellanfragen | Python | MRTR-Einbettung des veralteten Sampling, Provider-Callback, Vergleich mit direktem LLM-Aufruf | veraltet | Ja, 2.3.0; keine Ausnahme wegen eines nicht unterstützten SDK | REMOVE: in Ebene 2 erledigt; Ersatz durch direkten Provider und Elicitation verlinkt |
| `03-GettingStarted/14-sampling/solution/python` | Zuweisung der Produktbeschreibung | Python | Dieselbe veraltete Sampling-Nutzlast über MRTR | veraltet | Y, 2.3.0 | ENTFERNEN: in Ebene 2 erledigt; nützliche Lerninhalte bleiben in der Ersatznotiz erhalten |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI-Ressourcen, Sandbox-Host, Tool-Aufrufe der App | in Ordnung | Y, Core 2.4.0; ext-apps 2.0.4 | BEIBEHALTEN; den Tool-Namen der Anwendung vom entfernten Core-RPC unterscheiden |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps-Launcher | npm-Wrapper | Unterprojekt starten | in Ordnung | Y über das Manifest des Unterprojekts | BEIBEHALTEN |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/Provider-SDK | Toolbox-Erkennung bei externem Dienst | in Ordnung | Y, MCP 2.3.0; Live-Dienst nicht verifiziert | BEIBEHALTEN |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Rechner | Alle sechs Hauptsprachen | Tools, Erkennung, moderne Transports | in Ordnung | Y, Pins für aktuelles Ziel | BEIBEHALTEN |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Gemeinsame Prüfungen | C#, Node, Python | Positives modernes Verhalten und negative Assertions für entfernte Methoden | in Ordnung | Y, Pins des zuständigen Beispiels | NUR Tests MIGRIEREN, die an die geänderten/entfernten Beispiele gekoppelt sind; negative Assertions beibehalten |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktische Bereitstellung | C#/Aspire | Modernes HTTP und Dienststandards | in Ordnung | Y, MCP 2.4.0; Infrastrukturprojekte haben keine MCP-Abhängigkeit | BEIBEHALTEN |
| `04-PracticalImplementation/samples/java/containerapp` | Inhaltssicherheit | Java/LangChain4j | Moderne Tool-Aufrufe und externer Sicherheitsanbieter | in Ordnung | Y, moderner Client konfiguriert; Anbieter erfordert Zugangsdaten | BEIBEHALTEN |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktische Server | JavaScript, TypeScript, Python | Moderne Tools/Ressourcen/Prompts | in Ordnung | Y, 2.4.0 / 2.3.0 | BEIBEHALTEN |
| `04-PracticalImplementation/pagination` | Seitennummerierung | Python | Begrenzte Auflistung und Cursor | in Ordnung | Y, gemeinsame Python-Testsuite 2.3.0 | BEIBEHALTEN |
| `05-AdvancedTopics/samples` und requirements im Stammverzeichnis | Gemeinsame erweiterte Testsuite | Python | Explizite Handles, MRTR-Elicitation, Fortschritt, direkter Provider, Warteschlangen-Transport | in Ordnung | Y, 2.3.0 | BEIBEHALTEN; Sprachabdeckung separat erweitern |
| `05-AdvancedTopics/mcp-root-contexts` | Expliziter Kontext | Gemeinsame Python-Testsuite | Explizite Argumente/Ressourcen und autorisierte Handles, nicht die Roots-Fähigkeit | in Ordnung | Y, 2.3.0 | BEIBEHALTEN: bereits ein nützlicher Ersatz |
| `05-AdvancedTopics/mcp-sampling` | Direkte Provider-Generierung | Gemeinsame Python-Testsuite | Provider Responses API, nicht Protocol Sampling | in Ordnung | Y, 2.3.0 | BEIBEHALTEN: vom Registry empfohlener Ersatz |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNER geschützter Server | in Ordnung | Y, 2.2.0 / 2.1.0 | BEIBEHALTEN |
| `05-AdvancedTopics/web-search-mcp` | Websuche | Gemeinsame Python-Testsuite | Such-Tools und direkte Provider-Aufrufe | in Ordnung | Y, 2.3.0 | BEIBEHALTEN |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agentenintegration | Python/Notebook | Lokale MCP-Bridge und Cloud-Grenze | in Ordnung | Y, gemeinsamer Pin 2.3.0; Live-Dienst nicht verifiziert | BEIBEHALTEN |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Gehosteter Agent | Provider/Agenten-SDKs | Genehmigung externer Toolboxes und Tool-Suche | in Ordnung | Kein direktes MCP-Server-SDK; externes Protokoll nicht verifiziert | BEIBEHALTEN; Hinweise zu Dienstversionen ausdrücklich beibehalten |
| `06-CommunityContributions/samples/python` | CSV-Beitrag | Python | Moderne Tools und begrenzte CSV-Eingabe | in Ordnung | Y, 2.3.0 | BEIBEHALTEN |
| `07-LessonsfromEarlyAdoption/samples/python` | Szenarien für frühe Nutzung | Python | Moderne Tools und Tests mit isolierten Providern | in Ordnung | Y, 2.3.0 | BEIBEHALTEN |
| `08-BestPractices/samples/python` | Bewährte Vorgehensweisen | Python | Tool-Validierung, begrenztes Verhalten, moderne Metadaten | in Ordnung | Y, 2.3.0 | BEIBEHALTEN |
| `08-BestPractices/reliability-sidecars/python` | Zuverlässigkeits-Sidecar | Python, keine MCP-Abhängigkeit | Anwendungsseitige Wiederholungen und Idempotenz | in Ordnung | Kein Wire-SDK; zusammen mit modernen Servern nutzbar | BEIBEHALTEN |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentationsabruf | Python | Moderne Dokumentations-Tools und Lernpläne | in Ordnung | Y, 2.3.0 | BEIBEHALTEN |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor-Dokumentation | Host-Konfiguration | Externer Server in VS Code | in Ordnung | Externer Host/Serververhalten nicht verifiziert | BEIBEHALTEN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` und pyproject im Stammverzeichnis | Workflow-Labs | Python | Browser/Wetter/GitHub-Tools, Erkennung, explizite Genehmigungen | in Ordnung | Y, 2.3.0 | BEIBEHALTEN |
| `11-MCPServerHandsOnLabs/solution` und requirements-test | Datenbank/RAG-Labs | Python | Moderne Tools, MRTR, veralteter Protokollierungsaufruf | veraltet | Y, 2.3.0 | Protokollausgabe nach stderr MIGRIEREN und abhängige Prüfungen aktualisieren/Dokumentation. **In Ebene 1 erledigt:** `sales_summary` Protokolle nach stderr über `logging`; Wire-Test, fünf Lab-READMEs und `VALIDATION.md` aktualisiert (Ergebnisse siehe) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Englischer Unterrichtstext | Lehrplan | Dokumentation und Inline-Codebeispiele | Aktuelle Erläuterungen sowie historische/Verweise auf Veraltung | in Ordnung | Für Codebeispiele die Tabelle des zuständigen SDK anwenden | Verbleibende Empfehlungen MIGRIEREN/nur die Navigation; zutreffende Warnhinweise beibehalten |
| `01-CoreConcepts/mcp-2026-07-28.md` | Was sich geändert hat | Historischer Vergleich | Absichtlich vorher/nachher-Wire-Beispiele | in Ordnung | Kein ausführbares Legacy-Beispiel | BEIBEHALTEN; niemals löschen |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historische Belege | Dokumentation | Frühere Überarbeitungen und dokumentierte Einschränkungen | in Ordnung | Keine ausführbaren Beispiele | Historie BEIBEHALTEN; aktuelle Ergebnisse ergänzen |
| `translations/**`, `translated_images/**` | Generierter Lehrplan | Generierte Kopien | Ältere Protokollverweise, einschließlich bereits entfernter englischer Lektionen | veraltet/entfernte Verweise | Aus übersetztem Text nicht auf SDK-Unterstützung schließen | Unverändert BEIBEHALTEN; aus den betroffenen englischen Quellen neu generieren |

In diesem ersten Inventar gibt es keine bestätigten LEGACY-Beispiele mit nicht unterstützten SDKs.
Für ein SDK, das moderne Funktionen unterstützt, kein falsches Legacy-Banner hinzufügen, nur weil die Ausführung
auf diesem Rechner fehlschlägt. Fehlende Funktionsunterstützung gehört in die Lückentabelle.

## Löschverzeichnis

Ebene 2 löscht die folgenden Dateien aus der Basis von Ebene 1. Die unten aufgeführten Pfade sind
historische Aufzeichnungen und keine Links zu Dateien, die nicht mehr existieren. Die geschützte Lektion „Was sich geändert hat“
und die generierten Übersetzungen bleiben unverändert.

| Tatsächliche Löschung oder beibehaltener Bereich | Grund | Ersatz |
| --- | --- | --- |
| LÖSCHEN `03-GettingStarted/02-client/client_example_rust.rs` | Veralteter Lebenszyklus; dupliziert den ausführbaren modernen Rust-Client und hat kein eigenes Manifest/für Testeinträge; verweist auf einen nicht vorhandenen benachbarten Server | [Moderne Rust-Lösung](../03-GettingStarted/02-client/solution/rust/README.md); die Client-Lektion behält diesen Link bei und ergänzt eine Ersatznotiz |
| LÖSCHEN `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Der MRTR-Transport ist modern, Sampling bleibt jedoch veraltet; der Vergleich mit direkter Provider-Anbindung dupliziert bereits vorhandene Inhalte zur Generierung | [Modell-Clients mit direkter Provider-Anbindung](../03-GettingStarted/03-llm-client/README.md), [direkte Generierung](../05-AdvancedTopics/mcp-sampling/README.md), und [MRTR-Elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| LÖSCHEN `03-GettingStarted/14-sampling/solution/README.md` und `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Die Produktzuweisung wiederholt dieselbe veraltete Funktion und hängt von der gelöschten Provider-Hilfsfunktion ab | [Ersatznotiz zur Lektion](../03-GettingStarted/14-sampling/README.md); keine doppelte Zuweisung oder defekter Link zu einem künftigen Beispiel |
| Tutorial-Abschnitte und Codebeispiele entfernen aus `03-GettingStarted/14-sampling/README.md` | Der alte Text stellte MRTR fälschlicherweise so dar, als mache es Sampling zu einer aktuellen Funktion | Kurze Ersatznotiz unter dem bestehenden Pfad, mit Verweisen auf direkte Provider-Anbindung,/aktuelle Elicitation und normative Veraltung/Änderungsprotokoll-Links |
| LÖSCHEN `03-GettingStarted/tests/python/test_sampling.py`; nur Schutzprüfungen ersetzen, die nicht von Fähigkeiten abhängen | Beispielspezifischer Katalog/Für Provider-Prüfungen gibt es kein zuständiges Beispiel mehr; das Löschen des unabhängigen Schutzes für Fortsetzungen würde die Abdeckung verschlechtern | [Nur für Tests verwendete Elicitation-Fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-Regressionen](../../../03-GettingStarted/tests/python/test_mrtr.py), und vorhandene [Tests für direkte Provider-Anbindung](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` bewahren die Bindung an das authentifizierte Subjekt |
| Eigenständige Roots-/und Sampling-Lektionsordner in Modul 05 | Keine Löschkandidaten: Die Inhalte vermitteln bereits expliziten Kontext/direkte APIs | Aktuelle Ersatzlösungen beibehalten und Hinweise auf Veraltung präzisieren |
| Apps-Anwendungstool mit dem Namen `ping` | Kein entfernter Core-RPC; gewöhnliche `tools/call` Namen werden von der Anwendung festgelegt | Apps-Funktionalität beibehalten; nur zur Vermeidung von Verwechslungen präzisieren oder umbenennen, falls nötig |

Insgesamt 15 Dateien entfernt: die Rust-Auflistung, 13 Code- und/Dokumentationsdateien aus Lektion 14
sowie die Sampling-Testdatei. Der Pfad der Lektion bleibt als kurze Notiz erhalten.
SDK-Versionen wurden nicht geändert; das Entfernen zweier veralteter Manifeste ist keine Versionsanhebung.

Korrekturen eingehender Navigation für das Stammverzeichnis `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, die Client- und erweiterten Serverlektionen, Apps-
Navigation, Dokumentation gemeinsamer Python-Tests und den aktuellen `changelog.md`
Eintrag. Verweise auf den historischen Änderungsprotokoll-/Prüfpfad bleiben als Historie erhalten und sind keine aktiven
Links oder Anweisungen. `.github/samples.json` registriert keine der beiden
gelöschten Beispieldateien mehr; Prüfungen der Dokumentations-Codebeispiele erwarten keine Python-Codeblöcke mehr
in der Ersatznotiz, und CI-Regressionstests für die Auswahl weisen veraltete Stammverzeichnisse zurück.

Integrität von Fortsetzungen, Ablauf, Anforderungs-/Bindung an den Aufrufer und identische Wiederholung
werden weiterhin durch echte SDK-Elicitation abgedeckt. Die nur für Tests verwendete Fixture ist kein
neues Lückenbeispiel, kein Genehmigungssystem für die Produktion und kein Ersatz für Ebene 3.

## Lehrplanübersicht

Sprachen beziehen sich auf ausführbaren Quellcode oder gezeigte Codebeispiele, nicht auf Übersetzungen.
Modul 03 unterstützt üblicherweise Python, TypeScript, C#, Java und Rust; sein JavaScript-
Rechner ist ebenfalls ein vollwertiges Beispiel. Modul 05 besteht überwiegend aus Python sowie Java-
OAuth und Python-/C-# gehosteten Agenten. Die unten aufgeführten fehlenden Sprachen sind keine SDK-Fehler.

| Modul/Lektion | Konzepte | Sprachen oder Format |
| --- | --- | --- |
| 00 Einführung; Glossar | Hosts, Clients, Server, Terminologie | Konzeptionell |
| 01 Grundkonzepte; Was sich geändert hat | Tools/Ressourcen/Prompts, Metadaten, Erkennung, historischer Vergleich | Python, JavaScript, C#, Java-Codebeispiele; Migrationsdiagramme |
| 02 Sicherheit; Sicherheitskontrollen; Best Practices und Kurzübersichtsseiten | Autorisierungsgrenzen, Prompt-Injection, Vertrauen, Scopes | Konzepte, TypeScript-CIMD-Beispiel |
| 02 Azure Content Safety und Implementierungsleitfaden | Sicherheitsgrenze des Providers | Mit praktischen Beispielen verknüpfte Konzepte |
| 03.01 Erster Server | Tools und Transports | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Erkennung, Auflistung von Tools/Aufruf | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-Client | Direkte Provider-Integration durch den Client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Host-Konfiguration | JSON und Links zu ausführbaren Servern |
| 03.05 Stdio | Lokaler Prozess-Transport, stderr-Disziplin | Python, TypeScript, C# |
| 03.06 HTTP-Streaming | Zustandsloses HTTP, anforderungsbezogener Fortschritt | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/Modellexperimente | Python-Aufgabe und Host-Anleitungen |
| 03.08 Testen | Wire-Assertions und Provider-Mocks | Gemeinsame Suiten für Python, Node, C#, Java, Rust |
| 03.09 Bereitstellung | Zustandslose Bereitstellung und Autorisierung | Konzeptionell |
| 03.10 Erweitert | Low-Level-Tools und Validierung | Python, TypeScript |
| 03.11 Einfache Authentifizierung | Bearer-/JWT-Zugriffstoken, Scopes | Python, TypeScript |
| 03.12 Hosts | Host-spezifische Konfiguration | JSON und Anleitungen |
| 03.13 Inspector | Tool-Erkennung, Ausführung, Debugging | Inspector-Befehle |
| 03.14 Ersatznotiz zu Sampling | Verweise auf direkte Provider-Anbindung und Elicitation; veraltetes Tutorial in Ebene 2 entfernt | Nur Referenz; keine ausführbare Sampling-Demo |
| 03.15 Apps | UI-Ressource, Tools, Sandbox-Host | Nur TypeScript |
| 03.16 Foundry Toolbox | Externe Toolbox-Tools | Python; Cloud erforderlich |
| 03.17 Zustandsloser Kern | Erkennung, Metadaten, explizite Handles, Round-Robin-Listener, private Cache-Hinweise | Python, TypeScript, C# |
| 03.18 Eingabe über mehrere Rundreisen | Elicitation, Benutzerentscheidungen, geschützter Zustand, Wiederholungs-IDs, Wiederholungslimits | Python, TypeScript, C# |
| 03 Rechner | Tool-Implementierungen, Fehler, moderne Wire-Prüfungen | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktische Implementierung; Seitennummerierung | Tools/Ressourcen/Prompts, Inhaltssicherheit, Bereitstellung, Seitennummerierung | Python, TypeScript, JavaScript, C#, Java; Seitennummerierung in Python |
| 05.01 Integration | Provider-Grenzen | Gemeinsames Python |
| 05.02 Multimodal | Typisierter Bild-/Audio-/Textinhalt | Gemeinsames Python |
| 05.03 OAuth | Modernes MCP mit OAuth-Schutz | Java/Spring AI |
| 05.04 Expliziter Kontext | Zulässige Argumente, Ressourcen-URIs, ablaufende Handles | Gemeinsames Python |
| 05.05 Routing | Anwendungsrouting; Hinweise zu Headern | Gemeinsames Python; kein ausführbares Header-Gateway |
| 05.06 Direkte Generierung | Direkte Provider-API, Budgets, Fehlerbehandlung | Gemeinsames Python |
| 05.07 Skalierung | Replikate und Anwendungszustand | Konzeptionell; kein ausführbares Round-Robin-Beispiel |
| 05.08 Sicherheit | Autorisierung pro Vorgang | Python-Links und Anleitungen |
| 05.09 Websuche | Anbietergebundene Tools | Python |
| 05.10 Echtzeit-Streaming | Begrenzter Fortschritt/Abbruch | Gemeinsames Python; kein ausführbares Abonnementbeispiel |
| 05.11 Echtzeitsuche | Kontextbezogene Abfragen | Gemeinsames Python |
| 05.12 Entra | Identität und Autorisierung | Anleitung; Cloud-Grenze |
| 05.13 Foundry-Agent-Integration | MCP-Bridge und Anbieterkapselung | Python/Notebook |
| 05.14 Kontextgestaltung | Kontextbudgets und Abruf | Gemeinsames Python |
| 05.15 Benutzerdefinierter Transport | In-Process-Warteschlange mit tatsächlichen MCP-Nachrichten | Python |
| 05.16 Protokollfunktionen | Erkennung, MRTR-Abfrage, Fortschritt, Cache-Hinweise | Gemeinsames Python |
| 05.17 Gegensätzliche Agenten | Gemeinsam genutzte Tools, gegensätzliche Denkrollen | Gemeinsames Python |
| 05.18 Gehosteter Agent | Toolbox-Erkennung, Genehmigungen, Tool-Suche | Python, C#; Cloud erforderlich |
| 06 Community | Beitragsgestaltung und begrenzte CSV-Tools | Python |
| 07 Frühe Einführung; Microsoft-Server | Szenarioabwägungen und Host-/Servicegrenzen | Python-Szenarien und konzeptionelle Anleitung |
| 08 Best Practices; Zuverlässigkeits-Sidecars | Validierung, Wiederholungsversuche, Idempotenz, Abbruch | Python |
| 09 Fallstudienindex | Produktionsmuster und Vorbehalte | Konzeptionell |
| 09 Azure DevOps/YouTube | Externe Automatisierung und Schreibfreigabe | Konzeptionell/extern |
| 09 API Management | API-zu-Tool-Gateway | Extern/Cloud-Anleitung |
| 09 Docs MCP, Szenarien 1–3 | Abruf, Lernpläne, Editor-Integration | Python und Host-Konfiguration |
| 09 Publora | Remote-Veröffentlichung und Autorisierung | Anleitung zu externen Diensten |
| 09 Reiseagenten | Agenten-Orchestrierung | Anleitung zu externen Beispielen |
| 10 Labor 1 | Modelle und Hosts | Toolkit-Konfiguration |
| 10 Labor 2 | Browser-Tools und Modellclient | Python |
| 10 Labor 3 | Wetterserver und Inspector | Python |
| 10 Labor 4 | Autorisiertes GitHub/VS Code-Automatisierung | Python |
| 11.00 Einführung | Datenbankintegration | Gemeinsame Python-Einzelhandelslösung |
| 11.01 Architektur | Repository/Anbietergrenzen | Gemeinsame Python-Einzelhandelslösung |
| 11.02 Sicherheit | Store-Autorisierung und Mandantenfähigkeit | Gemeinsame Python-Einzelhandelslösung |
| 11.03 Einrichtung | Abhängigkeiten und lokale Dienste | Python, SQL, Container |
| 11.04 Datenbank | Schema, Zeilensicherheit, Vektoren | SQL |
| 11.05 MCP-Server | Moderner Lebenszyklus und MRTR | Python |
| 11.06 Tools | Begrenzte Einzelhandelsabfragen | Python |
| 11.07 Semantische Suche | Embedding-Grenze und Abruf | Python, PostgreSQL/pgvector |
| 11.08 Tests | Protokoll- und Datenbankintegration | Python |
| 11.09 VS Code | Lokale Host-Konfiguration | JSON |
| 11.10 Bereitstellung | Geschützte Remote-Grenze | Anleitung; lokales Beispiel verwendet stdio |
| 11.11 Überwachung | Anwendungsprotokolle und Metriken | Python; Protokollierung erfordert Migration |
| 11.12 Best Practices | Autorisierung, Fehlerbehandlung, Betrieb | Gemeinsame Python-Lösung |
| 12 Tooling; 12.01 Copilot-App | Host-Einrichtung und Tool-Genehmigung | Konfiguration und Anleitung |

## Lückenanalyse

P1 umfasst den zentralen Server,/korrekte Client-Funktionalität und den Ersatz entfernter Lehrinhalte.
P2 umfasst optionale Erweiterungen, operative Tiefe und zusätzliche Sprachparität.
P3 umfasst ergänzende Didaktik. Vorgeschlagene Pfade sind erst dann Links, wenn sie existieren.
Eine Suche im gesamten Repository fand kein explizites, ausführbares `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, oder JSON-Schema- `2020-12` Beispiel.
Implizite SDK-Unterstützung ist nicht dasselbe wie eine Lektion, die diese Funktion praktisch behandelt.

| Konzept | derzeit abgedeckt? (wo) | Lücke | vorgeschlagenes Beispiel | Zielmodul | Sprachen | Priorität (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Zustandslose Anfragen und explizite Handles | [03.17](../03-GettingStarted/17-stateless-core/README.md), in Ebene 3 hinzugefügt | Für drei Sprachen abgeschlossen; verteilte Persistenz bleibt außerhalb des Umfangs | Gemeinsamer Anwendungsspeicher, explizites Warenkorb-Handle, zwei Listener, keine Affinität | 03 | Python, TypeScript, C# | P1 |
| Erkennung und Versionsauswahl | [03.17](../03-GettingStarted/17-stateless-core/README.md), in Ebene 3 hinzugefügt | Für drei Sprachen abgeschlossen; exakte Python-Pins in CI verifiziert | Echte STDIO-Erkennung, Fehler bei nicht unterstützten Eröffnungsversionen, HTTP-Wiederherstellung, nur moderne SDK-Clients | 03 | Python, TypeScript, C# | P1 |
| MRTR-Abfrage | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), in Ebene 3 hinzugefügt | Für drei Sprachen abgeschlossen; exakte Python-Pins in CI verifiziert | Nicht sensible Benutzereingabe, akzeptieren/ablehnen/abbrechen, geschützter Zustand, exakte Rückgabe und neue IDs | 03 | Python, TypeScript, C# | P1 |
| Ersatz für Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), in Ebene 3 hinzugefügt | Für drei Sprachen abgeschlossen | Zulässige Dokumentenschlüssel als gewöhnliche Argumente; keine beliebigen Pfade oder Roots-Funktion | 03 | Python, TypeScript, C# | P1 |
| Ersatz für Sampling | Direkte Anbieterclients in 03.03; Generierung in 05.06; [Hinweis zum Ersatz](../03-GettingStarted/14-sampling/README.md) | Durch Wiederverwendung und neue sprachübergreifende Benutzereingabe-/Kontextlinks abgedeckt | Kein doppeltes Sampling-Payload-Beispiel; MRTR hebt Sampling nicht aus der Veraltung heraus | 03 und 05 | Vorhandene Python-, TypeScript- und C-#Java-, Rust-Clients | P1 |
| Änderungsabonnements | Prosa in Protokoll-/Streaming-Lektionen | Kein ausführbarer optionaler Stream, keine Bestätigung, keine Kennzeichnung von Benachrichtigungen, keine Bereinigung bei Verbindungsabbruch | `mcp-subscriptions` | 05 | Python, TypeScript, C# nach Quellenprüfung | P2 |
| Tasks-Erweiterung | Prosa in Kernkonzepten und Migrationslektion | Kein ausführbarer dauerhafter Task-/Abruf-/Aktualisierungs-/Abbruchlebenszyklus | `mcp-tasks` mit expliziter Aushandlung der Erweiterung und Fehlern bei terminalem Zustand | 05 | Python, TypeScript, C# nach Quellenprüfung; Lücke bei der Java-2.2-Erweiterung des modernen Clients bestätigt | P2 |
| MCP-Apps | Ausführbarer TypeScript-Server/Host in 03.15 | Python-/C-# Parität und Host-Matrix | Vorhandene Lektion erweitern, keine weitere TypeScript-Kopie | 03.15 | Python, C# nur wenn Erweiterungs-SDK-APIs verifiziert sind | P2 |
| Cache-Geltungsbereich und Routing-Header | [03.17](../03-GettingStarted/17-stateless-core/README.md) Gateway- und Wire-Prüfungen | Header-Konsistenz/Private Hinweise mit TTL null abgedeckt; Isolierung bei Cache-Treffern weiterhin aufgeschoben | Keine Cache-Implementierung und keine Behauptung getesteter Cache-Wiederverwendung | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry und stderr | stderr-Logger und Überwachungsprosa | Keine Übung zur Weitergabe des Trace-Kontexts; Retail gibt weiterhin veraltete Protokoll-Logs aus | `mcp-observability`, expliziter `_meta` Kontext plus stderr-Erfassung | 05 | Python, TypeScript, C# nach Quellenprüfung | P2 |
| Verschärfung der Autorisierung | TypeScript-CIMD-Beispiel und Issuer-Tests | Parität mit zusätzlichen Sprachen; externe Authentifizierungsdienste können nicht als getestet vorausgesetzt werden | Vorhandene Authentifizierungslektion erweitern, statt sie zu duplizieren | 02 | Python, C# nach verifizierter SDK-Unterstützung für Authentifizierung | P2 |
| Vollständiges JSON Schema 2020-12 | Gewöhnliche generierte Schemas | Keine gezielte Demonstration von `$defs`/`$ref`/Komposition und Nicht-Objekt-Ausgabe | `mcp-json-schema` mit lokaler Referenzauflösung und Validierungsgrenzen | 05 | Python, TypeScript, C# nach Quellenprüfung | P2 |
| Vor der/nach der Migration | Geschützte Lektion zu den Änderungen in 01 | Kein ausführbarer direkter Migrationsvergleich | Kommentierten Diff zur vorhandenen Lektion hinzufügen, nachdem die Ersatzbeispiele bewiesen sind | 01 | Zuerst Python; veraltete Empfehlungen nicht wieder einführen | P3 |

## Verifizierungsplan und Nachweise

**Inventarisierung abgeschlossen:** vollständige Prüfung getrackter Dateien, SDK-Manifeste, englische Themenübersicht,
Vergleich mit der offiziellen Spezifikation und Prüfung der Unterstützung in Versionshinweisen.
**Ausführungsnachweise für Ebene 1:** dokumentiert unter
[Ergebnisse von Ebene 1](#layer-1-outcomes-migration-pr). Beispiele, die in Ebene 1 nicht
geändert wurden, wurden nicht erneut ausgeführt, und frühere Behauptungen zu Repository-Tests sind keine aktuellen
Nachweise.

Bei der anfänglichen Umgebungsprüfung wurden nur ein Python-Launcher aus dem Windows Store, keine
Node-/npm-/Java-/Maven-/Rust-Befehle im PATH sowie ein .NET-Launcher ohne installiertes
SDK gemeldet. Der Python-Inventarisierungsversuch startete keinen Python-Prozess und
wurde abgebrochen; die abgeschlossene Inventarisierung verwendete stattdessen/.NET über PowerShell.
Isolierte Bereitstellung von Tools nach konkreten Fehlern aufgrund fehlender Tools ausprobieren, ohne
gemeinsame Maschineneinstellungen zu ändern. Eine nicht verfügbare Laufzeit nicht einer
Sandbox zuschreiben und das Beispiel nicht fälschlich als LEGACY kennzeichnen.

Für jedes geänderte/oder neue Beispiel dokumentieren: genaues SDK,/Laufzeit, Build-/Testbefehl,
Exit-Code, Protokoll-/Versionsfehler, Anfrage-Metadaten, `resultType`, Cache-Hinweise,
bereitgestellte Funktionen und Ergebnis mit Inspector 2.17.0. Bei Veraltungswarnungen abbrechen.
Bei rohem HTTP die erforderlichen Header und das Fehlen eines Protokoll-Sitzungszustands validieren.
Anbietergrenzen nur in Tests mocken; Prüfungen mit Live-Anbietern separat dokumentieren.
Alle für die Verifizierung gestarteten Prozesse bereinigen.

Lokale Validierung von Linkzielen und Fragmenten für Englisch und Übersetzungen ausführen;
vorhandene übersetzte Fehler von Regressionen trennen. Übersetzungsdateien
können nicht manuell repariert werden. Die Verfügbarkeit externer Links erfordert eine separate Netzwerk-
prüfung; eine reine Syntaxsuche in Markdown ist kein Linkprüfer.
Nicht behaupten, es gebe keine defekten Links, solange irgendeine Kategorie ungeprüft ist oder Fehler aufweist.

## Ergebnisse von Ebene 1 (Migrations-PR)

Datum: 2026-12-04. Branch `leestott-migrate-samples-mcp-2026-07-28`.

### Vorgenommene Änderungen

| Pfad | Änderung | Begründung |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` Logs `sales_summary row_count=<n>` über Python `logging` (stderr) statt `ctx.session.send_log_message` | Die Logging-Funktion des Protokolls ist seit 2026-07-28 veraltet; der SDK-Helfer erzeugte `MCPDeprecationWarning` (im Basislauf 4 Warnungen) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Aufrufe `logging.basicConfig(level=logging.INFO)` im Einstiegspunkt des Testservers | Die stderr-Zeile im Wire-Test sichtbar machen |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` Fixture erfasst stderr; `test_wire_mrtr_and_stderr_logging` prüft, dass keine `notifications/message` vorhanden ist, prüft `io.modelcontextprotocol/logLevel: info`, dass die stderr-Zeile erscheint, und prüft, dass der Wiederholungsversuch keine Log-Benachrichtigung sendet | Ersetzt die Prüfung, dass eine Protokoll-Log-Benachrichtigung eintrifft |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Der Lektionstext besagt nun, dass Operator-Logs an stderr gehen und keine Protokoll-Log-Benachrichtigungen ausgegeben werden; er `08-Testing` zeigt einen `-W error` pytest-Befehl | Die englischen Lektionen mit dem Code konsistent halten |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Aktualisierte Zeilen sowie ein Abschnitt „Validierung am 2026-12-04“ | Abweichung und Nachweis dokumentieren |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` lautet 2026-07-28 (war 2025-11-25) | Veraltete Kennzeichnung; der Code verwendete bereits `serveStdio` mit `legacy: "reject"` |
| `changelog.md` | Neuer Eintrag „4. Dezember 2026“ | Repository-Konvention für wesentliche Änderungen |

### SDK-Versionsanhebungen

Keine. Alle Manifeste entsprechen bereits den Zielversionen in AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 mit Node-Adapter 2.1.2, C# 2.4.0 auf net10.0, Java-SDK
2.2.0 mit Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Die unterstützten Mindestversionen in der SDK-Tabelle oben werden separat aufgeführt; nichts wurde zurückgestuft.
in der SDK-Tabelle oben werden separat aufgeführt; nichts wurde zurückgestuft.

### Verifizierte Einstiegspunkte (statische Prüfung, keine Änderung erforderlich)

| Bereich | Nachweis | Ergebnis |
| --- | --- | --- |
| TypeScript-/JavaScript-Clients | `versionNegotiation` auf 2026-07-28 festgelegt | Modern; keine Änderung |
| TypeScript-/JavaScript-stdio-Server | `serveStdio(..., { legacy: "reject" })` | Modern; keine Änderung |
| TypeScript-/JavaScript-HTTP-Server | `createMcpHandler` Anfrage-Transport | Modern; keine Änderung |
| C-# | Jeder Client legt fest `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-Server verwenden `WithHttpTransport(o => o.Stateless = true)` | Modern; keine Änderung |
| Java- | Jeder Import ist `io.modelcontextprotocol.modern.*`; Spring-AI-Server wählen `MODERN` | Modern; keine Änderung |
| Rust-stdio-Server (`01-first-server/solution/rust`, `samples/rust`) | Sie rufen `.serve(stdio())` jedoch überschreiben `supported_protocol_versions()` auf `[V_2026_07_28]` nur. In rmcp 3.12.1 `serve_server_with_ct_inner` Antworten `server/discover`, akzeptiert die erste Anfrage mit vollständigem Inline- `_meta`und weist `initialize` zurück, weil `negotiate_protocol_version` keine Version mit Handshake findet. Der Inventarhinweis `serve()` betrifft die Client-Seite. | Nach Quelltextprüfung modern; **durch Ausführung NICHT VERIFIZIERT** (keine Rust-Toolchain bereitgestellt; keine Rust-Datei geändert) |
| Python `docs_client.py` | Standardmäßig ist `PROTOCOL_VERSION` mit einem echten `send_discover`; `--legacy-server` ist nur bei expliziter Angabe eines externen Endpunkts aktiviert, gibt einen Hinweis auf stderr aus und wird für die gebündelte Demo abgelehnt | Beabsichtigte Kompatibilitätsoption; keine Änderung |
| Python `ClientSession(*streams)` unter `05-AdvancedTopics/samples/queue_transport.py` | Ausgeführt mit `python -W error`: Die Erkennung listet 2026-07-28, `tools/list` und `tools/call` sind erfolgreich, Exitcode 0 | Modern; keine Änderung |
| Verwaist `client_example_rust.rs`, lesson-14 Sampling-Ordner | Nicht angefasst | Gehören zur Entfernungsebene |

### Validierungsnachweise

Host-Laufzeitumgebungen wurden in einem isolierten Sitzungsordner bereitgestellt; keine gemeinsam genutzte
Umgebung wurde geändert. Python 3.13.17 (offizielles NuGet-Paket), Node 26.14.0
(SHA-256 wurde anhand des offiziellen Pakets überprüft `SHASUMS256.txt`) und npm 11.21.3.

| Prüfung | Befehl (aus dem angegebenen Verzeichnis) | Ergebnis |
| --- | --- | --- |
| Labs-Baseline vor der Korrektur | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` unter `11-MCPServerHandsOnLabs/solution` | 39 bestanden, 1 übersprungen, 4 `MCPDeprecationWarning` aus `server.py:99` |
| Filter erfasst den alten Code | Derselbe Befehl mit dem alten `server.py` wiederhergestellt | 4 fehlgeschlagen |
| Labs nach der Korrektur | Derselbe Befehl | 39 bestanden, 1 übersprungen, keine Warnungen (abschließender Lauf 2026-12-04 16:42 UTC) |
| Labs-Installation und Kompilierung (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Keine fehlerhaften Anforderungen; Exitcode 0 |
| TypeScript-stdio-Build | `npm ci` dann `npm run build` in `03-GettingStarted/05-stdio-server/solution/typescript` | Exitcode 0 |
| TypeScript-stdio-Drahtprotokoll | Rohe JSON-RPC-Kommunikation über stdio | `server/discover` liefert `resultType: "complete"` mit `supportedVersions: ["2026-07-28"]`; `tools/list` und `tools/call` sind erfolgreich; `ping` und `initialize` geben -32601 zurück; stdout enthält ausschließlich JSON-RPC |
| TypeScript-stdio-Inspector | Inspector-2.17.0-CLI, `--protocol-era modern`, `tools/list` und `tools/call` | Erfolgreich |
| Beispiel für Queue-Transport | `python -W error queue_transport.py` unter `05-AdvancedTopics/samples` | Exitcode 0 |
| Markdown-Lint | `markdownlint-cli2` für die 7 geänderten Markdown-Dateien, verglichen mit der Basis | 351 Befunde zuvor und danach; keine neuen Befunde (alle bereits vorhanden, hauptsächlich MD013/MD022/MD032 in alten `changelog.md` Einträgen) |
| Lokale Links und Fragmente | Skript für die 7 geänderten Markdown-Dateien | 80 lokale Links geprüft, 0 fehlend, 0 fehlerhafte Fragmente |

### NICHT VERIFIZIERTE Punkte und Blocker

- **Labs-Datenbanktests.** Ein Test wird übersprungen, weil `TEST_DATABASE_URL` nicht gesetzt ist. Es war kein Live-PostgreSQL/mit pgvector verfügbar.
- **Lokaler `httpx2` Pin.** `requirements-test.txt` legt 2.17.0 fest; der einzige erreichbare Index ist (ein veralteter Microsoft-Paketproxy) reicht nur bis 2.16.2 und `files.pythonhosted.org` scheitert bei diesem Host am TLS-Handshake. Die lokale Labs-Testsuite lief mit 2.16.2. Es wurden weder TLS-Umgehungsflags noch globale Installationen verwendet. **Vom Koordinator gemeldete Aktualisierung der Upstream-CI:** [Linux-Labs-Job von Layer 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) installierte exakt `mcp==2.3.0` und `httpx2==2.17.0`; `python -m pytest -q` meldete `39 passed, 1 skipped in 3.00s` bei `2026-12-04T16:51:34.6614726Z`. Damit ist die Offline-Ausführung der Labs mit exaktem Pin in CI möglich; die Einschränkung des lokalen Mirrors besteht weiterhin.
- **Inspector für den Labs-Server.** Für diese Änderung nicht erneut ausgeführt; der zuvor protokollierte Lauf steht in `VALIDATION.md`. Der stdio-Drahtprotokolltest prüft dasselbe Verhalten.
- **Inspector-Webmodus.** Inspector 2.17.0 verwendet standardmäßig die Ära des Legacy-Protokolls; daher werden Ad-hoc-CLI-Aufrufe an Servern, die nur das moderne Protokoll unterstützen, abgelehnt, sofern nicht `--protocol-era modern` übergeben wird. Die vorhandenen `npm run inspector` Skripte und READMEs wurden nicht geändert; Benutzer wählen die moderne Ära in der UI. Nur als Beobachtung festgehalten.
- **Festlegung der TypeScript-stdio-Version.** `serveStdio` legt die Verbindung auf die Version der ersten Anfrage fest. Ein ungültiger `protocolVersion` als erste Anfrage führt zu -32022; eine andere Version nach einer gültigen ersten Anfrage wird jedoch nicht abgelehnt. Dies entspricht dem Migrationshinweis für TypeScript SDK 2.4.0 und ist kein Fehler im Beispiel.
- **In Layer 1 nicht ausgeführt:** Java-, C-# und Rust-Beispiele (kein JDK,/Maven, .NET SDK oder Rust-Toolchain bereitgestellt; außerdem wurde keiner dieser Codes geändert), zuzüglich der Beispieltestsuiten, die Layer 1 nicht angefasst hat. Dies ist nicht als Unterstützungslücken oder LEGACY-Status zu verstehen.
- **Baseline für Repository-Links (vom Koordinator gemeldet).** Es wurden 8.375 nachverfolgte Markdown-Dateien und 36.470 Kandidaten für lokale Ziele untersucht; 56 falsch-positive Treffer in Inline-Code wurden herausgefiltert. Fehlende lokale Ziele: Englisch 0, generierte Übersetzungen 2.413 (zum Beispiel `translations/ar/01-CoreConcepts/README.md:71` bis `./mcp-2026-07-28-release-candidate.md`, und `translations/ar/02-Security/README.md:492` bis `./mcp-security-best-practices-2025.md`). Diese stammen aus der Zeit vor dieser Arbeit und können nicht von Hand bearbeitet werden. Externe HTTP-Links (54.630 Vorkommen) und 973 Links mit Fragmenten wurden nicht geprüft; daher wird keine repositoryweite Aussage wie „keine defekten Links“ getroffen.

### Klassifizierte grep-Ausnahmen

Eine grep-Ausgabe mit buchstäblich null Treffern wird absichtlich nicht erstellt. Die verbleibenden Treffer außerhalb
der geschützten Migrationslektion sind:

- Negative Assertions, dass `Mcp-Session-Id` nicht vorhanden ist: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, sowie die Java- und Rust-Tests.
- `05-AdvancedTopics/tests/test_advanced.py:195`, die bestätigen, dass `ping` und `logging/setLevel` abgelehnt werden.
- Historischer oder erläuternder `2025-11-25` Text in `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` und `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` und `03-GettingStarted/tests/python/test_sampling.py` waren in Layer 1 vorhanden; beide werden in Layer 2 entfernt.
- Der gesamte `translations/` Inhalt, der neu generiert statt bearbeitet wird.

### Englische Dateien, für die Übersetzungen neu generiert werden müssen

Übersetzt wird ausschließlich Markdown. `translations/` wurde nicht geändert.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Änderungen außerhalb von Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) und dieser Arbeitsbericht müssen nicht neu generiert werden.

## Ergebnisse von Layer 2 (Entfernungs-PR)

Datum: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Basis: `leestott-migrate-samples-mcp-2026-07-28` bei
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Das [Entfernungsprotokoll](#removal-ledger) hält jede tatsächliche Löschung und ihren
Ersatz fest. Kein SDK-Upgrade, kein neues Lehrbeispiel und keine manuelle Übersetzungsänderung.

### Validierungsnachweise für Entfernungen

Lokale Laufzeitumgebung: isoliertes CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, und httpx2 **2.16.2**.
Die Provider-Version ist ein diagnostischer Ersatz und nicht die
OpenAI-Version 3.61.0, die im Repository festgelegt ist; siehe die Einschränkung unten. Kein Manifest wurde auf eine ältere Version heruntergestuft.
Node 26.14.0 führt den zwischengespeicherten Inspector-2.17.0-Launcher direkt aus, wobei
`MCP_CATALOG_PATH` auf Sitzungsartefakte statt auf das Home-Verzeichnis des Benutzers beschränkt ist.
Alle folgenden Befehle werden, sofern nicht anders angegeben, im Stammverzeichnis des Repositorys ausgeführt.

| Prüfung | Befehl oder Nachweis | Ergebnis |
| --- | --- | --- |
| Gezielte Fortsetzung/Auth-Regressionstests | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 bestanden in 4,20 s; keine Warnungen |
| Verbleibende Python-Testsuite von Modul 03 | Dieselben Warnungsflags mit `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 bestanden in 39,72 s; echtes SDK-stdio/HTTP, Provider-Grenze direkt simuliert; keine Warnungen |
| Testsammlung, Abhängigkeiten, Syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 gesammelt; keine fehlerhaften Anforderungen; Exitcode 0 |
| Testauswahl und Registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 bestanden; 30 ausführbare Test-Suite-Stammverzeichnisse ausgewählt; kein stillgelegtes Beispiel-Stammverzeichnis |
| Vorhandener aktueller MRTR-Ersatz | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exitcode 0; `Protocol: 2026-07-28 complete`, sieben Tools, Ressource/Prompt-Ergebnisse, `beginner brief about weather`, drei Beobachtungen |
| Inspector, ausschließlich für Tests verwendete Fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; wiederholt mit `--method tools/call --tool-name list_records` | Listet `record` und `list_records`auf; gibt eine leere Liste zurück, `isError: false`; Exitcode 0 |
| Inspector, verbliebener MRTR-Server | Derselbe `tools/list` Befehl mit `05-AdvancedTopics/samples/advanced_server.py` | Sieben aktuelle Tools; Exitcode 0. Interaktive Elicitation wurde mit den SDK-Clienttests geprüft/und nicht mit diesem CLI-Aufruf |
| Alle englischen lokalen Links und Anker | Schreibgeschützter `md_link_audit.py --english` Lauf aus der Sitzung von Layer 1, mit JSON-Bericht in dieser Sitzung | 177 englische Markdown-Dateien, 1.696 lokale Links, 0 fehlende Ziele, 0 fehlerhafte Fragmente; 1.061 externe Links wurden nicht abgerufen |
| Lokale Ziele im gesamten Repository | Inline/PowerShell-Referenzprüfung des Koordinators nach dem Vorbereiten der Löschungen | 8.372 Markdown-Dateien, 36.370 Kandidaten für lokale Zielverweise, Englisch: 0 fehlend; generierte Übersetzungen: 2.468 fehlend |
| Geschützte Dateien und Löschungen | `git diff --cached --exit-code` für Übersetzungen, übersetzte Bilder, die Lektion „What's changed“ und beide Ersatzlektionen von Modul 05; Existenzprüfungen im Dateisystem für alle gelöschten Pfade | Geschützte Inhalte unverändert; gelöschte Ziele nicht vorhanden |

Beibehaltener Umfang: Zwischenstand `input_required` und abgeschlossene Ergebnisse, Erkennung,
Cache-Hinweise, Fehler bei nicht unterstützten Versionen, fehlende Elicitation-Funktion,
manipulierter/abgelaufener Status, geänderte Argumente, Wiederverwendung für das falsche Tool, authentifizierte
Subjektbindung, akzeptierte/abgelehnte/abgebrochene Eingabe und identische Wiederholung.
Die unveränderten Autorisierungswiederholungen verwenden jetzt neue JSON-RPC-IDs. Vorhandene negative
Drahtprotokoll-Assertions für entfernte Header/und Methoden bleiben erhalten.

### Verbleibende Einschränkungen bei den Entfernungen

- **Markdown-Lint ist nicht fehlerfrei.** Der standardmäßige `markdownlint-cli2` für die zehn
  geänderten Markdown-Dateien meldet 757 Befunde gegenüber 747 in der Basis von Layer 1
  Nur MD013 (Zeilenlänge von 80 Spalten) tritt bei hinzugefügten Zeilen auf, vor allem in
  den erforderlichen Bestands-/Nachweistabellen; keine neuen Verstöße gegen andere Regeln.
  Das Repository empfiehlt angemessene Zeilenlängen, aber keine feste Grenze. Vorhandene
  Formatierung wurde im Rahmen dieser Entfernungsebene nicht neu geschrieben.
- **Exakter lokaler Abhängigkeitssatz: NICHT VERIFIZIERT.** Der konfigurierte Paketproxy
  bietet OpenAI nur bis Version 3.60.0 an; daher schlägt die Installation der unveränderten
  `openai==3.61.0` Anforderung fehl. PyPI direkt scheitert beim TLS-Handshake zu
  `files.pythonhosted.org`. Beim 47-Test-Lauf wurde die diagnostische OpenAI-Version 3.60.0 verwendet;
  damit wird der exakte Provider-Pin nicht bestätigt. Es wurden weder unsichere TLS-Überschreibungen
  noch Änderungen an gemeinsam genutzten Systemeinstellungen oder Repository-Pins vorgenommen.
- **Generierte Übersetzungen müssen neu erstellt werden.** Die 2.468 fehlenden lokalen
  Ziele umfassen die 2.413 Ziele der Baseline sowie **55 neue veraltete Links**:
  `translations/<language>/03-GettingStarted/02-client/README.md` verweist weiterhin auf
  bis `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Der englische Client-Quellcode verweist jetzt auf die ausführbare Lösung. Generieren Sie
  alle 55 Entsprechungen neu, statt sie von Hand zu bearbeiten oder einen ungültigen Code-Shim beizubehalten.
- **Umfang der Links.** Die Regex-Prüfung des gesamten Repositorys ruft ihre 54.491
  Kandidaten für externe Links nicht ab und validiert ihre 981 Kandidaten mit Fragmenten nicht.
  Die separate englische Prüfung validiert lokale Markdown-Fragmente, jedoch nicht alle
  übersetzten Anker oder eine vollständig gerenderte Website. Die Kandidatenzahlen unterscheiden sich von
  der ersten Prüfung, da falsch-positive Treffer in Inline-Code früher herausgefiltert werden.
  Dies bedeutet null defekte lokale Verweise auf Englisch, nicht null im gesamten Repository.
- **Laufzeiten unveränderter Beispiele.** Rust, Java und C# wurden lokal nicht ausgeführt;
  das entsprechende SDK ist nicht installiert und der Quellcode wurde nicht geändert.
  Live-Aufrufe an Provider und Cloud-Autorisierung bleiben **NICHT VERIFIZIERT** ohne
  Zugangsdaten. Die neue Fixture dient ausschließlich Tests und ist keine bereitstellbare neue Lektion.
- **Ein wörtliches Null-Grep wird bewusst nicht behauptet.** Begriffe zu entfernten Funktionen
  finden sich weiterhin in Negativtests, historischen Einträgen, Erläuterungen zur Einstellung,
  der geschützten What's-changed-Lektion, unveränderlichen Übersetzungen und dem Apps
  Toolnamen. Aktive Sampling-Implementierungen der Lektion 14 wurden gelöscht; Namen
  wurden nicht verschleiert, um eine Nullanzahl vorzutäuschen.

### Englische Quellen für die Neugenerierung von Ebene 2

Generiere diese geänderten englischen Quellen in den unten aufgeführten generierten Sprachen neu;
bearbeite übersetzte Dateien nicht von Hand:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Gleiche veraltete generierte Gegenstücke dieser gelöschten Quellen ab oder entferne sie
über den Übersetzungs-Workflow:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Dieser Arbeitsbericht und die Nicht-Markdown-Fixture/Konfiguration/Testdateien müssen nicht
neu übersetzt werden. Vorhandene generierte Links können veraltet bleiben,
bis dieser Workflow ausgeführt wird; in diesem PR werden sie nicht als behoben ausgegeben.

### Anfrage zur Übersetzungsbereinigung: blockiert

In einer Folgeanfrage wurde die Löschung veralteter Übersetzungen verlangt. Eine Prüfung der getrackten Pfade
ergab **165 tatsächlich verwaiste übersetzte Dateien**: Die drei gelöschten englischen
README-Pfade haben jeweils Gegenstücke in allen 55 generierten Sprachen.
Die 55 übersetzten Root-READMEs der Lektion 14 haben weiterhin eine englische Quelle, (nämlich
den Ersatzhinweis), ebenso wie die 55 Client-Lektionen mit veralteten Rust
Links. Diese 110 Dateien müssen neu generiert und nicht vollständig gelöscht werden.

Der dokumentierte Co-op-Translator-Workflow ist in diesem Branch nicht vorhanden:
`.github/workflows/` enthält nur `samples-ci.yml`. Die aktiven
Workflows des Repositorys enthalten ebenfalls keinen Übersetzungs-/bereinigungs-Workflow. Daher konnte
keine automatisierte Bereinigung ausgeführt werden. Es wurden weder generierte Dateien manuell bearbeitet noch ein
Löschskript als Umgehung verwendet. Die Maintainer des Repositorys müssen
den genehmigten Übersetzungsprozess wiederherstellen, um die 165 verwaisten Dateien abzugleichen und
die betroffenen Quellen neu zu generieren; dieser PR behauptet nicht, dass dies geschehen ist.

## Ergebnisse von Ebene 3 (Feature-PR)

Datum: 2026-12-04. Neue Beispiele verwenden die vorhandenen Zielversionen des Repositorys, statt auf Mindestversionen mit erster Unterstützung zurückzustufen. Generierte Übersetzungen werden nicht bearbeitet.
Generierte Übersetzungen werden nicht bearbeitet.

### Zustandsloses Kernbeispiel

Hinzugefügt [03.17](../03-GettingStarted/17-stateless-core/README.md) mit Python-,
TypeScript- und C-# Servern und SDK-Clients. Zwei unabhängige HTTP-Listener
nutzen gemeinsam einen begrenzten In-Process-Speicher; ein dritter Listener leitet Round-Robin weiter.
Dies belegt listenerübergreifende Handles, nicht dauerhafte Speicherung über separate Prozesse hinweg.
Alle Listener sind nur an Loopback gebunden. Öffentliche Zugangsdaten zu Lehrzwecken sind keine echte
Authentifizierung, und `clientInfo` liefert niemals den Eigentümer.

| Implementierung | Neue Versionen | Build- und/Ausführungsnachweise | Inspector 2.17.0, modernes STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Fünf Tests bestanden mit Python 3.13.17 und `-W error`; das lokale httpx2 war Version 2.16.2, daher ist die HTTP-Validierung mit exakt gepinnter Version **NICHT VERIFIZIERT** | `tools/list` und `tools/call create_basket` in derselben Diagnoseumgebung bestanden |
| TypeScript | modularer Client/Server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; fünf Tests bestanden mit Node 26.14.0 | `tools/list` und `tools/call create_basket` bestanden |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404-Build: null Warnungen/Fehler; fünf Tests bestanden | `tools/list` und `tools/call create_basket` bestanden |

Die Befehle stehen in der README jeder Sprache. Der gemeinsame Testtreiber der Standardbibliothek
führt echte SDK-Implementierungen aus und zeichnet den tatsächlichen HTTP-Verkehr der SDK-Clients auf.
Er prüft Erkennung, Metadaten bei jeder Anfrage, übereinstimmende Routing-Header,
Header, `complete`, private/Toollisten-Hinweise mit TTL von null und stabile Toolreihenfolge,
nicht unterstützte Version (`-32022`), fehlende Metadaten (`-32602`), benannter Header
stimmt nicht überein (`-32020`), Fortsetzung über Replikate hinweg, Zurückweisung des falschen Eigentümers, unzulässige
Dokumentschlüssel, idempotente Ergänzungen und Zurückweisung an der lokalen HTTP-Grenze.
Frische STDIO-Prozesse prüfen unabhängig die Zurückweisung der Eröffnungsversion.

Bei der Überprüfung wurde ein TypeScript-Gateway-Fehler entdeckt, den die Header-Normalisierung des Test-Recorders verdeckte.
Direkte segmentierte Anfragen reproduzierten vor der Korrektur HTTP 500.
Das Gateway entfernt nun den eingehenden `Transfer-Encoding` Header
zusammen mit `Content-Length` und leitet den gepufferten Body mit `fetch`.
weiter. Der gemeinsame Replikat-übergreifende Test sendet echte segmentierte Erstellungs- und Fortsetzungsanfragen
direkt durch alle drei Gateways, ohne den Recorder.

Die Wiederherstellung der exakt gepinnten Python-Abhängigkeiten scheiterte am konfigurierten Proxy, weil dieser bei
httpx2 2.16.2 abbricht. Ein sicherer erneuter Versuch mit PyPI fand Version 2.17.0, scheiterte jedoch beim TLS-
Handshake mit files.pythonhosted.org. Die Versionen wurden nicht herabgestuft und die TLS-Verifizierung
nicht deaktiviert. Die CI mit exakt gepinnten Versionen war anschließend erfolgreich, wie unten vermerkt. Die C-Version des Inspectors# Abschaltprotokolle
enthalten den Abbruch seines automatischen Abonnements; die Befehle werden mit Exitcode null beendet.
Dies ist weder eine Deprecation-Warnung noch eine Lektion zu getesteten Abonnements.

### Beispiel mit mehreren Roundtrips

Hinzugefügt [03.18](../03-GettingStarted/18-multi-round-trip/README.md) in denselben drei
Sprachen mit denselben SDK-/und Runtime-Versionen. Das schreibgeschützte `preview_note` Tool
fragt nach einer unverfänglichen Stilpräferenz. Python-/und TypeScript-Clients zeigen explizite Wiederholungsversuche;
C# verwendet den Eingabehandler des SDK. Alle Clients warten auf eine Entscheidung.

| Implementierung | Zustandsschutz und Fähigkeitsbehandlung | Build- und/Ausführungsnachweise | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, zufälliger Schlüssel, Bindung an den Aufrufer/Anfragebindung, TTL von zehn Minuten; explizite Prüfung der Formularfähigkeit | Fünf Tests bestanden mit `-W error`; mit dem lokalen httpx2 2.16.2 ist die Validierung mit exakt 2.17.0 **NICHT VERIFIZIERT** | Erkennung über modernes STDIO und `tools/list` bestanden |
| TypeScript | signierter SDK-Codec, zufälliger Schlüssel, Bindung an die Aufrufer-/Methode, geprüftes Tool-/Thema, TTL; das SDK prüft jede neue Eingabeanfrage | Build erfolgreich; fünf Tests bestanden | Erkennung über modernes STDIO und `tools/list` bestanden |
| C# | flüchtiger, zeitlich begrenzter Datenschutz, Bindung an Aufrufer-/Methode,/Tool-/Thema; explizite Ausnahme für Fähigkeiten | Build: null Warnungen/Fehler; fünf Tests bestanden | Erkennung über modernes STDIO und `tools/list` bestanden |

Die Abdeckung umfasst rohe `input_required` und `complete` Ergebnisse, fehlende/nur-URL-
Formularfähigkeit, erneute Fähigkeitsprüfungen bei Wiederholungen, Annehmen,/Ablehnen/Abbrechen, ungültigen
Stil, fehlende Antwort, geänderten Zustand, Ablauf, abweichenden Aufrufer,/Thema und
sichere Wiederholung der schreibgeschützten Vorschau. Echte SDK-Clients werden über
STDIO und HTTP ausgeführt, einschließlich Ablehnen,/Abbrechen/und nicht erkannter Eingabe. Aufgezeichneter HTTP-
Verkehr belegt neue Wiederholungs-IDs, exakte Zustandsrückgabe, unveränderte Argumente,
`inputResponses`, Formularfähigkeiten, Metadaten und Routing-Header.
Die Inspector-Ausführungen belegen lediglich die Erkennung, **nicht den** interaktiven Abschluss.

Python und C# weisen bei jedem Toolaufruf eine fehlende Formularfähigkeit zurück. TypeScript
prüft eine neue Eingabeanfrage; ein vollständiges Ergebnis nach einer bereits vorhandenen Antwort benötigt
keine erneute Prüfung der Eingabefähigkeit. Keine Sprache behandelt die Zustandsintegrität als
Einmaligkeitsdurchsetzung. TypeScript-Token sind signiert, nicht verschlüsselt. Alle Schlüssel
gelten nur für den Prozess; es wird weder eine Produktionsidentität noch ein dauerhafter Nonce-Speicher, ein verteilter
Schlüsseldienst oder ein externer Anbieter als getestet beansprucht.

### Verbleibende Lücken und Grenzen der Validierung

- P1-Implementierung und Parität mit der primären Sprache sind vorhanden. Die exakte Ausführung der Python-
  Abhängigkeiten bleibt ein lokales Umgebungsproblem, keine SDK-Lücke;
  die Linux-CI mit exakt gepinnten Versionen für beide neuen Python-Beispiele war anschließend erfolgreich.
  Die Linux-CI für Ebene 2 installierte unabhängig davon mcp 2.3.0 und bestand 47 gemeinsame Tests
  ([Lauf 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  was kein Nachweis für diese neuen Beispiele oder httpx2 2.17.0 ist.
- P2-Abonnements, Tasks, OpenTelemetry-Weitergabe, Übungen zu erweiterten JSON-Schemas,
  Isolierung von Cache-Treffern und zusätzliche Apps-/Parität bei Authentifizierungssprachen
  werden zurückgestellt. Vorhandene TypeScript-Apps- und/CIMD-Beispiele werden nicht dupliziert.
  Die Einschränkung der modernen Client-Erweiterung in Java 2.2 bleibt die separat
  festgestellte Lücke in den Release Notes; es wurden keine neuen Behauptungen zu nicht unterstützten SDKs abgeleitet.
- Beide Familien sind im vorhandenen Beispiel-CI-Mechanismus registriert. Änderungen am gemeinsamen
  Treiber wählen alle sechs Beispiele aus; testspezifische Selektoren der Lektionen wählen die
  entsprechenden drei Sprachvarianten. Die Selektortestsuite besteht 53 Tests.
- Alle acht neuen READMEs bestehen markdownlint-cli2 0.24.2 mit deaktiviertem MD013,
  da dieses Repository keine feste Zeilenlänge vorschreibt. Die Dokumentation der Abhängigkeiten ist
  `node_modules` ausgeschlossen.
- Lokale englische Ziele und Überschriftenfragmente werden getrennt von
  externen URLs und generierten Übersetzungen geprüft. Die Prüfung der bereitgestellten Quellen umfasste
  185 englische Dateien und 1.748 lokale Links: keine fehlenden Ziele und keine ungültigen
  Fragmente; 1.087 externe Links wurden nicht abgerufen. Die Verfügbarkeit externer HTTP-Links und die Reparatur
  generierter Übersetzungen bleiben **NICHT VERIFIZIERT** hier; die Blockade der Bereinigung für Ebene 2
  gilt weiterhin. Es wird keine repositoryweite Behauptung aufgestellt, dass alle Links fehlerfrei sind.
- Die wiederholte Prüfung der Muster in getrackten Dateien findet weiterhin historische Erläuterungen,
  Negativtests, vorhandene Kompatibilitätsinhalte und generierte Übersetzungen.
  Neue Server implementieren keine entfernten Operationen; Abwesenheitsprüfungen im
  gemeinsamen Treiber sind beabsichtigt. Das historische Inventar wird nicht gelöscht, um
  ein wörtliches Ergebnis ohne Treffer zu erzeugen.

### Sicherheitsnachbereitung

Bei der Triage offener Issues wurde kein gewöhnliches offenes Issue gefunden, das einen Sicherheitsfehler meldet.
Dependabot-Warnungen 1599/und 1601 betreffen `python-dotenv==1.2.1` die Python-
Model-Client- und Scoped-Auth-Lösungen. Ein separater Commit pinnt beide auf 1.2.2,
die erste Version mit Korrektur für
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Die sechs gezielten Tests für Model-Client und/Authentifizierung bestanden mit Warnungen als Fehler.
Diese Beispiele laden dotenv-Dateien; die Verwendung der von der Warnung betroffenen Rewrite-APIs
wurde nicht festgestellt, daher wird keine Ausnutzbarkeit der Beispiele behauptet.

Aktuelle GitHub-Prüfungen melden 1599/und 1601 weiterhin als offen, bis diese Korrektur den Standard-
Branch erreicht hat und erneut geprüft wurde. Die Warnungen 1602/und 1603 sind jetzt behoben, nachdem die Entfernung aus Lektion 14
main erreicht hat; 1310 ist bereits behoben. Keine Warnungen wurden manuell verworfen.

Die abschließende npm-Wiederherstellung deckte außerdem zwei transitive `cross-spawn` Sicherheitswarnungen in
beiden neuen TypeScript-Sperrdateien auf: kritisch
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
und hoch [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Beide betreffen die aufgelöste Version 7.0.6 und sind in Version 7.1.0 behoben. Die Beispiel-Clients
starten festgelegte ausführbare Dateien, statt beliebige Befehle anzunehmen; der
Abhängigkeitsfund ist keine Behauptung, dass ein Exploit des Beispiels nachgewiesen wurde.

Dem konfigurierten npm-Mirror fehlt Version 7.1.0 und TLS zum direkten npm-Registry-Zugriff schlug fehl.
Gemäß der bestehenden Konvention aus Lektion 3.05 überschreiben beide neuen Manifeste nun
`cross-spawn` mit dem Upstream-Release-Archiv 7.1.0 unter dem unveränderlichen Commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Das annotierte Release-Tag wurde
über GitHub geprüft; das Tag ist nicht per GPG verifiziert. npm generierte die Sperreinträge und
SHA-512-Integritätswerte und `npm ci` verifizierte das Archiv. `npm ls cross-spawn`
meldet in jedem Beispiel ausschließlich 7.1.0. Beide Builds und alle zehn TypeScript-Tests
waren erneut erfolgreich. Die MCP-SDK-Versionen sind unverändert.

Ein anschließender `npm audit --json` Versuch scheiterte beim konfigurierten Audit-Proxy mit HTTP 429.
Das doppelte Audit des zweiten Beispiels wurde nach dieser Ratenbegrenzung
nicht versucht. Daher ist ein vollständiges neues npm-Audit **NICHT VERIFIZIERT**, und keine Behauptung, dass keine Schwachstellen vorliegen; die beiden konkreten Warnungsbereiche und die gepatchte Upstream-Version wurden
unabhängig mit GitHub
verifiziert.

### CI-Nachweise nach Eröffnung des Feature-PRs

[Lauf 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
wurde unter Revision `271314b463f09e460101b68ab10130c1373491f5`,
vor der separaten cross-spawn-Nachbearbeitung erfolgreich abgeschlossen. Alle sechs neuen Beispiel-Jobs waren erfolgreich.
Der zustandslose Python-Job `145239511138` installierte `httpx2==2.17.0` und bestand
fünf Tests in 5,978 s; der MRTR-Job `145239511018` installierte dieselbe exakt gepinnte Version und
bestand fünf Tests in 9,536 s. Damit ist die Ausführung mit exakt gepinnter Version für diese
unveränderten Python-Quellen geklärt, ohne die Einschränkung des lokalen Mirrors zu verschleiern.
Der gemeinsame Python-Job `145239515462` installierte dotenv 1.2.2 und bestand 47 Tests.
Die anschließenden reinen Abhängigkeitsänderungen in TypeScript wurden lokal erneut erstellt und getestet;
dieser frühere CI-Lauf ist kein Nachweis für ihre endgültigen Sperrdateien.

### Englische Quellen für die Neugenerierung von Ebene 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Arbeitsbericht und Code/Konfiguration/Testdateien müssen nicht übersetzt werden.
Die Entfernungsebene wurde bereits über PR 1353 zusammengeführt; der Feature-PR zielt auf main ab
ohne Rebase und ohne diese Löschungen erneut einzubeziehen.

## Trennung der PRs und erneute Übersetzungsgenerierung

1. `chore(samples): migrate to MCP spec 2026-07-28`: dieses Inventar, verbleibende
   Migrationen, abhängige Tests/Dokumentation und tatsächliche Validierungsnachweise.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: Entfernungen im genehmigten Umfang
   Ersatzhinweise, Links und Test-Suite-Registrierungen; Gründe auflisten.
3. `feat(samples): add MCP 2026-07-28 samples`: zuerst P1-Beispiele, ein Commit pro
   neuem Beispiel, ausführbare Sprachparität, dann P2 nur dort, wo es unterstützt und verifiziert ist.

Jeder PR muss die relevanten Tabellen, tatsächlichen Versionsänderungen (einschließlich
„keine“, wenn die Versionsfixierungen bereits übereinstimmen), Ausführungsnachweise, ungelöste Lücken und die
genauen englischen Dateien enthalten, für die eine erneute Übersetzungsgenerierung erforderlich ist.
Spätere PRs hängen von der vorhergehenden Ebene ab; neue Inhalte dürfen nicht aufgenommen werden, bevor die
Entfernungsebene geprüft wurde. PRs dürfen nicht automatisch zusammengeführt werden.

Die tatsächliche Liste der englischen Quelldateien von Ebene 1 befindet sich unter
[Ergebnisse von Ebene 1](#english-files-needing-translation-regeneration); die von Ebene 2
befindet sich unter [Ergebnisse von Ebene 2](#english-sources-for-layer-2-regeneration).
Ebene 3 muss eine eigene `git diff --name-only` Liste hinzufügen. Die entsprechenden generierten
Sprachen sind: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Für englische Migrationen, die vor diesem Snapshot liegen, kann ebenfalls eine erneute Generierung erforderlich sein:
2.896 entsprechende Übersetzungen enthalten noch immer Protokollterminologie. Diese Zahl ist
ein Inventarhinweis und kein Beleg dafür, dass all diese Übersetzungen falsch sind.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->