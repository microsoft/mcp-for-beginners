# Datenbankdesign und Schema

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwende CPython **3.13.17**, **mcp 2.3.0**, und optional Inspector **2.17.0**.
SQL dient in dieser Lektion der Datenbankeinrichtung und ist kein eigenständiger MCP-Server.
Plane 45–90 Minuten ein, ohne Installation und Bereitstellung. Schließe die
[Einrichtung](../03-Setup/README.md)ab; für die praktische Übung werden zusätzlich eine
separate PostgreSQL-Installation, pgvector, `psql`und eine Bereitstellungsrolle benötigt.

## Lernziele

- Ein mandantenfähiges Einzelhandelsschema entwerfen.
- PostgreSQL mit pgvector verwenden.
- RLS zur Datenisolierung konfigurieren.
- Synthetische Testdaten erzeugen.
- Einzelhandelsabfragen anhand gemessener Ausführungspläne optimieren.
- Sicherungs-/Wiederherstellungsverfahren implementieren und überprüfen.

## Ein konsistentes Einzelhandelsmodell erstellen

Lies [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) vor der Anwendung von oben bis unten durch.
Die Datei erstellt sechs Tabellen mit Mandantenschlüsseln:

| Tabelle | Zweck | Wichtige Beziehung |
| --- | --- | --- |
| `stores` | Mandantenverzeichnis | `store_id` Primärschlüssel |
| `products` | Katalog, Preis und Bestand | `(store_id, product_id)` |
| `customers` | Synthetische Kundendatensätze | `(store_id, customer_id)` |
| `sales` | Datierte Kundenkäufe | Zusammengesetzter Kundenfremdschlüssel |
| `sale_items` | Produktmenge und Preis zum Verkaufszeitpunkt | Zusammengesetzte Verkaufs- und Produktfremdschlüssel |
| `product_embeddings` | Suchvektoren | Zusammengesetzter Produktfremdschlüssel |

Der Verkaufspreis gehört zur Verkaufsposition, damit spätere Änderungen des Katalogpreises nicht
die historischen Umsätze verändern. Numerische Einschränkungen verhindern negative Preise und
Bestände sowie Verkaufsmengen kleiner oder gleich null. Zusammengesetzte Schlüssel verhindern filialübergreifende
Referenzen, selbst wenn Filialen dieselben numerischen Produkt-/Kunden-IDs verwenden.

Alle sechs Tabellen aktivieren und erzwingen RLS. Die SELECT-Richtlinie vergleicht `store_id`
mit einer transaktionslokalen Einstellung und gibt keine Zeilen zurück, wenn diese Einstellung
fehlt/leer ist. Die Rolle `mcp_reader` erhält nur SELECT-Rechte.

## Eine separate Labordatenbank bereitstellen

Verwende eine isolierte PostgreSQL-Installation mit verfügbarem pgvector und einem
passwortgeschützten Loopback-Listener oder einem genehmigten privaten Dienst. Aktiviere weder
Trust-Authentifizierung noch lege einen gemeinsam genutzten Host offen oder verwende eine Produktionsdatenbank erneut.

Erstelle als Betreiber eine **neue, leere, dedizierte Datenbank** mit deinen genehmigten
Datenbankwerkzeugen. Wenn beispielsweise die PostgreSQL-Werkzeuge `createdb` und `psql` installiert sind,
wähle zunächst den gewünschten Host und Bereitstellungsbenutzer über eine
geschützte libpq-Konfiguration aus. Die Bereitstellungsidentität benötigt die Berechtigung,
die Datenbank, Rollen und Erweiterung zu erstellen. Prüfe bei einem gemeinsam genutzten Cluster zuerst, ob
die Rollennamen `mcp_reader` und `mcp_ingest` bereits verwendet werden: Rollen gelten
clusterweit.

Die folgenden Befehle werden aus `solution`ausgeführt. Verwende eine Passwortabfrage oder eine geschützte
Datei mit Zugangsdaten, statt ein Passwort in einen Befehl einzubetten:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` gibt bei Erfolg normalerweise nichts aus; jeder `psql` -Befehl endet mit
`COMMIT`. Brich ab, wenn ein Befehl fehlschlägt. Die Dateien erstellen Objekte; sie löschen keine
vorhandenen Datenbanken und überschreiben nicht stillschweigend ein früheres Labor. Das Befüllen erfordert einen
Bereitstellungs-Superuser, da erzwungenes RLS für gewöhnliche Eigentümer gilt.

Richte in diesem dedizierten Cluster ein Login ohne Eigentümerstatus ein, das Folgendes erbt:
`mcp_reader`. Verwende eine interaktive Passwortabfrage und kein in SQL eingechecktes Passwort:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Führe in psql `\password zava_app`aus und gewähre anschließend CONNECT für die dedizierte Labor-
datenbank, soweit es deine Richtlinie für den Datenbankzugriff erfordert. Halte die Bereitstellungsrolle
und die Ingestionsrolle getrennt von `zava_app`. Prüfe, dass das Laufzeit-Login keine
Objekte in `public` oder `retail`erstellen kann; entziehe die öffentlichen Schemaerstellungsrechte,
falls die Standardeinstellungen deines Clusters sie noch gewähren.

Erstelle für die Embedding-Phase ein **anderes** Login, das Folgendes erbt: `mcp_ingest`
und setze sein Passwort interaktiv:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Das Schema gewährt dieser Gruppe Lesezugriff sowie INSERT/UPDATE ausschließlich für Embeddings,
mit filialgebundenen Schreibrichtlinien. Es gewährt weder Schreibzugriff auf Verkäufe/Kunden noch
dem Laufzeit-Login eine Mitgliedschaft. Verwende dieses Login nur für `INGEST_DATABASE_URL`.

Die Seed-Datei enthält zwei Filialen, drei Produkte, synthetische Kunden und
Verkäufe mit bekannten Gesamtsummen. Sie enthält **keine erfundenen Embeddings**. Führe sie als
dedizierter Bereitstellungs-Superuser aus; erzwungenes RLS ist ausdrücklich kein Grund,
der Laufzeitrolle Schreibberechtigungen zu gewähren.

## Tatsächliche Isolation überprüfen

Konfiguriere `TEST_DATABASE_URL` mit dem eingeschränkten Laufzeit-Login und führe den
[Live-RLS-Test aus](../solution/README.md#verify-real-postgresql-isolation).
Er prüft fehlenden Kontext, beide Filialen in einem Pool mit einer Verbindung, gleichzeitige
Anfragen, die Bereinigung nach Rollback und verweigerte Schreibvorgänge.

Offline-Transaktionsmocks beweisen RLS nicht. Ein PostgreSQL-Parser beweist weder,
dass die pgvector-Erweiterung vorhanden ist, noch dass Rollenzuweisungen und Richtlinien funktionieren. Führe den
Live-Test gegen deine eigene Datenbank aus, um diese Eigenschaften zu prüfen.

## Vektorspeicherung und Indizes verstehen

Das Beispiel verwendet `vector(1536)`, Kosinusdistanz und einen HNSW-Index. Dies ist eine
ausdrückliche Schemaentscheidung und keine Aussage über die Ausgabe jedes Modells. Ingestions- und
Abfrage-Embeddings müssen dieselbe Deployment-/Modellkonfiguration und Dimension verwenden.
Lies [semantische Suche](../07-Semantic-Search/README.md) durch, bevor du Vektoren erzeugst.
Die Kosinusdistanz vergleicht Vektorrichtungen. Hierarchical Navigable Small World
(HNSW) ist ein Index zum effizienten Finden benachbarter Vektoren.

Die eingegrenzte Verkaufsabfrage hat einen `(store_id, sold_on)` -Index. Produktbeschreibungen
haben einen Generalized Inverted Index (GIN) für die Volltextsuche. Die einfache
kombinierte Abfrage für hybrides Ranking nutzt möglicherweise weder den Text-
Vektorindex optimal; verwende für kleine Labore weiterhin exaktes Ranking,/Vektorindex optimal; verwende für kleine Labore weiterhin exaktes Ranking,
und bewerte anschließend Kandidatenabruf-/Fusionsverfahren sowie mandantenselektive Pläne anhand echter Daten.

Verwende `EXPLAIN (ANALYZE, BUFFERS)` für repräsentative schreibgeschützte Abfragen in einer Test-
datenbank. Vergleiche Pläne und Ergebnisse vor/nach der Indizierung. Erzwinge nicht
`enable_seqscan=off`, setze keine privilegierten Servereinstellungen auf gewöhnlichen Pool-
verbindungen und nenne keine Durchsatzzahlen ohne Messungen.

## Sicherungs- und Wiederherstellungsübung

Sichere mit genehmigten `pg_dump`nur deine dedizierte Labordatenbank im benutzerdefinierten
Format. Stelle sie in einer **anderen leeren, separaten Datenbank** mit `pg_restore`
wieder her und brich bei Fehlern ab. Rollen sind Objekte auf Clusterebene; stelle die eingeschränkte
Rollenmitgliedschaft bewusst wieder her und überprüfe die Berechtigungen nach der Wiederherstellung.

Prüfe Zeilenanzahlen, bekannte Umsatzsummen, Vektordimensionen, RLS-Verweigerung ohne
Kontext und Ergebnisse für autorisierte Filialen anhand der wiederhergestellten Datenbank. Eine Datei,
die auf dem Datenträger existiert, ist kein erfolgreicher Wiederherstellungstest. Schütze Sicherungsdateien als
sensible Daten und wende die Aufbewahrungsrichtlinie deiner Organisation an.

Verständnisprüfung: Das Laufzeit-Login darf weder Eigentümer der Tabellen sein noch
RLS umgehen. Die Seed-Daten enthalten für Seattle einen Umsatz von `"160.00"` für zwei Regenjacken;
der Live-Test überprüft dies anhand der echten Datenbank.

## Das hast du gelernt

Schemaintegrität, minimale Rechte, RLS und der Transaktionsumfang verstärken sich
gegenseitig. [Zurück: Einrichtung](../03-Setup/README.md) |
[Weiter: Serverimplementierung](../05-MCP-Server/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->