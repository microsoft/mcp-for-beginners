# MCP-Grundkonzepte: Hosts, Clients und Server

**Zurück:** [Einführung in MCP](../00-Introduction/README.md) ·
**Weiter:** [Die Überarbeitung vom 2026-07-28](./mcp-2026-07-28.md)

Diese Lektion bezieht sich auf [die MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP-Grundkonzepte](../../../translated_images/de/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Wähle das Bild oben aus, um das optionale Video zur Lektion anzusehen. Es zeigt möglicherweise eine
frühere Protokollversion; orientiere dich für das aktuelle Anforderungsmodell an dieser Lektion.

Das [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
bietet Anwendungen eine standardisierte Möglichkeit, eine Verbindung zu externen Tools und
Daten herzustellen. Ein großes Sprachmodell (LLM) kann die Verwendung eines Tools vorschlagen, aber die
Anwendung entscheidet, ob die Anfrage gesendet wird und welche Daten weitergegeben werden.

**Voraussetzung:** Lies die [Einführung](../00-Introduction/README.md). Es ist keine
Programmierumgebung, kein Konto und keine vorherige MCP-Erfahrung für die
konzeptionelle Übung erforderlich.

**Geschätzte Dauer:** 20–40 Minuten, Einrichtung und Downloads ausgenommen. Lies die
Architektur, Server-Primitiven, den Informationsfluss und die wichtigsten Erkenntnisse und
bearbeite anschließend die Übung. Die Protokolldetails und sprachspezifischen Codebeispiele sind
optionales Referenzmaterial; kehre nach der ersten Server-Lektion zu ihnen zurück.

## Wichtige Begriffe

- **Protokoll:** vereinbarte Regeln für den Nachrichtenaustausch.
- **Host:** die Anwendung, die du verwendest. Ihr **Client** sendet MCP-Nachrichten an einen
  **Server**, ein Programm, das Funktionen bereitstellt.
- **Transport:** wie Nachrichten übertragen werden. Standardeingabe/-ausgabe (stdio) verbindet
  lokale Prozesse; Streamable HTTP überträgt Nachrichten über HTTP.
- **JSON-RPC:** ein Format für in JSON verfasste Anfragen und Antworten. Ein
  **Schema** beschreibt die Struktur und Einschränkungen von Daten, etwa von Tool-Eingaben.
- **Funktion:** eine unterstützte Funktion. **Erkennung** ermöglicht einem Client herauszufinden, was ein
  Server unterstützt; ein **URI** ist eine Kennung für eine Ressource.
- **Anfrage mit mehreren Rundreisen (MRTR):** eine Anfrage, bei der der Server ein Ergebnis zurückgibt, für das
  Eingaben benötigt werden, und der Client es mit den angeforderten Eingaben erneut versuchen kann.

## Zentrale Lernziele

Am Ende dieser Lektion kannst du:

- die MCP-Client-Server-Architektur verstehen.
- die Rollen und Verantwortlichkeiten von Hosts, Clients und Servern erkennen.
- die Kernfunktionen analysieren, die MCP zu einer flexiblen Integrationsschicht machen.
- nachvollziehen, wie Informationen im MCP-Ökosystem fließen.
- eine sichere Tool-Anfrage beschreiben und dein Verständnis anhand eines Beispiels überprüfen.

## MCP-Architektur: ein genauerer Blick

Das MCP-Ökosystem basiert auf einem Client-Server-Modell. Diese modulare Struktur ermöglicht es KI-Anwendungen, effizient mit Tools, Datenbanken, APIs und kontextbezogenen Ressourcen zu interagieren. Sehen wir uns die zentralen Komponenten dieser Architektur genauer an.

Im Kern folgt MCP einer Client-Server-Architektur, in der eine Host-Anwendung eine Verbindung zu mehreren Servern herstellen kann:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP-Hosts**: Programme wie VSCode, Claude Desktop, IDEs oder KI-Tools, die über MCP auf Daten zugreifen möchten
- **MCP-Clients**: Protokollkomponenten, die eine logische Beziehung
  zu einem Server aufrechterhalten; MCP- `2026-07-28` Anfragen sind nicht von einer dauerhaft bestehenden
  Verbindung oder Sitzung abhängig
- **MCP-Server**: Leichtgewichtige Programme, die jeweils bestimmte Funktionen über das standardisierte Model Context Protocol bereitstellen
- **Lokale Datenquellen**: Dateien, Datenbanken und Dienste auf deinem Computer, auf die MCP-Server sicher zugreifen können
- **Remote-Dienste**: Externe Systeme, die über das Internet verfügbar sind und mit denen sich MCP-Server über APIs verbinden können.

Die MCP-Spezifikation ist ein sich weiterentwickelnder Standard mit datumsbasierter Versionierung
(im Format YYYY-MM-DD). Die derzeit stabile Protokollversion ist **2026-07-28**
(Stand: 3. Dezember 2026). Siehe die
[Protokollspezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktuelle Version:** MCP `2026-07-28` macht das Protokoll zustandslos auf der
> Transportschicht, indem der `initialize` Handshake und Protokoll-Sitzungs-IDs entfernt werden. Außerdem wird ein Erweiterungs-Framework formalisiert und
> Roots, Sampling und Logging werden zugunsten neuerer Muster als veraltet eingestuft. Siehe
> die
> [Änderungen in MCP: Die Spezifikation vom 2026-07-28](./mcp-2026-07-28.md)
> für eine Erklärung und Hinweise zur Migration. Die optionalen Codebeispiele unten
> 2026-07-28 `2026-07-28`; die Versionslektion kennzeichnet den historischen Vergleich.

### 1. Hosts

Im Model Context Protocol (MCP), **sind Hosts** KI-Anwendungen, die als primäre Schnittstelle dienen, über die Nutzer mit dem Protokoll interagieren. Hosts koordinieren mehrere MCP-Server über dedizierte Clients – eine logische Client-Beziehung pro Server. Beispiele für Hosts sind:

- **KI-Anwendungen**: Claude Desktop, Visual Studio Code, Claude Code
- **Entwicklungsumgebungen**: IDEs und Code-Editoren mit MCP-Integration  
- **Benutzerdefinierte Anwendungen**: speziell entwickelte KI-Agenten und Tools

**Hosts** sind Anwendungen, die Interaktionen mit KI-Modellen koordinieren. Sie:

- **Orchestrieren KI-Modelle**: führen LLMs aus oder interagieren mit ihnen, um Antworten zu generieren und KI-Workflows zu koordinieren
- **Verwalten Client-Beziehungen**: erstellen und verwalten einen MCP-Client für jeden MCP-
  Server, den der Host verwendet
- **Steuern die Benutzeroberfläche**: steuern Gesprächsabläufe und Nutzerinteraktionen und stellen Antworten dar  
- **Setzen Sicherheitsvorgaben durch**: steuern Berechtigungen, Sicherheitsbeschränkungen und Authentifizierung
- **Verwalten die Zustimmung der Nutzer**: verwalten die Zustimmung der Nutzer zur Datenweitergabe und Tool-Ausführung

### 2. Clients

**Clients** sind Protokollkomponenten, die ein Host für bestimmte MCP-
Server erstellt. Dies ist eine logische Eins-zu-eins-Beziehung und keine Voraussetzung für eine
dauerhafte Netzwerkverbindung. In MCP `2026-07-28`ist
jede Anfrage in sich abgeschlossen und kann von jeder Serverinstanz verarbeitet werden.

**Clients** sind Verbindungskomponenten innerhalb der Host-Anwendung. Sie:

- **Protokollkommunikation**: senden JSON-RPC-2.0-Anfragen, zum Beispiel `tools/call`, `resources/read`, und `prompts/get`; eine Chatnachricht eines Nutzers ist nicht selbst eine MCP-Anfrage
- **Erkennung von Funktionen**: verwenden `server/discover` , um die unterstützten Funktionen eines Servers kennenzulernen
  , Protokollversionen und Erweiterungen
- **Tool-Ausführung**: senden vom Host autorisierte Tool-Aufrufe und geben deren Ergebnisse an den Host zurück
- **Echtzeitaktualisierungen**: aktivieren unterstützte Änderungsbenachrichtigungen bei Bedarf `subscriptions/listen`
- **Antwortverarbeitung**: dekodieren Protokollergebnisse; der Host entscheidet, was das Modell und die Benutzeroberfläche erhalten

### 3. Server

**Server** sind Programme, die MCP-Clients Kontext, Tools und Funktionen bereitstellen. Sie können lokal ausgeführt werden (auf demselben Computer wie der Host) oder remote (auf externen Plattformen)und sind dafür zuständig, Client-Anfragen zu verarbeiten und strukturierte Antworten bereitzustellen. Server stellen bestimmte Funktionen über das standardisierte Model Context Protocol bereit.

**Server** sind Dienste, die Kontext und Funktionen bereitstellen. Sie:

- **Registrierung von Funktionen**: registrieren und veröffentlichen verfügbare Primitive (Ressourcen, Prompts und Tools) für Clients
- **Verarbeitung von Anfragen**: empfangen und führen Tool-Aufrufe, Ressourcenanfragen und Prompt-Anfragen von Clients aus
- **Bereitstellung von Kontext**: stellen Kontextinformationen und Daten bereit, um die Antworten des Modells zu verbessern
- **Zustandsverwaltung**: verwalten den Anwendungszustand mit expliziten Handles, die
  bei Bedarf in Anfragen übergeben werden; MCP `2026-07-28` kennt keine Protokoll-Sitzungen
- **Echtzeitbenachrichtigungen**: senden Änderungsbenachrichtigungen nur an Clients, die sie über `subscriptions/listen`aktiviert haben; der Fortschritt einer Anfrage bleibt im Antwort-Stream der ursprünglichen Anfrage

Jeder kann Server entwickeln, um Modellfunktionen um spezialisierte Funktionalität zu erweitern. Sie unterstützen sowohl lokale als auch entfernte Bereitstellungsszenarien.

### 4. Server-Primitiven

Server im Model Context Protocol (MCP) stellen drei zentrale **Primitive** bereit, die die grundlegenden Bausteine für umfangreiche Interaktionen zwischen Clients, Hosts und Sprachmodellen definieren. Diese Primitive legen fest, welche Arten von Kontextinformationen und Aktionen über das Protokoll verfügbar sind.

MCP-Server können eine beliebige Kombination der folgenden drei zentralen Primitive bereitstellen:

#### Ressourcen

**Ressourcen** sind Datenquellen, die KI-Anwendungen Kontextinformationen bereitstellen. Sie stehen für statische oder dynamische Inhalte, die das Verständnis und die Entscheidungsfindung von Modellen verbessern können:

- **Kontextdaten**: strukturierte Informationen und Kontext für die Verarbeitung durch KI-Modelle
- **Wissensdatenbanken**: Dokumentenarchive, Artikel, Handbücher und Forschungsarbeiten
- **Lokale Datenquellen**: Dateien, Datenbanken und lokale Systeminformationen  
- **Externe Daten**: API-Antworten, Webdienste und Daten aus entfernten Systemen
- **Dynamische Inhalte**: Echtzeitdaten, die sich entsprechend externen Bedingungen aktualisieren

Ressourcen werden durch URIs gekennzeichnet und können über `resources/list` ermittelt sowie über `resources/read` Methoden abgerufen werden:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Diese URIs sind beispielhafte Kennungen und keine Aufforderungen, auf diese Systeme zuzugreifen.
Parametrisierte Ressourcen werden über `resources/templates/list`.
Der Host entscheidet, welche Ressourceninhalte in den Modellkontext aufgenommen werden.

#### Prompts

**Prompts** sind wiederverwendbare Vorlagen, die bei der Strukturierung von Interaktionen mit Sprachmodellen helfen. Sie bieten standardisierte Interaktionsmuster und vorgefertigte Workflows:

- **Vorlagenbasierte Interaktionen**: vorstrukturierte Nachrichten und Gesprächseinstiege
- **Workflow-Vorlagen**: standardisierte Abläufe für häufige Aufgaben und Interaktionen
- **Few-Shot-Beispiele**: beispielbasierte Vorlagen für Modellanweisungen
- **Vom Host ausgewählte Anweisungen**: Vorlagen, die der Host in den Modellkontext aufnehmen kann – keine Möglichkeit für einen Server, die Systemanweisungen des Hosts zu überschreiben
- **Dynamische Vorlagen**: parametrisierte Prompts, die sich an bestimmte Kontexte anpassen

Prompts unterstützen die Ersetzung von Variablen und können über `prompts/list` ermittelt und mit `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Dies ist beispielhafter Vorlagentext, keine MCP-Nachricht auf dem Übertragungsweg und keine vorgeschriebene
Interpolationssyntax. Der Server implementiert die Ersetzung von Argumenten; der Nutzer
wählt einen Prompt üblicherweise über den Host aus.

#### Tools

**Tools** sind ausführbare Funktionen, deren Verwendung ein Modell vorschlagen kann. Der Host wendet Richtlinien und Einwilligungsprüfungen an; anschließend sendet sein MCP-Client den Aufruf an den Server. Tools bilden die „Verben“ des MCP-Ökosystems:

- **Ausführbare Funktionen**: einzelne Vorgänge, die Modelle mit bestimmten Parametern aufrufen können
- **Integration externer Systeme**: API-Aufrufe, Datenbankabfragen, Dateioperationen, Berechnungen
- **Eindeutige Identität**: Jedes Tool hat einen eigenen Namen, eine Beschreibung und ein Parameterschema
- **Strukturierte Ein-/und Ausgabe**: Tools akzeptieren validierte Parameter und liefern strukturierte, typisierte Antworten zurück
- **Aktionsfunktionen**: ermöglichen Modellen, Aktionen in der realen Welt auszuführen und aktuelle Daten abzurufen

Tools werden zur Parameterprüfung mit JSON Schema definiert und über `tools/list` entdeckt und mittels `tools/call`ausgeführt. Tools können außerdem **Symbole** als zusätzliche Metadaten für eine bessere Darstellung in der Benutzeroberfläche enthalten.

**Tool-Anmerkungen**: Tools unterstützen Verhaltensanmerkungen (z. B. `readOnlyHint`, `destructiveHint`) , die das beabsichtigte Verhalten beschreiben. Dies sind nicht vertrauenswürdige Hinweise, keine Berechtigungen und kein Sicherheitsnachweis.

Diese konzeptionelle Tool-Definition ist Protokolldaten und kein SDK-Registrierungsaufruf:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Der Server validiert Argumente und wendet in seiner
Implementierung Standardwerte für ausgelassene Argumente an; eine JSON-Schema- `default` Anmerkung füllt keine Werte aus.
Wenn du MCP-Tools für einen Modellanbieter anpasst, übernimm das vollständige
`inputSchema`, einschließlich `$defs`, Referenzen und Kompositionsschlüsselwörtern. Versuche nicht, es
nur anhand von `properties` und `required`zu rekonstruieren. Wenn der Anbieter eine Schemafunktion nicht
unterstützt, nenne diese Einschränkung, anstatt Einschränkungen stillschweigend wegzulassen.
Behalte die serverseitige Validierung bei, auch wenn der Host ebenfalls validiert.
Siehe die abschließenden [Regeln für Tool-Schemas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Client-Primitiven

Im Model Context Protocol (MCP), **können Clients** Primitive bereitstellen, die es Servern ermöglichen, zusätzliche Funktionen von der Host-Anwendung anzufordern. Diese clientseitigen Primitive ermöglichen umfangreichere und interaktivere Serverimplementierungen, die auf KI-Modellfunktionen und Nutzerinteraktionen zugreifen können.

### Sampling

> **In MCP veraltet `2026-07-28`:** Sampling ist aus
> Kompatibilitätsgründen weiterhin verfügbar, neue Implementierungen sollten jedoch direkt in eine API eines LLM-Anbieters integriert werden. Es kann in der ersten Spezifikationsüberarbeitung
> entfernt werden, die am oder nach dem 28. Juli 2027 veröffentlicht wird. Siehe
> dazu
> [Änderungen in MCP: Die Spezifikation vom 2026-07-28](./mcp-2026-07-28.md).

**Sampling** ermöglicht es Servern, Sprachmodellvervollständigungen von der KI-Anwendung des Clients anzufordern. Mit diesem Primitiv können Server auf LLM-Funktionen zugreifen, ohne eigene Modellabhängigkeiten einzubinden:

- **Modellunabhängiger Zugriff**: Server können Vervollständigungen anfordern, ohne LLM-SDKs einzubinden oder den Modellzugriff selbst zu verwalten
- **Anfragegebundene KI**: Ein Server kann während der Bearbeitung einer unterstützten Client-Anfrage eine Vervollständigung anfordern, vorbehaltlich der Richtlinien des Hosts
- **Rekursive LLM-Interaktionen**: unterstützt komplexe Szenarien, in denen Server bei der Verarbeitung KI-Unterstützung benötigen
- **Dynamische Inhaltsgenerierung**: ermöglicht Servern, mithilfe des Modells des Hosts kontextbezogene Antworten zu erstellen
- **Unterstützung von Tool-Aufrufen**: Server können `tools` und `toolChoice` Parameter einschließen, damit das Modell des Clients während des Samplings Tools aufrufen kann

In dieser Überarbeitung bettet das Kompatibilitäts-Sampling `sampling/createMessage` in
ein `InputRequiredResult`; es handelt sich nicht um einen unabhängigen RPC-Aufruf vom Server zum Client.

### Roots

> **In MCP veraltet `2026-07-28`:** Roots sind aus
> Kompatibilitätsgründen weiterhin verfügbar, neue Implementierungen sollten Verzeichnisse oder Dateien jedoch übergeben mit
> Tool-Parameter, Ressourcen-URIs oder Serverkonfiguration. Roots können
> in der ersten Spezifikationsrevision entfernt werden, die am oder nach dem 28.
> Juli 2027 veröffentlicht wird. Siehe
> [Was sich in MCP geändert hat: die Spezifikation vom 28.07.2026](./mcp-2026-07-28.md).

**Roots** bieten Clients eine standardisierte Möglichkeit, Dateisystemorte zu identifizieren,
die für Server relevant sind:

- **Dateisystemhinweise**: Identifizieren für die Anfrage relevante Verzeichnisse und Dateien
- **Getrennte Autorisierung**: Erteilen keinen Zugriff und setzen keine Sicherheitsgrenze durch
- **Anfragebezogene Fähigkeit**: Clients geben die Unterstützung für Roots in den Metadaten der Anfrage an
- **URI-basierte Identifizierung**: Roots verwenden `file://` URIs, um zugängliche Verzeichnisse und Dateien zu identifizieren

In MCP `2026-07-28`fordert ein Server `roots/list` über eine
`InputRequiredResult` an, während eine unterstützte Client-Anfrage verarbeitet wird. Der Client
gibt die Roots zurück, wenn er die ursprüngliche Anfrage erneut sendet.

### Elicitation

**Elicitation** ermöglicht es Servern, über die Clientoberfläche zusätzliche Informationen oder Bestätigungen von Benutzern anzufordern:

- **Anfragen nach Benutzereingaben**: Server können bei Bedarf zusätzliche Informationen für die Ausführung eines Tools anfordern
- **Bestätigungsdialoge**: Benutzergenehmigung für sensible oder folgenreiche Vorgänge anfordern
- **Interaktive Abläufe**: Servern ermöglichen, schrittweise Benutzerinteraktionen zu erstellen
- **Dynamische Parametersammlung**: Fehlende oder optionale Parameter während der Toolausführung erfassen

Elicitation verwendet die Methode `elicitation/create` innerhalb eines
`InputRequiredResult` , um über die Clientoberfläche Benutzereingaben zu erfassen.
Der Host muss die entsprechende Elicitation-Fähigkeit angeben. Er kann ablehnen
oder abbrechen, und der Server darf nicht davon ausgehen, dass ein erneuter Versuch erfolgt. Form-Elicitation
darf keine Passwörter, Tokens oder andere vertrauliche Zugangsdaten erfassen.

**Elicitation im URL-Modus**: Server können eine externe Webinteraktion anfordern.
Der Host zeigt das Ziel zur Prüfung durch den Benutzer an; der Abschluss dieser Interaktion
ist für sich genommen keine Autorisierung zur Ausführung einer nicht damit verbundenen Toolaktion. In dieser
Revision erfährt der Client das Ergebnis durch erneutes Senden der ursprünglichen Anfrage, nicht
über `notifications/elicitation/complete`.

### Protokollierung

> **In MCP veraltet `2026-07-28`:** Die Protokollierung bleibt aus
> Kompatibilitätsgründen verfügbar, aber neue Implementierungen sollten `stderr` mit stdio und
> OpenTelemetry für strukturierte Beobachtbarkeit verwenden. Die Protokollierung kann
> in der ersten Spezifikationsrevision entfernt werden, die am oder nach dem 28. Juli 2027 veröffentlicht wird. Siehe
> [Was sich in MCP geändert hat: die Spezifikation vom 28.07.2026](./mcp-2026-07-28.md).

**Protokollierung** ermöglicht es Servern, Clients strukturierte Protokollmeldungen zur Fehlersuche, Überwachung und betrieblichen Transparenz zu senden:

- **Unterstützung bei der Fehlersuche**: Servern ermöglichen, detaillierte Ausführungsprotokolle zur Problembehebung bereitzustellen
- **Betriebsüberwachung**: Statusaktualisierungen und Leistungskennzahlen an Clients senden
- **Fehlerberichte**: Detaillierte Fehlerinformationen und Diagnoseangaben bereitstellen
- **Prüfpfade**: Umfassende Protokolle zu Servervorgängen und Entscheidungen erstellen

Die Kompatibilitätsprotokollierung erfordert `io.modelcontextprotocol/logLevel` in der
ursprünglichen Anfrage; `_meta`andernfalls darf der Server keine
`notifications/message`. `logging/setLevel` ausgeben, da diese entfernt wurde. Schreiben Sie Diagnose-
protokolle niemals in die Standardausgabe eines stdio-Servers, die für Protokollnachrichten reserviert ist.

## Informationsfluss in MCP

Das Model Context Protocol (MCP) definiert einen strukturierten Informationsfluss zwischen Hosts, Clients, Servern und Modellen. Wenn man diesen Fluss versteht, wird klarer, wie Benutzeranfragen verarbeitet und externe Tools und Daten in Modellantworten integriert werden.

- **Host erstellt einen Client**
  Der Host erstellt mithilfe von stdio oder Streamable HTTP, den beiden Standardtransporten, einen Protokollclient für einen Server. Benutzerdefinierte Transporte erfordern eine ausdrückliche Vereinbarung; WebSocket ist kein standardmäßiger MCP-Transport.

- **Versionserkennung und Funktionsabfrage**
  Der Client kann `server/discover` aufrufen, um die unterstützten Versionen und Funktionen des Servers zu ermitteln. Jede Anfrage enthält ihre Version und die Client-Funktionen in `_meta`; ein Initialisierungshandshake stellt keine Sitzung her.

- **Benutzeranfrage**  
  Der Benutzer interagiert mit dem Host ((z. B. durch Eingabe einer Eingabeaufforderung oder eines Befehls)). Der Host koordiniert die Modellunterhaltung; der MCP-Client ersetzt den Host nicht und ruft das Modell auch nicht in dessen Namen auf.

- **Verwendung von Ressourcen oder Tools**  
  - Der Client kann zusätzliche Kontextinformationen oder Ressourcen vom Server anfordern, (etwa Dateien, Datenbankeinträge oder Wissensdatenbankartikel,) um das Verständnis des Modells zu verbessern.
  - Wenn das Modell ein Tool vorschlägt, (z. B. zum Abrufen von Daten oder Durchführen einer Berechnung,)prüft der Host Berechtigungen und erforderliche Genehmigungen, bevor sein Client Name und Argumente an den Server sendet.

- **Serverausführung**  
  Der Server empfängt die Ressourcen- oder Toolanfrage und führt die erforderlichen Vorgänge aus, (beispielsweise das Ausführen einer Funktion, das Abfragen einer Datenbank oder das Abrufen einer Datei,)und gibt die Ergebnisse in einem strukturierten Format an den Client zurück.

- **Antwortgenerierung**  
  Der Client gibt das Protokollergebnis an den Host zurück. Der Host behandelt Serverinhalte als nicht vertrauenswürdige Daten und entscheidet, was in die Modellinteraktion aufgenommen wird.

- **Ergebnisdarstellung**  
  Der Host zeigt dem Benutzer die Modellantwort und relevante Tool- oder Ressourcenergebnisse an. MCP standardisiert weder die API des Modellanbieters noch die Benutzeroberfläche des Hosts.

Dieser Ablauf ermöglicht MCP die Unterstützung fortschrittlicher, interaktiver und kontextbewusster KI-Anwendungen, indem Modelle nahtlos mit externen Tools und Datenquellen verbunden werden.

## Protokollarchitektur und -ebenen

MCP besteht aus zwei eigenständigen Architekturebenen, die zusammen einen vollständigen Kommunikationsrahmen bilden:

### Datenebene

Die **Datenebene** implementiert das zentrale MCP-Protokoll auf Grundlage von **JSON-RPC 2.0** . Diese Ebene definiert Nachrichtenstruktur, Semantik und Interaktionsmuster:

#### Kernkomponenten

- **JSON-RPC-2.0-Protokoll**: Die gesamte Kommunikation verwendet ein standardisiertes JSON-RPC-2.0-Nachrichtenformat für Methodenaufrufe, Antworten und Benachrichtigungen
- **Versionierung und Erkennung**: Gibt die Protokollversion und Client-Funktionen pro Anfrage an; `server/discover` macht die Unterstützung durch den Server verfügbar
- **Serverprimitive**: Ermöglicht Servern, Kernfunktionen über Tools, Ressourcen und Prompts bereitzustellen
- **Client-Eingaben**: Verwendet MRTR für Benutzereingaben ((Anforderung zusätzlicher Eingaben)); Sampling und Roots bleiben veraltete Kompatibilitätsfunktionen
- **Benachrichtigungen**: Trennt optionale Änderungsabonnements vom anfragenbezogenen Fortschritt

#### Wichtige Funktionen

- **Aushandlung der Protokollversion**: Verwendet datumsbasierte Versionierung (YYYY-MM-DD) zur Sicherstellung der Kompatibilität
- **Funktionserkennung**: Clients können Serverfunktionen erkennen und ihre eigenen mit jeder Anfrage angeben
- **Expliziter Anwendungszustand**: Der Zustand wird über gewöhnliche Argumente referenziert, etwa ein vom Server ausgestelltes Warenkorb-Handle, nicht über verborgene Protokollsitzungen; ein Handle ersetzt niemals die Autorisierung

### Transportschicht

Die **Transportschicht** verwaltet Kommunikationskanäle, Nachrichtenrahmung und Authentifizierung zwischen MCP-Teilnehmern:

#### Unterstützte Transportmechanismen

1. **STDIO-Transport**:
   - Verwendet zeilengetrenntes JSON-RPC über die Standardeingabe/und -ausgabe zur direkten Prozesskommunikation
   - Geeignet für lokale Prozesse auf demselben Rechner ohne HTTP-Listener
   - Wird häufig für lokale MCP-Serverimplementierungen verwendet

2. **Streamable-HTTP-Transport**:
   - Verwendet HTTP POST für Nachrichten vom Client an den Server  
   - Gibt entweder JSON oder requestbezogene Server-Sent Events (SSE) als Antwort zurück, einen Ereignisstream über HTTP; HTTP-Clients müssen beides unterstützen
   - Ermöglicht die Kommunikation mit Remote-Servern über Netzwerke hinweg
   - Verwendet die OAuth-Autorisierungsspezifikation von MCP für geschützte Remote-Server
   - Verfügt über keinen eigenständigen GET-Ereignisstream; abonnierte Änderungen verwenden einen POST- `subscriptions/listen` Antwortstream

#### Transportabstraktion

Die Transportschicht abstrahiert Kommunikationsdetails von der Datenebene und ermöglicht so dasselbe JSON-RPC-2.0-Nachrichtenformat für alle Transportmechanismen. Dank dieser Abstraktion können Anwendungen nahtlos zwischen lokalen und entfernten Servern wechseln.

### Sicherheitsaspekte

MCP-Implementierungen müssen mehrere zentrale Sicherheitsprinzipien einhalten, um sichere und vertrauenswürdige Interaktionen bei allen Protokollvorgängen zu gewährleisten:

- **Einwilligung und Kontrolle durch den Benutzer**: Benutzer müssen ausdrücklich zustimmen, bevor auf Daten zugegriffen oder Vorgänge ausgeführt werden. Sie sollten klar kontrollieren können, welche Daten geteilt und welche Aktionen autorisiert werden. Intuitive Benutzeroberflächen sollten die Überprüfung und Genehmigung von Aktivitäten unterstützen.

- **Datenschutz**: Benutzerdaten sollten nur mit ausdrücklicher Einwilligung offengelegt und durch geeignete Zugriffskontrollen geschützt werden. MCP-Implementierungen müssen vor unbefugter Datenübertragung schützen und den Datenschutz bei allen Interaktionen gewährleisten.

- **Tool-Sicherheit**: Machen Sie verfügbare Tools und ihre Aufrufe sichtbar, geben Sie Benutzern die Möglichkeit, sie abzulehnen, und lassen Sie sensible oder folgenreiche Vorgänge bestätigen. MCP schreibt nicht für jeden Aufruf einen separaten Bestätigungsdialog vor. Die serverseitige Autorisierung bleibt auch dann erforderlich, wenn ein Host den Aufruf genehmigt hat.

Dies sind Implementierungsverantwortlichkeiten und keine Garantien, die allein durch
die Verwendung von MCP gegeben sind. Prüfen Sie bei HTTP `Origin`, binden Sie Listener für die lokale Entwicklung an
Loopback und authentifizieren Sie geschützte Anfragen. Siehe die
[Sicherheitsanforderungen für Transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Codebeispiele: wichtige Komponenten

Diese vollständigen stdio-Server stellen ein `add` Tool bereit. Die Arithmetik hält das Beispiel
deterministisch: Eine Wetter-API, Zugangsdaten oder ein Konto bei einem Modellanbieter sind nicht erforderlich.
Jedes SDK übernimmt Nachrichtenrahmung, Erkennung, Metadaten pro Anfrage und Ergebnisumschläge.
Verwenden Sie einen für MCP konfigurierten Client `2026-07-28`, keinen `initialize`Client, der nur
unterstützt. Dies sind Referenzimplementierungen und keine Voraussetzungen für die konzeptionelle
Übung. Für eine angeleitete Einrichtung führen Sie stattdessen die
[erste Serverlektion](../03-GettingStarted/01-first-server/README.md) durch;
sie stellt die Umgebung und den Testablauf bereit.

### .NET: Attribute und Dependency Injection

Erstellen Sie mit .NET SDK 10 ein Konsolenprojekt und fügen Sie die festgelegten Pakete hinzu:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Ersetzen Sie `Program.cs` durch:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Erstellen Sie das Projekt mit `dotnet build`. Konfigurieren Sie Ihren MCP-Client so, dass er `dotnet` mit
dem kompilierten `ConceptsServer.dll` Pfad als Argument startet. Verwenden Sie die kompilierte DLL
anstelle von `dotnet run` , damit die Build-Ausgabe die Standardausgabe nicht beschädigen kann.
Attribute beschreiben das Tool; der generische .NET-Host registriert es und übernimmt
das Herunterfahren des Serverprozesses. Diese Hosting-Abstraktion von .NET ist nicht der zuvor in der Lektion
beschriebene KI-Host.
Die explizite Protokollversion weist veraltete Initialisierungen zurück.

Quellen: [C# SDK-v2.4.0-Schnellstart](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
und die [Option für die Protokollversion](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderne Serverfunktionen

Das Java-SDK unterteilt das moderne Protokoll in
`io.modelcontextprotocol.modern`. Eine Tool-Funktion stellt sowohl einen Auflistungsvorgang
als auch eine Namenssuche bereit; der Transport bedient das Protokoll ohne Initialisierungs-
Handshake.

Erstellen Sie mit JDK 25 und Maven ein leeres Projektverzeichnis und legen Sie diese Datei
`pom.xml` darin ab:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Erstellen Sie die `src/main/java` Verzeichnisse im Projekt und speichern Sie dies als
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Kompilieren Sie die Klasse und kopieren Sie ihre Laufzeitabhängigkeiten:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Konfigurieren Sie Ihren Client so, dass er `java` mit Argumenten `-cp`,
`target/classes;target/dependency/*`und `AddServer`startet, wobei das Projekt-
verzeichnis als Arbeitsverzeichnis dient. Verwenden Sie unter Linux und macOS `:` anstelle von
`;` das Feature als Klassenpfad-Trennzeichen. Das Feature prüft Argumente, bevor der
Handler ausgeführt wird. Halten Sie den Prozess mit `start().block()` am Leben, bis stdin geschlossen wird.

Für ein Java-Projekt auf Framework-Basis und Build-Anleitungen verwenden Sie die
[Java-Lösung für den ersten Server](../03-GettingStarted/01-first-server/solution/java/README.md).
Quellen: [moderne stdio-Server-Fixture](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
und [validiertes Tool-Feature](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: Typhinweise und Decorators

Verwenden Sie Python 3.13.17 und das offizielle `mcp` Paket, nicht das separate
Drittanbieter- `fastmcp` Paket:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Führen Sie den Installationsbefehl mit einer aktuellen pip-Version aus, die `--python`unterstützt, oder
aktivieren Sie `.venv` und führen Sie `python -m pip install "mcp==2.3.0"`.
aus. Speichern Sie dies als `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Konfigurieren Sie Ihren Client so, dass er den Python-Interpreter der virtuellen Umgebung
mit dem absoluten `server.py` Pfad startet. Typhinweise erzeugen das Argumentschema;
der Decorator registriert die Funktion. Dieser Server unterstützt moderne Anfragen;
das SDK unterstützt auch ältere Clients. Konfigurieren Sie Ihren Client daher ausdrücklich für
`2026-07-28` , wenn Sie diese Lektion durcharbeiten.

Quelle: [minimaler Server des Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
und die [Serverimplementierung](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: Schemas und eine Server-Factory

Verwenden Sie Node.js 26.14.0. Installieren Sie in einem leeren Verzeichnis das modulare Server-
Paket und Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Speichern Sie dies als `server.mjs` (; die `.mjs` Erweiterung aktiviert ES-Module):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Konfigurieren Sie Ihren Client so, dass er `node` mit dem absoluten `server.mjs` Pfad startet.
`registerTool` verknüpft ein validiertes Schema mit seiner Implementierung.
`serveStdio` wählt modernes Serververhalten aus; einen Server direkt mit
`StdioServerTransport` zu verbinden, ist in diesem SDK der veraltete Weg, selbst wenn eine Version
konfiguriert ist. `legacy: "reject"` verhindert ein unbeabsichtigtes Zurückfallen.

Quellen: [Registrierungsbeispiele für TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
und [moderner stdio-Einstiegspunkt](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Führe denselben Vorgang in verschiedenen Sprachen aus

Wenn du bereits einen modernen Client konfiguriert hast, sende `server/discover`, dann `tools/list`und rufe `add`
mit `{"a": 2, "b": 3}`auf. Das Ergebnis sollte `5`darstellen. Die SDKs geben ein
primitives Ergebnis möglicherweise unterschiedlich zurück. Prüfe daher `content` und, falls vorhanden,
`structuredContent` , statt davon auszugehen, dass jedes SDK denselben Text zurückgibt.
Sende außerdem ein nichtnumerisches Argument und bestätige, dass es fehlschlägt, statt eine
erfolgreiche Summe zu liefern. Prüfe die unterstützten Versionen der Erkennung und die tatsächlichen Metadaten
der Anfrage: Ein laufender Prozess allein beweist nicht, welches Protokoll er bereitstellt.

Alle vier Inline-Server verwenden stdio und warten auf Client-Eingaben; wenn du einen davon in
einem gewöhnlichen Terminal ausführst, wird keine Chat-Antwort ausgegeben. Verwende stdout ausschließlich
für MCP-Nachrichten und stderr für Diagnosemeldungen. Wenn der Client den
Server nicht starten kann, überprüfe die ausführbare Datei, den absoluten Skript- oder DLL-Pfad, das Arbeitsverzeichnis
und die installierte SDK-Version. Wenn die Erkennung fehlschlägt, prüfe, ob der
Client `2026-07-28` anstelle des älteren Initialisierungs-Handshake
Prüfe stderr des Servers, statt davon auszugehen, dass ein laufender Prozess
antwortet. Eine angeleitete Einführung in Clients findest du in der
[Client-Lektion](../03-GettingStarted/02-client/README.md).

## Sicherheit und Autorisierung

MCP umfasst mehrere integrierte Konzepte und Mechanismen zur Verwaltung von Sicherheit und Autorisierung im gesamten Protokoll:

1. **Steuerung von Tool-Berechtigungen**:  
  Clients können für jede Anfrage oder jeden Workflow festlegen, welche Tools ein Modell verwenden darf.
  Dies verringert die unbeabsichtigte Offenlegung gegenüber dem Modell, ist aber keine serverseitige Zugriffskontrolle
  . Der Server muss den Aufrufer bei jeder Anfrage unabhängig autorisieren.

2. **Authentifizierung**:  
  Geschützte Remote-Server folgen der MCP-OAuth-Autorisierungsspezifikation.
  Prüfe Bearer-Tokens für die vorgesehene Ressource und unterscheide zwischen
  Authentifizierung (wer anruft) und Autorisierung (was die Person tun darf).

3. **Validierung**:  
  Jedes Tool definiert erwartete Typen und Einschränkungen, und der Server muss
  Argumente vor der Ausführung validieren. Die Schema-Validierung allein verhindert keine Einschleusung:
  Verwende parametrisierte Datenbankabfragen, sichere Subprozess-APIs und explizite Pfadgrenzen
  in der Implementierung.

4. **Ratenbegrenzung**:  
  Um Missbrauch zu verhindern und eine faire Nutzung der Serverressourcen sicherzustellen, können MCP-Server
  Ratenbegrenzungen für Tool-Aufrufe und Ressourcenzugriffe implementieren. Ratenbegrenzungen können
  pro Benutzer, Anmeldedaten, Vorgang oder global angewendet werden.

Durch die Kombination dieser Mechanismen bietet MCP eine sichere Grundlage für die Integration von Sprachmodellen mit externen Tools und Datenquellen und ermöglicht Benutzern und Entwicklern zugleich eine fein abgestufte Kontrolle über Zugriff und Nutzung.

## Protokollnachrichten und Kommunikationsablauf

Die MCP-Kommunikation verwendet strukturierte **JSON-RPC-2.0-** Nachrichten, um klare und zuverlässige Interaktionen zwischen Hosts, Clients und Servern zu ermöglichen. Das Protokoll definiert spezifische Nachrichtenmuster für verschiedene Vorgangsarten:

### Zentrale Nachrichtentypen

#### Anfragemetadaten und Erkennung

- **Metadaten pro Anfrage**: Jede `2026-07-28` Anfrage ist in sich abgeschlossen.
  Protokollversion und Clientfunktionen in `_meta` sind erforderlich. Die Client-
  Identität (`clientInfo`) ist ein SHOULD: Die Beispiele in diesem Kurs senden sie als
  Konvention mit und akzeptieren Anfragen ohne sie. Alle drei Angaben sind selbst deklarierte
  Behauptungen des Clients und keine Authentifizierung; autorisiere eine Anfrage niemals auf ihrer Grundlage.
  Der `identity-is-optional` Schritt im
  [3.17-Wire-Transkript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  prüft dies.
- **`server/discover` Anfrage**: Ruft unterstützte Protokollversionen, Server-
  Identität, Funktionen und Erweiterungen ab, wenn der Client sie benötigt.
- **Streamable-HTTP-Header**: HTTP-Anfragen enthalten `MCP-Protocol-Version` und
  `Mcp-Method`; `tools/call`, `resources/read`, außerdem enthalten sie `prompts/get` , passend zu
  `Mcp-Name`oder der Ressource `name` . Der Protokoll-Header `uri`muss mit den Versionsmetadaten im Nachrichtenkörper übereinstimmen.
  Der Protokoll-Header

Der `initialize`/`notifications/initialized` Handshake und Protokoll-Sitzungs-IDs gehören
zu früheren Protokollrevisionen und sind nicht Bestandteil von MCP `2026-07-28`.

#### Erkennungsnachrichten

- **`tools/list` Anfrage**: Ermittelt die verfügbaren Tools des Servers
- **`resources/list` Anfrage**: Listet verfügbare Ressourcen auf (Datenquellen)
- **`prompts/list` Anfrage**: Ruft verfügbare Prompt-Vorlagen ab

#### Ausführungsnachrichten

- **`tools/call` Anfrage**: Führt ein bestimmtes Tool mit den angegebenen Parametern aus
- **`resources/read` Anfrage**: Ruft Inhalte einer bestimmten Ressource ab
- **`prompts/get` Anfrage**: Ruft eine Prompt-Vorlage mit optionalen Parametern ab

#### Clientseitige Eingabeaufforderungen

- **`elicitation/create`**: Der Server fordert während der Verarbeitung einer Client-Anfrage über die Client-
  Oberfläche Benutzereingaben an.
- **`sampling/createMessage`**: Veraltete Serveranfrage für eine LLM-Vervollständigung.
- **`roots/list`**: Veraltete Serveranfrage nach den Dateisystem-Roots des Clients.

Unter `2026-07-28`verwenden Server-zu-Client-Eingabeaufforderungen das Muster
`InputRequiredResult` mehrerer Umläufe, statt sich auf eine persistente Sitzung zu stützen.

#### Benachrichtigungsnachrichten

Änderungsbenachrichtigungen erfordern eine unterstützte `subscriptions/listen` Anfrage mit
dem entsprechenden Opt-in-Filter und einer Bestätigung. Sie werden nicht an
jeden verbundenen Client gesendet:

- **`notifications/tools/list_changed`**: Server benachrichtigt Client über Tool-Änderungen
- **`notifications/resources/list_changed`**: Server benachrichtigt Client über Ressourcenänderungen  
- **`notifications/prompts/list_changed`**: Server benachrichtigt Client über Prompt-Änderungen

Anfragebezogenes `notifications/progress` erfordert ein Fortschrittstoken vom
Client und bleibt seiner ursprünglichen Anfrage zugeordnet, nicht dem
Änderungsabonnement-Stream. Abgeschlossene, cachefähige Ergebnisse für Erkennung, Auflistung und
Ressourcenabruf erfordern `ttlMs` und `cacheScope`; verwende die angekündigte
Gültigkeitsdauer und trenne private Caches nach Autorisierungskontext, nicht nur nach
Benutzer. Zwischenergebnisse von MRTR oder Ergebnisse von Wiederholungsversuchen mit
`inputResponses` oder `requestState`dürfen nicht zwischengespeichert werden. Siehe
[Abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
und [Caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Nachrichtenstruktur

Alle MCP-Nachrichten folgen dem JSON-RPC-2.0-Format und enthalten:

- **Anfragenachrichten**: Enthalten `id` und `method`; moderne MCP-Anfragen erfordern außerdem `params._meta`, obwohl JSON-RPC dies grundsätzlich `params` freistellt
- **Antwortnachrichten**: Enthalten `id` und entweder `result` oder `error`  
- **Benachrichtigungsnachrichten**: Enthalten `method` und optional `params` (kein `id` und keine Antwort erwartet)

Erfolgreiche Ergebnisobjekte erfordern außerdem `resultType`: `"complete"` für ein endgültiges
Ergebnis oder `"input_required"` für ein MRTR-Zwischenergebnis. Ein fehlendes
`resultType` ist nur `"complete"` bei einem Server einer früheren Protokollrevision zulässig; ein Server vom 28.07.2026 MUSS es senden. Ein Client MUSS einen
nicht erkannten Wert als ungültig betrachten. Protokollfehler
`resultType` verwenden einen JSON-RPC-
; ein Fehler bei der Tool-Ausführung kann stattdessen ein abgeschlossenes `error`Tool-Ergebnis mit
sein. Behandle keines davon als erfolgreiche Ausgabe. `isError: true`Behandle keines davon als erfolgreiche Ausgabe.

Diese strukturierte Kommunikation gewährleistet zuverlässige, nachvollziehbare und erweiterbare Interaktionen und unterstützt fortgeschrittene Szenarien wie Echtzeitaktualisierungen, Tool-Verkettung und robuste Fehlerbehandlung.

### Tasks-Erweiterung

In MCP `2026-07-28`ist Tasks eine offizielle Erweiterung und keine experimentelle
Kernfunktion. Sie verwendet einen neu gestalteten `tasks/get`, `tasks/update`Lebenszyklus und
`tasks/cancel` ; `tasks/list` wurde entfernt. Die experimentelle
`2025-11-25` Tasks-API ist nicht abwärtskompatibel mit dieser Erweiterung. Siehe
[Was sich in MCP geändert hat: Die Spezifikation vom 28.07.2026](./mcp-2026-07-28.md).

**Tasks** stellen dauerhafte Ausführungs-Wrapper für den verzögerten Ergebnisabruf und die
Statusverfolgung bereit:

- **Lang laufende Vorgänge**: Verfolgen aufwendiger Berechnungen, Workflow-Automatisierung und Stapelverarbeitung
- **Verzögerte Ergebnisse**: Aufgabenstatus abfragen und Ergebnisse abrufen, sobald Vorgänge abgeschlossen sind
- **Statusverfolgung**: Aufgabenfortschritt anhand definierter Lebenszykluszustände überwachen
- **Mehrstufige Vorgänge**: Unterstützung komplexer Workflows, die sich über mehrere Interaktionen erstrecken

Tasks umschließen standardmäßige MCP-Anfragen, um asynchrone Ausführungsmuster für Vorgänge zu ermöglichen, die nicht sofort abgeschlossen werden können.

## Wichtigste Erkenntnisse

- **Architektur**: MCP verwendet eine Client-Server-Architektur, in der Hosts mehrere Clientverbindungen zu Servern verwalten
- **Teilnehmer**: Zum Ökosystem gehören Hosts (KI-Anwendungen), Clients (Protokollverbindungen)und Server (Funktionsanbieter)
- **Transportmechanismen**: Die Kommunikation unterstützt stdio (lokal) und Streamable
  HTTP (entfernt den eigenständigen GET-Ereignisstream); `2026-07-28` Zentrale Primitive
- **Server stellen Tools bereit**: ausführbare Funktionen (, Ressourcen)Datenquellen (und Prompts)Vorlagen (Client-Primitive)
- **Elicitation unterstützt Benutzereingaben, während Sampling und**: Roots nur als veraltete Kompatibilitätsfunktionen beibehalten werden
  Erweiterungen
- **Die offizielle Tasks-Erweiterung bietet dauerhafte Ausführungs-**: Wrapper für lang laufende Vorgänge
  Protokollgrundlage
- **Basiert auf JSON-RPC 2.0 mit datumsbasierter Versionierung**: aktuell:
  (Echtzeitfunktionen `2026-07-28`)
- **Unterstützt Opt-in-Änderungsabonnements und anfragenbezogene Fortschrittsbenachrichtigungen**: Sicherheit an erster Stelle
- **Ausdrückliche Zustimmung der Benutzer, Datenschutz und sichere Übertragung sind zentrale Anforderungen**: Übung

## Übe, ohne etwas zu installieren:

Ein Benutzer bittet einen Assistenten, 2 und 3 zu addieren. Bestimme in diesem Szenario Host, Client, Server,

1. Tool, Eingabe und Ergebnis.
   Nenne eine Maßnahme, die der Host vor einem folgenreichen Tool-Aufruf ergreifen sollte.
2. Entwirf ein in deinem Fachgebiet nützliches Tool. Notiere seinen Namen, die Eingabeparameter,
3. die erwartete Ausgabe und eine Situation, in der ein Modell es vorschlagen könnte.
   Überprüfe deine Arbeit

**Der Assistent ist die Host-Anwendung, seine MCP-Komponente:** ist der Client und das Taschenrechnerprogramm der Server. Sein
Tool `add` empfängt
und `2` und gibt `3` zurück. Der Host sollte die Aktion anzeigen und `5`bei sensiblen oder folgenreichen Aktionen um Bestätigung bitten; der Server muss
die Anfrage trotzdem autorisieren. Die Antwort für dein eigenes Tool kann abweichen.
Wie geht es weiter?

---

## Fahre mit

der Revision vom 28.07.2026 [fort, um](./mcp-2026-07-28.md) das aktuelle Anfragemodell zu verstehen und ältere Beispiele zu erkennen. Erstelle anschließend einen
ersten Server
[. Die](../03-GettingStarted/01-first-server/README.md)Sicherheitslektion
[schließt sich an die einführende praktische](../02-Security/README.md) Sequenz an.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->