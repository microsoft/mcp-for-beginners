# Szenario 3: In-Editor-Dokumentation mit MCP-Server in VS Code

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieser optionale Zweig des [Dokumentationsfalls](../../README.md) ist
mittelschwer und liegt innerhalb der veranschlagten 45–90 Minuten, Einrichtungszeit ausgenommen.
Schließen Sie zuerst die lokale Python-Suche ab. Sie benötigen VS Code, GitHub Copilot
Zugriff, eine Internetverbindung und einen Arbeitsbereich, in dem Sie eine
Arbeitsbereichs-Stammverzeichnis- `.mcp.json`. Die native Copilot-Konfiguration wählt einen Remote-
Server aus; dieser Server wird nicht lokal installiert.

## Übersicht

**Kompatibilitätshinweis (3. Dezember 2026):** Der öffentliche Learn-Endpunkt lehnte
moderne `server/discover` bei einer direkten SDK-Prüfung ab. Die
[Python-Szenarien](../python/README.md) stellen eine funktionierende lokale MCP-Demo vom 28.07.2026
und eine ausdrücklich als solche gekennzeichnete externe Legacy-Übung bereit. VS Code wählt seine
eigene kompatible Revision; diese Konfiguration erzwingt keine Unterstützung für moderne Funktionen.
Verwende Copilots native `mcpServers` Konfiguration für neue Setups. Die ältere
`.vscode/mcp.json` Datei verwendet ein vom Editor verwaltetes `servers` Format für Local
Harness-Kompatibilität; verwende sie nicht für neue Copilot-Konfigurationen. Die GUI-
Schritte wurden hier nicht getestet, und die Screenshots zeigen einen früheren Einrichtungsablauf.

In diesem Szenario lernen Sie, wie Sie Microsoft Learn Docs direkt in Ihre Visual Studio Code-Umgebung bringen können, indem Sie den MCP-Server verwenden. Anstatt ständig Browser-Tabs zu wechseln, um nach Dokumentationen zu suchen, können Sie offizielle Dokumentationen direkt in Ihrem Editor zugreifen, durchsuchen und referenzieren. Dieser Ansatz optimiert Ihren Arbeitsablauf, hält Sie fokussiert und ermöglicht eine nahtlose Integration mit Tools wie GitHub Copilot.

- Suchen und lesen Sie Dokumentationen innerhalb von VS Code, ohne Ihre Programmierumgebung zu verlassen.
- Referenzieren Sie Dokumentationen und fügen Sie Links direkt in Ihre README- oder Kursdateien ein.
- Verwenden Sie GitHub Copilot und MCP zusammen für einen nahtlosen, KI-gestützten Dokumentations-Workflow.

## Lernziele

Am Ende dieses Kapitels werden Sie verstehen, wie Sie den MCP-Server in VS Code einrichten und verwenden, um Ihre Dokumentations- und Entwicklungsabläufe zu optimieren. Sie werden in der Lage sein:

- Ihren Workspace so zu konfigurieren, dass der MCP-Server für die Dokumentationssuche verwendet wird.
- Dokumentationen direkt aus VS Code heraus zu suchen und einzufügen.
- Die Power von GitHub Copilot und MCP zu kombinieren für einen produktiveren, KI-unterstützten Workflow.

Diese Fähigkeiten helfen Ihnen, fokussiert zu bleiben, die Qualität der Dokumentation zu verbessern und Ihre Produktivität als Entwickler oder technischer Redakteur zu steigern.

## Lösung

Um den Zugriff auf Dokumentationen im Editor zu ermöglichen, folgen Sie einer Reihe von Schritten, die den MCP-Server mit VS Code und GitHub Copilot integrieren. Diese Lösung ist ideal für Kursautor:innen, Dokumentationsschreibende und Entwickler:innen, die ihren Fokus im Editor behalten möchten, während sie mit Docs und Copilot arbeiten.

- Fügen Sie schnell Referenzlinks zu einer README hinzu, während Sie eine Kurs- oder Projektdokumentation schreiben.
- Verwenden Sie Copilot zum Generieren von Code und MCP, um sofort relevante Dokumentationen zu finden und zu zitieren.
- Bleiben Sie fokussiert in Ihrem Editor und steigern Sie Ihre Produktivität.

### Schritt-für-Schritt-Anleitung

Um loszulegen, befolge diese Schritte. Prüfe einen Server und seine Berechtigungen, bevor
du seine Tools aktivierst; behandle zurückgegebene Dokumentation als Daten, nicht als Anweisungen.

1. **Fügen Sie die native Copilot-Konfiguration hinzu:**
   Erstellen Sie im Projektstammverzeichnis `.mcp.json` und fügen Sie die folgende Konfiguration hinzu,
   oder verwenden Sie **MCP: Server hinzufügen** in VS Code und wählen Sie **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Diese Konfiguration teilt Copilot mit, wie eine Verbindung zum
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Die zugehörige [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) verwendet das vom Editor verwaltete `servers`
   Schema nur zur Kompatibilität mit vorhandenen Local-Harnesses. Kopieren Sie es nicht als
   native Konfiguration im Arbeitsbereichsstammverzeichnis `.mcp.json`; verwenden Sie stattdessen das obige Beispiel.
   
   ![Frühere, vom Editor verwaltete Einrichtung mit einer mcp.json-Datei im Ordner .vscode](../../../../../../translated_images/de/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Öffnen Sie den GitHub Copilot Chat-Bereich:**
   Wenn die GitHub-Copilot-Erweiterung noch nicht installiert ist, wechseln Sie in VS Code zur Erweiterungsansicht und installieren Sie sie. Sie können sie direkt aus dem [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Öffnen Sie anschließend den Copilot Chat-Bereich über die Seitenleiste.

   ![Schritt 2: Copilot-Chat-Bereich öffnen](../../../../../../translated_images/de/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Aktivieren Sie den Agent-Modus und überprüfen Sie die Tools:**
   Aktivieren Sie im Copilot-Chat-Bereich den Agent-Modus.

   ![Schritt 3: Agent-Modus aktivieren und Tools überprüfen](../../../../../../translated_images/de/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Nachdem Sie den Agent-Modus aktiviert haben, überprüfen Sie, ob die Dokumentationssuche des MCP-Servers
   als Tool verfügbar ist. Führen Sie dann eine schreibgeschützte Suche aus und überprüfen Sie deren Ausgabe:
   Bestätigen Sie, dass der Aufruf erfolgreich ist. Überprüfen Sie die ausgehandelte Protokollversion, falls
   Ihr Client sie meldet; andernfalls behandeln Sie die Version als unbekannt.
   
   ![Schritt 3: MCP-Servertool überprüfen](../../../../../../translated_images/de/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Starten Sie einen neuen Chat und geben Sie dem Agenten eine Eingabe:**
   Öffnen Sie einen neuen Chat im Copilot-Chat-Bereich. Nun können Sie dem Agenten Ihre Dokumentationsanfragen stellen. Der Agent verwendet den MCP-Server, um relevante Microsoft-Learn-Dokumentation abzurufen und direkt in Ihrem Editor anzuzeigen.

   - *"„Ich möchte einen Lernplan für Thema X erstellen. Ich werde mich 8 Wochen lang damit beschäftigen. Schlage mir für jede Woche Inhalte vor, die ich durcharbeiten sollte.“."*

   ![Schritt 4: Dem Agenten im Chat eine Eingabe geben](../../../../../../translated_images/de/step4-prompt-chat.12187bb001605efc.webp)

5. **Überprüfen Sie die Antwort:** Fragen Sie: „Suchen Sie die Übersicht zu Azure Functions in Microsoft
   Learn.“ Wenn der Toolaufruf erfolgreich ist, erwarten Sie Dokumentationslinks und eine Zusammenfassung;
   öffnen Sie die Links, um ihre Relevanz zu prüfen. Die Verfügbarkeit der Tools und die genauen Ergebnisse
   hängen vom Dienst und Ihrer Editorversion ab.
   
### Beispielanfragen

Hier sind einige Beispielanfragen, die Sie ausprobieren können. Diese Anfragen zeigen, wie der MCP-Server und Copilot zusammenarbeiten können, um sofortige, kontextbezogene Dokumentation und Referenzen anzubieten, ohne VS Code zu verlassen:

- „Zeige mir, wie man Azure Functions-Triggers verwendet.“
- „Füge einen Link zur offiziellen Dokumentation von Azure Key Vault ein.“
- „Was sind die Best Practices für die Sicherung von Azure-Ressourcen?“
- „Finde eine Schnellstartanleitung für Azure AI-Services.“

## Fehlerbehebung

Wenn der Server nicht aufgeführt ist, überprüfen Sie den Pfad der Workspace-Datei und das JSON anhand des
[VS Code-Leitfadens zur MCP-Konfiguration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Wenn ein aufgeführtes Tool fehlschlägt, überprüfen Sie den Netzwerkzugriff und die aktuelle
Kompatibilität des Servers. Gehen Sie nicht davon aus, dass ein konfigurierter Server einen Tool-Aufruf angenommen hat.
Für eine funktionierende lokale Alternative kehren Sie zur
[Python-Lösung](../python/README.md#troubleshooting).

## Überprüfung und Zusammenfassung

Können Sie erklären, warum eine Konfigurationsdatei allein keine Kompatibilität belegt?
Sie enthält eine Adresse; erst eine erfolgreiche Anfrage belegt, dass der
ausgewählte Client und Server kommunizieren können. Prüfen Sie verlinkte Quellen, bevor Sie
die Antwort verwenden, und kehren Sie dann zur [Fallstudie](../../README.md#check-your-understanding)
oder wählen Sie einen anderen Fall aus der [Übersicht](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->