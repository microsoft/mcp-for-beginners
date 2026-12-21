# Optionale Übung: lokale Codesuche über stdio

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie CPython **3.13.17** und **mcp==2.3.0**, wie in der
[Einrichtung des Python-Clients](../README.md). Außerdem benötigen Sie Git.

Erstellen Sie ein temporäres Git-Repository, wählen Sie es ausdrücklich aus und verwenden Sie einen MCP-
Client, um ein lokales Suchwerkzeug zu entdecken und aufzurufen. Ein Cloud-Konto ist nicht erforderlich.
Nach der Installation der festgelegten Abhängigkeit benötigt die Übung keinen Netzwerkzugriff.

## Ein temporäres Repository vorbereiten

Wählen Sie in diesem Verzeichnis einen **neuen, leeren** Ordner aus. Diese Beispiele erstellen einen
Ordner namens `lookup-fixture` in Ihrem temporären Systemverzeichnis und kopieren
nur das mitgelieferte Beispiel hinein. Falls dieser Pfad bereits vorhanden ist, wählen Sie einen anderen.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS oder Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Der Client startet `server.py` mit dem ausgewählten Verzeichnis, sendet eine echte
`server/discover`, listet `find_symbol`auf und ruft es für `parse_config`auf. Das
Ergebnis zeigt die Definition in Zeile 1 und einen Aufruf in Zeile 6 innerhalb von
`load_config`aus. Versuchen Sie, das temporäre `example.py` zu bearbeiten und den Client erneut auszuführen.
Entfernen Sie anschließend nur den temporären Ordner, den Sie erstellt haben.

## Die Grenzen verstehen

- Die Auswahl eines Ordners ist keine Sandbox. Der Serverprozess verfügt über die
  Betriebssystemberechtigungen des Benutzers, der ihn gestartet hat. Verwenden Sie einen temporären Ordner,
  überprüfen Sie jeden Server vor dem Ausführen und nutzen Sie bei Bedarf eine Isolation auf Betriebssystemebene.
- Dieses Fixture liest nur `example.py` und erstellt weder einen Index noch einen Cache.
  Andere lokale Codesuchserver schreiben möglicherweise Indizes oder Caches. `git init`
  selbst schreibt ein `.git` Verzeichnis.
- Dieser Client verbindet sich nicht mit einem Modell. Ein mit einem Modell verbundener Client kann
  zurückgegebene Quelltextzeilen an seinen Anbieter senden. Prüfen Sie Daten und Berechtigungen, bevor Sie
  eine solche Integration aktivieren; senden Sie keine Geheimnisse.
- Das Werkzeug analysiert die Python-Syntax, ohne die Datei auszuführen. Es meldet direkte
  Namensaufrufe, keinen vollständigen oder verifizierten Aufrufgraphen: Aliase, Methoden,
  dynamische Aufrufe, Importe und Laufzeitverhalten erfordern eine separate Analyse.
  Aufrufe in Funktionsdekoratoren und Standardwerten werden der umschließenden
  Funktion zugeordnet oder dem Modulbereich, falls keine solche Funktion vorhanden ist. Es liest höchstens 64 KiB
  und weist einen symbolisch verknüpften `example.py`.

Führen Sie die [gemeinsamen Python-Tests für Modul 03](../../../../tests/python/README.md)
aus, um das Auffinden von Werkzeugen, Aufrufe und Fehlerbehandlung zu testen. Als Community-Beispiel
[Sem](https://github.com/Ataraxy-Labs/sem) ist ein Open-Source-Code-Lookup-
Server, der verwandte Ansätze auf reale Repositories anwendet. Er ist für diese Übung weder erforderlich noch
wird er von ihr empfohlen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->