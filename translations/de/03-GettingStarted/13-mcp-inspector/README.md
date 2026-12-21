# Debuggen mit MCP Inspector

Dieses Tutorial behandelt [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzter Zeitaufwand:** 30–45 Minuten, ohne Einrichtung.
**Voraussetzung:** [Dein erster Server](../01-first-server/README.md) und
[Streamable HTTP](../06-http-streaming/README.md).

**Lernpfad:** [Zurück: Streamable HTTP](../06-http-streaming/README.md) |
[Weiter: MCP-Sicherheit](../../02-Security/README.md).

> [!NOTE]
> Die Netzwerkbeispiele in diesem Leitfaden verwenden den **Streamable HTTP** Transport
> (`--transport http`) und den `/mcp` Endpunkt. Der ältere HTTP+SSE-Transport
> Transport (`/sse` Endpunkt) wurde in der MCP-Spezifikation als veraltet eingestuft `2025-03-26`; verwende
> `--transport sse` nur zum Testen älterer Server, die noch nicht migriert wurden.

Der **MCP Inspector** ist ein unverzichtbares Debugging-Tool, mit dem du deine MCP-Server interaktiv testen und Fehler beheben kannst, ohne eine vollständige KI-Hostanwendung zu benötigen. Stell es dir als „Postman für MCP“ vor – es bietet eine visuelle Oberfläche zum Senden von Anfragen, Anzeigen von Antworten und Nachvollziehen des Serververhaltens.

## Das lernst du

Verbinde Inspector mit einem Server, untersuche dessen Tools und Antworten und nutze Fehler
details, um eine Anfrage zu untersuchen.

## Warum MCP Inspector verwenden?

Beim Entwickeln von MCP-Servern stößt du oft auf folgende Herausforderungen:

- **"Läuft mein Server überhaupt?"** – Inspector zeigt den Verbindungsstatus an
- **"Sind meine Tools richtig registriert?"** – Inspector listet alle verfügbaren Tools auf
- **"Wie ist das Antwortformat?"** – Inspector zeigt vollständige JSON-Antworten an
- **"Warum funktioniert dieses Tool nicht?"** – Inspector zeigt detaillierte Fehlermeldungen an

## Voraussetzungen

- Node.js 26.14.0 LTS (für Prüfungen über die Befehlszeile verwendet)
- npm (ist in Node.js enthalten)
- Ein MCP-Server zum Testen (siehe [Modul 3.1 – Erster Server](../01-first-server/README.md))

## Installation

Inspector 2.17.0 ist von einer [Sicherheitsmeldung des Upstream-Projekts](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
betroffen. Verwende stattdessen die gepatchte Version 2.18.0.

Diese Befehle setzen voraus, dass Inspector 2.18.0 in deiner npm-Registry verfügbar ist.
Falls die Registry diese Version nicht findet, verwende die
[Anleitung zum Erstellen aus dem Quellcode](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als reine CLI-Alternative, statt eine ältere Version einzusetzen.

### Option 1: Mit npx ausführen (Empfohlen für schnelle Tests)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Option 2: Global installieren

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Option 3: Zum Projekt hinzufügen

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Füge Folgendes zu `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Verbindung mit deinem Server herstellen

Protokollgeneration auswählen **modern** in der Benutzeroberfläche. CLI-Befehle müssen
`--protocol-era modern`enthalten; bei einem Ad-hoc-Ziel kann standardmäßig der Legacy-Modus gelten.
Die oben genannte Alternative mit Quellcode deckt die CLI ab, nicht die Weboberfläche.

Für ein vollständiges lokales Beispiel folge der Anleitung
[zum ersten TypeScript-Server](../01-first-server/solution/typescript/README.md):
installiere und erstelle ihn dann und verwende seinen Inspector-CLI-Befehl, um das `add`
Tool aufzulisten. Die folgenden Befehle verwenden Platzhalter für Serverpfade; ersetze sie durch Pfade
zu deinem eigenen Server.

### stdio-Server (Lokaler Prozess)

Für Server, die über die Standardeingabe und -ausgabe kommunizieren:/Ausgabe:

Inspector startet den Server mit einer minimalen Umgebung, daher werden Shell-Variablen
nicht automatisch weitergegeben. Verwende `-e` nur für nicht vertrauliche Werte.
Wenn Server Zugangsdaten benötigen, verwende einen sicheren Mechanismus zur Verwaltung von Zugangsdaten,
der für deine Umgebung geeignet ist, statt Geheimnisse in Argumenten anzugeben.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Befehlsargumente können in Prozesslisten und im Shell-Verlauf erscheinen. Gib
keine echten Zugangsdaten in der Befehlszeile an.

### Streamable-HTTP-Server (Netzwerk)

Für Server, die als HTTP-Dienste ausgeführt werden:

1. Starte zuerst deinen Server:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Starte Inspector und stelle eine Verbindung her:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Überblick über die Inspector-Oberfläche

Das folgende konzeptionelle Diagramm veranschaulicht eine Inspector-Sitzung; es ist kein
exakter Screenshot der aktuellen Benutzeroberfläche:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Tools testen

### Verfügbare Tools auflisten

Ein Eingabeschema beschreibt die Parameter, die ein Tool akzeptiert.

1. Klicke auf die Registerkarte **Tools** Registerkarte
2. Inspector ruft automatisch auf `tools/list`
3. Du siehst alle registrierten Tools mit:
   - Toolname
   - Beschreibung
   - Eingabeschema (Parameter)

### Ein Tool aufrufen

1. Wähle ein Tool aus der Liste aus
2. Fülle die erforderlichen Parameter im Formular aus
3. Klicke auf **Tool ausführen**
4. Sieh dir die Antwort im Ergebnisbereich an

**Beispiel: Ein Taschenrechner-Tool testen**

Dies ist ein veranschaulichendes Ergebnis; der genaue Text hängt vom Server ab.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Fehler in Tools untersuchen

Wenn ein Tool fehlschlägt, zeigt Inspector Folgendes an:

Das Folgende ist ein veranschaulichender Protokollfehler. Einige Toolfehler
geben stattdessen ein Tool-Ergebnis mit `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Häufige Fehlercodes:
| Code | Bedeutung |
|------|---------|
| -32700 | Analysefehler (ungültiges JSON) |
| -32600 | Ungültige Anfrage |
| -32601 | Methode nicht gefunden |
| -32602 | Ungültige Parameter |
| -32603 | Interner Fehler |

---

## Ressourcen testen

### Ressourcen auflisten

Ein URI identifiziert eine Ressource; ihr MIME-Typ beschreibt die Art des Inhalts, den sie
zurückgibt, zum Beispiel `application/json`.

1. Klicke auf die Registerkarte **Ressourcen** Registerkarte
2. Inspector ruft auf `resources/list`
3. Du siehst:
   - Ressourcen-URIs
   - Namen und Beschreibungen
   - MIME-Typen

### Eine Ressource lesen

1. Wähle eine Ressource aus
2. Klicke auf **Ressource lesen**
3. Sieh dir den zurückgegebenen Inhalt an

**Veranschaulichende Ausgabe:** Die Ressource und der Inhalt deines Servers unterscheiden sich.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Prompts testen

### Prompts auflisten

1. Klicke auf die Registerkarte **Prompts** Registerkarte
2. Inspector ruft auf `prompts/list`
3. Verfügbare Promptvorlagen anzeigen

### Einen Prompt abrufen

1. Wähle einen Prompt aus
2. Fülle alle erforderlichen Argumente aus
3. Klicke auf **Prompt abrufen**
4. Sieh dir die gerenderten Prompt-Nachrichten an

---

## Nachrichtenprotokoll analysieren

Das Nachrichtenprotokoll zeigt MCP-Protokollnachrichten. `2026-07-28` hat keinen
`initialize` Handshake, und es muss keine Anfrage vorausgehen. Jeder Server MUSS
implementieren `server/discover`; ein Client DARF es aufrufen oder eine gewöhnliche
Anfrage zuerst senden, da jede Anfrage ihre eigene Version und ihre Fähigkeiten enthält
in `_meta`.

Die beiden folgenden Protokollabläufe sind **Beispiele für zwei gültige Reihenfolgen**, keine Regel
die Inspector oder ein anderer Client befolgt. Sie sind gekürzt: Sie lassen
verpflichtende Anfragemetadaten und Inhalte der besseren Lesbarkeit halber aus. Verwende das vollständige
[manuelle HTTP-Beispiel](../08-testing/README.md#manual-testing) für rohe Anfragen.

**Beispiel A: Dieser Client führt zuerst die Erkennung durch.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Beispiel B: Dieser Client überspringt die Erkennung.** `tools/list` ist die erste moderne
Anfrage und ist erfolgreich:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Der `first-request-without-discovery` Schritt im gemeinsamen
[3.17-Wire-Protokollablauf](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) überprüft
Beispiel B mit einem echten Server. Führe es aus mit
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Worauf du achten solltest

- **Anfrage/Antwort-Paare**: Jede `→` sollte eine passende Antwort haben `←`
- **Fehlermeldungen**: Achte auf `"error"` in den Antworten
- **Zeitmessung**: Große Abstände können auf Leistungsprobleme hindeuten
- **Protokollversion**: Das Feld `_meta` jeder Anfrage gibt eine Version aus der Server- `supportedVersions`an; bei einer nicht unterstützten Version wird ein Fehler zurückgegeben `-32022`

---

## VS-Code-Integration

Du kannst Inspector direkt in VS Code ausführen:

### launch.json verwenden

Öffne das erstellte [Beispiel für einen ersten TypeScript-Server](../01-first-server/solution/typescript/README.md)
als VS-Code-Arbeitsbereich. Die folgenden Konfigurationen verwenden dessen
`build/index.js`; erstelle das Beispiel zuerst.

Erzeuge zunächst ein neues zufälliges `MCP_INSPECTOR_API_TOKEN` in der Umgebung
die zum Starten von VS Code verwendet wird. Zum Beispiel in einer Shell, in der Node.js verfügbar ist:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Starte VS Code aus dieser Umgebung, damit dessen Tasks und Startkonfiguration
denselben Wert übernehmen. Teile das Token nicht.

Füge Folgendes zu `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Tasks verwenden

Füge Folgendes zu `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Der Task und der Browser verwenden dasselbe Token aus der Umgebung. Der Task schaltet
das eigene Browserfenster von Inspector aus; seine `endsPattern` wartet auf die Bereitschaftsmeldung des Web-
Dienstes. Halte das Token und die lokale URL geheim.

---

## Häufige Debugging-Szenarien

### Szenario 1: Server stellt keine Verbindung her

**Symptome:** Inspector zeigt „Getrennt“ an oder bleibt bei „Verbindung wird hergestellt …“ hängen

**Prüfliste:**
1. ✅ Ist der Serverbefehl korrekt?
2. ✅ Sind alle Abhängigkeiten installiert?
3. ✅ Ist der Serverpfad absolut oder relativ zum aktuellen Verzeichnis?
4. ✅ Sind die erforderlichen Umgebungsvariablen gesetzt?

**Schritte zur Fehlerbehebung:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Szenario 2: Tools werden nicht angezeigt

**Symptome:** Die Registerkarte „Tools“ zeigt eine leere Liste

**Mögliche Ursachen:**
1. Tools wurden bei der Serverinitialisierung nicht registriert
2. Der Server ist nach dem Start abgestürzt
3. `tools/list` Der Handler gibt ein leeres Array zurück

**Schritte zur Fehlerbehebung:**
1. Prüfe im Nachrichtenprotokoll die `tools/list` Antwort
2. Füge Protokollierung zu deinem Tool-Registrierungscode hinzu
3. Überprüfe, ob `@mcp.tool()` Dekoratoren vorhanden sind (Python)

### Szenario 3: Tool gibt einen Fehler zurück

**Symptome:** Der Tool-Aufruf gibt eine Fehlerantwort zurück

**Vorgehensweise zur Fehlerbehebung:**
1. Lies die Fehlermeldung sorgfältig
2. Prüfe, ob die Parametertypen mit dem Schema übereinstimmen
3. Füge einen try/catch-Block mit detaillierten Fehlermeldungen hinzu
4. Prüfe die Serverprotokolle auf Stacktraces

**Beispiel für eine verbesserte Fehlerbehandlung:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Szenario 4: Ressourceninhalt ist leer

**Symptome:** Die Ressource wird zurückgegeben, aber ihr Inhalt ist leer oder null

**Prüfliste:**
1. ✅ Dateipfad oder URI ist korrekt
2. ✅ Der Server darf die Ressource lesen
3. ✅ Der Ressourceninhalt wird korrekt zurückgegeben

---

## Erweiterte Inspector-Funktionen

### Benutzerdefinierte Header (HTTP und SSE)

Diese Befehle verwenden ein Platzhalter-Token. Übergib keine echten Zugangsdaten in der
Befehlszeile, wo andere Prozesse oder der Shell-Verlauf sie offenlegen könnten.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Stacktraces für Inspector-Fehler

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (oder `DEBUG`) bewirkt, dass Inspector bei einem Fehler den vollständigen Stacktrace ausgibt. Um zu sehen, was dein Server macht, sieh dir seine stderr-Ausgabe an, die Inspector in der Weboberfläche anzeigt, sowie die Nachrichten im Verlaufsbereich.

### Sitzungen aufzeichnen

Inspector kann Nachrichtenprotokolle zur späteren Analyse exportieren:
1. Klicke auf **Protokoll exportieren** im Nachrichtenbereich
2. Speichere die JSON-Datei
3. Entferne vor dem Teilen Zugangsdaten, Token, personenbezogene Daten und andere
   vertrauliche Informationen aus dem Protokoll.

---

## Bewährte Vorgehensweisen

1. **Früh und häufig testen** – Verwende Inspector während der Entwicklung und nicht erst, wenn Probleme auftreten
2. **Einfach anfangen** – Teste die grundlegende Verbindung, bevor du komplexe Tool-Aufrufe ausführst
3. **Das Schema prüfen** – Viele Fehler entstehen durch nicht übereinstimmende Parametertypen
4. **Fehlermeldungen lesen** – MCP-Fehler sind in der Regel aussagekräftig
5. **Inspector geöffnet lassen** – So lassen sich Probleme während der Entwicklung früh erkennen

---

## Zusammenfassung

Mit Inspector kannst du Serverfunktionen entdecken und aufrufen sowie
Antworten untersuchen. Verwende für die Beispiele in diesem Tutorial den modernen Protokollmodus.

## Überprüfe dein Wissen

1. Was zeigt Inspector an, wenn du Tools auflistest?
2. Beweist ein erfolgreicher lokaler Tool-Aufruf, dass eine Remote-Bereitstellung sicher ist?

Die Tool-Liste beschreibt die verfügbaren Tools des Servers. Ein erfolgreicher Aufruf hilft dabei,
das Verhalten zu überprüfen, belegt aber nicht die Sicherheit einer Remote-Bereitstellung.

## Wie geht es weiter?

Weiter mit [MCP-Sicherheit](../../02-Security/README.md). Arbeite anschließend die Themen
[einfache Authentifizierung](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), und
[Microsoft-Entra-Sicherheit](../../05-AdvancedTopics/mcp-security-entra/README.md).
durch. Kehre danach zurück zu [Testen](../08-testing/README.md) und
[Bereitstellung](../09-deployment/README.md).

---

## Weitere Ressourcen

- [MCP-Inspector-GitHub-Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP-Spezifikation – Protokollnachrichten](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC-2.0-Spezifikation](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->