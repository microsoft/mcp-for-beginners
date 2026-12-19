# MCP-Java-Rechnerclient

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sie verwendet das offizielle MCP Java SDK 2.2.0, verwaltet über Spring AI 2.1.0,
mit Spring Boot 4.1.2.

## Was Sie lernen werden

- Entdecken Sie einen Server und listen Sie seine Tools auf.
- Rufen Sie jedes Rechner-Tool mit typisierten SDK-Request-Buildern auf.
- Senden Sie unabhängige HTTP-Anfragen ohne Sitzung oder Start-Handshake.

## Voraussetzungen

- Java 25 LTS, zum Beispiel Temurin 25.0.5.1+2.
- Maven 3.9.16 oder der enthaltene Maven-Wrapper.
- Der [Rechner-Server aus Kapitel 1](../../../01-first-server/solution/java/README.md)
  läuft unter `http://127.0.0.1:8080/mcp` mit `spring.ai.mcp.server.protocol=MODERN`.
- Sehen Sie sich die [erste Client-Lektion](../../README.md).

## Erstellen und testen

In diesem Verzeichnis:

```powershell
.\mvnw.cmd clean verify
```

Verwenden Sie unter macOS oder Linux `./mvnw clean verify`.

## Starten

Lassen Sie den Rechner-Server in einem anderen Terminal weiterlaufen:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Der Client gibt die Erkennung, die Tool-Liste und Ergebnisse für Addition,
Subtraktion, Multiplikation, Division, Potenzieren, Quadratwurzel und Modulo,
Absolutwert und Hilfe aus. Zum Beispiel ergibt die Addition `5.00 + 3.00 = 8.00`.
Das Dezimaltrennzeichen richtet sich nach Ihrem Gebietsschema.

## So funktionieren Anfragen

`SDKClient.java` verwendet die modernen Pakete des offiziellen SDKs:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Erstellen Sie einen synchronen Client und erkennen Sie den Server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Rufen Sie ein Tool auf:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

Das SDK stellt Metadaten zu Version und Funktionen für jede Anfrage sowie die
`MCP-Protocol-Version`, `Mcp-Method` und `Mcp-Name` HTTP-Header bereit.
Der Server gibt Ergebnisse mit `resultType: "complete"` und Cache-Metadaten
für die Erkennung und Listen zurück.

## Fehlerbehebung

Wenn die Verbindung abgelehnt wird, starten Sie zuerst den Server aus Kapitel 1. Wenn die Erkennung
fehlschlägt, stellen Sie sicher, dass er Spring AI 2.1.0 und `MODERN`, nicht den veralteten sitzungsbasierten
Transport verwendet. Dieser Client startet keinen eingebetteten Server.

## Überprüfen Sie Ihr Verständnis

Warum sollte der Rechner-Server separat gestartet werden? Dieser Client verbindet sich mit seinem
Streamable-HTTP-Endpunkt, statt einen Serverprozess zu starten.

## Zusammenfassung

Der Client erkennt einen laufenden HTTP-Server und ruft dessen Rechner-Tools auf.

## Wie geht es weiter?

Fahren Sie mit der [Lektion zum LLM-Client fort.](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->