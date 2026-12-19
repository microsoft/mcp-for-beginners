# Mehrere Roundtrips mit Eingaben in Python

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lerne, `input_required`zurückzugeben, den Zustand zu schützen, eine Nutzerentscheidung einzuholen und
mit einer exakten Zustandswiedergabe erneut zu versuchen. Lies die
[Identität und Wiederholungsgrenzen der Lektion](../../README.md#protect-continuation-state).

## Voraussetzungen und Einrichtung

Verwende Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/Linux `source .venv/bin/activate` stattdessen.
Festgelegt sind MCP SDK 2.3.0, Uvicorn 0.54.0 und httpx2 2.17.0.
Die Mindestversion für die SDK-Unterstützung ist 2.0.0; dieses Beispiel verwendet das neuere Ziel des Repositorys.

## Führe

```powershell
python -W error client.py
```

Erwarte `input_required: original request has ended`. Gib `brief` ein, wenn
du dazu aufgefordert wirst, und erwarte dann `complete: brief note about MCP`. Wiederhole den Vorgang mit `decline`
oder `cancel`; erwarte keine Notiz. Der Client erteilt niemals automatisch seine Zustimmung.

Lass diesen Server für HTTP laufen:

```powershell
python -W error server.py --http
```

In einem anderen Terminal mit derselben Umgebung:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Die Interaktion ist dieselbe. Beende den Server mit Ctrl+C.

## Führe das URL-Modus-Lab aus

`url_server.py` stellt `demo_forecast`bereit, das auf einer eigenen Loopback-Seite einen erfundenen API-Schlüssel abfragt.
Auf `url_client.py` wird die genaue URL angezeigt und gefragt, bevor
ein Browser geöffnet wird. Die URL selbst wird niemals abgerufen; stattdessen wird der ursprüngliche Aufruf wiederholt
für das Ergebnis. Lies zuerst den
[Leitfaden zur Lektion](../../README.md#ask-in-the-browser-without-exposing-credentials)
zuerst.

```powershell
python -W error url_client.py
```

Gib `open`melde dich auf der Seite als `local-process`an, gib einen Schlüssel wie
`demo-key-12345`ein und drücke dann im Terminal die Eingabetaste. Erwarte
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Gib `decline` stattdessen ein, um
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Füge `--no-browser` hinzu, um die URL auszugeben, statt einen Browser zu öffnen.

Für HTTP lass `python -W error url_server.py --http` laufen und führe dann Folgendes aus:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Melde dich auf der Seite als `local-alice`an – mit der Identität, die dieser Client sendet.

Beide Clients weisen einen `resultType` zurück, den sie nicht erkennen, statt ihn als vollständig zu behandeln; siehe
dazu
[Prüfe resultType, bevor du handelst](../../README.md#check-resulttype-before-you-act).

## Überprüfe

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Erwarte fünf erfolgreiche Protokolltests, `Ran 27 tests` mit `OK` für URL-Modus-
und `resultType` -Tests sowie das `preview_note` Tool.
Die Tests starten und beenden ihre eigenen Server und warten vor dem Start darauf, dass jeder HTTP-Server antwortet.
Inspector prüft die Erkennung; die SDK-Clienttests testen den gesamten Roundtrip.
Siehe [API-Quellen und Belege](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->