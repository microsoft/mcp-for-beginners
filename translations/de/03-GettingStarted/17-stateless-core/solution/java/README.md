# Zustandsloser Kern mit Java

> Diese Lektion richtet sich nach [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lernen Sie Discovery, Metadaten pro Anfrage, explizite Handles und die Autorisierung
über mehrere Replikate hinweg mit dem offiziellen MCP-Java-SDK kennen. Lesen Sie die
[Lektion und den Warnhinweis zur ausschließlich lokalen Identität](../../README.md) bevor Sie den HTTP-
Modus ausführen.

Dieser Port verwendet ausschließlich die moderne API des SDKs, `io.modelcontextprotocol.modern`. Er
verwendet weder das veraltete `io.modelcontextprotocol.server` noch die
`io.modelcontextprotocol.client` Pakete oder Spring. Er verhält sich wie die Lösungen in Python,
TypeScript und C# und besteht dieselben sprachneutralen Tests.

## Voraussetzungen und Einrichtung

Verwenden Sie Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x und Python 3.13.17 für
die Test-Runner der Standardbibliothek. In diesem Verzeichnis:

```powershell
mvn -B -ntp clean verify
```

Dies wird mit `--release 25`kompiliert, führt drei JUnit-Tests aus und erstellt zwei
ausführbare JAR-Dateien: `target\server.jar` und `target\client.jar`. Bei der Kompilierung werden
Warnungen als Fehler behandelt.

Die festgelegten Versionen sind:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` sowie der JSON-Mapper von Jackson 3
  Mapper).
- `tomcat-embed-core` 11.0.29, der Servlet-Container, in dem das SDK ausgeführt wird
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, das in stderr protokolliert, damit STDIO sauber bleibt.
- JUnit 6.1.3.

Das SDK selbst bringt `reactor-core` 3.9.0-RC1 mit. Dies ist die Version, die
`mcp-core` 2.2.0 angibt. Dieses Beispiel überschreibt sie nicht.

Die Quelldateien befinden sich in `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` enthält die beiden Tools und den gemeinsamen Basket-Speicher:
  vom Server ausgegebene Handles, die an den Aufrufer gebunden sind, eine Ablaufzeit von 300 Sekunden und ein
  Limit von 100 Baskets.
- `StatelessServer.java` führt ein SDK `McpServer` über STDIO aus oder `--http`
  führt zwei Tomcat-Replikate hinter einem Gateway aus.
- `LocalBoundary.java` ist ein Servlet-Filter mit Prüfungen von Origin, Host und
  Teaching-Token. Er übergibt den Aufrufer über den Transport-
  Kontext an das SDK.
- `Gateway.java` ist ein HTTP-Round-Robin-Gateway, das einen `X-Replica` Header
  zu jeder Antwort hinzufügt.
- `StatelessClient.java` ist der SDK-Client: Discovery, eine Prüfung auf nicht unterstützte Versionen
  Cache-Hinweise und ein Handle, das auf einem anderen Replikat weiterverwendet wird.

## Ausführen

```powershell
java -jar target\client.jar
```

Der Client startet `target\server.jar` über STDIO und gibt Folgendes aus:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Der Client legt die Revision fest und führt eine echte Discovery ohne veralteten
Fallback durch.

Lassen Sie für HTTP diesen Server laufen:

```powershell
java -jar target\server.jar --http
```

Er gibt `{"url":"http://127.0.0.1:8017/mcp"}`aus. Verwenden Sie `--port 0` zur Auswahl eines
freien Ports. In einem anderen Terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Es wird `Created on A; continued on B` (oder `B` dann `A`) und
`Documents: guide`erwartet. Beenden Sie den Server mit Ctrl+C.

## Überprüfen

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Erwartet:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolltest:** fünf bestandene Tests.
- **Transkripttest:** ein bestandener Test, der alle neun Schritte des
  gemeinsamen Wire-Transkripts wiederholt.
- **Inspector:** zwei aufgelistete Tools in dieser Reihenfolge: `create_basket` dann
  `add_document`.

Die Tests starten und beenden ihre eigenen Server. Informationen zur API-Herkunft und zu den Grenzen der Nachweise
finden Sie in der [Lektion](../../README.md#inspector-and-source-provenance).

## Was das Java-SDK hier kann und was nicht

Das SDK übernimmt den Protokollkern. Dieses Beispiel verlässt sich dabei auf folgende Funktionen:

- `server/discover` und den Envelope pro `_meta` Anfrage. Bei einer Anfrage ohne
  `_meta` wird Invalid Params zurückgegeben (`-32602`). Bei einer nicht unterstützten Version wird
  `-32022`zurückgegeben, wobei die unterstützten Versionen in `data.supported`.
- Cache-Hinweise. `ToolsFeature.ofSync` wird standardmäßig auf `tools/list` gesetzt und `ttlMs=0` auf
  `cacheScope=private`. Das Repository gibt die Tools in einer festen Reihenfolge zurück.
- Prüfen, ob die `Mcp-Method` und `Mcp-Name` Header mit dem Body übereinstimmen; bei einer Abweichung wird
  `-32020` zurückgegeben.
- Validieren der Tool-Argumente und strukturierten Ergebnisse anhand der Eingabe-
  und Ausgabeschemas des jeweiligen Tools.
- Host-Header-Prüfungen über `DefaultServerTransportSecurityValidator`.
- Über HTTP gibt es keinen Session-Header. Jede Anfrage wird eigenständig verarbeitet, sodass das
  Gateway sie an ein beliebiges Replikat senden kann.

Das Beispiel ergänzt selbst einige Funktionen; andere sind nicht implementiert:

- **Origin-Validierung.** Die Lektion akzeptiert nur `http` Origins für
  `localhost` oder `127.0.0.1`; leere Origins und Origins außerhalb von Loopback erhalten den Status 403.
- **Identität des Aufrufers.** Die Zuordnung von Bearer-Token zu Aufrufer ist Beispielcode und
  akzeptiert nur die beiden dokumentierten lokalen Teaching-Token. Das SDK stellt den
  `contextExtractor` Hook bereit, der den Aufrufer an die Tools übergibt. Über STDIO gibt es
  keine Header, daher ist der Aufrufer `local-process`.
- **Prüfung auf nicht unterstützte Versionen.** Der SDK-Client sendet immer seine eigene Protokoll-
  Version. Der Client erstellt den `1900-01-01` Anfrage-Envelope manuell und
  sendet ihn über die Transport- `exchange` Methode des SDKs.
- **Replikate und Gateway.** Beide Replikate laufen in einer JVM und verwenden gemeinsam den Basket-
  Speicher sowie den Schlüssel, mit dem der Zustand von Anfragen über mehrere Roundtrips hinweg geschützt wird. Eine Flotte aus
  separaten Prozessen würde eine Datenbank und einen konfigurierten gemeinsamen Schlüssel benötigen. Das
  Gateway ist Beispielcode und gehört nicht zum SDK.
- **Nicht getestet.** Anfragen über mehrere Roundtrips (`input_required`),
  `subscriptions/listen`und Ressourcen werden vom SDK unterstützt, aber in dieser Lektion nicht verwendet,
  daher werden sie von den Tests nicht überprüft.
- **Nicht unterstützt.** Die Tasks-Erweiterung wird von Java SDK 2.2.0 nicht unterstützt
  ([Server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [Client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Dieses Beispiel erhebt keinen Anspruch darauf, Erweiterungen zu unterstützen.
- **API-Stabilität.** Die moderne API kann sich in Nebenversionen bis zur Version 3.0 ändern.
- **Temporäre Verzeichnisse.** Tomcat erstellt leere temporäre Verzeichnisse unter
  `%TEMP%\mcp-for-beginners-17-java`. Sie können sie nach einem Durchlauf löschen.

## Änderungen bei der Migration

Dies sind die Änderungen gegenüber einem Java-Server, der für die Revision 2025-11-25 geschrieben wurde.
Quellen: die
[Versionshinweise zu Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP-Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP-Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
und das [Änderungsprotokoll der Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Änderungen an der API innerhalb der 2.x-Reihe finden Sie in
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Auswahl der API.** Ein Server aus der Zeit der Revision 2025-11-25 verwendet das veraltete
  `io.modelcontextprotocol.server.McpServer`. Dieser Server verwendet
  `io.modelcontextprotocol.modern.server.McpServer`. Sie wählen das Protokoll durch
  Auswahl des Pakets; es erfolgt keine automatische Umschaltung.
- **Handshake.** Der `initialize` und `notifications/initialized` Austausch entfällt. Der moderne Server weist
  mit einem Fehler wegen einer nicht unterstützten Version zurück. Clients rufen `initialize` auf oder senden direkt eine Anfrage.
  auf `server/discover`oder senden direkt eine Anfrage.
- **Funktionen und Version.** Diese wurden einmal pro Verbindung ausgehandelt. Jetzt
  enthält jede Anfrage sie in `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, und
  `clientInfo`).
- **Sitzungen.** Es gibt keinen `Mcp-Session-Id` Header und keinen sitzungsbezogenen Zustand.
  Der Server sendet keinen Session-Header. Der Zustand wird in vom Server ausgegebenen Handles gespeichert,
  die an den Aufrufer gebunden sind.
- **HTTP-Header.** Clients senden `Mcp-Method` und `Mcp-Name`, und der Server
  gleicht sie mit dem Body ab.
- **Kataloge.** Auf dem Server registrierte Spezifikationen werden durch
  von Ihnen implementierte Repositories ersetzt, etwa `McpSyncToolRepository`, mit Cache-
  Hinweisen.
- **Anfragen vom Server an den Client.** Sampling, Elicitation, Roots und Ping werden
  durch `input_required` Ergebnisse ersetzt. Roots, Sampling und Logging sind
  veraltet.

Die veraltete zustandslose Option (`McpStatelessSyncServer` mit
`HttpServletStatelessServerTransport`) entspricht nicht dem Protokoll 2026-07-28. Sie verwendet weiterhin
2025-11-25 und frühere Revisionen. In den Versionshinweisen zu 2.2.0 heißt es, das moderne
Paket existiere, „um dieses ‚moderne, zustandslose‘ Protokoll von der
‚veralteten, zustandslosen‘ Implementierung zu unterscheiden“. Wenn Sie Spring AI 2.1.0 verwenden, wählen Sie den
`MODERN` Modus explizit aus; ein veralteter Standardwert macht einen Server nicht konform mit
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->