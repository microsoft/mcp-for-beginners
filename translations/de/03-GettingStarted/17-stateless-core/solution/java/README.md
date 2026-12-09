# Zustandsloser Kern mit Java

> Diese Lektion richtet sich nach der [MCP-Spezifikation vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lerne Discovery, Metadaten pro Anfrage, explizite Handles und
replikübergreifende Autorisierung mit dem offiziellen MCP-Java-SDK. Lies die
[Lektion und den Hinweis zur ausschließlich lokalen Identität](../../README.md), bevor du den HTTP-
Modus ausführst.

Diese Portierung verwendet nur die moderne API des SDK, `io.modelcontextprotocol.modern`. Sie
verwendet weder die veralteten Pakete `io.modelcontextprotocol.server` und
`io.modelcontextprotocol.client` noch Spring. Sie verhält sich wie die Python-,
TypeScript- und C#-Lösungen und besteht dieselben sprachneutralen Tests.

## Voraussetzungen und Einrichtung

Verwende Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x und Python 3.13.17 für
die Testläufer der Standardbibliothek. In diesem Verzeichnis:

```powershell
mvn -B -ntp clean verify
```

Dies wird mit `--release 25` kompiliert, führt drei JUnit-Tests aus und erstellt zwei
ausführbare JAR-Dateien: `target\server.jar` und `target\client.jar`. Bei der Kompilierung werden
Warnungen als Fehler behandelt.

Die festgelegten Versionen sind:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus Jackson-3-JSON-
  Mapper).
- `tomcat-embed-core` 11.0.29, der Servlet-Container, in dem das SDKs
  `HttpServletMcpTransport` ausgeführt wird.
- `slf4j-simple` 2.0.20, das nach stderr protokolliert, damit STDIO sauber bleibt.
- JUnit 6.1.3.

Das SDK selbst bindet `reactor-core` 3.9.0-RC1 ein, die Version,
die `mcp-core` 2.2.0 deklariert. Dieses Beispiel überschreibt sie nicht.

Die Quelldateien befinden sich in `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` enthält die beiden Tools und den gemeinsamen Warenkorbspeicher:
  vom Server vergebene Handles, die an den Aufrufer gebunden sind, ein Ablauf nach 300 Sekunden und ein
  Limit von 100 Warenkörben.
- `StatelessServer.java` führt einen SDK-`McpServer` über STDIO aus oder startet mit `--http`
  zwei Tomcat-Replikate hinter einem Gateway.
- `LocalBoundary.java` ist ein Servlet-Filter mit Origin-, Host- und
  Prüfungen des Lehr-Tokens. Er übergibt den Aufrufer über den Transportkontext an das SDK
  weiter.
- `Gateway.java` ist ein HTTP-Gateway mit Round-Robin-Verteilung, das jeder Antwort einen `X-Replica`-Header
  hinzufügt.
- `StatelessClient.java` ist der SDK-Client: Discovery, eine Prüfung auf eine nicht unterstützte Version,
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

Für HTTP muss dieser Server weiterlaufen:

```powershell
java -jar target\server.jar --http
```

Er gibt `{"url":"http://127.0.0.1:8017/mcp"}` aus. Verwende `--port 0`, um einen
freien Port auszuwählen. In einem anderen Terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Erwarte `Created on A; continued on B` (oder `B` und dann `A`) sowie
`Documents: guide`. Beende den Server mit Ctrl+C.

## Überprüfen

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.17.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Erwarte:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolltest:** fünf erfolgreiche Tests.
- **Transkript-Test:** ein erfolgreicher Test, der alle neun Schritte des
  gemeinsamen Wire-Transkripts erneut ausführt.
- **Inspector:** zwei aufgelistete Tools, in dieser Reihenfolge: `create_basket`, dann
  `add_document`.

Die Tests starten und beenden ihre eigenen Server. Informationen zur Herkunft der API und zu den
Grenzen der Belege findest du in der [Lektion](../../README.md#inspector-and-source-provenance).

## Was das Java-SDK hier kann und was nicht

Das SDK übernimmt den Protokollkern. Dieses Beispiel nutzt es für:

- `server/discover` und den `_meta`-Umschlag pro Anfrage. Eine Anfrage ohne
  `_meta` erhält Invalid Params (`-32602`). Eine nicht unterstützte Version erhält
  `-32022`, wobei die unterstützten Versionen in `data.supported` aufgeführt sind.
- Cache-Hinweise. `ToolsFeature.ofSync` setzt `tools/list` standardmäßig auf `ttlMs=0` und
  `cacheScope=private`. Das Repository gibt die Tools in einer festen Reihenfolge zurück.
- Prüfen, ob die Header `Mcp-Method` und `Mcp-Name` mit dem Textkörper übereinstimmen, und
  bei Abweichungen `-32020` zurückgeben.
- Überprüfen von Tool-Argumenten und strukturierten Ergebnissen anhand der Ein- und
  Ausgabeschemas der einzelnen Tools.
- Host-Header-Prüfungen über `DefaultServerTransportSecurityValidator`.
- Über HTTP wird kein Sitzungsheader verwendet. Jede Anfrage wird eigenständig verarbeitet, sodass das
  Gateway sie an eines der beiden Replikate senden kann.

Das Beispiel ergänzt einige Funktionen selbst, und manches ist nicht implementiert:

- **Origin-Prüfung.** Die Lektion akzeptiert nur Origins für `http` bei
  `localhost` oder `127.0.0.1`; leere Origins und solche, die nicht auf Loopback verweisen, erhalten 403.
- **Identität des Aufrufers.** Die Zuordnung von Bearer-Token zu Aufrufer ist Beispielcode und
  akzeptiert nur die beiden dokumentierten lokalen Lehr-Tokens. Das SDK stellt den
  Hook `contextExtractor` bereit, der den Aufrufer an die Tools weitergibt. Über STDIO gibt es
  keine Header, daher ist der Aufrufer `local-process`.
- **Prüfung auf nicht unterstützte Versionen.** Der SDK-Client sendet immer seine eigene Protokoll-
  Version. Der Client erstellt den Anfrageumschlag `1900-01-01` von Hand und
  sendet ihn über die Methode `exchange` des SDK-Transports.
- **Replikate und Gateway.** Beide Replikate laufen in einer JVM und nutzen gemeinsam den Warenkorb-
  speicher und den Schlüssel, der den Zustand von Anfragen mit mehreren Roundtrips versiegelt. Eine
  Flotte separater Prozesse würde eine Datenbank und einen konfigurierten gemeinsamen Schlüssel benötigen. Das
  Gateway ist Beispielcode und kein Bestandteil des SDK.
- **Nicht getestet.** Anfragen mit mehreren Roundtrips (`input_required`),
  `subscriptions/listen` und Ressourcen werden vom SDK unterstützt, aber in dieser Lektion nicht verwendet,
  daher prüfen die Tests sie nicht.
- **Nicht unterstützt.** Die Tasks-Erweiterung wird von Java SDK 2.2.0 nicht unterstützt
  ([Server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [Client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Dieses Beispiel erhebt keinen Anspruch auf Unterstützung der Erweiterung.
- **API-Stabilität.** Die moderne API kann sich bis zur Version 3.0 in Nebenversionen ändern.
- **Temporäre Verzeichnisse.** Tomcat erstellt leere temporäre Verzeichnisse unter
  `%TEMP%\mcp-for-beginners-17-java`. Du kannst sie nach einem Durchlauf löschen.

## Migrationsunterschiede

Dies sind die Änderungen gegenüber einem Java-Server, der für die Revision vom 2025-11-25 geschrieben wurde.
Quellen: die
[Versionshinweise zu Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md)
und das [Änderungsprotokoll der Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Änderungen an der API innerhalb der 2.x-Reihe findest du in
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API-Auswahl.** Ein Server aus der Zeit der Revision vom 2025-11-25 verwendet die veraltete
  `io.modelcontextprotocol.server.McpServer`. Dieser Server verwendet
  `io.modelcontextprotocol.modern.server.McpServer`. Das Protokoll wird durch die
  Auswahl des Pakets bestimmt; es erfolgt kein automatischer Wechsel.
- **Handshake.** Der Austausch von `initialize` und `notifications/initialized` ist
  entfallen. Der moderne Server weist `initialize` mit einem Fehler wegen einer nicht unterstützten Version zurück.
  Clients rufen `server/discover` auf oder senden direkt eine Anfrage.
- **Funktionen und Version.** Diese wurden einmal pro Verbindung ausgehandelt. Jetzt
  enthält jede Anfrage sie in `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities` und
  `clientInfo`).
- **Sitzungen.** Es gibt keinen Header `Mcp-Session-Id` und keinen sitzungsbezogenen Zustand.
  Der Server sendet keinen Sitzungsheader. Der Zustand wird in vom Server vergebenen Handles gespeichert,
  die an den Aufrufer gebunden sind.
- **HTTP-Header.** Clients senden `Mcp-Method` und `Mcp-Name`, und der Server
  prüft sie anhand des Textkörpers.
- **Kataloge.** Auf dem Server registrierte Spezifikationen werden durch
  selbst implementierte Repositories wie `McpSyncToolRepository` mit Cache-
  Hinweisen ersetzt.
- **Anfragen vom Server an den Client.** Sampling, Elicitation, Roots und Ping werden
  durch Ergebnisse von `input_required` ersetzt. Roots, Sampling und Logging sind
  veraltet.

Die veraltete zustandslose Option (`McpStatelessSyncServer` mit
`HttpServletStatelessServerTransport`) entspricht nicht dem Protokoll vom 2026-07-28. Sie
verwendet weiterhin die Revision vom 2025-11-25 und frühere Revisionen. In den Versionshinweisen zu 2.2.0 steht, dass das moderne
Paket existiert, „um dieses ‚moderne, zustandslose‘ Protokoll von der
‚veralteten, zustandslosen‘ Implementierung zu unterscheiden“. Wenn du Spring AI 2.1.0 verwendest, wähle den
Modus `MODERN` ausdrücklich aus; ein veralteter Standardmodus macht einen Server nicht konform mit
dem Protokoll vom 2026-07-28.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->