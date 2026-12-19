# Einen Katalog in TypeScript zwischenspeichern

> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese Portierung der [Cache-Lektion](../README.md) stellt denselben Katalog mit
dem TypeScript-SDK bereit. In den Tests werden die Anfragen gezählt, die den Server in jedem
Szenario aus der
[Tabelle zur Anzahl der Abrufe](../README.md#count-the-requests-that-reach-the-server),
erreichen; schließen Sie also zuerst die Python-Lektion ab.

## Voraussetzungen und Einrichtung

Verwenden Sie Node.js 26.14.0. In diesem Verzeichnis:

```powershell
npm ci
npm run build
```

Die modularen Client-, Server- und Core-Pakete sind auf 2.4.0 festgelegt, Zod auf
4.6.7, `@types/node` 26.0.0 und TypeScript auf 6.0.3.

Die `cross-spawn` legt den Upstream-Release-Commit 7.1.1 fest
`f408280b07671b1c24d22c7282259016da80403a`, gemäß der Repository-Konvention
für die gepatchte Windows-Abhängigkeit zum Starten von Prozessen. npm überprüft die
Archivintegrität der Lockdatei; eine TLS-Umgehung ist nicht erforderlich.

## Ausführen

```powershell
npm run client
```

Der Client startet den Server über stdio und gibt aus, was jeder Lesevorgang zurückgegeben hat.
Wie in der Python-Lektion bedeutet eine wiederholte Antwortnummer, dass der Client
den Lesevorgang aus seinem Cache bedient hat:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Die tatsächliche Ausgabe erstreckt sich über mehr Zeilen. Jeder Bericht-Lesevorgang umfasst zwei
Anfragen: einen `input_required` Durchlauf und anschließend einen Retry, der die Antwort enthält.
Beide werden nicht zwischengespeichert, daher überspringen die Nummern Werte.

`npm start` stellt denselben Katalog über stdio für jeden MCP-Client bereit.

## Die Dateien verstehen

| Datei | Funktion |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Der Katalogserver, ein `RequestLog` aller Anfragen, die ihn erreichen, sowie ein prozessinterner Streamable-HTTP-Endpunkt hinter Fixture-Bearer-Tokens. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` für einen Autorisierungskontext, `createCatalogClient()`, und `readWithInput()` für MRTR-Durchläufe. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) und [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Die obige stdio-Demo. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ein Test pro Abrufzählszenario. |

Der Server verwendet den Low-Level `Server` weil der Katalog seine eigenen
Seiten steuert. Er setzt den Listen-Hinweis serverweit mit `cacheHints` und gibt
`ttlMs` und `cacheScope` bei jedem Lesevorgang zurück, wie der Python-Server.

`createCatalogClient()` legt `2026-07-28`fest, übergibt `cachePartition` und einen
optionalen gemeinsamen `responseCacheStore`und deaktiviert die automatische MRTR-Erfüllung.
Im nächsten Abschnitt wird erklärt, warum.

## So funktioniert das Caching im TypeScript-Client

Der TypeScript-Client verwendet standardmäßig Caching mit einem privaten In-Memory-Speicher pro
Client. Er unterscheidet sich vom Python-Client auf eine Weise, die in den Tests sichtbar wird:

| Verhalten | Python `mcp` 2.3.0 | TypeScript-Client 2.4.0 |
| --- | --- | --- |
| Liste ohne Cursor | Speichert nur die erste Seite zwischen. | Durchläuft alle Seiten und speichert ein aggregiertes Ergebnis unter den Hinweisen der ersten Seite. Eine Liste ohne Cache sendet hier zwei Anfragen. |
| Liste mit Cursor, einschließlich `""` | Erreicht immer den Server. Ein `-32602` Fehler entfernt die zwischengespeicherte erste Seite. | Erreicht immer den Server. Ein `-32602` Fehler entfernt nichts, daher übergibt das Lab `cacheMode: 'refresh'` um von vorn zu beginnen. |
| Private Partition | `CacheConfig(partition=...)` | Die `cachePartition` Option. |
| Uhr | `CacheConfig(clock=...)` | `Date.now`, die beim Erstellen des Clients gelesen wird. Die Tests simulieren zuerst `Date` die erste Seite. |
| Listenänderung oder Ressourcenaktualisierung in einem `subscriptions/listen` Stream | Das SDK entfernt den Eintrag automatisch. | Das SDK entfernt den Eintrag automatisch. |
| Ein Ergebnis, das über `input_required`oder einen vorab gestarteten Retry erreicht wird, | wird nie zwischengespeichert. | `readResource()` speichert das Endergebnis eines automatisch erfüllten Austauschs, allein nach URI indiziert, und bedient damit einen späteren vorab gestarteten Retry. |

Die Spezifikation besagt, dass Ergebnisse eines Retrys, der `inputResponses` oder
`requestState` **MUST NOT** enthält, nicht zwischengespeichert werden dürfen. Außerdem besagt sie, dass Clients **MUST NOT** eine zwischengespeicherte Antwort für eine Anfrage bereitstellen dürfen, deren Methode oder Parameter von der
Anfrage abweichen, durch die sie erzeugt wurde. Die letzte Zeile verletzt beide Regeln. Der Canary-Test
beweist es: Ein vorab gestarteter
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` Retry erhält den zwischengespeicherten `json` Bericht. `csv` So legt der Lab-Client

fest. Anschließend `inputRequired: { autoFulfill: false }`ein
`readResource()` Ergebnis mit `input_required` ab und
`UNSUPPORTED_RESULT_TYPE`führt jeden Durchlauf über `readWithInput()` aus, das den Antwort-Cache weder liest noch beschreibt. Wenn der
`client.request()`Canary nach einem SDK-Upgrade fehlschlägt, lesen Sie die Versionshinweise, bevor
Sie diese Schutzmaßnahme entfernen.
Die Spezifikation beschreibt jede Seite als unabhängig zwischenspeicherbare Antwort.

Das aggregierte Ergebnis ist eine Designentscheidung des SDK; es bleibt hier sicher, weil der
Server für jede Seite denselben
anwendet, wie es die Spezifikation `cacheScope` vorschreibt.
Überprüfen

## Erwarten Sie

```powershell
npm test
```

und `pass 8` . Die Tests führen den Server prozessintern über `fail 0`Streamable HTTP mit einem benutzerdefinierten
aus, sodass kein Port geöffnet wird. Die `fetch`Fixture-Tokens
und `Bearer local-alice` dienen als `Bearer local-bob` validierte Anmeldedaten; sie stellen keine echte Authentifizierung dar.
Machen Sie zur Übung

zu einer konstanten Rückgabe und führen Sie die `cachePartition()` Tests erneut aus. Der Test zum Wechsel des Aufrufers schlägt fehl, weil Bob Alices
zwischengespeichertes Profil erhält:
Stellen Sie den Hash wieder her, bevor Sie fortfahren.

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Herkunft der Quellen

## und

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` im veröffentlichten
  `ClientResponseCache` Paket. `dist` und
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` Caching-Spezifikation `acceptedContent()`.
- [und](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  Paginierungsspezifikation [und](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->