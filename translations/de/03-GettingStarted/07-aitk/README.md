# Einen Server mit Microsoft Foundry Toolkit für Visual Studio Code verwenden

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger; optional. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne
Einrichtung. **Voraussetzung:** [Ihr erster Server](../01-first-server/README.md).

**Optionaler Pfad:** Beginnen Sie mit [Ihrem ersten Server](../01-first-server/README.md);
und kehren Sie dann zum [Lernpfad zurück](../README.md#your-learning-path).

Wenn Sie einen KI-Agenten entwickeln, geht es nicht nur darum, intelligente Antworten zu generieren, sondern Ihrem Agenten auch die Möglichkeit zu geben, Aktionen auszuführen. Hier kommt das Model Context Protocol (MCP) ins Spiel. MCP erleichtert Agenten den konsistenten Zugriff auf externe Tools und Dienste. Stellen Sie es sich so vor, als würden Sie Ihren Agenten an einen Werkzeugkasten anschließen, den er *tatsächlich* verwenden kann.
Das ist nur ein Vergleich und nicht das Produkt Microsoft Foundry Toolbox; siehe
[Toolkit vs. Toolbox vs. Bridge](#toolkit-vs-toolbox-vs-bridge).

Angenommen, Sie verbinden einen Agenten mit Ihrem Calculator-MCP-Server. Plötzlich kann Ihr Agent mathematische Operationen ausführen, indem er einfach eine Eingabe wie „Wie viel ist 47 mal 89?“ erhält – ganz ohne fest programmierte Logik oder benutzerdefinierte APIs.

## Übersicht

In dieser Lektion erfahren Sie, wie Sie einen Calculator-MCP-Server mit einem Agenten verbinden – mit
[Microsoft Foundry Toolkit für Visual Studio Code](https://aka.ms/AIToolkit),
– sodass Ihr Agent mithilfe natürlicher Sprache mathematische Operationen ausführen kann.

Microsoft Foundry Toolkit optimiert die Entwicklung und das Testen generativer
KI-Anwendungen mit lokal gehosteten und cloudgehosteten Modellen.

*Hinweis*: Das Toolkit unterstützt derzeit Python- und TypeScript-MCP-Vorlagen.

## Toolkit vs. Toolbox vs. Bridge

Drei ähnliche Bezeichnungen, aber unterschiedliche Bedeutungen
([Glossar](../../00-Introduction/glossary.md#foundry-toolkit)).

| Name | Was es ist | Wann Sie es verwenden | Weitere Informationen |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Eine VS Code-Erweiterung, die in dieser Lektion verwendet wird | Sie entwickeln Agenten und MCP-Server in Ihrem Editor | [Toolkit-Übersicht](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Ein verwalteter MCP-Endpunkt in einem Foundry-Projekt für zahlreiche Tools: MCP-Server, OpenAPI, A2A, Websuche und mehr | Mehrere Agenten benötigen einen gemeinsamen verwalteten Endpunkt; Azure erforderlich (kostenpflichtige Ressourcen) | [Toolbox-Übersicht](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP-Bridge** | Ein Kursmuster: Ihr Hostcode stellt einem Foundry-Agenten MCP-Tools als Funktionstools bereit | Sie möchten, dass Ihr Code jeden Aufruf genehmigt und ausführt | [Lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) und [Funktionsaufrufe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Das Toolkit kann einen Einstiegscode für eine Toolbox erstellen. Ein als
`require_approval=always` blockiert nicht `tools/call`gekennzeichnetes Toolbox-Tool bedeutet, dass der Code Ihres Agenten zuerst
[den Benutzer fragen muss](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokollhinweis:** Die Kompatibilität der Toolbox mit MCP 2026-07-28 wurde nicht
> getestet; dieser Kurs trifft keine Aussage zur Kompatibilität. Verfolgen Sie dies unter
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Lernziele

Am Ende dieser Lektion können Sie Folgendes:

- Einen MCP-Server mit Microsoft Foundry Toolkit verwenden.
- Eine Agentenkonfiguration so einrichten, dass sie die vom MCP-Server bereitgestellten Tools erkennen und nutzen kann.
- MCP-Tools mithilfe natürlicher Sprache verwenden.

## Vorgehensweise

So gehen wir auf hoher Ebene vor:

- Einen Agenten erstellen und seine Systemaufforderung definieren.
- Einen MCP-Server mit Calculator-Tools erstellen.
- Den Agent Builder mit dem MCP-Server verbinden.
- Den Toolaufruf des Agenten mithilfe natürlicher Sprache testen.

Nachdem wir nun den Ablauf verstanden haben, konfigurieren wir einen KI-Agenten, der externe Tools über MCP nutzt und dadurch seine Fähigkeiten erweitert!

## Voraussetzungen

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit für Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 und ein Microsoft Foundry-Projekt mit einer Modellbereitstellung.
  Modellanfragen können Kosten verursachen.

## Übung: Einen Server verwenden

In dieser Übung erstellen, starten und erweitern Sie einen KI-Agenten mit Tools von
einem MCP-Server in Visual Studio Code mithilfe von Microsoft Foundry Toolkit.

### -0- Vorbereitung: Eine Microsoft Foundry-Bereitstellung von GPT-5.1 hinzufügen

Erstellen Sie eine Microsoft Foundry-Ressource, stellen Sie **GPT-5.1**, bereit und fügen Sie die Bereitstellung hinzu
zu **Meine Modelle**. Lesen Sie den
[Zeitplan für die Modelleinstellung](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
bei der Auswahl einer Bereitstellung.

1. Öffnen Sie **Microsoft Foundry Toolkit** über die **Aktivitätsleiste**.
1. Wählen Sie im Bereich **Katalog** den Eintrag **Modelle** aus, um den **Modellkatalog**. Wenn Sie **Modelle** auswählen, wird der **Modellkatalog** in einer neuen Editorregisterkarte geöffnet.
1. Stellen Sie eine Verbindung zu Ihrem Microsoft Foundry-Projekt her und wählen Sie Ihre Bereitstellung von **GPT-5.1** aus.
1. Klicken Sie auf **+ Hinzufügen** um die Bereitstellung zu Ihrer Liste **Meine Modelle** hinzuzufügen.
1. Vergewissern Sie sich in der **Aktivitätsleiste**, dass die Bereitstellung in der Liste angezeigt wird.

### -1- Einen Agenten erstellen

Mit dem **Agent (Prompt) Builder** können Sie eigene KI-gestützte Agenten erstellen und anpassen. In diesem Abschnitt erstellen Sie einen neuen Agenten und weisen ihm ein Modell zu, das die Unterhaltung ermöglicht.

1. Öffnen Sie **Microsoft Foundry Toolkit** über die **Aktivitätsleiste**.
1. Wählen Sie im Bereich **Tools** den Eintrag **Agent (Prompt) Builder**. Wenn Sie **Agent (Prompt) Builder** auswählen, wird der **Agent (Prompt) Builder** in einer neuen Editorregisterkarte geöffnet.
1. Klicken Sie auf die Schaltfläche **+ New Agent** . Die Erweiterung startet einen Einrichtungsassistenten über die **Befehlspalette**.
1. Geben Sie den Namen **Calculator Agent** ein und drücken Sie **Enter**.
1. Wählen Sie im **Agent (Prompt) Builder**, Ihre **GPT-5.1** Foundry-Bereitstellung aus.

### -2- Eine Systemaufforderung für den Agenten erstellen

Nachdem das Grundgerüst des Agenten erstellt wurde, definieren Sie nun seine Persönlichkeit und seinen Zweck. In diesem Abschnitt verwenden Sie die Funktion **Systemaufforderung generieren** um das gewünschte Verhalten des Agenten zu beschreiben – in diesem Fall eines Calculator-Agenten – und das Modell die Systemaufforderung für Sie erstellen zu lassen.

1. Klicken Sie im Abschnitt **Aufforderungen** auf die Schaltfläche **Systemaufforderung generieren** . Dadurch wird der Prompt Builder geöffnet, der KI nutzt, um eine Systemaufforderung für den Agenten zu erstellen.
1. Geben Sie im Fenster **Eingabeaufforderung generieren** Folgendes ein: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klicken Sie auf die Schaltfläche **Generieren** . In der rechten unteren Ecke wird eine Benachrichtigung angezeigt, die bestätigt, dass die Systemaufforderung generiert wird. Nach Abschluss der Generierung wird die Aufforderung im Feld **Systemaufforderung** des **Agent (Prompt) Builder**.
1. Überprüfen Sie die **Systemaufforderung** und ändern Sie sie bei Bedarf.

### -3- Einen MCP-Server erstellen

Nachdem Sie nun die Systemaufforderung Ihres Agenten definiert haben, die sein Verhalten und seine Antworten steuert, statten Sie ihn mit praktischen Funktionen aus. In diesem Abschnitt erstellen Sie einen Calculator-MCP-Server mit Tools für Addition, Subtraktion, Multiplikation und Division. Dieser Server ermöglicht es Ihrem Agenten, mathematische Operationen in Echtzeit als Reaktion auf natürlichsprachliche Eingaben auszuführen.

![Screenshot des unteren Bereichs der Oberfläche des Calculator Agent in Microsoft Foundry Toolkit für Visual Studio Code.](../../../../translated_images/de/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit enthält Vorlagen zum Erstellen von MCP-Servern. Wir
verwenden die Python-Vorlage für den Calculator-MCP-Server.

Binden Sie den Server für diese lokale Übung an die Loopback-Schnittstelle. Senden Sie keine vertraulichen
Daten in Eingaben und geben Sie keine Anmeldeinformationen weiter; der Modellanbieter erhält die Eingaben.

*Hinweis*: Das Toolkit unterstützt derzeit Python- und TypeScript-MCP-Vorlagen.

1. Klicken Sie im Bereich **Tools** des **Agent (Prompt) Builder**, auf die Schaltfläche **+ MCP Server** . Die Erweiterung startet einen Einrichtungsassistenten über die **Befehlspalette**.
1. Wählen Sie **+ Add Server**.
1. Wählen Sie **Create a New MCP Server**.
1. Wählen Sie **python-weather** als Vorlage aus.
1. Wählen Sie **Default folder** um die MCP-Servervorlage zu speichern.
1. Geben Sie folgenden Namen für den Server ein: **Calculator**
1. Ein neues Visual Studio Code-Fenster wird geöffnet. Wählen Sie **Ja, ich vertraue den Autoren**.
1. Erstellen Sie im Terminal (**Terminal** > **Neues Terminal**)eine virtuelle Umgebung: `python -m venv .venv`
1. Aktivieren Sie die virtuelle Umgebung im Terminal:
    1. Windows PowerShell – `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux – `source .venv/bin/activate`
1. Öffnen Sie **pyproject.toml** und stellen Sie sicher, dass die `mcp` Abhängigkeit auf die in dieser Lektion verwendete Python-SDK-Version 2.x festgelegt ist: `"mcp[cli]>=2.3.0,<3"`.
1. Installieren Sie die Abhängigkeiten im Terminal: `pip install -e .[dev]`
1. Erweitern Sie in der Ansicht **Explorer** der **Aktivitätsleiste**, das Verzeichnis **src** und wählen Sie **server.py** aus, um die Datei im Editor zu öffnen.
1. Ersetzen Sie den Code in der Datei **server.py** durch Folgendes und speichern Sie die Datei:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Öffnen Sie **src/\_\_init\_\_.py**. In mcp 2.x werden `host` und `port` an `server.run()` übergeben, anstatt in `server.settings`festgelegt zu werden. Wenn die Vorlage `server.settings.port = port` und `server.settings.host = "127.0.0.1"`enthält, entfernen Sie diese beiden Zeilen und ändern Sie den `server.run(...)` Aufruf im selben Zweig, damit der Server den Streamable-HTTP-Transport-Endpunkt verwendet (anstelle des veralteten SSE-Transport-Endpunkts: `/mcp`) Öffnen Sie

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. aitk **.mcp.json/Wenn der Servereintrag**. mit einer URL verwendet, die auf `"type": "sse"` endet, ändern Sie ihn so, dass Agent Builder eine Verbindung mit dem Streamable-HTTP-Endpunkt herstellt `/sse`Behalten Sie den von der Vorlage generierten Servernamen und Port bei (-4- Den Agenten mit dem Calculator-MCP-Server ausführen):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### Nachdem Ihr Agent nun über Tools verfügt, können Sie diese ausprobieren

In diesem Abschnitt senden Sie Eingaben an den Agenten, um zu testen und zu überprüfen, ob er das passende Tool des Calculator-MCP-Servers verwendet.! Screenshot des Calculator Agent, der MCP-Calculator-Tools in Microsoft Foundry Toolkit aufruft.

![Sie führen den Calculator-MCP-Server auf Ihrem lokalen Computer aus. Der](../../../../translated_images/de/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Agent **Builder
hostet einen MCP-Client, der eine Verbindung zum Server herstellt.** Drücken Sie

1. um das Debuggen des MCP-Servers zu starten. Der `F5` Agent **Prompt (Builder) wird in einer neuen Editorregisterkarte geöffnet. Der Status des Servers ist im Terminal sichtbar.** Geben Sie im Feld
1. Benutzereingabe **des** Agent **Prompt (Builder) die folgende Eingabe ein:**, Klicken Sie auf die Schaltfläche `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Ausführen **um die Antwort des Agenten zu generieren.** Überprüfen Sie die Ausgabe des Agenten. Das korrekte Rechenergebnis ist
1. Überprüfen Sie die Details des Toolaufrufs. Das Modell kann andere Tools auswählen oder antworten, **$55**.
1. ohne ein Tool zu verwenden. Ein Tool-basierter Ablauf könnte so aussehen:
   Der Agent wählt die Tools
    - multiply **und** subtract **aus.** Die entsprechenden
    - und `a` Werte werden dem Tool `b` multiply **zugewiesen.** Die entsprechenden
    - und `a` Werte werden dem Tool `b` subtract **zugewiesen.** Die Antwort jedes Tools wird in der jeweiligen
    - Toolantwort **bereitgestellt.**.
    - Die endgültige Ausgabe des Modells wird in der abschließenden **Modellantwort**.
1. bereitgestellt. **Senden Sie weitere Eingaben, um den Agenten noch ausführlicher zu testen. Sie können die vorhandene Eingabe im Feld** Benutzereingabe
1. ändern, indem Sie in das Feld klicken und die bisherige Eingabe ersetzen. **Wenn Sie den Agenten fertig getestet haben, können Sie den Server über das** Terminal **beenden, indem Sie/CTRL** CMD+C

## eingeben.

Problembehandlung
Wenn die Installation der Abhängigkeiten fehlschlägt, überprüfen Sie die Python-Version und die Terminalausgabe und versuchen Sie es erneut, nachdem Sie die virtuelle Umgebung aktiviert haben. Wenn der Agent
keine Verbindung herstellen kann, überprüfen Sie den generierten Port und die Terminalausgabe des Servers.

## Aufgabe

Fügen Sie Ihrem **server.py** eine weitere Tooldefinition hinzu (z. B.: Berechnung der Quadratwurzel einer Zahl). Senden Sie weitere Eingaben, bei denen der Agent Ihr neues Tool (oder vorhandene Tools verwenden muss). Starten Sie den Server unbedingt neu, damit die neu hinzugefügten Tools geladen werden.

## Lösung

[Lösung](./solution/README.md)

## Wichtige Erkenntnisse

Die wichtigsten Erkenntnisse aus diesem Kapitel sind:

- Microsoft Foundry Toolkit kann MCP-Server und deren Tools verwenden.
- Sie können MCP-Servern neue Tools hinzufügen und so die Fähigkeiten des Agenten an sich ändernde Anforderungen anpassen.
- Microsoft Foundry Toolkit enthält MCP-Servervorlagen zum Erstellen benutzerdefinierter Tools.

## Wissensüberprüfung

Was sollten Sie tun, nachdem Sie einem laufenden Server ein Tool hinzugefügt haben? Starten Sie den
Server neu und überprüfen Sie anschließend, ob der Host das neue Tool erkennt und aufruft.

## Zusätzliche Ressourcen

- [Dokumentation zu Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Wie geht es weiter?

Kehren Sie zurück zum [Lernpfad](../README.md#your-learning-path) um mit dem
Kernlektionen und Sicherheitsstufe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->