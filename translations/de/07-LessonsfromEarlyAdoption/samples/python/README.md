# Szenarien zur Veranschaulichung ausführen

Diese lokale Anwendung testet den Abruf von Referenzinformationen für den Kundensupport,
den Abruf von Schulungsfällen aus dem Gesundheitswesen und finanzielle Berechnungen mithilfe des
offiziellen MCP Python SDK. Alle Fixtures sind erfunden. Es wird kein Modell aufgerufen,
kein Ticket gesendet und nicht auf eine elektronische Patientenakte zugegriffen (EHR), keine finanzielle
Entscheidung getroffen und kein externer Dienst verwendet.

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies ist die lokale Übung zu [Lehren aus der frühen Einführung](../../README.md).
Plane 10–15 Minuten für die Ausführung und Überprüfung ein, Python-Installation und
Abhängigkeitsdownloads nicht mitgerechnet.

In der übergeordneten Lektion werden stdio, JSON-RPC, Schemas und andere MCP-Begriffe erklärt.
In Python registriert ein Decorator eine Funktion beim Server, und ein Pydantic-
Modell beschreibt und validiert strukturierte Daten.

## Lernziele

- Den Client ausführen und die Ergebnisse seiner drei synthetischen Tools identifizieren.
- Erklären, warum der abgerufene Prompt die menschliche Überprüfung nicht selbst durchsetzt.

## Voraussetzungen

- Python 3.10 oder höher; die Beispiel-Baseline ist CPython `3.13.17`.
- `mcp==2.3.0`, festgelegt in `requirements.txt`.
- `pytest==9.2.0` für Tests, festgelegt in `requirements-test.txt`.

SDK- und Protokollversionen sind getrennt.

## Installieren und ausführen

Öffne ein Terminal im Repository-Stammverzeichnis und wechsle dann in das Beispielverzeichnis:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

In PowerShell unter Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Unter macOS oder Linux wechsle zu `07-LessonsfromEarlyAdoption/samples/python`,
verwende `python3` um die Umgebung zu erstellen, führe `export PYTHONUNBUFFERED=1`aus, und
ersetze `.\.venv\Scripts\python.exe` durch `./.venv/bin/python`.
Es sind keine Anmeldedaten erforderlich. Der Client startet und beendet einen stdio-
Unterprozess; er lässt keinen Netzwerkdienst lauschen.

Bei erfolgreicher Ausführung gibt der Client JSON mit diesen Werten und
weiteren Feldern aus:

| Feld | Erwarteter Wert |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Der Testbefehl sollte mit einer von null verschiedenen Anzahl bestandener Tests und ohne
Fehler enden. Der Client ruft die drei Tools auf, liest die Ressource und ruft
den Review-Prompt in einem Durchlauf ab; er ruft kein Modell auf.

Führe `server.py` direkt nur aus, wenn ein stdio-MCP-Client angehängt wird. Es wartet auf
JSON-RPC über stdin; es ist keine interaktive Terminalanwendung. Gib niemals
Diagnosemeldungen auf stdout aus, da dieser Stream Protokollnachrichten überträgt.

## Fehlerbehebung

- **Python wird nicht gefunden:** Installiere Python und öffne das Terminal erneut; verwende
  `python --version` (oder `python3 --version` unter macOS/Linux) um dies zu überprüfen.
- **Eine Abhängigkeit lässt sich nicht installieren:** Prüfe Netzwerkzugriff und Paketverfügbarkeit,
  und führe dann den Installationsbefehl erneut im Beispielverzeichnis aus. Die
  Requirements-Dateien legen direkte Abhängigkeiten fest, aber nicht jedes transitive Paket.
- **Ein Modul wird nicht gefunden:** Führe sowohl den Installations- als auch den Client-Befehl mit dem Python der
  virtuellen Umgebung aus, nicht mit dem Systeminterpreter.
- **Der Server scheint zu warten:** Beende einen direkt gestarteten `server.py` mit
  Ctrl+C und führe stattdessen `client.py` aus. Der Server erwartet Protokollnachrichten auf
  stdin, nicht eingegebene Befehle.
- **`server/discover` läuft in ein Timeout:** Vergewissere dich, dass `PYTHONUNBUFFERED=1` im
  Terminal gesetzt ist, und versuche den Client erneut. Es ist unklar, ob dies hilft: Das SDK übergibt diese Variable nicht
  an den Server-Unterprozess, und Timeouts sind sogar
  bei gesetzter Variable aufgetreten. Falls das Problem bestehen bleibt, notiere den vollständigen Fehler, die Python-Version
  und die installierten Paketversionen. Nicht festgelegte transitive Abhängigkeiten können sich
  zwischen Installationen unterscheiden.
- **Ein Test schlägt fehl oder die Ausgabe weicht ab:** Überprüfe die Python- und installierten SDK-
  Versionen und lies die gemeldete Fehlermeldung.

## Implementierung lesen

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registriert Tools, eine Ressource und einen Prompt mithilfe von
`MCPServer` Decorators. Pydantic-Modelle erzeugen strukturierte Tool-Ausgabeschemas.
Python- `Literal` Typen beschränken Support- und Gesundheitswesen-Eingaben auf bestimmte
Werte; Schemas für Dezimalzeichenfolgen begrenzen finanzielle Eingaben. Der Server gibt
bei ungültigen Eingaben explizite Tool-Fehler zurück. Tool-Annotationen beschreiben das Verhalten,
gewähren oder erzwingen aber keine Berechtigungen.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) verwendet die eigene `sys.executable` Umgebung für den
Unterprozess. Nur der gepinnte Clientmodus stellt in diesem SDK eine synthetische Discovery bereit,
daher sendet er explizit `server/discover`, validiert die zurückgegebenen Versionen
und übernimmt das tatsächliche Ergebnis. Keine zwischengespeicherte Discovery wird als Beleg akzeptiert.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) deckt beide Support-Themen,
den Gesundheitsfall, alle beworbenen Primitives, exakte Verlust- und Rundungs-
Grenzen, ungültige Argumente, fehlende Ressource- `-32602`, den dokumentierten
Client, rohe Metadaten moderner Ergebnisse und nicht unterstützte Versions- `-32022`.

## Herkunft und Einschränkungen

Die Registrierung folgt dem offiziellen Quellcode unter
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Tool- und Ressourcenbeispiel](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Prompt-Beispiel](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Client-Implementierung](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementierung für Discovery und Übernahme](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Die Domänen-Fixtures und Berechnungen sind originale Lehrbeispiele und wurden nicht aus
Kundenimplementierungen oder klinischen/Finanzmodellen kopiert. Getestet wurde nur lokales stdio.
HTTP, Authentifizierung, Bereitstellung, Modell-Routing, Compliance, externe
Server und Ausführung außerhalb von Windows wurden nicht getestet. Die Legacy-Kompatibilität des SDK
ist nicht deaktiviert und wird durch diese Tests nicht abgedeckt.

## Zusammenfassung und nächste Schritte

Kehre zurück zu den [drei Szenarien](../../README.md#three-illustrative-scenarios)
und vergleiche ihre Beschreibungen mit der Ausgabe. Das Beispiel ruft synthetische
Daten und einen Review-Prompt ab; es erzwingt keine Genehmigung und ruft kein Modell auf. Probiere anschließend
den Wissenscheck in der übergeordneten Lektion aus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->