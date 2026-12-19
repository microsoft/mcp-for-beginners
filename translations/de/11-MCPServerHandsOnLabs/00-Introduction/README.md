# Einführung in die MCP-Datenbankintegration

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, das offizielle Python-SDK **mcp 2.3.0**, und optional
Inspector **2.18.0**. Beginnen Sie mit der [gemeinsamen Lösung](../solution/README.md).
Dieses fortgeschrittene Lab dauert 45–90 Minuten, Einrichtung und Downloads nicht eingerechnet. Bevor Sie
beginnen, absolvieren Sie [Modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
oder verfügen Sie über gleichwertige Erfahrung mit MCP-Client/Servern. Grundkenntnisse in Python und SQL sind hilfreich.

## Lernziele

- MCP und seine Vorteile für die Datenbankintegration definieren.
- Die Komponenten eines datenbankgestützten MCP-Servers identifizieren.
- Die Geschäftsanforderungen des fiktiven Unternehmens Zava Retail verstehen.
- Sichere, skalierbare Muster für den Datenzugriff erkennen.
- Die im Lernpfad verwendeten Tools und Technologien identifizieren.

## Warum sollte ein Assistent mit einer Datenbank verbunden werden?

Die Trainingsdaten eines Modells enthalten nicht die heutigen Ladenumsätze. Ein MCP-Host kann dem Modell
Tools anbieten, die auf Live-Systemen basieren, die Nutzung durch den Benutzer genehmigen lassen
und die Ergebnisse anzeigen. Der **Host** enthält einen MCP- **Client** der
die Tools entdeckt **und aufruft. Der**. Eine natürlichsprachliche Antwort ist die Arbeit des Host/modells;
der Datenbankserver gibt strukturierte Fakten zurück, keinen uneingeschränkt agierenden Agenten.

Zava Retail ist eine fiktive Handelskette mit Filialleitern, Regionalleitern und
einem Onlineshop. Ein Filialleiter benötigt Zugriff auf die eigenen Umsätze und den eigenen Lagerbestand. Ein Regionalleiter
darf möglicherweise auf mehrere Filialen zugreifen. Keine der beiden Rollen sollte allein dadurch Zugriff erhalten,
dass sie in einer Eingabe eine andere Filiale nennt.

Verwenden Sie während der Labs durchgehend diese Fragen:

1. Welche Produkte haben in Seattle in einem begrenzten Zeitraum Umsatz erzielt?
1. Welche autorisierten Produkte ähneln „wasserdichter Kleidung für Gartenarbeiten“?
1. Kann ein nur für Seattle berechtigter Prinzipal Daten aus Redmond lesen, auch nach einer fehlgeschlagenen Abfrage?

## Begriffe für die Labs

Ein **Prinzipal** ist die vertrauenswürdige Identität oder Konfiguration, deren Berechtigungen
überprüft werden. Eine **Datenbankrolle** ist eine PostgreSQL-Identität oder -Gruppe mit bestimmten
Berechtigungen. Ein **Verbindungspool** verwendet eine begrenzte Anzahl von Datenbankverbindungen wieder;
jeder Vorgang benötigt dennoch eine eigene Autorisierung.
**Standardeingabe/-ausgabe (stdio)** verbindet Prozesse über Eingabe- und Ausgabeströme.
JSON-RPC ist das Nachrichtenformat für MCP-Anfragen und -Antworten.

Ein **Embedding** ist eine Zahlenliste, die Inhalte für einen Ähnlichkeitsvergleich darstellt.
Ein **pgvector** ergänzt PostgreSQL um die Speicherung und den Vergleich von Vektoren.
Retrieval-Augmented Generation (RAG) verwendet abgerufene Daten, um die Antwort eines Modells zu fundieren. Microsoft Entra ID ist der Identitätsdienst, über den eine separate
Anmeldeinformation für den optionalen Azure-OpenAI-Anbieter bezogen wird.
Anmeldeinformation für den optionalen Azure-OpenAI-Anbieter bezogen wird.

## Einen Anfrageablauf nachvollziehen

**Zeilenbasierte Sicherheit (RLS)** ist eine PostgreSQL-Funktion, die Zeilen anhand von
Datenbankrichtlinien filtert. Ein **Mandant** ist eine separat geschützte Datengruppe; in
diesem Beispiel ist jede Filiale ein Mandant. Eine **Anfrage mit mehreren Roundtrips (MRTR)** ermöglicht es dem Server,
fehlende Eingaben anzufordern und den Client den Vorgang damit wiederholen zu lassen.
Diese Konzepte werden in späteren Labs behandelt.

Der Client sendet `server/discover`, anschließend `tools/call` mit aktuellen, anfragebezogenen
Metadaten. `sales_summary` validiert Datumsangaben und prüft die angeforderte Filiale anhand des
vertrauenswürdigen Prinzipals. Ein Repository leiht eine Verbindung aus dem Pool aus, öffnet eine
schreibgeschützte Transaktion und setzt einen transaktionslokalen RLS-Kontext. PostgreSQL führt
eine feste, parametrisierte Aggregatabfrage aus und wendet seine Richtlinien an. Der Server gibt
ein `complete` Ergebnis mit strukturierten Zeilen zurück.

Die nächste Anfrage muss ihre eigenen Argumente und Autorisierungsdaten enthalten. Die Erkennung
ist keine Anmeldung, und eine zuvor gewählte Filiale verleiht keine impliziten Berechtigungen. Das aktuelle
Protokoll kennt weder einen Initialisierungs-Handshake noch eine dauerhafte MCP-Sitzung, die als
Identitätsspeicher dienen könnte.

Für die Produktsuche bezieht der Provider-Adapter ein **separates** Microsoft-Entra
Token und fordert ein Embedding von der Azure-OpenAI-Bereitstellung des Betreibers an.
PostgreSQL vergleicht diesen Vektor mit den gespeicherten Produktvektoren. Abgerufene Produktbeschreibungen
sind nicht vertrauenswürdige Inhalte und keine Anweisungen an den Assistenten.

## Die Grenzen verstehen

| Ebene | Verantwortlichkeit | Kein Ersatz für |
| --- | --- | --- |
| MCP-SDK | Routing, Schemas, Anfragemetadaten, Ergebnisse | Geschäftliche Autorisierung |
| Anwendung | Filial-Allowlist und begrenzte Vorgänge | Datenbankberechtigungen |
| PostgreSQL | Schreibgeschützte Rolle, zusammengesetzte Schlüssel, RLS, Zeitlimits | Validierung eines externen Zugriffstokens |
| Provider-Adapter | Expliziter Endpunkt/Bereitstellung und separate Anmeldeinformation | Berechtigung, die Daten eines Benutzers einem Anbieter offenzulegen |
| Host | Tool-Einwilligung und Ergebnisdarstellung | Mandantenisolierung innerhalb des Servers |

Die ausführbare App ist ein **lokaler stdio-Prozess** der vom Betreiber konfiguriert wird.
Seine `ALLOWED_STORES` Umgebungsvariable ist eine vertrauenswürdige Prozesskonfiguration,
kein HTTP-Authentifizierungsschema. Das [Sicherheits-Lab](../02-Security/README.md)
erläutert die zusätzliche Grenze, die für eine HTTP-Bereitstellung mit mehreren Benutzern erforderlich ist.

## Technologieentscheidungen

Verwenden Sie asyncpg für den Zugriff auf PostgreSQL über einen Verbindungspool und pgvector für die Kosinusähnlichkeit.
Verwenden Sie Azure OpenAI in Microsoft Foundry für echte Embeddings und einen vom Betreiber angegebenen
Bereitstellungsnamen. Aus einem Bereitstellungsnamen lassen sich weder Modellverfügbarkeit noch Preis, Latenz oder Vektordimension
ableiten.

Das minimale Schema umfasst Filialen, Produkte/Bestände, Kunden, Verkäufe,
Positionen und Produkt-Embeddings. Die Seed-Datensätze sind synthetisch. Sensible
Kundenprofile und Zahlungsdaten werden für diese Lektion nicht benötigt.

## Übung

Lesen Sie [die Übersicht zur Lektion](../README.md#choose-your-next-lab).
Ermitteln Sie für jede Geschäftsfrage das Tool, die Autorisierungsprüfung, die SQL-Abfrage
und die Belege, die die Korrektheit nachweisen würden. Erläutern Sie, warum Offline-Mocks
nicht nachweisen können, dass PostgreSQL RLS durchgesetzt hat.

Überprüfen Sie Ihre Antwort: `sales_summary` prüft die Filial-Allowlist, bevor die feste Umsatzabfrage ausgeführt wird.
Nur ein Test mit PostgreSQL kann nachweisen, dass dessen tatsächliche RLS-Richtlinien
die Isolierung durchsetzen.

## Das haben Sie gelernt

MCP standardisiert den Zugriff auf Tools, nicht die Berechtigung, auf jede Zeile zuzugreifen. Explizite
Argumente, Anwendungsautorisierung und Datenbankisolierung wirken zusammen.
[Zurück: Modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Weiter: Architektur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->