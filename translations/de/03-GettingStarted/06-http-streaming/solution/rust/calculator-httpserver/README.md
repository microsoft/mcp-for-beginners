# Rust-Server für Streamable HTTP

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe einen lokalen Rust-Rechner-Server über Streamable HTTP aus.

## Das lernst du

Stelle ein Additions-Tool über HTTP bereit und teste es.

## Voraussetzungen

Verwende das offizielle Rust-SDK `rmcp` 3.12.1 und Node.js für Inspector.
Verwende Rust 1.100.1 (Edition 2024).
Führe die folgenden Befehle in diesem Verzeichnis aus.
Sieh dir die [Lektion zu Streamable HTTP](../../../README.md).

## -1- Abhängigkeiten installieren und Projekt erstellen

```bash
cargo build --locked
```

## -2- Beispiel ausführen

```bash
cargo run --locked
```

Der Server lauscht auf `http://127.0.0.1:8000` und stellt MCP über Streamable HTTP bereit
unter `/mcp`. Bereite die aus dem Quellcode erstellte Inspector-CLI 2.18.0 wie in den
[ersten Serveranweisungen](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
beschrieben vor und teste sie anschließend im modernen Protokollmodus:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Der Tool-Aufruf gibt Text zurück `6` mit `isError: false`. Verwende in PowerShell
`$env:INSPECTOR_CLI` anstelle von `"$INSPECTOR_CLI"` und ersetze jedes abschließende
`\` durch einen Backtick.

Dies ist ein lokales, nicht authentifiziertes Lernbeispiel und keine Bereitstellung für den Produktivbetrieb.
Es bindet ausschließlich an die Loopback-Schnittstelle und prüft den `Host` Header. Browseranfragen mit einem
`Origin` Header werden abgelehnt; Befehlszeilen-Clients ohne `Origin` sind zugelassen.

Jede Anfrage enthält ihren eigenen Protokollkontext in `_meta` und dem standardmäßigen
`Mcp-Method` Header (`Mcp-Name` bei Tool-Aufrufen). Der Server verwendet zustandslose
Antworten, keinen Initialisierungs-Handshake, keine Sitzungs-IDs und keinen GET-Ereignisstream.

## -3- Beispiel testen

```bash
cargo test --locked
```

Die Tests binden an einen nicht verwendeten Loopback-Port und prüfen Discovery, Auflistung und Addition
mit dem offiziellen Rust-Client und rohen HTTP-Anfragen. Sie prüfen Ergebnistypen,
Cache-Hinweise für Auflistungen, nicht unterstützte Versionen, abgelehnte Browser-Ursprünge und Hosts
sowie das Fehlen einer Sitzungs-ID und eines GET-Endpunkts.

## Das hast du gelernt

Ein Rechner-Tool mit zustandslosem Streamable HTTP und pro Anfrage bereitgestelltem Kontext anbieten.

## Fehlerbehebung

Wenn Inspector keine Verbindung herstellen kann, prüfe, ob der Server auf Port 8000 läuft und
ob kein anderer Prozess den Port verwendet.

## Teste dein Verständnis

Ist der Loopback-Server eine Bereitstellung für den Produktivbetrieb? Nein. Er authentifiziert
keine Aufrufer und ist für lokale Lernzwecke gedacht.

## Zusammenfassung

Der Server stellt lokal ein nicht authentifiziertes Additions-Tool über HTTP bereit.

## Wie geht es weiter?

Fahre fort mit [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->