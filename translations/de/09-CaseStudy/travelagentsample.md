# Fallstudie: Azure AI-Reiseagenten

## Überblick

[Azure AI-Reiseagenten](https://github.com/Azure-Samples/azure-ai-travel-agents)
ist eine Referenzanwendung mit mehreren Agenten. Ihr Orchestrator interpretiert eine Reise
anfrage und ruft spezialisierte Tools über MCP-Clients auf. MCP standardisiert diese
Tool-Interaktionen; es orchestriert selbst keine Agenten und speichert keine Unterhaltungen.

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 20–40 Minuten, ohne Einrichtung, Downloads,
und Cloud-Bereitstellung. Schließen Sie den [Dokumentationsfall](./docs-mcp/README.md)
zuerst ab. Diese Untersuchung erfordert einen Browser und die verlinkte Quelle; die Ausführung
der Anwendung ist optional.

Ein *Orchestrator* ist Anwendungscode, der Schritte koordiniert. Ein MCP-Client
verbindet diese Anwendung mit einem Server, der Operationen namens Tools bereitstellt.

Diese Beschreibung folgt dem Upstream-
[README in Revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
zuletzt geprüft am 3. Dezember 2026. Die Kompatibilität der externen Anwendung mit
MCP 2026-07-28 wurde hier nicht überprüft. Eine Architekturbeschreibung ist kein Nachweis für
Protokollunterstützung oder Produktionsreife.

## Lernziele

- Unterscheiden Sie die Anwendungsorchestrierung vom MCP-Toolzugriff.
- Verfolgen Sie eine Benutzeranfrage durch spezialisierte Dienste und zurück zur Benutzeroberfläche.
- Vergleichen Sie Orchestrierungsframeworks und halten Sie dabei die Tool-Grenze konsistent.
- Ermitteln Sie, wo Deployment, Identität, Modellinferenz und Observability hingehören.

## Architektur

![Reise-App-Oberfläche, Orchestratoren und unabhängig gehostete MCP-Toolserver](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Die vorgelagerte Anwendung dokumentiert drei eigenständige Orchestrierungsoptionen:
**LangChain.js**, **LlamaIndex.TS**, und **Microsoft Agent Framework**. Jeder
Orchestrator koordiniert Agenten und MCP-Clients. MCP-Server werden
unabhängig in Python, Node.js, Java und .NET implementiert.

Die dokumentierten Zuständigkeiten des Agenten sind:

| Komponente | Verantwortung |
|---|---|
| Verständnis der Kundenanfrage | Reisepräferenzen aus der Anfrage des Nutzers extrahieren. |
| Reisezielempfehlung | Reiseziele basierend auf diesen Präferenzen vorschlagen. |
| Reiseplanerstellung | Eine Reiseroute und einen Reiseplan zusammenstellen. |
| Echo Ping | Ein kleines MCP-Serverbeispiel für Verbindungstests bereitstellen. |

Container unterstützen die Bereitstellung in Azure Container Apps. Die README des Upstream-Projekts
beschreibt außerdem die OpenTelemetry-Instrumentierung und das Aspire-Dashboard. Der
Orchestrator, Modellanbieter und MCP-Server sind separate Aspekte: Die Änderung eines
Modellendpunkts muss nicht das Eingabeschema eines Tools ändern.

Gehen Sie nicht davon aus, dass jede Bereitstellung Azure AI Search umfasst, dass ein MCP
Server die Konversation verwaltet oder dass Identitätskontrollen allein deshalb aktiviert sind,
weil die Anwendung in Azure ausgeführt wird. Prüfen Sie die ausgewählte Upstream-Variante
und die Bereitstellungskonfiguration auf diese Eigenschaften.

## Einen Reiseantrag befolgen

Berücksichtigen Sie die Anfrage: „Plane einen dreitägigen Aufenthalt in Paris mit Museen und öffentlichen
Verkehrsmitteln.“

1. Die Benutzeroberfläche sendet die Anfrage an den ausgewählten Anwendungsorchestrator.
2. Die Komponente zum Verständnis von Anfragen extrahiert Reiseziel, Dauer und
   Präferenzen. Der Host behält alle benötigten Gesprächszustände bei.
3. Der Orchestrator verwendet MCP-Clients, um die passenden Tools für das Reiseziel und
   die Reiseroute aufzurufen. Jeder Server validiert seine Tool-Argumente unabhängig.
4. Der Orchestrator kombiniert die Tool-Ergebnisse mit der Modellausgabe und gibt einen Plan
   an die Benutzeroberfläche zurück.
5. Die Observability erfasst die einzelnen Aufrufe, damit Fehler von einer unvollständigen oder nicht unterstützten Empfehlung
   unterschieden werden können.

Dies ist eine konzeptionelle Ablaufspur der dokumentierten Komponenten, keine aufgezeichnete
Ausführung. Reiseempfehlungen sind keine bestätigten Buchungen. Jede Erweiterung
die bucht oder bezahlt, benötigt eine ausdrückliche Genehmigung und serverseitige Autorisierung;
Tool-Anmerkungen sind Hinweise, keine Durchsetzung von Berechtigungen.

## Praktische Untersuchung

Verwenden Sie die Upstream-
[Einrichtungs- und Architekturhinweise](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
für die ausgewählte Revision, statt ein altes Bereitstellungsskript zu kopieren.

1. Suchen Sie im verlinkten README das Architekturdiagramm und wählen Sie einen
   Orchestrator aus. Identifizieren Sie im Diagramm die UI, den Orchestrator und die Tool-Server.
2. Halten Sie den Pfad der Paris-Anfrage vom Benutzer zum Itinerary-Service
   und zurück fest. Vergleichen Sie ihn mit [dem konzeptionellen Ablauf oben](#follow-a-travel-request).
3. Optional: Untersuchen Sie die ausgewählte Implementierung, um das Schema eines Tools und seine
   Implementierung nachzuverfolgen. Halten Sie dessen Eingaben, Ausgaben, Datenquellen und Fehler fest.
4. Wenn Sie es in Ihrer eigenen Umgebung ausführen, prüfen Sie die tatsächliche Protokollrevision.
   Senden Sie für MCP 2026-07-28 eine Anfrage mit der `2026-07-28` Version in
   `_meta` (zum Beispiel `server/discover`, und prüfen Sie anschließend `supportedVersions`),
   Listen Sie dann ein schreibgeschütztes Tool auf und rufen Sie es auf. Ein erfolgreicher `initialize` Handshake belegt
   nur die Interoperabilität mit älteren Versionen, nicht die Unterstützung des aktuellen Protokolls.
5. Vergleichen Sie dieselbe Tool-Grenze in einer anderen Orchestrierungsvariante. Trennen Sie
   frameworkspezifischen Zustand von Protokollnachrichten und Geschäftslogik.

Die lokale Upstream-Vorschau verwendet Docker Model Runner und ein großes Modell; sie ist
nicht Teil der Offline-Python-Testsuite dieses Moduls. Eine Azure-Bereitstellung kann
kostenpflichtige Ressourcen erstellen. Prüfen Sie vor der Ausführung die Voraussetzungen, Kostenschätzungen, Identitätseinstellungen
und Anweisungen zum Bereinigen.

Wenn sich ein Quellpfad geändert hat, verwende das oben angeheftete README, statt anzunehmen
dass der neueste Branch identisch ist. Wenn ein lokales Modell oder ein Container nicht startet,
überprüfe die Voraussetzungen und Protokolle des Upstream-Projekts; die Diagrammübung erfordert keine
Bereitstellung.

## Überprüfe dein Verständnis

Welche Komponente koordiniert Agenten? Das übernimmt der Orchestrator; MCP überträgt
Client-Server-Tool-Anfragen. Eine Empfehlung ist keine bestätigte Buchung.
Für ein Buchungstool ist eine ausdrückliche Genehmigung erforderlich, und die Autorisierung muss auf dem
Server durchgesetzt werden, nicht nur im Prompt.

## Übertragbare Muster

Behalten Sie die Orchestrierung in der Anwendung, stellen Sie schmale Tool-Schnittstellen bereit und
validieren Sie Daten an der Servergrenze. Verwenden Sie Identität und Autorisierung pro Anfrage
für geschützte HTTP-Tools, statt sich auf eine vorherige Verbindung oder eine
Sitzungskennung zu verlassen. Bevorzugen Sie den
[aktuellen MCP-Autorisierungsablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
für geschützte Remote-Server; rufen Sie stdio-Zugangsdaten aus der Umgebung ab.

Dies sind Designempfehlungen für Ihre Implementierung und keine Behauptungen, dass
jede vorgelagerte Variante sie bereits umsetzt.

## Verweise

- [Quellcode der Azure AI-Reiseagenten](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP-Versionierung 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Moderner lokaler MCP-Dokumentationsclient](./docs-mcp/solution/python/README.md)

## Was kommt als Nächstes

- Zurück: [Abruf von Dokumentation](./docs-mcp/README.md)
- Optionaler nächster Fall: [Aktualisieren von Azure DevOps-Elementen über YouTube](./UpdateADOItemsFromYT.md)
- Zurück zu: [Überblick über Fallstudien](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->