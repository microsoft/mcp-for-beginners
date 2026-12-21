# Paginierung und große Ergebnismengen

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzte Dauer:** 45–90 Minuten, ohne Einrichtungszeit
und Downloads. Verwenden Sie CPython `3.13.17` und das offizielle `mcp` SDK `2.3.0`.

Schließen Sie vor Beginn [die praktische Implementierung](../README.md) ab oder seien Sie
mit der Ausführung eines Python-Clients und -Servers über die Standardeingabe/-ausgabe
(`stdio`). Ein Cursor ist ein vom Server bereitgestelltes Lesezeichen für die nächste Seite; ein
undurchsichtiger Cursor ist ein Wert, den der Client als nicht interpretierbar behandelt.

Lernen Sie, begrenzte Seiten zurückzugeben, einen undurchsichtigen Cursor weiterzugeben, eine stabile Sortierung beizubehalten
und ungültige Cursor zurückzuweisen. Der ausführbare
[Server](../../../../04-PracticalImplementation/pagination/server.py) und der [Client](../../../../04-PracticalImplementation/pagination/client.py) verwenden das offizielle SDK.

## Warum paginieren?

Die Rückgabe einer vollständigen Datenbank oder eines ganzen Verzeichnisses kann den Arbeitsspeicher erschöpfen, die erste
nützliche Antwort verzögern und das Kontext- oder Anfragelimit eines Clients überschreiten. Rufen Sie die Daten ab und
verarbeiten Sie jeweils eine begrenzte Seite.

MCP unterstützt die Cursor-Paginierung bei `tools/list`, `resources/list`,
`prompts/list`und `resources/templates/list`. Eine Seite enthält Einträge und,
wenn eine weitere Seite vorhanden ist, `nextCursor`. Der Client sendet genau diesen Wert als
`cursor` in der nächsten Anfrage. Ein fehlender oder nullwertiger `nextCursor` beendet den Durchlauf.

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

Verwenden Sie in diesem Verzeichnis Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Der Client startet einen eigenen Unterprozess und gibt alle zwölf Elementnamen als JSON aus.
Die Testsuite umfasst diesen Katalog, eine Fixture mit leerem Cursor, das Caching-Lab
und das praktische Python-Beispiel.
Achten Sie auf `"items": ["Item 001", ... "Item 012"]` und
`"supported_versions"` mit `2026-07-28`. Das genaue JSON wird in
einer Zeile ausgegeben. Drücken Sie Strg+C, um vorzeitig abzubrechen.

Wenn PowerShell die Aktivierung blockiert, verwenden Sie stattdessen direkt den Interpreter:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
dann `.\.venv\Scripts\python.exe client.py` und
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` nach der
Installation. Wenn ein Import fehlschlägt, prüfen Sie, ob der Installationsbefehl
in der aktiven Umgebung erfolgreich ausgeführt wurde.

**Fehlerbehebung unter Windows:** Die Erkennung kann selbst dann zu einer Zeitüberschreitung führen, wenn
`PYTHONUNBUFFERED=1`verwendet wird. Wenn beim Client oder bei den Tests beim Warten auf
`server/discover`eine Zeitüberschreitung auftritt, überprüfen Sie Ihre Python- und `mcp` Versionen und notieren Sie den Fehler.
Gehen Sie nicht davon aus, dass der Katalog vollständig durchlaufen wurde.

Der Katalog ist öffentlich, unveränderlich und bewusst klein gehalten: zwölf Ressourcen,
die in Seiten zu je vier Einträgen bereitgestellt werden. Er demonstriert weder die Leistung einer Datenbank noch
Autorisierung. Beide Endpunkte sind lokale stdio-Prozesse, keine Remotedienste.

## Die Implementierung verstehen

### Server-Callbacks

[server.py](../../../../04-PracticalImplementation/pagination/server.py) verwendet den Callback des SDK auf niedriger Ebene, `on_list_resources` weil die Paginierung ausdrücklich gesteuert werden muss. Ein Callback ist eine Funktion, die das
SDK aufruft, wenn eine Anfrage eingeht. Dieser Callback erhält Paginierungsparameter
und gibt ein
zurück. Das SDK ergänzt die `ListResourcesResult`Angaben des Servers und Cache-Hinweise: „private“ bedeutet, dass das Ergebnis nicht für einen gemeinsamen Cache bestimmt ist,
und eine Gültigkeitsdauer von null bedeutet, dass es nicht als frisches Ergebnis wiederverwendet werden sollte.
und Null-Gültigkeitsdauer bedeutet, dass es nicht als frisches Ergebnis wiederverwendet werden sollte.

Der Server erkennt nur die exakten Lesezeichen, die er für die Katalogversion
ausgeben kann `v1`. Er wandelt beliebige Eingaben niemals in ungeprüfte Listenoffsets um.
Ein leerer, fehlerhafter, außerhalb des gültigen Bereichs liegender oder veralteter Cursor führt zu `-32602`
(`Invalid Params`), statt stillschweigend die erste Seite erneut aufzurufen. Dieser
Server gibt niemals `""`aus; ein leerer Cursor ist hier also einfach einer, den er nicht
ausgegeben hat. Ein anderer Server kann `""` als echten Cursor ausgeben; siehe
[Einen leeren Cursor von einem fehlenden unterscheiden](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` löst nur URIs auf, die im selben Katalog vorhanden sind; ein unbekanntes
Element führt ebenfalls zu `-32602`.

Die Zeichenfolgendarstellung dieser Lesezeichen ist keine Client-API. Clients
dürfen sie nicht analysieren, inkrementieren oder eigene Lesezeichen erzeugen.

### Clientseitiger Durchlauf

[client.py](../../../../04-PracticalImplementation/pagination/client.py) wählt das aktuelle Protokoll aus und sendet
`server/discover` , um abzufragen, was der Server unterstützt. Das SDK hält außerdem ein
vorab ausgefülltes Erkennungsergebnis bereit, wenn eine Version ausgewählt wird. Dieses lokale Ergebnis
allein beweist nicht, dass der Server eine Anfrage erhalten hat; deshalb prüft der Client die
tatsächliche Antwort und verwendet sie.

Der Durchlauf läuft dann folgendermaßen ab:

1. Fordert die erste Seite ohne Cursor an.
2. Verarbeitet die zurückgegebenen Einträge und liest ihre Ressourcen aus.
3. Gibt `next_cursor` unverändert weiter.
4. Beendet den Durchlauf nur, wenn kein nächster Cursor vorhanden ist. Die Prüfung erfolgt auf `cursor is None`, sodass ein
   Cursor mit leerer Zeichenfolge den Durchlauf fortsetzt.
5. Weist einen wiederholten Cursor zurück, statt in einer Endlosschleife zu laufen.

Der `iter_pages(client)` Helper in [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementiert die Schritte 1,
3, 4 und 5 und liefert jeweils eine Seite auf einmal.

Diese kleine Demonstration sammelt zwölf Elementnamen, damit die Ausgabe gut lesbar ist.
Verarbeiten oder liefern Sie bei großen Datensätzen jede Seite innerhalb der Schleife, statt
alle Einträge aufzubewahren. Begrenzen Sie außerdem die Gesamtzahl der Seiten, die verstrichene Zeit und die nachgelagerten
Ressourcenabrufe entsprechend dem Budget Ihrer Anwendung.

## Einen leeren Cursor von einem fehlenden unterscheiden

Eine Anfrage ohne `cursor` fordert die erste Seite an. Eine Anfrage mit
`cursor: ""` fordert die Seite an, die der Server mit der leeren Zeichenfolge bezeichnet hat.
Dies sind unterschiedliche Anfragen und sie müssen daher unterschiedlich behandelt werden.

Die [Paginierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
besagt:

- Clients **MÜSSEN** Cursor als undurchsichtige Token behandeln.
- Eine leere Zeichenfolge ist ein gültiger Cursor und darf daher **NICHT** als
  Ende der Ergebnisse behandelt werden.
- Clients **SOLLTEN** einen fehlenden `nextCursor` als Ende der Ergebnisse behandeln.
- Ungültige Cursor **SOLLTEN** einen Fehler mit dem Code `-32602`.
- Clients **DÜRFEN NICHT** von einer festen Seitengröße ausgehen.

Die [Caching-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
ergänzt, dass Server **MÜSSEN** für alle Antwortseiten derselben Listenanfrage dieselbe `cacheScope` anwenden
.

Übung: Vergleichen Sie in Python den Cursor mit `None`. `if not cursor` und
`if cursor:` behandeln beide `""` als „keine weiteren Seiten“, wodurch der Durchlauf vorzeitig endet
und der Rest der Liste stillschweigend verloren geht. Vergleichen Sie in TypeScript mit
`undefined` statt den Wahrheitswert zu prüfen.

Die [Paginierungstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verwenden einen kleinen
Fixture-Server, dessen erster `nextCursor` lautet `""`. Die Tests prüfen jeden Fall
einzeln:

| Test | Anfrage | Was damit nachgewiesen wird |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Kein Cursor | Der Server gibt die erste Seite zurück, und ihr `nextCursor` lautet `""`, was bedeutet, dass weitere Ergebnisse folgen. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Der Server gibt die zweite statt der ersten Seite zurück. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Der Durchlauf sendet keinen Cursor, dann `""`, dann `page-3`, gibt alle fünf Elemente zurück, und jede Seite hat denselben `ttlMs` und dieselbe `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Zwischengespeicherte erste Seite, dann `cursor: ""` | Der SDK-Client hat nur die cursorlose Seite zwischengespeichert. Die `""` Anfrage hat den Server dennoch erreicht. |

Ändern Sie zum eigenen Überprüfen der Tests `if cursor is None` in `iter_pages` zu
`if not cursor` und führen Sie die Tests aus. Der Durchlauftest schlägt fehl, weil nur die erste
Seite abgerufen wird. Machen Sie die Änderung anschließend rückgängig.

## Eine Cursorstrategie wählen

| Daten | Geeigneter Ansatz | Wichtige Einschränkung |
| --- | --- | --- |
| Unveränderlicher Katalog | Exakte versionierte Lesezeichen | Veraltete Versionen zurückweisen |
| Veränderliche Tabelle | Stabiler Schlüssel plus Tie-Breaker | Verhalten bei Einfügungen/und Löschungen festlegen |
| Berichtsmomentaufnahme zu einem bestimmten Zeitpunkt | Momentaufnahme-ID und letzter Schlüssel | Gespeicherte Momentaufnahmen verfallen lassen |
| Private Abfrage | Geschützter, an den Aufrufer gebundener Zustand | Bei jeder Seite erneut autorisieren |

Wenn Zeilen denselben Sortierwert haben, ist ein Tie-Breaker ein zusätzlicher eindeutiger Wert,
etwa eine Element-ID, der ihnen eine konsistente Reihenfolge gibt.

Undurchsichtig bedeutet nicht verschlüsselt oder unerratbar. Ein Cursor ist weder eine Authentifizierung
noch eine Berechtigung zum Lesen eines Elements. Base64 stellt Daten als Text dar und lässt sich leicht
dekodieren; es ist keine Verschlüsselung. Base64 allein bietet weder Integrität noch
Vertraulichkeit. Binden Sie bei sensiblen Daten jeden Cursorzustand an den verifizierten
Aufrufer, die Abfrage, die Sortierreihenfolge, die Datensatzversion und den Ablaufzeitpunkt. Weisen Sie manipulierten oder
abgelaufenen Zustand zurück und vermeiden Sie Geheimnisse in Cursoren.

Wenden Sie bei Datenbanken Sortierung, Filterung und Seitenlimits an der Datenquelle an.
Alle Zeilen zu laden und anschließend auszuschneiden löst den Speicherdruck nicht.
Gehen Sie nicht davon aus, dass die Iterationsreihenfolge eines Verzeichnisses bei Seitenanfragen stabil bleibt.

## Verhalten überprüfen

Die [Protokolltests](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) verwenden echte SDK-
Clients und Unterprozesse. Sie überprüfen:

- Alle drei Seiten sind begrenzt, sortiert, vollständig und überschneiden sich nicht.
- Die letzte Seite hat keinen Fortsetzungscursor.
- Eine wiederholte Anfrage für die erste Seite ist deterministisch.
- Ungültige und veraltete Cursor schlagen fehl, statt eine wie eine Erfolgsmeldung aussehende Seite zurückzugeben.
- Aufgelistete Ressourcen können gelesen werden; unbekannte Ressourcen führen zu einem Fehler.
- Die aktuellen Ergebnistypen und Cache-Felder sind vorhanden.

Die [Paginierungstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) prüfen
fehlende und leere Cursorzeichenfolgen getrennt, wie unter
[Einen leeren Cursor von einem fehlenden unterscheiden](#tell-an-empty-cursor-from-an-omitted-one).
Führen Sie in diesem Verzeichnis beide Dateien aus:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Mit der [Einrichtung der Inspector CLI](../README.md#inspector-cli-setup)führen Sie Folgendes aus:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Der Listenbefehl von Inspector kann Cursor automatisch verfolgen und alle
zwölf Einträge anzeigen. Verwenden Sie die SDK-Tests, um die einzelnen Seiten mit je vier Einträgen zu untersuchen.

## Weiterlernen

**Prüfen Sie::** Warum muss ein Client `nextCursor` unverändert weitergeben? Der Server
bestimmt die Bedeutung des Lesezeichens; wenn Sie es erstellen oder ändern, kann dadurch die
falsche Seite ausgewählt werden oder ein Fehler wegen eines ungültigen Cursors entstehen.

Sie haben drei begrenzte Seiten durchlaufen und gelernt, dass ein Cursor keine
Autorisierungsberechtigung ist. Kehren Sie zur [praktischen Implementierung](../README.md)zurück oder
fahren Sie mit [bewährten Vorgehensweisen](../../08-BestPractices/README.md) und
[Fallstudien](../../09-CaseStudy/README.md)fort. Weitere Informationen zur Kontextverwaltung finden Sie
in der optionalen Lektion [zum Context Engineering](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->