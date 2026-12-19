# MCP-Lernleitfaden für Einsteiger

Durchlaufe fünf Phasen: MCP verstehen, erstellen, absichern und anwenden
deine eigene Integration. Beginne mit der [Haupt-README](./README.md), nutze die Lektionen-
karte unten zur Planung deines Lernens und halte das
[Glossar](./00-Introduction/glossary.md) für unbekannte Begriffe bereit.

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die Spezifikation und die verlinkten Einstiegsstellen des Lehrplans wurden am
3. Dezember 2026 geprüft. Die Zielversion einer Lektion garantiert nicht, dass jeder
externe Host oder Dienst sie unterstützt. Beachte die Kompatibilitätshinweise der jeweiligen Lektion.

## Wähle deinen Lernpfad

- **Neu bei MCP:** Beginne mit [Verstehen](#stage-1-understand), und schließe anschließend
  [Erstellen](#stage-2-build), [Absichern](#stage-3-secure)und
  [Anwenden](#stage-4-apply) ab, bevor du ein Thema unter [Vertiefung](#stage-5-go-further) auswählst.
- **Optionaler Schnellpfad:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Geschätzte Dauer: 180–345 Minuten (etwa 3–6 Stunden), ohne Einrichtungszeit.** Dieser Pfad
  überspringt die Lektionen zum Erstellen. Kehre vor [Phase 2](#stage-2-build) zu ihnen zurück, bevor du dich auf LLM-Clients, Host-Integrationen oder Remote-Transporte
  verlässt.
- **Du hast bereits einen lokalen Server erstellt:** Überprüfe die Meilensteine unter Verstehen und Erstellen
  und beginne dann mit Absichern. Wähle eine Sprache, nicht jede Implementierung.
- **Lernen ohne Cloud-Zugriff:** Folge den Übungen unter Verstehen und den lokalen
  Server-/Client-Übungen unter Erstellen. Die Übungen zu Modellanbietern, Identitätsanbietern und
  Bereitstellung haben eigene Voraussetzungen. Richte keine Dienste ein,
  nur um den Lehrplan zu lesen.

## Vor dem Start

Für Verstehen sind weder MCP-Erfahrung noch ein Cloud-Konto erforderlich. Für Erstellen solltest du
Dateien bearbeiten und in einer unterstützten Sprache Terminalbefehle ausführen können.
Nutze [Erste Schritte](./03-GettingStarted/README.md) , um die
Laufzeitumgebung, den Paketmanager und den Editor für diese Sprache vorzubereiten. Die README-Datei jedes Beispiels enthält die benötigten
Abhängigkeiten und Befehle.

Ein [Host](./00-Introduction/glossary.md#host) verwaltet den Modellzugriff und Berechtigungen;
seine [Clients](./00-Introduction/glossary.md#client) kommunizieren mit
[Servern](./00-Introduction/glossary.md#server). Das Modell kann einen
[Tool-](./00-Introduction/glossary.md#tool) Aufruf vorschlagen, ist aber nicht der MCP-Client.
Beginne mit einem lokalen Rechner, bevor du echte Daten oder Tools mit Schreibzugriff verbindest.

**Die Schwierigkeitsstufen beschreiben die erforderlichen Vorkenntnisse:** Anfänger bedeutet keine vorherige MCP-Erfahrung;
Fortgeschrittene können ein lokales Tool erstellen und untersuchen; Expertinnen und Experten können es
zusätzlich testen und seine Autorisierungsgrenzen erläutern.

**Alle Zeitangaben sind Planungsschätzungen und keine gemessenen Bearbeitungszeiten.** Plane
20–40 Minuten für das Lesen eines Konzepts oder einer Fallstudie, 45–90 Minuten für eine gewöhnliche
praktische Lektion und 60–120 Minuten für eine fortgeschrittene Integration ein. Ausnahmen sind
unten angegeben. Die Zeiten umfassen weder die Installation der Laufzeitumgebung noch Downloads, Cloud-Bereitstellung
oder Fehlerbehebung. Navigationsübersichten und alternative Lösungen in anderen Sprachen
sind keine zusätzlichen zeitlich veranschlagten Lektionen.

## Lernpfad in fünf Phasen

| Phase | Ziel | Du bist bereit für den nächsten Schritt, wenn du ... |
| --- | --- | --- |
| [1. Verstehen](#stage-1-understand) | Das Protokoll und seine Grenzen erklären | Host, Client, Server, Tool, Ressource und Prompt unterscheiden. |
| [2. Erstellen](#stage-2-build) | Einen lokalen Server und Client ausführen und untersuchen | Ein Tool aufrufen, seine Argumente und sein Ergebnis untersuchen und den Transport erklären. |
| [3. Absichern](#stage-3-secure) | Den Zugriff schützen, bevor du eine Integration teilst | Authentifizierung und Autorisierung unterscheiden und einen nicht autorisierten Vorgang ablehnen. |
| [4. Anwenden](#stage-4-apply) | Die Integration in einem realen Szenario testen und nutzen | Einen erfolgreichen Test vorführen, einen Fehler erklären und die Bereitstellungskontrollen begründen. |
| [5. Vertiefung](#stage-5-go-further) | Eine Spezialisierung wählen oder einen Beitrag leisten | Einen ausgewählten Lernpfad abschließen und seine Annahmen und Einschränkungen dokumentieren. |

Jede Lektion hat unten genau eine **Hauptphase** . Die Ordnernummern bleiben unverändert:
Die Lernreihenfolge entspricht nicht einfach der Verzeichnisreihenfolge. Zu unterstützenden Beispielen und Lösungen gehörende
README-Dateien zählen zur Phase ihrer übergeordneten Lektion. Referenzmaterial und
Glossar können in jeder Phase erneut herangezogen werden.

## Phase 1: Verstehen

**Voraussetzungen:** Keine MCP-Erfahrung. **Niveau:** Anfänger.
Lies die Lektionen in dieser Reihenfolge. Nutze das Glossar als Nachschlagewerk, nicht zum Auswendiglernen.

| Reihenfolge | Lektion | Geschätzte Dauer |
| --- | --- | --- |
| 1 | [00 Einführung](./00-Introduction/README.md) | 20–40 Min. |
| 2 | [01 Grundlegende Konzepte](./01-CoreConcepts/README.md) | 20–40 Min. |
| 3 | [Die Spezifikation 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 Min. |

**Meilenstein:** Beschreibe, wie ein Host mithilfe eines Clients einen Server aufruft, und nenne jeweils
ein Beispiel für eine [Ressource](./00-Introduction/glossary.md#resource),
[Prompt](./00-Introduction/glossary.md#prompt), und ein Tool. Erkläre, warum eine Tool-
Beschreibung keine Berechtigung zur Ausführung erteilt. Weiter mit Erstellen.

## Phase 2: Erstellen

**Voraussetzungen:** Meilenstein unter Verstehen und eine konfigurierte Programmierumgebung.
**Niveau:** Anfänger. Beginne mit der
[Einrichtung der Umgebung](./03-GettingStarted/README.md)und folge dann der Kernreihenfolge.
Der LLM-Client benötigt die in der entsprechenden Lektion beschriebene Anbieterkonfiguration;
hinterlege keine Zugangsdaten in Quelldateien.

| Reihenfolge | Lektion | Geschätzte Dauer |
| --- | --- | --- |
| 1 | [03.01 Dein erster Server](./03-GettingStarted/01-first-server/README.md) | 45–90 Min. |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45–90 Min. |
| 3 | [03.03 Client mit einem LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 Min. |
| 4 | [03.04 VS-Code-Integration](./03-GettingStarted/04-vscode/README.md) | 45–90 Min. |
| 5 | [03.05 stdio-Transport](./03-GettingStarted/05-stdio-server/README.md) | 45–90 Min. |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 Min. |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 Min. |
| Optional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 Min. |
| Optional | [03.12 MCP-Hosts konfigurieren](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 Min. |
| Optional – Cloud erforderlich | [03.16 Was ist Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, kostenpflichtige Ressourcen) | 30–45 Min. |

Für 03.02 sind die [vollständigen Client-Beispiele](./03-GettingStarted/02-client/complete_examples.md)
optionales Begleitmaterial und kein zusätzlicher zeitlich veranschlagter Kernschritt.

Die optionalen Lektionen bieten alternative Übungen zu Host-/Tools und sind keine Voraussetzungen
für alle späteren Lektionen. Beachte die dort aufgeführten Anforderungen an Editor und Konto.
Wenn du kein Konto bei einem Modellanbieter hast, bearbeite zuerst die Aufgaben zu lokalem Server,/Client
und Transport und kehre später zur LLM-Übung zurück.

Verwende für Inspector die gepatchte Version 2.18.0 und wähle das moderne Protokoll aus.
Falls deine Registry diese Version nicht enthält, verweist der
[Inspector-Leitfaden](./03-GettingStarted/13-mcp-inspector/README.md) auf eine
aus dem Quellcode erstellte CLI-Alternative. Verwende nicht stattdessen die betroffene Version 2.17.0.

**Meilenstein:** Führe über deinen Client einen Rechneraufruf aus, untersuche das Ergebnis
und erkläre den Unterschied zwischen [stdio](./00-Introduction/glossary.md#stdio) und
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Bearbeite bei Bedarf jetzt die lokalen Prüfungen aus [03.08 Testen](./03-GettingStarted/08-testing/README.md)
, dessen Hauptphase Anwenden ist. Halte Beispiele ohne Authentifizierung lokal
und fahre mit Absichern fort, bevor du sensible Daten verwendest oder einen Server teilst.

## Phase 3: Absichern

**Voraussetzungen:** Meilenstein unter Erstellen. **Niveau:** Für praktische Übungen: Fortgeschrittene;
der Sicherheitsüberblick eignet sich auch für Anfänger. Die ergänzenden Lektüren haben
eigene Schwierigkeitsstufen, die unten angegeben sind.
Lies den Überblick, bevor du deiner Anwendung Zugangsdaten hinzufügst.

| Reihenfolge | Lektion | Geschätzte Dauer |
| --- | --- | --- |
| 1 | [02 Sicherheitsüberblick](./02-Security/README.md) | 20–40 Min. |
| 2 | [03.11 Einfache Authentifizierung](./03-GettingStarted/11-simple-auth/README.md) | 60–120 Min. |
| 3 | [05 OAuth-Autorisierung](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 Min. |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 Min. |

Für die Entra-Übung benötigst du die Mandanten-/Anwendungskonfiguration, die in der zugehörigen
README beschrieben ist. Wenn du keinen Zugriff darauf hast, lies das Design ohne Bereitstellung durch.
Eine einfache Authentifizierung oder eine eigenständige
[JWT-](./00-Introduction/glossary.md#json-web-token-jwt) Demonstration ist kein Ersatz
für den MCP-HTTP-Autorisierungsablauf.

Nutze diese ergänzenden Lektüren bei Bedarf; sie gehören alle zur Phase Absichern. Checklisten für Unternehmen
sind optionale Referenzen und keine Voraussetzungen für einen ersten lokalen Server.

| Lektüre oder Übung | Niveau | Geschätzte Dauer |
| --- | --- | --- |
| [Bewährte Sicherheitspraktiken](./02-Security/mcp-security-best-practices.md) | Fortgeschrittene bis Experten | 30 Min. |
| [Sicherheitskontrollen](./02-Security/mcp-security-controls.md) | Experten | 40 Min. |
| [Kurzübersicht zu bewährten Praktiken](./02-Security/mcp-best-practices.md) | Fortgeschrittene | 30 Min. |
| [Konzepte von Azure Content Safety](./02-Security/azure-content-safety.md) | Anfänger bis Fortgeschrittene | 20 Min. |
| [Implementierung von Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (Designreferenz) | Fortgeschrittene | 20 Min. |
| [Vergleich von CIMD und veraltetem DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Experten | 60–120 Min. |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) beschreibt
Client-Metadaten; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
ist die veraltete Alternative zur Registrierung.

**Meilenstein:** Erkläre den Unterschied zwischen [Authentifizierung](./00-Introduction/glossary.md#authentication)
und [Autorisierung](./00-Introduction/glossary.md#authorization), gib an,
für welchen Dienst ein Zugriffstoken bestimmt ist, und zeige in deiner lokalen Übung die Ablehnung einer
nicht autorisierten Anfrage. Die Lektionen zu OAuth und Entra sind hier eingeordnet,
obwohl sie in Modul 05 gespeichert sind. Wiederhole sie vor der Lektion zur
Bereitstellung und allen Integrationen der Phase Vertiefung, die eine Identität erfordern.

## Phase 4: Anwenden

**Voraussetzungen:** Meilenstein unter Absichern. **Niveau:** Fortgeschrittene.
Kehre für Tests und Bereitstellung zu Modul 03 zurück und wende diese Fähigkeiten anschließend in
Modul 04 an. Sieh dir die Zuverlässigkeit in Modul 08 an und wähle eine Fallstudie aus Modul 09.
Für die Bereitstellung gelten die plattformspezifischen Voraussetzungen der jeweiligen Lektion; dabei
können Kosten anfallen. Ein Bereitstellungsdesign belegt nicht, dass eine Umgebung einsatzbereit ist.

| Reihenfolge | Lektion | Geschätzte Dauer |
| --- | --- | --- |
| 1 | [03.08 Testen](./03-GettingStarted/08-testing/README.md) | 45–90 Min. |
| 2 | [03.09 Bereitstellung](./03-GettingStarted/09-deployment/README.md) | 60–120 Min. |
| 3 | [04 Praktische Implementierung](./04-PracticalImplementation/README.md) | 60–120 Min. |
| 4 | [04 Paginierung](./04-PracticalImplementation/pagination/README.md) | 45–90 Min. |
| Optionale Übung | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30–45 Min. |
| 5 | [08 Bewährte Praktiken](./08-BestPractices/README.md) | 20–40 Min. |
| Optionale Übung | [08 Sidecars für Zuverlässigkeit](./08-BestPractices/reliability-sidecars/README.md) | 60–120 Min. |
| Optionale Übung | [08 Tooldesign](./08-BestPractices/tool-design/README.md) | 60–90 Min. |
| 6 | [09 Überblick über Fallstudien](./09-CaseStudy/README.md) | 20–40 Min. |

Wähle nach den Kernübungen eine Fallstudie aus. Es handelt sich um Alternativen; du musst
nicht jeden erwähnten Dienst bereitstellen:

| Fallstudie | Geschätzte Dauer |
| --- | --- |
| [Reisebüros](./09-CaseStudy/travelagentsample.md) | 20–40 Min. |
| [Azure DevOps und YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 Min. |
| [Dokumentationsabruf, Lernpläne und Editor-Integration](./09-CaseStudy/docs-mcp/README.md) | 45–90 Min. |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 Min. |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 Min. |
| [Soziale Veröffentlichungen](./09-CaseStudy/publora-social-publishing.md) | 20–40 Min. |

**Kontrollpunkt:** Führe die Prüfungen für dein ausgewähltes Beispiel aus, erkläre einen erwarteten
Fehler und nenne die Anforderungen an externe Dienste und Berechtigungen.
Bevor du es weitergibst, kehre zu „Sicherheit“ zurück und wiederhole nach Konfigurationsänderungen
die Tests. Fahre mit einem Zweig unter „Weiterführendes“ fort; du musst nicht jeden Zweig abschließen.

## Etappe 5: Weiterführendes

**Einstieg:** Wende den Kontrollpunkt an sowie die unten aufgeführten Voraussetzungen für den jeweiligen Zweig.
Wähle Themen aus, die dein Ziel unterstützen, statt alle erweiterten Lektionen
in der Verzeichnisreihenfolge zu lesen. Der [Index der erweiterten Themen](./05-AdvancedTopics/README.md)
und der [Beispielindex](./05-AdvancedTopics/samples/README.md) verknüpfen die Lektüren mit
ihren Implementierungen. OAuth und Entra bleiben der Etappe „Sicherheit“ zugeordnet.

### Implementierung erweitern

**Niveau:** Fortgeschritten. Verwende deinen getesteten lokalen Server als Ausgangspunkt.
Themen mit Anbieteranbindung erfordern die in jeder Lektion genannten Anmeldedaten und Ressourcen;
die direkte Generierung durch einen Anbieter ist nicht das veraltete MCP-Sampling-Feature.
Wähle für die Übung zur direkten Generierung eine unterstützte Bereitstellung, die
mit der Responses API und den Einstellungen für den Reasoning-Aufwand kompatibel ist. Prüfe die
Voraussetzungen und Kosten der Lektion; für lokale Tests ist kein Cloud-Konto erforderlich.

| Lektion | Zusätzliche Voraussetzung oder Schwerpunkt | Geschätzte Dauer |
| --- | --- | --- |
| [03.10 Erweiterte Servernutzung](./03-GettingStarted/10-advanced/README.md) | Tools, Ressourcen und Prompts | 60–120 Min. |
| [03.14 Einen Benutzer oder ein Modell fragen (verschoben)](./03-GettingStarted/14-sampling/README.md) | Für alte Lesezeichen beibehalten; verweist auf 3.18 (einen Benutzer fragen) und 5.6 oder 3.3 (ein Modell fragen) | 5 Min. |
| [03.15 MCP-Apps](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibler Host mit Apps-Unterstützung | 60–120 Min. |
| [03.16 Was ist Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (optional – Cloud erforderlich) | Azure-Abonnement und ein Foundry-Projekt mit einer Toolbox (kostenpflichtige Ressourcen) | 30–45 Min. |
| [03.17 Zustandslose Anforderungen und explizite Handles](./03-GettingStarted/17-stateless-core/README.md) | Erste Lektionen zu Servern/und Clients; Python, TypeScript oder C# (Java- und Rust-Portierungen decken nur den zentralen Austausch ab); keine Cloud-Abhängigkeit | 45–60 Min. |
| [03.18 Benutzereingaben über mehrere Roundtrips](./03-GettingStarted/18-multi-round-trip/README.md) | Zustandslose Anforderungen; Python, TypeScript oder C#; nicht vertrauliche lokale Eingaben; URL-Modus in Python mit einem Java-Client, der den URL-Modus ebenfalls unterstützt | 45–60 Min. |
| [03.19 Abonnements und Änderungsereignisse](./03-GettingStarted/19-subscriptions/README.md) | Zustandslose Anforderungen und Caching-Lab; nur Python; keine Cloud-Abhängigkeit | 30–45 Min. |
| [03.20 Einen November-Peer migrieren und nachweisen, welches Protokoll ausgeführt wurde](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Zustandslose Anforderungen; Python-Lab mit Migrationskarten für Python, TypeScript, C#, Java und Rust; keine Cloud-Abhängigkeit | 60–75 Min. |
| [05 Azure-Integration](./05-AdvancedTopics/mcp-integration/README.md) | Azure-Konfiguration für Live-Aufgaben | 60–120 Min. |
| [05 Multimodalität](./05-AdvancedTopics/mcp-multi-modality/README.md) | Modell/Unterstützung des Anbieters für ausgewählte Medien | 60–120 Min. |
| [05 Anhang zum OAuth-Bereitstellungsdesign](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (optional) | [Lokale OAuth-Lektion](./05-AdvancedTopics/mcp-oauth2-demo/README.md) und [Fallstudien](./09-CaseStudy/README.md) | 60–120 Min. |
| [05 Expliziter Kontext](./05-AdvancedTopics/mcp-root-contexts/README.md) | Ressourcen-URIs und Autorisierung | 60–120 Min. |
| [05 Routing](./05-AdvancedTopics/mcp-routing/README.md) | Anforderungsverarbeitung und Tool-Schemas | 60–120 Min. |
| [05 Ein Modell direkt aufrufen](./05-AdvancedTopics/mcp-sampling/README.md) | Explizite Konfiguration des Modellanbieters, Kostenlimits und Zustimmung | 60–120 Min. |
| [05 Skalierung](./05-AdvancedTopics/mcp-scaling/README.md) | Lektionen zu Zuverlässigkeit und Bereitstellung anwenden | 60–120 Min. |
| [05 Sicherheitshärtung](./05-AdvancedTopics/mcp-security/README.md) | Zuerst „Sicherheit“ wiederholen | 60–120 Min. |
| [05 Beispiel für ein Websuch-Tool](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-Anmeldedaten für die Live-Suche | 60–120 Min. |
| [05 Echtzeit-Streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP und Abbruch | 60–120 Min. |
| [05 Echtzeitsuche](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Suchablauf und Ergebnisverarbeitung | 60–120 Min. |
| [05 Foundry-Agent-Integration](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-Konfiguration für die Live-Integration | 60–120 Min. |
| [05 Kontextentwicklung](./05-AdvancedTopics/mcp-contextengineering/README.md) | Expliziter Kontext und Tool-Ergebnisse | 60–120 Min. |
| [05 Benutzerdefinierte Transporte](./05-AdvancedTopics/mcp-transport/README.md) | Standardtransporte und JSON-RPC | 60–120 Min. |
| [05 Protokollfunktionen](./05-AdvancedTopics/mcp-protocol-features/README.md) | Erkennung, Metadaten und Fehler | 60–120 Min. |
| [05 Adversariales Multi-Agent-Reasoning](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agent-Orchestrierung und begrenzter Tool-Zugriff | 60–120 Min. |
| [05.18 Gehosteter Agent mit Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (optional – Cloud erforderlich) | Lektion 03.16; Azure-Abonnement, ein Foundry-Projekt mit einer Toolbox und ein bereitgestelltes Modell (kostenpflichtige Ressourcen); nur Python oder .NET | 60–90 Min. |
| [05.19 Beta-Erweiterungen: Skills, Server Cards und Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (Wahlfach) | Protokollfunktionen; nur Python; lokale Events-Fixture im Poll-Modus | 45–60 Min. |
| [05.20 Tasks-Erweiterung: Eine Aufgabe zurückgeben, kein Versprechen](./05-AdvancedTopics/mcp-tasks/README.md) | Protokollfunktionen; Python oder C#; lokaler Task-Speicher | 60–75 Min. |
| [05.21 Gateway-Richtlinie: Die tatsächlich vom Gateway weitergeleitete Anforderung autorisieren](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Zustandslose Anforderungen und OAuth-Grundlagen; Python oder TypeScript; lokaler Issuer; optionale APIM-Richtlinie wird nicht angewendet | 75–90 Min. |
| [05.22 Unternehmensauthentifizierung: Wer hat dieses Token ausgestellt und für wen?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth-Grundlagen und die [Sicherheitslektion](./02-Security/README.md); Python oder TypeScript; nur lokale Issuer, kein Entra- oder Okta-Mandant | 60–90 Min. |

### Von der Community lernen

**Niveau:** Mittelstufe. Bringe eine konkrete Frage oder eine kleine Änderung zur Besprechung mit.
Lies zuerst 06 und dann 07; nutze den Serverleitfaden als Referenz, nicht als Empfehlung
für jede aufgeführte Integration.

| Lektion | Geschätzte Dauer |
| --- | --- |
| [06 Beiträge zur Community](./06-CommunityContributions/README.md) | 20–40 Min. |
| [06 Entdecken bedeutet nicht vertrauen](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 Min. |
| [07 Erkenntnisse aus der frühen Einführung](./07-LessonsfromEarlyAdoption/README.md) | 20–40 Min. |
| [07 Microsoft-Leitfaden für MCP-Server](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 Min. |

### Einen vollständigen Workflow erstellen

**Niveau:** Mittelstufe. Befolge die
[Voraussetzungen für Modul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
für Python, Git, den Editor und die ausgewählten Browser-/Modellübungen.
Schließe diese Labs der Reihe nach ab:

| Lab | Geschätzte Dauer |
| --- | --- |
| [10.1 Modelle und Agents erkunden](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 Min. |
| [10.2 Einen Browser-Agent verbinden](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 Min. |
| [10.3 Einen Wetterserver erstellen](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 Min. |
| [10.4 Einen Entwicklungsworkflow automatisieren](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 Min. |

### Datenbankabruf hinzufügen

**Niveau:** Fortgeschritten. Nutze die
[Übersicht zum Datenbank- und RAG-Lab](./11-MCPServerHandsOnLabs/README.md)
um Offline-Übungen oder eine konfigurierte PostgreSQL-/Arbeit mit Azure auszuwählen.
Lerne [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
und [Embeddings](./00-Introduction/glossary.md#embedding) als Anwendungskonzepte kennen,
nicht als zusätzliche MCP-Primitiven. Folge den Labs der Reihe nach; sie bauen eine Anwendung auf.

| Lab | Geschätzte Dauer |
| --- | --- |
| [11.00 Einführung](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 Min. |
| [11.01 Architektur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 Min. |
| [11.02 Sicherheit](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 Min. |
| [11.03 Einrichtung](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 Min. |
| [11.04 Datenbank](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 Min. |
| [11.05 MCP-Server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 Min. |
| [11.06 Tools](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 Min. |
| [11.07 Semantische Suche](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 Min. |
| [11.08 Tests](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 Min. |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 Min. |
| [11.10 Bereitstellung](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 Min. |
| [11.10 Wahlfach: zwei echte Replikate](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 Min. |
| [11.11 Überwachung](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 Min. |
| [11.12 Bewährte Methoden](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 Min. |

### Einen anderen Host erkunden

**Niveau:** Mittelstufe. Nutze die
[Übersicht zu den Tools](./12-tooling/README.md) und prüfe vor dem Verbinden eines Servers die unterstützte
Protokollrevision und das Berechtigungsmodell des Hosts.

| Lektion | Geschätzte Dauer |
| --- | --- |
| [12.01 MCP in der GitHub-Copilot-App](./12-tooling/01-copilot-app/README.md) | 45–90 Min. |

**Kontrollpunkt:** Erkläre, was dein ausgewählter Zweig hinzufügt, führe die lokale
Übung durch, sofern verfügbar, und unterscheide lokale Fixtures vom Verhalten
live angebundener Anbieter. Kehre bei Änderungen an Transporten,
Anmeldedaten, Datenzugriff oder Nebenwirkungen zu „Tests“ und „Sicherheit“ zurück.

## Weiterlernen

Nutze das [Glossar](./00-Introduction/glossary.md) für Definitionen, die
[offizielle MCP-Dokumentation](https://modelcontextprotocol.io/) für Protokoll-
richtlinien und die [MCP-GitHub-Organisation](https://github.com/modelcontextprotocol)
für die Entwicklung von SDKs und Spezifikationen.

Wenn du eine kleine Verbesserung beitragen möchtest, folge den
[Beiträgen zur Community](./06-CommunityContributions/README.md).
Der Lehrplan enthält sprachspezifische Beispiele, Quellcodeillustrationen und
automatisch generierte Übersetzungen. Nutze die englische Lektion und deren Beispiel-
README als Ausgangspunkt für eine Änderung am Quellcode.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->