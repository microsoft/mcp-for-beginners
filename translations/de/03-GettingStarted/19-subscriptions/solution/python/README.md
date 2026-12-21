# Abonnements in Python

Diese Lektion richtet sich an die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Änderungen am Board verfolgen, bei jedem Ereignis erneut abrufen und sich erholen, nachdem der Server
den Stream schließt. Lesen Sie zuerst die [Lektionsübersicht](../../README.md) zuerst.

## Voraussetzungen und Einrichtung

Verwenden Sie Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/Linux aktivieren Sie mit `source .venv/bin/activate` stattdessen.
Die einzige feste Version ist MCP SDK 2.3.0.

## Ausführen

```powershell
python -W error client.py
```

Der Client startet `server.py` über stdio und durchläuft einen
Abonnementlebenszyklus und gibt einen JSON-Bericht aus. Vergleichen Sie ihn mit der
[erwarteten Ausgabe](../../README.md#run-the-lab).

## Überprüfen

```powershell
python -W error -m unittest -v test_subscriptions
```

Erwarten Sie 14 bestandene Tests. Die meisten verbinden sich direkt mit einem Server im selben Prozess.
Der Test zum Transportverlust führt stattdessen den JSON-RPC-Dispatcher des SDK über In-Memory-
Streams aus, schließt die Ausgabe des Servers ohne Abschlussresultat und öffnet eine
neue Verbindung. Dabei wird geprüft, ob `SubscriptionLost`, erneut abonniert wird, ein neuer Snapshot erstellt wird
nach einer verpassten Änderung, keine Ereignisse erneut abgespielt werden und neue Ereignisse zugestellt werden.
Die Wiederholungstests leiten den Server weiter über `recording_relay` von
`wire_recorder.py`, verwerfen die erste `add_task` Antwort und wiederholen den Vorgang mit und ohne
einen `operation_key`. Beim Test des dokumentierten Clients wird der stdio-Client als
Unterprozess mit `--record`ausgeführt und anschließend die aufgezeichnete Ablaufverfolgung geprüft.

## Eine Wire-Ablaufverfolgung aufzeichnen

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Um einen beliebigen stdio-Server in einer beliebigen Sprache aufzuzeichnen, platzieren Sie den Recorder vor dessen
Befehl: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Siehe [Den Listen-Stream vom Call-Stream unterscheiden](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->