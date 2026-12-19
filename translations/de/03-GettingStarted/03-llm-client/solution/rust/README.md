# Dieses Beispiel ausführen

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Beispiel verwendet das offizielle Rust-SDK `rmcp` 3.12.1.

Führen Sie einen Client aus, der ein Modell mit einem lokalen Rechner-Server verbindet.

## Was Sie lernen werden

Ein Modell ein Tool auswählen und das Tool-Ergebnis für eine endgültige Antwort zurückgeben lassen.

## Voraussetzungen

Verwenden Sie Rust 1.100.1 (Edition 2024); siehe den [offiziellen Installationsleitfaden](https://www.rust-lang.org/tools/install).
Verwenden Sie einen vollständigen Repository-Klon, der den benachbarten Rust-Server und eine
Microsoft Foundry-Modellbereitstellung enthält. Führen Sie die Befehle aus diesem Verzeichnis aus. Anfragen an den Anbieter
können Kosten verursachen.
Die festgelegte Rechenaufgabe und die Tooldefinitionen werden an den Anbieter gesendet, ebenso
das Tool-Ergebnis, wenn das Modell ein Tool auswählt. Verwenden Sie nicht sensible Beispiele,
wenn Sie die Eingabeaufforderung ändern.

Der Client ruft ein bereitgestelltes Microsoft Foundry-Modell über den Azure OpenAI-
v1-Endpunkt auf.

> [!NOTE]
> Der als `model` übergebene Wert ist der Name Ihrer Foundry-Bereitstellung, nicht unbedingt
> der Name des zugrunde liegenden Modells.

## -0- Microsoft Foundry konfigurieren

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Beispiel erstellen

```bash
cargo build --locked
```

## -2- Beispiel ausführen

```bash
cargo run --locked
```

Der Client startet den Rechner-MCP-Server aus `01-first-server/solution/rust`
selbst (mit `cargo run`), ruft dessen Tool-Liste ab und fordert das bereitgestellte Modell auf,
zwei Zahlen zu addieren. Wenn das Modell `add`, zeigt der Client den vorgeschlagenen
Namen und die Argumente zur Genehmigung an. Geben Sie `y` ein, um
es auszuführen; jede andere Antwort oder die Ausführung ohne interaktives Terminal verweigert den Aufruf. Die Genehmigung bedeutet nicht, dass ein Tool sicher ist. Bei Genehmigung
sendet der Client das Ergebnis an das Modell zurück und gibt die endgültige Antwort aus. Formulierungen und Modellverhalten
können variieren. Die Ausgabe kann etwa so aussehen:
Die MCP-Verbindung verwendet

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

ohne einen Initialisierungs-Handshake. `server/discover` Das SDK fügt jeder Anfrage Versionsinformationen und Client-Funktionen hinzu.
-3- Ohne Cloud-Anmeldedaten testen

## Der Test verwendet einen lokalen Mock des Modell-Endpunkts und den echten Rust-MCP-Server.

```bash
cargo test --locked
```

Er prüft, ob ein ausgewähltes Tool verweigert wird, wenn die Eingabe nicht interaktiv erfolgt.
Außerdem wird die Genehmigungsfunktion mit genehmigten, abgelehnten und leeren Antworten getestet.
Der Test ruft Azure nicht auf und erfordert keinen Schlüssel. Für eine Ausführung mit Foundry
benötigen Sie eine eigene Bereitstellung und Anmeldedaten.
Was Sie gelernt haben

## MCP-Tool-Schemas in Modell-Funktionsdefinitionen umwandeln und Tool-Ergebnisse an das Modell zurückgeben.

Fehlerbehebung

## Wenn der Server nicht gestartet werden kann, prüfen Sie, ob der vollständige Klon den benachbarten Rust-

Server enthält. Prüfen Sie bei Anbieterfehlern den Endpunkt, die Bereitstellung und den Schlüssel im
selben Terminal, ohne den Schlüssel weiterzugeben.
Überprüfen Sie Ihr Verständnis

## Nimmt

Kontakt zum Cloud-Modell auf? Nein. Es verwendet einen lokalen Modell-Mock. `cargo test` Zusammenfassung

## Der Client führt das vom Modell ausgewählte Tool aus und gibt das Ergebnis an das Modell zurück.

Wie geht es weiter?

## Fahren Sie fort mit

der Verwendung eines Servers in VS Code. [using a server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->