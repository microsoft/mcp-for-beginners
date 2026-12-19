# Zustandsloser Kern in TypeScript

Diese Lektion orientiert sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lernen Sie moderne Aushandlung, Metadaten pro Aufruf, explizite Handles und Round-Robin-
Routing. Lesen Sie die [Lektion und den Warnhinweis zur ausschließlich lokalen Identität](../../README.md)
bevor Sie den HTTP-Modus ausführen.

## Voraussetzungen und Einrichtung

Verwenden Sie Node.js 26.14.0 und Python 3.13.17 für den Testrunner mit Standardbibliothek.
In diesem Verzeichnis:

```powershell
npm ci
npm run build
```

Modulare Client/Server//Core-Pakete sind auf 2.4.0 festgelegt, der Node-Adapter auf
2.1.2, Zod auf 4.6.7 und TypeScript auf 6.0.3. Die Mindestversion für die Unterstützung des modularen SDKs
ist 2.0.0; das Beispiel verwendet das neuere Repository-Ziel.

Die `cross-spawn` überschreibt den Upstream-Release-Commit 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, entsprechend der Repository-Konvention
für die gepatchte Abhängigkeit zum Starten von Prozessen unter Windows. npm überprüft die Integrität des
Archivs in der Lockdatei; eine TLS-Umgehung ist nicht erforderlich.

## Ausführen

```powershell
npm run client
```

Der Client prüft einen echten STDIO-Server mit automatischer Aushandlung, die nur moderne Versionen unterstützt.
Erwarten Sie die Erkennung, die beiden Toolnamen und ein Ergebnis mit `guide`.

Für HTTP lassen Sie diesen Server laufen:

```powershell
npm start -- --http
```

In einem anderen Terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Erwarten Sie `guide` im Ergebnis. Die Tests prüfen, ob sich die zurückgegebene Replik unterscheidet
von der bei der Erstellung erzeugten Replik. Beenden Sie den Server mit Ctrl+C.

## Überprüfen

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Erwarten Sie fünf bestandene Tests von `test_protocol.py`, dann einen bestandenen Test von
dem gemeinsamen `test_transcript.py`und zwei aufgeführten Tools. Die Tests starten und beenden
ihre eigenen Server. Die API-Herkunft und die Grenzen der Belege finden Sie in der [Lektion](../../README.md#inspector-and-source-provenance).

## Warum der Server den STDIO-Transport umschließt

Die Spezifikation besagt, dass ein Server **MUSS** eine Anfrage beantworten, deren Protokollversion er
nicht implementiert, mit `UnsupportedProtocolVersionError` (`-32022`), und dass
er jede Anfrage unabhängig akzeptiert oder ablehnt
([Aushandlung der Protokollversion](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
Bei SDK 2.4.0 `serveStdio` wird die Version nur beim Verbindungsaufbau geprüft.
Nach der ersten modernen Anfrage leitet es spätere Anfragen ungeprüft weiter.

`server.ts` leitet deshalb einen kleinen `VersionCheckedStdio` Transport an
`serveStdio`zurück `-32022` für jede Anfrage, die eine nicht unterstützte
Version angibt, und leitet alles andere weiter. Der gemeinsame Transkript-
`unsupported-version` schritt schlägt ohne ihn fehl. Der HTTP-Handler prüft bereits jede
Anfrage, daher benötigt er keinen Wrapper. Die
[TypeScript-Migrationskarte](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
enthält die Details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->