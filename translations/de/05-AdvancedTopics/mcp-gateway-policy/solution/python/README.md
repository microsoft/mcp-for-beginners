# Gateway-Richtlinie in Python

> Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie ein Policy-Gateway, einen MCP-Server und einen Provider-Stub auf Loopback aus und
beobachten Sie, wie ein Host-Client Header spiegelt, Scopes erweitert, einen Trace weitergibt und einen
verlorenen Schreibvorgang sicher wiederholt. Lesen Sie zuerst die [Lektionsübersicht](../../README.md) .

## Voraussetzungen und Einrichtung

Verwenden Sie Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/unter Linux aktivieren Sie mit `source .venv/bin/activate` stattdessen.
Die einzige feste Version ist MCP SDK 2.3.0. Das Labor importiert außerdem `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`und `opentelemetry-api`, die
diese SDK-Version installiert.

## Ausführen

```powershell
python -W error client.py
```

Der Client startet den Provider, den MCP-Server und das Gateway auf freien
Loopback-Ports, führt einen Durchlauf aus und gibt fünf JSON-Zeilen aus. Vergleichen Sie sie
mit der [erwarteten Ausgabe](../../README.md#run-the-lab).

Um den Stack weiterlaufen zu lassen, damit Sie eigene Anfragen senden können, führen Sie
`python gateway.py --port 8765`aus. Es gibt die Gateway-URL und den Lab-Issuer aus
und läuft, bis Sie Strg+C drücken. Erzeugen Sie in einem anderen Terminal in diesem Verzeichnis ein
Lab-Token für dieses Gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Senden Sie es als `Authorization: Bearer <token>` mit den Routing-Headern, die die
Lektion beschreibt. Das Gateway weist jede Anfrage zurück, die einen `Origin` Header enthält,
verwenden Sie also einen Nicht-Browser-Client wie `curl`.

## Dateien

| Datei | Inhalt |
| --- | --- |
| `gateway.py` | Das Policy-Gateway, der `running_stack()` Helper und der Fehler für verworfene Antworten. |
| `server.py` | `MCPServer` mit `get_forecast` und `book_slot`, der idempotente `BookingStore`und `ProviderStub`. |
| `client.py` | `HostClient`: Header-Spiegelung, begrenzte Scope-Erweiterung, Trace-Kontext und sichere Wiederholungsversuche. |
| `tokens.py` | Der Lab-Issuer: HS256-Token, Scope-Hierarchie, Einwilligung und Code-Austausch mit `iss`. |
| `tracing.py` | W3C `traceparent` Parsing, Baggage-Filterung und ein In-Memory-Span-Log. |
| `test_gateway.py` | 44 Tests, gruppiert nach Kriterium. |

## Überprüfung

```powershell
python -W error -m unittest -v test_gateway
```

Es werden 44 erfolgreiche Tests erwartet. Sie laufen offline und binden nur an `127.0.0.1` auf
dynamischen Ports. `python -m pytest -q` führt dieselben Tests aus.

| Testklasse | Kriterium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, und die Protokollversion mit dem Body übereinstimmen; `tools/list` ohne `Mcp-Name` bestanden. |
| `McpParamTests` | Eine gültige `Region` Annotation, ungültige Annotationen und Header-/Body-Abweichungen. |
| `AuthorizationTests` | Fehler bei Issuer, Audience, Ablaufzeit und Signatur (401) sind von Scope-Fehlern getrennt (403); Header autorisieren niemals. |
| `StepUpTests` | Challenge, Einwilligung, Vereinigung von Scopes, ein Wiederholungsversuch, Ablehnung, begrenzte Wiederholungsversuche und RFC 9207 `iss`. |
| `TraceTests` | Dieselbe Trace-ID und übergeordnete Verknüpfungen durch den Provider; `tracestate`, sensible Baggage-Daten werden verworfen. |
| `DroppedResponseTests` | Eine neue Request-ID mit demselben Operationsschlüssel führt zu genau einer Buchung. |
| `DemoTests` | `client.py` gibt die in der Lektion dokumentierte Ausgabe aus. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->