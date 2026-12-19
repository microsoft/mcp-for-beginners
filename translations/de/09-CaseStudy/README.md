# MCP in der Praxis: Fallstudien aus der realen Welt

[![MCP in der Praxis: Fallstudien aus der realen Welt](../../../translated_images/de/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

Das Model Context Protocol (MCP) verändert die Art und Weise, wie KI-Anwendungen mit Daten, Tools und Diensten interagieren. Dieser Abschnitt stellt Fallstudien aus der Praxis vor, die konkrete Anwendungen von MCP in verschiedenen Unternehmensszenarien veranschaulichen.

## Übersicht

Dieser Abschnitt zeigt konkrete Beispiele für MCP-Implementierungen und beleuchtet, wie Unternehmen dieses Protokoll nutzen, um komplexe geschäftliche Herausforderungen zu bewältigen. Anhand dieser Fallstudien erhalten Sie Einblicke in die Vielseitigkeit, Skalierbarkeit und den praktischen Nutzen von MCP in realen Szenarien.

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Externe Server unterstützen möglicherweise eine andere Revision. Prüfen Sie ihre Kompatibilität
bevor Sie eine Verbindung herstellen. Das lokale Dokumentationsbeispiel unterstützt die Zielrevision.

## Ihr Weg durch die Fallstudien

Nach [Modul 8](../08-BestPractices/README.md), beginnen Sie mit dem
[Fallbeispiel zur Dokumentation](./docs-mcp/README.md): Für die Offline-Übung benötigen Sie Python,
aber kein Cloud-Konto. Wählen Sie danach eine Fallstudie aus, die Sie interessiert. Bei den übrigen Fallstudien
geht es hauptsächlich um Designuntersuchungen; für ihre optionalen Live-Workflows sind
externe Dienste erforderlich, für die Kosten anfallen können.

| Fallstudie | Was Sie üben werden | Niveau und Dauer |
|---|---|---|
| [Dokumentationsabruf](./docs-mcp/README.md) | Führen Sie einen lokalen Client aus und vergleichen Sie Offline-Ergebnisse mit der Live-Dokumentation. | Mittelstufe, 45–90 Minuten |
| [Reiseagenten](./travelagentsample.md) | Verfolgen Sie eine Anfrage durch eine Anwendung und MCP-Tools. | Mittelstufe, 20–40 Minuten |
| [Azure DevOps und YouTube](./UpdateADOItemsFromYT.md) | Entwerfen Sie ein genehmigtes Update, dessen Revision überprüft wurde. | Mittelstufe, 20–40 Minuten |
| [API Management](./apimsample.md) | Stellen Sie eine REST-Operation als Tool bereit und berücksichtigen Sie Zugriffskontrollen. | Mittelstufe, 20–40 Minuten |
| [Veröffentlichung in sozialen Netzwerken](./publora-social-publishing.md) | Entwerfen Sie Schutzmaßnahmen für ein Tool, das externe Daten verändert. | Mittelstufe, 20–40 Minuten |
| [GitHub-MCP-Verzeichnis](#7-github-mcp-registry--accelerating-agentic-integration) | Bewerten Sie eine Integration, bevor Sie ihr vertrauen. | Mittelstufe, 20–40 Minuten |

Die Zeitangaben schließen Installation, Downloads, Kontoeinrichtung und die Bereitstellung von
Cloud-Ressourcen aus. Das Verzeichnis dient der Navigation und ist keine zusätzliche Lektion mit Zeitvorgabe.
Bearbeiten Sie zunächst die grundlegenden Server- und Client-Übungen in
[Modul 3](../03-GettingStarted/README.md) und sehen Sie sich die
[Sicherheit](../02-Security/README.md)an. Ein MCP- *Host* ist die Anwendung, die
über einen MCP-Client mit einem Server kommuniziert; ein *Tool* ist eine Operation, die ein
Server bereitstellt. Eine Auffrischung finden Sie unter [Grundlegende Konzepte](../01-CoreConcepts/README.md) .

## Wichtige Lernziele

Durch die Untersuchung dieser Fallstudien werden Sie:

- verstehen, wie MCP zur Lösung bestimmter Geschäftsprobleme eingesetzt werden kann
- verschiedene Integrationsmuster und Architekturansätze kennenlernen
- Best Practices für die Implementierung von MCP in Unternehmensumgebungen erkennen
- Einblicke in Herausforderungen und Lösungen bei Implementierungen in der Praxis gewinnen
- Möglichkeiten erkennen, ähnliche Muster in Ihren eigenen Projekten anzuwenden

## Ausgewählte Fallstudien

### 1. [Azure AI Travel Agents – Referenzimplementierung](./travelagentsample.md)

Verfolgen Sie eine Reiseanfrage durch einen Anwendungsorchestrator und unabhängig
gehostete MCP-Tools. Der Orchestrator koordiniert Agenten; MCP stellt die
Client-Server-Grenze für Tools bereit.

### 2. [Azure DevOps-Arbeitselemente anhand von YouTube-Daten aktualisieren](./UpdateADOItemsFromYT.md)

Planen Sie ein genehmigtes Update eines Azure-DevOps-Arbeitselements anhand der Aufrufzahl
eines YouTube-Videos. Prüfen Sie vor jedem Schreibvorgang die Quelle, die Anzahl, den Zeitstempel und die Revision des Arbeitselements.

### 3. [Dokumentation in Echtzeit mit MCP abrufen](./docs-mcp/README.md)

Führen Sie einen Python-Client mit einem lokalen, kuratierten Dokumentationsserver aus. Optional können Sie
das Ergebnis mit einer Live-Suche in Microsoft Learn vergleichen, die ausdrücklich
den Legacy-Kompatibilitätsmodus verwendet.

### 4. [Interaktiver Lernplan-Generator mit MCP](./docs-mcp/README.md)

Geben Sie in derselben Dokumentationsfallstudie ein Thema und eine Dauer ein, um aus Suchergebnissen
wöchentliche Abschnitte zu erstellen. Die Ausgabe ist weder eine von einem LLM generierte Antwort noch ein
verifizierter Lehrplan zur Zertifizierungsvorbereitung.

### 5. [Dokumentation im Editor mit einem MCP-Server in VS Code](./docs-mcp/README.md)

Dieselbe Dokumentationsfallstudie bietet eine optionale Anleitung für VS Code. Konfigurieren Sie
den Remote-Server, fordern Sie eine schreibgeschützte Suche an und überprüfen Sie die Quellen.

### 6. [Erstellung eines APIM-MCP-Servers](./apimsample.md)

Wählen Sie eine API-Operation aus, die als Tool bereitgestellt werden soll, und berücksichtigen Sie Zugriffskontrollen.
Bei einer optionalen Anleitung kommt Azure API Management zum Einsatz, (APIM), wodurch Kosten entstehen können.

### 7. [GitHub-MCP-Registry – Agentenintegration beschleunigen](https://github.com/mcp)

Das GitHub-MCP-Verzeichnis hilft Ihnen, Serverintegrationen zu finden.

#### Übersicht
Server verbinden Anwendungen mit externen Tools und Daten. Ein Verzeichnis kann
Ihnen helfen, passende Kandidaten zu finden; es bestätigt weder deren Sicherheit noch deren Kompatibilität.

#### Problemstellung
Server unterscheiden sich hinsichtlich Herausgeber, Berechtigungen, Qualität und unterstützter Protokollversion.
Eine unbekannte Integration muss geprüft werden, bevor Sie eine Verbindung herstellen.

#### Lösungsarchitektur
Prüfen Sie den Eintrag sowie die Quelle und die Einrichtungsanweisungen des Herausgebers. Überprüfen Sie
vor dem Herstellen der Verbindung die angeforderten Berechtigungen und die Kompatibilität mit Ihrem Client.

#### Mögliche Vorteile
Einträge können das Auffinden von Konfigurationsdetails erleichtern. Sie sind
Ausgangspunkte für die Bewertung, keine Empfehlungen.

#### Strategischer Nutzen
Halten Sie die geprüfte Version und die geprüften Berechtigungen fest, damit eine andere Person
die Bewertung wiederholen kann.

#### Ausprobieren: Einen Eintrag bewerten

Öffnen Sie das [GitHub-MCP-Verzeichnis](https://github.com/mcp), wählen Sie einen Eintrag aus
und notieren Sie dessen Herausgeber, Quellrepository, angeforderte Berechtigungen und
dokumentierte Protokollversion. Installieren Sie für diese Übung nichts. Falls eine dieser
Angaben fehlt, kennzeichnen Sie sie als unbekannt und prüfen Sie vor dem Herstellen einer Verbindung
die Dokumentation des Herausgebers. Ein Verzeichniseintrag dient dem Auffinden, ist aber kein
Beleg dafür, dass ein Server sicher ist oder eine bestimmte Protokollrevision unterstützt.

### 8. [Veröffentlichungen in sozialen Netzwerken durch einen Agenten](./publora-social-publishing.md)

Diese Fallstudie untersucht einen **entfernten MCP-Server mit Schreibzugriff** – also einen Server, dessen Tools
externe Aktionen ausführen können – am Beispiel der Veröffentlichung in sozialen Netzwerken. Sie
befasst sich mit einem Entwurf, menschlicher Freigabe und der Planung eines Veröffentlichungszeitpunkts, ohne einen echten Beitrag zu erfordern.

Berücksichtigen Sie Autorisierung, menschliche Freigabe, sichere Wiederholungsversuche und isolierte Tests.
Tool-Annotationen sind Hinweise, keine Durchsetzung von Berechtigungen.

## Fazit

Diese Fallstudien zeigen verschiedene Einsatzmöglichkeiten von MCP: Dokumentation lesen,
vorhandene APIs anbinden und Arbeiten koordinieren, bei denen externe Daten verändert werden können. Nutzen Sie die
Muster als Ausgangspunkte, nicht als Zertifizierung der Produktionsreife.
Überprüfen Sie die ausgewählte Protokollrevision, das SDK, das Verhalten des Anbieters und die Autorisierung
in der Umgebung, in der Sie die jeweilige Integration ausführen möchten.

## Zusätzliche Ressourcen

- [GitHub-Repository der Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure-DevOps-MCP-Tool](https://github.com/microsoft/azure-devops-mcp)
- [Playwright-MCP-Tool](https://github.com/microsoft/playwright-mcp)
- [Microsoft-Docs-MCP-Server](https://github.com/MicrosoftDocs/mcp)
- [GitHub-MCP-Registry – Agentenintegration beschleunigen](https://github.com/mcp)
- [MCP-Beispiele aus der Community](https://github.com/microsoft/mcp)

## Überprüfen Sie Ihr Verständnis

Wählen Sie eine Fallstudie aus und erklären Sie, welche Anwendung die Arbeit koordiniert, welche
Operation ein MCP-Tool ist und welche Berechtigung dieses Tool benötigt. Im
Dokumentationsbeispiel etwa ruft der Python-Client ein schreibgeschütztes Suchtool auf; der
Server koordiniert keinen Lernplan.

## Wie geht es weiter?

- Zurück: [Modul 8: Best Practices](../08-BestPractices/README.md)
- Starten: [Dokumentationsabruf](./docs-mcp/README.md)
- Nach den Fallstudien: [Modul 5: Fortgeschrittene Themen](../05-AdvancedTopics/README.md)
- Optionales späteres Labor: [Modul 10: KI-Workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->