# Konzepte der Kernarchitektur

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Dies ist eine Architektureinheit für die [gemeinsame Anwendung](../solution/README.md),
keinen zweiten eigenständigen Server.
Planen Sie 45–90 Minuten ein, ohne Einrichtung und Downloads. Lesen Sie zuerst die
[Einführung](../00-Introduction/README.md) zuerst. Für die Offline-Übung ist außerdem die
erforderlich [Einrichtung der Lösung](../solution/README.md#run-without-external-services).

## Lernziele

- Analysieren Sie die Protokoll-, Geschäfts-, Daten- und Infrastrukturebenen.
- Erläutern Sie die Zuständigkeit jeder Komponente.
- Entwerfen Sie ein relationales Schema für mehrere Mandanten.
- Implementieren Sie Pooling und die Verwaltung von Ressourcenlebenszyklen.
- Wenden Sie Muster für Fehlerbehandlung und Protokollierung an.
- Bewerten Sie architektonische Kompromisse.

## Folgen Sie dem Abhängigkeitsgraphen

| Datei | Zuständigkeit | Lesen Sie die Datei im Hinblick auf |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, Tools, Principal-Prüfungen, MRTR | Grenzen von Anfragen |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Einstellungen, Repository- und Embedder-Protokolle, echte Adapter | Ressourcenlebenszyklus und SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Retail-Tabellen, Schlüssel, RLS und Indizes | Datenintegrität |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Offizieller Client, explizite Ermittlung und Aufrufe | Protokollablauf auf Hostseite |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Einbettungserfassung nur für Operatoren | Trennung von Lese- und Schreibberechtigungen |

`create_server(repository, embedder, principal)` kombiniert das offizielle SDK mit
injizierten externen Abhängigkeiten. In der Produktionsumgebung werden echte Adapter in
`dependencies`erstellt; Tests erstellen Fakes im Testpaket. Es gibt keine Produktions-
Umgebungsvariable, die die Sicherheit deaktiviert oder die Datenbank durch Fake-Daten ersetzt.

Der Produktionslebenszyklus öffnet einen Pool und einen HTTP-Client einmalig und schließt sie beim
Herunterfahren. Jeder Datenbankvorgang bezieht eine eigene Verbindung und Transaktion.
Bewahren Sie niemals eine ausgecheckte Verbindung, eine Store-Auswahl oder ein Bearer-Token in einem
prozessglobalen „aktueller Benutzer“-Objekt auf.

## Transportlebensdauer von Berechtigungen trennen

Anfragen nach MCP 2026-07-28 sind in sich abgeschlossen. Die Wiederverwendung einer HTTP-Verbindung oder einer stdio-
Pipe authentifiziert keinen neuen Vorgang. Der Principal des lokalen Prozesses wird
durch seinen vertrauenswürdigen Operator festgelegt, während jeder Tool-Aufruf seinen Store und seine
Abfrageparameter angibt.

Bei einem Remote-Betrieb mit mehreren Benutzern wird ein Principal aus einem Token abgeleitet, das bei
**jeder HTTP-Anfrage validiert wird.**, Verwenden Sie diesen an die Anfrage gebundenen Principal dann innerhalb derselben Service-
Grenze. Machen Sie `ALLOWED_STORES` nicht vom Client steuerbar und verwenden Sie keinen weitergeleiteten Header
als Identität, sofern dafür kein geschützter, authentifizierter Gateway-Vertrag besteht.

Für diese begrenzten Abfragen ist kein anrufübergreifendes Anwendungshandle erforderlich. Wenn Sie
Paginierung oder einen Berichtsauftrag hinzufügen, gestalten Sie das Handle explizit, undurchsichtig, kurzlebig,
widerrufbar und an den authentifizierten Aufrufer, Mandanten, Vorgang und
normalisierte Argumente gebunden. Autorisieren Sie jede Abfrage erneut. Ein Handle ist kein Bearer-
Berechtigungsnachweis und keine Berechtigung, den Store zu ändern.

## Die Datenbankschicht entwerfen

Jede mandanteneigene Tabelle enthält `store_id`. Zusammengesetzte Fremdschlüssel verhindern, dass
eine Position auf ein Produkt oder einen Verkauf aus einem anderen Store verweist.
Abfragen enthalten eine explizite Store-Bedingung **und** verwenden RLS als zusätzliche Schutzmaßnahme.

`PostgresRepository.connection` öffnet `transaction(readonly=True)` und ruft auf
`set_config('app.store_id', $1, true)`. Der abschließende `true` macht den Kontext
transaktionslokal. Commit, Rollback und Abbruch müssen die Verbindung stets freigeben, ohne den Store des nächsten Aufrufers
zu übernehmen.

Die Laufzeitrolle ist weder Tabellenbesitzer noch Superuser noch eine `BYPASSRLS` Rolle. Sie verfügt nur über
ausschließlich SELECT-Berechtigungen. Der Pool begrenzt gleichzeitige Verbindungen auf fünf und
erzwingt ein zehnsekündiges Befehls/Anweisungszeitlimit. Dies sind Beispielgrenzen,
keine allgemeingültigen Empfehlungen zur Dimensionierung.

## Nützliche Fehler und Telemetrie auswählen

Erwartete Fehler bei Eingaben, Autorisierung und Abhängigkeiten werden zu Tool-Fehlern,
nicht zu leeren erfolgreichen Berichten. Datenbank-/und Providerdetails erscheinen in den Operator-
Diagnosen nur als bereinigte Fehlertypen. Tool-Namen und verstrichene Zeit sind
sichere Betriebskennzeichnungen; rohe Prompts, SQL-Werte, Tokens und Kundenzeilen
sind es nicht.

Das Berichtstool schreibt eine bereinigte Zeilenanzahl über Pythons
`logging` Modul auf stderr. Es sendet keine MCP-Protokollbenachrichtigungen: Die Protokollprotokollierung
(`logging/setLevel`, `notifications/message`) ist in 2026-07-28 veraltet, daher
stützt sich das Beispiel nicht auf die veraltete Protokollierungshilfe des SDK. Eine Anfrage, die den
Metadatenschlüssel `io.modelcontextprotocol/logLevel` angibt, erhält dennoch keine
Protokollbenachrichtigung. Operator-Protokolle bleiben auf stderr, damit stdout MCP-
JSON-RPC enthält.

## Übung

Führen Sie [die Offline-Testsuite](../solution/README.md#run-without-external-services).
Verfolgen Sie einen erfolgreichen Bericht und einen Datenbankfehler anhand des Quellcodes und der
Tests. Zeichnen Sie dann Ihre eigene Ebenengrenze für einen Remote-Principal mit Token-Authentifizierung,
ohne die Repository-Schnittstelle zu ändern.

Vergleichen Sie ein RLS-Design mit gemeinsamem Schema mit separaten Datenbanken pro Mandant. Besprechen Sie
Verbindungsanzahl, Migrationen, Backup-Wiederherstellung, Bedienfehler und den
Schadensradius. Erläutern Sie, warum erzwungene Indexscans oder eine Vergrößerung des Pools ohne Messungen
die Leistung verschlechtern können.

Prüfen Sie Ihre Antwort: Eine transaktionslokale Store-Einstellung endet mit der Transaktion,
während der Pool die Verbindung wiederverwenden kann. Eine separate Datenbank pro Mandant bietet
eine andere Isolationsgrenze, verursacht aber zusätzlichen Bereitstellungs- und Migrationsaufwand.

## Das haben Sie gelernt

Gemeinsam genutzte Infrastruktur, keine impliziten Benutzerberechtigungen.
[Zurück: Einführung](../00-Introduction/README.md) |
[Weiter: Sicherheit und Mandantenfähigkeit](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->