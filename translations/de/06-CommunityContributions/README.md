# Community und Mitwirkung

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzte Dauer:** 20–40 Minuten, ohne Einrichtungszeit.
Die optionale [praktische CSV-Übung](samples/python/README.md) dauert schätzungsweise
45–90 Minuten, ohne Einrichtungszeit.

**Bevor Sie beginnen:** Schließen Sie die [fortgeschrittenen Themen aus Modul 05](../05-AdvancedTopics/README.md),
ab oder wiederholen Sie bei Bedarf die Lektionen. Sie sollten wissen, wie ein MCP-Client das Tool eines
Servers aufruft, und mit dem Lesen von Python-Funktionen und JSON vertraut sein. Für die
optionale Übung benötigen Sie außerdem ein Terminal und Python; die Beispiel-README
enthält Einrichtungsanweisungen.

[![So können Sie zu MCP beitragen: Tools, Dokumentation, Code und mehr](../../../translated_images/de/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Wählen Sie das Bild aus, um die Lektion anzusehen. Verwenden Sie die unten verlinkte versionierte Quelle, wenn
im Video ältere SDK-Syntax oder veraltete Mitwirkungsverfahren gezeigt werden.

## Übersicht

Tragen Sie zum Model Context Protocol (MCP) durch Dokumentation, Problemmeldungen
Software Development Kit (SDK) Korrekturen und unabhängig gepflegte
Server bei. Diese Lektion verbindet Hinweise zur Community mit einem ausführbaren Tool für
kommagetrennte Werte (CSV), ein Textformat für tabellarische Daten.

Ein SDK ist eine Bibliothek, die Sie bei der Implementierung des Protokolls unterstützt. Das Beispiel verwendet das
Python-SDK `mcp==2.3.0` und CPython `3.13.17`. Die Paketversion und die
Protokollrevision sind unterschiedliche Kennungen.

## Lernziele

Am Ende dieser Lektion können Sie:

- Die passende MCP-Community und den passenden Mitwirkungskanal finden.
- Änderungen an der Spezifikation von Beiträgen zu SDKs und Servern unterscheiden.
- Ein benutzerdefiniertes MCP-Tool ausführen und erkunden.
- Einen gezielten Beitrag mit reproduzierbaren Belegen vorbereiten.
- Erklären, wie man einen Server teilt, ohne eine nicht existierende Protokoll-Paket-API zu erfinden.

## Das MCP-Community-Ökosystem

Protokoll-Maintainer, SDK-Maintainer, Serverautoren, Integrationsanbieter
und Benutzer leisten Beiträge in verschiedenen Repositories. Orientieren Sie sich zunächst am
Beitragsleitfaden des Projekts, statt anzunehmen, dass überall derselbe Prozess gilt.
Ein **Issue** beschreibt ein Problem oder einen Vorschlag; ein **Pull Request (PR)** schlägt
eine konkrete Änderung zur Prüfung durch andere vor. Ein Server stellt sogenannte
**Tools**, bereit, und ein Client fordert diese Operationen im Auftrag seines Hosts an.

### Offizielle Kanäle und Ressourcen

- [MCP-GitHub-Organisation](https://github.com/modelcontextprotocol)
- [MCP-Dokumentation](https://modelcontextprotocol.io/)
- [MCP-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP-Kommunikationskanäle](https://modelcontextprotocol.io/community/communication)
- [Arbeits- und Interessengruppen](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referenzserver](https://github.com/modelcontextprotocol/servers)
- [Übersicht über die offiziellen SDKs](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Community-Ressourcen

Von der Community gepflegte Verzeichnisse wie
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) und
[PulseMCP](https://www.pulsemcp.com/) helfen Ihnen dabei, Projekte zu entdecken. Sie sind kein
Beleg dafür, dass ein Server sicher, gepflegt oder mit Ihrem Host kompatibel ist.
Prüfen Sie den Quellcode, den Veröffentlichungsverlauf, die angeforderten Berechtigungen und die Testergebnisse.
Nutzen Sie die offizielle Kommunikationsseite, um aktuelle Diskussionskanäle zu finden,
anstatt sich auf eine ungeprüfte Einladung oder Markierung zu verlassen.

## Zu MCP beitragen

### Den passenden Beitrag auswählen

Ein **Schema** beschreibt die Struktur von Daten. Ein **Regressionstest** erkennt ein
früher beobachtetes Problem, falls es wieder auftritt.

| Beitrag | Beizufügende Belege |
| --- | --- |
| Spezifikation oder Schema | Problem, Revision, Diskussion in der Arbeitsgruppe, Prototyp |
| SDK-Fehlerkorrektur | Genaue Version, Reproduktion, fehlschlagender Regressionstest |
| Dokumentation | Durch Quellen belegte Korrektur, Links, ausführbare Beispiele |
| Neues Tool oder neuer Server | Versionen, Schemas, Grenzen, Tests, Installation |
| Community-Unterstützung | Reproduktionsdetails ohne private Daten |

Verwenden Sie für Protokolländerungen den Beitragsleitfaden zur Spezifikation, für SDK-Fehler den
Issue-Tracker des betroffenen SDKs und für Dokumentationskorrekturen den Leitfaden des Dokumentations-Repositories.
Neue Server können in eigenen Repositories liegen.

Auch Dokumentation, Issue-Triage, Tests, Mentoring und Verbesserungen der Barrierefreiheit
sind wertvolle Beiträge. Beachten Sie den Verhaltenskodex,
die Lizenz, die Beitragsanforderungen und die Richtlinien zur Offenlegung von KI-Unterstützung jedes Repositories.

### Prozess für Beiträge zur Spezifikation

Der [offizielle Beitragsleitfaden](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
verlangt konkrete Implementierungsnachweise und leitet Vorschläge durch den
[Prozess für Specification Enhancement Proposals (SEP) Prozess](https://modelcontextprotocol.io/community/sep-guidelines).
Besprechen Sie einen Vorschlag zunächst mit der zuständigen Arbeitsgruppe und holen Sie sich eine Patenschaft, bevor Sie einen SEP-Pull-Request zur Prüfung freigeben.
Lassen Sie sich einen SEP-Pull-Request vor der Freigabe zur Prüfung sponsern.

Zum Zeitpunkt der Überprüfung können nur Mitglieder der `modelcontextprotocol` GitHub
-Organisation Pull Requests für das Spezifikations-Repository erstellen.
Nichtmitglieder sollten die Issue-Vorlagen oder Arbeitsgruppen nutzen, damit eine Änderung
geprüft wird. Diese Einschränkung gilt nicht pauschal für SDKs oder unabhängige
Server-Repositories; lesen Sie deren jeweilige Leitfäden.

### Ziel-Repository einrichten

Befolgen Sie bei Arbeiten an der Spezifikation die aktuellen
[Einrichtungsanweisungen](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Verwenden Sie dessen `.nvmrc` (Node-Version) und die Versionen der Abhängigkeiten aus der Sperrdatei (Abhängigkeitsversionen), nicht die
Laufzeitanforderungen eines nicht dazugehörigen SDKs. Die folgenden Skriptnamen wurden anhand von
[`package.json` bei `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Aufgabe | Upstream-Skript |
| --- | --- |
| TypeScript-Schemaquelle validieren | `npm run check:schema:ts` |
| Schemaartefakte neu generieren | `npm run generate:schema` |
| Dokumentation prüfen | `npm run check:docs` |
| Quellcode und Dokumentation formatieren | `npm run format` |
| Dokumentationsvorschau anzeigen | `npm run serve:docs` |

Die lokale CSV-Übung führt diese Upstream-Befehle nicht aus. Für manche ist eine
POSIX-kompatible Shell wie Bash erforderlich; beachten Sie den Upstream-Leitfaden für Ihre
Umgebung. Bearbeiten Sie generierte Schemaartefakte nicht manuell.

## Beitragsübung: ein lokaler CSV-Server

Ein MCP-Tool ist eine von einem Server bereitgestellte Operation und keine Unterklasse aus einer
protokolldefinierten „Standardbibliothek“. Dieses eigens für den Lehrplan erstellte Beispiel verwendet
das offizielle Python-SDK mit seinen `MCPServer` und `@mcp.tool()` APIs.

Öffnen Sie das [ausführbare Beispiel und die Einrichtungsanweisungen](samples/python/README.md).
Die Übung ist optional: Sie können die Hinweise zum Beitragen lesen und ohne Installation
mit Modul 07 fortfahren. Die Kommunikation erfolgt über die Standardein- und -ausgabe
(standard input und output) (stdio), einen lokalen Prozess-zu-Prozess-Kommunikationskanal.
Der vollständige Quellcode umfasst:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): CSV zusammenfassen, Zeilen anhand einer
  wörtlichen Zeichenfolge filtern oder Zeilen in JSON-kompatible Datensätze umwandeln.
- [Client](../../../06-CommunityContributions/samples/python/client.py): den Server über stdio starten,
  die verfügbaren Funktionen abrufen, sein Tool auflisten und jede Operation testen.
- [Tests](../../../06-CommunityContributions/samples/python/test_csv_server.py): CSV-Verhalten, begrenzte
  Eingaben, sichtbare Fehler und tatsächliche Protokollanfragen überprüfen.

Die Übung akzeptiert nur CSV-Text. Sie ruft keine URLs ab, liest keine lokalen Dateien,
lädt keine Modelle und benötigt kein pandas. Die Eingabe ist auf 16.384 UTF-8-Bytes,
(eine Zeichenkodierung), 100 Datenzeilen und 32 Spalten begrenzt. Abgelehnt werden
doppelte oder leere Kopfzeilen sowie Zeilen mit uneinheitlicher Spaltenzahl. CSV-Werte bleiben
Zeichenfolgen: Bei der Umwandlung werden keine
numerischen Typen abgeleitet, Formeln ausgeführt oder Dateien verändert.

### Eine Fehlerkorrektur beitragen

Angenommen, ein CSV-Filter behandelt den Suchwert eines Benutzers fälschlicherweise als regulären
Ausdruck. Ein wörtliches `.` würde dann fast jede Zeile statt eines
Punkts finden. Das Beispiel-
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) zeigt das beabsichtigte
Verhalten anhand eines echten Tool-Aufrufs. Dies ist eine Übung im Rahmen des Lehrplans und keine Behauptung,
dass ein offizielles SDK diesen Fehler enthält.

Für einen Beitrag zu einem bestehenden Projekt:

1. Reproduzieren Sie das gemeldete Verhalten anhand einer genau angegebenen Version.
2. Fügen Sie einen gezielten Regressionstest hinzu, der vor der Korrektur fehlschlägt.
3. Nehmen Sie die kleinstmögliche Korrektur vor und führen Sie die vorgeschriebenen Projektprüfungen aus.
4. Beschreiben Sie in Ihrem PR die Ursache, das erwartete Verhalten und die beobachteten Ergebnisse.

### Das Tool erweitern

Wählen Sie eine Erweiterung, etwa die Auswahl einer Teilmenge von Spalten. Definieren Sie den
Eingabe-/Ausgabevertrag, behalten Sie die bestehenden Grenzen bei, weisen Sie unbekannte Spalten zurück
und fügen Sie vor der Änderung der Implementierung einen echten Client-Test hinzu. Geben Sie keine
Erfolgsmeldung für eine nicht implementierte Operation zurück.

Der Server implementiert bereits Zusammenfassung, Filterung und Konvertierung. Eine Transformations-
operation wird absichtlich nicht angekündigt; sie hinzuzufügen ist eine Erweiterungsaufgabe
und kein unvollständiger, hinter einer Erfolgsmeldung verborgener Ablauf.

### Aktuelles Protokollverhalten verstehen

MCP `2026-07-28` übermittelt bei jeder Anfrage Version, Identität und Funktionen;
es verwendet weder einen Initialisierungs-Handshake noch eine MCP-Sitzungs-ID. Siehe
[Versionierung und Kompatibilität](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Der Beispielclient fordert `server/discover` an, um den Server nach den unterstützten Protokoll-
versionen und Funktionen zu fragen. Er prüft die Antwort und wählt die
Zielrevision aus. Der festgelegte Python-Client kann ansonsten ein lokal erstelltes
Ergebnis der Funktionsermittlung verwenden; die explizite Anfrage prüft daher den tatsächlichen Server. Anschließend
listet er das Tool auf und führt echte stdio-Aufrufe aus.

Das SDK generiert und validiert das Eingabeschema des Tools (eine Beschreibung der
akzeptierten Argumente) anhand der annotierten Funktionssignatur. Die Anwendungs-
validierung setzt weiterhin UTF-8-Byte- und Zeilengrenzen durch.
Ungültige CSV-Daten führen zu einem fehlerhaften Tool-Ergebnis, nicht zu erfundenen Daten oder einer erfolgreichen
leeren Antwort. Die Tests überprüfen auch die Zurückweisung einer nicht unterstützten Protokollrevision.

## MCP-Server erstellen und teilen

### Ein offizielles SDK verwenden

Die [SDK-Übersicht](https://modelcontextprotocol.io/docs/sdk) verlinkt Sprach-
implementierungen und deren Unterstützungsgrad. Beginnen Sie bei einer anderen Sprache mit
den aktuellen Beispielen und Paketmanifesten, statt Python-Klassennamen in vermutete APIs
zu übertragen.

Das ausführbare Beispiel dieses Moduls verwendet Python. Folgen Sie bei einer anderen Sprache dem
Beitragsleitfaden des SDKs und überprüfen Sie die gewählte Version vor der Veröffentlichung.

### Code und Installationsanweisungen teilen

Stellen Sie ein Server-Repository mit Lizenz, festgelegten Abhängigkeiten, ausführbarem
Quellcode, Tests und README bereit. Dokumentieren Sie Transport, unterstützte Protokoll-
revisionen, Ein-/und Ausgabeschemas, Fehlerfälle, Berechtigungen und Ressourcenlimits.
Unterscheiden Sie zwischen einem lokalen stdio-Prozess und einem Remote-Dienst.

Wenn Sie ein Python-Paket verteilen, beachten Sie den
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Verwenden Sie dessen aktuellen `pyproject.toml` Workflow und testen Sie die Installation des erstellten
Artefakts in einer sauberen Umgebung. Nehmen Sie nicht an, dass der Import eines erfundenen
`mcp_tools` oder `mcp_server` Pakets das MCP-SDK implementiert. Die hier verwendete Abhängigkeit
des offiziellen SDKs ist `mcp`.

Diese Übung veröffentlicht kein Paket, reicht keinen Eintrag für eine Registry ein und stellt
keinen Remote-Dienst bereit. Für eine Veröffentlichung benötigen Sie eine eigene Paketkennung, Zugangsdaten
und eine Prüfung der Veröffentlichung. Hinterlegen Sie niemals Zugangsdaten im Quellcode oder in Protokollen.

### Die bestehende MCP Registry verwenden

Die [offizielle MCP Registry](https://modelcontextprotocol.io/registry/about)
ermöglicht bereits die Ermittlung von Servermetadaten. Sie verweist auf Pakete oder Remote-
Server; sie ist weder ein Paket-Host noch eine Registry für einzelne Tool-Aufrufe.
Sie wird derzeit als Vorschau dokumentiert. Prüfen Sie deshalb das aktuelle Schema und den
[Leitfaden zur Veröffentlichung](https://modelcontextprotocol.io/registry/quickstart)
bevor Sie Metadaten einreichen.

Für ein Community-Projekt könnten Sie die Dokumentation verbessern oder ein
schreibgeschütztes Verzeichnis auf Grundlage der dokumentierten API erstellen. Verwechseln Sie eine CRUD-Demo im Arbeitsspeicher nicht mit einer produktiven Registry. Veröffentlichung und Löschung erfordern Identitäts-
prüfung, Autorisierung, dauerhafte Speicherung, Maßnahmen gegen Missbrauch und eine
verantwortliche Betriebsstelle. Ein Registry-Eintrag ersetzt keine Serverprüfung.
Eine Registry-Auflistung ersetzt keine Überprüfung des Servers.

### Übung: Auffindbarkeit ist nicht dasselbe wie Vertrauen

[Auffindbarkeit ist nicht dasselbe wie Vertrauen](discover-vs-trust/README.md) (45–60 Minuten,
zuzüglich einer optionalen 15-minütigen Wahlaufgabe) vergleicht einen Registry-Eintrag, eine Server
Card, `server/discover`, und `tools/list`. Sie validieren eine lokale `server.json`
anhand eines festgelegten Schemas und der Paketmetadaten, legen Tool-Definitionen fest, sodass eine
geänderte Beschreibung eine erneute Genehmigung erfordert, und halten Auffindbarkeit von
Berechtigungen getrennt. Der Vergleich der [Erweiterungen](discover-vs-trust/extensions-comparison.md)
kennzeichnet Skills, Server Cards und Events mit ihrer veröffentlichten Lebenszyklusphase.
Es wird nichts in einer echten Registry veröffentlicht.

## Zusammenarbeit und bewährte Methoden zum Teilen

Halten Sie Pull Requests fokussiert und reagieren Sie konstruktiv auf Reviews. Bei einem guten
Review wird Folgendes geprüft:

- **Klarheit:** Kann ein anderer Beitragender das Beispiel installieren und verstehen?
- **Korrektheit:** Decken die Tests tatsächliches Protokollverhalten und Fehlerpfade ab?
- **Kompatibilität:** Sind SDK, Laufzeitumgebung und Protokollrevision eindeutig angegeben?
- **Berechtigungen:** Sind Datenzugriff, externe Aufrufe und Nebenwirkungen klar beschrieben?
- **Vollständigkeit:** Sind Abhängigkeiten, Einschränkungen und Befehle dokumentiert?

Melden Sie Sicherheitsbedenken vertraulich gemäß den Sicherheitsrichtlinien
des jeweiligen Projekts. Veröffentlichen Sie keine noch nicht offengelegten Details, Token, privaten CSV-Daten oder sensiblen
Reproduktionsprotokolle in einem öffentlichen Issue oder PR.

## Wichtigste Erkenntnisse

- Wählen Sie das passende Repository und befolgen Sie dessen aktuellen Beitragsprozess.
- Verwenden Sie offizielle SDK-APIs und kennzeichnen Sie Beispiele aus dem Lehrplan als solche.
- Testen Sie erfolgreiche Operationen und Fehler über den echten Transport.
- Teilen Sie reproduzierbare Belege, statt zu behaupten, nicht ausgeführte Beispiele würden funktionieren.
- Unterscheiden Sie Paketverteilung, Serverermittlung und Tool-Aufruf.

## Überprüfen Sie Ihr Verständnis

1. Ein Server gibt für einen Literalfilter die falschen Zeilen zurück. Wo würdest du
   das Problem melden, und welche Belege würden einem Maintainer helfen, es zu reproduzieren?
2. Warum ist ein Registry-Eintrag kein Beweis dafür, dass ein Server sicher ausgeführt werden kann?
3. Warum fordert das Beispiel ausdrücklich `server/discover`?

<details>
<summary>Vorgeschlagene Antworten</summary>

1. Verwende den Issue-Tracker dieses Servers und gib seine Version sowie eine kleine, nicht sensible
   Eingabe, das erwartete Ergebnis, das tatsächliche Ergebnis und Schritte zur Reproduktion an.
2. Ein Eintrag beschreibt einen Server; er überprüft nicht unabhängig dessen Code,
   Berechtigungen, Wartung oder Kompatibilität.
3. Die Anfrage prüft die vom tatsächlichen Server angekündigten Versionen und Funktionen,
   statt sich auf das lokal vom Client erstellte Erkennungsergebnis zu verlassen.

</details>

Übe, indem du die [optionale CSV-Übung](samples/python/README.md), und
probiere die Erweiterung in [Das Tool erweitern](#extend-the-tool). Wenn du eine
Änderung teilst, befolge die Beitragsrichtlinien des jeweiligen Projekts.

## Weitere Ressourcen

- [Python-SDK `v2.3.0` Quellcode](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Beitragsleitfaden für das Python-SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP-Communityprojekte](https://github.com/topics/model-context-protocol)

## Wie geht es weiter?

Zurück: [Fortgeschrittene Themen](../05-AdvancedTopics/README.md) |
Optionale Übung: [Lokales CSV-Beispiel](samples/python/README.md) |
Weiter: [Erkenntnisse aus der frühen Nutzung](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->