# Rust-Rechnerbeispiel

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses optionale Beispiel ergänzt [Ihren ersten Server](../../01-first-server/README.md)
und verwendet das offizielle Rust-SDK `rmcp` 3.12.1.

Verwenden Sie Rust 1.100.1 (Edition 2024).

## Das lernen Sie

Führen Sie einen lokalen Rechner aus und finden Sie heraus, wie er eine ungültige Division meldet.

## Voraussetzungen

Lesen Sie die obige Lektion zu Ihrem ersten Server durch und verwenden Sie Rust 1.100.1. Inspector
benötigt außerdem Node.js.

Hier ist der Rechnerteil von [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Installation

Führen Sie im Verzeichnis `03-GettingStarted/samples/rust`folgenden Befehl aus:

```bash
cargo build --locked
```

## Ausführen

```bash
cargo run --locked
```

Der Server wartet über stdin auf einen Client und verwendet stdout für Protokollnachrichten.
Stdio ist die Verbindung über die Standardeingabe und Standardausgabe, die vom Client verwendet wird.
Clients geben bei jeder Anfrage die Protokollversion und die Clientfunktionen an,
sodass kein Initialisierungs-Handshake erforderlich ist. Ein Client kann `server/discover`
zuerst aufrufen, um zu erfahren, was der Server unterstützt, oder eine gewöhnliche Anfrage wie
`tools/list` zuerst senden; beides ist gültig.

## Testen

```bash
cargo test --locked
```

Die Tests decken Rechenoperationen, Division durch null und einen offiziellen SDK-Client ab, der
den Server erkennt, die Tools in deterministischer Reihenfolge auflistet und jedes Tool aufruft.
Eine Division durch null ist ein Toolfehler (`isError: true`), kein erfolgreiches Textergebnis.

Bereiten Sie die aus dem Quellcode erstellte Inspector 2.18.0-CLI gemäß den Anweisungen für
[Ihren ersten Server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Um einen Toolaufruf zu untersuchen, führen Sie ihn im modernen Protokollmodus aus:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Verwenden Sie in PowerShell `$env:INSPECTOR_CLI` anstelle von `"$INSPECTOR_CLI"` und
ersetzen Sie das abschließende `\` durch einen Backtick.
Das Additionsergebnis sollte Folgendes enthalten: `5`.

## Das haben Sie gelernt

Stellen Sie mehrere typisierte Tools über stdio bereit und melden Sie Rechenfehler ausdrücklich.

## Wissensüberprüfung

Was passiert, wenn der Divisor null ist? Das Tool gibt ein Fehlerergebnis zurück.

## Fehlerbehebung

Wenn der Server nicht erstellt werden kann, überprüfen Sie, ob Rust und Cargo installiert sind und ob
Sie den Build-Befehl in diesem Verzeichnis ausgeführt haben.

## Zusammenfassung

Der lokale Server stellt Rechen-Tools bereit und weist Divisionen durch null zurück.

## Wie geht es weiter?

Fahren Sie fort mit [Ihrem ersten Client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->