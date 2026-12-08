# Benutzereingabe über mehrere Roundtrips

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bitten Sie einen Benutzer, einen Notizstil auszuwählen, ohne die ursprüngliche Tool-Anfrage
offenzuhalten. Der Server gibt `input_required` zurück; der Client holt eine Entscheidung ein und
wiederholt den Versuch mit einer neuen Anfrage-ID. Das Tool zeigt nur eine Textvorschau an: Es ruft kein
Modell auf, speichert keine Datei und führt keine Aktion in der realen Welt aus.

## Lernziele

- Form-Elicitation in den Client-Fähigkeiten jeder Anfrage bekannt geben.
- `input_required`, `inputRequests` und geschütztes `requestState` erkennen.
- Den Zustand mit `inputResponses` unverändert zurückgeben und eine neue JSON-RPC-ID verwenden.
- Annahme, Ablehnung, Abbruch, fehlerhafte Antworten und abgelaufenen Zustand behandeln.
- Eine Fortsetzung an ihren Aufrufer und ihre Argumente binden, ohne Replay-Schutz zu behaupten
  oder Benutzereingaben als Autorisierung zu behandeln.
- Ein `resultType` ablehnen, das Ihr Client nicht erkennt, statt es
  als abgeschlossen zu behandeln.
- Ein Geheimnis mithilfe von Elicitation im URL-Modus erfassen: das genaue Ziel anzeigen, um
  Zustimmung bitten, niemals vorab abrufen und die ursprüngliche Anfrage wiederholen, um das Ergebnis zu erhalten.

## Voraussetzungen

Schließen Sie [die Client-Lektion](../02-client/README.md) und
[zustandslose Anfragen](../17-stateless-core/README.md) ab. Wählen Sie eine Implementierung:

| Sprache | Laufzeitumgebung | Festgelegtes SDK | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulare Pakete 2.4.0; Node-Adapter 2.1.2 | [TypeScript-Lösung](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` und ASP.NET-Core-Integration 2.4.1 | [C#-Lösung](solution/dotnet/README.md) |

Es sind keine Cloud-Ressourcen oder Modellzugangsdaten erforderlich. Dies sind die
im Repository festgelegten Versionen, nicht die frühesten unterstützten Releases; siehe die
[Tabelle der Mindestversionen](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java bietet nur einen Client im URL-Modus; siehe
[Parity-Übung (Java)](#parity-exercise-java). Rust ist hier nicht implementiert;
daraus lässt sich keine Einschränkung der SDK-Funktionen ableiten.

## Austausch ausführen und beobachten

Folge der README-Datei für deine Sprache. Der Client startet standardmäßig einen echten STDIO-Server.
Für HTTP startest du den Server mit `--http` und übergibst dann
`--url http://127.0.0.1:8018/mcp` an den Client.

| Phase | Tatsächliches Verhalten |
| --- | --- |
| Vor der Eingabe | Der Client ruft `preview_note` mit `topic: "MCP"` und Metadaten zur Fähigkeit für Formularabfragen auf. |
| Eingabe erforderlich | Der Server schließt diese Anfrage mit `resultType: "input_required"` ab, einer `style`-Eingabeanfrage mit der Methode `elicitation/create` und einem geschützten Fortsetzungsstatus. |
| Entscheidung des Benutzers | Der Client fragt nach `brief`, `detailed`, `decline` oder `cancel`. Nicht erkannte Eingaben gelten nicht als Zustimmung. Es wird keine Anfrage vom Server an den Client gesendet. |
| Wiederholung | Der Client ruft dasselbe Tool mit denselben Argumenten, einer neuen JSON-RPC-ID, dem exakten `requestState` und `inputResponses.style` auf. Alle erforderlichen Metadaten werden erneut gesendet. |
| Abschluss | Der Server überprüft den Status und die Antwort und gibt dann `resultType: "complete"` zurück. Durch das Annehmen von `brief` wird `brief note about MCP` erzeugt; Ablehnen/Abbrechen ergibt ein Fehlerergebnis ohne Notiz. |

Python und TypeScript zeigen die beiden Aufrufe explizit. C# verwendet den
Abfrage-Handler und den automatischen Wiederholungsmechanismus seines SDK; die Wire-Tests überprüfen die neue ID,
den unveränderten Status, die Argumente und die Eingabeantwort, statt sie vorauszusetzen.

Das Anfordern einer Formulareingabe ohne diese Fähigkeit gibt `-32021` zurück. Python und C#
überprüfen dies bei jedem Tool-Aufruf ausdrücklich. TypeScripts Abfrage-Hilfsfunktion prüft dies
beim Zurückgeben einer Eingabeanfrage, auch bei einer erneuten Abfrage nach einer fehlenden Antwort.
Sie erfordert keine Abfrage, um eine bereits vollständige Vorschau zurückzugeben. Alle drei
SDK-Clients geben die Formularfähigkeit bei ihren Wiederholungen weiterhin an.

### `resultType` überprüfen, bevor du handelst

Das [grundlegende Protokoll](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
legt drei Regeln für Ergebnisse fest:

- Ein Ergebnis **MUSS** `resultType` enthalten. Ein Server mit Revision 2026-07-28,
  der dies auslässt, hat ein ungültiges Ergebnis gesendet.
- Ein `resultType`-Wert, den der Client nicht erkennt, **MUSS** als
  ungültig betrachtet werden. Die unterstützte Menge umfasst die zentralen Werte, `complete` und
  `input_required` sowie Werte aus Erweiterungen, die über
  Fähigkeiten angekündigt werden. Dieser Client kündigt keine an.
- Clients **MÜSSEN** ein fehlendes `resultType` nur als `complete` behandeln, um
  die Rückwärtskompatibilität mit Servern früherer Protokollversionen zu gewährleisten, die
  das Feld nicht senden.

Das Python-SDK weist ein Tool-Ergebnis ohne `resultType` bei einer Verbindung vom 2026-07-28 zurück,
akzeptiert aber eine unbekannte Zeichenfolge wie `"mystery"`. Die Python-
Clients schließen diese Lücke mit einer kleinen `known()`-Prüfung, die einen Fehler auslöst,
statt ein Ergebnis auszugeben. `test_result_type.py` beweist beide Fälle anhand
des echten Servers.

## Fortsetzungszustand schützen

> [!WARNING]
> Der HTTP-Modus verwendet öffentliche Lehridentitäten `Bearer local-alice` und
> `Bearer local-bob`. Sie sind keine produktive Authentifizierung: Ein anderer lokaler
> Benutzer kann sich als eine der beiden Identitäten ausgeben. Die Listener sind an Loopback gebunden, schränken den Host ein
> und weisen Browser-Origin-Header zurück. Sie dürfen nicht offengelegt oder getunnelt werden.

Der Server leitet die Identität an dieser lokalen Grenze ab, niemals aus `clientInfo`
oder einem Tool-Argument. STDIO verwendet die Prozessgrenze und `local-process`.
Produktive Bereitstellungen benötigen unabhängig validierte Anmeldedaten und eine Autorisierung
für jeden Aufruf.

| Implementierung | Zustandsschutz |
| --- | --- |
| Python | `RequestStateSecurity` mit einem zufälligen prozesslokalen Schlüssel, Ablaufzeit, SDK-Anfragebindung und einem Callback zur Anruferbindung. |
| TypeScript | `createRequestStateCodec` mit einem zufälligen Schlüssel und Ablaufzeit; signierte Methoden-/Anruferbindung sowie geschützte Tool-/Topic-Werte, die bei Wiederholungsversuchen geprüft werden. Das Token ist signiert, **nicht verschlüsselt**. |
| C# | Flüchtiger, zeitlich begrenzter Datenschutz von ASP.NET Core; geschützter Anrufer, Methode, Tool und Topic werden bei Wiederholungsversuchen geprüft. Es werden keine Schlüssel im Profil des Benutzers gespeichert. |

Der Zustand läuft nach zehn Minuten ab. Tests setzen `SAMPLE_STATE_TTL_SECONDS=1`, um
den Ablauf ohne lange Wartezeit zu testen. Bei allen Implementierungen gehen die Schlüssel beim
Neustart verloren. Eine echte Bereitstellung mit mehreren Instanzen benötigt sicher gemeinsam genutzte Schlüssel und eine
konsistente Identitätsgrenze.

Tokens müssen für Clients undurchsichtig bleiben; sie dürfen keine Geheimnisse enthalten. Integrität und
Ablaufzeit machen ein Token nicht zu einem Einmal-Token. Der Test spielt absichtlich eine gültige
Fortsetzung erneut ab und erhält dieselbe harmlose Vorschau. Ein Tool mit Änderungen
würde eine dauerhafte, an den Anrufer gebundene Idempotenz oder einen transaktionalen Verbrauch von Nonces benötigen.
Eingabevalidierung und Nutzereinwilligung ersetzen keine Autorisierung.

## Verhalten überprüfen

Jede Sprache führt dieselben fünf Tests mit ihrem echten SDK-Server aus. Sie decken
beide Transporte, tatsächliche SDK-Clients, deklarierte Fähigkeiten, Akzeptieren/Ablehnen/
Abbrechen, ungültige Stile, fehlende Antworten, Manipulationen und Änderungen an Anrufer/Topic ab,
Ablauf und sichere Wiederholung. Ein weiterleitender HTTP-Recorder prüft die
neue Retry-ID und die exakte State-Echo-Antwort des SDK-Clients. Tests liefern deterministische Antworten nur
an den vom Test gestarteten Client; der normale Client wartet auf die Auswahl des Benutzers.

Inspector 2.17.0 im modernen Modus entdeckt jeden Server und listet `preview_note` auf.
Die aufgezeichnete Inspector-Prüfung ist **Tool-Discovery**, nicht der interaktive Abschluss von MRTR;
für den vollständigen Eingabeaustausch verwenden Sie den SDK-Client oder Tests.

HTTP-Tests starten erst, nachdem der Server auf eine echte `server/discover`-
Anfrage geantwortet hat. Der gemeinsame `readiness.py`-Helper wiederholt den Versuch mit Backoff bis zu 20
Sekunden lang und schlägt dann mit dem letzten Fehler fehl, sodass ein langsamer Rechner keinen
falschen Fehler verursacht. Die Server beginnen außerdem mit dem Lauschen, bevor sie ihre URL ausgeben.

## Im Browser fragen, ohne Zugangsdaten preiszugeben

Ein Formular ist, als würde man die Frage eines Empfangsmitarbeiters laut beantworten: Der Empfangsmitarbeiter
hört Ihre Antwort und leitet sie weiter. Der URL-Modus ist, als würde der Empfangsmitarbeiter
Sie auf eine private Kabine der Bank verweisen. Sie geben Ihre PIN in der
Kabine ein, und der Empfangsmitarbeiter hört sie nie. Wenn Sie zurückkommen, fragt der
Empfangsmitarbeiter erneut bei der Bank nach, und die Bank sagt, ob Sie fertig sind.

In diesem Lab ist der Empfangsmitarbeiter der MCP-Client, die Kabine eine kleine Seite, die der
Server auf `127.0.0.1` bereitstellt, und das erneute Nachfragen ein Retry des ursprünglichen Tool-
Aufrufs. Das Tool `demo_forecast` benötigt einen erfundenen API-Schlüssel, bevor es eine
erfundene Wettervorhersage zurückgibt. Der Schlüssel erreicht weder den Client noch dessen Logs oder ein Modell.
Dieser Teil ist nur in Python implementiert.

### Formularmodus oder URL-Modus wählen

| | Formularmodus (`preview_note`) | URL-Modus (`demo_forecast`) |
| --- | --- | --- |
| Server sendet | `mode: "form"`, `message` und `requestedSchema` | `mode: "url"`, `message` und `url`; keine Felder |
| Person antwortet | In der eigenen Benutzeroberfläche des Clients | Auf der Seite des Servers in einem Browser |
| Client gibt zurück | `accept` mit `content`, `decline` oder `cancel` | `accept` (nur Zustimmung), `decline` oder `cancel`; kein Inhalt |
| Wer sieht die Antwort | Erst der Client, dann der Server | Nur der Server |
| Verwendung | Nicht sensible Auswahlmöglichkeiten, z. B. ein Notizstil | Passwörter, API-Schlüssel, Zugriffstoken, Zahlungsdaten |
| Zustimmung des Clients | `elicitation.form` (ein leeres `elicitation`-Objekt bedeutet ebenfalls Formular) | `elicitation.url` |

> [!IMPORTANT]
> Server **DÜRFEN NICHT** den Formularmodus verwenden, um Passwörter, API-Schlüssel, Zugriffstoken oder
> Zahlungsdaten anzufordern, und **MÜSSEN** dafür den URL-Modus verwenden
> ([Interaktionsmodell für die Nutzerinteraktion](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Füge einem Formular niemals ein Passwortfeld hinzu, auch nicht für eine Demo.

### Den Ablauf befolgen

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Zustimmung.** Der Client deklariert
   `{"elicitation": {"form": {}, "url": {}}}` in jeder Anfrage unter
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Server **DÜRFEN NICHT**
   einen Modus senden, den der Client nicht unterstützt
   ([Funktionen](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Ohne `url` gibt der Server den Fehler `-32021` mit
   `data.requiredCapabilities` zurück und erstellt keinen Link. Es gibt keinen Fallback auf ein Formular,
   da ein Geheimnis nicht im Formularmodus verwendet werden kann. Das Python-SDK kündigt beide Modi an,
   sobald du ein beliebiges `elicitation_callback` übergibst, sodass `url_client.py`
   Formularanfragen abbricht, die es nicht darstellen kann.
2. **Undurchsichtig zuordnen.** Der Link endet mit einer zufälligen ID mit 32 Zeichen. Sie enthält
   weder Benutzername noch Stadt oder Schlüssel. Der Server speichert den Besitzer und den Ablaufzeitpunkt im eigenen
   Speicher und fügt dieselbe ID in `requestState` ein, das `MCPServer` versiegelt, sodass
   der Client es weder lesen noch ändern kann.
3. **Um Zustimmung bitten.** Der Client zeigt an, welcher Server fragt, aus welchem Grund,
   die vollständige URL und den hervorgehobenen Host sowie Warnungen zu Punycode, Text
   vor `@` und Seiten ohne HTTPS. Nur `open` öffnet den Browser; jede andere
   Antwort gilt als Abbruch. Der Client ruft weder die URL noch deren Metadaten ab.
4. **Außerhalb des ursprünglichen Austauschs abschließen.** Die Seite akzeptiert den Schlüssel nur von derselben Person,
   die die Anfrage gestartet hat, nur von ihrem eigenen Ursprung und nur einmal.
5. **Erneut versuchen, um das Ergebnis zu erfahren.** `accept` bedeutet „Ich habe zugestimmt“, nicht „Ich bin fertig.“
   Der Client wiederholt das ursprüngliche `tools/call` mit einer neuen JSON-RPC-ID,
   denselben Argumenten, dem exakten `requestState` und `inputResponses.connect`.
   Der Server prüft seinen eigenen Speicher. Wenn die Seite noch nicht fertig ist, gibt der Server
   ein weiteres `input_required` mit demselben Link zurück, und der Client fragt nicht erneut
   nach Zustimmung
   ([Anfragen im URL-Modus](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 hat `notifications/elicitation/complete` und das Feld
`elicitationId` entfernt. Der Client erfährt das Ergebnis, indem er die ursprüngliche
Anfrage wiederholt, und Server, die Wiederholungsversuche zuordnen müssen, hinterlegen ihren eigenen Bezeichner in
`requestState` ([Änderungspunkt 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Warte nicht auf eine Abschlussbenachrichtigung.

### Führe das URL-Modus-Labor durch

In `solution/python`, wenn die Umgebung aus der
[Python-Lösung](solution/python/README.md) aktiv ist:

```powershell
python -W error url_client.py
```

Gib `open` ein. Dein Standardbrowser öffnet die Seite. Melde dich als `local-process` an,
gib einen erfundenen Schlüssel ein, zum Beispiel `demo-key-12345` (8–64 Buchstaben, Ziffern, Bindestriche oder
Unterstriche), und wähle **Verbinden**. Kehre zum Terminal zurück und drücke die Eingabetaste.
Der Port und die Link-ID unterscheiden sich bei jedem Durchlauf:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Wenn du die Eingabetaste drückst, bevor du fertig bist, erscheint eine zweite
`input_required`-Zeile und `The server says the browser step isn't finished yet.`
Führe den Vorgang erneut aus und gib `decline` ein, um ein eindeutiges Misserfolgsergebnis zu sehen:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Verwende `--no-browser`, um die URL auszugeben, statt einen Browser zu öffnen. Für HTTP
führe `python -W error url_server.py --http` in einem Terminal und
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` in einem anderen aus.
Der Client sendet `Bearer local-alice`, melde dich also auf der Seite als `local-alice` an.
Diese Anmeldedaten für Lernzwecke sind öffentlich; eine echte Seite verwendet ihre eigene Anmeldung, etwa
eine OpenID-Connect-Sitzung.

### Wie das Labor die Sicherheitsregeln erfüllt

Alle Regeln stammen von der
[Elicitation-Seite](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
sofern nicht anders angegeben.

| Regel | Stärke | In diesem Labor |
| --- | --- | --- |
| Anzeigen, welcher Server Informationen anfordert | Client **MUSS** | Die Aufforderung nennt den Server und dessen Transport. |
| Klare Optionen zum Ablehnen und Abbrechen anbieten | Client **MUSS** | `decline` und `cancel` in der Aufforderung; `cancel` während des Wartens. |
| URL oder Metadaten nicht vorab abrufen | Client **DARF NICHT** | Der Client verbindet sich nie mit der Seite; Tests zählen jede Seitenanfrage. |
| URL nicht ohne ausdrückliche Zustimmung öffnen | Client **DARF NICHT** | Nur `open` startet den Browser. |
| Vollständige URL vor der Zustimmung anzeigen | Client **MUSS** | `Full URL:`-Zeile mit maskierten Nicht-ASCII-Zeichen. |
| Domain hervorheben; vor Punycode warnen | Client **SOLLTE** | `Destination: >>> host <<<` und Warnungen. |
| URL so öffnen, dass Client und Modell weder den Inhalt sehen noch Eingaben machen können | Client **MUSS** | Der Systembrowser öffnet sie; der Client liest die Seite nie aus. |
| Keine Endnutzerdaten oder vorab authentifizierten Zugriffe in der URL | Server **DARF NICHT** | Der Link enthält nur eine zufällige ID; die Seite erfordert weiterhin eine Anmeldung. |
| Der Benutzer, der den Schritt abschließt, ist der Benutzer, der ihn gestartet hat | Server **MUSS** | Die Anmeldung auf der Seite muss mit dem Aufrufer übereinstimmen, der den Link erstellt hat. |
| Elicitation an den Client und die Benutzeridentität binden | Server **MUSS** | Der Link und das versiegelte `requestState` sind an den Aufrufer gebunden. |
| Anmeldedaten werden nicht über den Client übertragen; der Server sendet sie nicht an den Client | **MUSS** ([Abschnitt zu OAuth-Abläufen](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Das Tool-Ergebnis besagt nur, dass der Schlüssel auf dem Server geblieben ist. |
| Ablehnen und Abbrechen handhaben | Server **MUSS** | Der Server verwirft den Link und gibt ein Fehlerergebnis zurück. |
| Außerhalb der Entwicklung HTTPS verwenden | Server **SOLLTE** | Loopback-HTTP ist nur für dieses Labor vorgesehen. |

Diese Entscheidungen sind bewährte Vorgehensweisen, keine Protokollregeln: Jeder Link funktioniert einmal und
läuft zusammen mit dem Anforderungsstatus nach zehn Minuten ab, und die Seite prüft `Host`
und `Origin` und sendet `no-store` sowie eine restriktive Content Security Policy.
Der URL-Modus verbindet einen Drittanbieterdienst; er dient nicht der Anmeldung beim MCP-Server.
Server **DÜRFEN NICHT** auf den URL-Modus vertrauen, um Benutzer für sich selbst zu autorisieren.

### URL-Modus überprüfen

In `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Erwarten Sie `Ran 27 tests` und `OK`. Tests antworten der Person über injizierte
Callbacks und verhalten sich mit einem lokalen HTTP-Client wie der Browser, sodass kein echter Browser
geöffnet wird.

| Was nachgewiesen wird | Tests in `test_url_mode.py`, sofern nicht anders angegeben |
| --- | --- |
| Lokale Zustimmung | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Exaktes Ziel und Zustimmung | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Kein Vorabruf | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Intransparente Korrelation | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Geheimnis bleibt vom Client fern | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Wiederholung für das Ergebnis; kein `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formular gegenüber URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Ablehnung ist eindeutig kein Erfolg | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Derselbe Benutzer startet und beendet | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Unbekanntes `resultType` ist ungültig | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Paritätsübung (Java)

Portieren Sie den Client im URL-Modus auf die moderne API des Java-SDKs
(`io.modelcontextprotocol.modern`). Eine ausgearbeitete Lösung finden Sie im
[Java-Client im URL-Modus](solution/java/README.md). Es handelt sich ausschließlich um einen Client; er kommuniziert
mit dem Python-`url_server.py`.

1. Geben Sie `elicitation.url` in den Client-Funktionen jeder Anfrage an.
2. Wenn ein Tool `input_required` mit einer Anfrage im URL-Modus zurückgibt, geben Sie den
   Servernamen, die vollständige URL und den Host aus und lesen Sie dann `open`, `decline` oder
   `cancel`.
3. Öffnen Sie die URL erst nach `open`, mit `java.awt.Desktop.browse` oder durch
   Ausgabe. Senden Sie keine HTTP-Anfrage an diese URL vom Client aus.
4. Wiederhole das ursprüngliche `tools/call` mit einer neuen Anfrage-ID, denselben
   Argumenten, dem exakten `requestState` und `inputResponses.connect`.
5. Lehne jedes `resultType` ab, das nicht `complete` oder `input_required` ist.
6. Verweise es auf `url_server.py --http` und prüfe, ob es dieselben
   Zeilen `complete:` und `error: decline:` wie der Python-Client ausgibt.

Die ausgearbeitete Lösung umfasst 4 JUnit-Tests, und `parity_check.py` führt 6 Szenarien
aus, die die Java- und Python-Transkripte Zeile für Zeile vergleichen. Eine Lücke bleibt:
Java SDK 2.2.0 akzeptiert ein Ergebnis ohne `resultType` als `complete`, selbst von einem
Server aus dem Jahr 2026-07-28, und ein Paritätstest hält das fest. Das Öffnen eines echten Browsers ist
**NICHT VERIFIZIERT**; die automatisierten Prüfungen verwenden `--no-browser`.

## Was dies ersetzt

Elicitation verwendet das aktuelle
[MRTR-Muster](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Es macht aus veralteten Sampling- oder Roots-Payloads keine empfohlenen APIs.
Für die Modellgenerierung verwenden Sie die vorhandenen
[Direct-Provider-Clients](../03-llm-client/README.md) oder
[ein Modell direkt aufrufen (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Für den Kontext verwenden Sie [Dokumentargumente mit Zulassungsliste](../17-stateless-core/README.md).
Siehe [wo Lektion 3.14 hingezogen ist](../14-sampling/README.md) und die
[veraltete Registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Quellenherkunft

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  und `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-Leitfaden](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  und `packages/server/src/server/requestStateCodec.ts`
  ([Quelle](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  und `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([Quelle](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Der URL-Modus verwendet die installierten `mcp==2.3.0`-Typen `ElicitRequestURLParams` und
  `InputRequiredResult` (`mcp_types/_types.py`). Die Client-Fähigkeit stammt
  aus `ClientSession` (`mcp/client/session.py`), das Formular- und URL-Modi gemeinsam deklariert,
  sobald ein `elicitation_callback` gesetzt ist.
- Spezifikation: [Anforderungserhebung](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [Anfragen mit mehreren Roundtrips (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType`-Regeln](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  und [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Aufgezeichnete Durchläufe und Einschränkungen finden Sie im [Migrationsbericht](../../working/mcp-2026-07-28-migration.md).
Kehren Sie zum [Lernpfad des Moduls](../README.md#your-learning-path) zurück.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->