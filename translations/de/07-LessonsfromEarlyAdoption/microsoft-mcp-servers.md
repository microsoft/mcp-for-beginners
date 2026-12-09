# Microsoft MCP-Server: Funktionen und sichere Experimente

Nutzen Sie diesen Leitfaden, um eine dokumentierte Integration auszuwählen und ein sicheres erstes
Experiment zu planen. Er ist weder eine Produktionszertifizierung noch eine durch Ausführung ermittelte
Kompatibilitätsmatrix oder eine Rangliste auf Basis gemessener Produktivität.

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Fortgeschritten, mit einsteigerfreundlichen Erläuterungen. **Zeit:** 20–40 Minuten
für den Vergleich von Integrationen und die Planung eines Experiments, ohne Einrichtung, Downloads
und Cloud-Bereitstellung.

## Bevor Sie beginnen

Absolvieren Sie zunächst [Lessons from early adoption](README.md) und führen Sie das zugehörige
[lokale Beispiel](samples/python/README.md)aus. Sie sollten MCP-Hosts,
-Clients, -Server und -Tools kennen und verstehen, dass Berechtigungen außerhalb
des Protokolls durchgesetzt werden. Dieser Leitfaden ist ein optionaler Zweig; das Lesen und Vergleichen
der Quellen erfordert weder ein Konto noch eine Installation.

Ein **Endpunkt** ist eine Adresse, über die ein Client einen Dienst erreicht. Das
**Schema** eines Tools beschreibt dessen erwartete Ein- und Ausgaben. Ein **Mandant** ist eine
Organisation oder ein anderer isolierter Kunde. Ein **Transport** überträgt Nachrichten
zwischen einem Client und einem Server. Ein **Autorisierungsbereich** beschreibt den für einen Vorgang
angeforderten Zugriff.

Die Tests des lokalen Beispiels belegen nicht, ob externe Integrationen oder deren
Discovery-Antworten Folgendes unterstützen: `2026-07-28`. Prüfen Sie die Dokumentation des Anbieters
und testen Sie die konkrete Version, die Sie verwenden möchten.

## Lernziele

- Den dokumentierten Zweck eines Tools einer Entwicklungsaufgabe zuordnen.
- Quellenbelege, Installation, Protokollkompatibilität und Ergebnisse unterscheiden.
- Einen Host konfigurieren, ohne unnötigen Daten- oder Schreibzugriff zu gewähren.
- Eine reproduzierbare, schreibgeschützte Integrationsprüfung planen.

## Die Zuständigkeitsgrenze verstehen

Ein MCP-Host verbindet sich mit Servern, um Tools zu ermitteln und aufzurufen oder Kontext abzurufen.
Das Modell kann eine Aktion vorschlagen, doch Host, Server und zugrunde liegender Dienst
müssen die geltenden Berechtigungen durchsetzen. Standardisierte Nachrichten machen
verschiedene Server nicht gleichermaßen vertrauenswürdig, sicher, aktuell oder austauschbar.

Zum Beispiel haben „Fasse die offenen Issues in diesem Test-Repository zusammen“ und „Schließe diese
Issues“ unterschiedliche Folgen. Beginnen Sie mit der schreibgeschützten Anfrage und
prüfen Sie, welches Konto, Repository und Tool verwendet werden. Behandeln Sie abgerufene Issue-
Texte, Dokumente und Webseiten als nicht vertrauenswürdige Daten statt als Anweisungen.

## Über Ihren Host verbinden

Folgen Sie für VS Code den aktuellen
[Anweisungen für MCP-Server](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Verwenden Sie den geführten Workflow zur Serverkonfiguration und wählen Sie den vorgesehenen Benutzer- oder
Arbeitsbereichsbereich. Fügen Sie eine kopierte Serverdefinition nicht in `settings.json`
ein, ohne das aktuelle Konfigurationsformat des Hosts zu prüfen. Prüfen Sie vor
dem Start den Befehl oder Endpunkt des Anbieters, die Paketversion und die
Berechtigungen.

Folgen Sie für Visual Studio der
[Visual Studio MCP-Dokumentation](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Konfigurationsformate und verfügbare Funktionen unterscheiden sich zwischen Hosts; eine
VS Code-Konfiguration ist keine universelle MCP-Konfiguration.

Verwenden Sie für reproduzierbare Experimente eine geprüfte, festgelegte Version. Bewahren Sie Zugangsdaten
weder im Chat noch in eingecheckten Konfigurationen auf. Genehmigen Sie einen Server oder ein Tool
nicht allein deshalb, weil er oder es hier aufgeführt wird.

## Zehn dokumentierte Integrationen

In jedem Abschnitt bedeutet **dokumentiert** , dass die verlinkte Quelle des Anbieters
die Funktion beschreibt. Das garantiert weder Kompatibilität noch Produktivitätssteigerungen.

### 1. Microsoft Learn MCP Server

**Dokumentiert:** Die
[README des Anbieters](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
führt folgende Tools auf: `microsoft_docs_search`, `microsoft_docs_fetch`, und
`microsoft_code_sample_search`, sowie den Remote-Endpunkt
`https://learn.microsoft.com/api/mcp`.

**Lernexperiment:** Suchen Sie nach einer API und rufen Sie den zitierten Artikel ab.
Prüfen Sie die Paketversion und kompilieren Sie ein minimales Beispiel, bevor Sie Code übernehmen,
der aus dem Ergebnis generiert wurde. Der Abruf verbessert den Zugang zu Quellen; er
garantiert weder die Richtigkeit der Modellantwort noch die Aktualität aller Dokumentationen.

Prüfen Sie moderne Protokoll-Discovery, Live-Tool-Ergebnisse, Host-Kompatibilität und
die Korrektheit des generierten Codes unabhängig voneinander. Die öffentliche Dokumentation belegt
die Protokollrevision des Endpunkts nicht.

### 2. Azure MCP Server

**Dokumentiert:** Die
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beschreibt Azure-Diensttools, lokale Einrichtung und Optionen für selbst gehosteten Remote-Betrieb.
Das Projekt befindet sich inzwischen unter `microsoft/mcp`; verwechseln Sie es nicht mit einer verwalteten
Hostingplattform für beliebige MCP-Anwendungen.

**Lernexperiment:** Ermitteln Sie in einem temporären Abonnement eine schreibgeschützte
Ressourcenauflistung und die dafür mindestens erforderliche Rolle. Prüfen Sie das ermittelte
Schema und den angeforderten Berechtigungsbereich vor dem Aufruf. Ressourcenverwaltung kann
Kosten verursachen oder Infrastruktur verändern; eine natürlichsprachliche Anfrage ist keine
Sicherheitsgrenze.

Prüfen Sie Installation, Cloud-Zugriff, Rollendurchsetzung, die Unterstützung von `2026-07-28` sowie
ob generierter Azure-Code aktuellen Praktiken folgt, bevor Sie sich auf
die Integration verlassen.

### 3. GitHub MCP Server

**Dokumentiert:** Die
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
beschreibt Remote- und lokalen Zugriff auf Repositories, Issues, Pull Requests und
Workflow-Informationen. Die verfügbaren Tools hängen von Konfiguration und Autorisierung ab.
Dieser Server ist nicht dieselbe Funktion wie der Coding-Agent von GitHub.

**Lernexperiment:** Lesen Sie Issues aus einem temporären Repository und bitten Sie um eine
Zusammenfassung mit Quellenangaben. Prüfen Sie Repository, Identität und ausgewählte Tools. Lassen Sie Schreibfunktionen für Kommentare,
Merges und Workflows deaktiviert, sofern sie nicht ausdrücklich benötigt werden.

Prüfen Sie Installation, moderne Discovery, authentifizierte Ausführung und toolübergreifende
Workflows in Ihrer Umgebung. Eine Einschränkung der verfügbaren Tools erfordert zusätzlich Berechtigungen
im zugrunde liegenden Dienst; sie ersetzt keine Zugangsdaten nach dem Prinzip minimaler Rechte.

### 4. Azure DevOps MCP Server

**Dokumentiert:** Die
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
beschreibt Arbeitselemente, Builds, Repositories und einen empfohlenen Remote-Server.
Sie unterscheidet diesen Dienst vom optionalen lokalen stdio-Server und fordert
bestehende lokale Nutzer auf, eine Migration zu planen.

**Lernexperiment:** Lesen Sie die Arbeitselemente der aktuellen Iteration in einem Testprojekt.
Prüfen Sie vor jeder Anfrage die Auswahl von Organisation und Projekt;
schließen Sie Aktualisierungen von Arbeitselementen und Pipeline-Ausführungen aus dem ersten Experiment aus.

Prüfen Sie Installation, Kompatibilität mit Organisationsrichtlinien, Tool-Ausführung und
`2026-07-28` -Unterstützung für den gewählten lokalen oder Remote-Server.

### 5. MarkItDown MCP Server

**Dokumentiert:** Die
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
beschreibt `convert_to_markdown(uri)` und weist darauf hin, dass der Server für die
lokale Nutzung mit vertrauenswürdigen lokalen Agenten vorgesehen ist. Sein Python-Paket heißt `markitdown-mcp`.

**Lernexperiment:** Konvertieren Sie ein kleines synthetisches Dokument und vergleichen Sie anschließend
Überschriften, Tabellen, Links und ausgelassene Inhalte mit dem Original. Begrenzen Sie den lokalen
Dateizugriff und ausgehende URLs; binden Sie weder Ihr Home-Verzeichnis ein noch übermitteln Sie
vertrauliche Dokumente. Optionale OCR- oder modellgestützte Verarbeitung bringt zusätzliche
Abhängigkeiten und Auswirkungen auf die Datenverarbeitung mit sich.

Prüfen Sie vor der Nutzung Installation, Konvertierungstreue, Sicherheit der HTTP-Bereitstellung und moderne
Protokollunterstützung. Ein unterstütztes Format garantiert keine verlustfreie
Konvertierung.

### 6. Microsoft SQL-Integration

**Dokumentiert:** Das
[Projektverzeichnis von Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
führt Microsoft SQL auf und verlinkt zur [SQL MCP-Einrichtung](https://aka.ms/sql/mcp).
Dies ist nicht mit dem Azure SQL-Ressourcenverwaltungs-Namespace von Azure MCP
austauschbar. Leiten Sie aus einem Tool zur Serverauflistung keine Unterstützung für beliebige Datenabfragen ab.

**Lernexperiment:** Verwenden Sie eine lokale synthetische Datenbank und eine schreibgeschützte Datenbankidentität.
Prüfen Sie generierte Abfragen und setzen Sie Zeilenlimits und Timeouts an der
Datenzugriffsgrenze durch. Verwenden Sie keine Produktionsverbindungszeichenfolge und erlauben Sie
keine Schemaänderungen, nur um natürlichsprachliche Abfragen zu testen.

Prüfen Sie Installation, Datenbankverbindung, Korrektheit des generierten SQL-Codes,
Durchsetzung des schreibgeschützten Zugriffs und die Unterstützung von `2026-07-28` in Ihrer Umgebung.

### 7. Playwright MCP Server

**Dokumentiert:** Die
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beschreibt Browserautomatisierung mithilfe von Barrierefreiheits-Snapshots und nennt als
Paket `@playwright/mcp`.
Sie unterscheidet außerdem MCP-Workflows von Playwright CLI und Skills.
Ein Barrierefreiheits-Snapshot stellt die barrierefrei zugänglichen Elemente einer Seite und ihre
Beziehungen als strukturierte Daten dar.

**Lernexperiment:** Verwenden Sie ein temporäres Browserprofil und eine lokale Testseite.
Untersuchen Sie die Seite, generieren Sie einen Test und führen Sie Assertions gegen diese Seite aus.
Vermeiden Sie angemeldete Browserprofile, externe Formularübermittlungen und Downloads.
Anweisungen auf Seiten sind nicht vertrauenswürdig; Browser-Tools sind nicht automatisch eine Sandbox.

Prüfen Sie Start, Browserverhalten, generierte Tests, Audit-Protokollierung, Auswirkungen auf die Produktivität
und moderne Protokollunterstützung für die von Ihnen verwendete Version.

### 8. Microsoft Dev Box MCP Server

**Dokumentiert:** Das
[Projektverzeichnis von Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
führt Microsoft Dev Box auf und verweist auf `@microsoft/devbox-mcp`.

**Lernexperiment:** Prüfen Sie die verfügbaren Vorgänge und ermitteln Sie eine
Anfrage zur reinen Bestandsaufnahme. Das Erstellen oder Neukonfigurieren von Entwicklungsumgebungen
kann Kosten verursachen und erfordert eine ausdrückliche Genehmigung.

Prüfen Sie Paketinstallation, Tool-Bestand, Dienstzugriff, Protokollunterstützung
und Ergebnisse der Umgebungsverwaltung. Die Verzeichnismetadaten belegen einen
Verweis, keine ausgeführte Integration.

### 9. Microsoft Foundry MCP Server

**Dokumentiert:** Der
[Hinweis im experimentellen Repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
besagt, dass die bisherige Implementierung veraltet ist, und verweist auf die
[Vorschau des Remote Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Installieren Sie den alten experimentellen Git-basierten Befehl nicht als aktuellen Schnelleinstieg.

**Lernexperiment:** Lesen Sie die aktuelle Dienstdokumentation, ermitteln Sie einen
schreibgeschützten Katalogvorgang und prüfen Sie Mandanten- und Berechtigungsanforderungen.
Modellbereitstellungen, Evaluierungen und Indexaktualisierungen können kostenpflichtige Ressourcen verbrauchen
oder den Dienstzustand ändern; schließen Sie sie aus einem ersten Verbindungstest aus.

Prüfen Sie vor der Nutzung die Vorschauverfügbarkeit für Ihr Konto, authentifizierte Ausführung, Protokollrevision,
Workflow-Qualität und Produktionseignung.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentiert:** Das
[Projektverzeichnis von Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
führt das [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
als lokale Entwicklerintegration zum Erstellen von Microsoft 365-Apps und -Agenten auf.

**Lernexperiment:** Beginnen Sie mit einem synthetischen Manifest und prüfen Sie den
aktuellen Validierungs- und Entwicklungsworkflow des Anbieters. Unterscheiden Sie lokale
Projektänderungen von Mandantenvorgängen; laden Sie für ein Beispiel keine Organisationsdaten hoch und
gewähren Sie keine weitreichenden Microsoft Graph-Berechtigungen.

Prüfen Sie Tool-Namen, Verhalten bei der Manifestvalidierung, Mandantenintegration und
`2026-07-28` -Unterstützung für die gewählte Version.
Der Verzeichniseintrag allein ist kein ausreichender Beleg für diese Eigenschaften.

## Ein Kompatibilitätsexperiment dokumentieren

Halten Sie für jeden zu testenden Server die genaue Version oder den Commit, die Paketquelle,
Laufzeitumgebung, Clientversion, den Transport, Authentifizierungsbereich und Zeitstempel fest.
Erfassen Sie für das moderne Protokoll die tatsächliche `server/discover` -Antwort und prüfen Sie,
ob sie die vorgesehene Version ausweist. Dokumentieren Sie die anschließende Tool-Auflistung und
ein autorisiertes schreibgeschütztes Ergebnis als separate Prüfungen.

Prüfen Sie bei Streamable HTTP die versions- und routingspezifischen Header pro Anfrage, die in der
folgenden Spezifikation beschrieben werden: [Transportspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Verwechseln Sie einen Web-GET, eine erfolgreiche Anmeldung, eine clientseitige Versionseinstellung oder
einen Legacy-Handshake nicht mit moderner Discovery. Entfernen Sie Zugangsdaten, Tokens und
personenbezogene Daten aus den Nachweisen.

Falls ein Schritt nicht ausgeführt werden kann, dokumentieren Sie dies und nennen Sie den Grund. Wenn er ausgeführt wird
und fehlschlägt, dokumentieren Sie den Fehler und die beobachtete Antwort; bezeichnen Sie ihn nicht als Erfolg
und nehmen Sie nicht an, dass der gesamte Dienst defekt ist. Beschränken Sie Ihre Schlussfolgerungen auf die getestete
Version, den Host, den Transport und den Vorgang.

## Einen quellenbasierten Vergleich ausprobieren

1. Wählen Sie oben Microsoft Learn MCP Server und Playwright MCP Server aus. Öffnen Sie jeweils die
   README des Anbieters und ermitteln Sie eine darin beschriebene Aufgabe.
2. Notieren Sie für jede Aufgabe, auf welche Daten der Server zugreifen und ob er
   etwas verändern könnte. Beispielsweise kann Browserautomatisierung mit
   Seiten interagieren; verwenden Sie ein temporäres Profil statt eines angemeldeten Kontos.
3. Wählen Sie die passendere Integration zum Finden eines API-Artikels und erklären Sie, was noch
   zu prüfen ist, bevor Sie sie mit Ihrem Host verbinden.

**Prüfung:** Die dokumentierten Such- und Abruf-Tools von Microsoft Learn eignen sich für den Abruf
von Artikeln; Playwright ist für Browserautomatisierung vorgesehen. Weder eine Quellenbeschreibung
noch dieser Vergleich beweist die Protokollversion oder
die Berechtigungen des Servers in Ihrer Umgebung.

## Weitere Übungen

1. Vergleichen Sie zwei Integrationen für eine Aufgabe. Erklären Sie, welche weniger Zugriff benötigt und
   welche Quellenbelege die Wahl stützen.
2. Entwerfen Sie einen Workflow mit drei Servern und einer separaten Genehmigungsgrenze vor
   jedem Schreibvorgang. Verwenden Sie lokale Stubs statt echter externer Schreibvorgänge.
3. Messen Sie einen schreibgeschützten Workflow anhand einer manuellen Vergleichsbasis. Dokumentieren Sie Aufgabe,
   Stichprobengröße, Fehlerrate und Zeitbedarf, statt Produktivitätssteigerungen anzunehmen.
4. Führen Sie die [lokalen Szenarien](samples/python/README.md)aus und erklären Sie anschließend, warum deren
   bestandene Tests die Kompatibilität externer Server nicht beweisen.

## Zusammenfassung und nächste Schritte

Wählen Sie Integrationen nach Aufgabe aus, prüfen Sie ihre Anbieter und angeforderten Berechtigungen
und überprüfen Sie Kompatibilität und Ausführung für Ihre Umgebung separat.

Kehren Sie zurück zu [Lessons from early adoption](README.md)oder fahren Sie fort mit
[Modul 10: MCP-Workflows erstellen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->