# Mehrere Roundtrips mit Benutzereingabe

Diese Lektion richtet sich an [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bitte den Benutzer, einen Notizstil auszuwählen, ohne die ursprüngliche Tool-Anfrage
offen zu halten. Der Server gibt `input_required`zurück; der Client holt eine Entscheidung ein und
versucht es mit einer neuen Anfrage-ID erneut. Das Tool zeigt Text nur in einer Vorschau an: Es ruft kein
Modell auf, speichert keine Datei und führt keine Aktion in der realen Welt aus.

## Lernziele

- Form-Elicitation in den Client-Funktionen jeder Anfrage angeben.
- Erkennen `input_required`, `inputRequests`sowie geschützten `requestState`.
- Den Status unverändert zurückgeben mit `inputResponses` und einer neuen JSON-RPC-ID.
- Annehmen, Ablehnen, Abbrechen, fehlerhafte Antworten und abgelaufenen Status behandeln.
- Eine Fortsetzung an ihren Aufrufer und ihre Argumente binden, ohne Replay-Schutz zu behaupten
  oder Benutzereingaben als Autorisierung zu behandeln.
- Einen `resultType` den dein Client nicht erkennt, zurückweisen, statt ihn als
  abgeschlossen zu behandeln.
- Mit URL-Modus-Elicitation ein Geheimnis abfragen: das genaue Ziel anzeigen, um Einwilligung bitten, niemals im Voraus abrufen und die ursprüngliche Anfrage wiederholen, um das Ergebnis zu erhalten.
  die ursprüngliche Anfrage für das Ergebnis erneut senden.

## Voraussetzungen

Schließe [die Client-Lektion](../02-client/README.md) und
[zustandslose Anfragen](../17-stateless-core/README.md)ab. Wähle eine Implementierung:

| Sprache | Laufzeitumgebung | Festgelegte SDK-Version | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulare Pakete 2.4.0; Node-Adapter 2.1.2 | [TypeScript-Lösung](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` und ASP.NET Core-Integration 2.4.1 | [C# Lösung](solution/dotnet/README.md) |

Es sind weder Cloud-Ressourcen noch Modellanmeldedaten erforderlich. Dies sind die im Repository
festgelegten Versionen, nicht die frühesten Versionen mit Unterstützung; siehe die
[Tabelle mit den Mindestversionen](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java bietet nur einen Client für den URL-Modus; siehe
[Paritätsübung (Java)](#parity-exercise-java). Rust ist hier nicht implementiert;
daraus lässt sich keine Einschränkung der SDK-Funktionen ableiten.

## Ablauf ausführen und beobachten

Folge der README-Datei deiner Sprache. Der Client startet standardmäßig einen echten STDIO-Server.
Für HTTP startest du den Server mit `--http`und übergibst dann
`--url http://127.0.0.1:8018/mcp` an den Client.

| Phase | Tatsächliches Verhalten |
| --- | --- |
| Vor der Eingabe | Der Client ruft `preview_note` auf mit `topic: "MCP"` und Metadaten zu den Form-Elicitation-Funktionen. |
| Eingabe erforderlich | Der Server schließt diese Anfrage ab mit `resultType: "input_required"`, einer `style` Eingabeanfrage mit der Methode `elicitation/create`und geschütztem Fortsetzungsstatus. |
| Benutzerentscheidung | Der Client fragt nach `brief`, `detailed`, `decline`oder `cancel`. Nicht erkannte Eingaben gelten nicht als Zustimmung. Der Server sendet keine Anfrage an den Client. |
| Erneuter Versuch | Der Client ruft dasselbe Tool mit denselben Argumenten, einer neuen JSON-RPC-ID, dem exakten `requestState`und `inputResponses.style`auf. Alle erforderlichen Metadaten werden erneut gesendet. |
| Abschluss | Der Server validiert den Status und die Antwort und gibt dann `resultType: "complete"`zurück. Bei Zustimmung `brief` ergibt sich `brief note about MCP`; bei Ablehnung/oder Abbruch wird ein Fehlerergebnis ohne Notiz zurückgegeben. |

Python und TypeScript zeigen die beiden Aufrufe explizit. C# verwendet den
Elicitation-Handler seines SDK und den automatischen erneuten Versuch; die Wire-Tests überprüfen die neue ID,
den unveränderten Status, die Argumente und die Eingabeantwort, statt sie einfach vorauszusetzen.

Wenn Eingaben ohne diese Funktion angefordert werden, wird `-32021`zurückgegeben. Python und C#
prüfen dies bei jedem Tool-Aufruf explizit. Der Elicitation-Helfer von TypeScript prüft
beim Zurückgeben einer Eingabeanfrage, auch bei einer erneuten Aufforderung nach einer fehlenden Antwort.
Für eine bereits abgeschlossene Vorschau ist keine Elicitation erforderlich. Alle drei
SDK-Clients geben die Form-Funktion auch bei ihren erneuten Versuchen weiterhin an.

### Prüfe `resultType` bevor du handelst

Das [grundlegende Protokoll](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
legt drei Regeln für Ergebnisse fest:

- Ein Ergebnis **MUSS** enthalten. `resultType`Ein Server mit Protokollrevision 2026-07-28
  der dieses Feld auslässt, sendet ein ungültiges Ergebnis.
- Ein `resultType` Wert, den der Client nicht erkennt, **MUSS** als
  ungültig betrachtet werden. Die unterstützte Menge umfasst die Kernwerte, `complete` und
  `input_required`sowie Werte aus Erweiterungen, die über
  Funktionen angekündigt wurden. Dieser Client kündigt keine an.
- Clients **MÜSSEN** ein fehlendes `resultType` nur als `complete` betrachten, wenn es um
  Abwärtskompatibilität mit Servern auf früheren Protokollrevisionen geht, die
  dieses Feld nicht senden.

Das Python-SDK weist ein Tool-Ergebnis ohne `resultType` bei einer Verbindung mit 2026-07-28 zurück,
akzeptiert aber eine unbekannte Zeichenfolge wie `"mystery"`. Die Python-
Clients schließen diese Lücke mit einer kleinen `known()` Prüfung, die einen Fehler auslöst,
statt ein Ergebnis auszugeben. `test_result_type.py` überprüft beide Fälle mit
dem echten Server.

## Fortsetzungsstatus schützen

> [!WARNING]
> Im HTTP-Modus werden öffentliche Identitäten für Demonstrationszwecke verwendet `Bearer local-alice` und
> `Bearer local-bob`. Sie bieten keine produktive Authentifizierung: Ein anderer lokaler
> Benutzer kann sich als eine der beiden Identitäten ausgeben. Die Listener binden an Loopback, schränken den Host ein
> und weisen Browser-Origin-Header zurück. Lege sie nicht offen und leite sie nicht weiter.

Der Server leitet die Identität an dieser lokalen Grenze ab, niemals aus `clientInfo`
oder einem Tool-Argument. Bei STDIO gilt die Prozessgrenze, und `local-process`.
Produktive Bereitstellungen benötigen unabhängig validierte Anmeldedaten und eine Autorisierung für jeden Aufruf.
—

| Implementierung | Schutz des Status |
| --- | --- |
| Python | `RequestStateSecurity` mit einem zufälligen, prozesslokalen Schlüssel, Ablaufzeit, SDK-Anfragebindung und einem Callback zur Bindung an den Aufrufer. |
| TypeScript | `createRequestStateCodec` mit einem zufälligen Schlüssel und Ablaufzeit; signierte Bindung von Methode/und Aufrufer sowie geschützte Tool-/und Topic-Werte, die beim erneuten Versuch geprüft werden. Das Token ist signiert, **nicht verschlüsselt**. |
| C# | flüchtiger, zeitlich begrenzter ASP.NET Core-Datenschutz; geschützter Aufrufer, Methode, Tool und Topic werden beim erneuten Versuch geprüft. Es werden keine Schlüssel im Profil des Benutzers gespeichert. |

Der Status läuft nach zehn Minuten ab. In den Tests wird `SAMPLE_STATE_TTL_SECONDS=1` auf
gesetzt, um den Ablauf ohne lange Wartezeit zu prüfen. Alle Implementierungen verlieren ihre Schlüssel bei einem
Neustart. Eine echte Bereitstellung mit mehreren Instanzen benötigt sicher gemeinsam genutzte Schlüssel und eine
konsistente Identitätsgrenze.

Tokens müssen für Clients undurchsichtig bleiben; füge ihnen keine Geheimnisse hinzu. Integrität und
Ablaufzeit machen ein Token nicht einmalig verwendbar. Der Test spielt absichtlich eine gültige
Fortsetzung erneut ab und erhält dieselbe harmlose Vorschau. Ein zustandsveränderndes Tool würde
eine dauerhafte, an den Aufrufer gebundene Idempotenz oder einen transaktionalen Nonce-Verbrauch benötigen.
Eingabevalidierung und Einwilligung des Benutzers ersetzen keine Autorisierung.

## Verhalten überprüfen

Jede Sprache führt dieselben fünf Tests mit ihrem echten SDK-Server aus. Sie decken
beide Transportwege, echte SDK-Clients, deklarierte Funktionen, Zustimmung,/Ablehnung,/
Abbruch, ungültige Stile, fehlende Antworten, Manipulation, Änderungen an Aufrufer/und Topic,
Ablaufzeit und sicheres erneutes Abspielen ab. Ein weiterleitender HTTP-Recorder prüft die neue ID des erneuten Client-Aufrufs und die exakte Rückgabe des Status. Die Tests liefern deterministische Antworten nur
an den zu Testzwecken gestarteten Client; der normale Client wartet auf die Auswahl des Benutzers.
—

Verwende Inspector 2.18.0 im modernen Modus, um jeden Server zu erkennen und `preview_note`.
aufzulisten. Die aufgezeichnete Prüfung mit Inspector 2.17.0 umfasste **die Erkennung von Tools,**, aber nicht den interaktiven MRTR-Abschluss; verwende den SDK-Client oder Tests für den vollständigen Eingabeaustausch.
—

HTTP-Tests beginnen erst, nachdem der Server auf eine echte `server/discover`
Anfrage geantwortet hat. Der gemeinsame `readiness.py` Helfer versucht es mit exponentieller Verzögerung bis zu 20
Sekunden lang erneut und schlägt dann mit dem letzten Fehler fehl, sodass ein langsamer Rechner keinen
falschen Fehler verursacht. Die Server beginnen außerdem zu lauschen, bevor sie ihre URL ausgeben.

## Im Browser fragen, ohne Anmeldedaten offenzulegen

Ein Formular ist wie die laute Antwort auf eine Frage eines Empfangsmitarbeiters: Dieser
hört deine Antwort und gibt sie weiter. Im URL-Modus weist der Empfangsmitarbeiter
dir eine private Kabine zu, die der Bank gehört. Du gibst deine PIN in der
Kabine ein, und der Empfangsmitarbeiter hört sie nie. Wenn du zurückkommst, fragt der
Empfangsmitarbeiter erneut bei der Bank nach, und die Bank sagt, ob du fertig bist.

In diesem Labor ist der Empfangsmitarbeiter der MCP-Client, die Kabine eine kleine Seite, die der
Server unter `127.0.0.1`bereitstellt, und die erneute Anfrage ein erneuter Aufruf des ursprünglichen Tool-
Aufrufs. Das `demo_forecast` Tool benötigt einen erfundenen API-Schlüssel, bevor es eine
erfundene Wettervorhersage zurückgibt. Der Schlüssel gelangt weder zum Client noch in dessen Protokolle oder an ein Modell.
Dieser Teil ist nur in Python implementiert.

### Formular- oder URL-Modus wählen

| | Formularmodus (`preview_note`) | URL-Modus (`demo_forecast`) |
| --- | --- | --- |
| Der Server sendet | `mode: "form"`, `message`und `requestedSchema` | `mode: "url"`, `message`und `url`; keine Felder |
| Die Person antwortet | in der eigenen Benutzeroberfläche des Clients | auf der Serverseite in einem Browser |
| Der Client gibt zurück | `accept` mit `content`, `decline`oder `cancel` | `accept` (nur die Einwilligung), `decline`oder `cancel`; kein Inhalt |
| Wer sieht die Antwort? | Zuerst der Client, dann der Server | Nur der Server |
| Verwendung | Nicht vertrauliche Auswahlmöglichkeiten, zum Beispiel ein Notizstil | Passwörter, API-Schlüssel, Zugriffstokens, Zahlungsdaten |
| Zustimmung des Clients | `elicitation.form` (ein leeres `elicitation` Objekt bedeutet ebenfalls Formularmodus) | `elicitation.url` |

> [!IMPORTANT]
> Server **DÜRFEN NICHT** den Formularmodus für die Abfrage von Passwörtern, API-Schlüsseln, Zugriffstokens oder
> Zahlungsdaten verwenden und **MÜSSEN** dafür den URL-Modus verwenden.
> ([Elicitation: Interaktionsmodell für Benutzer](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Füge niemals ein Passwortfeld zu einem Formular hinzu, auch nicht zu einer Demo.

### Ablauf durchgehen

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

1. **Funktion aktivieren.** Der Client gibt
   `{"elicitation": {"form": {}, "url": {}}}` in den Funktionen jeder Anfrage
   `_meta["io.modelcontextprotocol/clientCapabilities"]`an. Server **DÜRFEN NICHT**
   einen Modus senden, den der Client nicht unterstützt.
   ([Funktionen](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Ohne `url`gibt der Server den Fehler `-32021` mit
   `data.requiredCapabilities` zurück und erstellt keinen Link. Es gibt keinen Rückfall auf ein Formular,
   da ein Geheimnis nicht im Formularmodus abgefragt werden darf. Das Python-SDK kündigt beide Modi an,
   sobald du irgendein `elicitation_callback`übergibst; deshalb `url_client.py` werden
   Formularanfragen abgebrochen, die es nicht darstellen kann.
2. **Undurchsichtig zuordnen.** Der Link endet mit einer zufälligen ID aus 32 Zeichen. Sie enthält
   weder einen Benutzernamen noch eine Stadt oder einen Schlüssel. Der Server speichert den Besitzer und das Ablaufdatum in seinem eigenen
   Speicher und legt dieselbe ID in `requestState`ab, das `MCPServer` versiegelt, sodass
   der Client sie weder lesen noch ändern kann.
3. **Einwilligung einholen.** Der Client zeigt an, welcher Server die Anfrage stellt und warum,
   die vollständige URL und den hervorgehobenen Host sowie Warnungen bei Punycode, Text
   vor `@`und Seiten ohne HTTPS. Nur `open` öffnet den Browser; jede andere
   Antwort bedeutet Abbruch. Der Client ruft weder die URL noch deren Metadaten ab.
4. **Außerhalb des Clients abschließen.** Die Seite akzeptiert den Schlüssel nur von derselben Person,
   die die Anfrage gestartet hat, nur von ihrem eigenen Ursprung und nur ein einziges Mal.
5. **Für das Ergebnis erneut versuchen.** `accept` bedeutet „Ich stimme zu“, nicht „Ich bin fertig“.
   Der Client wiederholt den ursprünglichen `tools/call` Aufruf mit einer neuen JSON-RPC-ID, denselben
   Argumenten, dem exakten `requestState`und `inputResponses.connect`.
   Der Server prüft seinen eigenen Speicher. Falls der Vorgang auf der Seite noch nicht abgeschlossen ist,
   gibt der Server ein weiteres `input_required` mit demselben Link zurück, und der Client fragt nicht erneut
   nach der Einwilligung.
   ([URL-Modus-Anfragen](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 hat `notifications/elicitation/complete` und das
`elicitationId` Feld entfernt. Der Client erfährt das Ergebnis, indem er die ursprüngliche
Anfrage erneut sendet; Server, die erneute Versuche zuordnen müssen, fügen ihre eigene Kennung in
`requestState` ([Changelog-Eintrag 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Warte nicht auf eine Abschlussbenachrichtigung.

### URL-Modus-Lab ausführen

In `solution/python`, wobei die Umgebung aus der
[Python-Lösung](solution/python/README.md) aktiv ist:

```powershell
python -W error url_client.py
```

Gib `open`ein. Dein Standardbrowser öffnet die Seite. Melde dich an mit `local-process`,
gib einen erfundenen Schlüssel ein, z. B. `demo-key-12345` (8–64 Buchstaben, Ziffern, Bindestriche oder
Unterstriche), und wähle **Verbinden**. Kehre zum Terminal zurück und drücke die Eingabetaste.
Port und Link-ID unterscheiden sich bei jedem Lauf:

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

Wenn du die Eingabetaste drückst, bevor du fertig bist, siehst du eine zweite
`input_required` Zeile und `The server says the browser step isn't finished yet.`
Führe den Vorgang erneut aus und gib `decline` ein, um einen eindeutigen Misserfolg zu sehen:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Verwende `--no-browser` um die URL auszugeben, statt einen Browser zu öffnen. Für HTTP
führe `python -W error url_server.py --http` in einem Terminal und
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` in einem anderen aus.
Der Client sendet `Bearer local-alice`, melde dich also auf der Seite an als `local-alice`.
Diese Demo-Anmeldungen sind öffentlich; eine echte Seite verwendet ihre eigene Anmeldung, etwa
eine OpenID-Connect-Sitzung.

### Wie das Lab die Sicherheitsregeln erfüllt

Alle Regeln stammen von der
[Elicitation-Seite](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
sofern nicht anders angegeben.

| Regel | Stärke | In diesem Lab |
| --- | --- | --- |
| Anzeigen, welcher Server Informationen anfordert | Client **MUSS** | Die Aufforderung nennt den Server und sein Transportprotokoll. |
| Klare Ablehnungs- und Abbruchoptionen anbieten | Client **MUSS** | `decline` und `cancel` in der Aufforderung; `cancel` während des Wartens. |
| URL oder Metadaten nicht vorab abrufen | Client **DARF NICHT** | Der Client verbindet sich nie mit der Seite; Tests zählen jede Seitenanfrage. |
| URL nicht ohne ausdrückliche Zustimmung öffnen | Client **DARF NICHT** | Nur `open` öffnet den Browser. |
| Vollständige URL vor der Zustimmung anzeigen | Client **MUSS** | `Full URL:` Zeile, in der Nicht-ASCII-Zeichen maskiert sind. |
| Domain hervorheben; vor Punycode warnen | Client **SOLLTE** | `Destination: >>> host <<<` und Warnungen. |
| URL so öffnen, dass weder Client noch Modell Inhalte oder Eingaben sehen können | Client **MUSS** | Der Systembrowser öffnet sie; der Client liest die Seite nie aus. |
| Keine Endnutzerdaten oder vorab authentifizierten Zugriffe in der URL | Server **DARF NICHT** | Der Link enthält nur eine zufällige ID; für die Seite ist weiterhin eine Anmeldung erforderlich. |
| Der Nutzer, der den Schritt abschließt, ist derselbe, der ihn begonnen hat | Server **MUSS** | Die Anmeldung auf der Seite muss mit dem Aufrufer übereinstimmen, der den Link erstellt hat. |
| Elicitation an Client- und Nutzeridentität binden | Server **MUSS** | Der Link und das versiegelte `requestState` sind an den Aufrufer gebunden. |
| Anmeldedaten werden nicht durch den Client übertragen; der Server sendet sie nicht an den Client | **MUSS** ([Abschnitt zu OAuth-Abläufen](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Das Tool-Ergebnis besagt nur, dass der Schlüssel auf dem Server geblieben ist. |
| Ablehnung und Abbruch behandeln | Server **MUSS** | Der Server verwirft den Link und gibt ein Fehlerergebnis zurück. |
| Außerhalb der Entwicklung HTTPS verwenden | Server **SOLLTE** | Loopback-HTTP ist nur für dieses Lab vorgesehen. |

Diese Entscheidungen dienen der Übung und sind keine Protokollregeln: Jeder Link funktioniert einmal und
läuft zusammen mit dem Anforderungsstatus nach zehn Minuten ab, und die Seite prüft `Host`
und `Origin` und sendet `no-store` sowie eine restriktive Content Security Policy.
Der URL-Modus verbindet sich mit einem Drittanbieterdienst; er dient nicht der Anmeldung beim MCP-Server.
Server **DÜRFEN NICHT** sich darauf verlassen, dass der URL-Modus Nutzer für sie selbst autorisiert.

### URL-Modus überprüfen

In `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Erwarte `Ran 27 tests` und `OK`. Tests antworten für die Person über injizierte
Callbacks und agieren mit einem lokalen HTTP-Client als Browser, sodass kein echter Browser
geöffnet wird.

| Was nachgewiesen wird | Tests in `test_url_mode.py` sofern nicht anders angegeben |
| --- | --- |
| Lokale Zustimmung erforderlich | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Exaktes Ziel und Zustimmung | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Kein Vorabruf | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Undurchsichtige Korrelationsdaten | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Geheimnis bleibt dem Client verborgen | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Erneuter Versuch für das Ergebnis; kein `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formular oder URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Ablehnung führt zu einem eindeutigen Misserfolg | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Derselbe Nutzer beginnt und schließt ab | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Unbekanntes `resultType` ist ungültig | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Paritätsübung (Java)

Portiere den URL-Modus-Client auf die moderne API des Java-SDKs
(`io.modelcontextprotocol.modern`). Eine ausgearbeitete Lösung findet sich im
[Java-URL-Modus-Client](solution/java/README.md). Er ist ausschließlich ein Client; er kommuniziert
mit dem Python `url_server.py`.

1. Gib `elicitation.url` in den Client-Funktionen jeder Anfrage an.
2. Wenn ein Tool `input_required` mit einer URL-Modus-Anfrage zurückgibt, gib den
   Servernamen, die vollständige URL und den Host aus und lies dann `open`, `decline`, oder
   `cancel`.
3. Öffne die URL erst nach `open`, indem du sie `java.awt.Desktop.browse` ausgibst oder
   druckst. Sende vom Client aus keine HTTP-Anfrage dorthin.
4. Wiederhole das ursprüngliche `tools/call` mit einer neuen Anforderungs-ID, denselben
   Argumenten, dem exakten `requestState`und `inputResponses.connect`.
5. Lehne jedes `resultType` ab, das nicht `complete` oder `input_required`.
6. Richte es auf `url_server.py --http` und prüfe, ob es dieselben
   `complete:` und `error: decline:` Zeilen wie der Python-Client ausgibt.

Die ausgearbeitete Lösung enthält vier JUnit-Tests, und `parity_check.py` führt sechs Szenarien aus
die die Java- und Python-Transkripte Zeile für Zeile vergleichen. Eine Lücke bleibt:
Java SDK 2.2.0 akzeptiert ein Ergebnis ohne `resultType` als `complete`, sogar von einem
Server vom 2026-07-28, und ein Paritätstest hält das fest. Das Öffnen eines echten Browsers ist
**NICHT VERIFIZIERT**; bei den automatisierten Prüfungen wird `--no-browser`.

## Was dies ersetzt

Elicitation verwendet das aktuelle
[MRTR-Muster](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Es macht veraltete Sampling- oder Roots-Payloads nicht zu empfohlenen APIs.
Für die Modellgenerierung verwende die vorhandenen
[Direkt-Provider-Clients](../03-llm-client/README.md) oder
[rufe ein Modell direkt auf (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Für Kontext verwende [Dokumentargumente mit Zulassungsliste](../17-stateless-core/README.md).
Siehe [wohin Lektion 3.14 verschoben wurde](../14-sampling/README.md) und die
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
- Der URL-Modus verwendet die installierten `mcp==2.3.0` Typen `ElicitRequestURLParams` und
  `InputRequiredResult` (`mcp_types/_types.py`). Die Client-Funktion stammt
  aus `ClientSession` (`mcp/client/session.py`), das Formular- und URL-Modi gemeinsam deklariert, sobald ein
  gesetzt `elicitation_callback` ist.
- Spezifikation: [Elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [Anfragen mit mehreren Roundtrips (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` Regeln](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  und [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Aufgezeichnete Durchläufe und Einschränkungen finden sich im [Migrationsbericht](../../working/mcp-2026-07-28-migration.md).
Zurück zum [Lernpfad des Moduls](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->