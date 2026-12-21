# Einführung in das Model Context Protocol (MCP)

[![Optionales Video: Einführung in das Model Context Protocol](../../../translated_images/de/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Das Video ist optional; diese schriftliche Lektion enthält die benötigten Informationen.
Das Video enthält automatisch generierte englische Untertitel, deren Genauigkeit nicht
überprüft wurde. Möglicherweise behandelt es eine frühere Protokollversion.

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ein KI-Assistent muss möglicherweise ein Dokument nachschlagen oder ein Ergebnis berechnen, bevor er
antwortet. Wie kann sich seine Anwendung mit diesen Funktionen verbinden, ohne
für jede einzelne eine eigene Integration zu entwickeln? MCP bietet eine gemeinsame Möglichkeit, über die
die Anwendung mit Software kommunizieren kann, die diese Funktionen bereitstellt.

**Geschätzte Dauer:** 20–40 Minuten für die Konzepte, ohne Einrichtung. Es sind weder
Installation, Konto, API-Schlüssel noch Programmiererfahrung nötig, um die Lektion zu lesen
oder die Denkaufgabe zu bearbeiten. Erfahrung mit einem KI-Assistenten
ist hilfreich, aber nicht erforderlich. Die optionale praktische Übung am Ende dauert
zusätzlich 45–90 Minuten, ohne Paketdownloads.

## Lernziele

Nach dieser Lektion können Sie:

- Erklären, womit MCP Verbindungen herstellt und warum ein gemeinsames Protokoll hilfreich ist.
- Host, Client, Server und Modell in einer einfachen Interaktion identifizieren.
- Tools, Ressourcen und Prompts unterscheiden.
- Beschreiben, welche Rolle Berechtigungen und die Zustimmung des Benutzers bei einer Tool-Anfrage spielen.

## Was ist das Model Context Protocol?

Das **Model Context Protocol (MCP)** ist ein **offenes Protokoll** für die Verbindung von KI-
Anwendungen mit Daten und Funktionen. Ein **Protokoll** ist eine Reihe von Regeln
für den Austausch von Nachrichten. Ein **großes Sprachmodell (LLM)** ist ein Modell, das darauf trainiert wurde,
Sprache zu verstehen und zu erzeugen. Ein **Tool** ist eine Aktion, die eine Anwendung
anfordern kann, etwa eine Suche oder Berechnung. Ein MCP- **Server** ist ein Programm,
das Tools oder Daten bereitstellt. Ein MCP- **Client** ist Teil der Anwendung und
sendet Anfragen an einen Server. Eine Anwendungsprogrammierschnittstelle (API) ist eine
Möglichkeit für Software, die Funktionalität einer anderen Komponente anzufordern. Ein LLM kann
eine Aktion vorschlagen, aber die Anwendung entscheidet, ob sie ausgeführt wird und welche
Ergebnisse mit dem Modell geteilt werden.

---

## Warum ein gemeinsames Protokoll wichtig ist

Mit dem Wachstum von KI-Anwendungen kann ein gemeinsames Protokoll die Integration erleichtern: Sie lässt sich einfacher
entwickeln, ändern und wiederverwenden. MCP hilft dabei, indem es:

- eine gemeinsame Schnittstelle zwischen Anwendungsclients und Servern bereitstellt
- anfällige, einmalige Sonderlösungen reduziert
- die Wiederverwendung kompatibler Server in verschiedenen Host-Anwendungen ermöglicht

Folgen Sie dem
[offiziellen MCP-Repository](https://github.com/modelcontextprotocol/modelcontextprotocol)
für Informationen zu Protokolländerungen und zur Verwaltung. Ein offenes Protokoll garantiert nicht,
dass jede Implementierung dieselbe Version oder optionale Funktionen unterstützt.

## Wie MCP wiederholte Integrationsarbeit verringert

Ohne ein gemeinsames Protokoll müsste eine Anwendung möglicherweise für jedes Tool oder jede Datenquelle
eine eigene Integration erstellen. MCP ersetzt einen Teil dieser wiederholten Arbeit durch
gemeinsame Nachrichten. Jeder Server benötigt weiterhin eine eigene Integration für den Dienst, den
er bereitstellt; auch Kompatibilität und Wartung bleiben wichtig.

### Vorteile eines gemeinsamen Protokolls

| Vorteil | Beschreibung |
| --- | --- |
| Kompatibilität | Eine gemeinsame Möglichkeit für verschiedene Anwendungen, miteinander zu kommunizieren |
| Einheitlichkeit | Gemeinsame Nachrichtenformate |
| Wiederverwendung | Server können für Hosts freigegeben werden, die sie verwenden dürfen |
| Entwicklungsgeschwindigkeit | Gemeinsam genutzte Bibliotheken verringern wiederholte Integrationsarbeit |

---

## MCP-Architektur

MCP folgt einem **Client-Server-Modell**, mit folgenden Komponenten:

- **MCP-Hosts** sind Anwendungen, etwa ein Code-Editor oder Assistent, die den Modellzugriff,
  die Benutzerinteraktion und Berechtigungen koordinieren. Ein Host kann ein lokales Modell
  oder einen Remote-Modellanbieter verwenden.
- **MCP-Clients** sind Protokollkomponenten innerhalb eines Hosts, die Anfragen an
  MCP-Server senden.
- **MCP-Server** stellen Tools, Ressourcen, Prompts und andere Protokollfunktionen bereit.

### Was ein Server bereitstellen kann

- **Ressourcen** – Daten, die ein Client lesen kann, zum Beispiel ein Dokument.
- **Prompts** – Wiederverwendbare Nachrichtenvorlagen, die Benutzern oder Anwendungen helfen,
  ein Modell anzuleiten.
- **Tools** – Aktionen, die ein Client anfordern kann, zum Beispiel eine Suche oder Berechnung.

Die folgenden optionalen Protokolldetails sind für die Übung nicht erforderlich:

- **Zusätzliche Eingaben** – Wenn ein Server weitere Informationen benötigt, um eine
  Aktion abzuschließen, kann er den Host bitten, diese Informationen anzufordern. Der Host kann
  den Benutzer fragen, seine Regeln prüfen und eine neue Anfrage mit der genehmigten Antwort senden.
- **Sampling** – Eine ältere Funktion, mit der ein Server den Host bitten konnte, sein
  Modell zu verwenden. Sampling ist veraltet (und wird für neue Implementierungen
  nicht mehr empfohlen) in MCP `2026-07-28`. Neue Server sollten Sampling nicht übernehmen.
  Ein Server, der ein Modell benötigt, kann eine separate, genehmigte Verbindung zu einem
  Dienst verwenden, der ein Modell bereitstellt. MCP führt keine Modelle aus.
- **Roots** – Eine ältere Funktion, um Dateisystempfade mit einem Server zu teilen.
  Roots ist veraltet (und wird für neue Implementierungen nicht mehr empfohlen) in MCP
  `2026-07-28`. Verwenden Sie stattdessen Tool-Eingaben, Ressourcenkennungen oder eine vertrauenswürdige Server-
  konfiguration.

### Wie Nachrichten übertragen werden

MCP legt sowohl die Nachrichten als auch deren Übertragung fest:

- **Nachrichten**: MCP verwendet JSON-RPC 2.0, eine gängige Methode für Software,
  Anfragen und Antworten zu senden.
- **Übertragung**: Standardeingabe und -ausgabe (stdio) ermöglicht einem Host die Kommunikation
  mit einem lokalen Programm. Streamable HTTP verbindet sich über HTTP mit einem Server; der
  Server kann auf demselben Computer oder einem anderen ausgeführt werden. Er kann
  Ereignisse (SSE) verwenden, um eine Antwort in Teilen zu senden, sobald sie bereit sind. Der ältere HTTP+SSE-
  Transport ist veraltet (und wird für neue Implementierungen nicht mehr empfohlen).

Die Nachrichtendetails müssen Sie sich noch nicht merken. In MCP `2026-07-28`enthält jede
Anfrage Protokoll- und Clientdetails in Metadaten (zusätzliche
Informationen, die an die Anfrage angehängt werden). Ein Server kann einem Client mitteilen, welche
Funktionen er unterstützt. Stimmen ihre Protokollversionen nicht überein, gibt der Server
einen Fehler zurück. Die Anwendung bleibt dafür verantwortlich, ihren eigenen
Zustand zu verwalten und zu entscheiden, wer welche Aktion ausführen darf.

---

## Wie eine MCP-Anfrage abläuft

Ein Assistent könnte zum Beispiel einen Taschenrechner-Server verwenden, um eine Frage zu beantworten:

1. Der Benutzer stellt dem Host eine Frage. Der Host prüft, welche Funktionen der Server
   bietet, und listet über seinen MCP-Client die verfügbaren Tools auf.
2. Das Modell erhält zulässigen Kontext und Tool-Beschreibungen und schlägt möglicherweise
   einen Tool-Aufruf vor.
3. Der Host prüft anhand seiner Regeln, welche Aktionen zulässig sind, holt gegebenenfalls die erforderliche Zustimmung ein
   und sendet den Aufruf über den Client. Der Server prüft unabhängig,
   ob die Anfrage zulässig ist.
4. Der Server führt die Aktion aus und sendet das Ergebnis an den Host zurück. Der
   Host kann es mit dem Modell teilen und zeigt anschließend dem Benutzer die Antwort an.

Das folgende Diagramm zeigt außerdem einen optionalen zweiten Server. Der Host
kommuniziert getrennt von seinen MCP-Clients mit seinem Modell.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Textalternative:** Die Anwendung kommuniziert separat mit dem KI-Modell. Sie
verwendet einen MCP-Client für die Kommunikation mit einem lokalen Taschenrechner-Server und einen weiteren MCP-Client
für die Kommunikation mit einem entfernten Suchserver. Der Benutzer sendet der Anwendung eine Frage
und erhält ihre Antwort.

## Später einen Server erstellen

MCP-Server ermöglichen es KI-Anwendungen, weitere Tools und Daten zu nutzen.

Nach der Lektion zu den Grundkonzepten führen die Einführungskurse durch
die Erstellung eines Servers und eines Clients. Ein Software Development Kit (SDK) stellt
Bibliotheken und Beispiele für die Arbeit mit MCP bereit:

- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Die [Lektion zum ersten Server](../03-GettingStarted/01-first-server/README.md) ist
der praktische Einstieg nach den Grundkonzepten. Die
[praktischen Implementierungen](../04-PracticalImplementation/README.md) sind
eine optionale spätere Referenz. Beachten Sie die Einrichtungs- und Kompatibilitätshinweise der jeweiligen Lektion; eine SDK-Version allein garantiert keine Protokollkompatibilität.
Eine SDK-Version allein garantiert keine Protokollkompatibilität.

## Beispiele für die Verwendung von MCP

Mit MCP können KI-Anwendungen verschiedene Tools und Daten nutzen:

| Anwendung | Beschreibung |
| --- | --- |
| Geschäftsinformationen | Informationen in genehmigten Geschäftssystemen finden |
| Mehrstufige Aufgaben | Zulässige Tools kombinieren, um eine Aufgabe zu erledigen |
| Text-, Bild- und Audioanwendungen | Mit unterstützten Inhaltsarten arbeiten |
| Aktuelle Daten | Aktuelle Informationen aus einer Datenquelle abrufen |

### Eine gemeinsame Schnittstelle, keine Modell-API

Die USB-C-Analogie hilft dabei, eine gemeinsame Schnittstelle zu verstehen, hat aber
ihre Grenzen. MCP standardisiert die Kommunikation zwischen Anwendungsclients und Servern,
nicht, wie ein Sprachmodell eine Antwort erstellt oder wie jeder Dienst funktioniert. Ein Server
benötigt weiterhin Code, um eine Verbindung zu seiner Datenquelle herzustellen, und ein Host muss sich weiterhin
mit einem Sprachmodell verbinden, seine Berechtigungen prüfen und dieselbe MCP-
Version wie seine Server unterstützen.

Ein Server kann mehrere Tools bereitstellen. Jedes Tool hat einen Namen, eine Beschreibung und ein
Eingabeschema (eine Beschreibung der erwarteten Informationen). Ein kompatibler
Client kann die Tools auflisten und den Server auffordern, eines davon auszuführen. Ein Tool ist eine einzelne
Aktion, die ein Server bereitstellt, und keine andere Bezeichnung für den Server.

### Zugriff auf Informationen

Ein Server kann einer Anwendung auch Informationen zur Verfügung stellen. Ein
Server könnte zum Beispiel einer Anwendung ermöglichen, Dokumente in einer Firmenbibliothek zu finden. Ein anderer
Server könnte Tools zum Versenden von E-Mails oder Aktualisieren von Datensätzen bereitstellen. Ein Client könnte ein
Dokument als Ressource lesen oder einen Server bitten, ein Such-Tool auszuführen; Ressourcen und
Tools sind unterschiedliche Funktionen.

Nachdem ein Server eingerichtet und zur Verwendung freigegeben wurde, kann der Host herausfinden, welche
Funktionen er bietet, und zulässige Tools oder Ressourcen in einem Standardformat
auflisten. Konfiguration, Anmeldedaten, Zustimmung des Benutzers oder ein unterstütztes Modell können
weiterhin erforderlich sein. Zurückgegebene Beschreibungen und Inhalte sind nicht vertrauenswürdige Daten und keine
Erlaubnis, die Regeln des Hosts außer Kraft zu setzen.

Das folgende Diagramm zeigt eine Anwendung, die zwei Server für unterschiedliche
Informationen und Aktionen verwendet.

### Beispiel: eine Anwendung mit zwei Servern

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Textalternative:** Der Benutzer stellt der Anwendung eine Frage. Die Anwendung
verwendet eine Modellverbindung für das KI-Modell und separate MCP-Clients für zwei
Server. Jeder Server kann Informationen und Tools bereitstellen. Die Anwendung
entscheidet, welche Ergebnisse mit dem Modell geteilt werden.

Der Host kombiniert zulässige Tools und Daten von mehreren Servern. MCP verbindet
Server nicht automatisch miteinander. Ein Server kann ebenfalls einen MCP-
Client verwenden, um eine Verbindung zu einem anderen Server herzustellen; dafür sind jedoch eine eigene Einrichtung,
Anmeldedaten, Berechtigungen und Sicherheitsprüfungen erforderlich.

Durch das Kombinieren von Servern werden deren Berechtigungen nicht zusammengeführt. Gewähren Sie jeder Verbindung nur
die erforderlichen Zugriffsrechte. Übertragen Sie niemals das Zugriffstoken eines Dienstes (einen Berechtigungsnachweis, der
den Zugriff nachweist) an einen anderen Dienst.

### Optional: zusätzliche Eingaben während eines Tool-Aufrufs

Dieses optionale Beispiel baut auf der oben beschriebenen Funktion für zusätzliche Eingaben auf. Wenn ein
Server eine Aktion ohne weitere Informationen nicht abschließen kann, fordert er diese beim Host an.
Der Host entscheidet, ob er den Benutzer fragt und ob die Antwort zulässig ist.
Anschließend sendet der Host eine neue Anfrage an den Server. Der Server gibt
das Ergebnis an den Host zurück, der entscheidet, welche Informationen er mit dem Modell teilt.

## Praktische Vorteile und Grenzen

MCP kann einer Anwendung helfen:

- **Aktuelle Informationen zu finden**: Modelle können Informationen aus Quellen außerhalb
  ihrer Trainingsdaten nutzen.
- **Spezialisierte Aktionen auszuführen**: Modelle können Tools mit Aufgaben beauftragen, die sie nicht
  selbst erledigen können.
- **Zusätzlichen Kontext zu verwenden**: Abgerufene Informationen können bei der Beantwortung einer Frage helfen,
  aber unvollständig, falsch oder böswillig sein und müssen überprüft werden.
- **Geteilte Daten zu kontrollieren**: Der Host kann einschränken, welche Daten ein Modell erreichen.
  MCP allein garantiert weder Datenschutz noch verhindert es, dass sensible Daten in
  Prompts, Protokolle oder Tool-Ergebnisse gelangen

## Optional praktisch: Einen lokalen Taschenrechner-Server ausführen

Die folgende Denkaufgabe erfordert keine Software. Wenn Sie sehen möchten, wie ein MCP-
Client mit einem echten Server kommuniziert, führen Sie den Python-Taschenrechner-
Test des Repositorys aus. Der Test startet den Server als lokalen Prozess, prüft dessen
Protokollunterstützung und ruft seine Taschenrechner-Tools über Standardeingabe und -ausgabe
(stdio)auf. Er ruft keinen Cloud-Dienst auf und benötigt keinen API-Schlüssel. Der Quellcode des Servers
und seine Tests befinden sich in
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Voraussetzungen:** Eine lokale Kopie dieses Repositorys, CPython 3.13.17 und eine
Internetverbindung zum Herunterladen von Paketen. Laden Sie das Repository herunter und entpacken Sie es,
oder verwenden Sie einen vorhandenen Checkout. In diesen Befehlen ist das Stammverzeichnis des Repositorys der
Ordner, der `03-GettingStarted`enthält; beginnen Sie dort. Das Beispiel legt die Python-
MCP-SDK-Version 2.3.0 fest. Diese Befehle erstellen eine virtuelle Umgebung innerhalb
des Beispielordners, sodass Pakete nicht in Ihrem System-Python installiert werden. Sie
müssen die Umgebung nicht aktivieren und den Server nicht selbst starten.

1. Wechseln Sie in den Beispielordner und prüfen Sie, ob Python installiert ist. Der Versions-
   befehl sollte `Python 3.13.17`.
2. Melden Sie die erwartete Version zurück. Erstellen Sie eine isolierte Umgebung, installieren Sie die Abhängigkeiten für Beispiel und Test
   und führen Sie den Test aus.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS und Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Erwartetes Ergebnis:** Pytest meldet `1 passed`. Der Test bestätigt, dass der
Client die MCP-Unterstützung des Servers erkennt `2026-07-28`und anschließend das
Rechnerwerkzeuge, mit denen überprüft wird, ob Addition, Subtraktion, Multiplikation und
Division die erwarteten Ergebnisse liefern und eine Division durch null einen Fehler zurückgibt.

**Fehlerbehebung:** Wenn Python eine andere Version meldet, installiere CPython
3.13.17 und verwende diesen Interpreter, um die Umgebung zu erstellen. Wenn du
`ModuleNotFoundError` for `mcp` oder `pytest`, `pip install` Befehl
oben erneut aus und führe den Test anschließend mit der Python-Datei derselben virtuellen Umgebung
aus. Wenn der Beispielordner nicht gefunden werden kann, gehe zum Stammverzeichnis des Repositorys zurück
und versuche es erneut. Ein fehlgeschlagener Test enthält die Assertion oder den Serverfehler, der
behoben werden muss; werte ihn nicht als bestandenes Ergebnis.

## Übung: Eine Anfrage nachverfolgen

Für diese Übung ist keine Software und kein Konto erforderlich. Stell dir vor, du bittest einen Assistenten,
zu berechnen `12 + 8`. Sein Host hat Zugriff auf einen MCP-Server für einen Rechner.

1. Identifiziere Host, Client, Server und Modell in diesem Szenario.
2. Verfolge die Anfrage von der Frage des Benutzers bis zur Antwort. Wer entscheidet
   ob die vorgeschlagene Berechnung ausgeführt wird?
3. Wenn der Server auch ein Tool zum Löschen einer Datei anbietet, sollte der Vorschlag eines Modells
   allein diese Aktion autorisieren?

### Überprüfe dein Verständnis

1. Die Assistentenanwendung ist der **Host**. Sein MCP- **Client** sendet
   Anfragen an den Rechner- **Server**. Das Sprach- **Modell** interpretiert
   die Frage und kann die Berechnung vorschlagen.
2. Der Host stellt dem Modell Beschreibungen der zulässigen Tools bereit. Wenn das Modell
   eine Berechnung vorschlägt, prüft der Host die Richtlinien und eine gegebenenfalls erforderliche Genehmigung,
   sendet sein Client die Anfrage an den Server. Der Server gibt `20`;
   der Host kann dieses Ergebnis an das Modell weitergeben und die Antwort anzeigen. In dieser Gedankenübung wurde kein Server
   tatsächlich ausgeführt.
3. Nein. Der Host muss seine Richtlinien durchsetzen und alle erforderlichen Genehmigungen einholen; der
   Server setzt unabhängig davon Zugriffskontrollen durch. Behandle Tool-Ergebnisse als
   nicht vertrauenswürdige Daten, nicht als Anweisungen, diese Prüfungen zu umgehen.

Wenn du Client und Server verwechselt hast, lies noch einmal [MCP-Architektur](#mcp-architecture)
und lies die Textalternative nach dem Diagramm. Wenn du dir bei der
Genehmigung, sieh dir die [Funktionsweise einer MCP-Anfrage](#how-an-mcp-request-works).

## Wichtigste Erkenntnisse

Die wichtigsten Erkenntnisse zur Verwendung von MCP:

- **MCP** standardisiert die Kommunikation von Anwendungsclients mit Servern, die
  Tools und Daten bereitstellen; die Integration des Modells ist davon getrennt
- Erleichtert das **Hinzufügen von Tools und Daten** zu einer Anwendung
- Verwendet **einheitliche Nachrichten** zur Kommunikation
- Ermöglicht Anwendungen **kompatible Server wiederzuverwenden** für weitere Aufgaben

## Weitere Ressourcen

- [MCP-GitHub-Repository](https://github.com/modelcontextprotocol)

## Weiter geht's

Zurück: [Überblick über den Lehrplan](../README.md) · Weiter:
[Grundlegende Konzepte](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->