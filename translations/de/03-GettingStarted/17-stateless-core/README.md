# Zustandslose Anfragen und explizite Handles

Diese Lektion richtet sich nach der [MCP-Spezifikation vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erstellen Sie einen Warenkorb auf Server A und fügen Sie dann ein Dokument auf Server B hinzu. Ein einfacher
Round-Robin-Gateway wechselt Anfragen ab, ohne Sticky Routing. Der Warenkorb ist
Anwendungsdaten und keine Protokollsitzung.

## Lernziele

- Einen Server über STDIO entdecken und eine unterstützte Protokollrevision auswählen.
- Unabhängige Anfragemetadaten und passende HTTP-Routing-Header senden.
- Ein vom Server ausgestelltes Handle zwischen Aufrufen übergeben und jede Verwendung autorisieren.
- Roots durch ein allowlist-basiertes Dokumentargument ersetzen.
- `resultType`, private Cache-Hinweise und Versionsfehler im übertragenen Datenverkehr beobachten.

## Voraussetzungen

Schließen Sie [Ihren ersten Server](../01-first-server/README.md) und
[Ihren ersten Client](../02-client/README.md) ab. Wählen Sie eine lokale Implementierung:

| Sprache | Laufzeitumgebung | Festgelegte SDK-Version | Anweisungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulare Pakete 2.4.0; Node-Adapter 2.1.2 | [TypeScript-Lösung](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` und ASP.NET-Core-Integration 2.4.1 | [C#-Lösung](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderne API) | [Java-Lösung](solution/java/README.md) |
| Rust | Rust 1.100.1, Edition 2024 | `rmcp` 3.12.1 | [Rust-Lösung](solution/rust/README.md) |

Cloud-Ressourcen, Modell-API oder private Zugangsdaten sind nicht erforderlich. Die ersten
stabilen SDK-Versionen mit Unterstützung sind in der
[Tabelle der Mindestversionen](../../working/mcp-2026-07-28-migration.md#sdk-support) dokumentiert.
Diese Beispiele legen die neueren Repository-Zielversionen fest, statt auf diese
Mindestversionen zurückzustufen. Alle fünf Server bestehen dieselben `test_protocol.py`- und
`test_transcript.py`-Prüfungen auf Protokollebene. Die Java- und Rust-Portierungen decken nur den zentralen
Austausch ab: Discovery, `_meta` pro Anfrage, `-32022`, geordnete `tools/list`
und das Warenkorb-Handle. In ihren READMEs ist aufgeführt, was nicht abgedeckt wird.

## Übung ausführen

Folgen Sie im Ordner der gewählten Lösung den Einrichtungsschritten. Führen Sie zuerst den Client aus:
Er startet einen echten STDIO-Server und prüft die Discovery, statt anzunehmen, dass eine
Paketversion die Kompatibilität belegt. Im HTTP-Modus starten Sie den Server in einem Terminal
und führen den Client in einem anderen mit `--url http://127.0.0.1:8017/mcp` aus.

Das HTTP-Programm startet zwei unabhängige MCP-Listener und ein Gateway in einem
Prozess. Beide Listener verwenden gemeinsam einen begrenzten Anwendungsspeicher. Die Ausgabe:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Der Client erstellt einen Warenkorb und übergibt dessen unvorhersehbares `basket_id` an
`add_document` mit `document: "guide"`. Die Ausgabe enthält `guide`; Python gibt außerdem
`Created on A; continued on B` aus (die Reihenfolge kann umgekehrt sein).
Die Protokolltests stellen sicher, dass Erstellung und Fortsetzung in jeder Sprache
unterschiedliche Replikate erreichen.

Jede HTTP-Anfrage enthält `Mcp-Method`, `MCP-Protocol-Version` und für
`tools/call` auch `Mcp-Name`. Das Gateway leitet diese Header unverändert weiter; das SDK prüft
sie anhand des JSON-RPC-Umschlags. Metadaten mit Protokollversion, Clientfunktionen
und Clientinformationen sind bei **jedem** Aufruf enthalten.

## Wichtige Grenzen

> [!WARNING]
> Die öffentlichen Zeichenfolgen `Bearer local-alice` und `Bearer local-bob` sind
> Identitäten zu Lehrzwecken, keine Authentifizierung für den Produktionseinsatz. Jeder lokale Benutzer, der sie kennt, kann
> sich als eine der beiden Identitäten ausgeben. Alle Listener binden an die Loopback-Adresse, schränken Host ein
> und akzeptieren nur `http`-Origin-Header für `localhost` oder `127.0.0.1`.
> Leere, fehlerhafte und sonstige Origins werden abgelehnt. Legen Sie diese Endpunkte nicht offen und tunneln Sie sie nicht.


Die Prozessgrenze von STDIO stellt die feste Identität `local-process` bereit.
Weder `clientInfo` noch ein Tool-Argument legt eine Identität fest. Ein unbekannter
HTTP-Zugangsschlüssel zu Lehrzwecken wird vor dem SDK-Handler abgelehnt.

Ein Warenkorb gehört der Person, die ihn erstellt hat, läuft nach fünf Minuten ab und enthält nur
Dokumentenschlüssel aus der Allowlist. Eine andere Identität kann ihn nicht verwenden. Betrachten Sie
`basket_id` als Abholschein, nicht als Schlüssel zum Warenkorb einer anderen Person: Er teilt
dem Server mit, welchen Warenkorb Sie meinen, beweist aber nicht, dass Sie ihn verwenden dürfen. Der
Server prüft bei jedem Aufruf, ob die Identität des Aufrufers mit der des Warenkorbinhabers übereinstimmt.
`../private.txt`
ist kein zu öffnender Pfad, sondern ein unbekannter Schlüssel. Wiederholtes Hinzufügen erzeugt keine
Duplikate. Der Speicher enthält höchstens 100 aktive Warenkörbe und wird beim Neustart gelöscht.

Dies ist **kein** Beispiel für verteilte Persistenz: Separate Prozesse würden
eine gemeinsame Datenbank mit atomarer Autorisierung und Aktualisierung benötigen. Das Erstellen eines Handles
ist nicht idempotent; wiederholen Sie es nach einer unklaren Antwort nicht blind.

## Kompatibilität, Caching und Fehler beobachten

Normale Ergebnisse enthalten `resultType: "complete"`. Discovery-/List-Ergebnisse stellen
SDK-Cache-Hinweise bereit; in dieser Übung sind Tool-Listen auf `ttlMs: 0`,
`cacheScope: "private"` festgelegt. Sie implementiert keinen Cache und beansprucht keine Isolation bei Cache-Treffern.
Geben Sie niemals aufruferspezifische zwischengespeicherte Daten weiter, nur weil der Methodenname
übereinstimmt.

Die Tests senden in einem frischen STDIO-Prozess eine nicht unterstützte Revision und erwarten
`-32022`. Anschließend zeigen sie eine gültige HTTP-Anfrage nach einer Versionsablehnung.
Der Python-Client demonstriert diese schreibgeschützte Wiederherstellung zusätzlich direkt.
TypeScript erlaubt bei der automatischen Aushandlung nur `2026-07-28`; C# legt diese Revision fest.
Keine Implementierung wechselt stillschweigend zu einem älteren Handshake.

Dieselben Tests prüfen die stabile Tool-Reihenfolge, fehlende Metadaten (`-32602`),
nicht übereinstimmende benannte Header (`-32020`), private Eigentümerschaft, nicht erlaubte Dokumentenschlüssel,
wiederholtes Hinzufügen und die HTTP-Metadaten der tatsächlichen SDK-Clients. Ein
transparenter Test-Recorder leitet Anfragen an die echten SDK-Server weiter; er
ersetzt keinen MCP-Mockserver. Separate segmentierte Anfragen laufen direkt
über das Gateway und umgehen den Recorder. Beim Puffern einer Anfrage entfernt das TypeScript-
Gateway die eingehenden Framing-Header, damit `fetch` den nächsten Hop korrekt einrahmt.

## Inspector und Herkunft des Quellcodes

Verwenden Sie die Inspector-2.17.0-Befehle im README der jeweiligen Sprache. Wählen Sie ausdrücklich den modernen Modus:
Standardmäßig verwendet Inspector den Legacy-Modus. `tools/list` sollte
`create_basket` und `add_document` anzeigen; `tools/call create_basket` gibt ein Handle zurück.
Ein Inspector-Befehl startet einen neuen STDIO-Prozess, daher bleibt ein Handle nicht
zwischen separaten CLI-Aufrufen erhalten. Verwenden Sie für diesen Ablauf den SDK-Client oder die Tests.

Quellen für die zugrunde liegenden APIs:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` und
  `src/mcp/server/mcpserver/server.py`
  ([Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([Quellcode](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([Quellcode](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Siehe die [Versionsregeln](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
und das [Register veralteter Funktionen](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Aufgezeichnete Durchläufe und Einschränkungen finden Sie im [Migrationsbericht](../../working/mcp-2026-07-28-migration.md).

## Wie geht es weiter?

Fahren Sie mit [Benutzereingaben über mehrere Rundreisen](../18-multi-round-trip/README.md) fort,
kehren Sie zum [Lernpfad des Moduls](../README.md#your-learning-path) zurück oder informieren Sie sich über
[Clients für direkte Anbieter](../03-llm-client/README.md) zur Modellintegration.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->