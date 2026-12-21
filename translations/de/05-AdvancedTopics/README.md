# Fortgeschrittene Themen in MCP

Diese Lektion zielt auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die Python-Beispiele verwenden **3.13.17** und das offizielle `mcp` SDK **2.3.0**.
Das OAuth-Beispiel verwendet Java **25.0.5.1+2**, Spring AI **2.1.0**, und das MCP-Java
SDK **2.2.0**. Siehe [ausführbare Beispiele](./samples/README.md) für alle Versionsvorgaben der Anbieter
sowie [OAuth-Einrichtung](./mcp-oauth2-demo/README.md) für Maven- und Spring-Boot-Versionen.

[![Fortgeschrittenes MCP: Sichere, skalierbare und multimodale KI-Agenten](../../../translated_images/de/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Wählen Sie das Bild aus, um das Unterrichtsvideo anzusehen.

Entdecken Sie multimodale Integration, Skalierbarkeit, Sicherheit sowie unternehmensweite
Integration in das Model Context Protocol (MCP) Anwendungen.

## Wo dieses Modul einzuordnen ist

Die Modulnummern geben nicht die Reihenfolge an, in der sämtliche Lektionen gelesen werden sollen. Kehren Sie zu diesem
Index an zwei Punkten des geführten Lernpfads zurück:

1. **Phase 3: Autorisierung.** Absolviere [Modul 02: Sicherheit](../02-Security/README.md)
   und [einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md).
   Arbeite dann [OAuth](./mcp-oauth2-demo/README.md) und
   [Microsoft Entra ID](./mcp-security-entra/README.md), der Reihe nach durch. Kehre zurück
   zu [Tests](../03-GettingStarted/08-testing/README.md) und Bereitstellung.
2. **Phase 5: Fortgeschrittene Themen.** Nach [Modul 09](../09-CaseStudy/README.md),
   kehre hierher zurück und wähle die anderen Lektionen passend zu deinen Zielen aus. Beginne mit
   [Integration](./mcp-integration/README.md), oder wähle ein Thema aus der Tabelle.

Die OAuth- und Entra-Lektionen sind auf mittlerem Niveau; die übrigen Lektionen sind fortgeschritten.
Planen Sie etwa **60–120 Minuten pro Lektion**, ohne Einrichtung, Downloads,
und Cloud-Bereitstellung. Der Index dient der Navigation, nicht als zeitlich festgelegte Lektion.

## Übersicht

Nutzen Sie die lokalen Beispiele, um das Protokollverhalten kennenzulernen, und bewerten Sie Identität,
Dienstverfügbarkeit und Kapazität separat, bevor Sie bereitstellen.

Die ausführbaren Lektionen verwenden moderne Erkennung und Metadaten pro Anfrage, ohne einen
Initialisierungshandshake oder eine Protokollsitzung. Veraltete Roots- und Sampling-Beispiele
wurden durch expliziten Kontext und direkte Provider-Aufrufe ersetzt.
Tasks sind eine optionale Erweiterung, kein experimentelles Kernfeature.
Eine Anfrage mit mehreren Roundtrips (MRTR) ermöglicht es einem Server, zusätzliche Eingaben anzufordern, und
der Client kann den Vorgang mit der Antwort erneut versuchen.

## Lernziele

Am Ende dieser Lektion werden Sie in der Lage sein:

- Multimodale Fähigkeiten innerhalb von MCP-Frameworks zu implementieren
- Skalierbare MCP-Architekturen für anspruchsvolle Szenarien zu entwerfen
- Sicherheitsbest Practices anzuwenden, die mit den Sicherheitsprinzipien von MCP übereinstimmen
- MCP mit Unternehmens-KI-Systemen und Frameworks zu integrieren
- Leistung und Zuverlässigkeit in Produktionsumgebungen zu optimieren

## Lektionen und Beispielprojekte

| Link | Titel | Beschreibung |
| ------ | ------- | ------------- |
| [5.1 Integration in Azure](./mcp-integration/README.md) | In Azure integrieren | Erfahren Sie, wie Sie Ihren MCP-Server in Azure integrieren |
| [5.2 Multimodales Beispiel](./mcp-multi-modality/README.md) | MCP-Beispiele für multimodale Inhalte | Beispiele für Audio-, Bild- und multimodale Antworten |
| [5.3 MCP-OAuth2-Beispiel](./mcp-oauth2-demo/README.md) | OAuth2-Demo | Autorisierung für lokale, ressourcengebundene Ressourcen und echte MCP-Tools; die Azure-Bereitstellung erfordert eine separate Konfiguration und Validierung. |
| [5.4 Expliziter Kontext](./mcp-root-contexts/README.md) | Expliziter Kontext | Übergeben Sie Kontext über Argumente, Ressourcen-URIs und autorisierte, vom Server generierte Handles |
| [5.5 Routing](./mcp-routing/README.md) | Routing | Erfahren Sie mehr über verschiedene Routing-Arten |
| [5.6 Ein Modell direkt aufrufen](./mcp-sampling/README.md) | Ein Modell direkt aufrufen | Ersetzen Sie das veraltete Sampling durch begrenzte, explizit konfigurierte Provider-Aufrufe |
| [5.7 Skalierung](./mcp-scaling/README.md) | Skalierung | Erfahren Sie mehr über Skalierung |
| [5.8 Sicherheit](./mcp-security/README.md) | Sicherheit | Sichern Sie Ihren MCP-Server |
| [5.9 Beispiel für die Websuche](./web-search-mcp/README.md) | MCP für die Websuche | Python-MCP-Server und -Client mit SerpAPI für Echtzeit-Web-, Nachrichten- und Produktsuchen sowie Fragen und Antworten. Demonstriert die Orchestrierung mehrerer Tools, die Integration externer APIs und eine robuste Fehlerbehandlung. |
| [5.10 Echtzeit-Streaming](./mcp-realtimestreaming/README.md) | Streaming | Echtzeit-Datenstreaming ist in der heutigen datengesteuerten Welt unverzichtbar geworden, in der Unternehmen und Anwendungen sofortigen Zugriff auf Informationen benötigen, um zeitnah Entscheidungen treffen zu können. |
| [5.11 Echtzeit-Websuche](./mcp-realtimesearch/README.md) | Websuche | Echtzeit-Websuche: Wie MCP die Echtzeit-Websuche durch einen standardisierten Ansatz für das Kontextmanagement über KI-Modelle, Suchmaschinen und Anwendungen hinweg verändert. |
| [5.12 Entra ID-Authentifizierung für Model Context Protocol-Server](./mcp-security-entra/README.md) | Entra ID-Authentifizierung | Microsoft Entra ID bietet eine robuste cloudbasierte Lösung für Identitäts- und Zugriffsverwaltung und trägt dazu bei, dass nur autorisierte Benutzer und Anwendungen mit Ihrem MCP-Server interagieren können. |
| [5.13 Integration von Microsoft Foundry-Agenten](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry-Integration | Erfahren Sie, wie Sie Model Context Protocol-Server in Microsoft Foundry-Agenten integrieren und so leistungsstarke Tool-Orchestrierung und KI-Funktionen für Unternehmen mit standardisierten Verbindungen zu externen Datenquellen ermöglichen. |
| [5.14 Kontextentwicklung](./mcp-contextengineering/README.md) | Kontextentwicklung | Die Zukunftschancen von Techniken zur Kontextentwicklung für MCP-Server, einschließlich Kontextoptimierung, dynamischem Kontextmanagement und Strategien für effektives Prompt Engineering in MCP-Frameworks. |
| [5.15 Benutzerdefinierter MCP-Transport](./mcp-transport/README.md) | Benutzerdefinierter Transport | Erfahren Sie, wie Sie benutzerdefinierte Transportmechanismen für spezielle MCP-Kommunikationsszenarien implementieren. |
| [5.16 Detaillierter Einblick in Protokollfunktionen](./mcp-protocol-features/README.md) | Protokollfunktionen | Beherrschen Sie fortgeschrittene Protokollfunktionen, darunter Fortschrittsbenachrichtigungen, Abbruch von Anforderungen, Ressourcenvorlagen und Muster zur Fehlerbehandlung. |
| [5.17 Adversariales Multi-Agenten-Reasoning](./mcp-adversarial-agents/README.md) | Adversariale Agenten | Nutzen Sie zwei Agenten mit gegensätzlichen Positionen, die sich eine gemeinsame MCP-Tool-Sammlung teilen, um Halluzinationen zu erkennen, Sonderfälle aufzudecken und durch strukturierte Debatten besser kalibrierte Ergebnisse zu erzielen. |
| [5.18 Gehosteter Agent mit Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Optional – Cloud erforderlich.** Erstellen Sie einen gehosteten Python- oder .NET-Agenten, der seine Tools aus einer Microsoft Foundry Toolbox bezieht, fragen Sie den Benutzer vor Tools, die eine Genehmigung erfordern, und legen Sie Toolbox-Versionen fest; nutzen Sie außerdem die Toolsuche. Azure (kostenpflichtige Ressourcen). |
| [5.19 Beta-Erweiterungen](./mcp-beta-extensions/README.md) | Erweiterungen | **Wahlfach.** Vergleichen Sie Skills, Server Cards und Events nach Lebenszyklusphase und Datum und führen Sie anschließend ein lokales Events-Fixture im Poll-Modus aus. Nichts davon ist verpflichtender Kernbestandteil. |
| [5.20 Tasks-Erweiterung: Eine Aufgabe zurückgeben, kein Versprechen](./mcp-tasks/README.md) | Erweiterungen | Vereinbaren Sie die Beta-Tasks-Erweiterung, geben Sie für einen lang laufenden Tool-Aufruf ein dauerhaftes Task-Handle zurück und fragen Sie dann den Status ab; übermitteln Sie Eingaben mit `tasks/update`, brechen Sie ab und setzen Sie nach einem Neustart fort. Tasks bleiben ohne Opt-in ungenutzt. |
| [5.21 Gateway-Richtlinie: Autorisieren Sie die Anforderung, die ein Gateway tatsächlich weiterleitet](./mcp-gateway-policy/README.md) | Gateways | Prüfen Sie Routing und `Mcp-Param-*` Header anhand des Bodys, autorisieren Sie anhand des Tokens, erweitern Sie Scopes schrittweise, übertragen Sie den W3C-Trace-Kontext und wiederholen Sie verlorene Schreibvorgänge sicher. Python und TypeScript, mit einer optionalen APIM-Richtlinie. |
| [5.22 Unternehmensauthentifizierung: Wer hat dieses Token ausgestellt und für wen?](./mcp-enterprise-auth/README.md) | Unternehmensautorisierung (Wahlfach) | Vergleichen Sie Benutzerdelegierung, Client-Anmeldeinformationen und den Enterprise-Managed-Authorization-ID-JAG-Austausch nach Aussteller und Zielgruppe, ausschließlich mit lokalen Ausstellern. Python, TypeScript. |
## Ausführen und validieren

Öffnen Sie für die lokalen Python-Beispiele PowerShell in `05-AdvancedTopics` und
erstellen und aktivieren Sie eine virtuelle Umgebung:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Der Client gibt das ausgewählte Protokoll, Tools, eine Ressource und ein begrenztes
Beobachtungsergebnis aus. Der Testbefehl meldet eine Erfolgs/Fehler-Zusammenfassung. Falls eine
Wenn eine PowerShell-Richtlinie die Aktivierung verhindert, verwende `.\.venv\Scripts\python.exe`
anstelle von `python` in jedem Befehl. Wenn sich eine Abhängigkeit nicht installieren lässt,
überprüfe deine Python-Version und die Paketfehlermeldung, bevor du den Befehl erneut ausführst.

Unter Windows mit Python 3.13.14 liefen der Stdio-Client und das Offline-Notebook beim Discovery-Vorgang in einen Timeout
ohne `PYTHONUNBUFFERED=1`; wenn es wie gezeigt eingestellt wird, konnten
beide ausgeführt werden. Die zugrunde liegende Ursache ist unbekannt, und die Problemumgehung kann sich
mit Python 3.13.17 anders verhalten. Falls die Discovery weiterhin in einen Timeout läuft, verwenden Sie die
In-Process-Queue-Übung und melden Sie den Fehler, statt sie als
erfolgreichen Lauf zu betrachten.

Der [Beispielindex](./samples/README.md) ordnet jeder Lektion ausführbaren Quellcode zu.
Tests verwenden echte offizielle MCP-Clients mit simulierten Cloud-/Anbietergrenzen.
Das [Offline-Notebook](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
benötigt keine Cloud-Zugangsdaten. Für die Agentenintegration verwenden Sie die Python-Bridge
und die Offline-Protokollübung.

**NICHT VERIFIZIERT:** Live-Azure/Foundry, externe Identitätsanbieter, SerpAPI,
und Brokerbereitstellungen wurden hier nicht getestet, da die erforderlichen Ressourcen
und Anmeldedaten nicht verfügbar waren. Die Lastmerkmale wurden nicht gemessen;
messen Sie sie für Ihre Bereitstellung.
Synthetische lokale Daten sind ausdrücklich gekennzeichnet und
dienen niemals als Produktions-Fallback. Lokale HTTP-Beispiele für arithmetische Operationen sind keine abgesicherten Bereitstellungen;
verwenden Sie das OAuth-Beispiel für einen geschützten Transport und prüfen Sie die aktuellen
[Autorisierungs-](./mcp-security/README.md) anforderungen.

## Zusätzliche Referenzen

Für die aktuellsten Informationen zu fortgeschrittenen MCP-Themen verweisen wir auf:

- [MCP-Dokumentation](https://modelcontextprotocol.io/)
- [MCP-Spezifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-Repository](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) Risiken][owasp] -
  Sicherheitsrisiken und Gegenmaßnahmen
- [Sherpa-Sicherheitsworkshop](https://azure-samples.github.io/sherpa/) -
  Praktische Sicherheitsschulung

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Wichtigste Erkenntnisse

- Multimodale MCP-Implementierungen erweitern die KI-Fähigkeiten über die Textverarbeitung hinaus
- Skalieren Sie Unternehmensbereitstellungen mit kontrollierter horizontaler und vertikaler Skalierung
- Umfassende Sicherheitsmaßnahmen schützen Daten und gewährleisten eine angemessene Zugriffskontrolle
- Integrieren Sie Azure OpenAI und Microsoft Foundry über klar definierte Grenzen hinweg
- Optimieren Sie die Architektur und verwalten Sie Ressourcen gezielt

## Übung

Entwerfen Sie eine MCP-Implementierung auf Unternehmensniveau für einen spezifischen Anwendungsfall:

1. Identifizieren Sie multimodale Anforderungen für Ihren Anwendungsfall
2. Skizzieren Sie die Sicherheitskontrollen, die zum Schutz sensibler Daten erforderlich sind
3. Entwerfen Sie eine skalierbare Architektur, die variable Last bewältigen kann
4. Planen Sie Integrationspunkte mit Unternehmens-KI-Systemen
5. Dokumentieren Sie potenzielle Leistungsengpässe und Gegenmaßnahmen

## Zusätzliche Ressourcen

- [Azure OpenAI-Dokumentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry-Dokumentation](https://learn.microsoft.com/azure/foundry/)

---

## Was kommt als Nächstes

Beginnen Sie in Phase 3 mit [OAuth](./mcp-oauth2-demo/README.md). Beginnen Sie in Phase 5,
beginnen Sie mit [Integration](./mcp-integration/README.md) oder verwenden Sie die Lektionstabelle
um ein fortgeschrittenes Thema auszuwählen. Nachdem Sie Ihre ausgewählten Themen abgeschlossen haben, machen Sie anschließend weiter mit
[Community-Beiträgen](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->