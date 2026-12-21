# Datenbankentwurf und Schema

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und optional Inspector **2.18.0**.
SQL in dieser Lektion dient der Datenbankeinrichtung, nicht als eigenständiger MCP-Server.
Planen Sie 45–90 Minuten ein, Installations- und Bereitstellungszeit nicht eingerechnet. Schließen Sie
[die Einrichtung](../03-Setup/README.md)ab; für die Live-Übung ist außerdem eine
wegwerfbare PostgreSQL-Installation mit pgvector `psql`und eine Bereitstellungsrolle erforderlich.

## Lernziele

- Ein mandantenfähiges Einzelhandelsschema entwerfen.
- PostgreSQL mit pgvector verwenden.
- RLS zur Datenisolierung konfigurieren.
- Synthetische Testdaten generieren.
- Einzelhandelsabfragen anhand gemessener Pläne optimieren.
- Sicherungs- und Wiederherstellungsverfahren/implementieren und überprüfen.

## Ein stimmiges Einzelhandelsmodell erstellen

Lesen Sie [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) vor der Anwendung von oben bis unten durch.
Es erstellt sechs Tabellen mit Mandantenschlüsseln:

| Tabelle | Zweck | Wichtige Beziehung |
| --- | --- | --- |
| `stores` | Mandantenverzeichnis | `store_id` Primärschlüssel |
| `products` | Katalog, Preise und Lagerbestand | `(store_id, product_id)` |
| `customers` | Synthetische Kundendatensätze | `(store_id, customer_id)` |
| `sales` | Datierte Kundenkäufe | Zusammengesetzter Fremdschlüssel zum Kunden |
| `sale_items` | Produktmenge und Preis zum Verkaufszeitpunkt | Zusammengesetzte Fremdschlüssel zu Verkauf und Produkt |
| `product_embeddings` | Suchvektoren | Zusammengesetzter Fremdschlüssel zum Produkt |

Der Preis zum Verkaufszeitpunkt gehört zur Position, damit spätere Änderungen des Katalogpreises nicht
historische Umsätze neu schreiben. Numerische Einschränkungen verhindern negative Preise und
Lagerbestände sowie nicht positive Verkaufsmengen. Zusammengesetzte Schlüssel verhindern mandantenübergreifende
Referenzen, selbst wenn Filialen dieselben numerischen Produkt-/und Kunden-IDs verwenden.

Für alle sechs Tabellen ist RLS aktiviert und erzwungen. Die SELECT-Richtlinie vergleicht `store_id`
mit einer transaktionslokalen Einstellung und gibt keine Zeilen zurück, wenn diese Einstellung
fehlt oder/leer ist. Die `mcp_reader` Rolle erhält ausschließlich SELECT-Rechte.

## Eine wegwerfbare Labordatenbank bereitstellen

Verwenden Sie eine isolierte PostgreSQL-Installation, in der pgvector verfügbar ist, und einen
passwortgeschützten Loopback-Listener oder einen zugelassenen privaten Dienst. Aktivieren Sie weder
die Trust-Authentifizierung noch legen Sie einen gemeinsam genutzten Host offen oder verwenden eine Produktionsdatenbank erneut.

Erstellen Sie als Betreiber eine **neue, leere, dedizierte Datenbank** mit Ihren genehmigten
Datenbankwerkzeugen. Wenn beispielsweise die PostgreSQL- `createdb` und `psql` Werkzeuge
installiert sind, wählen Sie zunächst über eine geschützte libpq-Konfiguration den vorgesehenen Host und Bereitstellungsbenutzer aus. Die Bereitstellungsidentität benötigt die Berechtigung,
die Datenbank, Rollen und Erweiterungen zu erstellen. Prüfen Sie in einem gemeinsam genutzten Cluster zunächst, ob
die Rollennamen
und `mcp_reader` nicht bereits verwendet werden: Rollen gelten `mcp_ingest` clusterweit
.

Die folgenden Befehle werden ausgeführt von `solution`. Verwenden Sie eine Passwortabfrage oder eine geschützte
Anmeldedatendatei, statt ein Passwort in einen Befehl einzubetten:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` gibt bei Erfolg normalerweise nichts aus; jeder `psql` Befehl endet mit
`COMMIT`. Brechen Sie ab, wenn ein Befehl fehlschlägt. Die Dateien erstellen Objekte; sie löschen keine
vorhandenen Datenbanken und überschreiben nicht unbemerkt ein früheres Labor. Für das Seed-Skript ist ein
Bereitstellungs-Superuser erforderlich, da RLS auch für gewöhnliche Eigentümer erzwungen wird.

Stellen Sie in diesem dedizierten Cluster eine Anmeldung bereit, die kein Eigentümer ist und
`mcp_reader`erbt. Verwenden Sie eine interaktive Passworteingabe, statt ein SQL-Passwort einzuchecken:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Führen Sie in psql `\password zava_app`aus und erteilen Sie dann bei Bedarf gemäß den Zugriffsrichtlinien Ihrer Datenbank CONNECT für die dedizierte Labor-
datenbank. Halten Sie die Bereitstellungs- und Erfassungsrollen getrennt von
. Überprüfen Sie, dass die Laufzeitanmeldung keine Objekte in `zava_app`oder
erstellen kann; widerrufen Sie Berechtigungen zum Erstellen im Schema public, `public` falls die Standardeinstellungen Ihres Clusters diese weiterhin gewähren. `retail`Für die Einbettungsphase erstellen Sie eine
andere

Anmeldung, die **erbt, und legen Sie ihr Passwort interaktiv fest:** Diese Gruppe erhält durch das Schema Lesezugriff sowie INSERT `mcp_ingest`
und UPDATE ausschließlich für Einbettungen,

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

mit schreibenden Richtlinien, die auf die jeweilige Filiale beschränkt sind. Sie erhält keine Schreibrechte für Verkäufe/oder
Kunden, und die Laufzeitanmeldung erhält keine Mitgliedschaft. Verwenden Sie diese Anmeldung nur für/Die Seed-Datei enthält zwei Filialen, drei Produkte, synthetische Kunden und
Verkäufe mit bekannten Summen. Sie enthält `INGEST_DATABASE_URL`.

keine erfundenen Einbettungen
Führen Sie sie als **dedizierter Bereitstellungs-Superuser aus; erzwungenes RLS ist bewusst kein Grund,**. der Laufzeitrolle Schreibberechtigungen zu erteilen.
Echte Isolation überprüfen
Konfigurieren Sie

## mit der eingeschränkten Laufzeitanmeldung und führen Sie den

Live-RLS-Test `TEST_DATABASE_URL` aus. Er prüft fehlenden Kontext, beide Filialen auf einem Verbindungspool mit nur einer Verbindung, gleichzeitige
[Anfragen, die Bereinigung nach Rollback und verweigerte Schreibzugriffe.](../solution/README.md#verify-real-postgresql-isolation).
Offline-Transaktions-Mocks belegen RLS nicht. Ein PostgreSQL-Parser belegt weder, dass die
pgvector-Erweiterung vorhanden ist, noch dass Rollenberechtigungen und Richtlinien funktionieren. Führen Sie den

Live-Test mit Ihrer eigenen Datenbank aus, um diese Eigenschaften zu überprüfen.
Vektorspeicherung und Indizes verstehen
Das Beispiel verwendet

## , Kosinusdistanz und einen HNSW-Index. Dies ist eine

explizite Schemaentscheidung und keine Behauptung über die Ausgabe jedes Modells. Einbettungen bei der Erfassung und `vector(1536)`bei Abfragen müssen dieselbe Bereitstellungs-
Modellkonfiguration und Dimension verwenden.
Prüfen Sie/die semantische Suche
bevor Sie Vektoren generieren. [Die Kosinusdistanz vergleicht Vektorrichtungen. Hierarchical Navigable Small World](../07-Semantic-Search/README.md) (HNSW)
ist ein Index, mit dem sich nahegelegene Vektoren effizient finden lassen.
(Die begrenzte Verkaufsabfrage verfügt über einen) Index. Produktbeschreibungen

haben einen Generalized Inverted Index `(store_id, sold_on)` (GIN)
für die Volltextsuche. Die einfache (kombinierte Abfrage zur hybriden Rangfolge verwendet möglicherweise weder den Text- noch den) Vektorindex optimal; lassen Sie die exakte Rangfolge für kleine Labore unverändert,
und werten Sie anschließend die Kandidatenabfrage,
die Zusammenführung und mandantenselektive Ausführungspläne anhand realer Daten aus./Verwenden Sie
für repräsentative schreibgeschützte Abfragen in einer Test-/datenbank. Vergleichen Sie Ausführungspläne und Ergebnisse vor und

nach der Indizierung. Erzwingen Sie nicht `EXPLAIN (ANALYZE, BUFFERS)` , setzen Sie keine privilegierten Servereinstellungen auf gewöhnlichen Pool-
Verbindungen und geben Sie keine Durchsatzwerte ohne Messungen an./Übung zu Sicherung und Wiederherstellung
`enable_seqscan=off`Sichern Sie mit genehmigten
Werkzeugen

## ausschließlich Ihre dedizierte Labordatenbank im Custom-Format. Stellen Sie sie mit

wieder her `pg_dump`in einer anderen leeren, wegwerfbaren Datenbank
und brechen Sie bei Fehlern ab. Rollen sind Objekte auf Clusterebene; richten Sie die Mitgliedschaft der eingeschränkten **Rolle bewusst neu ein und überprüfen Sie die Berechtigungen nach der Wiederherstellung.** Überprüfen Sie Zeilenanzahlen, bekannte Umsatzsummen, Vektordimensionen, die RLS-Verweigerung ohne `pg_restore`
Kontext und die Ergebnisse für autorisierte Filialen anhand der wiederhergestellten Datenbank. Eine Datei, die
auf dem Datenträger vorhanden ist, bedeutet nicht, dass ein Wiederherstellungstest erfolgreich war. Schützen Sie Sicherungsdateien als

sensible Daten und halten Sie die Aufbewahrungsrichtlinien Ihrer Organisation ein.
Überprüfen Sie Ihr Verständnis: Die Laufzeitanmeldung darf weder Eigentümer der Tabellen sein noch
RLS umgehen. Das Seed-Skript enthält Umsätze von 50 USD in Seattle
für zwei Regenjacken;

der Live-Test überprüft dies anhand der echten Datenbank.
Was Sie gelernt haben `"160.00"` Schemaintegrität, minimale Berechtigungen, RLS und Transaktionsumfang verstärken sich gegenseitig.
Vorherige Lektion: Einrichtung

## Nächste Lektion: Serverimplementierung

Schema-Integrität, minimale Berechtigungen, RLS und Transaktionsumfang verstärken sich gegenseitig.
Vorherige Lektion: Einrichtung [Vorherige Lektion: Einrichtung](../03-Setup/README.md) |
[Nächste Lektion: Serverimplementierung](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->