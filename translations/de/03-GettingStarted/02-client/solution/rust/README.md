# Rust-Rechnerclient

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Beispiel verwendet das offizielle Rust-SDK `rmcp` 3.12.1.

Führen Sie einen Client aus, der einen lokalen Rust-Rechner-Server startet.

## Was Sie lernen werden

Den Server entdecken und sein Additionswerkzeug über stdio aufrufen.

## Voraussetzungen

Verwenden Sie Rust 1.100.1 (Edition 2024). Dieser Client startet den
[ersten Rust-Server](../../../01-first-server/solution/rust/README.md) mit
`cargo run --quiet --locked`; eine .NET-Installation ist nicht erforderlich.
Verwenden Sie einen vollständigen Repository-Klon und führen Sie die Befehle in diesem Verzeichnis aus.
Sehen Sie sich die [erste Client-Lektion](../../README.md).

## -1- Abhängigkeiten installieren und das Projekt erstellen

```bash
cargo build --locked
```

## -2- Beispiel ausführen

```bash
cargo run --locked
```

Sie müssen den Server nicht selbst starten. Der Client listet das `add` Werkzeug
auf und meldet `Result: 5`; Serverprotokolle erscheinen ebenfalls auf stderr. Weitere Details zur Erkennung
hängen vom Server ab.

Der Client wählt ausdrücklich den Erkennungsmodus statt des älteren
Initialisierungsmodus des SDK. Jede Anfrage enthält ihre Version und die Clientfunktionen;
der Server weist nicht unterstützte Versionen zurück.

## -3- Beispiel testen

```bash
cargo test --locked
```

Der Smoke-Test startet diesen Client, der den echten Rust-Server entdeckt und
dessen Werkzeuge auflistet und `add`.

## Was Sie gelernt haben

Einen Server als untergeordneten Prozess starten und Erkennung, Werkzeugauflistung und Werkzeugaufrufe
über stdio verwenden.

## Fehlerbehebung

Wenn der Client den Server nicht starten kann, überprüfen Sie, ob Rust und Cargo verfügbar sind
und ob die verknüpfte Lösung für den ersten Server in Ihrem Repository-Klon vorhanden ist.

## Überprüfen Sie Ihr Verständnis

Starten Sie den Server separat? Nein. Der Client startet ihn als untergeordneten
Prozess.

## Zusammenfassung

Der Client startet einen Rust-Server und ruft dessen Additionswerkzeug auf.

## Wie geht es weiter?

Fahren Sie mit der [Lektion zum LLM-Client fort](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->