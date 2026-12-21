# Discover ist nicht dasselbe wie Vertrauen in Python

> Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validieren Sie einen lokalen Registry-Eintrag, fixieren Sie die Tooldefinitionen, die eine Person freigegeben hat,
und behandeln Sie Toolausgaben als zitierte Daten. Lesen Sie zuerst die [Übersicht zum Lab](../../README.md)
durch.

## Voraussetzungen und Einrichtung

Verwenden Sie Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/Linux aktivieren Sie mit `source .venv/bin/activate` stattdessen. Die einzige
festgelegte Version ist MCP SDK 2.3.0. Die Schemaüberprüfung verwendet `jsonschema`, das das SDK
bereits installiert.

## Ausführen

```powershell
python -W error client.py
```

Der Client validiert die drei Einträge in `fixtures`, startet `server.py` über
stdio dreimal und gibt einen JSON-Bericht aus. Vergleichen Sie ihn mit der
[erwarteten Ausgabe](../../README.md#run-the-lab).

Das Wahlmodul ist Beta und optional. Bei jedem Durchlauf wird die Fixture auf einem freien
`127.0.0.1` Port gestartet und anschließend beendet:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Dateien

| Datei | Zweck |
| --- | --- |
| `trust_gate.py` | Validierung der Einträge, Abgleich der Pakete, die ursprungsgebundene Zulassungsliste, das Hashing der Definitionen, die Tool-Sperre und zitierte Ausgaben |
| `server.py` | Die `MCPServer` Fixture. Führen Sie sie aus mit `--variant trusted` oder `--variant changed` über stdio aus. Für das Wahlmodul `loopback_http` wird sie bereitgestellt auf `127.0.0.1` mit einem AI Catalog und einer Server Card. |
| `client.py` | Der dreiteilige Durchlauf |
| `server_card.py` | Abruf und Validierung der Card des Beta-Wahlmoduls sowie ihr Vergleich mit `server/discover` |
| `server_card_elective.py` | Führt das Wahlmodul für eine Card-Variante aus |
| `skill_gate.py` | Die hostseitige Sperre des Skills-Wahlmoduls: Manifestprüfungen, an den Ursprung gebundene Freigaben, verzögerte verifizierte Lesevorgänge und `allowed-tools` Berechtigungen |
| `fixtures/skills.json` | Drei aufgezeichnete `skills/list` Snapshots: vertrauenswürdig, mit einer hinzugefügten Datei und mit einer geänderten Beschreibung |
| `test_discover_vs_trust.py` | Die 37 Offline-Tests |
| `fixtures/` | Ein gültiger Eintrag, ein ungültiger, einer mit falschem Namespace sowie lokale Paketmetadaten mit ihrem `mcp-name` Marker |
| `schema/` | Die fixierten Registry- und Server-Card-Schemas, ihre Lizenzen und [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) mit URLs, Commits und SHA-256-Hashes |

## Überprüfen

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Es sollten 37 Tests erfolgreich sein. Sie können sie auch ausführen mit
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Die Tests verwenden keine Netzwerkverbindung außer `127.0.0.1` und keine Zugangsdaten; die Fixture
schreibt niemals irgendwohin. Die meisten Tests verbinden sich mit einem In-Process-Server. Die Tests des Wahlmoduls
starten die HTTP-Fixture auf einem freien Loopback-Port, und die Tests für das dokumentierte Skript führen
aus `client.py` und `server_card_elective.py` als Unterprozesse aus, wobei
Warnungen als Fehler behandelt werden.

| Testklasse | Was sie nachweist |
| --- | --- |
| `ListingTests` | Der gültige Eintrag wird akzeptiert. Der ungültige Eintrag besteht die fixierte Schemaüberprüfung nicht, und der Eintrag mit falschem Namespace scheitert an Namespace und Eigentümerschaft. Ähnlich aussehende Namespaces, nicht übereinstimmende Pakete, falsche npm- oder OCI-Marker, Versionsbereiche und geänderte Schema-Bytes werden abgewiesen. |
| `DiscoveryIsNotPermissionTests` | Ein entdecktes Tool kann erst aufgerufen werden, wenn es auf der Zulassungsliste steht. `readOnlyHint` erteilt keine Freigabe. Die Freigabe richtet sich nach dem konfigurierten Ursprung, nicht nach `serverInfo`. |
| `ToolPoisoningTests` | Eine unveränderte Definition wird akzeptiert. Eine geänderte Beschreibung, ein neues Tool oder eine Änderung nur an einer Annotation wird blockiert, bis eine Person sie freigibt. Geänderte Ausgaben und eingefügter Text bleiben zitierte Daten mit ihrem Ursprung. |
| `ServerCardElectiveTests` | Beta-Wahlmodul: Eine korrekte Card stimmt mit `server/discover` überein und gewährt nichts; eine abweichende Card unterliegt `server/discover`, eine ungültige Card besteht die Schemaüberprüfung nicht, einfaches HTTP außerhalb des Loopback-Bereichs wird abgewiesen, und ein Katalogeintrag benötigt genau eines von `url` oder `data`. |
| `DocumentedScriptsTests` | Beide Skripte laufen mit `-W error`, geben nichts auf stderr aus und geben die wichtigsten Ergebnisse aus. |

Zurück zur [Übersicht zum Lab](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->