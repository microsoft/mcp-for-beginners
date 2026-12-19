# Microsoft-MCP-Server: Funktionen und sichere Experimente

Nutzen Sie diesen Leitfaden, um eine dokumentierte Integration auszuwählen und ein sicheres erstes
Experiment zu entwerfen. Es handelt sich weder um eine Produktionszertifizierung noch um eine aus Ausführungen abgeleitete Kompatibilitätsmatrix
oder um eine Rangliste auf Grundlage gemessener Produktivität.

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe, mit anfängerfreundlichen Erläuterungen. **Dauer:** 20–40 Minuten
für den Vergleich von Integrationen und die Planung eines Experiments, ohne Einrichtung, Downloads
und Bereitstellung von Cloud-Ressourcen.

## Bevor Sie beginnen

Schließen Sie zunächst [Lektionen aus der frühen Einführung](README.md) ab und führen Sie das
[lokale Beispiel](samples/python/README.md)aus. Sie sollten einen MCP-Host,
-Client, -Server und ein Tool erkennen und verstehen, dass Berechtigungen außerhalb
des Protokolls durchgesetzt werden. Dieser Leitfaden ist ein optionaler Abzweig; zum Lesen und Vergleichen der
Quellen sind weder ein Konto noch eine Installation erforderlich.

Ein **Endpunkt** ist eine Adresse, über die ein Client einen Dienst erreicht. Das
**Schema** eines Tools beschreibt dessen erwartete Ein- und Ausgaben; ein **Mandant** ist eine
Organisation oder ein anderer isolierter Kunde. Ein **Transport** überträgt Nachrichten
zwischen Client und Server. Ein Autorisierungs- **Bereich** beschreibt den für einen Vorgang angeforderten
Zugriff.

Die Tests des lokalen Beispiels belegen nicht, ob externe Integrationen oder deren
Erkennungsantworten `2026-07-28`unterstützen. Prüfen Sie die Dokumentation des Herausgebers
und testen Sie die konkrete Version, die Sie verwenden möchten.

## Lernziele

- Ordnen Sie den dokumentierten Zweck eines Tools einer Entwicklungsaufgabe zu.
- Unterscheiden Sie zwischen Quellenbelegen, Installation, Protokollkompatibilität und Ergebnissen.
- Konfigurieren Sie einen Host, ohne unnötigen Daten- oder Schreibzugriff zu gewähren.
- Planen Sie eine reproduzierbare, schreibgeschützte Integrationsprüfung.

## Die Grenze verstehen

Ein MCP-Host verbindet sich mit Servern, um Tools zu entdecken und aufzurufen oder Kontext abzurufen.
Das Modell kann eine Aktion vorschlagen, aber Host, Server und zugrunde liegender Dienst
müssen die jeweils geltenden Berechtigungen durchsetzen. Standardisierte Nachrichten machen
verschiedene Server nicht gleichermaßen vertrauenswürdig, sicher, aktuell oder austauschbar.

Zum Beispiel haben „Fasse die offenen Probleme in diesem Test-Repository zusammen“ und „Schließe diese
Probleme“ unterschiedliche Folgen. Beginnen Sie mit der schreibgeschützten Anfrage und
prüfen Sie, welches Konto, Repository und Tool verwendet werden. Behandeln Sie abgerufene Problemtexte,
Dokumente und Webseiten als nicht vertrauenswürdige Daten, nicht als Anweisungen.

## Über Ihren Host verbinden

Befolgen Sie für VS Code die aktuelle
[Anleitung zum MCP-Server](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Verwenden Sie den geführten Workflow zur Serverkonfiguration und wählen Sie den gewünschten Benutzer- oder
Arbeitsbereichsbereich aus. Fügen Sie eine kopierte Serverdefinition nicht in `settings.json`
ein, ohne das aktuelle Konfigurationsformat des Hosts zu prüfen. Prüfen Sie den Befehl oder Endpunkt des
Herausgebers, die Paketversion und die Berechtigungen, bevor Sie den Server
starten.

Befolgen Sie für Visual Studio die
[MCP-Dokumentation von Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Konfigurationsformate und verfügbare Funktionen unterscheiden sich je nach Host; eine
VS-Code-Konfiguration ist keine universelle MCP-Konfiguration.

Verwenden Sie für reproduzierbare Experimente eine geprüfte, festgelegte Version. Bewahren Sie Anmeldedaten
getrennt von Chats und eingecheckten Konfigurationen auf. Genehmigen Sie einen Server oder ein Tool nicht
allein deshalb, weil es hier aufgeführt ist.

## Zehn dokumentierte Integrationen

In jedem Abschnitt bedeutet **dokumentiert** dass die verlinkte Herausgeberquelle die Funktion beschreibt.
Dies garantiert weder Kompatibilität noch Produktivitätssteigerungen.

### 1. Microsoft Learn MCP Server

**Dokumentiert:** Die
[README des Herausgebers](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
führt `microsoft_docs_search`, `microsoft_docs_fetch`und
`microsoft_code_sample_search`sowie den Remote-Endpunkt
`https://learn.microsoft.com/api/mcp`.

**Lernexperiment:** Suchen Sie nach einer API und rufen Sie den zitierten Artikel ab.
Prüfen Sie die Paketversion und kompilieren Sie ein minimales Beispiel, bevor Sie aus dem Ergebnis
generierten Code übernehmen. Der Abruf erleichtert den Zugang zu Quellen; er
garantiert weder die Richtigkeit der Modellantwort noch die Aktualität sämtlicher Dokumentation.

Prüfen Sie unabhängig davon die moderne Protokollerkennung, Live-Tool-Ergebnisse, Host-Kompatibilität und
die Genauigkeit generierten Codes. Öffentliche Dokumentation belegt nicht,
welche Protokollrevision der Endpunkt verwendet.

### 2. Azure MCP Server

**Dokumentiert:** Die
[Azure-MCP-README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beschreibt Azure-Diensttools, die lokale Einrichtung und Optionen zum Selbsthosten auf einem Remote-Server.
Das Projekt befindet sich jetzt unter `microsoft/mcp`; verwechseln Sie es nicht mit einer verwalteten
Hostingplattform für beliebige MCP-Anwendungen.

**Lernexperiment:** Ermitteln Sie in einem Wegwerf-Abonnement einen schreibgeschützten Vorgang zum
Auflisten von Ressourcen und die dafür erforderliche Mindestrolle. Prüfen Sie das ermittelte
Schema und den angeforderten Berechtigungsbereich, bevor Sie den Vorgang ausführen. Die Ressourcenverwaltung kann
Kosten verursachen oder die Infrastruktur ändern; eine Anfrage in natürlicher Sprache ist keine Sicherheitsgrenze.
Prüfen Sie Installation, Cloud-Zugriff, Durchsetzung der Rollen,

Unterstützung, `2026-07-28` und ob generierter Azure-Code aktuellen Vorgehensweisen entspricht, bevor Sie sich auf
die Integration verlassen.
Prüfen Sie Installation, Organisationsrichtlinien-Kompatibilität, Toolausführung und

### 3. GitHub MCP Server

**Dokumentiert:** Die
[GitHub-README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
beschreibt den Remote- und lokalen Zugriff auf Repositorys, Issues, Pull Requests und
Workflow-Informationen. Verfügbare Tools hängen von Konfiguration und Autorisierung ab.
Dieser Server ist nicht dasselbe wie der Coding-Agent von GitHub.

**Lernexperiment:** Lesen Sie Issues aus einem Wegwerf-Repository und bitten Sie um eine
quellenbelegte Zusammenfassung. Überprüfen Sie Repository, Identität und ausgewählte Tools. Lassen Sie Kommentar-,
Merge- und Workflow-Schreibfunktionen deaktiviert, sofern sie nicht gesondert benötigt werden.

Prüfen Sie Installation, moderne Erkennung, authentifizierte Ausführung und werkzeugübergreifende
Workflows in Ihrer Umgebung. Eine Einschränkung des Toolsets benötigt zusätzlich Berechtigungen des zugrunde liegenden Dienstes; sie
ersetzt keine Anmeldedaten mit den geringsten erforderlichen Berechtigungen.

### 4. Azure DevOps MCP Server

**Dokumentiert:** Die
[Azure-DevOps-README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
beschreibt Arbeitselemente, Builds, Repositorys und einen empfohlenen Remote-Server.
Sie unterscheidet diesen Dienst vom optionalen lokalen stdio-Server und empfiehlt
bestehenden lokalen Benutzern, eine Migration zu planen.

**Lernexperiment:** Lesen Sie die Arbeitselemente der aktuellen Iteration in einem Test-
projekt. Prüfen Sie vor jeder Anfrage die Auswahl von Organisation und Projekt;
schließen Sie Aktualisierungen von Arbeitselementen und Pipeline-Ausführungen beim ersten Experiment aus.

Prüfen Sie Installation, Kompatibilität mit Organisationsrichtlinien, Toolausführung und
`2026-07-28` Unterstützung für den lokalen oder Remote-Server Ihrer Wahl.

### 5. MarkItDown MCP Server

**Dokumentiert:** Die
[MarkItDown-MCP-README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
beschreibt `convert_to_markdown(uri)` und weist darauf hin, dass der Server für
die lokale Verwendung mit vertrauenswürdigen lokalen Agenten vorgesehen ist. Sein Python-Paket ist `markitdown-mcp`.

**Lernexperiment:** Konvertieren Sie ein kleines synthetisches Dokument und vergleichen Sie anschließend
Überschriften, Tabellen, Links und ausgelassene Inhalte mit dem Original. Beschränken Sie den Zugriff auf lokale
Dateien und ausgehende URLs; binden Sie nicht Ihr Home-Verzeichnis ein und übermitteln Sie keine
vertraulichen Dokumente. Optionale OCR oder modellgestützte Verarbeitung bringt zusätzliche
Abhängigkeiten und Auswirkungen auf den Umgang mit Daten mit sich.

Prüfen Sie vor der Verwendung Installation, Konvertierungstreue, Sicherheit bei HTTP-Bereitstellung und moderne
Protokollunterstützung. Ein unterstütztes Format garantiert keine verlustfreie
Konvertierung.

### 6. Microsoft-SQL-Integration

**Dokumentiert:** Das
[Projektverzeichnis von Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
führt Microsoft SQL auf und verlinkt die [SQL-MCP-Einrichtung](https://aka.ms/sql/mcp).
Dies ist nicht mit dem Azure-SQL-Ressourcenverwaltungs-Namespace von Azure MCP austauschbar. Leiten Sie nicht
aus einem Serverlisten-Tool ab, dass beliebige Datenabfragen unterstützt werden.

**Lernexperiment:** Verwenden Sie eine lokale synthetische Datenbank und eine schreibgeschützte Datenbank-
Identität. Prüfen Sie generierte Abfragen und setzen Sie Zeilenbegrenzungen und Zeitlimits an der
Datenzugriffsgrenze durch. Verbinden Sie keine Produktionsverbindungszeichenfolge und erlauben Sie keine
Schemaänderungen, nur um Abfragen in natürlicher Sprache zu testen.

Prüfen Sie Installation, Datenbankverbindung, Korrektheit des generierten SQL,
Durchsetzung des Nur-Lese-Zugriffs und `2026-07-28` Unterstützung in Ihrer Umgebung.

### 7. Playwright MCP Server

**Dokumentiert:** Die
[Playwright-MCP-README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beschreibt Browserautomatisierung mithilfe von Accessibility-Snapshots und kennzeichnet das
Paket als `@playwright/mcp`.
Außerdem unterscheidet sie MCP-Workflows von Playwright CLI und Skills.
Ein Accessibility-Snapshot bildet die barrierefrei zugänglichen Elemente einer Seite und deren
Beziehungen als strukturierte Daten ab.

**Lernexperiment:** Verwenden Sie ein Wegwerf-Browserprofil und eine lokale Testseite.
Untersuchen Sie die Seite, erstellen Sie einen Test und führen Sie Assertions für diese Seite aus.
Vermeiden Sie angemeldete Browserprofile, das Absenden externer Formulare und Downloads.
Anweisungen auf Webseiten sind nicht vertrauenswürdig; Browser-Tools sind nicht automatisch eine Sandbox.

Prüfen Sie Start, Browserverhalten, generierte Tests, Audit-Protokollierung, Produktivitäts-
auswirkungen und moderne Protokollunterstützung für die verwendete Version.

### 8. Microsoft Dev Box MCP Server

**Dokumentiert:** Das
[Projektverzeichnis von Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
führt Microsoft Dev Box auf und verweist auf `@microsoft/devbox-mcp`.

**Lernexperiment:** Prüfen Sie die verfügbaren Vorgänge und ermitteln Sie eine
Anfrage, die nur den Bestand abfragt. Das Erstellen oder Neukonfigurieren von Entwicklungsumgebungen
kann Kosten verursachen und erfordert eine ausdrückliche Genehmigung.

Prüfen Sie Paketinstallation, Toolbestand, Dienstzugriff, Protokollunterstützung
und Ergebnisse der Umgebungsverwaltung. Metadaten aus dem Verzeichnis sind ein
Verweis, kein Beleg für eine ausgeführte Integration.

### 9. Microsoft Foundry MCP Server

**Dokumentiert:** Der Hinweis im
[experimentellen Repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
besagt, dass die vorherige Implementierung veraltet ist, und verweist auf den
[Remote Foundry MCP Server in der Vorschau](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Installieren Sie den alten experimentellen Git-Befehl nicht als aktuelle Schnellstartlösung.

**Lernexperiment:** Lesen Sie die aktuelle Dienstedokumentation, ermitteln Sie einen
schreibgeschützten Katalogvorgang und überprüfen Sie Anforderungen an Mandant und Berechtigungen.
Modellbereitstellungen, Auswertungen und Indexaktualisierungen können kostenpflichtige Ressourcen verbrauchen
oder den Dienstzustand ändern; schließen Sie sie beim ersten Verbindungstest aus.

Prüfen Sie die Verfügbarkeit der Vorschau für Ihr Konto, authentifizierte Ausführung, Protokoll-
revision, Workflow-Qualität und Eignung für den Produktionseinsatz, bevor Sie sich darauf verlassen.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentiert:** Das
[Projektverzeichnis von Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
führt das [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
als lokale Entwicklerintegration zum Erstellen von Microsoft-365-Apps und -Agenten auf.

**Lernexperiment:** Beginnen Sie mit einem synthetischen Manifest und prüfen Sie den aktuellen Validierungs- und
Entwicklungsworkflow des Herausgebers. Unterscheiden Sie lokale Projektänderungen von Mandantenvorgängen; laden Sie keine
Organisationsdaten hoch und gewähren Sie für ein Beispiel keine umfassenden Microsoft-Graph-Berechtigungen.
Prüfen Sie Toolnamen, Verhalten der Manifestvalidierung, Mandantenintegration und

Unterstützung
`2026-07-28` für die von Ihnen gewählte Version.
Der Verzeichniseintrag allein reicht als Beleg für diese Aussagen nicht aus.

## Ein Kompatibilitätsexperiment dokumentieren

Notieren Sie für jeden Server, den Sie testen möchten, die genaue Version oder den Commit, die Paket-
quelle, Laufzeit, Clientversion, den Transport, den Authentifizierungsbereich und den Zeitstempel.
Prüfen Sie für das moderne Protokoll die tatsächliche `server/discover` Antwort und verifizieren Sie,
dass sie die beabsichtigte Version angibt. Dokumentieren Sie die anschließende Toolauflistung und
ein autorisiertes schreibgeschütztes Ergebnis als getrennte Prüfungen.

Prüfen Sie bei Streamable HTTP die pro Anfrage geltenden Versions- und Routing-Header, die in der
Transportspezifikation [beschrieben sind.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Verwechseln Sie weder einen Web-GET-Aufruf noch eine erfolgreiche Anmeldung, eine clientseitige Versionseinstellung oder einen
Legacy-Handshake mit moderner Erkennung. Entfernen Sie Anmeldedaten, Token und
personenbezogene Daten aus den Belegen.

Falls ein Schritt nicht ausgeführt werden kann, halten Sie dies samt Begründung fest. Falls er ausgeführt
wird und fehlschlägt, dokumentieren Sie den Fehler und die beobachtete Antwort; bezeichnen Sie ihn nicht als Erfolg
und nehmen Sie nicht an, dass der gesamte Dienst defekt ist. Beschränken Sie Schlussfolgerungen auf die getestete
Version, den Host, den Transport und den Vorgang.

## Einen quellenbasierten Vergleich ausprobieren

1. Wählen Sie oben Microsoft Learn MCP Server und Playwright MCP Server aus. Öffnen Sie die jeweilige
   README des Herausgebers und ermitteln Sie eine darin beschriebene Aufgabe.
2. Notieren Sie für jede Aufgabe, auf welche Daten der Server zugreifen könnte und ob er
   etwas ändern könnte. Browserautomatisierung kann beispielsweise mit
   Webseiten interagieren; verwenden Sie statt eines angemeldeten Kontos ein Wegwerfprofil.
3. Entscheiden Sie, welche Integration sich besser zum Auffinden eines API-Artikels eignet, und erläutern Sie, was noch
   zu prüfen ist, bevor Sie sie mit Ihrem Host verbinden.

**Prüfung:** Die dokumentierten Such- und Abruf-Tools von Microsoft Learn eignen sich zum Abrufen von Artikeln;
Playwright ist für Browserautomatisierung gedacht. Weder die Beschreibung einer Quelle
noch dieser Vergleich belegt die Protokollversion oder
Berechtigungen des Servers in Ihrer Umgebung.

## Weitere Übungen

1. Vergleichen Sie zwei Integrationen für eine Aufgabe. Erläutern Sie, welche weniger Zugriffsrechte erfordert und
   welche Quellenbelege Ihre Wahl stützen.
2. Entwerfen Sie einen Workflow mit drei Servern und einer separaten Genehmigungsgrenze vor
   jedem Schreibvorgang. Verwenden Sie lokale Stubs statt echter externer Schreibvorgänge.
3. Vergleichen Sie einen schreibgeschützten Workflow mit einem manuellen Ausgangswert. Erfassen Sie Aufgabe,
   Stichprobengröße, Fehlerrate und Dauer, statt Produktivitätssteigerungen vorauszusetzen.
4. Führen Sie die [lokalen Szenarien](samples/python/README.md)aus und erläutern Sie anschließend, warum deren
   erfolgreiche Tests nicht die Kompatibilität externer Server belegen.

## Zusammenfassung und nächste Schritte

Wählen Sie Integrationen anhand der Aufgabe aus, prüfen Sie Herausgeber und angeforderte Berechtigungen
und überprüfen Sie Kompatibilität und Ausführung für Ihre Umgebung getrennt voneinander.

Kehren Sie zurück zu [Lektionen aus der frühen Einführung](README.md)oder fahren Sie fort mit
[Modul 10: MCP-Workflows erstellen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->