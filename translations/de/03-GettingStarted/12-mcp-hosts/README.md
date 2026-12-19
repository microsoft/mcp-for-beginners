# Einrichtung beliebter MCP-Host-Clients

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger; optional. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne
die Einrichtung. **Voraussetzung:** [Dein erster Server](../01-first-server/README.md).

**Optionaler Pfad:** Von [deinem ersten Server](../01-first-server/README.md);
kehre dann zurück zum [Lernpfad](../README.md#your-learning-path).

> [!NOTE]
> Die HTTP-Beispiele in diesem Leitfaden verwenden den **Streamable HTTP** Transport, bereitgestellt unter
> dem `/mcp` Endpunkt (zum Beispiel `http://localhost:8080/mcp`). Der
> ältere HTTP+SSE-Transport (`/sse` Endpunkt) wurde in der MCP-Spezifikation als veraltet eingestuft
> `2025-03-26`; verwende ihn nur für Legacy-Server, die noch nicht migriert wurden.
> Die `localhost` Beispiele sind nur für lokale Verbindungen gedacht. Remote-Server benötigen HTTPS sowie
> eine geeignete Authentifizierung und Autorisierung.

In diesem Leitfaden erfährst du, wie du MCP-Server mit beliebten KI-Host-
Anwendungen konfigurierst und verwendest. Jeder Host hat seinen eigenen Konfigurationsansatz. Prüfe in der
Dokumentation, ob die Protokollrevision und die Funktionen des Servers unterstützt werden.

## Das lernst du

Einen Host und seine MCP-Clients erkennen, eine lokale oder HTTP-Verbindung auswählen und
die erforderlichen Berechtigungen eines Servers vor dem Verbinden prüfen.

## Was ist ein MCP-Host?

Ein **MCP-Host** ist eine KI-Anwendung, die für jeden Server, mit dem sie sich verbindet, einen MCP-Client erstellt.
Der Host ist die Benutzeroberfläche, die du verwendest; die Clients
tauschen Nachrichten mit Servern aus, die Tools und Daten bereitstellen.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Voraussetzungen

- Ein MCP-Server, mit dem du dich verbinden möchtest (siehe [Modul 3.1 – Erster Server](../01-first-server/README.md))
- Die Host-Anwendung ist auf deinem System installiert
- Grundkenntnisse im Umgang mit JSON-Konfigurationsdateien

---

## 1. Claude Desktop

**Claude Desktop** ist die offizielle Desktop-Anwendung von Anthropic mit nativer MCP-Unterstützung.

### Claude Desktop installieren

1. Lade Claude Desktop von [claude.ai/herunter](https://claude.ai/download)
2. Installiere die Anwendung und melde dich mit deinem Anthropic-Konto an

### Claude Desktop konfigurieren

Claude Desktop verwendet eine JSON-Konfigurationsdatei zum Festlegen von MCP-Servern.
Die Pfade und Beispiel-Servernamen unten sind Platzhalter. Ersetze sie durch
Befehle für Server, die du installiert hast. Prüfe jeden Befehl, bevor du ihn ausführst.

**Speicherort der Konfigurationsdatei:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Beispielkonfiguration:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Konfigurationsoptionen

| Feld | Beschreibung | Beispiel |
|-------|-------------|---------|
| `command` | Die auszuführende Programmdatei | `"python"`, `"node"`, `"npx"` |
| `args` | Befehlszeilenargumente | `["-m", "my_server"]` |
| `env` | Umgebungsvariablen | `{"API_KEY": "xxx"}` |
| `cwd` | Arbeitsverzeichnis | `"/path/to/server"` |

> **Remote-Server:** `claude_desktop_config.json` startet lokale (stdio)
> Server. Um Claude Desktop mit einem Remote-Streamable-HTTP-Server zu verbinden, öffne
> **Einstellungen → Connectors → Benutzerdefinierten Connector hinzufügen** und gib die
> `https://.../mcp` URL ein. Siehe [Mit Remote-MCP-Servern verbinden](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Einrichtung testen

1. Speichere die Konfigurationsdatei
2. Starte Claude Desktop vollständig neu (beende die Anwendung und öffne sie erneut)
3. Öffne eine neue Unterhaltung
4. Achte auf das 🔌-Symbol, das verbundene Server anzeigt
5. Bitte Claude, eines deiner Tools zu verwenden

### Fehlerbehebung bei Claude Desktop

**Server wird nicht angezeigt:**
- Prüfe die Syntax der Konfigurationsdatei mit einem JSON-Validator
- Stelle sicher, dass der Befehlspfad korrekt ist
- Prüfe die Claude-Desktop-Protokolle: Hilfe → Protokolle anzeigen

**Server stürzt beim Start ab:**
- Teste deinen Server zunächst manuell im Terminal
- Prüfe, ob die Umgebungsvariablen korrekt gesetzt sind
- Stelle sicher, dass alle Abhängigkeiten installiert sind

---

## 2. VS Code mit GitHub Copilot

VS Code unterstützt MCP über GitHub-Copilot-Chat-Erweiterungen.

### Voraussetzungen für VS Code

1. VS Code 1.99+ installiert
2. GitHub-Copilot-Erweiterung installiert
3. GitHub-Copilot-Chat-Erweiterung installiert

### VS Code konfigurieren

Folge für eine neue Copilot-Sitzung der [VS-Code-Lektion](../04-vscode/README.md)
und verwende die native Copilot-Konfiguration. Die folgenden Beispiele verwenden das ältere
vom Editor verwaltete Format für den veralteten Local-Harness; geeignete vorhandene
Einträge können an Copilot weitergeleitet werden. Siehe die [Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
zu den verschiedenen Formaten und Einschränkungen.

**Legacy-Workspace-Konfiguration** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Verwende `"type": "http"` für Server, die den Streamable-HTTP-Transport verwenden, und `"type": "sse"` nur für Server, die weiterhin den Legacy-HTTP+SSE-Transport verwenden.

**Legacy-Benutzerkonfiguration:** Vom Editor verwaltete Benutzereinträge verwenden dasselbe
`servers` Format, zum Beispiel:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Siehe [MCP-Server in VS Code verwenden](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) für alle Optionen.

### MCP in VS Code verwenden

1. Öffne eine Chatsitzung und wähle **Copilot** als Sitzungsziel aus.
2. Wähle **Tools konfigurieren** im Chat-Eingabefeld aus, um die MCP-Tools anzuzeigen und sie zu aktivieren oder zu deaktivieren
3. Verwende natürliche Sprache, um Tools aufzurufen: „Berechne 25 * 48 mit dem Taschenrechner“

### Fehlerbehebung bei VS Code

**MCP-Server werden nicht geladen:**
- Prüfe den Bereich „Ausgabe“ → „MCP“ auf Fehlerprotokolle
- Lade das Fenster neu: Ctrl+Shift+P → „Developer: Reload Window“
- Prüfe zunächst, ob der Server eigenständig ausgeführt wird

---

## 3. Cursor

**Cursor** ist ein KI-orientierter Code-Editor mit integrierter MCP-Unterstützung.

### Cursor installieren

1. Lade Cursor von [cursor.com](https://cursor.com)
2. herunter

### Cursor konfigurieren

Cursor verwendet ein ähnliches Konfigurationsformat wie Claude Desktop.

**Speicherort der Konfigurationsdatei:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Beispielkonfiguration:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Der `github` Eintrag verwendet den offiziellen Remote-MCP-Server von GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); das ältere `@modelcontextprotocol/server-github` npm-Paket ist archiviert und wird nicht mehr gewartet. `${env:GITHUB_PAT}` liest ein persönliches GitHub-Zugriffstoken aus deiner Umgebung, sodass das Token nicht in der Datei gespeichert wird.

### MCP in Cursor verwenden

1. Öffne den KI-Chat von Cursor (Ctrl+L / Cmd+L)
2. MCP-Tools erscheinen automatisch in den Vorschlägen
3. Bitte die KI, Aufgaben mit verbundenen Servern auszuführen

---

## 4. Cline

**Cline** ist ein Open-Source-Coding-Agent, der als VS-Code-Erweiterung, JetBrains-Plugin und Befehlszeilentool ausgeführt wird. Alle Varianten unterstützen MCP auf dieselbe Weise. Die folgenden Abschnitte beziehen sich auf die CLI.

### Cline installieren

```bash
npm install -g cline
```

### Cline konfigurieren

Melde dich zunächst an oder konfiguriere einen Modellanbieter:

```bash
cline auth
```

Füge MCP-Server mit dem interaktiven Assistenten hinzu. Bei einem stdio-Server ist alles nach `--` der Befehl samt Argumenten; Remote-Server benötigen einen Transport und eine URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Der Assistent benötigt ein interaktives Terminal (TTY).

### Cline verwenden

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Siehe `cline --help` und [cline.bot](https://cline.bot) für alle Optionen.

---

## 5. Windsurf

**Windsurf** ist ein weiterer KI-gestützter Code-Editor mit MCP-Unterstützung.

### Windsurf konfigurieren

Windsurf ist jetzt Teil von Devin Desktop, und die MCP-Einrichtung wurde geändert. MCP-Server werden in einer `mcp_config.json` Datei konfiguriert, entweder für ein Projekt (im Repository gespeichert) oder für deinen Benutzer. Die Speicherorte und das Format der Datei werden in der [MCP-Dokumentation](https://docs.windsurf.com/windsurf/cascade/mcp)beschrieben. Unterstützt werden die Transporte stdio, Streamable HTTP und SSE.

---

## Vergleich der Transporttypen

Prüfe in der aktuellen Dokumentation des Hosts, welche Transporte und Protokoll-
versionen unterstützt werden. MCP definiert zwei Standardtransporte:

- **stdio** (Standardeingabe/-ausgabe) verbindet einen Host mit einem lokalen Prozess, den er startet.
- **Streamable HTTP** kann eine Verbindung zu einem lokalen oder Remote-Server herstellen (Endpunkt in der Regel
  `/mcp`).

Legacy-HTTP+SSE (`/sse`) ist veraltet. Einige Hosts unterstützen es noch für ältere
Server, neue Server sollten jedoch Streamable HTTP verwenden.

---

## Häufige Probleme beheben

### Server startet nicht

1. **Teste den Server zunächst manuell:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Prüfe den Befehlspfad:**
   - Verwende nach Möglichkeit absolute Pfade
   - Stelle sicher, dass sich die ausführbare Datei in deinem PATH befindet

3. **Prüfe die Abhängigkeiten:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server verbindet sich, aber Tools funktionieren nicht

1. **Prüfe die Serverprotokolle** – Die meisten Hosts bieten Protokollierungsoptionen
2. **Prüfe die Tool-Registrierung** – Teste mit dem MCP Inspector
3. **Prüfe die Berechtigungen** – Einige Tools benötigen Zugriff auf Dateien oder/das Netzwerk

### Umgebungsvariablen werden nicht weitergegeben

- Einige Hosts filtern Umgebungsvariablen
- Verwende das `env` Konfigurationsfeld explizit
- Vermeide vertrauliche Daten in Konfigurationsdateien (verwende eine Geheimnisverwaltung)

---

## Bewährte Sicherheitspraktiken

1. **Speichere API-Schlüssel niemals in** Konfigurationsdateien
2. **Verwende Umgebungsvariablen** für vertrauliche Daten
3. **Beschränke Serverberechtigungen** auf das Notwendige
4. **Prüfe den Servercode** bevor du Zugriff auf dein System gewährst
5. **Verwende Zulassungslisten** für Datei- und Netzwerkzugriff

## Überprüfe dein Verständnis

Warum sollte ein Server überprüft werden, bevor er einem Host hinzugefügt wird? Die Tools eines Servers können auf
Dateien oder Netzwerke mit den Berechtigungen zugreifen, die auf deinem Rechner gewährt wurden.

## Zusammenfassung

Ein MCP-Host verbindet sich über einen Client mit jedem Server. Wähle einen Transport,
der von beiden Seiten unterstützt wird, und prüfe vor dem Verbinden die Berechtigungen des Servers.

---

## Wie geht es weiter?

Kehre zurück zum [Lernpfad](../README.md#your-learning-path). Weiterführendes
Material findest du unter [MCP Inspector](../13-mcp-inspector/README.md),
[deinem ersten Server](../01-first-server/README.md)oder
[fortgeschrittenen Themen](../../05-AdvancedTopics/README.md).

---

## Zusätzliche Ressourcen

- [MCP-Dokumentation zu Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP-Server in VS Code verwenden](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-Spezifikation – Transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor-MCP-Dokumentation](https://cursor.com/docs/context/mcp)
- [Offizielles MCP-Server-Register](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->