# MCP-Server in der GitHub Copilot-App verwenden

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Zurück:** [Übersicht zu Modul 12](../README.md)

**Niveau:** Mittelstufe. **Dauer:** 45–90 Minuten, Installation ausgenommen,
Abhängigkeitsdownloads und Cloud-Bereitstellung.

Verbinden Sie einen Dokumentationsserver und einen lokalen Rechner mit der
[GitHub Copilot-App](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Die App ist der **Host**: ihr MCP-Client verbindet sich mit jedem Server und stellt ausgewählte
Tools dem Agenten zur Verfügung. Ein **Tool** ist ein Vorgang, den ein Server anbietet, z. B.
das Addieren zweier Zahlen. Ein Prompt allein beweist nicht, dass ein Tool ausgeführt wurde; überprüfen Sie den
Tool-Aufruf und sein Ergebnis.

Die Übungen nutzen zwei Kommunikationswege, sogenannte **Transporte**. HTTP verbindet sich
mit einem Netzwerkendpunkt oder einer URL. Mit **stdio**, startet die App einen lokalen Server
prozess und tauscht Nachrichten über dessen Standardeingabe und -ausgabe aus.

## Lernziele

- MCP-Server in der App finden und verwalten.
- Einen gehosteten Dokumentationsserver verbinden und seine Tool-Ergebnisse überprüfen.
- Einen lokalen stdio-Server mit einer ausführbaren Datei und Argumenten registrieren.
- Transporteinstellungen, Authentifizierung und Protokollkompatibilität unterscheiden.

## Bevor du beginnst

Sie benötigen die [GitHub Copilot-App](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
ein angemeldetes Konto, das zur Nutzung berechtigt ist, und die Berechtigung, MCP-Server hinzuzufügen.
Für die Microsoft-Learn-Übung ist Internetzugriff erforderlich. Für die Rechnerübung
werden eine lokale Sitzung, ein Klon dieses Repositorys und CPython 3.13.17 benötigt.
Cloud-Ressourcen und API-Schlüssel werden nicht benötigt.

Erstellen Sie für die lokale Übung eine virtuelle Umgebung und installieren Sie die
[Abhängigkeiten des Rechnerbeispiels](../../03-GettingStarted/samples/python/README.md).
Die App übernimmt möglicherweise nicht die in Ihrem Terminal aktivierte Umgebung oder das Arbeits-
verzeichnis. Notieren Sie daher die absoluten Pfade zu ihrem Python-Interpreter und zu
`mcp_calculator_server.py`.

Die Schritte folgen den [Anweisungen zur Anpassung der App](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Screenshots zeigen ein älteres Layout. Die aktuelle App-Oberfläche und ihre Verbindung
zu diesen Servern wurden hier nicht getestet, daher können Beschriftungen und Eingabeaufforderungen abweichen.
Wenn Sie aufgrund einer Richtlinie Ihrer Organisation nicht weiterkommen, wenden Sie sich an Ihren Administrator.

## Schritt 1: MCP-Steuerelemente finden

1. Wählen Sie in der Seitenleiste der App **Anpassen**, und dann **MCP**.
2. Durchsuchen Sie die verfügbaren Server oder wählen Sie die Option zum Hinzufügen eines benutzerdefinierten Servers.
3. Um einen bereits installierten Server zu verwalten, öffnen Sie **Installiert**.

Über Repository und CLI konfigurierte MCP-Server stehen der App ebenfalls zur Verfügung,
gemäß den offiziellen Anweisungen. Prüfen Sie den Geltungsbereich der Konfiguration, bevor
Sie sie ändern: Eine persönliche Installation und ein im Repository definierter Server sind nicht dieselbe
Einstellung. Kopieren Sie keine VS-Code-Einstellungen in die App und nehmen Sie nicht an, dass jeder Client
dasselbe Konfigurationsschema verwendet.

Prüfen Sie Herausgeber, Quelle, angeforderten Zugriff und Startbefehl des Servers
vor der Installation. Ein lokaler Server führt Code auf dem Rechner aus, von dem aus er gestartet wird.
Aktivieren Sie nur die für die Übung benötigten Tools und überprüfen Sie die Toolberechtigungen, bevor
Sie die Ausführung zulassen. Gehen Sie nicht davon aus, dass das Hinzufügen eines Servers uneingeschränkten Zugriff gewährt
oder dass jede App-Version einen Neustart erfordert; überprüfen Sie ihren Status und etwaige Anweisungen zum erneuten Laden
der App.

## Schritt 2: Microsoft Learn verbinden

Der [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
durchsucht die offizielle Dokumentation und ruft Artikel und Codebeispiele ab. Sein
veröffentlichter Endpunkt verwendet Streamable HTTP und erfordert keine Authentifizierung.
Streamable HTTP kann eine Antwort als Ereignisstream zurückgeben. Server-sent events
(SSE) ist das Format, das für einen solchen Stream verwendet wird; der ältere SSE-Transport ist eine
separate Option.

1. Unter **Anpassen** > **MCP**, nach Microsoft Learn. Wenn es aufgeführt ist, wählen Sie
   es aus und prüfen Sie die Installationshinweise. Wenn es nicht aufgeführt ist, fügen Sie einen benutzerdefinierten
   Server mit diesen Werten hinzu:

   | Einstellung | Wert |
   | --- | --- |
   | Name | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), nicht den veralteten SSE-Transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Authentifizierung | Keine; fügen Sie keine Anmeldedaten hinzu |

2. Bestätigen Sie den Endpunkt und schließen Sie die Installation ab. Unter **Installiert**, prüfen Sie
   den Verbindungsstatus und alle gemeldeten Fehler.
3. Senden Sie in einem Chat, in dem der Server verfügbar ist, Folgendes:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Untersuchen Sie den Tool-Aufruf, seine Argumente und die zurückgegebenen Dokumentations-
   Links. Eine Antwort des Modells ohne Tool-Ergebnis ist kein Beleg dafür, dass
   diese Verbindung funktioniert hat. Wenn das Tool nicht verfügbar ist, prüfen Sie den Serverstatus,
   Richtlinieneinschränkungen und Fehler, statt die Antwort als Erfolg zu werten.

Der Endpunkt hat Ergebnisse mit der veralteten `2025-03-26` Revision.
Die Unterstützung für `2026-07-28` ist nicht nachgewiesen; eine erfolgreiche Suche
belegt nicht, welche Revision Ihre App verwendet hat.

Das Öffnen des Endpunkts in einem Browser ist kein MCP-Test. In der Learn-Dokumentation
wird darauf hingewiesen, dass der Browserzugriff HTTP 405 zurückgeben kann. Eine fehlgeschlagene Verbindung ist auch kein
Grund, die TLS-Verifizierung zu deaktivieren oder diesem öffentlichen Endpunkt Zugangsdaten hinzuzufügen.

## Schritt 3: Verbinden Sie Ihren eigenen stdio-Server

Verwenden Sie den [Python-Rechner](../../03-GettingStarted/samples/python/README.md).
Er bietet `add`, `subtract`, `multiply`sowie `divide`und benötigt weder einen API-Schlüssel
noch eine Datenbank.

1. Wechsle in einem Terminal zu `03-GettingStarted/samples/python` in deinem Klon,
   aktiviere die in der Beispiel-README beschriebene virtuelle Umgebung und führe Folgendes aus:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Nach Aktivierung der Umgebung funktionieren dieselben Befehle unter macOS und Linux.
   Erwarte `1 passed`. Der Test startet den Rechner mit der Python-Option `-u` für ungepufferte Ausgabe
   Es prüft den Rechner über stdio, nicht seine Verbindung
   zur App. Behebe alle Abhängigkeits- oder Testfehler, bevor du fortfährst.
2. Unter **Customize** > **MCP**, füge einen benutzerdefinierten Server mit den folgenden Einstellungen hinzu.
   Die genauen Feldnamen hängen von der App-Version ab; der ältere Screenshot unten
   bezeichnet den stdio-Transport als **Local**.

   | Einstellung | Wert |
   | --- | --- |
   | Name | `Calculator` |
   | Transportart | stdio (Local), nicht HTTP oder das veraltete SSE |
   | Befehl | Absoluter Pfad zur ausführbaren Python-Datei deiner virtuellen Umgebung |
   | Argumente | `-u`, dann der absolute Pfad zu `mcp_calculator_server.py`, als zwei Argumente |
   | Umgebungsvariablen | Für dieses Beispiel nicht erforderlich |

   Unter Windows könnte der Befehl beispielsweise lauten
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   und das Skriptargument könnte lauten
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Ersetze beides durch deine tatsächlichen Pfade. Wenn ein Pfad Leerzeichen enthält, trenne die
   ausführbare Datei von ihren Argumenten. Gib `-u` vor dem Skriptpfad ein,
   und achte darauf, den Skriptpfad gemäß den Regeln für die Argumenteingabe des Formulars als ein Argument beizubehalten
   . Damit wird der Serverprozess der App unabhängig vom Test konfiguriert.

   ![Screenshot eines älteren Formulars für benutzerdefinierte Server mit dem Transporttyp Local sowie Feldern für Befehl, Argumente und Umgebungsvariablen.](../../../../translated_images/de/config-stdio.7f605ca4d41a23a1.webp)

   Die Platzhalter für den Dateisystemserver im Screenshot sind keine Werte für diese
   Rechnerübung. Der Host startet den stdio-Prozess; starte keinen separaten
   HTTP-Listener und gib keine URL ein. Wähle außerhalb von Windows die ausführbare Python-Datei deiner virtuellen
   Umgebung für das jeweilige Betriebssystem aus.

3. Speichere die Konfiguration und überprüfe den Serverstatus sowie die bereitgestellten Tools.
4. Gib in einem Chat, in dem der Server verfügbar ist, Folgendes ein:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Bestätige, dass der `add` Aufruf tatsächlich mit diesen Argumenten ausgeführt wurde und
   zurückgegeben hat `8`Optional kannst du den Vorgang mit `divide`wiederholen und dabei `a=10` und `b=0`verwenden, um
   den Tool-Fehler zu untersuchen, statt ihn als gültiges Ergebnis zu interpretieren.

Bei stdio werden MCP-Nachrichten über stdout übertragen. Serverdiagnosen sollten auf stderr ausgegeben werden
stattdessen. Ein Prozess, der in einem Terminal auf MCP-Eingaben wartet, belegt weder einen Fehler noch
Erfolg; verwende einen MCP-Client, um Erkennung, Auflistung und Aufruf zu prüfen.

Die Verbindung zwischen der App und dem Rechner sowie die Darstellung ihrer Fehler wurden hier nicht
getestet. Der eigenständige Test lässt nicht erkennen, welche Revision Ihre
installierte App verwenden wird.

## Schritt 4: Authentifizierung und Umgebungsvariablen konfigurieren

Für einen HTTP-Server, der eine Authentifizierung erfordert, befolgen Sie die
Anweisungen des Anbieters. Bevorzugen Sie den vom Host unterstützten OAuth-Anmeldeablauf, wenn der Anbieter
OAuth erfordert, ein Protokoll zur Gewährung eines eingeschränkten Zugriffs auf einen Dienst. Eine OAuth-
Client-ID identifiziert einen Client; sie ist kein Zugriffs-
Token und ihre alleinige Eingabe schließt die Autorisierung nicht ab.

Wenn ein Anbieter ausdrücklich einen API-Schlüssel-Header verlangt, tragen Sie ihn nur in der
vorgesehenen Serverkonfiguration ein und klären Sie, wie der Host ihn speichert. Fügen Sie
Tokens nicht in Prompts, Screenshots, Quellcode oder gemeinsam genutzte Konfigurationen ein. Verwenden Sie
HTTPS für Remote-Endpunkte; binden Sie jeden HTTP-Listener für die Entwicklung an die
Loopback-Schnittstelle auf dem Rechner, auf dem der Client ausgeführt wird.

![Screenshot eines älteren HTTP-Server-Formulars mit URL, Headern und einem optionalen OAuth-Client-ID-Feld.](../../../../translated_images/de/config-http.b30537274d2c549a.webp)

Diese ältere Form veranschaulicht transportspezifische Felder, keine bestätigte Unterstützung
für den OAuth-Ablauf jedes Anbieters. Die Speicherung von Zugangsdaten, die OAuth-Registrierung,
die Token-Erneuerung und authentifizierte Verbindungen wurden hier nicht getestet.

Bei stdio müssen erforderliche Umgebungsvariablen an den Kindprozess übergeben werden, statt
Geheimnisse in dessen Befehlsargumente zu schreiben. Gehen Sie nicht davon aus, dass beliebige Variablen
aus einer interaktiven Shell übernommen werden. Der Rechner benötigt keine Geheimnisse.
Überprüfen Sie die Berechtigungen eines Servers auch dann, wenn keine Anmeldedaten erforderlich sind.

## Protokollkompatibilität separat prüfen

Die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
ist die Grundlage, keine pauschale Aussage über jeden Host und jeden externen Dienst.

- [Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  jede moderne Anfrage enthält Protokollmetadaten; es gibt keinen `initialize`
  Handshake. Server implementieren `server/discover`, die Clients verwenden können, um
  unterstützte Versionen und Funktionen zu ermitteln.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  Anfragen verwenden POST, Versions- und Methodenheader sowie passende Anfragemetadaten.
  `tools/call` erfordert außerdem `Mcp-Name`. Protokollsitzungen und der alte GET-SSE
  Stream wurden entfernt. Die Antwort einer Anfrage kann weiterhin ein SSE-Stream sein.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  Ein lokaler Kindprozess kommuniziert über stdin und stdout. Die Auswahl von stdio
  wählt nicht automatisch das moderne Protokoll aus.

Die alte **SSE** Transportoption ist nicht dasselbe wie eine SSE-Antwort auf eine
Streamable-HTTP-Anfrage. Verwenden Sie sie nur, wenn Sie bewusst einen Legacy-
Dienst mit einem kompatiblen Client verbinden. Kennzeichnen Sie jede Legacy-Verbindung als Legacy,
nicht als Beleg für moderne Kompatibilität.

Der eigenständige Test des Rechners prüft die moderne Erkennung und Aufrufe, belegt aber nicht
welche Revision die App ausgewählt hat. Erfassen Sie für Ihre eigene Verbindung den Host-
Build, die Serverversion, den Transport, die beobachtete Protokollrevision, die Tool-Argumente,
sowie das Ergebnis oder den Fehler. SDK-Versionen und eine grüne Verbindungsanzeige sind kein
Nachweis auf Leitungsebene.

## Fehlerbehebung

| Symptom | Zu prüfen |
| --- | --- |
| Microsoft Learn wird nicht aufgeführt | Fügen Sie es mit der obigen URL als benutzerdefinierten HTTP-Server hinzu; prüfen Sie die Richtlinien Ihrer Organisation und den Netzwerkzugriff. |
| Der Rechner startet nicht | Prüfen Sie die absoluten Pfade zu Python und zum Skript, den ausgewählten stdio-Transport und ob die Abhängigkeiten in dieser Python-Umgebung installiert sind. Führen Sie den pytest-Befehl erneut aus. |
| Beim Rechner-Test mit `server/discover` | Prüfen Sie Ihre Python- und SDK-Versionen und wiederholen Sie den Test. Der Test startet den Server mit `-u`; falls es weiterhin fehlschlägt, notieren Sie den Fehler, statt davon auszugehen, dass die Verbindung funktioniert. |
| Bei der Rechnerverbindung der App tritt eine Zeitüberschreitung auf | Prüfen Sie, ob `-u` in den Serverargumenten der App dem Skriptpfad vorangestellt ist. Falls die Verbindung weiterhin fehlschlägt, überprüfen Sie den Serverstatus und den Fehler. |
| Das Tool ist im Chat nicht verfügbar | Prüfen Sie den Serverstatus und die aktivierten Tools unter **Installiert**, und prüfen Sie anschließend etwaige Berechtigungsabfragen oder Fehlermeldungen. Stellen Sie sicher, dass der Chat die Umgebung verwendet, in der der Server verfügbar ist. |
| Eine Antwort enthält keinen Tool-Aufruf | Bitten Sie ausdrücklich um das benannte Tool und überprüfen Sie dessen Aufruf. Werten Sie eine Antwort ohne Tool-Aufruf nicht als erfolgreiche Verbindung. |
| Bei einer Division durch null wird ein Fehler ausgegeben | Das ist beabsichtigt: Das Beispiel weist einen Divisor von null zurück. Verwenden Sie einen Divisor ungleich null, um ein erfolgreiches Ergebnis zu erhalten. |

Deaktiviere nicht die TLS-Überprüfung und teile keine Zugangsdaten, um einen Fehler zu umgehen.

## Zusammenfassung

Du hast gelernt, einen gehosteten HTTP-Server und einen lokalen stdio-Server zu konfigurieren,
und anschließend einen echten Tool-Aufruf von einer nicht verifizierten Antwort zu unterscheiden. Behalte
Authentifizierung, Tool-Berechtigungen und Protokollkompatibilität als separate Prüfungen
bei der Verbindung deiner eigenen Dienste.

Erklären Sie als abschließende Prüfung, warum ein erfolgreiches `add` Ergebnis nicht beweist, dass die App
verwendet `2026-07-28`: Eine kompatible Legacy-Verbindung könnte dasselbe Ergebnis liefern.
Wenn Sie fertig sind, deaktivieren oder entfernen Sie den Rechnerserver unter **Anpassen** >
**Installiert** wenn Sie ihn nicht mehr benötigen.

Zurück zur [Modulübersicht](../README.md#finish-the-journey) um ein
nächstes Projekt auszuwählen oder zu teilen, was du gelernt hast.

## Zusätzliche Ressourcen

- [GitHub-Copilot-App anpassen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referenz zur App-Repository-Konfiguration](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Verwendet `.github/github-app.yml` für App-Repository-Einstellungen; nehmen Sie nicht an, dass es sich um
  ein MCP-Server-Konfigurationsschema handelt.
- [Microsoft Learn MCP-Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP-Community-Kommunikationskanäle](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->