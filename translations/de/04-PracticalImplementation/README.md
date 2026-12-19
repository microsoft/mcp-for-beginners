# Praktische Implementierung

[![MCP-Anwendungen erstellen, testen und bereitstellen](../../../translated_images/de/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Verwenden Sie den unten stehenden versionierten Quellcode, wenn das Video ältere SDK-Syntax zeigt.

In diesem Kapitel werden MCP-Konzepte in funktionierende Tools, Ressourcen, Prompts und
Clients umgesetzt. Beginnen Sie mit einem lokalen Beispiel, testen Sie dessen Protokollverhalten und
berücksichtigen Sie anschließend die zusätzlichen Kontrollen, die für eine Remote-Bereitstellung erforderlich sind.

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzte Übungszeit:** 60–120 Minuten,
ohne Einrichtung, Downloads und Bereitstellung von Cloud-Ressourcen.

## Vor dem Start

Schließen Sie zuerst die Lektionen zu [Tests](../03-GettingStarted/08-testing/README.md) und
[Bereitstellung](../03-GettingStarted/09-deployment/README.md) ab.
Sie sollten einen lokalen Server starten, mit einem Client ein Tool aufrufen und
erklären können, warum der Remote-Zugriff Authentifizierung und Autorisierung erfordert. Wählen Sie
eine Sprache, die Sie lesen können; Sie müssen nicht jede Laufzeitumgebung installieren.

Ein **SDK** ((Software Development Kit)) ist eine Sammlung von Bibliotheken zur Entwicklung von
Software. **stdio** (Standardeingabe/und -ausgabe) ermöglichen einem Client den Nachrichtenaustausch
mit einem Prozess, den er startet. Ein **Cache** speichert ein Ergebnis, damit es möglicherweise wiederverwendet werden kann;
Cache-Metadaten geben einem Client an, ob und wie lange er es wiederverwenden darf. Ein
**Gateway** befindet sich zwischen einem Client und einem Server und kann Netzwerkanfragen prüfen oder weiterleiten
.

## Lernziele

Am Ende dieser Lektion können Sie:

- MCP-Funktionen mit einem offiziellen SDK implementieren.
- Tatsächliche Client-Server-Interaktionen debuggen und testen.
- Wiederverwendbare Tools, Ressourcen und Prompts erstellen.
- Einen Workflow entwerfen, der mehrere Tools kombiniert.
- Paginierung, Fehlerbehandlung und Grenzen der Remote-Bereitstellung erklären.

## Übung: Wählen Sie ein Beispiel

1. Wählen Sie eine Zeile aus und befolgen Sie die Anweisungen zur Einrichtung und zum Testen. Python ist ein
   guter Einstieg, wenn Sie Server und Client gemeinsam betrachten möchten.
2. Suchen Sie ein registriertes Tool und verfolgen Sie dessen Eingaben durch den Client-Aufruf
   bis zum Ergebnis. Suchen Sie anschließend eine Ressource oder einen Prompt, falls das Beispiel einen solchen bereitstellt.
3. Führen Sie in den Tests des Beispiels eine Prüfung mit ungültigen Eingaben durch. Stellen Sie fest, ob der
   Fehler ein Validierungsfehler, ein Tool-Fehler oder ein Verbindungsproblem ist.
4. Kehren Sie anschließend zur Übung und zum Wissenstest weiter unten zurück.

In den READMEs der Beispiele werden PowerShell-Befehle verwendet; führen Sie sie in den angegebenen
Verzeichnissen aus. Einrichtung und Abhängigkeiten unterscheiden sich je nach Sprache.

| Beispiel | SDK-Ziel | Laufzeitumgebung | Schwerpunkt |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET-SDK `10.0.404` | HTTP-Server und lokale Aspire-Orchestrierung |
| [Java](samples/java/containerapp/README.md) | Java-SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-Integration und Anbietergrenzen |
| [JavaScript](samples/javascript/README.md) | Modularer Server/Client `2.4.0` | Node.js `26.14.0` | Completion-Tool, Ressourcenvorlage, Ereignisse |
| [TypeScript](samples/typescript/README.md) | Modularer Server/Client `2.4.0` | Node.js `26.14.0` | Typisiertes Gegenstück und gemeinsame Protokolltests |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tools, Ressourcen, Prompts, vollständiger Client |
| [Paginierung](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Begrenzte Katalogseiten und validierte Cursor |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` und `cacheScope` Hinweise, Cache-Modi, gemeinsam genutzte Speicher |

Dies sind Prüfziele und keine Garantie dafür, dass jeder externe Host oder
Dienst diese Revision unterstützt. SDK-Releases und Protokollrevisionen haben
unterschiedliche Versionsnummern. Befolgen Sie die Einrichtungs- und Prüfhinweise des jeweiligen Beispiels.

Die Completion-Tools für Node und Python verwenden `demo-model` und simulierte Antworten.
Sie rufen keinen Anbieter auf und belegen weder die Qualität eines echten Modells noch Latenz oder Tokenverbrauch.
Wo zutreffend, simulieren Tests die Anbietergrenzen; Live-Aufrufe von Cloud-Diensten
sind separate Prüfungen.

Offizielle Referenzen:

- [SDK-Übersicht](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuelle Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/)

## Servergrundbausteine implementieren

**Ressourcen** stellen Kontext über URIs bereit. Listen Sie Ressourcen oder Ressourcenvorlagen auf und
lesen Sie anschließend eine bestimmte URI. Das Python-Beispiel stellt `models://` sowie eine
`greeting://{name}` Vorlage bereit. Für den Zugriff auf Ressourcen ist weiterhin eine Autorisierung erforderlich, wenn
die Daten nicht öffentlich sind.

**Prompts** stellen wiederverwendbare Nachrichten bereit, die eine Anwendung einem
Modell präsentieren kann. Der Python-Prompt `review_code` fügt den bereitgestellten Code in eine Prüfanforderung ein;
er führt den Code nicht aus und nimmt die Prüfung nicht selbst vor.

**Tools** stellen aufrufbare Vorgänge mit Eingabeschemas bereit. Ein Modell kann einen
Aufruf vorschlagen, aber der Host kontrolliert die Ausführung, die Zustimmung des Benutzers und den Zugriff. Validieren Sie
Argumente, autorisieren Sie den angeforderten Vorgang und geben Sie bei einem
Fehler eine sichtbare Fehlermeldung zurück. Die Schema-Validierung allein autorisiert keine Aktion.

Lesen Sie den verlinkten Quellcode, statt ältere `.tool(...)`, Initialisierungs-
oder Fragmente für Rückrufe vom Server zum Client zu kopieren. Die Node-Beispiele verwenden eine modulare SDK-
Registrierung und den modernen `serveStdio` Einstiegspunkt. Der Python-Client fixiert
die Revision und sendet die Erkennung explizit, wodurch der synthetische Cache für die Erkennung mit fixierter Revision des SDK umgangen wird.
des SDK umgangen wird.

## Protokollverhalten testen

Das moderne Protokoll verwendet weder `initialize`,
`notifications/initialized`noch `Mcp-Session-Id`. Jede Anfrage enthält ihre
Version und Client-Metadaten. Server implementieren `server/discover`, geben
Server-Metadaten zurück und lehnen nicht unterstützte Revisionen ab.

Die Tests starten echte Clients und Server. Einige tauschen Nachrichten zwischen
Prozessen über stdio aus; andere senden HTTP-Anfragen an eine Loopback-Adresse, die
auf dem eigenen Rechner bleibt. Einige Tests prüfen auch die ursprünglichen Nachrichten,
einschließlich Ergebnistyp und Cache-Metadaten, statt nur die formatierte Darstellung des Inspectors
zu betrachten.

Die gemeinsame Node-Suite installiert beide Sprachvarianten, baut TypeScript
und wird einmal mit JavaScript ausgeführt. Die Python-Suite startet außerdem die Programme für Paginierung
und Caching. Die genauen Befehle findest du in den jeweiligen READMEs.

Bei stdio-Servern dürfen keine Logs auf stdout ausgegeben werden. Untersuche einen Fehler, bevor du es erneut versuchst;
wird ein Schreibvorgang ohne Anwendungsschlüssel für den Vorgang und Abgleich wiederholt, kann sich
seine Nebenwirkung wiederholen. Ein Anwendungsschlüssel für den Vorgang ist eine Kennung, mit der die Anwendung
Wiederholungen desselben Schreibvorgangs erkennt; der Server muss sie prüfen und speichern,
damit dieser Schutz funktioniert. Beim Abgleich wird geprüft, ob der
Schreibvorgang bereits wirksam war, bevor entschieden wird, was als Nächstes zu tun ist. Für größere
Beispiele folge der [Paginierungsübung](pagination/README.md).

## Inspector-CLI einrichten

Inspector ist ein optionales Tool zum Senden von Anfragen an einen MCP-Server; die
Beispieltests benötigen es nicht. Folge den [Anweisungen zum Erstellen aus dem Quellcode](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
um Inspector zu erstellen `2.18.0`, und lege dann den CLI-Pfad in PowerShell fest:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Wechsle zurück in das ausgewählte Beispielverzeichnis und führe die dort dokumentierten CLI-Befehle aus.
Gib immer `--protocol-era modern`an: Ad-hoc-Befehle verwenden andernfalls standardmäßig
legacy. `--connect-timeout 15000` dauert Millisekunden. Verwende eine Variadic-
`--tool-arg` Option für mehrere `key=value` Argumente.

Damit wird die CLI erstellt, nicht die interaktive Webanwendung. Verwende nur
nicht sensible Beispieldaten und prüfe Abhängigkeiten, bevor du private Daten verwendest.

## Eine Remote-Bereitstellung absichern

Lokale stdio-Beispiele setzen einen vertrauenswürdigen Prozessstart voraus. Einen
Netzwerk-Listener vorzuschalten, fügt nicht automatisch Authentifizierung oder Autorisierung hinzu.
Bei Streamable HTTP muss jede Anfrage übereinstimmende `Mcp-Method` und, sofern
erforderliche, `Mcp-Name` Header enthalten. Ein Gateway muss den Body und erforderliche
Metadaten erhalten, die passende Authentifizierungsanforderung validieren oder weiterleiten und
darf die entfernte Sitzungs-ID oder den veralteten `/sse` Ablauf nicht wieder einführen.

Azure API Management ist ein Beispiel für ein Gateway. Es kann Richtlinien anwenden und
Anfrageraten begrenzen, doch der Server muss weiterhin prüfen, ob ein Token für ihn ausgestellt wurde
und ob der Aufrufer den angeforderten Vorgang ausführen darf. Leite kein
Token, das für eine andere Ressource bestimmt ist, direkt an einen nachgelagerten Dienst weiter.
Entferne Anmeldedaten und sensible Anfrageinhalte aus Logs.

Führe diese Bereitstellungsübung aus, nachdem das lokale Beispiel erfolgreich läuft:

1. Wähle das HTTP-Beispiel aus und dokumentiere den tatsächlichen Port, Endpunkt und die Laufzeitumgebung.
2. Verpacke den aktuellen Quellcode, nicht eine veraltete externe Vorlage, von der angenommen wird, dass sie
   protokollkompatibel ist. Bewahre Geheimnisse im Geheimnisspeicher der Plattform auf.
3. Richte HTTPS und Autorisierung ein, bevor du den öffentlichen Zugriff freigibst. Prüfe, ob
   das Token für diesen Server bestimmt ist und nur die Berechtigungen gewährt, die
   der Aufrufer benötigt.
4. Konfiguriere die Verarbeitung von Gateway-Anfrage-/Headern und begrenzte Anfragegrößen,
   Ausführungsdauer und Raten.
5. Prüfe mit einem echten SDK-Client die Erkennung und einen zulässigen Vorgang über
   das Gateway. Prüfe außerdem, ob fehlende Tokens, falsche Zielgruppen, unzureichende
   Berechtigungen und widersprüchliche Methoden-/Namensheader fehlschlagen.
6. Teste die Bereinigung, den Austausch von Anmeldedaten und die Beobachtbarkeit, ohne
   Tokens oder private Rohdaten zu protokollieren.

Die lokalen Beispiele konfigurieren weder eine Remote-Bereitstellung noch einen Identitätsanbieter
oder eine Gateway-Richtlinie. Überprüfe alles einzeln, bevor du einen Dienst öffentlich zugänglich machst.
Die Bereitstellung von Ressourcen kann Kosten verursachen; verwende ein Testabonnement und bereinige
die Ressourcen.

Siehe die [Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und die [Sicherheitslektionen](../02-Security/README.md) vor der Bereitstellung.

## Übung

Entwirf einen Workflow für ein Problem aus deinem Fachgebiet:

1. Bestimme drei oder vier nützliche Vorgänge und die dafür erforderlichen Berechtigungen.
2. Zeichne auf, wie Host, Modellanbieter, MCP-Client und Server interagieren.
3. Implementiere einen Vorgang mit dem tatsächlichen SDK-Muster eines ausführbaren Beispiels.
4. Füge eine Eingabeaufforderung hinzu, die beschreibt, wie der Vorgang verwendet wird, ohne zusätzliche Befugnisse zu gewähren.
5. Teste erfolgreiche Ausführung, ungültige Eingaben, Ablehnung und eine wiederholte Anfrage.
6. Entscheide, für welchen Zustand ein explizites Handle, ein Ablaufdatum oder ein Schlüssel für den Vorgang nötig ist.

## Überprüfe dein Verständnis

1. Worin unterscheiden sich ein Tool, eine Ressource und eine Eingabeaufforderung?
2. Warum berechtigt eine Schema-Validierung allein keinen Tool-Aufruf?
3. Was muss ein Client mit einem Paginierungscursor tun?

**Überprüfung:** Ein Tool führt einen Vorgang aus, eine Ressource liefert Kontext und eine
Eingabeaufforderung stellt wiederverwendbare Nachrichten bereit. Die Autorisierung entscheidet gesondert, ob
der Aufrufer den Vorgang ausführen darf. Gib den Cursor unverändert zurück, bis
der Server keinen weiteren Cursor mehr zurückgibt.

## Zusammenfassung und nächste Schritte

Du hast einen lokalen MCP-Vorgang nachvollzogen und betrachtet, was sich an einer Netzwerk-
grenze ändert. Fahre mit [Paginierung](pagination/README.md) und
[Caching](caching/README.md) fort, um gezielte optionale Übungen zu absolvieren, und wende anschließend an, was
du in
[bewährten Vorgehensweisen](../08-BestPractices/README.md) und
[Fallstudien](../09-CaseStudy/README.md)gelernt hast. Für einen tiefergehenden optionalen Abschnitt siehe
[fortgeschrittene Themen](../05-AdvancedTopics/README.md).

**Vorherige Lektion:** [MCP-Server bereitstellen](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->