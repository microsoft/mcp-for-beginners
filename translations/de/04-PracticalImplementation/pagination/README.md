# Paginierung und große Ergebnismengen

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Fortgeschritten. **Geschätzte Dauer:** 45–90 Minuten, ohne Einrichtung
und Downloads. Verwende CPython `3.13.17` und das offizielle `mcp`-SDK `2.3.0`.

Schließe vor dem Start [praktische Implementierung](../README.md) ab oder
fühle dich sicher dabei, einen Python-Client und -Server über die Standardeingabe/-ausgabe
(`stdio`) auszuführen. Ein Cursor ist ein vom Server bereitgestelltes Lesezeichen für die nächste Seite; ein
opaker Cursor ist ein Wert, den der Client als nicht näher interpretierten Wert behandelt.

Lerne, begrenzte Seiten zurückzugeben, einen opaken Cursor weiterzugeben, eine stabile Sortierung beizubehalten
und ungültige Cursor abzulehnen. Der ausführbare
[Server](../../../../04-PracticalImplementation/pagination/server.py) und [Client](../../../../04-PracticalImplementation/pagination/client.py) verwenden das offizielle SDK.

## Warum paginieren?

Die Rückgabe einer ganzen Datenbank oder eines Verzeichnisses kann den Speicher erschöpfen, die erste
nützliche Antwort verzögern und das Kontext- oder Anfragelimit eines Clients überschreiten. Rufe jeweils eine begrenzte Seite ab und
verarbeite sie.

MCP unterstützt Cursor-Paginierung bei `tools/list`, `resources/list`,
`prompts/list` und `resources/templates/list`. Eine Seite enthält Einträge und,
wenn es eine weitere Seite gibt, `nextCursor`. Der Client sendet diesen exakten Wert als
`cursor` in der nächsten Anfrage. Ein fehlendes oder null `nextCursor` beendet den Durchlauf.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Das vollständige Beispiel ausführen

Verwende in diesem Verzeichnis Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Der Client startet seinen eigenen Unterprozess und gibt alle zwölf Elementnamen als JSON aus.
Die Testsuite deckt diesen Katalog, eine Fixture mit leerem Cursor, das Caching-Labor
und das praktische Python-Beispiel ab.
Suche nach `"items": ["Item 001", ... "Item 012"]` und
`"supported_versions"` mit `2026-07-28`. Das genaue JSON wird in
einer Zeile ausgegeben. Drücke Strg+C, um vorzeitig abzubrechen.

Wenn PowerShell die Aktivierung blockiert, verwende stattdessen direkt den Interpreter:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
dann `.\.venv\Scripts\python.exe client.py` und
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` nach
der Installation. Wenn ein Import fehlschlägt, prüfe, ob der Installationsbefehl
in der aktiven Umgebung erfolgreich war.

**Windows-Fehlerbehebung:** Die Erkennung kann selbst mit
`PYTHONUNBUFFERED=1` zu einer Zeitüberschreitung führen. Wenn beim Client oder bei den Tests beim Warten auf
`server/discover` eine Zeitüberschreitung auftritt, prüfe deine Python- und `mcp`-Versionen, notiere den Fehler
und gehe nicht davon aus, dass der Katalog vollständig durchlaufen wurde.

Der Katalog ist öffentlich, unveränderlich und absichtlich klein: zwölf Ressourcen,
die in Seiten zu je vier Einträgen bereitgestellt werden. Er veranschaulicht weder Datenbankleistung noch
Autorisierung. Beide Endpunkte sind lokale stdio-Prozesse, keine Remotedienste.

## Die Implementierung verstehen

### Server-Callbacks

[server.py](../../../../04-PracticalImplementation/pagination/server.py) verwendet den Callback `on_list_resources` des Low-Level-SDKs,
weil er die Paginierung explizit steuern muss. Ein Callback ist eine Funktion, die das
SDK aufruft, wenn eine Anfrage eintrifft. Dieser Callback erhält Paginierungsparameter
und gibt ein `ListResourcesResult` zurück. Das SDK ergänzt die
Details und Cache-Hinweise des Servers: „private“ bedeutet, dass das Ergebnis nicht für einen gemeinsamen Cache bestimmt ist,
und eine Lebensdauer von null bedeutet, dass es nicht als neues Ergebnis wiederverwendet werden sollte.

Der Server erkennt nur die exakten Lesezeichen, die er für die Katalogversion
`v1` ausgeben kann. Er wandelt beliebige Eingaben niemals in einen ungeprüften Listenoffset um.
Ein leerer, fehlerhafter, außerhalb des gültigen Bereichs liegender oder veralteter Cursor gibt `-32602`
(`Invalid Params`) zurück, anstatt stillschweigend mit der ersten Seite neu zu beginnen. Dieser
Server gibt niemals `""` aus, daher ist ein leerer Cursor hier einfach ein Cursor, den er nicht
ausgegeben hat. Ein anderer Server kann `""` als echten Cursor ausgeben; siehe
[Einen leeren Cursor von einem fehlenden unterscheiden](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` löst nur URIs auf, die im selben Katalog vorhanden sind; ein unbekanntes
Element gibt ebenfalls `-32602` zurück.

Die Zeichenfolgendarstellung dieser Lesezeichen ist keine Client-API. Clients
dürfen sie nicht analysieren, inkrementieren oder eigene Lesezeichen erstellen.

### Client-Durchlauf

[client.py](../../../../04-PracticalImplementation/pagination/client.py) wählt das aktuelle Protokoll aus und sendet
`server/discover`, um abzufragen, was der Server unterstützt. Das SDK hält außerdem ein
vorausgefülltes Erkennungsergebnis bereit, wenn eine Version ausgewählt wird. Dieses lokale Ergebnis
allein beweist nicht, dass der Server eine Anfrage erhalten hat, daher prüft der Client
die tatsächliche Antwort und verwendet sie.

Der Durchlauf:

1. Fordert die erste Seite ohne Cursor an.
2. Verarbeitet die zurückgegebenen Einträge und liest deren Ressourcen.
3. Gibt `next_cursor` unverändert zurück.
4. Stoppt nur, wenn kein nächster Cursor vorhanden ist. Die Prüfung lautet `cursor is None`, daher
   wird der Durchlauf mit einem Cursor als leerer Zeichenfolge fortgesetzt.
5. Lehnt einen wiederholten Cursor ab, anstatt endlos weiterzulaufen.

Der Helfer `iter_pages(client)` in [client.py](../../../../04-PracticalImplementation/pagination/client.py) setzt die Schritte 1,
3, 4 und 5 um und liefert jeweils eine Seite.

Diese winzige Demonstration sammelt zwölf Elementnamen, um die Ausgabe lesbar zu halten.
Bei großen Datensätzen solltest du jede Seite innerhalb der Schleife verarbeiten oder ausgeben, anstatt
alle Einträge aufzubewahren. Begrenze außerdem die Gesamtzahl der Seiten, die verstrichene Zeit und die nachgelagerten
Ressourcenabrufe entsprechend dem Budget deiner Anwendung.

## Einen leeren Cursor von einem fehlenden unterscheiden

Eine Anfrage ohne `cursor` fordert die erste Seite an. Eine Anfrage mit
`cursor: ""` fordert die Seite an, die der Server mit der leeren Zeichenfolge bezeichnet hat.
Dies sind unterschiedliche Anfragen und sie sollten daher unterschiedlich behandelt werden.

Die [Paginierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
besagt:

- Clients **MÜSSEN** Cursor als opake Token behandeln.
- Eine leere Zeichenfolge ist ein gültiger Cursor und darf daher **NICHT** als
  Ende der Ergebnisse behandelt werden.
- Clients **SOLLTEN** ein fehlendes `nextCursor` als Ende der Ergebnisse behandeln.
- Ungültige Cursor **SOLLTEN** einen Fehler mit dem Code `-32602` ergeben.
- Clients **DÜRFEN NICHT** von einer festen Seitengröße ausgehen.

Die [Caching-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
ergänzt, dass Server für eine bestimmte Listenanfrage **MÜSSEN** für alle Antwortseiten denselben `cacheScope`
anwenden.

Übung: Vergleiche den Cursor in Python mit `None`. `if not cursor` und
`if cursor:` behandeln beide `""` als „keine weiteren Seiten“, sodass der Durchlauf vorzeitig endet
und der Rest der Liste stillschweigend verworfen wird. Vergleiche in TypeScript mit
`undefined`, anstatt den Wahrheitswert zu prüfen.

Die [Paginierungstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verwenden einen kleinen
Fixture-Server, dessen erstes `nextCursor` `""` ist. Sie prüfen jeden Fall
einzeln:

| Test | Anfrage | Was damit nachgewiesen wird |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Kein Cursor | Der Server gibt die erste Seite zurück, und ihr `nextCursor` ist `""`, was bedeutet, dass weitere Ergebnisse folgen. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Der Server gibt die zweite Seite zurück, nicht die erste. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Der Durchlauf sendet keinen Cursor, dann `""`, dann `page-3`, gibt alle fünf Elemente zurück, und jede Seite hat dasselbe `ttlMs` und `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Zwischengespeicherte erste Seite, dann `cursor: ""` | Der SDK-Client hat nur die Seite ohne Cursor zwischengespeichert. Die Anfrage `""` erreichte weiterhin den Server. |

Um die Tests selbst zu überprüfen, ändere `if cursor is None` in `iter_pages` zu
`if not cursor` und führe sie aus. Der Durchlauftest schlägt fehl, weil nur die erste
Seite abgerufen wird. Mache die Änderung anschließend rückgängig.

## Eine Cursor-Strategie auswählen

| Daten | Geeigneter Ansatz | Wichtige Einschränkung |
| --- | --- | --- |
| Unveränderlicher Katalog | Exakte versionierte Lesezeichen | Veraltete Versionen ablehnen |
| Sich ändernde Tabelle | Stabiler Schlüssel plus Tie-Breaker | Verhalten bei Einfügen/Löschen festlegen |
| Bericht mit Snapshot, zu einem bestimmten Zeitpunkt fixiert | Snapshot-ID und letzter Schlüssel | Gespeicherte Snapshots verfallen lassen |
| Private Abfrage | Geschützter und an den Aufrufer gebundener Status | Jede Seite erneut autorisieren |

Wenn Zeilen denselben Sortierwert haben, ist ein Tie-Breaker ein zusätzlicher eindeutiger Wert,
beispielsweise eine Element-ID, der eine konsistente Reihenfolge vorgibt.

Opak bedeutet nicht verschlüsselt oder unerratbar. Ein Cursor ist weder eine Authentifizierung
noch eine Berechtigung zum Lesen eines Elements. Base64 stellt Daten als Text dar und lässt sich leicht
dekodieren; es ist keine Verschlüsselung. Base64 allein bietet weder Integrität noch
Vertraulichkeit. Bei sensiblen Daten musst du jeden Cursorstatus an den verifizierten
Aufrufer, die Abfrage, die Sortierreihenfolge, die Datensatzversion und den Ablaufzeitpunkt binden. Lehne manipulierten oder
abgelaufenen Status ab und vermeide Geheimnisse in Cursorn.

Wende bei Datenbanken Sortierung, Filterung und Seitenlimits an der Datenquelle an.
Alle Zeilen zu laden und sie anschließend aufzuteilen, löst den Speicherdruck nicht.
Gehe nicht davon aus, dass die Iterationsreihenfolge eines Verzeichnisses über mehrere Seitenanfragen hinweg stabil ist.

## Verhalten überprüfen

Die [Protokolltests](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) verwenden echte SDK-
Clients und Unterprozesse. Sie überprüfen:

- Alle drei Seiten sind begrenzt, geordnet, vollständig und überschneiden sich nicht.
- Die letzte Seite hat keinen Fortsetzungscursor.
- Eine wiederholte Anfrage für die erste Seite ist deterministisch.
- Ungültige und veraltete Cursor schlagen fehl, anstatt eine wie eine erfolgreiche Seite aussehende Antwort zurückzugeben.
- Aufgelistete Ressourcen können gelesen werden; unbekannte Ressourcen schlagen fehl.
- Aktuelle Ergebnistypen und Cache-Felder sind vorhanden.

Die [Paginierungstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) prüfen
fehlende und leere Zeichenfolgen als Cursor getrennt, wie unter
[Einen leeren Cursor von einem fehlenden unterscheiden](#tell-an-empty-cursor-from-an-omitted-one) beschrieben.
Führe in diesem Verzeichnis beide Dateien aus:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Führe mit der [Einrichtung der Inspector-CLI](../README.md#inspector-cli-setup) Folgendes aus:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Der Listenbefehl von Inspector kann Cursor automatisch verfolgen und alle
zwölf Einträge anzeigen. Verwende die SDK-Tests, um die einzelnen Seiten mit je vier Einträgen zu untersuchen.

## Weiterlernen

**Prüffrage:** Warum muss ein Client `nextCursor` unverändert zurückgeben? Der Server
bestimmt die Bedeutung des Lesezeichens; es zu erstellen oder zu ändern kann die
falsche Seite auswählen oder zu einem Fehler wegen eines ungültigen Cursors führen.

Du hast drei begrenzte Seiten durchlaufen und gelernt, dass ein Cursor keine
Autorisierungsberechtigung ist. Kehre zur [praktischen Implementierung](../README.md) zurück oder
fahre mit [Best Practices](../../08-BestPractices/README.md) und
[Fallstudien](../../09-CaseStudy/README.md) fort. Für einen tieferen Einblick in die Kontextverwaltung
siehe die optionale Lektion [Kontext-Engineering](../../05-AdvancedTopics/mcp-contextengineering/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->