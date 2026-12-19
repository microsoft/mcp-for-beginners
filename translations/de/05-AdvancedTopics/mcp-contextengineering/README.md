# Kontext-Engineering im MCP-Ökosystem

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die ausführbaren Kontextbeispiele verwenden Python **3.13.17** und das offizielle
`mcp` SDK **2.3.0**, festgelegt in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Bereitstellung von Cloud-Ressourcen. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
und die [Lektion zu explizitem Kontext](../mcp-root-contexts/README.md).
Bei der Tokenisierung wird Text in Einheiten aufgeteilt, die ein Modell verarbeitet; Token entsprechen nicht immer
einzelnen Wörtern.

MCP speichert Unterhaltungen nicht implizit dauerhaft und initialisiert keine Protokollsitzung.
Übergeben Sie ausgewählten Kontext in Tool-Argumenten oder Ressourcen-URIs und verwenden Sie autorisierte,
vom Server ausgestellte Handles für den anwendungsübergreifenden Zustand. Die
[Lektion zu explizitem Kontext](../mcp-root-contexts/README.md) zeigt Alternativen
zu den veralteten Roots. Betriebsprotokolle werden an stderr oder
OpenTelemetry statt über eine veraltete Protokollierungsfunktion von MCP ausgegeben.

## Überblick

Kontext-Engineering ist ein aufkommendes Konzept im Bereich der KI. Es untersucht, wie Informationen während der Interaktionen zwischen Clients und KI-Diensten strukturiert, bereitgestellt und verwaltet werden. Da sich das Model Context Protocol (MCP) Ökosystem weiterentwickelt, wird es immer wichtiger, den Kontext effektiv zu verwalten. Dieses Modul führt in das Konzept des Kontext-Engineerings ein und untersucht mögliche Anwendungen in MCP-Implementierungen.

## Lernziele

Am Ende dieses Moduls können Sie:

- das aufkommende Konzept des Kontext-Engineerings und seine mögliche Rolle in MCP-Anwendungen verstehen
- zentrale Herausforderungen der Kontextverwaltung erkennen, denen das MCP-Protokolldesign begegnet
- Techniken zur Verbesserung der Modellleistung durch eine bessere Kontextverarbeitung untersuchen
- Ansätze zur Messung und Bewertung der Wirksamkeit von Kontext in Betracht ziehen
- diese aufkommenden Konzepte anwenden, um KI-Erlebnisse mit dem MCP-Framework zu verbessern

## Einführung in das Kontext-Engineering

Kontext-Engineering ist ein aufkommendes Konzept, das sich auf die gezielte Gestaltung und Verwaltung des Informationsflusses zwischen Nutzern, Anwendungen und KI-Modellen konzentriert. Anders als etablierte Bereiche wie Prompt-Engineering wird Kontext-Engineering von Fachleuten noch definiert, während sie daran arbeiten, die besonderen Herausforderungen zu bewältigen, KI-Modellen zur richtigen Zeit die richtigen Informationen bereitzustellen.

Mit der Weiterentwicklung großer Sprachmodelle (LLMs) ist die Bedeutung des Kontexts immer deutlicher geworden. Qualität, Relevanz und Struktur des bereitgestellten Kontexts wirken sich unmittelbar auf die Modellausgaben aus. Kontext-Engineering untersucht diesen Zusammenhang und zielt darauf ab, Grundsätze für eine effektive Kontextverwaltung zu entwickeln.

> „Im Jahr 2025 sind die verfügbaren Modelle extrem intelligent. Aber selbst der intelligenteste Mensch kann seine Arbeit nicht effektiv erledigen, wenn ihm der Kontext dazu fehlt, was von ihm verlangt wird … ‚Kontext-Engineering‘ ist die nächste Stufe des Prompt-Engineerings. Es geht darum, dies in einem dynamischen System automatisch zu erledigen.“ — Walden Yan, Cognition AI

Kontext-Engineering könnte Folgendes umfassen:

1. **Kontextauswahl**: Ermitteln, welche Informationen für eine bestimmte Aufgabe relevant sind
2. **Kontextstrukturierung**: Informationen so organisieren, dass das Modell sie möglichst gut versteht
3. **Kontextbereitstellung**: Optimieren, wie und wann Informationen an Modelle übermittelt werden
4. **Kontextpflege**: Zustand und Entwicklung des Kontexts im Zeitverlauf verwalten
5. **Kontextbewertung**: Wirksamkeit des Kontexts messen und verbessern

Diese Schwerpunkte sind für das MCP-Ökosystem besonders relevant, da es Anwendungen eine standardisierte Möglichkeit bietet, LLMs Kontext bereitzustellen.


## Die Perspektive der Kontextreise

Eine Möglichkeit, Kontext-Engineering zu veranschaulichen, besteht darin, den Weg nachzuverfolgen, den Informationen durch ein MCP-System nehmen:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Wichtige Stationen der Kontextreise:

1. **Nutzereingabe**: Unverarbeitete Informationen des Nutzers (Text, Bilder, Dokumente)
2. **Kontextzusammenstellung**: Nutzereingaben mit Systemkontext, Gesprächsverlauf und anderen abgerufenen Informationen kombinieren
3. **Modellverarbeitung**: Das KI-Modell verarbeitet den zusammengestellten Kontext
4. **Antwortgenerierung**: Das Modell erzeugt Ausgaben auf Grundlage des bereitgestellten Kontexts
5. **Zustandsverwaltung**: Das System aktualisiert seinen internen Zustand auf Grundlage der Interaktion

Diese Perspektive verdeutlicht den dynamischen Charakter von Kontext in KI-Systemen und wirft wichtige Fragen dazu auf, wie Informationen in jeder Phase am besten verwaltet werden.

## Aufkommende Grundsätze des Kontext-Engineerings

Während sich das Gebiet des Kontext-Engineerings herausbildet, zeichnen sich bei Fachleuten erste Grundsätze ab. Diese Grundsätze können bei der Wahl der MCP-Implementierung helfen:

### Grundsatz 1: Relevanten, autorisierten Kontext teilen

Sorgen Sie dafür, dass die für eine Entscheidung benötigten Belege bei allen Komponenten übereinstimmen, die
zur betreffenden Entscheidung befugt sind. Teilen Sie nicht den gesamten Verlauf, Zugangsdaten
oder private Dokumente, nur um eine Aufteilung zu vermeiden. Wählen Sie relevante Belege aus,
bewahren Sie deren Herkunftsinformationen und setzen Sie die Berechtigungen aller Empfänger durch.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Übergeben Sie in MCP-Anwendungen explizite Belegpakete über autorisierte
Grenzen hinweg. Konsistenz setzt das Prinzip der geringsten Berechtigung nicht außer Kraft.

### Grundsatz 2: Erkennen, dass Handlungen implizite Entscheidungen beinhalten

Jede Handlung eines Modells beinhaltet implizite Entscheidungen darüber, wie der Kontext zu interpretieren ist. Wenn mehrere Komponenten mit unterschiedlichen Kontexten arbeiten, können diese impliziten Entscheidungen miteinander in Konflikt geraten und zu uneinheitlichen Ergebnissen führen.

Dieser Grundsatz hat wichtige Auswirkungen auf MCP-Anwendungen:
- Bevorzugen Sie bei komplexen Aufgaben eine lineare Verarbeitung gegenüber einer parallelen Ausführung mit fragmentiertem Kontext
- Stellen Sie an jedem Entscheidungspunkt die relevanten Informationen bereit, zu deren Einsicht er berechtigt ist
- Bewahren Sie frühere Entscheidungen und Quellenkennungen, ohne Geheimnisse weiterzugeben

### Grundsatz 3: Kontexttiefe und Fensterbegrenzungen in Einklang bringen

Wenn Unterhaltungen und Prozesse länger werden, laufen Kontextfenster irgendwann über. Effektives Kontext-Engineering untersucht Ansätze, um dieses Spannungsverhältnis zwischen umfassendem Kontext und technischen Einschränkungen zu bewältigen.

Zu den untersuchten möglichen Ansätzen gehören:
- Kontextkomprimierung, die wesentliche Informationen erhält und zugleich die Anzahl der verwendeten Token reduziert
- Schrittweises Laden des Kontexts, abhängig von seiner Relevanz für den aktuellen Bedarf
- Zusammenfassen vorheriger Interaktionen unter Beibehaltung wichtiger Entscheidungen und Fakten

## Herausforderungen beim Kontext und MCP-Protokolldesign

Das Model Context Protocol (MCP) wurde unter Berücksichtigung der besonderen Herausforderungen der Kontextverwaltung entwickelt. Das Verständnis dieser Herausforderungen hilft, zentrale Aspekte des MCP-Protokolldesigns nachzuvollziehen:


### Herausforderung 1: Begrenzungen des Kontextfensters
Die meisten KI-Modelle haben eine festgelegte Kontextfenstergröße, wodurch begrenzt ist, wie viele Informationen sie auf einmal verarbeiten können.

**Reaktion des MCP-Designs:** 
- Das Protokoll unterstützt strukturierten, ressourcenbasierten Kontext, auf den effizient verwiesen werden kann
- Ressourcen können paginiert und schrittweise geladen werden

### Herausforderung 2: Relevanzbestimmung
Es ist schwierig zu bestimmen, welche Informationen für den Kontext am relevantesten sind.

**Reaktion des MCP-Designs:**
- Flexible Tools ermöglichen den bedarfsgesteuerten, dynamischen Abruf von Informationen
- Strukturierte Prompts ermöglichen eine einheitliche Organisation des Kontexts

### Herausforderung 3: Kontextpersistenz
Die Verwaltung des Zustands über mehrere Interaktionen hinweg erfordert eine sorgfältige Nachverfolgung des Kontexts.

**Reaktion des MCP-Designs:**
- Keine implizite Protokollsitzung und kein impliziter Gesprächsverlauf
- Expliziter Anwendungszustand, der als Argumente oder autorisierte Handles übergeben wird
- Erneute Autorisierung, Ablauf und Widerruf beim Auflösen eines gespeicherten Handles

### Herausforderung 4: Multimodaler Kontext
Unterschiedliche Datentypen (Text, Bilder, strukturierte Daten) erfordern eine unterschiedliche Verarbeitung.

**Reaktion des MCP-Designs:**
- Das Protokolldesign unterstützt verschiedene Inhaltstypen
- Standardisierte Darstellung multimodaler Informationen

### Herausforderung 5: Sicherheit und Datenschutz
Kontext enthält oft sensible Informationen, die geschützt werden müssen.

**Reaktion des MCP-Designs:**
- Klare Grenzen zwischen den Verantwortlichkeiten von Client und Server
- Möglichkeiten zur lokalen Verarbeitung, um die Offenlegung von Daten zu minimieren

Das Verständnis dieser Herausforderungen und der Art und Weise, wie MCP ihnen begegnet, bildet die Grundlage für die Untersuchung fortgeschrittenerer Techniken des Kontext-Engineerings.

## Aufkommende Ansätze im Kontext-Engineering

Mit der Weiterentwicklung des Kontext-Engineerings zeichnen sich mehrere vielversprechende Ansätze ab. Sie spiegeln den aktuellen Stand der Überlegungen wider, nicht etablierte Best Practices, und werden sich wahrscheinlich weiterentwickeln, wenn wir mehr Erfahrung mit MCP-Implementierungen sammeln.

### 1. Lineare Verarbeitung in einem einzelnen Thread

Im Gegensatz zu Multi-Agenten-Architekturen, die den Kontext aufteilen, stellen manche Fachleute fest, dass die lineare Verarbeitung in einem einzelnen Thread zu konsistenteren Ergebnissen führt. Das entspricht dem Grundsatz, einen einheitlichen Kontext beizubehalten.
Das folgende Diagramm zeigt, wie eine Aufgabe drei aufeinanderfolgende Verarbeitungsschritte durchläuft,
bevor ein Ergebnis ausgegeben wird.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Bei der linearen Verarbeitung erhält jeder Schritt die Ergebnisse des vorherigen. Ob sie
zuverlässiger oder effizienter als parallele Verarbeitung ist, hängt von der Aufgabe ab;
vergleichen Sie beide Ansätze mit demselben Evaluationsdatensatz.

### 2. Kontext in Abschnitte unterteilen und priorisieren

Große Kontexte in überschaubare Teile zerlegen und die wichtigsten priorisieren.

Beginnen Sie mit dem ausführbaren [Kontextserver](../../../../05-AdvancedTopics/samples/advanced_server.py) und dem
[Client](../../../../05-AdvancedTopics/samples/advanced_client.py). Der Server stellt einen Positivlisten-Katalog und eine Dokumentressourcenvorlage bereit; der Client wählt ein Dokument aus und
übergibt ein explizites Handle zwischen Tool-Aufrufen. Das Fixture implementiert weder die Unterteilung in Abschnitte noch Ranking oder Generierung.
Bei einem größeren Korpus sollten Sie Dokumente vor dem Ranking autorisieren, sie in

begrenzte Abschnitte unterteilen, anhand der Abfrage ranken und die Quellenkennungen beim
Zusammenstellen des ausgewählten Kontexts beibehalten. Messen Sie den Recall und die Token-Nutzung anhand eines
festgelegten Evaluationsdatensatzes. Dies ist Abruflogik der Anwendung und keine
MCP-Funktion. Teilen Sie nur relevanten, autorisierten Kontext und nicht jedes verfügbare
Dokument.
Aus

führen Sie das Beispiel aus: `05-AdvancedTopics`Das Fixture verwendet öffentliche lokale Dokumente. Es fragt keinen Live-Abrufindex ab und bewertet keine Modellausgabe.

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Um diese Aspekte separat zu bewerten, konfigurieren Sie die
Anbieter und vergleichen Sie die Ergebnisse mit einem Evaluationsdatensatz.
Prüfen Sie die Ausgabe auf die Katalogeinträge

und `security` , gefolgt `weather`vom ausgewählten Wetterdokument und einer Einführungskurzübersicht. Das Kontext-Handle
verweist auf serverseitig gespeicherten Zustand; es ist weder ein Zugangsschlüssel noch eine Protokollsitzung.
Falls der Client
nicht importieren kann, aktivieren Sie die Umgebung anhand der `mcp`Einrichtungsanleitung des Moduls
[und führen Sie das Programm erneut aus.](../README.md#run-and-validate) Versuchen Sie diese Überprüfung: Wenn es um das Wetter geht, welches Fixture sollten Sie

auswählen, und sollten Sie den gesamten Katalog als privaten Kontext übermitteln? Wählen Sie
nur relevante, autorisierte Informationen aus und übermitteln Sie nur diese. Der Katalog ist
`weather` synthetisch; seine Auswahl belegt nicht die Qualität eines Live-Abrufsystems.
3. Kontext schrittweise laden

### Kontext nach Bedarf schrittweise laden, statt alles auf einmal.

Im folgenden Diagramm sendet eine Anwendung eine erste Anfrage, der Server
fragt das Modell mit minimalem Kontext ab und ergänzt bei Bedarf Kontext, bevor
er dem Nutzer eine endgültige Antwort zurückgibt.
Beim schrittweisen Laden des Kontexts wird mit minimalem Kontext begonnen und dieser nur bei Bedarf erweitert. Dadurch kann die Token-Nutzung bei einfachen Anfragen deutlich sinken, während komplexe Fragen weiterhin bearbeitet werden können.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

4. Kontextkomprimierung und Zusammenfassungen

### Kontext verkleinern und dabei wesentliche Informationen erhalten.

Bei der Kontextkomprimierung geht es um Folgendes:

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Redundante Informationen entfernen
- Lange Inhalte zusammenfassen
- Wichtige Fakten und Einzelheiten extrahieren
- Entscheidende Kontextelemente bewahren
- Die Token-Effizienz optimieren
- Dieser Ansatz kann besonders nützlich sein, um lange Unterhaltungen innerhalb der Kontextfenster zu halten oder große Dokumente effizient zu verarbeiten. Manche Fachleute verwenden spezielle Modelle, um den Kontext zu komprimieren und den Gesprächsverlauf zusammenzufassen.

Überlegungen zum explorativen Kontext-Engineering


## Bei der Arbeit mit MCP-Implementierungen sollten Sie einige Überlegungen im Blick behalten, während wir das aufkommende Gebiet des Kontext-Engineerings untersuchen. Dabei handelt es sich nicht um verbindliche Best Practices, sondern um Untersuchungsbereiche, die in Ihrem konkreten Anwendungsfall Verbesserungen ermöglichen können.

Berücksichtigen Sie Ihre Kontextziele

### Bevor Sie komplexe Lösungen für die Kontextverwaltung implementieren, formulieren Sie klar, was Sie erreichen möchten:

Welche konkreten Informationen benötigt das Modell, um erfolgreich zu sein?
- Welche Informationen sind unverzichtbar und welche ergänzend?
- Welche Leistungsbeschränkungen gelten für Sie
- Latenz, Token-Begrenzungen, Kosten (Untersuchen Sie mehrschichtige Kontextansätze)?

### Manche Fachleute erzielen gute Ergebnisse, indem sie den Kontext in konzeptuellen Schichten anordnen:

Kernschicht
- **Wesentliche Informationen, die das Modell immer benötigt**: Situationsschicht
- **Kontext, der sich auf die aktuelle Interaktion bezieht**: Unterstützungsschicht
- **Zusätzliche Informationen, die hilfreich sein könnten**: Ebenenschicht
- **Informationen, auf die nur bei Bedarf zugegriffen wird**: Untersuchen Sie Abrufstrategien

### Die Wirksamkeit Ihres Kontexts hängt oft davon ab, wie Sie Informationen abrufen:

Ein Embedding ist eine numerische Darstellung, mit der semantische Ähnlichkeit verglichen wird.
Semantische Suche und Embeddings, um konzeptuell relevante Informationen zu finden

- Stichwortbasierte Suche nach bestimmten Fakten
- Hybride Ansätze, die mehrere Abrufmethoden kombinieren
- Metadatenfilterung, um den Umfang anhand von Kategorien, Daten oder Quellen einzugrenzen
- Experimentieren Sie mit der Kohärenz des Kontexts

### Die Struktur und der Ablauf Ihres Kontexts können sich auf das Verständnis des Modells auswirken:

Zusammengehörige Informationen gruppieren
- Einheitliche Formatierung und Gliederung verwenden
- Wo sinnvoll, eine logische oder chronologische Reihenfolge beibehalten
- Widersprüchliche Informationen vermeiden
- Wägen Sie die Kompromisse von Multi-Agenten-Architekturen ab

### Multi-Agenten-Architekturen sind zwar in vielen KI-Frameworks beliebt, bringen jedoch erhebliche Herausforderungen für die Kontextverwaltung mit sich:

Die Fragmentierung des Kontexts kann zu uneinheitlichen Entscheidungen verschiedener Agenten führen
- Parallele Verarbeitung kann Konflikte verursachen, die sich nur schwer auflösen lassen
- Der Kommunikationsaufwand zwischen Agenten kann Leistungsgewinne zunichtemachen
- Um Kohärenz zu gewährleisten, ist eine komplexe Zustandsverwaltung erforderlich
- In vielen Fällen kann ein Einzelagentenansatz mit umfassender Kontextverwaltung zuverlässigere Ergebnisse liefern als mehrere spezialisierte Agenten mit fragmentiertem Kontext.

Entwickeln Sie Evaluationsmethoden

### Um das Kontext-Engineering im Laufe der Zeit zu verbessern, sollten Sie überlegen, wie Sie den Erfolg messen:

Ein
- A/B-Tests verschiedener Kontextstrukturen/Token-Nutzung und Antwortzeiten überwachen
- Nutzerzufriedenheit und Aufgabenerledigungsraten erfassen
- Analysieren, wann und warum Kontextstrategien scheitern
- Diese Überlegungen betreffen aktive Untersuchungsbereiche im Kontext-Engineering. Mit der Reifung des Fachgebiets werden sich wahrscheinlich klarere Muster und Vorgehensweisen herausbilden.

Die Wirksamkeit von Kontext messen: ein sich entwickelnder Rahmen

## Während sich Kontext-Engineering als Konzept herausbildet, beginnen Fachleute zu untersuchen, wie sich seine Wirksamkeit messen lässt. Einen etablierten Rahmen gibt es noch nicht, doch verschiedene Kennzahlen werden in Betracht gezogen, die künftige Arbeit unterstützen könnten.

Mögliche Bewertungsdimensionen

### 1. Überlegungen zur Eingabeeffizienz


#### Verhältnis von Kontext zu Antwort

- **Wie viel Kontext wird im Verhältnis zur Größe der Antwort benötigt?**: Wie viel Kontext wird im Verhältnis zur Größe der Antwort benötigt?
- **Token-Nutzung**: Wie viel Prozent der bereitgestellten Kontext-Tokens beeinflussen die Antwort?
- **Kontextreduzierung**: Wie effektiv lassen sich Rohinformationen komprimieren?

#### 2. Leistungsaspekte

- **Auswirkungen auf die Latenz**: Wie wirkt sich die Kontextverwaltung auf die Antwortzeit aus?
- **Token-Ökonomie**: Optimieren wir die Token-Nutzung effektiv?
- **Präzision des Abrufs**: Wie relevant sind die abgerufenen Informationen?
- **Ressourcennutzung**: Welche Rechenressourcen werden benötigt?

#### 3. Qualitätsaspekte

- **Relevanz der Antwort**: Wie gut geht die Antwort auf die Anfrage ein?
- **Faktische Genauigkeit**: Verbessert die Kontextverwaltung die faktische Korrektheit?
- **Konsistenz**: Sind die Antworten bei ähnlichen Anfragen konsistent?
- **Halluzinationsrate**: Verringert ein besserer Kontext die Halluzinationen des Modells?

#### 4. Aspekte der Nutzererfahrung

- **Rückfragequote**: Wie oft benötigen Nutzer eine Klarstellung?
- **Aufgabenerfüllung**: Erreichen Nutzer ihre Ziele erfolgreich?
- **Zufriedenheitsindikatoren**: Wie bewerten Nutzer ihre Erfahrung?

### Explorative Messansätze

Berücksichtigen Sie bei Experimenten mit Context Engineering in MCP-Implementierungen die folgenden explorativen Ansätze:

1. **Basisvergleiche**: Legen Sie eine Basis mit einfachen Kontextansätzen fest, bevor Sie anspruchsvollere Methoden testen

2. **Schrittweise Änderungen**: Ändern Sie jeweils nur einen Aspekt der Kontextverwaltung, um dessen Auswirkungen zu isolieren

3. **Nutzerzentrierte Bewertung**: Kombinieren Sie quantitative Kennzahlen mit qualitativem Nutzerfeedback

4. **Fehleranalyse**: Untersuchen Sie Fälle, in denen Kontextstrategien versagen, um mögliche Verbesserungen zu erkennen

5. **Mehrdimensionale Bewertung**: Berücksichtigen Sie die Kompromisse zwischen Effizienz, Qualität und Nutzererfahrung

Dieser experimentelle, facettenreiche Messansatz passt zum noch jungen Charakter des Context Engineering.

## Abschließende Gedanken

Context Engineering ist ein aufstrebendes Forschungsgebiet, das sich als zentral für effektive MCP-Anwendungen erweisen könnte. Wenn Sie sorgfältig berücksichtigen, wie Informationen durch Ihr System fließen, können Sie möglicherweise KI-Erlebnisse schaffen, die effizienter, präziser und für Nutzer wertvoller sind.

Die in diesem Modul vorgestellten Techniken und Ansätze sind frühe Überlegungen zu diesem Thema und keine etablierten Praktiken. Mit der Weiterentwicklung der KI-Fähigkeiten und einem tieferen Verständnis könnte sich Context Engineering zu einer stärker definierten Disziplin entwickeln. Vorerst scheint das Experimentieren in Verbindung mit sorgfältiger Messung der produktivste Ansatz zu sein.

## Mögliche zukünftige Entwicklungen

Das Gebiet des Context Engineering steckt noch in den Anfängen, doch zeichnen sich bereits mehrere vielversprechende Entwicklungen ab:

- Grundsätze des Context Engineering könnten die Modellleistung, Effizienz, Nutzererfahrung und Zuverlässigkeit erheblich beeinflussen
- Einfädige Ansätze mit umfassender Kontextverwaltung könnten bei vielen Anwendungsfällen Mehr-Agenten-Architekturen überlegen sein
- Spezialisierte Modelle zur Kontextkomprimierung könnten zu Standardkomponenten in KI-Pipelines werden
- Das Spannungsverhältnis zwischen Vollständigkeit des Kontexts und Token-Begrenzungen wird wahrscheinlich Innovationen im Umgang mit Kontext vorantreiben
- Wenn Modelle zunehmend besser in der effizienten, menschenähnlichen Kommunikation werden, könnte echte Zusammenarbeit mehrerer Agenten praktikabler werden
- MCP-Implementierungen könnten sich weiterentwickeln und Muster der Kontextverwaltung standardisieren, die sich aus den aktuellen Experimenten ergeben

Das folgende Diagramm veranschaulicht einen Kreislauf: Aus Erkundung entstehen neue
Muster, Validierung führt zu etablierten Praktiken, Anwendung zu neuen Herausforderungen
und Innovation zurück zur Erkundung.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Ressourcen

### Offizielle MCP-Ressourcen
- [Model Context Protocol-Website](https://modelcontextprotocol.io/)
- [Spezifikation des Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-Dokumentation](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visuelles Testtool für MCP-Server

### Artikel zum Context Engineering
- [Keine Mehr-Agenten-Systeme entwickeln: Grundsätze des Context Engineering](https://cognition.ai/blog/dont-build-multi-agents) - Einblicke von Walden Yan in die Grundsätze des Context Engineering
- [Ein praktischer Leitfaden zum Entwickeln von Agenten](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAIs Leitfaden für effektives Agentendesign
- [Effektive Agenten entwickeln](https://www.anthropic.com/engineering/building-effective-agents) - Anthropics Ansatz zur Agentenentwicklung

### Weiterführende Forschung
- [Dynamische Abruf-Erweiterung für große Sprachmodelle](https://arxiv.org/abs/2310.01487) - Forschung zu dynamischen Abrufansätzen
- [In der Mitte verloren: Wie Sprachmodelle lange Kontexte nutzen](https://arxiv.org/abs/2307.03172) - Wichtige Forschung zu Mustern der Kontextverarbeitung
- [Hierarchische, textkonditionierte Bildgenerierung mit CLIP-Latents](https://arxiv.org/abs/2204.06125) - DALL-E-2-Artikel mit Erkenntnissen zur Kontextstrukturierung
- [Die Rolle des Kontexts in Architekturen großer Sprachmodelle untersuchen](https://aclanthology.org/2023.findings-emnlp.124/) - Aktuelle Forschung zum Umgang mit Kontext
- [Zusammenarbeit mehrerer Agenten: Ein Überblick](https://arxiv.org/abs/2304.03442) - Forschung zu Mehr-Agenten-Systemen und ihren Herausforderungen

### Weitere Ressourcen
- [Gesprächsverlauf und Kontextfenster verwalten](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dynamische Auswahl von Communities](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentation zu Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit für Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Wie geht es weiter? 

**Zurück:** [Foundry-Agentenintegration](../mcp-foundry-agent-integration/README.md) ·
**Weiter:** [Benutzerdefinierter MCP-Transport](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->