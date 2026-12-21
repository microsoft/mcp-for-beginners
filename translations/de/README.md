# Model Context Protocol (MCP) für Einsteiger

![MCP für Einsteiger](../../translated_images/de/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-Mitwirkende](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-Issues](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-Pull-Requests](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Pull Requests willkommen](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP-Topliste](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-Beobachter](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-Forks](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-Sterne](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Dieser Open-Source-Lehrplan vermittelt die Grundlagen des Model Context Protocol (MCP) anhand praxisnaher, sprachübergreifender Beispiele in .NET (C#)#, Java, TypeScript, JavaScript, Rust und Python. Er richtet sich an Entwickler und konzentriert sich auf praktische Techniken zum Erstellen modularer, skalierbarer und sicherer KI-Workflows – von deinem ersten anfragebasierten Server bis hin zu Discovery, Autorisierung, Tests, Bereitstellung, Routing und Skalierung.

## Das lernst du

- Erkläre MCP-Hosts, -Clients, -Server und ihre Funktionen.
- Erkläre, wie das zustandslose, anfragebasierte Modell von MCP funktioniert: Es muss keine Sitzung eingerichtet werden; Server beschreiben sich selbst mit `server/discover`, und jede Anfrage enthält ihre eigenen Metadaten.
- Erstelle und teste einen MCP-Server und verbinde einen Client.
- Wende Sicherheitspraktiken auf MCP-Anwendungen an.
- Nutze MCP in praktischen Projekten und entdecke fortgeschrittene Muster.

## Schnelleinstieg

Du benötigst grundlegende Programmierkenntnisse, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), und [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), das npm enthält.

1. Klone das Repository und öffne es in VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Um den Download ohne Übersetzungen durchzuführen, verwende die Anweisungen für Sparse-Checkout unter [Mehrsprachige Unterstützung](#multi-language-support).
2. Installiere und erstelle das [TypeScript-Beispiel für den ersten Server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Führe `npm run inspector` wie im Beispiel beschrieben aus. Verwende die gepatchte Version 2.18.0 des Inspectors, wähle das moderne Protokoll aus, stelle eine Verbindung her und rufe `add` mit `1` und `2`auf; das Ergebnis sollte `3`sein. Der [Inspector-Leitfaden](./03-GettingStarted/13-mcp-inspector/README.md) erläutert das Tool und den Sicherheitshinweis zu Version 2.17.0.

   Falls das Inspector-Paket nicht in deiner Registry verfügbar ist, befolge die [Anweisungen zum Erstellen aus dem Quellcode](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), und führe dann diesen Befehl im Beispielverzeichnis aus. Ersetze `<inspector-cli-path>` durch den Pfad zur erstellten CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Fahre mit der [Lektion zum ersten Server](./03-GettingStarted/01-first-server/README.md) und dem [Lernpfad](#your-learning-journey)fort. Um eine andere Sprache zu verwenden, wähle ein [Rechnerbeispiel](#basic-mcp-calculator-samples), zum Beispiel den [Python-Rechner](./03-GettingStarted/samples/python/README.md).

## MCP-Version

Dieser Lehrplan richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP verwendet datumsbasierte Protokollversionen; siehe [Versionierung der Spezifikation](https://modelcontextprotocol.io/specification/versioning) und [Änderungen in MCP](./01-CoreConcepts/mcp-2026-07-28.md) für weitere Informationen.

Version `2026-07-28` entfernt den `initialize` Handshake und die `Mcp-Session-Id` Protokollsitzung. Du musst keine Sitzung öffnen, bevor du ein Tool aufrufst: Jede Anfrage enthält die Protokollversion und die Client-Funktionen, und ein Client kann zuerst `server/discover` aufrufen, um zu erfahren, was ein Server unterstützt. Anwendungen können weiterhin ihren eigenen Zustand verwalten; MCP erfordert lediglich nicht, dass das Protokoll diesen Zustand überträgt. Lektionen, in denen bewusst älteres Verhalten beibehalten wird, sind als Legacy gekennzeichnet.

## Aktueller Status

Seit dem 4. Dezember 2026 richten sich die Lektionen und Beispiele der Erstanbieter in den Modulen 00–12 nach MCP `2026-07-28`. Externe Server, Hosts und Anbieter, die in den Lektionen erwähnt werden, unterstützen möglicherweise andere Versionen.

- **Automatisierte Prüfungen:** Der [Workflow zur Beispielvalidierung](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([Definition](../../.github/workflows/samples-ci.yml)) hat 60 Jobs auf `main` mit Commit `7977ad14`bestanden; ein bedingter Job wurde übersprungen. Er umfasst Rust, Java, JavaScript und TypeScript, .NET sowie Python. Einige Jobs sind gemeinsam genutzte Testsuiten, die mehrere Beispiele abdecken. Spätere Änderungen werden in den jeweiligen Pull Requests validiert.
- **Was die Prüfungen nicht belegen:** Sie führen Offline-Builds und -Tests aus. Sie führen nicht jedes Codebeispiel in den Lektionen aus und testen keine Live-Modell- oder Cloudanbieter, Anmeldeabläufe oder grafischen Tools. In den Voraussetzungen jeder Lektion findest du Schritte, für die du eigene Konten oder Ressourcen benötigst.
- **Details und Verlauf:** Das [Änderungsprotokoll](./changelog.md) führt die Änderungen am Lehrplan nach Datum auf. Der [Bericht zur Fehlerbehebung](./REMEDIATION_REPORT.md) dokumentiert den Umfang der Überprüfung und verbleibende Lücken, und der [Prüfbericht](./AUDIT_REPORT.md) ist die historische Ausgangsbasis vom 2. Dezember.
- **Übersetzungen:** Nur die englischen Dateien werden manuell aktualisiert. Übersetzte Kopien werden generiert und sind möglicherweise nicht auf dem neuesten Stand der englischen Änderungen.

## Dein Lernpfad

Arbeite diese Etappen der Reihe nach durch oder wähle anhand der Lehrplantabelle ein Thema aus.

1. **Verstehen:** Beginne mit der [Einführung](./00-Introduction/README.md) und den [Kernkonzepten](./01-CoreConcepts/README.md).
2. **Erstellen:** Erstelle einen [ersten Server](./03-GettingStarted/01-first-server/README.md), [Client](./03-GettingStarted/02-client/README.md)und einen [LLM-Client](./03-GettingStarted/03-llm-client/README.md). Entdecke anschließend [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)sowie den [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Probiere optional das [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) und andere [MCP-Hosts](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Absichern:** Informiere dich über [Sicherheit](./02-Security/README.md), [einfache Authentifizierung](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)und [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Anwenden:** Entdecke [Tests](./03-GettingStarted/08-testing/README.md), [Bereitstellung](./03-GettingStarted/09-deployment/README.md), [praktische Implementierung](./04-PracticalImplementation/README.md), [bewährte Methoden](./08-BestPractices/README.md)und [Fallstudien](./09-CaseStudy/README.md).
5. **Weiterführendes:** Wähle aus den übrigen [fortgeschrittenen Themen](./05-AdvancedTopics/README.md), [Beiträgen aus der Community](./06-CommunityContributions/README.md), [Lektionen zur frühen Einführung](./07-LessonsfromEarlyAdoption/README.md), [dem Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [Datenbank-Labs](./11-MCPServerHandsOnLabs/README.md)und [Tools](./12-tooling/README.md). Entdecke optional [fortgeschrittene Servernutzung](./03-GettingStarted/10-advanced/README.md), [MRTR-Elizitierung](./05-AdvancedTopics/mcp-protocol-features/README.md)und [MCP-Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Vollständiger Lehrplan

Die Zeitangaben sind ungefähre Planungswerte, keine gemessenen Zeiträume, und schließen Einrichtung, Downloads und Cloudbereitstellung aus. Die Indizes dienen der Navigation und sind keine zusätzlichen Lektionen mit Zeitangabe. **Anfänger** setzt keine MCP-Erfahrung voraus; **Fortgeschrittene** setzen voraus, dass du ein lokales Tool erstellen kannst; **Experten** setzen voraus, dass du ein solches Tool absichern und testen kannst. Jede verlinkte Lektion nennt ihre eigenen Voraussetzungen.

| Modul | Thema | Beschreibung | Link | Niveau | Geschätzte Dauer |
|--------|-------|-------------|------|-------|----------------|
| 00 | Einführung in MCP | Überblick über das Model Context Protocol und seine Bedeutung für KI-Pipelines | [Mehr erfahren](./00-Introduction/README.md) | Anfänger | 20–40 Min. |
| 0.1 | MCP-Glossar | Allgemein verständliche Definitionen von Hosts, Clients, Servern, Discovery, Autorisierung und weiteren zentralen Begriffen | [Glossar](./00-Introduction/glossary.md) | Anfänger | Nachschlagewerk |
| 01 | Kernkonzepte erklärt | Ausführliche Erläuterung der zentralen MCP-Konzepte | [Mehr erfahren](./01-CoreConcepts/README.md) | Anfänger | 20–40 Min. |
| 1.1 | Änderungen in MCP (2026-07-28) | Zustandsloses Protokoll, Extensions-Framework und Funktionsveraltung in der aktuellen Spezifikation | [Leitfaden](./01-CoreConcepts/mcp-2026-07-28.md) | Anfänger | 20–40 Min. |
| 02 | Sicherheit in MCP | Sicherheitsbedrohungen und bewährte Methoden; Checklisten für Unternehmen sind optional | [Mehr erfahren](./02-Security/README.md) | Anfänger | 20–40 Min. |
| 2.1 | CIMD- und DCR-Autorisierung | Vergleich der bevorzugten CIMD-Registrierung mit dem veralteten DCR-Fallback anhand eines geschützten MCP-Servers | [Beispiel](./02-Security/samples/cimd-dcr-auth/README.md) | Experten | 60–120 Min. |
| 03 | Erste Schritte mit MCP | Einrichtung der Umgebung, einfache Server/Clients, Integration | [Mehr erfahren](./03-GettingStarted/README.md) | Anfänger | Navigation |
| 3.1 | Erster Server | Erstelle deinen ersten MCP-Server | [Leitfaden](./03-GettingStarted/01-first-server/README.md) | Anfänger | 45–90 Min. |
| 3.2 | Erster Client | Entwickle einen einfachen MCP-Client | [Leitfaden](./03-GettingStarted/02-client/README.md) | Anfänger | 45–90 Min. |
| 3.3 | Client mit LLM | Integriere große Sprachmodelle | [Leitfaden](./03-GettingStarted/03-llm-client/README.md) | Anfänger | 45–90 Min. |
| 3.4 | VS-Code-Integration | Verwende MCP-Server in VS Code | [Leitfaden](./03-GettingStarted/04-vscode/README.md) | Anfänger | 45–90 Min. |
| 3.5 | stdio-Server | Erstelle Server mit dem stdio-Transport | [Leitfaden](./03-GettingStarted/05-stdio-server/README.md) | Anfänger | 45–90 Min. |
| 3.6 | HTTP-Streaming | Implementiere HTTP-Streaming in MCP | [Leitfaden](./03-GettingStarted/06-http-streaming/README.md) | Anfänger | 45–90 Min. |
| 3.7 | Microsoft Foundry Toolkit | Verwende das Microsoft Foundry Toolkit mit MCP | [Leitfaden](./03-GettingStarted/07-aitk/README.md) | Anfänger | 45–90 Min. |
| 3.8 | Tests | Teste deine MCP-Serverimplementierung | [Leitfaden](./03-GettingStarted/08-testing/README.md) | Fortgeschrittene | 45–90 Min. |
| 3.9 | Bereitstellung | Stelle MCP-Server in einer Produktionsumgebung bereit | [Leitfaden](./03-GettingStarted/09-deployment/README.md) | Fortgeschrittene | 60–120 Min. |
| 3.10 | Fortgeschrittene Servernutzung | Nutze fortgeschrittene Server für erweiterte Funktionen und eine verbesserte Architektur | [Leitfaden](./03-GettingStarted/10-advanced/README.md) | Experten | 60–120 Min. |
| 3.11 | Einfache Authentifizierung | Ein Kapitel, das dir Authentifizierung von Grund auf und RBAC näherbringt | [Leitfaden](./03-GettingStarted/11-simple-auth/README.md) | Fortgeschrittene | 60–120 Min. |
| 3.12 | MCP-Hosts | Konfiguriere Claude Desktop, Cursor, Cline und andere MCP-Hosts | [Leitfaden](./03-GettingStarted/12-mcp-hosts/README.md) | Anfänger | 45–90 Min. |
| 3.13 | MCP Inspector | Debugge und teste MCP-Server mit dem Inspector-Tool | [Leitfaden](./03-GettingStarted/13-mcp-inspector/README.md) | Anfänger | 30–45 Min. |
| 3.14 | Einen Benutzer oder ein Modell fragen (verschoben) | Für alte Lesezeichen beibehalten: Einen Benutzer in 3.18 fragen, ein Modell in 5.6 oder 3.3 fragen | [Wie geht es weiter?](./03-GettingStarted/14-sampling/README.md) | Nachschlagewerk | 5 Min. |
| 3.15 | MCP-Apps | Erstelle MCP-Apps | [Leitfaden](./03-GettingStarted/15-mcp-apps/README.md) | Experten | 60–120 Min. |
| 3.16 | Was ist Foundry Toolbox? | **Optional – Cloud erforderlich.** Führe die Tools in einer Microsoft-Foundry-Toolbox mit MCP Inspector und Python auf; Azure erforderlich (kostenpflichtige Ressourcen) | [Leitfaden](./03-GettingStarted/16-foundry-toolbox/README.md) | Fortgeschrittene | 30–45 Min. |
| 3.17 | Zustandslose Anfragen und explizite Handles | Discovery, Metadaten, an Aufrufer gebundene Körbe und zwei Replikate hinter Round-Robin-Routing; Python, TypeScript, C#, außerdem Java- und Rust-Portierungen des zentralen Austauschs | [Leitfaden](./03-GettingStarted/17-stateless-core/README.md) | Mittelstufe | 45–60 Min. |
| 3.18 | Benutzereingaben über mehrere Roundtrips | Elicitation, explizite Zustimmung, geschützter Fortsetzungszustand und sichere Wiederholungsversuche; der URL-Modus fragt im Browser nach, ohne Anmeldedaten offenzulegen; Python, TypeScript, C#, außerdem ein Java-Client mit Parität für den URL-Modus | [Leitfaden](./03-GettingStarted/18-multi-round-trip/README.md) | Mittelstufe | 45–60 Min. |
| 3.19 | Abonnements und Änderungsereignisse | Änderungen verfolgen, bestätigen, filtern, nach einem abgebrochenen Stream erneut lauschen und Wiederholungsversuche mit einem Operationsschlüssel deduplizieren; Python | [Leitfaden](./03-GettingStarted/19-subscriptions/README.md) | Mittelstufe | 30–45 Min. |
| 3.20 | Einen November-Peer migrieren | Alte und neue Peers prüfen, nur wenn zulässig auf eine Alternative ausweichen und niemals bei einem Autorisierungsfehler, und anhand eines Wire-Traces nachweisen, welche Revision ausgeführt wurde; Python-Lab mit Migrationskarten für Python, TypeScript, C#, Java und Rust | [Leitfaden](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Fortgeschritten | 60–75 Min. |
| 04 | Praktische Implementierung | SDKs, Debugging, Tests, wiederverwendbare Prompt-Vorlagen | [Mehr erfahren](./04-PracticalImplementation/README.md) | Mittelstufe | 60–120 Min. |
| 4.1 | Seitennummerierung | Große Ergebnismengen mit cursorbasierter Seitennummerierung verarbeiten | [Leitfaden](./04-PracticalImplementation/pagination/README.md) | Mittelstufe | 45–90 Min. |
| 4.2 | Caching | Einen Katalog zwischenspeichern, ohne Daten verschiedener Mandanten gemeinsam zu nutzen: `ttlMs`, `cacheScope`, private Caches je Autorisierungskontext und Invalidierung bei Änderungen | [Leitfaden](./04-PracticalImplementation/caching/README.md) | Mittelstufe | 30–45 Min. |
| 05 | Erweiterte MCP-Themen | Multimodale KI, Skalierung, Einsatz in Unternehmen | [Mehr erfahren](./05-AdvancedTopics/README.md) | Fortgeschritten | Navigation |
| 5.1 | Azure-Integration | MCP-Integration mit Azure | [Leitfaden](./05-AdvancedTopics/mcp-integration/README.md) | Fortgeschritten | 60–120 Min. |
| 5.2 | Multimodalität | Arbeiten mit mehreren Modalitäten | [Leitfaden](./05-AdvancedTopics/mcp-multi-modality/README.md) | Fortgeschritten | 60–120 Min. |
| 5.3 | OAuth2-Demo | OAuth2-Authentifizierung implementieren | [Leitfaden](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Mittelstufe | 60–120 Min. |
| 5.4 | Expliziter Kontext | Argumente, Ressourcen-URIs und vom Server ausgestellte Handles verwenden; das alte Roots-Feature ist in MCP veraltet `2026-07-28` | [Leitfaden](./05-AdvancedTopics/mcp-root-contexts/README.md) | Fortgeschritten | 60–120 Min. |
| 5.5 | Routing | MCP-Routingstrategien | [Leitfaden](./05-AdvancedTopics/mcp-routing/README.md) | Fortgeschritten | 60–120 Min. |
| 5.6 | Ein Modell direkt aufrufen | Direkt mit einem Modellanbieter generieren, mit Kostenlimits und separater Zustimmung; das alte Sampling-Feature ist in MCP veraltet `2026-07-28` | [Leitfaden](./05-AdvancedTopics/mcp-sampling/README.md) | Fortgeschritten | 60–120 Min. |
| 5.7 | Skalierung | MCP-Implementierungen skalieren | [Leitfaden](./05-AdvancedTopics/mcp-scaling/README.md) | Fortgeschritten | 60–120 Min. |
| 5.8 | Sicherheit | Erweiterte Sicherheitsaspekte | [Leitfaden](./05-AdvancedTopics/mcp-security/README.md) | Fortgeschritten | 60–120 Min. |
| 5.9 | Websuche | Websuchfunktionen implementieren | [Leitfaden](./05-AdvancedTopics/web-search-mcp/README.md) | Fortgeschritten | 60–120 Min. |
| 5.10 | Echtzeit-Streaming | Echtzeit-Streaming-Funktionen erstellen | [Leitfaden](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Fortgeschritten | 60–120 Min. |
| 5.11 | Echtzeitsuche | Echtzeitsuche implementieren | [Leitfaden](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Fortgeschritten | 60–120 Min. |
| 5.12 | Entra ID-Authentifizierung | Authentifizierung mit Microsoft Entra ID | [Leitfaden](./05-AdvancedTopics/mcp-security-entra/README.md) | Mittelstufe | 60–120 Min. |
| 5.13 | Foundry-Integration | Mit Microsoft Foundry integrieren | [Leitfaden](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Fortgeschritten | 60–120 Min. |
| 5.14 | Kontextentwicklung | Techniken für eine effektive Kontextentwicklung | [Leitfaden](./05-AdvancedTopics/mcp-contextengineering/README.md) | Fortgeschritten | 60–120 Min. |
| 5.15 | Benutzerdefinierter MCP-Transport | Implementierungen benutzerdefinierter Transporte | [Leitfaden](./05-AdvancedTopics/mcp-transport/README.md) | Fortgeschritten | 60–120 Min. |
| 5.16 | Protokollfunktionen | Fortschrittsbenachrichtigungen, Abbruch, Ressourcenvorlagen | [Leitfaden](./05-AdvancedTopics/mcp-protocol-features/README.md) | Fortgeschritten | 60–120 Min. |
| 5.17 | Konfrontatives Multi-Agenten-Schlussfolgern | Zwei Agenten vertreten mithilfe gemeinsamer MCP-Tools gegensätzliche Positionen; ein Bewertungsagent beurteilt sie | [Leitfaden](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Fortgeschritten | 60–120 Min. |
| 5.18 | Gehosteter Agent mit Foundry Toolbox | **Optional – Cloud erforderlich.** Gehosteter Agent in Python oder .NET, der eine Foundry Toolbox verwendet, mit einer Genehmigungsprüfung auf Aufruferseite, Versionsfixierung und Toolsuche; Azure erforderlich (kostenpflichtige Ressourcen) | [Leitfaden](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Fortgeschritten | 60–90 Min. |
| 5.19 | Beta-Erweiterungen | **Wahlfach.** Skills, Server Cards und Events nach Lebenszyklusphase vergleichen; ein lokales Events-Fixture im Poll-Modus ausführen | [Leitfaden](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Fortgeschritten | 45–60 Min. |
| 5.20 | Tasks-Erweiterung | Eine Aufgabe zurückgeben, kein Versprechen: aktivieren, abfragen, Eingaben bereitstellen, abbrechen und nach einem Neustart fortsetzen (Beta-Erweiterung); Python, C# | [Leitfaden](./05-AdvancedTopics/mcp-tasks/README.md) | Fortgeschritten | 60–75 Min. |
| 5.21 | Gateway-Richtlinie | Die Anfrage autorisieren, die ein Gateway tatsächlich weiterleitet: Routing und `Mcp-Param-*` Header mit dem Body abgleichen, anhand des Tokens autorisieren, Berechtigungsbereiche erweitern, W3C-Trace-Kontext weitergeben und verlorene Schreibvorgänge sicher wiederholen; Python, TypeScript; optionale APIM-Richtlinie | [Leitfaden](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Fortgeschritten | 75–90 Min. |
| 5.22 | Unternehmensauthentifizierung (Wahlfach) | Wer hat dieses Token ausgestellt und für wen? Benutzerdelegierung und Clientanmeldedaten vergleichen (M2M) sowie den Enterprise-Managed Authorization ID-JAG-Austausch nach Aussteller und Zielgruppe, ausschließlich mit lokalen Ausstellern; Python, TypeScript | [Leitfaden](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Fortgeschritten | 60–90 Min. |
| 06 | Community-Beiträge | So kannst du zum MCP-Ökosystem beitragen | [Leitfaden](./06-CommunityContributions/README.md) | Mittelstufe | 20–40 Min. |
| 6.1 | Discovery ist nicht dasselbe wie Vertrauen | Einen Registrierungseintrag validieren, Tooldefinitionen fixieren und Discovery von Berechtigungen getrennt halten | [Leitfaden](./06-CommunityContributions/discover-vs-trust/README.md) | Mittelstufe | 45–60 Min. |
| 07 | Erkenntnisse aus der frühen Einführung | Praxisberichte aus Implementierungen | [Leitfaden](./07-LessonsfromEarlyAdoption/README.md) | Mittelstufe | 20–40 Min. |
| 7.1 | Microsoft MCP-Server | Beispiele für Microsoft MCP-Server erkunden | [Leitfaden](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Mittelstufe | 20–40 Min. |
| 08 | MCP-Best Practices | Leistung, Fehlertoleranz, Resilienz | [Leitfaden](./08-BestPractices/README.md) | Mittelstufe | 20–40 Min. |
| 8.1 | Sidecars für Zuverlässigkeit | Muster für Zuverlässigkeit erkunden | [Leitfaden](./08-BestPractices/reliability-sidecars/README.md) | Mittelstufe | 60–120 Min. |
| 8.2 | Tooldesign | Tools so gestalten, dass ein Modell sie auswählen und ein Client ihnen vertrauen kann: strukturierte Ergebnisse, Schemaeinschränkungen, fixierte Definitionen | [Leitfaden](./08-BestPractices/tool-design/README.md) | Mittelstufe | 60–90 Min. |
| 09 | MCP-Fallstudien | Praktische Implementierungsbeispiele | [Leitfaden](./09-CaseStudy/README.md) | Mittelstufe | 20–40 Min. |
| 9.1 | MCP-Fallstudie zur Dokumentation | Ein Szenario mit einem Dokumentationsserver erkunden | [Leitfaden](./09-CaseStudy/docs-mcp/README.md) | Mittelstufe | 45–90 Min. |
| 10 | Praxisworkshop | Einen MCP-Server mit dem Microsoft Foundry Toolkit erstellen | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Mittelstufe | Navigation |
| 10.1 | Modelle und Agenten | Modelle und Agenten erkunden | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Mittelstufe | 45–90 Min. |
| 10.2 | Browser-Agent | Einen Browser-Agenten verbinden | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Mittelstufe | 45–90 Min. |
| 10.3 | Wetterserver | Einen Wetterserver erstellen | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Mittelstufe | 45–90 Min. |
| 10.4 | Entwicklungsworkflow | Einen Git- und Editor-Workflow automatisieren | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Mittelstufe | 45–90 Min. |
| 11 | Datenbankintegration mit MCP-Servern | Umfassender Lernpfad mit 13 praktischen Labs zur PostgreSQL-Integration | [Labs](./11-MCPServerHandsOnLabs/README.md) | Fortgeschritten | Navigation |
| 11.1 | Einführung | Überblick über MCP mit Datenbankintegration und Anwendungsfall für Einzelhandelsanalysen | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.2 | Kernarchitektur | MCP-Serverarchitektur, Datenbankebenen und Sicherheitsmuster verstehen | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.3 | Sicherheit und Mandantenfähigkeit | Row Level Security, Authentifizierung und mandantenübergreifender Datenzugriff | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.4 | Umgebung einrichten | Entwicklungsumgebung, Docker und Azure-Ressourcen einrichten | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.5 | Datenbankdesign | PostgreSQL einrichten, Einzelhandelsschema entwerfen und Beispieldaten erstellen | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.6 | MCP-Serverimplementierung | Einen Server mit Datenbankintegration erstellen | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.7 | Toolentwicklung | Datenbankabfragetools und Schema-Introspektion erstellen | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.8 | Semantische Suche | Vektoreinbettungen mit Azure OpenAI und pgvector implementieren | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.9 | Testen und Debugging | Teststrategien, Debugging-Tools und Validierungsansätze | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.10 | VS Code-Integration | VS Code-MCP-Integration und die Nutzung des KI-Chats konfigurieren | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.11 | Bereitstellungsstrategien | Docker-Bereitstellung, Azure Container Apps und Skalierungsaspekte | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.11a | Zwei echte Replikate | **Wahlfach.** Denselben Aufruf auf zwei Replikatprozessen mit gemeinsamem Speicher ausführen, einen Prozess neu starten, sicher erneut versuchen und Traces korrelieren; optionale Azure-Vorlage mit Budgetbegrenzung | [Leitfaden](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Fortgeschritten | 45–60 Min. |
| 11.12 | Überwachung | Application Insights, Protokollierung, Leistungsüberwachung | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 11.13 | Best Practices | Leistungsoptimierung, Sicherheitsverstärkung und Tipps für den Produktivbetrieb | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Fortgeschritten | jeweils 45–90 Min. |
| 12 | Tools | MCP-Server mit Hostanwendungen verbinden | [Leitfaden](./12-tooling/README.md) | Mittelstufe | 20–40 Min. |
| 12.1 | Copilot-App | MCP-Server in der Copilot-App verwenden | [Leitfaden](./12-tooling/01-copilot-app/README.md) | Mittelstufe | 45–90 Min. |

## Beispielcodeprojekte

Wähle zunächst ein Rechnerbeispiel aus und erkunde anschließend die praktischen Implementierungen.

### Einfache MCP-Rechnerbeispiele

| Sprache | Beschreibung | Link |
|----------|-------------|------|
| C# | MCP-Serverbeispiel | [Code anzeigen](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-Rechner | [Code anzeigen](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-Demo | [Code ansehen](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-Server | [Code ansehen](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-Beispiel | [Code ansehen](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-Beispiel | [Code ansehen](./03-GettingStarted/samples/rust/README.md) |

### Fortgeschrittene MCP-Implementierungen

| Sprache | Beschreibung | Link |
|----------|-------------|------|
| C# | Fortgeschrittenes Beispiel | [Code ansehen](./04-PracticalImplementation/samples/csharp/README.md) |
| Java mit Spring | Container-App-Beispiel | [Code ansehen](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Fortgeschrittenes Beispiel | [Code ansehen](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Komplexe Implementierung | [Code ansehen](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Container-Beispiel | [Code ansehen](./04-PracticalImplementation/samples/typescript/README.md) |

## Wichtige Grundlagen

MCP ist ein Protokoll: ein gemeinsamer Satz von Regeln für den Informationsaustausch. Ein MCP **Host** ist eine Anwendung, die Interaktionen mit einem Modell verwaltet und für jeden MCP **Client** für jeden MCP **Server** , mit dem sie verbunden ist, erstellt. Jeder Client kommuniziert mit genau einem Server. Server stellen Funktionen wie Tools, Ressourcen und Prompts bereit. Das Modell selbst ist nicht der MCP-Client.

## Hilfe und Ressourcen

- Verwende den [Lernleitfaden](./study_guide.md) für eine visuelle Übersicht und empfohlene Lernpfade, das [Glossar](./00-Introduction/glossary.md) für unbekannte Begriffe und das [Änderungsprotokoll](./changelog.md) für Aktualisierungen des Lehrplans.
- Tritt dem [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) bei, um über MCP zu diskutieren, oder besuche das [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) für Produktfeedback und Fehlermeldungen.
- Entdecke die [MCP-Dokumentation](https://modelcontextprotocol.io/) und die [MCP-Community](https://modelcontextprotocol.io/community/communication).

### Mehrsprachige Unterstützung

#### Übersetzungen gepflegt mit [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengalisch](../bn/README.md) | [Bulgarisch](../bg/README.md) | [Burmesisch (Myanmarisch)](../my/README.md) | [Chinesisch (Vereinfacht)](../zh-CN/README.md) | [Chinesisch (Traditionell, Hongkong)](../zh-HK/README.md) | [Chinesisch (Traditionell, Macau)](../zh-MO/README.md) | [Chinesisch (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tschechisch](../cs/README.md) | [Dänisch](../da/README.md) | [Niederländisch](../nl/README.md) | [Estnisch](../et/README.md) | [Finnisch](../fi/README.md) | [Französisch](../fr/README.md) | [Deutsch](./README.md) | [Griechisch](../el/README.md) | [Hebräisch](../he/README.md) | [Hindi](../hi/README.md) | [Ungarisch](../hu/README.md) | [Indonesisch](../id/README.md) | [Italienisch](../it/README.md) | [Japanisch](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanisch](../ko/README.md) | [Litauisch](../lt/README.md) | [Malaiisch](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerianisches Pidgin](../pcm/README.md) | [Norwegisch](../no/README.md) | [Persisch (Farsi)](../fa/README.md) | [Polnisch](../pl/README.md) | [Portugiesisch (Brasilien)](../pt-BR/README.md) | [Portugiesisch (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänisch](../ro/README.md) | [Russisch](../ru/README.md) | [Serbisch (Kyrillisch)](../sr/README.md) | [Slowakisch](../sk/README.md) | [Slowenisch](../sl/README.md) | [Spanisch](../es/README.md) | [Swahili](../sw/README.md) | [Schwedisch](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändisch](../th/README.md) | [Türkisch](../tr/README.md) | [Ukrainisch](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisch](../vi/README.md)

> **Lieber lokal klonen??**
>
> Dieses Repository enthält Übersetzungen in mehr als 50 Sprachen, wodurch sich die Downloadgröße erheblich erhöht. Um ohne Übersetzungen zu klonen, verwende Sparse Checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Damit erhältst du alles, was du zum Absolvieren des Kurses brauchst – und der Download ist deutlich schneller.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Beitrag zur Lerngemeinschaft

Dieser Lehrplan wird durch Beiträge von Lernenden wie dir noch besser! Ob du einen Tippfehler korrigierst, eine klarere Erklärung vorschlägst oder ein neues Beispiel hinzufügst – deine Beiträge helfen anderen Anfängern beim Erfolg.

Vielen Dank an den Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) für die Bereitstellung von Codebeispielen.

Der Beitragsprozess ist einladend und unterstützend gestaltet. Für die meisten Beiträge ist eine Contributor License Agreement erforderlich (CLA), aber die automatisierten Tools führen dich reibungslos durch den Prozess.

## 📜 Open-Source-Lernen

Dieser gesamte Lehrplan ist unter der MIT- [LIZENZ](../../LICENSE)verfügbar. Das bedeutet, du kannst ihn frei verwenden, ändern und weitergeben. So unterstützen wir unsere Mission, MCP-Wissen Entwicklern überall zugänglich zu machen.
## 🤝 Richtlinien für Beiträge

Dieses Projekt begrüßt Beiträge und Vorschläge. Für die meisten Beiträge musst du einer
Contributor License Agreement (CLA) zustimmen, in der du erklärst, dass du das Recht hast und uns tatsächlich das Recht einräumst,
deinen Beitrag zu verwenden. Weitere Informationen findest du unter <https://cla.opensource.microsoft.com>.

Wenn du einen Pull Request einreichst, prüft ein CLA-Bot automatisch, ob du
eine CLA bereitstellen musst, und versieht den PR entsprechend (z. B. mit einer Statusprüfung oder einem Kommentar). Folge einfach den Anweisungen
des Bots. Dies musst du in allen Repositories, die unsere CLA verwenden, nur einmal tun.

Dieses Projekt hat den [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
übernommen. Weitere Informationen findest du in den [FAQ zum Code of Conduct](https://opensource.microsoft.com/codeofconduct/faq/) oder wende dich an
den Kontakt [opencode@microsoft.com](mailto:opencode@microsoft.com) wenn du weitere Fragen oder Anmerkungen hast.

---

*Bereit, deine MCP-Reise zu beginnen? Starte mit [Modul 00 – Einführung in MCP](./00-Introduction/README.md) und mache deine ersten Schritte in der Welt der Entwicklung mit dem Model Context Protocol!*



## 🎒 Weitere Kurse
Unser Team entwickelt weitere Kurse! Sieh sie dir an:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j für Anfänger](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js für Anfänger](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain für Anfänger](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD für Anfänger](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge-KI für Anfänger](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP für Anfänger](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![KI-Agenten für Anfänger](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Reihe zu generativer KI
[![Generative KI für Anfänger](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative KI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative KI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative KI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundlagen
[![Maschinelles Lernen für Anfänger](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Data Science für Anfänger](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![KI für Anfänger](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersicherheit für Anfänger](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webentwicklung für Anfänger](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT für Anfänger](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-Entwicklung für Anfänger](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-Reihe
[![Copilot für KI-gestütztes Programmieren im Team](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot für C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-Abenteuer](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->