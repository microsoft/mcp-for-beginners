# Lösung für Einzelhandelsdatenbank und -abruf

Diese Lektion richtet sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie **CPython 3.13.17**, **mcp 2.3.0**, und optional **Inspector 2.18.0**.
Dies ist die gemeinsame ausführbare App für
[alle 13 Labs aus Modul 11](../README.md). Beginnen Sie mit der
[Einführung](../00-Introduction/README.md), und verwenden Sie dann diesen Leitfaden zur Einrichtung.
Die Labs dauern jeweils 45–90 Minuten, ohne Einrichtung, Downloads und Bereitstellung.

## Was Sie erstellen werden

Die App stellt schreibgeschützte Tools für Status, Schema, Verkaufsübersichten, semantische/Hybridsuche und
Empfehlungen bereit. Der Server verwendet den offiziellen `MCPServer` Router.
Clients führen die Erkennung ausdrücklich mit `mode="2026-07-28"`durch. Eine fehlende Store-Auswahl
verwendet eine Anfrage mit mehreren Roundtrips (MRTR): Der Server fordert Eingaben an, und der Client
versucht es mit der Antwort erneut. Tests prüfen abgeschlossene Ergebnisse und Ergebnisse, für die Eingaben erforderlich sind,
über die tatsächliche stdio-Verbindung.

In der Produktion wird PostgreSQL/mit pgvector und Azure OpenAI in Microsoft Foundry verwendet.
Tests ersetzen diese externen Grenzen ausschließlich durch Konstruktor-Injektion.
Es gibt keinen Mock-Schalter für die Produktion, keinen gefälschten Vektor-Fallback, kein beliebiges SQL-Tool
und keinen nicht authentifizierten HTTP-Listener.

## Ohne externe Dienste ausführen

Führen Sie in PowerShell im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Vergewissern Sie sich, dass Python `3.13.17`meldet. Ersetzen Sie unter macOS/und Linux den Befehl durch
`.venv/bin/python` und die entsprechende Shell-Syntax.

Die Testanforderungen umfassen die Laufzeitanforderungen. Alle direkten Laufzeitversionen
sind in [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)festgeschrieben. Die Testanforderungen
installieren außerdem einen PostgreSQL-Parser zur Überprüfung der SQL-Syntax. Eine Cloud-Anmeldung, Datenbank, ein Docker-Daemon, ein kostenpflichtiger Dienst
oder Desktop-Host sind nicht erforderlich.

Ein fehlendes `TEST_DATABASE_URL` führt zu genau einer expliziten Überspringung des Live-Datenbanktests. Bei einem
erfolgreichen Offline-Lauf gibt es keine fehlgeschlagenen Tests; durch die Überspringung wird RLS nicht überprüft.
Die Offline-Fakes sind ausschließlich Testcode in `tests/fakes.py` und
`tests/stdio_server.py`; starten Sie diese nicht als Produktionsserver.

## Die echte App konfigurieren

Prüfen Sie [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Kopieren Sie die Datei bei Bedarf lokal, beachten Sie jedoch, dass
Python sie nicht automatisch lädt. Stellen Sie die Werte über Ihre Shell `.env` oder Ihren Host bereit.
Übernehmen Sie niemals ausgefüllte Verbindungszeichenfolgen oder Tokens in ein Commit.

| Einstellung | Bedeutung |
| --- | --- |
| `DATABASE_URL` | Eingeschränkter, passwortgeschützter asynchroner PostgreSQL-DSN; keine Anmeldung als Bereitstellungs-/Superuser |
| `ALLOWED_STORES` | Durch den vertrauenswürdigen lokalen Betreiber ausgewählte, kommagetrennte Store-IDs, zum Beispiel `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Optional bis zur Such-/Ingestion: HTTPS-Ressourcenendpunkt ohne Projektpfad |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Name Ihrer tatsächlich kompatiblen Embedding-Bereitstellung |
| `EMBEDDING_DIMENSIONS` | `1536`, passend zu Schema und Adapter |
| `INGEST_DATABASE_URL` | Nur für Betreiber bestimmte Ingestion-DSN; wird niemals einem MCP-Host bereitgestellt |
| `TEST_DATABASE_URL` | Optionale, mit Seed-Daten versehene Wegwerfdatenbank mit eingeschränkter Laufzeitanmeldung |

Dies ist eine **lokale Vertrauensgrenze für stdio**. Übernehmen Sie `ALLOWED_STORES` nicht von
Tool-Aufrufern, Client-Metadaten oder nicht verifizierten HTTP-Headern. Für den Remote-/Mehrbenutzer-
Betrieb müssen Sie zunächst [das zusätzliche Autorisierungskonzept abschließen,](../02-Security/README.md)
bevor Sie einen Listener verfügbar machen.

## PostgreSQL bereitstellen

Verwenden Sie eine neue, dedizierte Wegwerfdatenbank mit verfügbarem pgvector und geeigneter
Passwort-/TLS- und/Netzwerkkonfiguration. Wenden Sie als Bereitstellungsbetreiber
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) einmalig und anschließend [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
an. Folgen Sie [dem Datenbank-Lab](../04-Database/README.md) für die Schritte zu Rolle und/Passwort.

Das Schema erstellt eine Rolle mit ausschließlich SELECT-Rechten `mcp_reader` und erzwingt RLS für alle Mandantentabellen. Geben Sie der App eine separate Anmeldung, die kein Eigentümer ist und diese Rolle erbt. Erteilen Sie ihr niemals
Superuser-Rechte,
Schreibberechtigungen oder die Möglichkeit, beliebige Schemas zu erstellen. `BYPASSRLS`Beim Start werden offensichtliche Rollen zur Umgehung der Beschränkungen abgelehnt; Datenbankberechtigungen und
Eigentümerschaft müssen jedoch weiterhin/vom Betreiber geprüft und live verifiziert werden.
Die Seed-Daten sind synthetisch und weisen bekannte Summen auf: Der Umsatz aus Regenjacken in Seattle beträgt

für zwei Einheiten; der Umsatz aus Gartenhandschuhen in Redmond beträgt
`"160.00"` für drei Einheiten. `"36.00"` Das Seed-Skript erfindet keine Embeddings.
Mit echten Abhängigkeiten ausführen

## Wenn

und `DATABASE_URL` bereitgestellt sind, führen Sie Folgendes aus: `ALLOWED_STORES=seattle` Geben Sie am maskierten Prompt den vollständigen Laufzeit-DSN ein, zum Beispiel

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

mit Ihrem tatsächlichen
`postgresql://zava_app:<password>@<host>:5432/zava_lab` Passwort und Host. Prozentkodieren Sie reservierte Zeichen im Passwort, wie
es PostgreSQL-Verbindungs-URIs erfordern. Fügen Sie Anmeldedaten nicht in eine nachverfolgte
Datei oder ein Issue ein.
Die resultierende Umgebungsvariable ist für diesen Prozess und seine
Kindprozesse lesbar; verwenden Sie ein vertrauenswürdiges Terminal und löschen Sie sie anschließend mit
Der Client verwendet Python aus dieser Umgebung, um
`Remove-Item Env:DATABASE_URL`.

zu starten, führt ausdrücklich `server.py`die Erkennung durch und fordert den Verkaufsbericht für Seattle an. Der Host-Befehl für den
Server selbst lautet
und verwendet diese virtuelle Umgebung. `python server.py` Er wartet auf MCP-stdio-Eingaben; es handelt sich nicht um eine Browser-URL.
Nur für Suche und Ingestion ist eine Foundry-Konfiguration erforderlich. Verwenden Sie

das Such-Lab
[um der separaten Anbieter-](../07-Semantic-Search/README.md) Identität Zugriff zu gewähren, mit
echte Vektoren zu generieren und `python ingest.py`semantische
hybride/und Empfehlungsergebnisse zu vergleichen. Eine Modelländerung erfordert eine kompatible/erneute Ingestion, statt Vektorräume zu vermischen.
Die echte PostgreSQL-Isolierung überprüfen

## Legen Sie

auf die eingeschränkte Laufzeitanmeldung für die bereits mit Seed-Daten versehene `TEST_DATABASE_URL` dedizierte Datenbank fest. Führen Sie dann Folgendes aus:
Legen Sie zunächst `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

mit dem oben beschriebenen maskierten Prompt fest. Der Live-Test benötigt `DATABASE_URL` Berechtigung für den Zugriff auf beide mit Seed-Daten versehenen Stores. Verwenden Sie daher die eingeschränkte Datenbankanmeldung
aus Lab 04 und keine Bereitstellungsanmeldung. Löschen Sie beide Umgebungsvariablen, wenn
Sie die Live-Übungen abgeschlossen haben.
Der Test stellt keine Datenbank bereit,

löscht keine Datenbanken, erstellt keine Rollen und stellt nichts bereit./Er überprüft die tatsächliche RLS-Verweigerung ohne Kontext, beide Stores über eine wiederverwendete Verbindung,
gleichzeitige Vorgänge, die Bereinigung nach einem Rollback und verweigerte Schreibvorgänge. Ohne DSN
überspringt pytest diese Prüfungen; mit Mocks lässt sich das tatsächliche RLS-Verhalten nicht nachweisen.
Was Sie gelernt haben

## Eine zusammenhängende App kann Protokoll-Routing, sicheren Datenbankzugriff, Abruf

und betriebliche Grenzen vermitteln, ohne unvollständige Snippets zu duplizieren.
Kehren Sie zur
Lektionsübersicht [zurück oder beginnen Sie mit der](../README.md) Einführung
[.](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->