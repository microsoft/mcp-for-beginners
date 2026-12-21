# Aufgaben in Python

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktivieren Sie die `io.modelcontextprotocol/tasks` Erweiterung, speichern Sie ein Task-Handle,
starten Sie neu und fragen Sie dasselbe Handle bis zum Ergebnis ab. Lesen Sie die
[Lektionsübersicht](../../README.md) zuerst.

## Voraussetzungen und Einrichtung

Verwenden Sie Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux, aktivieren Sie mit `source .venv/bin/activate` stattdessen.
Die einzige Versionsfixierung ist MCP SDK 2.3.0. SQLite ist in Python enthalten.

## Dateien

| Datei | Aufgabe |
| --- | --- |
| `server.py` | Der Berichtsserver. `TasksExtension` stellt den Tasks-Wire-Vertrag bereit und speichert Tasks in SQLite. |
| `client.py` | Die Tasks-Modelle, `TaskClient`, `TasksClientExtension`, und eine stdio-Demo, die mitten in einer Aufgabe neu startet. |
| `wire_trace.py` | Startet den Server über In-Memory-Streamable-HTTP mit zwei Demo-Clients und zeichnet den Wire-Verkehr auf. |
| `fixtures/wire-trace-2026-07-28.json` | Der eingecheckte Wire-Trace. |
| `test_tasks.py` | 21 Tests, je einer pro Verhalten in der [Lektion](../../README.md#verify-the-behavior). |

## Ausführen

```powershell
python -W error client.py
```

Der Client startet `server.py` dreimal über stdio. Jeder Serverprozess
verwendet dieselbe SQLite-Datei, sodass der dritte Prozess eine Aufgabe fortsetzen kann, die der zweite
erstellt hat. Der Client gibt einen JSON-Bericht aus. Vergleichen Sie ihn mit der
[erwarteten Ausgabe](../../README.md#run-the-lab).

Der Client löscht sein Zustandsverzeichnis (`.task-state`) beim Beenden. Um
`tasks.db` und `handle.json` aufzubewahren, damit Sie sie untersuchen können, führen Sie
`python -W error client.py --keep-state`.

## Wire-Trace überprüfen

```powershell
python -W error wire_trace.py --check
```

Erwarten Sie eine Zeile, die mit `Checked 8 exchanges` beginnt und mit
`every request sent 2026-07-28.` Die Prüfung bestätigt außerdem, dass jede
`tasks/*` Anfrage ihre Task-ID im `Mcp-Name` Header mitführte.

Die Fixture zeichnet den eigenen Clientnamen und die Version des SDK auf. Nach einem Upgrade
des SDK generieren Sie sie mit `python -W error wire_trace.py` und prüfen Sie den
Diff, bevor Sie ihn committen.

## Überprüfen

```powershell
python -W error -m unittest -v test_tasks
```

Erwarten Sie, dass 21 Tests bestehen. Die meisten laufen gegen einen In-Memory-Streamable-HTTP-Server
mit einer Fake-Uhr, sodass nichts wartet und kein Prozess auf einem Port lauscht. Der
Neustarttest schließt einen Server und Client und startet dann einen neuen Server und Client
mit derselben SQLite-Datei. Der Test des dokumentierten Clients wird `client.py` als
Unterprozess ausgeführt.

Dieselben Tests können Sie auch mit pytest ausführen:

```powershell
python -m pytest -q -p no:cacheprovider
```

Erwarten Sie `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->