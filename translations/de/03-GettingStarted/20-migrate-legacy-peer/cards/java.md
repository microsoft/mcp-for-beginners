# Java-Migrationskarte

> Diese Lektion richtet sich an die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie diese Karte, um einen Java-MCP-Peer von der Revision 2025-11-25 auf
2026-07-28 umzustellen. Sie behandelt nur die Parität der Kernfunktionen und enthält keine Übungen zu Erweiterungen.

## Bibliothek auswählen

- **Offizielles SDK.** Verwenden Sie MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  Die API vom 2026-07-28 befindet sich in `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) und `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). Die Legacy- `io.modelcontextprotocol.server` und
  `io.modelcontextprotocol.client` Pakete sind unverändert und verwenden weiterhin die
  älteren Revisionen. Das Protokoll wird durch die Wahl des Pakets bestimmt. Siehe die
  [Versionshinweise zu 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  und den
  [modernen Serverleitfaden](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Wählen Sie das moderne Protokoll explizit aus. Ohne die
  Einstellung bleibt ein Server oder eine Verbindung beim Legacy-Protokoll:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Siehe
    [MCP 2026-07-28 („Modern“) Server](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: Setzen Sie `protocol: MODERN` für jeden
    `spring.ai.mcp.client.streamable-http.connections.<name>` Eintrag. Siehe
    [MCP 2026-07-28 („Modern“) Verbindungen](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ist nicht das offizielle MCP-SDK. Die
  [SDK-Liste](https://modelcontextprotocol.io/docs/sdk) führt
  `modelcontextprotocol/java-sdk` für Java auf. Ein LangChain4j-Beispiel belegt keine
  Konformität mit 2026-07-28.

## Zustandsloses Legacy ist nicht das zustandslose Juli-Protokoll

Der zustandslose Legacy-Server des SDK (`McpStatelessSyncServer` mit
`HttpServletStatelessServerTransport`) spricht 2025-11-25 und frühere
Revisionen. Sein Betrieb ohne Sitzungen macht ihn nicht zu einem Server für 2026-07-28.
In den Versionshinweisen zu 2.2.0 steht, dass das neue Protokoll in ein eigenes Paket aufgenommen wurde, „um
dieses ‚moderne, zustandslose‘ Protokoll von der ‚zustandslosen Legacy‘-
Implementierung zu unterscheiden“.

## Was sich ändert

- Es gibt keinen `initialize` Handshake. Der moderne Server weist `initialize`
  mit einem Fehler wegen nicht unterstützter Version zurück. Clients rufen `server/discover`auf oder senden direkt eine
  Anfrage.
- Jede Anfrage enthält die Protokollversion, Client-Funktionen und Client-
  Informationen in `_meta`. Bei fehlender Hülle wird Invalid Params (`-32602`)zurückgegeben, und eine
  nicht unterstützte Version führt zu `-32022`.
- Es gibt keinen `Mcp-Session-Id` Header. Der Zustand wird in vom Server ausgegebenen Handles gespeichert,
  die an den Aufrufer gebunden sind.
- HTTP-Clients senden `Mcp-Method` und `Mcp-Name`, und der Server prüft sie
  anhand des Bodys (`-32020` bei Abweichung).
- Vom Server initiierte Anfragen werden durch Anfragen mit mehreren Roundtrips ersetzt: Der
  Server gibt ein Ergebnis mit `resultType: "input_required"`zurück. Roots,
  Sampling und Logging sind
  [veraltet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Siehe das
  [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Stufen und Erweiterungen

Java ist Tier 2 in der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk).
Die [SDK-Stufenseite](https://modelcontextprotocol.io/community/sdk-tiers) besagt
Tier-2-SDKs „werden aktiv gepflegt und arbeiten auf vollständige Unterstützung der Spezifikation hin“. Eine Stufe garantiert niemals Unterstützung von Erweiterungen: Auf derselben Seite steht,
dass Protokollerweiterungen wie Tasks „für keine Stufe erforderlich sind“. Das Java-SDK
2.2.0 führt Tasks unter „Noch nicht unterstützt“ für den
Server
[auf und nennt „Erweiterungen einschließlich Tasks“ für den](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
Client
[auf.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Behaupten Sie aufgrund dieser Karte nicht, dass Java Erweiterungen unterstützt.

## Paritätsprüfung ausführen

Die Java-Portierung der
[zustandslosen Kernlektion](../../17-stateless-core/solution/java/README.md) führt
dieselben sprachneutralen Tests aus wie die Python-, TypeScript- und C-# Lösungen.
Verwenden Sie Temurin JDK 25.0.5.1+2, Maven 3.9.x und Python 3.13.17. Führen Sie Folgendes aus
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Erwartet:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolltest:** `Ran 5 tests` und `OK`.
- **Transkript-Test:** `Ran 1 test` und `OK`. Der Test spielt alle neun Schritte
  des gemeinsamen Wire-Transkripts erneut ab.

Diese Prüfungen decken Discovery, die Hülle und Versionsfehler pro Anfrage,
Cache-Hinweise mit fester Werkzeugreihenfolge sowie ein an den Aufrufer gebundenes Handle über
zwei Replikate hinweg ab. Sie decken keine Anfragen mit mehreren Roundtrips,
`subscriptions/listen`, Ressourcen oder Erweiterungen ab.

## Übung mit altem Peer ausführen

Die [Java-Übung mit altem Peer](../solution/java/README.md) verbindet die modernen und Legacy-Clients von SDK 2.2.0 mit denselben eingefrorenen Python-Peers wie die Python-
Lösung und prüft den Wire-Datenverkehr. Verwenden Sie dasselbe JDK und Maven sowie Python 3.10 oder
höher als
Verwenden Sie als `python`Führen Sie Folgendes aus
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Erwartet `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Die Tests
haben Folgendes zu SDK 2.2.0 festgestellt:

- **Es gibt keinen automatischen Fallback.** Der moderne Client sendet niemals
  `initialize`, und der Legacy-Client sendet es immer. Die Wahl des Pakets ist die
  Wahl der Ära, daher greift die Lösung nur dann zurück, wenn Sie dies ausdrücklich aktivieren.
- **Der moderne Client prüft nicht selbstständig.** Rufen Sie zuerst `discover()` auf.
  Ohne diesen Aufruf ist eine `tools/call` an einen Peer von 2025-11-25 erfolgreich und verursacht keinen Fehler,
  weil der Client ein fehlendes `resultType` als vollständig behandelt. Nur eine Trace-
  Prüfung erkennt das.
- **Der moderne Client validiert `structuredContent`** nicht anhand des
  `outputSchema`. Die Lösung validiert mit dem
  `JsonSchemaValidator`des SDK. Der Legacy-Client validiert nur, wenn Sie
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 und 403 werden als `McpHttpStatusException`** mit Status,
  Headern und Body geliefert, sodass die `WWW-Authenticate` Challenge erhalten bleibt. Die
  Lösung sendet danach niemals `initialize` .


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->