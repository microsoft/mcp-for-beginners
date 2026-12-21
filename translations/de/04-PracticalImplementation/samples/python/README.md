# Praktischer Python-Server und -Client

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwende CPython `3.13.17`, das offizielle `mcp` SDK `2.3.0`und pytest `9.2.0`.
Dies ist eine Möglichkeit in der [Lektion zur praktischen Implementierung](../../README.md):
Plane für die Lektion ohne Einrichtung und Downloads 60–120 Minuten ein. Du
solltest mit dem Ausführen von Python vertraut sein und Tools und Ressourcen verstehen.
Du führst den Client aus, verfolgst einen Tool-Aufruf und unterscheidest einen Prompt von einer
Modellantwort.
Ein SDK ist eine Bibliothek zum Erstellen einer MCP-Anwendung. Eine Ressourcenvorlage
beschreibt eine Familie von Ressourcenadressen, beispielsweise `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) stellt diese Funktionen bereit:

| Art | Name oder URI | Zweck |
| --- | --- | --- |
| Tool | `completion` | Gibt eine simulierte Antwort zurück auf `demo-model` |
| Tool | `add` | Addiert zwei Ganzzahlen |
| Ressource | `models://` | Beschreibt das lokale Demonstrationsmodell |
| Ressourcenvorlage | `greeting://{name}` | Gibt eine personalisierte Begrüßung zurück |
| Prompt | `review_code` | Erstellt einen Code-Review-Prompt |

Es wird kein Modellanbieter kontaktiert. Temperatur- und Tokenparameter sind
veranschaulichende Eingaben und kein Beleg für eine tatsächliche Modellgenerierung oder -nutzung.
Tokens sind Textteile, die von einem Modell verwendet werden; die Temperatur beeinflusst normalerweise, wie vielfältig die Antworten eines Modells ausfallen.
Keine der beiden Einstellungen ändert diese Simulation.

## Installieren und ausführen

In diesem Verzeichnis und mit dem vorgesehenen Python-Interpreter:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) startet und beendet seinen eigenen Server-Unterprozess mit demselben
Python-Interpreter. Starte keinen weiteren Server in einem separaten Terminal.
Es gibt JSON mit der ermittelten Version, den Tool-Namen und der Summe aus `12`,
simulierter Vervollständigung, Modellbeschreibung, Begrüßung und Review-Prompt aus.
Finde zum Beispiel `"sum": "12"` und `"greeting": "Hello, MCP Explorer!"`.

Falls die Aktivierung blockiert wird, führe
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
führe dann `.\.venv\Scripts\python.exe client.py` ohne Aktivierung aus. Verwende denselben
Interpreter für die folgenden Tests. Falls ein Import fehlschlägt, überprüfe, ob die
Installation für den Interpreter, mit dem der Client ausgeführt wird, erfolgreich war.

**Einschränkung unter Windows:** Bei Tests kam es bei der Erkennung mit Python
`3.13.14` und `mcp` `2.3.0`Die obige Einstellung sorgt dafür, dass der Client nicht puffert, aber das
SDK leitet `PYTHONUNBUFFERED` nicht an den Server-Unterprozess weiter. Um
diesen Prozess zu entpuffern, konfiguriere ausdrücklich `env={"PYTHONUNBUFFERED": "1"}` in
`StdioServerParameters` oder füge `-u` vor dem Serverskript in dessen Python
Argumenten hinzu. Keine der beiden Änderungen ist eine verifizierte Lösung für die Zeitüberschreitungen bei der Paginierung.

Damit ein anderer stdio-Client den Server starten kann, konfiguriere `python server.py`.
Wenn du diesen Befehl direkt startest, wartet er über die Standardeingabe auf MCP-Nachrichten; die Standardausgabe
Eingabe/Ausgabe (stdio)Serverprotokolle werden an die Standardfehlerausgabe geschrieben (stderr)und niemals an die
Standardausgabe (stdout), über die Protokollnachrichten übertragen werden. Es gibt in diesem Beispiel weder einen Remote-Listener
noch OAuth. OAuth ist ein Framework zur Vergabe des Zugriffs auf
Dienste.

## Die Discovery des aktuellen Protokolls verstehen

Mithilfe der Discovery kann ein Client ermitteln, was der Server unterstützt. Der Client wählt
`mode="2026-07-28"` aus, damit er nicht unbemerkt eine ältere
Version verwendet. Im SDK `2.3.0`wird bei der Auswahl einer Version außerdem ein lokales Discovery-Ergebnis vorab ausgefüllt.
Ein Aufruf von `session.discover()` allein kann dieses gespeicherte Ergebnis zurückgeben,
ohne den Server abzufragen. Um den tatsächlichen Server zu überprüfen, sendet der Client
`session.send_discover`validiert die Antwort und prüft die angebotene Version,
und verwendet anschließend diese Antwort.

Nachfolgende Anfragen enthalten die Protokollversion und Client-Metadaten,
also Informationen zur Identifizierung des Clients. In diesem modernen Ablauf gibt es keinen `initialize` /
`notifications/initialized` Austausch.

## Tests ausführen

```powershell
python -m pytest -q tests
```

Die fünf Prüfungen starten echte SDK-Server, testen alle Funktionen, weisen
nicht unterstützte Modelle und fehlerhafte Argumente zurück, führen beide dokumentierten Clients aus
und überprüfen Metadaten in rohen stdio-Ergebnissen sowie Fehler wegen nicht unterstützter Versionen.
Die Testsuite umfasst auch den
[Paginierungsserver und -client](../../pagination/README.md), einschließlich aller
Seiten, veralteter und ungültiger Cursor sowie fehlender Ressourcen.

## Den Server untersuchen

Folge der Anleitung zur [Einrichtung der Inspector-CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Lass die virtuelle Umgebung aktiviert, damit Inspector denselben Interpreter
und dasselbe installierte SDK startet.

## Überprüfen und fortfahren

Suche nach `add` in [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) und dem Aufruf darin in [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Warum ist `review_code` selbst kein Code-Review? Es gibt einen Prompt zurück, ruft aber kein
Modell auf.

Der Client führt die Discovery des Servers durch und verwendet dessen Tools, Ressourcen und Prompt.
Die Vervollständigungsantwort ist simuliert und wurde nicht von einem Modell generiert. Kehre zur
Lektionsübung [zurück oder probiere die](../../README.md#exercise) Paginierung
[Paginierung](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->