# Rust-Client für Streamable HTTP

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe einen Rust-Client mit einem separaten lokalen Rechner-Server aus.

## Das lernst du

Einen MCP-Tool über Streamable HTTP entdecken und aufrufen.

## Voraussetzungen

Verwende das offizielle Rust-SDK `rmcp` 3.12.1 und einen vollständigen Repository-Klon, der
den zugehörigen Server enthält.
Verwende Rust 1.100.1 (Edition 2024).
Sieh dir die Lektion zu [Streamable HTTP an](../../../README.md).

## -1- Streamable-HTTP-Server starten

Öffne in diesem Client-Verzeichnis ein Terminal und führe Folgendes aus:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Lass das Server-Terminal geöffnet. Öffne ein weiteres Terminal in diesem Client-Verzeichnis
für die nächsten Schritte.

## -2- Abhängigkeiten installieren und Projekt erstellen

```bash
cargo build --locked
```

## -3- Beispiel ausführen

```bash
cargo run --locked
```

Der Client listet das `add` -Tool auf und meldet `Result: 5`. Weitere Details zur Erkennung
hängen vom Server ab.

Der Standardendpunkt ist `http://127.0.0.1:8000/mcp`. Um einen anderen lokalen
Server auszuwählen, übergib seine URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Der Client wählt den Erkennungsmodus explizit aus. Das SDK sendet die Protokollversion und die Clientfunktionen in jeder Anfrage
und die Clientfunktionen in jeder Anfrage `_meta`, zusätzlich zu den standardmäßigen
`Mcp-Method` und `Mcp-Name` Headern. Es wird kein Initialisierungs-Handshake und keine Sitzungs-ID
verwendet.

## -4- Beispiel testen

```bash
cargo test --locked
```

Der Test führt diesen Client mit einer Loopback-Testvorrichtung aus und überprüft die tatsächlichen
Anfragemetadaten und Header, die Erkennung, das Auflisten und die Addition.

## Das hast du gelernt

Tools über zustandsloses Streamable HTTP entdecken und aufrufen.

## Fehlerbehebung

Wenn der Client keine Verbindung herstellen kann, prüfe, ob der zugehörige Server unter der
dem Client übergebenen URL läuft und ob der Port nicht von einem anderen Prozess belegt ist.

## Wissensüberprüfung

Startet der HTTP-Client den Server? Nein. Starte den Server in einem separaten
Terminal, bevor du den Client ausführst.

## Zusammenfassung

Der Client entdeckt einen Rechner-Server über HTTP und ruft ihn auf.

## Wie geht es weiter?

Fahre fort mit [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->