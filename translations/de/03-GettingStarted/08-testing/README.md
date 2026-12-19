# Testen und Debuggen

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittel. **Geschätzte Dauer:** 45–90 Minuten, ohne Einrichtungszeit.
**Voraussetzung:** [Inspector](../13-mcp-inspector/README.md) und die Sicherheits-
stufe, die im [Lernpfad](../README.md#your-learning-path).

**Lernpfad:**
[Zurück: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Weiter: Bereitstellung](../09-deployment/README.md).

Bevor du mit dem Testen deines MCP-Servers beginnst, solltest du die verfügbaren Tools und bewährten Methoden zum Debuggen kennen. Durch effektives Testen stellst du sicher, dass sich dein Server wie erwartet verhält, und kannst Probleme schnell erkennen und beheben. Im folgenden Abschnitt werden empfohlene Vorgehensweisen zur Validierung deiner MCP-Implementierung vorgestellt.

## Überblick

In dieser Lektion erfährst du, wie du den passenden Testansatz und das effektivste Testwerkzeug auswählst.

Das [festgelegte Upstream-Gate](../../.github/conformance/README.md) prüft jetzt
beide Rollen: 37 erforderliche Serverszenarien und 32 erforderliche Python-SDK-Client-
szenarien, einschließlich Negativkontrollen und gespeicherter Wire-Nachweise. Ein erfolgreicher
Server-Job mit Fehlerbaseline meldet weiterhin seine bekannten Fehler; er ist kein erfolgreicher
Konformitätslauf. Für das Client-Gate gibt es keine Fehlerbaseline, und seine dokumentierte
Ausnahme für Legacy-Mocks ist kein Wire-Nachweis für Juli.

## Lernziele

Am Ende dieser Lektion kannst du:

- verschiedene Testansätze beschreiben.
- verschiedene Tools effektiv zum Testen deines Codes einsetzen.


## MCP-Server testen

MCP bietet Tools zum Testen und Debuggen deiner Server:

- **MCP Inspector**: Ein Befehlszeilentool, das sowohl als CLI-Tool als auch als visuelles Tool ausgeführt werden kann.
- **Manuelles Testen**: Du kannst für Webanfragen ein Tool wie curl verwenden, aber jedes Tool, das HTTP unterstützt, ist geeignet.
- **Unit-Tests**: Du kannst das Testframework deiner Wahl verwenden, um die Funktionen von Server und Client zu testen.

### MCP Inspector verwenden

Inspector basiert auf Node.js. Der `npx` Befehl kann ein Paket herunterladen,
wenn es lokal noch nicht verfügbar ist; npm speichert das heruntergeladene Paket möglicherweise im Cache.

Der [MCP Inspector](https://github.com/modelcontextprotocol/inspector) hilft dir dabei:

- **Serverfunktionen erkennen**: Verfügbare Ressourcen, Tools und Prompts automatisch erkennen
- **Tool-Ausführung testen**: Verschiedene Parameter ausprobieren und Antworten in Echtzeit anzeigen
- **Servermetadaten anzeigen**: Serverinformationen, Schemas und Konfigurationen untersuchen

Erstelle den [TypeScript-Server als Erstes](../01-first-server/solution/typescript/README.md)
und führe im entsprechenden Verzeichnis den folgenden Befehl aus:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Der Befehl startet Inspector und den ausgewählten lokalen Server. Folge dem
angezeigten Link zur Weboberfläche, wähle die Ära des modernen Protokolls aus und
verbinde dich, um die Tools, Ressourcen und Prompts des Servers zu untersuchen.

Das folgende Bild zeigt Inspector 0.10.2 vor der Verbindung mit einem lokalen Server;
die aktuelle Oberfläche kann abweichen.

![Frühere Inspector-Version mit einem nicht verbundenen Node-stdio-Server.](../../../../translated_images/de/connect.141db0b2bd05f096.webp)

Du kannst dieses Tool auch im CLI-Modus ausführen. In diesem Fall fügst du das `--cli` Attribut hinzu. Hier ist ein Beispiel dafür, wie du das Tool im „CLI“-Modus ausführst, um alle Tools auf dem Server aufzulisten:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Wenn deine npm-Registry Inspector 2.18.0 nicht findet, verwende die
[Anleitung zum Erstellen aus dem Quellcode](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als reine CLI-Alternative.

### Manuelles Testen

Neben dem Inspector-Tool zum Testen von Serverfunktionen kannst du auch einen HTTP-fähigen Client verwenden, zum Beispiel curl.

Moderne HTTP-Anfragen sind unabhängig voneinander. Es gibt weder einen Initialisierungs-Handshake noch eine
Protokollsitzungs-ID. Starte den [grundlegenden authentifizierten TypeScript-Server](../11-simple-auth/code/basic/typescript/README.md)
mit `http://127.0.0.1:8000/mcp`, wobei du `MCP_TOKEN` ein lokal generiertes
Secret in beiden Shells verwendest. Das folgende Bash-Beispiel nutzt curl; in PowerShell
verwende `curl.exe` und die entsprechende Syntax für Umgebungsvariablen.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Erfolgreiche Wire-Ergebnisse enthalten `resultType: "complete"`. Auch die Erkennung und Listen
enthalten Cache-Metadaten wie `ttlMs` und `cacheScope`. Inspector und SDK-
Komfortmethoden können diese Felder entfernen: Prüfe bei der Validierung des Wire-Vertrags
die Rohantworten. Nicht unterstützte Revisionen geben den Fehler
`-32022`zurück. Fehlende Anmeldedaten führen zu HTTP 401; abgewiesene Hosts und Origins
führen zu HTTP 403. Das Beispiel stellt keinen eigenständigen GET-Stream bereit.

Verwende die [automatisierte JS-/TS-Protokolltestsuite](../tests/javascript/README.md) um diese Verträge
reproduzierbar und ohne Cloud-Anmeldedaten zu prüfen.

### Unit-Tests

Erstelle Unit-Tests für deine Tools und Ressourcen, um sicherzustellen, dass sie wie erwartet funktionieren. Hier ist ein Beispiel für Testcode.
Installiere die [gemeinsamen Python-Testanforderungen,](../tests/python/README.md),
speichere dieses Beispiel unter `test_example.py`und führe es in derselben Umgebung aus:

```sh
python -m pytest -q test_example.py
```

Ein erfolgreicher Lauf meldet einen Test.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Der obige Code führt Folgendes aus:

- Verwendet das pytest-Framework, mit dem du Tests als Funktionen erstellen und assert-Anweisungen verwenden kannst.
- Erstellt einen MCP-Server mit einem `add` Tool.
- Verwendet eine `assert` Anweisung, um zu prüfen, ob bestimmte Bedingungen erfüllt sind.

Weitere Beispiele findest du in den [Tests der Listenmethoden des Python-SDKs](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Mit der obigen Datei kannst du deinen eigenen Server testen, um sicherzustellen, dass die Funktionen wie vorgesehen erstellt werden.

Alle großen SDKs haben ähnliche Testabschnitte, die du an die von dir gewählte Laufzeitumgebung anpassen kannst.

### Drei Tools, drei Fragen

Ein grünes Ergebnis eines Tools beantwortet nicht die Frage eines anderen Tools:

| Nachweis | Welche Frage er beantwortet | Was er nicht belegt |
| --- | --- | --- |
| Ein erfolgreicher Aufruf in Inspector 2.18.0 | Kann dieser Client diesen Server erreichen und einmalig ein Ergebnis abrufen? | Welche Protokollrevision ausgeführt wurde oder wie der Server fehlerhafte Eingaben verarbeitet |
| Eine Paketwiederherstellung | Wurde die angeheftete SDK-Version installiert? | Dass der Code die moderne API verwendet oder aushandelt `2026-07-28` |
| Ein erfolgreiches Upstream-Konformitätsszenario | Erfüllt der Server eine bestimmte Anforderung der Spezifikation? | Dass deine Tools korrekt sind oder dass nicht ausgeführte Szenarien erfolgreich sind |

Dieses Repository führt in CI ein festgelegtes Upstream-Konformitäts-Gate aus. Der
[Leitfaden zum Konformitäts-Gate](../../.github/conformance/README.md) nennt die genaue
Paketversion, den Commit und die Szenarien und enthält einen absichtlich fehlerhaften
Server, der den Job scheitern lassen muss. Nutze ihn als Vorlage für deine eigene CI: Lege die
Testsuite fest, dokumentiere die ausgeführten Szenarien und behalte eine negative Test-Fixture bei.

## Überprüfe dein Verständnis

Warum sollte ein ungültiges Tool-Argument getestet werden? So wird geprüft, ob ungültige Eingaben einen
Fehler erzeugen, statt fälschlich als erfolgreiches Ergebnis behandelt zu werden.

## Zusammenfassung

Verwende Inspector zur interaktiven Erkundung, rohes HTTP für Wire-Details und
automatisierte Tests für wiederholbare Prüfungen.

## Beispiele 

- [Java-Rechner](../samples/java/calculator/README.md)
- [.NET-Rechner](../samples/csharp/README.md)
- [JavaScript-Rechner](../samples/javascript/README.md)
- [TypeScript-Rechner](../samples/typescript/README.md)
- [Python-Rechner](../samples/python/README.md)

## Zusätzliche Ressourcen

- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk)

## Wie geht es weiter?

- Weiter: [Bereitstellung](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->