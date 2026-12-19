# Zustandsloser Kern in Python

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lernen Sie Discovery, Metadaten pro Aufruf, explizite Handles und die replikatübergreifende
Autorisierung kennen. Lesen Sie die [Lektion und den Warnhinweis zur nur lokal geltenden Identität](../../README.md)
bevor Sie den HTTP-Modus ausführen.

## Voraussetzungen und Einrichtung

Verwenden Sie Python 3.13.17. Erstellen und aktivieren Sie in diesem Verzeichnis eine virtuelle Umgebung,
und installieren Sie dann die exakt festgelegten Versionen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/Linux aktivieren Sie mit `source .venv/bin/activate` stattdessen.
Die festgelegten Versionen sind MCP SDK 2.3.0, Uvicorn 0.54.0 und httpx2 2.17.0.
Die Mindestversion für die SDK-Unterstützung ist 2.0.0; 2.3.0 ist die Zielversion dieses Repositorys.

## Ausführen

```powershell
python -W error client.py
```

Es wird erwartet, dass Folgendes erkannt wird: `2026-07-28`, und dass die absichtlich nicht unterstützte
Version (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`abgelehnt wird sowie
`Documents: guide`Beide STDIO-Aufrufe melden das Replikat `stdio`.

Für HTTP lassen Sie diesen Server laufen:

```powershell
python -W error server.py --http
```

In einem anderen Terminal mit derselben Umgebung:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Es werden unterschiedliche Replikate für Erstellung und Fortsetzung erwartet, außerdem `Documents: guide`.
Beenden Sie den Server mit Strg+C.

Das Gateway leitet Antwortabschnitte sofort weiter, einschließlich
Bestätigungen für Abonnements. Nur `subscriptions/listen` hat kein Lese-Timeout; gewöhnliche
Aufrufe behalten ein Upstream-Timeout von fünf Sekunden bei. Es schließt die Upstream-Antwort
wenn der Downstream-Stream endet. Siehe [Lektion 3.19](../../../19-subscriptions/README.md)
für Änderungsereignisse und erneutes Abhören; der Katalog dieses Warenkorbs ändert sich nicht.
Die explizit angegebene Serverversion liefert die empfohlenen Metadaten zur Antwortidentität
Diese Identität ersetzt niemals die Lehrberechtigung.

## Überprüfen

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Es werden fünf bestandene Tests und zwei aufgeführte Tools erwartet. Die Tests starten und beenden ihre
eigenen Server. Die Herkunft der API und die Grenzen der Belege finden Sie in der [Lektion](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->