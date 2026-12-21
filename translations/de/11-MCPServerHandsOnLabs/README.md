# MCP-Datenbank- und Retrieval-Labs

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieser optionale, fortgeschrittene Lernpfad folgt auf Modul 10 und wendet frühere MCP-Konzepte
auf ein Einzelhandelsszenario an. Erstellen Sie einen schreibgeschützten Analyse-Server für den Einzelhandel mit PostgreSQL,
Sicherheit auf Zeilenebene (RLS), und Produktsuche mit Azure OpenAI in Microsoft
Foundry. Verwenden Sie **CPython 3.13.17**, **mcp 2.3.0**, und optional
**MCP Inspector 2.18.0**.
Die [festgelegten Abhängigkeiten](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) und die
[ausführbare Lösung](./solution/README.md) gehören zu diesem Lehrplan.
Retrieval-unterstützte Generierung (RAG) verwendet abgerufene Daten, um die Antwort eines Modells zu fundieren. Eine Anfrage mit mehreren Roundtrips
Eine Anfrage mit mehreren Roundtrips (MRTR) ermöglicht einem Server, einen Client nach
fehlenden Eingaben zu fragen, bevor ein Vorgang abgeschlossen wird.

## Wählen Sie Ihr nächstes Lab

Diese 13 Labs verwenden eine gemeinsame Anwendung; es handelt sich nicht um separate Server. Planen Sie
45–90 Minuten pro Lab ein, ohne Setup, Downloads und Bereitstellung von Cloud-Ressourcen.
Die frühen Labs erläutern den Entwurf; spätere Labs bauen auf dem Setup und der Datenbankarbeit auf.
Die Übungen zu Cloud und Host sind optional und erfordern zusätzliche Dienste.
Dieses Lehrbeispiel ist keine Produktionszertifizierung.

| Lektion | Schwerpunkt | Quelle oder Übung |
| --- | --- | --- |
| [00 Einführung](./00-Introduction/README.md) | MCP-Vorteile, Anforderungen im Einzelhandel, Architektur, Unternehmensmuster, Technologien | Geschäftsgrundlage und Vertrauensgrenzen |
| [01 Architektur](./01-Architecture/README.md) | Ebenen, Mandantenfähigkeit, Pooling, Ressourcenlebensdauer, Fehler und Kompromisse | `server.py`, `retail.py`, `schema.sql` |
| [02 Sicherheit](./02-Security/README.md) | RLS, Azure-Identität, Autorisierung, Audit, Tests und Reaktion auf Bedrohungen | Principal-Prüfungen, transaktionslokaler Kontext, aktuelles HTTP-Autorisierungsdesign |
| [03 Setup](./03-Setup/README.md) | Tools, Azure-Bereitstellung, Container, Konnektivität, Problembehandlung, Workflow | Zuerst Offline-Setup; optionale, vom Betreiber kontrollierte Dienste |
| [04 Datenbank](./04-Database/README.md) | Einzelhandelsschema, pgvector, RLS, synthetische Daten, Leistung, Sicherung und Wiederherstellung | `schema.sql`, `seed.sql`, Überprüfung der realen Datenbank |
| [05 Server](./05-MCP-Server/README.md) | SDK-Server, Pooling, Introspektion, Abfrageausführung, Kontext, Zustand, lokale Tests | Offizielle `MCPServer`, Erkennung, Komposition mit stdio |
| [06 Tools](./06-Tools/README.md) | Validierung, sichere Abfragen, Introspektion, Analysen, Fehler, Optimierung | Fünf weitergeleitete Tools und MRTR-Store-Auswahl |
| [07 Suche](./07-Semantic-Search/README.md) | Einbettungen, pgvector, semantische/hybride Suche, Optimierung, Empfehlungen | Provider-Adapter, Datenaufnahme, Ranking und Empfehlungstools |
| [08 Tests](./08-Testing/README.md) | Unit-/und Integrationstests, Debugging, realistische Last, Monitoring, CI | Offline-SDK-/Wire-Tests sowie optionaler Live-RLS-Test |
| [09 VS Code](./09-VS-Code/README.md) | Host-Einstellungen, Chat, Debugging, Prompts, Arbeitsbereich und mehrere Server | Aktuelle stdio-Konfiguration und explizite Anfrageargumente |
| [10 Bereitstellung](./10-Deployment/README.md) | Mehrstufiger Container, Container Apps, Netzwerk, PostgreSQL-HA, CI/und CD, Skalierung, Monitoring | Stdio-Container und zugangsbeschränkte Übung zur Remote-Bereitstellung; Wahlfach [Übung mit zwei Replikaten](./10-Deployment/two-replicas/README.md) |
| [11 Monitoring](./11-Monitoring/README.md) | Application Insights, Protokolle, Metriken, Warnungen, Dashboards, Runbooks | Lokale Telemetrie und optionale Übungen zur Cloud-Beobachtbarkeit |
| [12 Best Practices](./12-Best-Practices/README.md) | Leistung, Absicherung, Skalierung, Betrieb, Kosten, Community | Messbares Abschlussprojekt und Abnahmekriterien für die Produktion |

## Hier beginnen

**Vorheriger Lernpfad:** [Modul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Wenn Sie bereits vergleichbare Erfahrung mit dem Betrieb eines MCP-Servers und -Clients haben,
fahren Sie mit dieser optionalen Stufe fort. Kenntnisse in Python, im Umgang mit einem Terminal, grundlegendes
SQL und Umgebungsvariablen sind hilfreich.
Lesen Sie [die Einführung](./00-Introduction/README.md), und bearbeiten Sie dann die Labs
der Reihe nach. Beginnen Sie mit [Offline-Tests](./solution/README.md#run-without-external-services)
bevor Sie etwas bereitstellen. Python und Downloads von Abhängigkeiten sind erforderlich;
Azure, PostgreSQL, Docker und VS Code werden für Offline-Tests nicht benötigt.

Die App stellt benannte, parametrisierte Leseoperationen bereit, anstatt uneingeschränkt vom Modell erstelltes SQL auszuführen.
Die Lektion zu sicheren Abfragen behandelt dennoch Introspektion und
Analysen, ohne einen SQL-Schlüsselwortfilter als Sicherheitsgrenze darzustellen.
Die Store-Auswahl erfolgt explizit bei jedem Aufruf; fehlt eine Auswahl, wird eine
Anfrage mit mehreren Roundtrips (MRTR)verwendet, nicht der Verbindungsstatus.

## Die passenden Prüfungen auswählen

Offline-Tests prüfen das **tatsächliche offizielle SDK,**, Erkennung, JSON-RPC über stdio,
erforderliche `resultType`, Ablehnung von Versionen, alle fünf Tools, MRTR, Argument
validierung, Betreiberprotokollierung über stderr und injizierte Datenbank-/Provider-Grenzen.
Sie **beweisen nicht** die PostgreSQL-RLS-Funktion, die Qualität des pgvector-Rankings, die Azure-Identität,
die Verfügbarkeit der Foundry-Bereitstellung, die Interoperabilität mit VS Code, Container-Builds
oder die Azure-Infrastruktur.

Der Live-Datenbanktest wird nur ausgeführt, wenn `TEST_DATABASE_URL` eine bereits
bereitgestellte, mit Testdaten versehene, entbehrliche Labordatenbank angibt. Ohne diese Einstellung
überspringt pytest den Live-Test; verwenden Sie eine echte Datenbank, um RLS zu prüfen. Der standardmäßige Testbefehl
stellt keine Cloud-Ressourcen bereit, startet Docker nicht und verursacht keine Cloud-Kosten.

## Offizielle Referenzen

- [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python-SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Best Practices für Sicherheit](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-Community](https://modelcontextprotocol.io/community/communication)

Fahren Sie nach dem Abschlussprojekt mit [Modul 12 fort.](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->