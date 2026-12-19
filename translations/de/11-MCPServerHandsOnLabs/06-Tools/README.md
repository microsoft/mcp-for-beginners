# Tool-Entwicklung

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und optional den Inspector **2.18.0**.
Alle Tools befinden sich im [kanonischen Server](../../../../11-MCPServerHandsOnLabs/solution/server.py); erstellen Sie nicht
aus unvollständigen Snippets eine zweite Anwendung.
Planen Sie ohne Einrichtungszeit 45–90 Minuten ein. Vervollständigen Sie die
[Serverimplementierung](../05-MCP-Server/README.md) und installieren Sie die
[Testabhängigkeiten](../solution/README.md#run-without-external-services).

## Lernziele

- Entwickeln Sie Tools mit validierten Parametern.
- Implementieren Sie SQL-Injection-resistenten Datenbankzugriff.
- Stellen Sie eine nützliche Schema-Introspektion bereit.
- Erstellen Sie benutzerdefinierte Umsatzanalysen.
- Machen Sie Fehler sichtbar und liefern Sie keine erfundenen Daten als Ersatz.
- Begrenzen Sie den Arbeitsaufwand der Tools und messen Sie die Leistung.

## Wählen Sie einen eng gefassten Vertrag

| Tool | Erforderliche Geschäftsargumente | Ergebnis |
| --- | --- | --- |
| `health` | `store_id` | Datenbankbereitschaft |
| `schema` | `store_id` | Sichtbare Retail-Tabelle/Spaltenmetadaten |
| `sales_summary` | `start`, `end`; `store_id` über MRTR bereitgestellt oder ausgewählt | Umsatzaggregate der 50 umsatzstärksten Produkte |
| `search_products` | `store_id`, `query`; optional begrenzte `limit`, `mode` | Semantische oder hybride Produktübereinstimmungen |
| `recommend_products` | `store_id`, positiv `product_id`; optional begrenzt `limit` | Ähnliche autorisierte Produkte, ausgenommen das Ausgangsprodukt |

Datumsangaben beschreiben ein halboffenes Intervall `[start, end)` von höchstens 366 Tagen. Der Such
text umfasst 1–1000 Zeichen; Ergebnislimits liegen bei 1–50. Speicherkennungen haben ein
begrenztes Format, aber **die Zulassungsliste des Principals**, und nicht dieses Format gewährt Zugriff.

Schreibgeschützte Tool-Annotationen helfen Hosts bei Entscheidungen. Sie erzwingen jedoch keine
Berechtigungen. Das tun Autorisierung, schreibgeschützte Transaktionen, SELECT-only-Berechtigungen, RLS
und Parametrisierung.

## Ersetzen Sie beliebiges SQL durch benannte Abfragen

Die Anwendung unterstützt die Schemaerkennung und Umsatzanalyse über explizite
Operationen. Das Modell kann weder SQL übermitteln noch eine Verbindungsrolle auswählen,
den RLS-Kontext direkt festlegen oder beliebige Kennungen angeben.

Überprüfen Sie `SALES_SQL` und `SEARCH_SQL` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Store-IDs, Datumsangaben, Vektoren, Text und Limits werden als gebundene Werte übergeben. Eine Schlüsselwort-Sperrliste
oder eine Prüfung auf Zeichenfolgen mit „nur SELECT“ ist weder ein SQL-Parser noch eine Sicherheitsgrenze.

Um einen neuen Bericht hinzuzufügen, legen Sie seine Geschäftsparameter fest, schreiben Sie eine feste Abfrage,
begrenzen Sie die Mandanten-Joins und testen Sie die Autorisierung sowie die SQL-Bindung, bevor Sie
das Tool registrieren. Wenn Kennungen variieren müssen, ordnen Sie eine kleine, explizite Enum festen SQL-
Fragmenten zu; Platzhalter binden Werte, keine SQL-Syntax.

## Folgen Sie dem MRTR-Ablauf

Rufen Sie `sales_summary` mit Datumsangaben, aber ohne Store auf:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Dies ist ein Tool-Call-Parameterobjekt und kein vollständiger roher JSON-RPC-Umschlag.
Das SDK fügt die aktuellen Anforderungsmetadaten hinzu.

Der Server gibt `input_required` mit einem `inputRequests.store` Eintrag zurück, dessen
Methode `elicitation/create` und dessen `params.requestedSchema` ein Objektschema ist.
Ein kompatibler Client erfasst die Auswahl und wiederholt anschließend dasselbe Tool
und die Argumente mit `inputResponses`undurchsichtige Werte unverändert zurück, falls `requestState` das SDK einen solchen zurückgegeben hat.
Lassen Sie sie

Der Handler verwendet `ctx.input_responses` und `types.ElicitResult` in Python,
nicht Annahmen über Attribute in Wire-Camel-Case-Schreibweise. Er prüft/Ablehnen/Abbrechen,
validiert den ausgewählten Wert und autorisiert erneut, bevor er Abfragen ausführt. Während der Frage-Runde
oder bei Abbruch findet keine Datenbankarbeit statt.

Der aktuelle Ablauf benötigt kein Fortsetzungs-Handle auf Anwendungsebene: Datumsangaben bleiben
explizit, und die Store-Antwort ist keine Berechtigung. Verlassen Sie sich bei der Autorisierung nicht auf wiederholte oder
unaufgeforderte Eingabeantworten. Wenn eine spätere Übung
genehmigungssensible Arbeit hinzufügt, binden Sie den Genehmigungs/zustand an den authentifizierten Aufrufer und die
genaue Aktion; dieses Beispiel zur Store-Auswahl stellt keine Genehmigung für Nebenwirkungen dar.

## Geben Sie Fakten und hilfreiche Fehlermeldungen zurück

Der Bericht verwendet ein `CallToolResult` mit menschenlesbarem Inhalt und
`structured_content`. Andere Tools geben Wörterbücher zurück, die das SDK in aktuelle Ergebnisse einbettet. Eine verweigerte Store-Auswahl, ein ungültiger Bereich, ein fehlendes Embedding oder ein Abhängigkeitsfehler
ist ein Fehler und niemals ein erfolgreiches leeres Ersatzresultat.
Die Suche gibt bei einem Ausfall des Embedding-Dienstes nicht stillschweigend Keyword-Ergebnisse zurück.

Machen Sie den Fehler sichtbar, damit der Host ihn erklären, es unter einer ausdrücklich
begrenzten Richtlinie erneut versuchen oder ein anderes Tool auswählen kann. Geben Sie weder Antworten des Anbieters noch
Details zur Datenbankverbindung an das Modell weiter.
weiter.

## Übung

Führen Sie in `solution`die MRTR- und Validierungstests aus:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Vergleichen Sie Aufrufe mit fehlender Store-Auswahl, abgebrochener Store-Auswahl und nicht autorisierter Store-Auswahl im
[Testquelltext](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Stellen Sie sicher,
dass eine Auswahl von Redmond durch einen ausschließlich für Seattle autorisierten Principal weder das
Repository noch den Provider berührt.

Entwerfen Sie einen begrenzten Bestandsbericht, der die vorhandene Produkt-Lagerbestandsspalte verwendet.
Legen Sie vor dem Hinzufügen den Autorisierungs- und Ausgabevertrag fest. Messen Sie die
Abfrage mit echten Daten, statt kurze Laufzeiten in Offline-Tests als Ergebnisse eines Last
tests zu betrachten.

Prüfen Sie Ihr Verständnis: Eine Store-Auswahl über MRTR liefert Eingaben,
keine Berechtigung. Der Server muss den ausgewählten Store autorisieren, bevor er auf das Repository oder den Provider zugreift.
zugreift.

## Was Sie gelernt haben

Gute Tools stellen Geschäftsoperationen statt uneingeschränkter Befugnisse bereit.
[Zurück: Serverimplementierung](../05-MCP-Server/README.md) |
[Weiter: Semantische Suche](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->