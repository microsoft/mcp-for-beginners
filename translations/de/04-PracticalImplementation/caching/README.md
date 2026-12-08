# Einen Katalog zwischenspeichern, ohne Mandantendaten weiterzugeben

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzte Dauer:** 45–60 Minuten, ohne Einrichtung
und Downloads. Verwenden Sie CPython `3.13.17` und das offizielle `mcp` SDK `2.3.0`.

Schließen Sie vor dem Start die [Lektion zur Paginierung ab](../pagination/README.md).
Sie verwendet dieselbe Katalogidee und dieselben Befehle.

Erfahren Sie, wie ein Server Clients mitteilt, wie lange ein Ergebnis aktuell bleibt und wer es
wiederverwenden darf. Beobachten Sie dann, wie der SDK-Client wiederholte Lesezugriffe aus seinem Cache bedient. Der
ausführbare [Server](../../../../04-PracticalImplementation/caching/server.py) und der [Client](../../../../04-PracticalImplementation/caching/client.py) verwenden das offizielle SDK.
Eine [TypeScript-Portierung](typescript/README.md) führt dieselben Szenarien mit dem
TypeScript SDK aus.

## Lernziele

- Setzen Sie `ttlMs` und `cacheScope` für ein Ergebnis oder übernehmen Sie sie aus einem serverweiten Hinweis.
- Sagen Sie voraus, welche Client-Aufrufe den Server erreichen und welche aus dem Cache bedient werden,
  und weisen Sie dies durch Zählen der Anfragen nach.
- Wählen Sie `cache_mode` Werte für einen einzelnen Aufruf: `use`, `refresh`, oder `bypass`.
- Halten Sie private Ergebnisse innerhalb eines Autorisierungskontexts, wenn ein Cache-Speicher
  gemeinsam genutzt wird.
- Invalidieren Sie einen noch aktuellen Eintrag, wenn eine Änderungsbenachrichtigung eintrifft, und speichern Sie niemals
  einen (MRTR) Wiederholungsversuch mit mehreren Roundtrips im Cache.
- Messen Sie die Stabilität des Prompt-Präfixes getrennt von der Trefferquote des Katalog-Caches.

## Warum ein Cache?

Ein Client fragt dieselbe Liste oder Ressource häufig mehrmals ab: vor jedem
Modell-Turn, nach einer erneuten Verbindung oder wenn ein Benutzer ein Panel öffnet. Hat sich die Antwort
nicht geändert, verschwendet jede Anfrage Zeit und Serverkapazität. Die
[Caching-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) erlaubt dem Server, einem vollständigen Ergebnis zwei Hinweise hinzuzufügen:

| Feld | Bedeutung | Beispiel in dieser Lektion |
| --- | --- | --- |
| `ttlMs` | Wie viele Millisekunden der Client das Ergebnis als aktuell betrachten darf. `0` bedeutet sofort veraltet. | Katalogliste: `60000`. Live-Status: `0`. |
| `cacheScope` | `"public"` wenn das Ergebnis keine benutzerspezifischen Daten enthält, `"private"` wenn doch. | Katalogelemente: `public`. Profil: `private`. |

Server **müssen** diese Hinweise in vollständige Ergebnisse von
`server/discover`, den vier Listenmethoden und `resources/read`aufnehmen. Ein
`input_required` Ergebnis aus einem
[Austausch mit mehreren Roundtrips](../../03-GettingStarted/18-multi-round-trip/README.md)
kann nicht zwischengespeichert werden.

### Eine TTL ist kein Abfrageintervall

Betrachten Sie `ttlMs` als Mindesthaltbarkeitsdatum, nicht als Wecker. Der Client prüft die
Aktualität, wenn er die Daten benötigt, und ruft sie nur erneut ab, wenn die Kopie veraltet ist.
Die Spezifikation besagt, dass Clients die TTL **NICHT ALS ABFRAGEINTERVALL BEHANDELN SOLLTEN** , das automatische erneute Abrufe
im Hintergrund auslöst. Implementierungen, die sich dennoch
für regelmäßige Abfragen entscheiden, **MÜSSEN** Jitter und Backoff anwenden.

Der Test mit leerem, gefülltem und abgelaufenem Cache prüft dies: Wenn ein Eintrag abläuft,
ändert sich die Anzahl der Anfragen erst, wenn Ihr Code den Eintrag erneut liest.

## Das vollständige Beispiel ausführen

Verwenden Sie in diesem Verzeichnis Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Der Client startet den Server als Unterprozess, liest einige Ressourcen mehr als
einmal und gibt die erhaltenen Ergebnisse aus. Jede Serverantwort enthält eine Zahl, die
mit jedem Lesezugriff steigt, der den Server erreicht. Eine wiederholte Zahl bedeutet, dass der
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

Die tatsächliche Ausgabe ist eingerückt und erstreckt sich über mehr Zeilen. Lesen Sie sie wie folgt:

- Der zweite Lesezugriff auf das Element ist ein Cache-Treffer und wiederholt daher Antwort 1.
- Der Live-Status hat `ttlMs: 0`, sodass beide Lesezugriffe den Server erreichen.
- Der dritte Lesezugriff auf das Profil verwendet `cache_mode="refresh"`. Er ruft Antwort 5 ab
  und speichert sie, sodass der vierte Lesezugriff Antwort 5 wiederverwendet.

Wenn PowerShell die Aktivierung blockiert, führen Sie `.\.venv\Scripts\python.exe` anstelle
von `python` für jeden Befehl aus.

## Den Server verstehen

[server.py](../../../../04-PracticalImplementation/caching/server.py) verwendet die Low-Level-SDK-Komponente `Server` und setzt Hinweise auf zwei
Arten:

- **Serverweiter Hinweis.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  füllt beide Felder auf jeder `resources/list` Seite aus. Die Spezifikation verlangt,
  dass jede Seite einer Liste denselben Wert für `cacheScope`verwendet; ein serverweiter Hinweis
  gewährleistet dies.
- **Werte pro Ergebnis.** Der `resources/read` Handler gibt `ttl_ms` und
  `cache_scope` für jedes `ReadResourceResult`zurück, da jeder URI
  andere Werte benötigt. Ein vom Handler gesetztes Feld hat stets Vorrang vor einem serverweiten
  Hinweis.

| Ressource | `ttlMs` | `cacheScope` | Warum |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Für alle gleich und ändert sich selten. |
| `account://profile` | `30000` | `private` | Der Inhalt hängt davon ab, wer anfragt. |
| `status://live` | `0` | `private` | Ändert sich bei jedem Lesezugriff. |
| `report://export` | `30000` | `private` | Fragt zunächst über einen Austausch mit mehreren Roundtrips ein Format ab. Der Client speichert das Ergebnis unabhängig von den Hinweisen niemals im Cache. |

`resources/list` gibt diese sechs Ressourcen in Gruppen von je drei zurück, sodass die zweite
Seite den Cursor `catalog-v1:3`hat. Der Profil- und der Berichtstext nennen den
Aufrufer, den `build_server(caller=...)` erhält. Dieses Argument steht für
die Identität, die Ihre Authentifizierungs-Middleware ermittelt; standardmäßig ist es „der
angemeldete Benutzer“.

Wählen Sie `public` nur, wenn das Ergebnis nichts Aufruferspezifisches enthält.
Ein gemeinsam genutztes Gateway oder ein Proxy kann ein öffentliches Ergebnis jedem Benutzer bereitstellen, selbst wenn die
ursprüngliche Anfrage authentifiziert war.

## Den Client verstehen

Die SDK-Komponente `Client` speichert standardmäßig im Cache. `Client(server, mode="2026-07-28")` verwendet einen
privaten In-Memory-Speicher für diesen Client und berücksichtigt die Hinweise des Servers. Halten Sie
den Autorisierungskontext während der gesamten Lebensdauer des Clients unverändert, auch ohne einen
gemeinsam genutzten Speicher. Übergeben Sie `cache=None` , um das Caching auszuschalten.

Der Client speichert nur:

- Die **erste Seite** von `tools/list`, `prompts/list`, `resources/list`und
  `resources/templates/list`. Folgeseiten mit einem Cursor erreichen immer
  den Server. Ein Cursor mit leerem String zählt als Cursor, nicht als erste
  Seite.
- `resources/read` Ergebnisse, nach URI verschlüsselt.

Ein Aufruf, der `meta` übergibt, erreicht immer den Server und ersetzt anschließend den
Cache-Eintrag.

### Einen MRTR-Wiederholungsversuch niemals zwischenspeichern

Ein [Austausch mit mehreren Roundtrips](../../03-GettingStarted/18-multi-round-trip/README.md)
beantwortet eine Anfrage mit `resultType: "input_required"`, woraufhin der Client es erneut
mit `inputResponses` und `requestState`versucht. Die Spezifikation besagt, dass Zwischen-
ergebnisse mit `resultType: "input_required"` nicht zwischengespeichert werden können und keine
Caching-Hinweise enthalten. Sie besagt auch, dass Ergebnisse, die durch die Wiederholung einer Anfrage über
den Mechanismus für Anfragen mit mehreren Roundtrips entstehen – also Anfragen mit
`inputResponses` oder `requestState`—**NICHT** zwischengespeichert werden dürfen, da sie von
Eingaben abhängen, die nicht Teil des Cache-Schlüssels sind.

`report://export` zeigt, warum. Das Endergebnis enthält `ttlMs: 30000` und
`cacheScope: "private"`, aber der Text hängt vom gewählten Format ab.
Wenn der Client das Ergebnis allein unter dem URI zwischenspeichern würde, würde der nächste Lesezugriff
die vorherige Antwort verwenden, ohne erneut nachzufragen.

Der Python-SDK-Client befolgt diese Regel für Sie. Er speichert niemals ein Ergebnis zwischen,
das über `input_required`erreicht wurde, und ein Aufruf, den Sie mit
`input_responses` oder `request_state` vorbelegen, erreicht immer den Server, ohne
den Cache zu lesen oder zu beschreiben. Jede Runde zählt als echte Anfrage: Zwei
Lesezugriffe auf `report://export` erreichen den Server viermal.

### Einen Cache-Modus wählen

Jeder zwischenspeicherbare Aufruf akzeptiert einen `cache_mode`:

| `cache_mode` | Liest den Cache? | Schreibt in den Cache? | Verwenden, wenn |
| --- | --- | --- | --- |
| `"use"` (Standard) | Ja | Ja | Normale Lesezugriffe. |
| `"refresh"` | Nein | Ja | Sie wissen, dass sich die Daten geändert haben, etwa nach einem eigenen Schreibzugriff. |
| `"bypass"` | Nein | Nein | Sie einmalig eine aktuelle Antwort benötigen, ohne den Cache zu verändern. |

### Wann Einträge entfernt werden

Ein Eintrag kann nicht nur durch eine TTL veralten. Der Client entfernt außerdem:

- Die erste Seite einer Liste, wenn ein Fortsetzungscursor `-32602`
  (`Invalid Params`)zurückgibt. Laut Spezifikation
  SOLLTE der Client, wenn ein Cursor ungültig wird, **alle** zwischengespeicherten Seiten verwerfen und die Daten
  von Anfang an erneut abrufen.
- Eine Liste oder Ressource, wenn ein passendes Änderungsereignis über einen
  `subscriptions/listen` Stream eintrifft. Die
  [Lektion zu Abonnements](../../03-GettingStarted/19-subscriptions/README.md)
  zeigt den Stream selbst.

### Bei einer Änderungsbenachrichtigung invalidieren

Laut Spezifikation gilt: Wenn eine relevante Benachrichtigung eingeht, während eine
zwischengespeicherte Antwort noch aktuell ist, **invalidiert** die Benachrichtigung
die Antwort und sie sollte sofort als veraltet gelten. In `2026-07-28`treffen
Änderungsbenachrichtigungen über einen `subscriptions/listen` Stream ein. Sie erhalten sie daher nur,
solange ein `client.listen(...)` Block offen ist.

Im Python SDK erfolgt diese Invalidierung **automatisch**. Sie müssen keinen
Code zum Entfernen schreiben. Solange ein Listen-Stream offen ist, entfernt der Client die passenden
Einträge, bevor Ihre Schleife das Ereignis erhält:

| Ereignis | Vom SDK entfernte Einträge |
| --- | --- |
| Tool-Liste geändert | Die zwischengespeicherte `tools/list` erste Seite. |
| Prompt-Liste geändert | Die zwischengespeicherte `prompts/list` erste Seite. |
| Ressourcenliste geändert | Die zwischengespeicherten ersten Seiten von `resources/list` und `resources/templates/list` . Eine Listenänderung entfernt keine `resources/read` Einträge. |
| Ressource aktualisiert | Nur der zwischengespeicherte `resources/read` Eintrag für diesen URI. |

Der nächste Lesezugriff nach dem Ereignis erreicht den Server also genau einmal;
der darauffolgende wird wieder aus dem Cache bedient. Wenn Sie auf anderem Weg von einer Änderung erfahren,
etwa durch einen Webhook, übergeben Sie beim nächsten Lesezugriff selbst `cache_mode="refresh"` .

`build_server(bus=...)` verbindet einen `subscriptions/listen` Handler mit einem
In-Memory-Ereignisbus, sodass die Tests eine Änderung veröffentlichen können, während ein Eintrag
noch aktuell ist.

## Einen Cache-Speicher sicher gemeinsam nutzen

Ein Gateway oder Mehrbenutzer-Host, der einen Speicher gemeinsam nutzt, muss **Autorisierungs-
kontexte**, trennen, nicht nur Benutzer. Derselbe Subject kann unterschiedliche Scopes,
Mandanten, Zugangsdaten oder effektive Berechtigungen haben. Laut Spezifikation
dürfen private Caches **nicht** über Autorisierungskontexte hinweg gemeinsam genutzt werden, auch nicht bei
unterschiedlichen Zugriffstoken.

Die Hilfsfunktion `AuthorizationContext` in [client.py](../../../../04-PracticalImplementation/caching/client.py) erstellt eine Partition
aus Aussteller, Subject, Mandant, Audience, effektiven Scopes, Identität der
Zugangsdaten und Revision der Autorisierungsrichtlinie. Sie sortiert die Scopes vor dem Hashen
der Felder, sodass deren Reihenfolge die Partition nicht verändert.

Dieses ausführbare Konfigurationsbeispiel verwendet **Test-Fixtures**, keine echte
Authentifizierung. Befüllen Sie in einer Anwendung jedes Feld aus vertrauenswürdiger
Authentifizierungs- und Autorisierungs-Middleware, nachdem diese die Zugangsdaten validiert
und die effektiven Berechtigungen ermittelt hat:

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

- `partition` ist bei einem benutzerdefinierten Speicher erforderlich. Verwenden Sie dafür niemals nur die Prinzipal-ID
  und vertrauen Sie bei der Auswahl weder `clientInfo`noch einem Tool-Argument oder nicht validierten Token-Claims.
  Das Hashen von Feldern validiert keine Zugangsdaten und erteilt keine Berechtigung.
- `credential_id` ist ein opaker Bezeichner, den vertrauenswürdige Middleware
  einem validierten Berechtigungsnachweis zuweist. Ändern Sie ihn bei einer Token-Rotation, selbst wenn Subject
  und Scopes unverändert bleiben. Legen Sie keine Bearer-Token in Cache-Schlüsseln oder Protokollen ab.
- `policy_revision` ändert sich, wenn sich die effektive Autorisierung ändert, etwa beim
  Entzug einer Berechtigung ohne neues Token. Dieses Beispiel verwendet eine Scope-basierte
  Richtlinie; beziehen Sie alle zusätzlichen Rollen oder Claims ein, von denen Ihre Richtlinie abhängt, oder
  deaktivieren Sie die Cache-Wiederverwendung, wenn Sie gleichwertige Kontexte nicht zuverlässig identifizieren können.
- Erstellen Sie ein neues `Client` mit der neuen Partition, sobald sich **eines** dieser
  Kontextfelder ändert, auch bei reduzierten Scopes für dasselbe Subject.
  Verwenden Sie den alten Client nach einer Autorisierungsänderung nicht weiter.
- `target_id` identifiziert den Server. Dies ist bei einem benutzerdefinierten Speicher erforderlich, wenn
  der Server keine URL ist, beispielsweise ein stdio-Unterprozess.

Authentifizieren und autorisieren Sie vor dem Nachschlagen zwischengespeicherter privater Daten. Eine TTL
verlängert nicht die Gültigkeit eines Berechtigungsnachweises, und `cacheScope` ersetzt keine
Zugriffskontrollen für einzelne Ressourcen. Der Profiltext und die Kontextwerte dieses Labs sind
Fixtures; das Lab implementiert weder einen Token-Validator noch einen Berechtigungsdienst.

> [!WARNING]
> `share_public=True` stellt Einträge, die der Server als `"public"` markiert hat, jeder
> Partition bereit, die dies ebenfalls aktiviert hat. Aktivieren Sie dies nur für Server, denen Sie zutrauen,
> ihre Ergebnisse korrekt zu kennzeichnen. Ein falsch gekennzeichnetes privates Ergebnis würde
> zwischen Benutzern offengelegt. Private Einträge werden unabhängig von dieser Einstellung niemals geteilt.

## Anfragen zählen, die den Server erreichen

Ein Cache-Test, der nur den Client-Zustand prüft, kann erfolgreich sein, obwohl der Client weiterhin
den Server aufruft oder einem Aufrufer die Daten eines anderen bereitstellt. Der
Server des Labs erfasst jede Anfrage, die seine Handler erhalten, als `(method, cursor or
URI)` Paare in `Counters.requests`. Die TypeScript-Portierung führt dieselbe Aufzeichnung
in `RequestLog`. Jeder Test prüft diese Aufzeichnung und verwendet eine Testuhr,
statt auf den Ablauf einer TTL zu warten.

| Szenario | Anfragen, die den Server erreichen | Python-Test | TypeScript-Test |
| --- | --- | --- | --- |
| Lesezugriff bei leerem Cache | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Lesezugriff innerhalb der TTL bei gefülltem Cache | 0 weitere | Derselbe Test | Derselbe Test |
| Lesezugriff nach Ablauf | 1 weitere beim nächsten Lesezugriff. Der Ablauf allein sendet nichts. | Derselbe Test | Derselbe Test |
| Unterschiedliche Cursor | 1 für die erste Seite, dann 1 für jeden Fortsetzungsaufruf, auch bei wiederholtem Cursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Leerer Cursor `""` | 1, als Cursor gesendet. Die zwischengespeicherte erste Seite wird nicht zurückgegeben. | Derselbe Python-Test und [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Aufruferwechsel bei gemeinsam genutztem Speicher | 1 pro Autorisierungskontext für das private Profil, also 2 für zwei Aufrufer. Keiner der Aufrufer sieht jemals den Eintrag des anderen. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Ressourcenliste geändert, während die Liste aktuell ist | Einmalig 1 weitere. Spätere Lesezugriffe werden wieder aus dem Cache bedient, und gelesene Einträge bleiben zwischengespeichert. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Ressource aktualisiert | 1 weitere nur für diesen URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-Austausch oder vorbelegter Wiederholungsversuch | Jede Runde, jedes Mal: 2 pro abgeschlossenem Lesezugriff, 1 pro vorbelegtem Wiederholungsversuch | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Die [TypeScript-Portierung](typescript/README.md) weist einige Unterschiede auf, die Sie
an den Zahlen erkennen können. Ihr Client durchläuft bei einem Lesezugriff ohne Cursor alle Seiten
`listResources()` Aufruf und speichert die kombinierte Liste im Cache, sodass ein erster Listenabruf ohne Cache
hier zwei Anfragen sendet. Zwischengespeicherte Seiten werden bei `-32602`nicht entfernt, daher aktualisiert das Lab
sie selbst. Sein `readResource()` speichert auch ein Ergebnis im Cache, das über
`input_required`erreicht wurde. Daher führt das TypeScript-Lab MRTR-Runden außerhalb des Caches aus.

### Stabilität des Prompt-Präfixes separat messen

Ein Treffer im Katalog-Cache spart eine MCP-Anfrage. Der Prompt-Cache eines Modellanbieters
spart etwas anderes: Er verwendet geleistete Arbeit nur wieder, wenn der Anfang des Prompts
Byte für Byte mit dem letzten Mal übereinstimmt. Das sind zwei verschiedene Kennzahlen,
messen Sie sie daher separat.

[client.py](../../../../04-PracticalImplementation/caching/client.py) bereitet den Katalog für einen Modell-Prompt auf mit
`catalog_prompt_prefix()`. Dabei bleibt die Reihenfolge des Servers erhalten und
alles, was sich bei jedem Abruf ändert, wird weggelassen. Über fünf Modellaufrufe hinweg (ohne Cache, mit Cache, nach Ablauf,
nach einer Listenänderung und erneut mit Cache),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
erfasst beide Kennzahlen:

| Kennzahl | Ergebnis über fünf Aufrufe | Warum |
| --- | --- | --- |
| Trefferrate des Katalog-Caches | 2 von 5 Lesezugriffen auf die erste Seite | Sowohl der Ablauf als auch die Listenänderung erzwingen einen erneuten Abruf. |
| Stabiles Prompt-Präfix | 1 unterschiedliches Präfix | Der Kataloginhalt hat sich nicht geändert, daher erzeugt ein erneuter Abruf dieselben Bytes. |
| Präfix mit Abrufzeitstempel | 5 unterschiedliche Präfixe | Ein veränderlicher Wert verhindert die Wiederverwendung des Prompt-Caches, selbst bei einem Cache-Treffer. |

Eine niedrige Trefferrate im Katalog-Cache muss die Wiederverwendung des Prompt-Caches nicht beeinträchtigen, und eine
hohe Trefferrate garantiert sie nicht. Praxistipp: Bereiten Sie den Text für das Modell ausschließlich aus
dem Kataloginhalt in einer stabilen Reihenfolge auf und halten Sie Zeitstempel und Anfrage-
IDs aus dem Prompt-Präfix heraus. Prompt-Caching ist Sache des Modellanbieters,
nicht von MCP. Dieses Lab ruft kein Modell auf und misst keinen Cache eines Anbieters.

### Nachweisen, dass der Isolationstest fehlschlagen kann

Praxistipp: Verändern Sie nach dem Schreiben eines Isolationstests den dadurch geschützten Code so, dass er fehlerhaft ist, und
prüfen Sie, ob der Test aus dem erwarteten Grund fehlschlägt. Ändern Sie in
[client.py](../../../../04-PracticalImplementation/caching/client.py)die Funktion `cache_partition()` so, dass sie für
jeden Kontext dieselbe Zeichenfolge zurückgibt, und führen Sie dann Folgendes aus:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob erhält nun Alices zwischengespeichertes Profil und der Test schlägt fehl. Die Ausgabe
enthält:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Machen Sie die Änderung rückgängig und führen Sie den Test erneut aus, bevor Sie fortfahren. Ein Test, der auch
mit einer konstanten Partition noch besteht, beweist nicht, dass Aufrufer voneinander getrennt bleiben.

## Verhalten überprüfen

Die [Caching-Tests](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) führen echte SDK-
Clients gegen diesen Server aus. Sie verwenden eine Testuhr, statt zu warten. Sie
überprüfen Folgendes:

- Der Listenhinweis wird berücksichtigt, bis genau `ttlMs` vergangen ist; danach wird die Liste erneut abgerufen.
- Folgeseiten erreichen immer den Server, und ein veralteter Cursor entfernt die
  zwischengespeicherte erste Seite.
- `ttlMs: 0`, `refresh`und `bypass` verhalten sich wie in der Tabelle oben beschrieben.
- In einem gemeinsamen Speicher ruft ein zweiter Principal private Ergebnisse erneut ab. Ist
  `share_public` auf beiden Clients aktiviert, werden öffentliche Ergebnisse wiederverwendet,
  private hingegen nicht.
- Dasselbe Subjekt verwendet einen privaten Eintrag nur bei gleichem Autorisierungs-
  kontext wieder. Reduzierte Scopes, ein ausgetauschtes Credential, eine geänderte Policy-Revision
  oder ein anderer Tenant erzwingen jeweils einen erneuten Abruf, selbst mit `share_public=True`.
- Lesezugriffe ohne Cache, mit Cache und nach Ablauf, unterschiedliche Cursor, ein Wechsel des Aufrufers, eine Listen-
  änderung, eine Ressourcenaktualisierung und MRTR-Runden senden genau die Anfragen aus der
  [Tabelle zur Anzahl der Anfragen](#count-the-requests-that-reach-the-server).
- Die Stabilität des Prompt-Präfixes wird separat von der Trefferrate des Katalog-Caches
  gemessen: ein Präfix über fünf Aufrufe hinweg, obwohl nur zwei davon Cache-Treffer sind.
- Der dokumentierte Client gibt die zuvor gezeigte Ausgabe aus.

Die [Paginierungstests](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) prüfen, ob
ein leerer und ein ausgelassener Cursor getrennt behandelt werden.

Führen Sie in diesem Verzeichnis die Python-Testsuite aus:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Um dieselben Szenarien in TypeScript auszuführen, folgen Sie der
[TypeScript-Portierung](typescript/README.md).

## Weiterlernen

**Kontrollfrage:** Ein Server gibt `ttlMs: 300000` für `tools/list`zurück. Sollte Ihr
Client `tools/list` alle fünf Minuten aufrufen? Nein. Die TTL gibt dem Client an, wie
lange seine Kopie aktuell bleibt. Rufen Sie die Liste erneut ab, wenn Sie sie das nächste Mal benötigen und die
Kopie veraltet ist.

Erfahren Sie als Nächstes, wie Änderungsereignisse das Polling ersetzen, in der
[Lektion zu Abonnements](../../03-GettingStarted/19-subscriptions/README.md), oder
kehren Sie zurück zur [praktischen Umsetzung](../README.md).

## Quellen

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`und `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` und `@modelcontextprotocol/server@2.4.0`
  für die [TypeScript-Portierung](typescript/README.md).
- [Caching-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  und das [Changelog vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Paginierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->