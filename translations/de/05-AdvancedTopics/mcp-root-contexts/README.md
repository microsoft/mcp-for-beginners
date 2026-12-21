# Expliziter Kontext und serverseitig ausgestellte Handles

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Das Beispiel verwendet Python **3.13.17** und das offizielle `mcp` SDK **2.3.0**.

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads,
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
ab und bereiten Sie die [lokale Testumgebung](../README.md#run-and-validate).
Ein Handle ist ein opaker Bezeichner, der auf serverseitig gespeicherten Zustand verweist. OS steht für
Betriebssystem.

## Lernziele

- Kontext explizit über Tool-Argumente und Ressourcen-URIs weitergeben.
- Kontextauswahl von der Berechtigung zum Zugriff auf Daten unterscheiden.
- Einen opaken Kontext-Handle erstellen, verwenden, ablaufen lassen und widerrufen.
- Zustände über mehrere Aufrufe hinweg ohne Protokollsitzungen entwerfen.

## Warum dies Roots ersetzt

Eine Anwendung muss häufig mehrere Aufrufe auf dasselbe Dokument beziehen. Das
erfordert nicht, dass ein Client Dateisystem-Stammverzeichnisse bekannt gibt oder ein Server sich
an eine initialisierte Verbindung erinnert. Wählen Sie eines von drei aktuellen Mustern:

| Anforderung | Muster |
| --- | --- |
| Kleiner Kontext | Einen zugelassenen Dokumentnamen als Argument übergeben |
| Adressierbarer Inhalt | Lesen `lesson://documents/weather` |
| Zustand über Aufrufe hinweg | Einen vom Server erzeugten opaken Handle als Argument übergeben |

Weder eine URI noch ein Handle ist eine Autorisierungsentscheidung. Ein angegebener Dateisystem-
pfad gewährt keine Berechtigung, diesen Pfad zu lesen.

## Führe das Beispiel aus

Ausgehend von `05-AdvancedTopics`installieren Sie die [versionsfixierten Anforderungen](../../../../05-AdvancedTopics/requirements.txt)
in einer virtuellen Umgebung und führen Sie anschließend Folgendes aus:

```powershell
python samples\advanced_client.py
```

Der [Server](../../../../05-AdvancedTopics/samples/advanced_server.py) verwendet eine kleine Allowlist für öffentliche Dokumente
anstatt beliebige Dateisystempfade zu akzeptieren. Der
[Client](../../../../05-AdvancedTopics/samples/advanced_client.py) öffnet `weather`, übergibt das zurückgegebene
Handle an `read_context`, und schließt es in einem `finally` Block. Es verwendet
`Client(..., mode="2026-07-28")`; es gibt keinen Initialisierungs-Handshake.

Der `ContextStore` bindet jedes Handle an den lokalen OS-Prinzipal und lässt es
nach 60 Sekunden ablaufen und prüft bei jedem Lesevorgang erneut die Dokument-Allowlist. Ein Widerruf
entfernt das Handle. Unbekannte, abgelaufene, einem falschen Eigentümer zugeordnete und widerrufene Handles erzeugen
denselben Fehler, sodass Aufrufer nicht erkennen können, ob das Handle einem anderen Nutzer gehört.

Dies ist ein **Kontextbeispiel, das ausschließlich stdio verwendet**. Die Bindung an den Betriebssystembenutzer ist geeignet
für einen lokal gestarteten Unterprozess, nicht für einen gemeinsam genutzten Remote-HTTP-Server. Eine bereitgestellte
Version muss den Prinzipal aus validierter Authentifizierungs-Middleware beziehen,
nicht aus einem Toolargument, Client-Metadaten oder einem beliebigen Request-Header.
Speichern Sie Handles in einem autorisierten gemeinsam genutzten Backend, wenn mehrere Replikate sie benötigen.
Behalten Sie Ablaufzeiten und Autorisierungsprüfungen für jeden Vorgang bei, auch wenn das Handle
kryptografisch unvorhersehbar ist.

## Nachweisen, dass Aufrufer B der Zugriff auf den Handle von Aufrufer A verweigert wird

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` in
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) startet zwei In-Process-
Clients gegen einen gemeinsamen `ContextStore`, mit den Principals `alice` und `bob`,
und handelt `2026-07-28`. Alice öffnet einen Kontext und erhält ein Handle. Bob
spielt genau dieses Handle erneut ein und erhält denselben `Context unavailable` Fehler wie bei
einem gefälschten Handle, sodass der Fehler nicht verrät, dass das Handle existiert. Auch Bobs
`close_context` schlägt ebenfalls fehl, und Alice kann danach weiterhin lesen. Entferne die
`entry.principal != principal` Prüfung in `ContextStore.read` und dieser Test
schlägt fehl. Ein Handle bezeichnet einen Zustand; es autorisiert niemals den Aufrufer.

## MRTR ist keine Sitzung

Wenn ein Tool weitere nicht sensible Eingaben benötigt, geben Sie ein `InputRequiredResult`
und lassen Sie den Client den ursprünglichen Vorgang mit `inputResponses`.
Die [Protokoll-Lektion](../mcp-protocol-features/README.md) führt diesen Ablauf durch.
Wenn Sie `requestState`verwenden, binden Sie den integritätsgeschützten Zustand an den Prinzipal,
den Vorgang, die Parameter und eine kurze Ablaufzeit; setzen Sie serverseitig die einmalige Verwendung durch, wenn
Dieses Beispiel benötigt keinerlei `requestState` denn seine
Auswahl der Zielgruppe wirkt sich nur auf einen schreibgeschützten Kurzbericht aus.

## Übung

Führen Sie die Kontexttests aus und fügen Sie dann der Allowlist des Servers ein drittes Dokument hinzu.
Verifizieren Sie, dass ein unbekannter Name, ein Traversal-String, ein falscher Eigentümer, ein abgelaufener Handle,
und ein geschlossener Handle fehlschlagen. Erklären Sie, wo die Authentifizierung in einer
Remote-Bereitstellung die Identität bereitstellen würde.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Geschichte: Wie Roots früher funktionierte

> [!NOTE]
> Früher `2026-07-28`, konnte ein Server unaufgefordert eine `roots/list` Anfrage
> um zu erfahren, welche Verzeichnisse der Client offengelegt hatte. Roots ist seit
> `2026-07-28` und kann ab dem 2027-07-28 entfernt werden; dieses
> Datum ist keine Zusage für eine Entfernung. Ein Server, der Roots weiterhin benötigt, um
> Kompatibilität zu gewährleisten, fordert sie in einem MRTR-Ergebnis an `input_required` und nicht als eine
> Roots waren nie eine Zugriffskontrollgrenze: Der
> Client setzt sie nicht durch, daher autorisiert der Server weiterhin jeden Pfad.
> Vermittle stattdessen explizite Argumente, Ressourcen-URIs und vom Server ausgestellte Handles,
> wie es diese Lektion tut.

## Prüfen und zusammenfassen

Beweist der Besitz eines Handles, dass der Aufrufer ein Dokument lesen darf? Nein. Der
Server muss den Aufrufer und die Ablaufzeit bei jedem Lesevorgang prüfen. Dieses lokale Beispiel bindet
Handles an den Betriebssystembenutzer; ein gemeinsam genutzter Dienst benötigt eine authentifizierte
Identität und einen geeigneten gemeinsam genutzten Speicher.

## Referenzen

- [Veraltete Funktionen und Ersatzlösungen](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Zustandsloser Lebenszyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Anfragen mit mehreren Rundreisen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Wie geht es weiter?

**Zurück:** [multimodale Inhalte](../mcp-multi-modality/README.md) ·
**Weiter:** [Routing](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->