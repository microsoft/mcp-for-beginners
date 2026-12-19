# Zustandslose Anfragen und explizite Handles

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erstelle einen Warenkorb auf Server A und füge dann ein Dokument auf Server B hinzu. Ein einfacher
Round-Robin-Gateway wechselt zwischen Anfragen, ohne Sticky Routing. Der Warenkorb ist
Anwendungsdaten, keine Protokollsitzung.

## Lernziele

- Ermittle einen Server über STDIO und wähle eine unterstützte Protokollrevision aus.
- Sende unabhängige Anfragemetadaten und passende HTTP-Routing-Header.
- Übergebe ein vom Server erstelltes Handle zwischen Aufrufen und autorisiere jede Verwendung.
- Ersetze Roots durch ein Dokumentargument aus einer Zulassungsliste.
- Beobachte `resultType`, private Cache-Hinweise und Versionsfehler auf dem Übertragungsweg.

## Voraussetzungen

Schließe [deinen ersten Server](../01-first-server/README.md) und
[deinen ersten Client](../02-client/README.md)ab. Wähle eine lokale Implementierung aus:

| Sprache | Laufzeitumgebung | Festgelegte SDK-Version | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulare Pakete 2.4.0; Node-Adapter 2.1.2 | [TypeScript-Lösung](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` und ASP.NET Core-Integration 2.4.1 | [C# Lösung](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderne API) | [Java-Lösung](solution/java/README.md) |
| Rust | Rust 1.100.1, Edition 2024 | `rmcp` 3.12.1 | [Rust-Lösung](solution/rust/README.md) |

Es sind keine Cloud-Ressourcen, Modell-API oder privaten Zugangsdaten erforderlich. Die ersten
stabilen SDK-Versionen mit Unterstützung sind in der
[Tabelle der Mindestversionen](../../working/mcp-2026-07-28-migration.md#sdk-support).
dokumentiert. Diese Beispiele legen die neueren Repository-Zielversionen fest, statt auf diese Mindestversionen
zurückzugehen. Alle fünf Server bestehen dieselben `test_protocol.py` und
`test_transcript.py` Wire-Tests. Die Java- und Rust-Ports decken nur den Kern
des Austauschs ab: Discovery, pro Anfrage `_meta`, `-32022`, geordnete `tools/list`,
und das Warenkorb-Handle. In den READMEs steht, was nicht abgedeckt wird.

## Die Übung ausführen

Befolge im Ordner der gewählten Lösung die Einrichtungsanweisungen. Führe zuerst den Client aus:
Er startet einen echten STDIO-Server und prüft die Discovery, statt anzunehmen, dass eine
festgelegte Paketversion die Kompatibilität beweist. Im HTTP-Modus startest du den Server in einem Terminal
und führst den Client mit `--url http://127.0.0.1:8017/mcp` in einem anderen aus.

Das HTTP-Programm startet zwei unabhängige MCP-Listener und ein Gateway in einem
Prozess. Beide Listener verwenden denselben begrenzten Anwendungsspeicher. Es wird Folgendes ausgegeben:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Der Client erstellt einen Warenkorb und übergibt dessen nicht vorhersehbares `basket_id` an
`add_document` mit `document: "guide"`. Die Ausgabe enthält `guide`; Python gibt außerdem
aus `Created on A; continued on B` (die Reihenfolge kann umgekehrt werden).
Die Protokolltests bestätigen, dass Erstellung und Fortsetzung in jeder Sprache unterschiedliche
Replikate erreichen.

Jede HTTP-Anfrage enthält `Mcp-Method`, `MCP-Protocol-Version`, und für
`tools/call`, `Mcp-Name`. Das Gateway erhält diese Header; das SDK prüft
sie anhand des JSON-RPC-Umschlags. Die Metadaten enthalten die Protokollversion, Client-Funktionen
und Clientinformationen bei **jedem** Aufruf.

## Wichtige Grenzen

> [!WARNING]
> Die öffentlichen Zeichenfolgen `Bearer local-alice` und `Bearer local-bob` sind Lehrbeispiele für Identitäten, keine Authentifizierung für den Produktiveinsatz.
> Jeder lokale Benutzer, der sie kennt, kann sich als eine der beiden Identitäten
> ausgeben. Alle Listener binden an Loopback, schränken den Host ein
> und akzeptieren nur `http` Origin-Header für `localhost` oder `127.0.0.1`.
> Leere, fehlerhafte und andere Origins werden abgelehnt. Lege diese Endpunkte nicht offen und leite sie nicht weiter.
> diese Endpunkte.

Die STDIO-Prozessgrenze stellt die feste Identität bereit `local-process`.
Weder `clientInfo` noch ein Toolargument legt eine Identität fest. Ein unbekannter
HTTP-Lehrzugang wird vor dem SDK-Handler abgelehnt.

Ein Warenkorb gehört seinem Ersteller, läuft nach fünf Minuten ab und enthält nur
Dokumentschlüssel aus der Zulassungsliste. Eine andere Identität kann ihn nicht verwenden. Betrachte
`basket_id` als Anspruchsticket, nicht als Schlüssel zu einem fremden Warenkorb: Es teilt
dem Server mit, welchen Warenkorb du meinst, beweist aber nicht, dass du ihn verwenden darfst. Der
Server prüft bei jedem Aufruf, ob die Identität des Aufrufers mit dem Eigentümer des Warenkorbs übereinstimmt.
`../private.txt`
ist kein zu öffnender Pfad, sondern ein unbekannter Schlüssel. Wiederholtes Hinzufügen erzeugt keine
Duplikate. Der Speicher enthält höchstens 100 aktive Warenkörbe und wird beim Neustart geleert.

Dies ist **kein** Beispiel für verteilte Persistenz: Separate Prozesse würden
eine gemeinsame Datenbank mit atomarer Autorisierung und Aktualisierung benötigen. Die Erstellung eines Handles
ist nicht idempotent; wiederhole sie nicht blind nach einer unklaren Antwort.

## Kompatibilität, Caching und Fehler untersuchen

Normale Ergebnisse enthalten `resultType: "complete"`. Die Discovery/Listenergebnisse machen
SDK-Cache-Hinweise sichtbar; in dieser Übung bleiben die Tool-Listen bei `ttlMs: 0`,
`cacheScope: "private"`. Sie implementiert keinen Cache und erhebt keinen Anspruch auf Cache-Treffer-
Isolation. Teile niemals aufruferspezifische zwischengespeicherte Daten, nur weil der Methodenname
übereinstimmt.

Die Tests senden in einem neuen STDIO-Prozess eine nicht unterstützte Revision und erwarten
`-32022`, und demonstrieren anschließend eine gültige HTTP-Anfrage nach einer Versionsablehnung.
Der Python-Client demonstriert diese schreibgeschützte Wiederherstellung zusätzlich direkt.
Die automatische Aushandlung in TypeScript lässt nur `2026-07-28`zu; C# legt diese Revision fest.
Nichts fällt stillschweigend auf einen älteren Handshake zurück.

Dieselben Tests prüfen eine stabile Tool-Reihenfolge, fehlende Metadaten (`-32602`),
und nicht übereinstimmende benannte Header (`-32020`), private Eigentümerschaft, unzulässige Dokumentschlüssel
und wiederholte Hinzufügungen sowie die HTTP-Metadaten der tatsächlichen SDK-Clients. Ein
transparenter Test-Recorder leitet Anfragen an die echten SDK-Server weiter; er
ersetzt keinen MCP-Mock-Server. Separate segmentierte Anfragen gehen ohne Recorder direkt
durch das Gateway. Beim Puffern einer Anfrage entfernt das TypeScript-
Gateway die eingehenden Framing-Header, damit `fetch` den nächsten Hop einrahmt.

## Inspector und Herkunft der Quellen

Verwende die Inspector-2.18.0-Befehle in der README der jeweiligen Sprache. Wähle den modernen Modus
explizit aus: Inspector verwendet standardmäßig den Legacy-Modus. `tools/list` sollte
`create_basket` anzeigen und `add_document`; `tools/call create_basket` ein Handle zurückgeben.
Ein Inspector-Befehl startet einen neuen STDIO-Prozess, daher bleibt ein Handle nicht
zwischen separaten CLI-Aufrufen erhalten. Verwende für diesen Ablauf den SDK-Client oder die Tests.

API-Quellen als Grundlage:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` und
  `src/mcp/server/mcpserver/server.py`
  ([Versionshinweise](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([Quellcode](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([Quellcode](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Siehe die [Regeln zur Versionierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
und das [Register veralteter Funktionen](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Aufgezeichnete Durchläufe und Einschränkungen findest du im [Migrationsbericht](../../working/mcp-2026-07-28-migration.md).

## Wie geht es weiter?

Fahre fort mit [Benutzereingaben über mehrere Gesprächsrunden](../18-multi-round-trip/README.md),
kehre zum [Lernpfad des Moduls](../README.md#your-learning-path)zurück oder beschäftige dich mit
[direkten Provider-Clients](../03-llm-client/README.md) zur Modellintegration.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->