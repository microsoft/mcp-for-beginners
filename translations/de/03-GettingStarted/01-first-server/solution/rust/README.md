# Rust: erster Server

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieses Beispiel verwendet das offizielle Rust-SDK `rmcp` 3.12.1.

Führen Sie einen lokalen Rust-Server aus, der ein Additionswerkzeug bereitstellt.

## Das lernen Sie

Starten Sie den Server über stdio und untersuchen Sie sein Werkzeug.

## Voraussetzungen

Verwenden Sie Rust 1.100.1 (Edition 2024); siehe [rustup](https://rustup.rs/). Inspector-Befehle
erfordern außerdem [Node.js](https://nodejs.org/).
Führen Sie die folgenden Befehle in diesem Verzeichnis aus.
Lesen Sie die [Lektion „Erster Server“](../../README.md).

## -1- Abhängigkeiten installieren und Projekt erstellen

```bash
cargo build --locked
```

## -2- Beispiel ausführen

```bash
cargo run --locked
```

Der Server verwendet den stdio-Transport und wartet über stdin auf einen Client. Cargo gibt möglicherweise
Build-Informationen aus. Drücken Sie `Ctrl+C` , um ihn zu beenden.

## -3- Beispiel testen

Führen Sie die Tests für die Arithmetik, den offiziellen SDK-Client und das Rohprotokoll aus:

```bash
cargo test --locked
```

Der Client verwendet `server/discover`, und sendet anschließend Version und Fähigkeiten in jeder
Anfrage `_meta`. Ein Initialisierungs-Handshake ist nicht erforderlich. Die Tests prüfen außerdem
`resultType`, Cache-Hinweise für Auflistungen und die Zurückweisung einer nicht unterstützten Protokollversion.

### MCP Inspector 2.18.0 vorbereiten

Die folgenden Befehle verwenden die CLI, die aus dem
[offiziellen Inspector-Quellcode 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Wenn das passende npm-Paket in Ihrer Registry nicht verfügbar ist, erstellen Sie es aus dem Quellcode.
Führen Sie in einem separaten Tools-Verzeichnis Folgendes aus:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

Verwenden Sie in PowerShell die [Anleitung zum Erstellen aus dem Quellcode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
und legen Sie anschließend `$env:INSPECTOR_CLI = $inspector`fest. Verwenden Sie `$env:INSPECTOR_CLI` anstelle von
unten und ersetzen Sie jedes abschließende `"$INSPECTOR_CLI"` durch `\` einen Gravis-Akzent.
Wechseln Sie zurück in das Verzeichnis des Rust-Beispiels, bevor Sie die Inspector-Befehle ausführen.
Inspector filtert die Umgebung des Servers. Wenn Rust nur für die aktuelle Sitzung
installiert ist, leiten Sie `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`und
`CARGO_TARGET_DIR` explizit mit wiederholten `-e KEY=VALUE` Optionen weiter, bevor Sie `--`.

Inspector startet eine eigene Kopie des Servers. Daher muss der Server aus Schritt 2
nicht weiterlaufen.

Führen Sie Folgendes aus, um die Werkzeuge aufzulisten:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Sie sollten das Werkzeug `add` mit seinen `a` und `b` Zahlenparametern sehen.

Führen Sie Folgendes aus, um das Werkzeug aufzurufen:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Der zurückgegebene Werkzeuginhalt sollte `3` enthalten und anzeigen, dass kein Werkzeugfehler aufgetreten ist.

Inspector zeigt den Werkzeuginhalt an, nicht den vollständigen Protokollumschlag. Die Roh-
Protokolltests überprüfen separat `resultType: "complete"`. Mit der
`--protocol-era modern` Option wird das protokollbasierte Erkennungsverfahren ausgewählt.

## Das haben Sie gelernt

Stellen Sie ein typisiertes Rechnerwerkzeug über stdio bereit und entdecken Sie es mit einer
eigenständigen MCP-Anfrage.

## Fehlerbehebung

Wenn Inspector den Server nicht starten kann, überprüfen Sie, ob Rust und Cargo installiert sind
und ob `cargo build --locked` in diesem Verzeichnis erfolgreich ausgeführt wird.

## Überprüfen Sie Ihr Verständnis

Muss der Server aus Schritt 2 weiterlaufen, damit Inspector funktioniert? Nein. Die gezeigten
Inspector-Befehle starten ihren eigenen Server.

## Zusammenfassung

Inspector startet den Server und ruft dessen Additionswerkzeug über stdio auf.

## Wie geht es weiter?

Fahren Sie fort mit [Ihrem ersten Client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->