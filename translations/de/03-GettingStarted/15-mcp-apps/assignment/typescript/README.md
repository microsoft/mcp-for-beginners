# Aufgabe zur Entwicklung einer Schere-Stein-Papier-App

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist ein Stdio-Starter und kein Satz von Dateien, die in ein anderes Projekt kopiert werden sollen.

## Was du lernen wirst

Erweitern Sie die Darstellung eines Tool-Ergebnisses in einer MCP-App.

## Voraussetzungen

Sieh dir die [MCP-Apps-Lektion](../../README.md) an und verwende Node.js 26.14.0 LTS
mit einem vollständigen Klon des Repositorys.

## Erstellen und ausführen

Von diesem Verzeichnis aus:

```sh
cd my-app
npm ci
npm run build
```

Von `my-app`, konfigurieren Sie einen modernen MCP-Apps-fähigen Host, um den Server zu starten
mit `node --import tsx main.ts`, oder verwenden Sie Inspector, um ihn zu starten und aufzurufen:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Das Ergebnis meldet einen Sieg, eine Niederlage oder ein Unentschieden; die Wahl des Servers erfolgt zufällig.
Der Host oder Inspector startet den Server über Standardeingabe und -ausgabe
(stdio), führen Sie also keinen separaten `npm start` für diese Verbindung aus.

## App erweitern

Das `play-rps` Tool verweist auf die mitgelieferte `ui://get-time/mcp-app.html` Ressource.
Erweitern Sie die Ergebnisdarstellung in `src/mcp-app.ts`, und erstellen Sie anschließend einen neuen Build. Verwenden Sie das
[vollständige HTTP-Beispiel](../../code/typescript/README.md) zum Verbinden mit dem
enthaltenen Browser-Host, statt einen Desktop-stdio-Host zu konfigurieren.

## Fehlerbehebung

Wenn die UI-Ressource nicht geladen werden kann, erstellen Sie sie mithilfe von `my-app` , um ihr HTML zu generieren.
Wenn Inspector nicht aus Ihrer Registry installiert werden kann, sehen Sie sich die
[Alternative zum Erstellen aus dem Quellcode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Überprüfen Sie Ihr Verständnis

Enthält dieser stdio-Starter den Browser-Host? Nein. Verwende das verlinkte HTTP
Beispiel und dessen Host für Browser-Tests.

## Zusammenfassung

Der Host rendert eine App-Ressource, die mit dem `play-rps` Tool verknüpft ist.

## Was kommt als Nächstes

Vergleiche deine Änderungen mit dem [vollständigen HTTP-Beispiel](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->