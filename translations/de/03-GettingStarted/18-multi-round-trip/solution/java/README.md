# URL-Modus-Elicitation-Client in Java

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist eine Java-Portierung von `url_client.py`, dem Client aus der Lektion zum
[URL-Modus-Lab](../../README.md#run-the-url-mode-lab). Er verwendet ausschließlich die moderne
API (`io.modelcontextprotocol.modern`) des offiziellen
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
und kommuniziert mit dem Python `url_server.py`. Für dieses Lab gibt es keinen Java-Server.

Der Client zeigt den Servernamen, die vollständige URL und den Zielhost an und
fragt nach, bevor er irgendetwas öffnet. Er sendet niemals eine Anfrage an die URL selbst und
erfährt das Ergebnis erst, indem er den ursprünglichen Aufruf wiederholt `tools/call`.

## Voraussetzungen

- Temurin JDK 25 (getestet mit 25.0.5.1+2) und Maven 3.9.x.
- Die [Python-Lösung](../python/README.md) Umgebung, in der
  `url_server.py` und die Paritätsprüfung ausgeführt werden.

## Erstellen und testen

In `solution/java`:

```powershell
mvn -B -ntp verify
```

Erwarte `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` und
`BUILD SUCCESS`. Der Build schreibt `target/url-client.jar`.

## Ausführen

Über STDIO startet der Client `../python/url_server.py` mit `python` aus
deiner `PATH`. Aktiviere die Python-Umgebung und führe dann in `solution/java`:

```powershell
java -jar target/url-client.jar
```

Füge `--python <path>` hinzu, um einen anderen Interpreter zu verwenden, `--no-browser` um die
URL statt eines Browsers auszugeben oder `--city` um die Stadt zu ändern.

Gib `open`ein. Dein Standardbrowser öffnet die Seite. Melde dich als `local-process`,
an, gib einen erfundenen Schlüssel wie `demo-key-12345`ein und wähle **Verbinden**. Kehre zurück zu
dem Terminal und drücke die Eingabetaste.

Für HTTP starte den Server in `solution/python` bei aktivierter Umgebung:

```powershell
python -W error url_server.py --http
```

Dann, in einem anderen Terminal in `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Der Client sendet `Bearer local-alice`, also melde dich auf der Seite als `local-alice`.
Dieser Durchlauf verwendete `--no-browser`, und die Eingabetaste wurde einmal gedrückt, bevor der Browser-
Schritt abgeschlossen war. Port und Link-ID unterscheiden sich bei jedem Durchlauf:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Starte den Server neu, führe den Client erneut aus und gib `decline` ein, um einen eindeutigen
Fehlschlag zu sehen:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Parität mit dem Python-Client überprüfen

Aktiviere die Python-Umgebung und führe in `solution/java`nach dem Build Folgendes aus:

```powershell
python -W error parity_check.py
```

Erwarte `Ran 6 tests` und `OK`. Jedes Szenario startet eine neue `url_server.py`,
weil sich der Server einen verbundenen Schlüssel merkt. Das Skript gibt die Antworten der Person ein und agiert als Browser: Es lädt die Seite und sendet dann das Formular mit
den Antworten der Person und agiert als Browser: Es lädt die Seite und sendet dann das Formular mit
dem eigenen `Origin`. Es wird kein echter Browser geöffnet. Die Tests belegen:

- `test_http_open_connect_and_retry`: Sobald Ports und Link-IDs maskiert sind, sind die
  Java- und Python-Transkripte identisch. Beide zeigen die Zustimmung, einen vorzeitigen
  erneuten Versuch, den Browser-Schritt und anschließend `complete:`.
- `test_http_decline`: identische Transkripte, die mit `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identische Transkripte; eine
  unbekannte Antwort bricht ab und öffnet niemals den Browser.
- `test_stdio_open_connect_and_retry`: identische Transkripte über STDIO, mit
  der `local-process` Anmeldung.
- `test_unknown_result_type_is_invalid_not_complete`: Ein Proxy ändert das
  endgültige `resultType` in `mystery`, und der Java-Client schlägt fehl, statt
  ein Ergebnis auszugeben.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: Ein Proxy entfernt das
  endgültige `resultType`, und der Java-Client akzeptiert das Ergebnis als vollständig.
  Siehe [Was das Java SDK hier tut und nicht tut](#what-the-java-sdk-does-and-doesnt-do-here).

Die JUnit-Tests in `UrlClientTest` decken die URL-Prüfung, das Escaping von Steuerzeichen
und ähnlich aussehenden Zeichen, die Zustimmung sowie das Verhindern des zweimaligen Öffnens eines Links ab.

## Übungsschritte und Nachweise

Dies sind die sechs Schritte der Java-Paritätsübung aus der Lektion.

1. **Ankündigen `elicitation.url` bei jeder Anfrage.** Der Client registriert nur
   einen URL-Handler mit `ToolSpec.urlElicitation`und das SDK erstellt die Clientfunktionen für jede
   Anfrage aus den registrierten Handlern. `url_server.py`
   lehnt eine Anfrage ohne `elicitation.url` mit `-32021` ab, bevor es
   einen Link erstellt, sodass sowohl der erste Aufruf als auch der vorzeitige erneute Versuch dies belegen.
2. **Server, vollständige URL und Host anzeigen und dann fragen.** Siehe
   `UrlModeUser.consent`; die Transkripte stimmen mit denen des Python-Clients überein.
3. **Erst öffnen nach `open`.** Nur `open` ruft `java.awt.Desktop.browse` (auf oder
   gibt die URL mit `--no-browser`)aus. Der Client enthält keinen Codepfad, der
   eine Anfrage an die URL sendet. `onlyOpenStartsTheBrowser` prüft die Zustimmungsregel.
4. **Den ursprünglichen Aufruf wiederholen.** Jeder `callOnce()` sendet eine neue JSON-RPC-Anfrage
   mit einer neuen ID. Der erneute Versuch behält dieselben Argumente, exakt das `requestState`,
   und `inputResponses.connect`. Der Server akzeptiert den versiegelten Zustand, den er
   an den Aufrufer und die Argumente bindet, und schließt den Vorgang ab.
5. **Ein unbekanntes `resultType`.** weist das SDK zurück, wie
   `test_unknown_result_type_is_invalid_not_complete` zeigt. Ein fehlendes
   `resultType` ist eine bekannte Lücke, die als Nächstes beschrieben wird.
6. **Dieselben Zeilen wie der Python-Client ausgeben.** Die vier Transkript-Tests
   vergleichen die vollständige Ausgabe, einschließlich der `complete:` und `error: decline:` Zeilen.

## Was das Java SDK hier tut und nicht tut

- **Tut:** `ToolSpec.callOnce()` liefert entweder ein `CallToolResult` oder ein
  `InputRequiredResult`, daher führt der Client die Durchläufe selbst aus und gibt jede
  `input_required` Zeile wie der Python-Client aus. `call()` würde die Durchläufe
  über den registrierten Handler für dich ausführen; siehe
  [Die Durchläufe selbst ausführen](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Tut:** Jede Anfrage gibt nur die Elicitation-Modi an, für die ein
  Handler vorhanden ist. Dieser Client gibt nur den URL-Modus an. Der Python-Client gibt sowohl den Formular- als auch den URL-Modus an,
  da sein SDK beide für einen Callback ankündigt.
- **Tut nicht:** ein fehlendes `resultType`zurückweisen. Seit dem 2026-07-28 enthält ein Ergebnis
  einen Wert für `resultType`, und ein Client behandelt einen fehlenden Wert ausschließlich als `complete` nur
  bei Servern mit früheren Versionen. Java SDK 2.2.0 decodiert einen fehlenden Wert bei jedem Server als
  `complete` , und aus den decodierten Datensätzen geht nicht hervor, ob der Wert
  fehlte, sodass dieser Client die Prüfung nicht hinzufügen kann. `url_client.py` weist es zurück.
- **Bewusst abweichend:** Das Ende der Eingabe im Terminal gilt als `cancel`.
  Der Python-Client beendet sich mit einem `EOFError`.
- **Bewusst abweichend:** Der Client parst URLs mit `java.net.URI`, das
  strenger ist als Pythons `urlsplit`. Er bricht bei einer URL ab, die `URI` nicht geparst werden kann.
  Er liest den Host aus der unverarbeiteten Authority aus, sodass auch bei nicht-ASCII-Hosts die
  Punycode-Warnung angezeigt wird.
- **NICHT VERIFIZIERT:** Einen echten Browser mit `Desktop.browse`öffnen. Die automatisierten
  Prüfungen verwenden `--no-browser`, sodass kein Browser gestartet wird.
- **Nicht abgedeckt:** Ein Java-URL-Modus-Server, der Formularmodus, Tasks und andere
  Erweiterungen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->