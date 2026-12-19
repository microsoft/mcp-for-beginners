# Fortschritt von MCP-Berechnungen über HTTP streamen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen Java-Server und -Client aus, die den Fortschritt einer Berechnung über HTTP streamen.

## Voraussetzungen

Verwenden Sie Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 und MCP Java SDK 2.2.0.
Lesen Sie zuerst die [Lektion zu Streamable HTTP](../../README.md) durch.

## Das lernen Sie

- Stellen Sie Arithmetik als echtes MCP-Tool über Streamable HTTP bereit.
- Senden Sie Fortschrittsbenachrichtigungen, bevor eine Berechnung abgeschlossen ist.
- Verarbeiten Sie gestreamte Fortschrittsmeldungen und das Endergebnis mit dem offiziellen SDK.
- Geben Sie bei ungültigen Operationen explizite Tool-Fehler zurück.

**Hinweis zu älteren Versionen:** Die frühere Ad-hoc- `GET /calculate` Demonstration wurde
ersetzt durch `POST /mcp`. SSE rahmt weiterhin eine gestreamte POST-Antwort ein; es handelt sich nicht um einen separaten Legacy-Transport oder eine wiederaufnehmbare GET-Verbindung.
Es handelt sich nicht um einen separaten Legacy-Transport oder eine wiederaufnehmbare GET-Verbindung.

## Einrichtung

Im `calculator-server` Verzeichnis:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Der Server bindet sich an `127.0.0.1:8080` und lässt nur Loopback-Host- und -Origin-Header zu
Er benötigt weder eine Sitzung noch einen Initialisierungs-Handshake.
Dieses lokale Beispiel verwendet keine Authentifizierung. Machen Sie es nicht öffentlich zugänglich.

Führen Sie in einem anderen Terminal im Verzeichnis `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Verwenden Sie unter macOS und Linux `/` in den JAR-Pfaden.

## Funktionsweise des Streamings

`CalculatorController.calculate` ist eine `@McpTool` Methode. Der
`McpSyncNotifier` Parameter weist Spring AI an, die Antwort zu streamen.
`notifier.progress` sendet Fortschrittsbenachrichtigungen, bevor das Tool ein
endgültiges MCP-Ergebnis zurückgibt. Das SDK verarbeitet HTTP-Framing und Anforderungsmetadaten.

Der Client ermittelt den Server und ruft Folgendes auf:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Sie sehen `Calculating: 7.0 mul 5.0`, `Calculation complete`, sowie ein abschließendes
Tool-Ergebnis mit `35.0`. Jedes Ergebnis enthält `resultType`.

## Operationen und Fehler

Das `calculate` Tool erfordert einen numerischen `a`, einen numerischen `b`und einen `op` String:
`add`, `sub`, `mul`oder `div`. Division durch null und unbekannte Operationen führen zu
Tool-Fehlern statt zu einem erfolgreichen `NaN`.

## Tests

`mvn clean verify` im Server einen zufälligen lokalen Port startet und einen Client des
offiziellen SDK ausführt. Dabei werden die Ermittlung, die Tool-Liste, alle vier Operationen,
geordneten Fortschrittsereignisse, Fehlerfälle und leeren Ressourcen-/Prompt-Listen.
Es sind weder Anmeldedaten noch externe Dienste erforderlich.

Untersuchen Sie bei laufendem Server das Tool über die Befehlszeile:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Durch die explizite Protokollära wird der ältere Standard des Inspectors für Ad-hoc-
Ziele vermieden. Der Inhalt des abschließenden Tool-Ergebnisses ist `35.0`.

Der Client verwendet `127.0.0.1:8080` als festen Endpunkt. Wenn Port 8080
belegt ist, beenden Sie den anderen Dienst, sofern er Ihnen gehört, und starten Sie dann den Server. Beenden Sie
Anwendungen mit Strg+C in den Terminals, in denen sie ausgeführt werden.

## Fehlerbehebung

Wenn der Client keine Verbindung herstellen kann, prüfen Sie, ob der Server unter
`127.0.0.1:8080`läuft. Wenn Maven-Befehle nicht gefunden werden, installieren Sie Maven 3.9.16 und
prüfen Sie, ob es sich in Ihrem Pfad befindet.

## Überprüfen Sie Ihr Verständnis

Wann erhält der Client Fortschrittsbenachrichtigungen? Während der Anfrage,
vor dem abschließenden Tool-Ergebnis.

## Zusammenfassung

Der Server streamt Fortschrittsbenachrichtigungen, bevor er ein Tool-Ergebnis zurückgibt.

## Wie geht es weiter?

Fahren Sie mit [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->