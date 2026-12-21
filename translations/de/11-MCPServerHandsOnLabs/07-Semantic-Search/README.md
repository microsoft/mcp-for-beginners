# Integration semantischer Suche

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Die [Anbieter- und Repository-Adapter](../../../../11-MCPServerHandsOnLabs/solution/retail.py) und
[der Ingestion-Befehl](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sind die ausführbare Quelle für diese Phase.
Planen Sie ohne Setup und Cloud-Bereitstellung 45–90 Minuten ein. Schließen Sie
[Tool-Entwicklung](../06-Tools/README.md)ab. Für Live-Ingestion und Suche benötigen Sie
die Datenbank aus Lab 04 und die optionale Anbieterkonfiguration aus Lab 03;
die Adaptertests benötigen keinen der beiden Dienste.

## Lernziele

- Azure OpenAI-Embeddings in Microsoft Foundry integrieren.
- Die Kosinusähnlichkeit mit pgvector verwenden.
- Eine Produktsuche in natürlicher Sprache erstellen.
- Volltext- und Vektorsignale kombinieren.
- Vektorabfragen messen und optimieren.
- Empfehlungen anhand von Produktähnlichkeit generieren.

## Ingestion und Abruf kompatibel halten

Ein Embedding ist eine numerische Darstellung, keine Dokumentkennung und keine
Berechtigung. Vergleichen Sie Vektoren nur, wenn sie mit kompatiblen
Modell-/Bereitstellungseinstellungen und Dimensionen erzeugt wurden. Dieses Beispiel fordert 1536 Dimensionen an
und speichert `vector(1536)`. Wählen Sie eine Bereitstellung, die diese Anforderung unterstützt;
leiten Sie die Kompatibilität nicht aus dem vom Benutzer gewählten Bereitstellungsnamen ab.

Der Anbieteradapter der App verwendet den Ressourcenendpunkt sowie
`/openai/v1/embeddings`. Die `model` Anforderung ist der tatsächliche Bereitstellungsname.
Er ruft ein separates Entra-Zugriffstoken für den Anbieter ab und leitet
kein MCP-Token weiter. Siehe den [offiziellen Embeddings-Leitfaden](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Es gibt keinen Rückgriff auf zufällige Vektoren oder erfundene Rankings. HTTP-Fehler werden
als Fehler angezeigt; fehlerhafte, nicht endliche, Null- oder Vektoren mit falscher Länge werden abgewiesen.
Der Test mit injiziertem Anbieter überprüft die ausgehende Anfrage und das Antwortformat,
aber zur Überprüfung einer echten Bereitstellung und Identität ist ein Live-Aufruf mit
geeigneten Anmeldedaten erforderlich.

## Produktvektoren generieren

Schließen Sie die [Datenbankeinrichtung](../04-Database/README.md) und
[Anbieterkonfiguration](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
ab. Prüfen Sie die Beschreibungen, bevor Sie sie an einen externen Anbieter senden. Die
enthaltenen Datensätze sind synthetisch; echte Katalog-/Kundendaten können zusätzliche Anforderungen an
Datenresidenz und Vertraulichkeit mit sich bringen.

Übergeben Sie `INGEST_DATABASE_URL` nur an den Ingestion-Prozess des Betreibers, und verwenden Sie dafür
die separate eingeschränkte Anmeldung, die `mcp_ingest` aus Lab 04 übernimmt. Sie kann
Produktbeschreibungen lesen und Embeddings unter speicherbezogenen Richtlinien upserten, aber keine
Verkaufs- oder Kundendaten ändern. Diese Anmeldung ist von der Laufzeitanmeldung getrennt. Die Ingestion
erhält keinen beliebigen Text von einem MCP-Aufrufer und wird nicht als Tool bereitgestellt.

Führen Sie in `solution`Folgendes aus:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Geben Sie außerdem `DATABASE_URL` und `ALLOWED_STORES` wie in der
[Einrichtung der Lösung](../solution/README.md#run-against-real-dependencies)beschrieben an, sowie
die Anbietereinstellungen aus Lab 03. Das Ingestion-Programm zeigt keine Erfolgsmeldung an:
ein normaler Exit bedeutet, dass es fertig ist; bei einem Fehler wird dieser ausgegeben. Löschen Sie die
Ingestion-DSN anschließend im Terminal mit `Remove-Item Env:INGEST_DATABASE_URL`.

Die Ingestion begrenzt jede Transaktion auf einen Store, ruft den echten Anbieter außerhalb
der Transaktion auf und bindet den zurückgegebenen Vektor dann als SQL-Wert ein. Sie
hält keine Datenbanktransaktion offen, während sie auf eine externe Embedding-Anfrage wartet.
Bei erneuter Ausführung werden vorhandene `(store_id, product_id)` Embeddings aktualisiert.

Das kleine Lab verwendet eine konfigurierte Bereitstellung und keinen Embedding-Cache. Bei einer
Modellmigration erstellen Sie den Vektorkorpus in einer versionierten Tabellen-/Indexstruktur neu und
schalten Abfragen atomar um; mischen Sie keine alten/und neuen Vektoren. Ein Cache-Schlüssel in der Produktion
muss Mandant und/Datenklassifizierung, Modellversion, Dimensionen und
normalisierten Text umfassen sowie eine begrenzte Größe, Ablaufzeit und Invalidierung vorsehen.

## Semantischen und hybriden Abruf vergleichen

Rufen Sie `search_products` über einen kompatiblen Host auf, beispielsweise die optionale
[VS-Code-Einrichtung](../09-VS-Code/README.md), mit:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Dies ist das Argumentobjekt des Tools. Das Tool prüft die Autorisierung, **bevor es**
den Anbieter aufruft, sodass für abgewiesene Stores weder Anbieteraufrufe noch
Datenbanklesevorgänge anfallen. Das bereitgestellte `client.py` veranschaulicht `sales_summary` nur;
es führt diese Suche nicht aus. Verwenden Sie ohne kompatiblen Host stattdessen die Offline-
Anbieter- und Protokolltests; sie testen keine Live-Suche.

Der semantische Modus sortiert nach `1 - cosine_distance`. Der Hybridmodus kombiniert diesen Wert
mit dem PostgreSQL-Volltext-Rang anhand expliziter Beispielgewichtungen von 0,7 und 0,3.
Diese Werte sind keine kalibrierten Relevanzwahrscheinlichkeiten, und die Gewichtungen sind kein
evidenzbasiertes Optimum. Ein deterministischer Produk-ID-Tiebreaker stabilisiert das
Ranking bei gleichen Werten.

Die festgelegte hybride Abfrage sorgt bei einem kleinen Datensatz für Klarheit und eine exakte Auswertung.
Sie erhebt keinen Anspruch auf effizienten HNSW-Kandidatenabruf. Für größere Datenmengen vergleichen Sie
nach Mandant gefilterte Kandidatenmengen, Reciprocal-Rank-Fusion und exakte Baselines,
bevor Sie das Abrufverhalten ändern. Reciprocal-Rank-Fusion kombiniert Rankings
anhand der Position jedes Elements in den Listen; Recall misst, wie viele relevante
Elemente eine Suche findet. Bewerten Sie den Recall nach der RLS-Filterung.

## Ähnliche Produkte empfehlen

`recommend_products(store_id, product_id, limit)` liest den Vektor des Seed-Produkts
im selben Store-Kontext, fragt ähnliche Produkte ab und schließt das Seed-Produkt aus.
Eine Produkt-ID aus einem anderen Store umgeht weder RLS noch die Store-Prüfung
der Anwendung. Fehlende Embeddings führen zu expliziten Fehlern.

Die Suche gibt Quellprodukt-IDs, Namen, Beschreibungen und Ähnlichkeit zurück. Ein Host
kann diese Fakten als Kontext für retrieval-augmentierte Generierung mit Quellenangaben
und Trennung von Anweisungen und/Daten verwenden. Dieses Beispiel erfindet keine Chatmodell-
Bereitstellung und sendet Suchergebnisse nicht stillschweigend an einen zweiten Anbieter.

## Übung

Erstellen Sie einen kleinen Relevanzdatensatz mit Abfragetext, autorisiertem Store, erwarteten Produkten
und bewusst irrelevanten Elementen. Vergleichen Sie den Recall der semantischen und hybriden Suche bei einem
festgelegten Limit sowie Latenz und Anbieterkosten. Berücksichtigen Sie leere Ergebnisse und einen Store ohne
Vektoren. Geben Sie niemals vor, diese Messungen anhand gemockter Anbieterantworten ermittelt zu haben.

Führen Sie zuerst die Tests des Anbieteradapters aus `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Die Tests sollten ohne Fehler durchlaufen; sie verwenden einen injizierten Anbieter.
Überprüfen Sie nach der Live-Ingestion die Vektoranzahl/und die Dimensionen pro Store und führen Sie eine Suche
mit der Laufzeitrolle durch. Halten Sie die tatsächliche Modell-/Bereitstellungs-/version und die Daten zusammen mit
Ihren Messungen fest.

Überprüfen Sie Ihr Verständnis: Wenn Embeddings beim Anbieter fehlschlagen, gibt die Suche einen
Fehler statt erfundener Ergebnisse zurück. Ein Live-Relevanzvergleich erfordert
echte Vektoren, die mit kompatiblen Modell- und Dimensionseinstellungen erzeugt wurden.

## Das haben Sie gelernt

Für einen nützlichen Abruf sind kompatible Vektoren, Mandantenisolation und gemessene
Relevanz erforderlich. [Zurück: Tool-Entwicklung](../06-Tools/README.md) |
[Weiter: Testen und Debuggen](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->