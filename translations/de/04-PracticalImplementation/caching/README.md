# Einen Katalog zwischenspeichern, ohne Daten verschiedener Mandanten gemeinsam zu nutzen

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzte Dauer:** 45–60 Minuten, ohne Einrichtung
und Downloads. Verwenden Sie CPython `3.13.17` und das offizielle `mcp` SDK `2.3.0`.

Schließen Sie vor dem Start die [Lektion zur Paginierung](../pagination/README.md).
ab. Sie verwendet dieselbe Katalogidee und dieselben Befehle.

Erfahren Sie, wie ein Server Clients mitteilt, wie lange ein Ergebnis aktuell bleibt und wer es
wiederverwenden darf. Beobachten Sie anschließend, wie der SDK-Client wiederholte Lesezugriffe aus seinem Cache bedient. Der ausführbare
Server [und](../../../../04-PracticalImplementation/caching/server.py) Client [verwenden das offizielle SDK.](../../../../04-PracticalImplementation/caching/client.py) Ein
TypeScript-Port [führt dieselben Szenarien mit dem](typescript/README.md) aus.
TypeScript-SDK

## Lernziele

- Legen Sie `ttlMs` und `cacheScope` für ein Ergebnis fest oder übernehmen Sie diese Werte aus einem serverweiten Hinweis.
- Sagen Sie voraus, welche Clientaufrufe den Server erreichen und welche aus dem Cache bedient werden,
  und weisen Sie dies durch Zählen der Anfragen nach.
- Wählen Sie `cache_mode` Werte für einen einzelnen Aufruf: `use`, `refresh`, oder `bypass`.
- Halten Sie private Ergebnisse innerhalb eines Autorisierungskontexts, wenn ein Cache-Speicher
  gemeinsam genutzt wird.
- Machen Sie einen aktuellen Eintrag ungültig, wenn eine Änderungsbenachrichtigung eintrifft, und speichern Sie niemals einen
  Mehrfach-Roundtrip- (MRTR-) Wiederholungsversuch im Cache.
- Messen Sie die Stabilität des Prompt-Präfixes unabhängig von der Trefferrate des Katalog-Caches.

## Warum zwischenspeichern?

Ein Client fragt dieselbe Liste oder Ressource oft viele Male ab: vor jedem
Modellzug, nach einer erneuten Verbindung oder wenn ein Benutzer ein Panel öffnet. Wenn sich die Antwort
nicht geändert hat, verschwenden jede Anfrage Zeit und Serverkapazität. Die
[Caching-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) ermöglicht es dem Server, einem vollständigen Ergebnis zwei Hinweise hinzuzufügen:

| Feld | Bedeutung | Beispiel in dieser Lektion |
| --- | --- | --- |
| `ttlMs` | Wie viele Millisekunden der Client das Ergebnis als aktuell betrachten darf. `0` bedeutet, dass es sofort veraltet ist. | Katalogliste: `60000`. Live-Status: `0`. |
| `cacheScope` | `"public"` wenn das Ergebnis keine benutzerspezifischen Daten enthält, `"private"` wenn doch. | Katalogelemente: `public`. Profil: `private`. |

Server **MÜSSEN** diese Hinweise in vollständige Ergebnisse aufnehmen von
`server/discover`, den vier Listenmethoden und `resources/read`. Ein
`input_required` Ergebnis aus einem
[Mehrfach-Roundtrip-Austausch](../../03-GettingStarted/18-multi-round-trip/README.md)
kann nicht zwischengespeichert werden.

### Eine TTL ist kein Abfrageintervall

Betrachten Sie `ttlMs` als Mindesthaltbarkeitsdatum, nicht als Wecker. Der Client prüft
die Aktualität, wenn er die Daten benötigt, und ruft sie nur erneut ab, wenn die Kopie veraltet ist.
Die Spezifikation besagt, dass Clients **NICHT SOLLTEN** die TTL als Abfrageintervall behandeln,
das automatische Abrufe im Hintergrund auslöst. Implementierungen, die sich dennoch für Abfragen entscheiden,
MÜSSEN **Zufallsstreuung und Backoff** anwenden.

Beim Test mit kaltem, warmem und abgelaufenem Cache wird Folgendes geprüft: Wenn ein Eintrag abläuft, ändert sich die
Anzahl der Anfragen erst, wenn Ihr Code den Eintrag erneut liest.

## Das vollständige Beispiel ausführen

Führen Sie in diesem Verzeichnis Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

aus. Der Client startet den Server als Unterprozess, liest einige Ressourcen mehr als
einmal und gibt die zurückgegebenen Werte aus. Jede Serverantwort enthält eine Zahl, die
bei jedem Lesezugriff, der den Server erreicht, erhöht wird. Eine wiederholte Zahl bedeutet, dass der
Client diesen Lesezugriff aus seinem Cache bedient hat:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Die tatsächliche Ausgabe erstreckt sich mit Einrückungen über mehrere Zeilen. So ist sie zu verstehen:

- Der zweite Lesezugriff auf das Element ist ein Cache-Treffer und gibt daher erneut Antwort 1 zurück.
- Der Live-Status hat `ttlMs: 0`, daher erreichen beide Lesezugriffe den Server.
- Beim dritten Lesezugriff auf das Profil wird `cache_mode="refresh"`verwendet. Antwort 5 wird abgerufen
  und gespeichert, sodass der vierte Lesezugriff erneut Antwort 5 verwendet.

Wenn PowerShell die Aktivierung blockiert, führen Sie `.\.venv\Scripts\python.exe` anstelle von
aus `python` bei jedem Befehl.

## Den Server verstehen

[server.py](../../../../04-PracticalImplementation/caching/server.py) verwendet das SDK auf niedriger Ebene `Server` und legt Hinweise auf zwei
Arten fest:

- **Serverweiter Hinweis.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  füllt beide Felder auf jeder `resources/list` Seite aus. Die Spezifikation verlangt, dass
  jede Seite einer Liste denselben `cacheScope`Wert verwendet; ein serverweiter Hinweis
  sorgt dafür.
- **Werte pro Ergebnis.** Der `resources/read` Handler gibt `ttl_ms` und
  `cache_scope` für jedes `ReadResourceResult`zurück, da jede URI
  andere Werte benötigt. Ein Feld, das der Handler festlegt, hat immer Vorrang vor einem serverweiten
  Hinweis.

| Ressource | `ttlMs` | `cacheScope` | Begründung |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Für alle gleich und ändert sich selten. |
| `account://profile` | `30000` | `private` | Der Inhalt hängt davon ab, wer fragt. |
| `status://live` | `0` | `private` | Ändert sich bei jedem Lesezugriff. |
| `report://export` | `30000` | `private` | Fragt zunächst über einen Mehrfach-Roundtrip-Austausch ein Format an. Der Client speichert es unabhängig von den Hinweisen nie im Cache. |

`resources/list` gibt diese sechs Ressourcen in Dreiergruppen zurück, sodass die zweite
Seite den Cursor `catalog-v1:3`hat. Der Profil- und Berichtstext nennt den
Aufrufer, der die Antwort `build_server(caller=...)` erhält. Dieses Argument steht stellvertretend für
die Identität, die Ihre Authentifizierungs-Middleware auflöst; standardmäßig ist dies „der
angemeldete Benutzer“.

Verwenden Sie `public` nur, wenn das Ergebnis keine auf den Aufrufer bezogenen Informationen enthält.
Ein gemeinsam genutztes Gateway oder ein Proxy kann ein öffentliches Ergebnis jedem Benutzer bereitstellen, selbst wenn die
ursprüngliche Anfrage authentifiziert war.

## Den Client verstehen

Das SDK `Client` speichert standardmäßig im Cache. `Client(server, mode="2026-07-28")` verwendet einen
privaten In-Memory-Speicher für diesen Client und beachtet die Hinweise des Servers. Behalten Sie
den Autorisierungskontext während der gesamten Lebensdauer des Clients unverändert bei, auch ohne gemeinsam genutzten Speicher. Übergeben Sie
, um das Caching zu deaktivieren. `cache=None` Der Client speichert nur Folgendes im Cache:

Die

- erste Seite **von** und `tools/list`, `prompts/list`, `resources/list`. Fortsetzungsseiten mit einem Cursor erreichen immer
  `resources/templates/list`den Server. Ein leerer String als Cursor gilt als Cursor und nicht als erste
  Seite.
  Ergebnisse, nach URI indiziert.
- `resources/read` Ein Aufruf mit

erreicht immer den Server und ersetzt anschließend den `meta` Cache-Eintrag.
Einen MRTR-Wiederholungsversuch niemals im Cache speichern

### Ein

Mehrfach-Roundtrip-Austausch [beantwortet eine Anfrage mit](../../03-GettingStarted/18-multi-round-trip/README.md)
, danach versucht der Client es erneut `resultType: "input_required"`mit
und `inputResponses` . Die Spezifikation besagt, dass Zwischenergebnisse `requestState`mit
nicht zwischengespeichert werden dürfen und keine `resultType: "input_required"` Caching-Hinweise enthalten. Sie besagt außerdem, dass Ergebnisse, die durch Wiederholen einer Anfrage über den
Mechanismus für Mehrfach-Roundtrip-Anfragen erzeugt wurden – also Anfragen mit
oder
`inputResponses` DÜRFEN NICHT `requestState`—**zwischengespeichert werden, da sie von** Eingaben abhängen, die nicht Teil des Cache-Schlüssels sind.
zeigt den Grund. Das endgültige Ergebnis enthält

`report://export` und `ttlMs: 30000` , aber der Text hängt vom gewählten Format ab.
`cacheScope: "private"`Wenn der Client es nur unter der URI zwischenspeichern würde, würde der nächste Lesezugriff die vorherige Antwort wiederverwenden, ohne erneut nachzufragen.
Der Python-SDK-Client befolgt diese Regel für Sie. Er speichert niemals ein Ergebnis im Cache, das über
erhalten wurde; ein Aufruf, dem Sie

oder
mitgeben, erreicht immer den Server, ohne den Cache zu lesen oder zu beschreiben. `input_required`Jede Runde zählt als echte Anfrage: Zwei
`input_responses` Lesezugriffe auf `request_state` erreichen den Server viermal.
Einen Cache-Modus wählen
Jeder cachefähige Aufruf akzeptiert einen `report://export` Liest den Cache?

### Schreibt in den Cache?

Verwendung `cache_mode`:

| `cache_mode` | Standard | Ja | Ja |
| --- | --- | --- | --- |
| `"use"` (Normale Lesezugriffe.) | Nein | Ja | Sie wissen, dass sich die Daten geändert haben, etwa nach einem eigenen Schreibvorgang. |
| `"refresh"` | Nein | Nein | Sie benötigen einmalig eine aktuelle Antwort, ohne den Cache zu beeinflussen. |
| `"bypass"` | Wenn Einträge entfernt werden | Eine TTL ist nicht der einzige Grund, warum ein Eintrag veraltet. Der Client entfernt Einträge außerdem: | Die erste Seite einer Liste, wenn ein Fortsetzungscursor |

### zurückgegeben wird. Die Spezifikation besagt, dass der Client alle gecachten Seiten verwerfen und von

vorn erneut abrufen SOLLTE, wenn ein Cursor ungültig wird.

- Eine Liste oder Ressource, wenn ein passendes Änderungsereignis über einen `-32602`
  (`Invalid Params`)Stream eintrifft. Die
  Lektion zu Abonnements **zeigt den Stream selbst.** Bei einer Änderungsbenachrichtigung ungültig machen
  Die Spezifikation besagt, dass eine Benachrichtigung, die eingeht, während eine relevante
- zwischengespeicherte Antwort noch aktuell ist, die Antwort
  `subscriptions/listen` ungültig macht
  [und sie sofort als veraltet gelten sollte. In](../../03-GettingStarted/19-subscriptions/README.md)
  treffen Änderungsbenachrichtigungen über einen

### Stream ein; Sie erhalten sie also nur,

während ein
Block geöffnet ist. **Im Python-SDK erfolgt diese Ungültigmachung** automatisch
. Sie müssen keinen `2026-07-28`Code zum Entfernen von Einträgen schreiben. Solange ein Listen-Stream geöffnet ist, entfernt der Client die passenden
Einträge, bevor Ihre Schleife das Ereignis empfängt: `subscriptions/listen` Ereignis
Vom SDK entfernte Einträge `client.listen(...)` Werkzeugliste geändert

Die gecachte **erste Seite.**. Promptliste geändert
Die gecachte
erste Seite.

| Ressourcenliste geändert | Die gecachten |
| --- | --- |
| und | ersten Seiten. Eine Listenänderung entfernt keine `tools/list` Einträge. |
| Ressource aktualisiert | Nur der gecachte `prompts/list` Eintrag für diese URI. |
| Der nächste Lesezugriff nach dem Ereignis erreicht den Server also genau einmal, und der darauffolgende Lesezugriff ist wieder ein Cache-Treffer. Wenn Sie auf andere Weise von einer Änderung erfahren, | etwa über einen Webhook, übergeben Sie beim nächsten Lesezugriff selbst `resources/list` . `resources/templates/list` bindet einen `resources/read` Handler an einen |
| In-Memory-Ereignisbus, sodass die Tests eine Änderung veröffentlichen können, während ein Eintrag | noch aktuell ist. `resources/read` Einen Cache-Speicher sicher gemeinsam nutzen |

Ein Gateway oder ein Host mit mehreren Benutzern, der einen Speicher gemeinsam nutzt, muss
Autorisierungs-
kontexte `cache_mode="refresh"` voneinander trennen, nicht nur Benutzer. Derselbe Betreff kann unterschiedliche Bereiche,

`build_server(bus=...)` Mandanten, Anmeldedaten oder effektive Berechtigungen haben. Die Spezifikation besagt, dass private `subscriptions/listen` Caches
nicht
über Autorisierungskontexte hinweg gemeinsam genutzt werden dürfen, auch nicht bei

## unterschiedlichen Zugriffstokens.

Der **Hilfsbaustein in
client.py**, erstellt eine Partition
aus Aussteller, Betreff, Mandant, Zielgruppe, effektiven Bereichen, Identität der Anmeldedaten und Überarbeitung der Autorisierungsrichtlinie. Er sortiert Bereiche vor dem Hashen der Felder, sodass ihre Reihenfolge die Partition nicht verändert.
Dieses ausführbare Konfigurationsbeispiel verwendet **Test-Fixtures** und keine echte
Authentifizierung. Füllen Sie in einer Anwendung jedes Feld aus vertrauenswürdiger Authentifizierungs- und Autorisierungs-Middleware aus, nachdem diese die Anmeldedaten überprüft und die effektiven Berechtigungen ermittelt hat:

ist bei einem benutzerdefinierten Speicher erforderlich. Verwenden Sie niemals nur die `AuthorizationContext` ID des Principals und vertrauen Sie auch nicht auf [, ein Werkzeugargument oder ungeprüfte Token-Ansprüche, um sie](../../../../04-PracticalImplementation/caching/client.py) auszuwählen. Das Hashen von Feldern überprüft keine Anmeldedaten und gewährt keine Berechtigungen.
ist ein undurchsichtiger Bezeichner, der von vertrauenswürdiger Middleware einer
einzelnen überprüften Anmeldeinformation zugewiesen wird. Ändern Sie ihn bei einer Token-Rotation, auch wenn Betreff und Bereiche unverändert bleiben. Nehmen Sie keine Bearer-Tokens in Cache-Schlüssel oder Protokolle auf.
ändert sich, wenn sich die effektive Autorisierung ändert, etwa wenn eine Berechtigung ohne neues Token entzogen wird. Dieses Beispiel verwendet eine bereichsbasierte Richtlinie; berücksichtigen Sie alle zusätzlichen Rollen oder Ansprüche, von denen Ihre Richtlinie abhängt, oder

deaktivieren Sie die Wiederverwendung des Caches, wenn Sie gleichwertige Kontexte nicht zuverlässig erkennen können. **Erstellen Sie ein neues**, mit der neuen Partition, sobald sich
eines
dieser Kontextfelder ändert, einschließlich reduzierter Bereiche für denselben Betreff.
Verwenden Sie den alten Client nach einer Autorisierungsänderung nicht weiter.

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` niemals
  die `clientInfo`diese
  Pflicht, einen neuen
- `credential_id` Client
  zu erstellen
  wenn sich
- `policy_revision` ändern
  einschließlich eingeschränkter Bereiche für denselben Betreff.
  Verwenden Sie den alten Client nach einer Autorisierungsänderung nicht weiter.
  Erstellen Sie bei jeder Änderung eines dieser Kontextfelder einen neuen Client.
- Achten Sie darauf, dass sich die Partition ändert, wenn sich die effektive Autorisierung ändert. `Client` Auch bei einer Token-Rotation muss die Kennung aktualisiert werden. **Verwenden Sie niemals Bearer-Tokens in Cache-Schlüsseln.** Vertrauen Sie ausschließlich geprüften Anmeldeinformationen.
  Die Wiederverwendung des Caches muss auf gleichwertige Kontexte beschränkt bleiben.
  Deaktivieren Sie das Caching, wenn Sie gleichwertige Kontexte nicht zuverlässig feststellen können.
- `target_id` identifiziert den Server. Bei einem benutzerdefinierten Store ist es erforderlich, wenn
  der Server keine URL ist, zum Beispiel ein stdio-Unterprozess.

Authentifiziere und autorisiere, bevor du im Cache gespeicherte private Daten nachschlägst. Eine TTL
verlängert nicht die Gültigkeit eines Anmeldedatensatzes und `cacheScope` ersetzt keine
Zugriffskontrollen pro Ressource. Die Profiltexte und Kontextwerte dieses Labs sind
Testdaten; das Lab implementiert weder einen Token-Validator noch einen Berechtigungsdienst.

> [!WARNING]
> `share_public=True` stellt Einträge bereit, die der Server als `"public"` für alle
> Partitionen gekennzeichnet hat, die diese Einstellung ebenfalls aktivieren. Aktiviere sie nur für Server, denen du zutraust,
> ihre Ergebnisse korrekt zu kennzeichnen. Ein fälschlich als öffentlich gekennzeichnetes privates Ergebnis würde
> zwischen Benutzern durchsickern. Private Einträge werden unabhängig von dieser Einstellung niemals gemeinsam genutzt.

## Anfragen zählen, die den Server erreichen

Ein Cache-Test, der nur den Clientzustand prüft, kann bestehen, obwohl der Client weiterhin
den Server aufruft oder die Daten eines Aufrufers einem anderen bereitstellt. Der Server des Labs
zeichnet jede Anfrage auf, die seine Handler erhalten, als `(method, cursor or
URI)` Paare in `Counters.requests`. Der TypeScript-Port führt dieselben Aufzeichnungen
in `RequestLog`. Jeder Test prüft diese Aufzeichnung und verwendet eine Testuhr,
statt auf den Ablauf einer TTL zu warten.

| Szenario | Anfragen, die den Server erreichen | Python-Test | TypeScript-Test |
| --- | --- | --- | --- |
| Kalter Lesezugriff | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Warmer Lesezugriff innerhalb der TTL | 0 weitere | Derselbe Test | Derselbe Test |
| Abgelaufener Lesezugriff | Beim nächsten Lesezugriff 1 weitere. Der Ablauf allein sendet nichts. | Derselbe Test | Derselbe Test |
| Unterschiedliche Cursor | 1 für die erste Seite, danach 1 für jeden Fortsetzungsaufruf, auch bei einem wiederholten Cursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Leerer Cursor `""` | 1, als Cursor gesendet. Die erste Seite aus dem Cache wird nicht bereitgestellt. | Derselbe Python-Test und [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Wechsel des Aufrufers bei gemeinsam genutztem Store | 1 pro Autorisierungskontext für das private Profil, also 2 für zwei Aufrufer. Keiner der Aufrufer sieht jemals den Eintrag des anderen. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Ressourcenliste geändert, während die Liste noch aktuell ist | 1 weitere, einmalig. Spätere Lesezugriffe sind wieder warm, und gelesene Einträge bleiben im Cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Ressource aktualisiert | 1 weitere, nur für diesen URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-Austausch oder vorbereiteter Wiederholungsversuch | Jede Runde, jedes Mal: 2 pro abgeschlossenem Lesezugriff, 1 pro vorbereitetem Wiederholungsversuch | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Der [TypeScript-Port](typescript/README.md) unterscheidet sich in einigen Punkten, die du
an den Zählwerten erkennen kannst. Sein Client durchläuft bei einem Aufruf ohne Cursor jede Seite
`listResources()` und speichert die zusammengeführte Liste im Cache; deshalb sendet ein kalter Listenabruf hier zwei
Anfragen. Er entfernt zwischengespeicherte Seiten nicht bei `-32602`, daher aktualisiert das Lab
sie selbst. Außerdem speichert sein `readResource()` auch ein über
`input_required`erreichtes Ergebnis im Cache; deshalb führt das TypeScript-Lab MRTR-Runden außerhalb des Caches aus.

### Die Stabilität des Prompt-Präfixes separat messen

Ein Treffer im Katalog-Cache spart eine MCP-Anfrage. Der Prompt-Cache eines Modellanbieters
spart etwas anderes: Er verwendet Arbeit nur dann erneut, wenn der Anfang des Prompts
bytegenau mit dem letzten Mal übereinstimmt. Das sind zwei unterschiedliche Werte, also
miss sie separat.

[client.py](../../../../04-PracticalImplementation/caching/client.py) rendert den Katalog für einen Modell-Prompt mit
`catalog_prompt_prefix()`. Es behält die Reihenfolge des Servers bei und lässt
alles weg, was sich bei jedem Abruf ändert. Über fünf Modell-Turns hinweg (kalt, warm, abgelaufen,
nach einer Listenänderung und dann wieder warm),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
werden beide Werte erfasst:

| Messwert | Ergebnis über fünf Turns | Grund |
| --- | --- | --- |
| Trefferrate des Katalog-Caches | 2 von 5 Lesezugriffen auf die erste Seite | Sowohl der Ablauf als auch die Listenänderung erzwingen einen erneuten Abruf. |
| Stabiles Prompt-Präfix | 1 unterschiedliches Präfix | Der Kataloginhalt hat sich nicht geändert, daher erzeugt ein erneuter Abruf dieselben Bytes. |
| Präfix mit Abrufzeitstempel | 5 unterschiedliche Präfixe | Ein einziger veränderlicher Wert verhindert die Wiederverwendung des Prompt-Caches, selbst bei einem Cache-Treffer. |

Eine niedrige Trefferrate des Katalog-Caches muss die Wiederverwendung des Prompt-Caches nicht beeinträchtigen, und eine
hohe Trefferrate garantiert sie nicht. Übung: Rendere modellseitig sichtbaren Text ausschließlich aus
dem Kataloginhalt, in einer stabilen Reihenfolge, und halte Zeitstempel und Anfrage-IDs
aus dem Prompt-Präfix heraus. Prompt-Caching gehört zum Modellanbieter,
nicht zu MCP, und dieses Lab ruft kein Modell auf und misst auch nicht den Cache eines Anbieters.

### Nachweisen, dass der Isolationstest fehlschlagen kann

Übung: Nachdem du einen Isolationstest geschrieben hast, beschädige den geschützten Code und
prüfe, ob der Test aus dem erwarteten Grund fehlschlägt. Ändere in
[client.py](../../../../04-PracticalImplementation/caching/client.py), `cache_partition()` so, dass
für jeden Kontext dieselbe Zeichenfolge zurückgegeben wird, und führe dann Folgendes aus:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob erhält nun Alices zwischengespeichertes Profil, und der Test schlägt fehl. Die Ausgabe
enthält:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Mach die Änderung rückgängig und führe den Test erneut aus, bevor du weitermachst. Ein Test, der mit einer konstanten Partition weiterhin
besteht, weist nicht nach, dass Aufrufer voneinander getrennt bleiben.

## Verhalten überprüfen

Die [Caching-Tests](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) führen echte SDK
-Clients gegen diesen Server aus. Sie verwenden eine Testuhr, statt zu warten. Sie
überprüfen Folgendes:

- Der Listenhinweis wird bis zum exakten Ablauf von `ttlMs` beachtet und danach durch einen erneuten Abruf aktualisiert.
- Fortsetzungsseiten erreichen immer den Server, und ein veralteter Cursor entfernt die
  zwischengespeicherte erste Seite.
- `ttlMs: 0`, `refresh`, und `bypass` verhalten sich wie oben in der Tabelle beschrieben.
- In einem gemeinsam genutzten Store ruft ein zweiter Prinzipal private Ergebnisse erneut ab. Wenn
  `share_public` bei beiden Clients aktiviert ist, werden öffentliche Ergebnisse wiederverwendet,
  private hingegen nicht.
- Derselbe Betreff verwendet einen privaten Eintrag nur mit demselben Autorisierungskontext erneut.
  Reduzierte Berechtigungsumfänge, ein erneuertes Anmeldedatum, eine geänderte Richtlinienrevision
  oder ein anderer Mandant erzwingen jeweils einen erneuten Abruf, auch wenn `share_public=True`.
- Kalte, warme und abgelaufene Lesezugriffe, unterschiedliche Cursor, ein Aufruferwechsel, eine Listenänderung, eine Ressourcenaktualisierung und MRTR-Runden senden genau die in der
  Tabelle mit den Anforderungszahlen
  [dokumentierten Anfragen.](#count-the-requests-that-reach-the-server).
- Die Stabilität des Prompt-Präfixes wird getrennt von der Trefferrate des Katalog-Caches gemessen:
  ein Präfix über fünf Turns, während nur zwei davon den Cache treffen.
- Der dokumentierte Client gibt die zuvor gezeigte Ausgabe aus.

Die [Paginierungstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) prüfen, dass
ein leerer Cursor und ein nicht angegebener Cursor unterschiedlich behandelt werden.

Führe in diesem Verzeichnis die Python-Test-Suite aus:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Um dieselben Szenarien in TypeScript auszuführen, folge dem
[TypeScript-Port](typescript/README.md).

## Weiterlernen

**Prüfen:** Ein Server gibt `ttlMs: 300000` für `tools/list`zurück. Sollte dein
Client `tools/list` alle fünf Minuten eine Anfrage stellen? Nein. Die TTL gibt an, wie
lange seine Kopie aktuell bleibt. Rufe die Liste erneut ab, wenn du sie das nächste Mal benötigst und die
Kopie veraltet ist.

Lerne als Nächstes in der Lektion zu
[Abonnements](../../03-GettingStarted/19-subscriptions/README.md), wie Änderungsereignisse das Abfragen ersetzen, oder
kehre zurück zur [praktischen Implementierung](../README.md).

## Herkunft der Quellen

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, und `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` sowie `@modelcontextprotocol/server@2.4.0`
  für den [TypeScript-Port](typescript/README.md).
- [Caching-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  und dem [Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Paginierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->