# Gateway-Richtlinie in TypeScript

> Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Diese Portierung der [Python-Fixture](../python/README.md) nutzt das modulare
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` und
`@modelcontextprotocol/server`). Sie enthält nur Tests und keine Anleitung
Lesen Sie die [Lektionsübersicht](../../README.md) zuerst.

## Voraussetzungen und Einrichtung

Verwenden Sie Node.js 26.14.0. In diesem Verzeichnis:

```powershell
npm ci
```

`npm ci` installiert die exakten Versionen in `package-lock.json`. Die SDK-Pakete
sind auf Version 2.4.0 festgelegt. Das Lab verwendet außerdem `jose` zum Signieren und Verifizieren von Labortokens
und `zod` für Tool-Eingabeschemas.

## Überprüfung

```powershell
npm test
npm run build
```

Erwarten Sie 27 bestandene Tests: Die Zusammenfassung zeigt `tests 27`, `pass 27`, und
`fail 0`. `npm run build`
prüft die Quellen und Tests im strikten Modus auf Typfehler und schreibt `dist/`.

Die Tests laufen offline. Nur das Gateway lauscht an einem Loopback-Port, dessen Portnummer das
Betriebssystem festlegt. Das Gateway ruft den MCP-Server und den Provider-Stub
im selben Prozess auf, daher gibt es an diesem Port keinen separaten Server- oder Provider-Listener.

| Testgruppe | Kriterium |
| --- | --- |
| „Routing-Header müssen mit dem Body übereinstimmen“ | `Mcp-Method`, `Mcp-Name`, und die Protokollversion muss mit dem Body übereinstimmen; `tools/list` ohne `Mcp-Name` wird bestanden. |
| „Mcp-Param-Region entspricht dem annotierten Regionsargument“ | Der SDK-Client spiegelt `Region`wider; ungültige Annotationen sowie Header-/Body-Abweichungen werden zurückgewiesen. |
| „Autorisierung stammt vom Token, niemals von Headern“ | Fehler bei Aussteller, Zielgruppe und Ablaufzeit (401) sind von Scope-Fehlern getrennt (403); die Identität stammt ausschließlich aus dem Token. |
| „Autorisierung mit zusätzlicher Bestätigung“ | Challenge, Zustimmung, Vereinigung der Scopes, ein Wiederholungsversuch, Ablehnung, begrenzte Wiederholungsversuche und RFC 9207 `iss`. |
| „W3C-Trace-Kontext wird über den MCP-Hop übertragen“ | Gleiche Trace-ID, neue Span-IDs, beibehaltene `tracestate`und verworfene vertrauliche Baggage-Daten. |
| „Eine verworfene Antwort wird ohne zweiten Seiteneffekt erneut angefordert“ | Eine neue Request-ID mit demselben Operationsschlüssel erstellt genau eine Buchung. |

Die Tabelle [Verhalten überprüfen](../../README.md#verify-the-behavior) der Lektion
ordnet jeden Testnamen seinem Kriterium zu.

## Dateien

| Datei | Inhalt |
| --- | --- |
| `src/gateway.ts` | Das Policy-Gateway, `startStack()`und der Fehler für verworfene Antworten. |
| `src/mcpParams.ts` | `x-mcp-header` Scan, `Mcp-Param-*` Kodierung und Header-/Body-Validierung. |
| `src/server.ts` | `McpServer` mit `get_forecast` und `book_slot`, die Idempotenz `BookingStore`und `ProviderStub`. |
| `src/client.ts` | `HostClient`: Header-Spiegelung, begrenzte zusätzliche Autorisierung, Trace-Kontext und sichere Wiederholungsversuche. |
| `src/tokens.ts` | Der Lab-Issuer: HS256-Token, Scope-Hierarchie, Zustimmung und Codeaustausch mit `iss`. |
| `src/tracing.ts` | W3C `traceparent` Parsing, Baggage-Filterung und ein In-Memory-Span-Protokoll. |
| `test/gateway.test.ts` | 27 `node:test` Tests, ausgeführt mit `tsx`. |

## Unterschiede zur Python-Fixture

- Das TypeScript SDK 2.4.0 protokolliert bei einer ungültigen `x-mcp-header`
  Annotation eine Warnung und registriert das Tool trotzdem. Python löst `InvalidSignature`.
  Daher `src/mcpParams.ts` die Annotationen selbst und das Gateway verwendet diesen
  Scan.
- Das SDK behandelt seine Prüfungen der Routing-Header intern, daher `src/gateway.ts` prüft
  `Mcp-Method`, `Mcp-Name`und die Protokollversion selbst.
- Nur die Python-Tests decken die `resources/read` URI-Prüfung, die `Origin`
  Ablehnungen von GET-Anfragen und anderen Methoden sowie die Demonstration der Doppelbuchung mit einem neuen Schlüssel ab. Das
  TypeScript-Gateway weist außerdem `Origin` Header und Nicht-POST-Anfragen zurück, aber
  kein TypeScript-Test prüft diese Pfade.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->