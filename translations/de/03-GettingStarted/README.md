# Erste Schritte

Diese Lektion richtet sich nach der [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Erstellen Sie Ihren ersten MCP-Server](../../../translated_images/de/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

## Ihr Lernpfad

Schließen Sie zuerst [die Kernkonzepte ab](../01-CoreConcepts/README.md). Folgen Sie dann diesen
Lektionen der Reihe nach. Ein **Server** stellt Tools oder Daten bereit; ein **Client** stellt eine Verbindung
dazu her. Ein großes Sprachmodell (LLM) ist für die ersten beiden Lektionen optional.
Stdio steht für Standardeingabe und -ausgabe: die Datenströme, über die ein Host
Nachrichten mit einem lokalen Serverprozess austauscht.

1. [Erstellen Sie Ihren ersten Server](01-first-server/README.md).
2. [Erstellen Sie einen Client](02-client/README.md).
3. [Fügen Sie Ihrem Client ein LLM hinzu](03-llm-client/README.md).
4. [Verwenden Sie einen Server in Visual Studio Code](04-vscode/README.md).
5. [Verwenden Sie den lokalen Stdio-Transport](05-stdio-server/README.md).
6. [Verwenden Sie Streamable HTTP](06-http-streaming/README.md).
7. [Untersuchen und debuggen Sie einen Server](13-mcp-inspector/README.md).

Befassen Sie sich als Nächstes mit [der MCP-Sicherheit](../02-Security/README.md), dann mit
[einfacher Authentifizierung](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)und
[der Microsoft Entra-Sicherheit](../05-AdvancedTopics/mcp-security-entra/README.md).
Kehren Sie zurück, um [zu testen](08-testing/README.md) und
[zu deployen](09-deployment/README.md), und fahren Sie dann fort mit
[der praktischen Implementierung](../04-PracticalImplementation/README.md).

### Optionale Lernpfade

Entdecken Sie das [Microsoft Foundry Toolkit](07-aitk/README.md) oder
[andere MCP-Hosts](12-mcp-hosts/README.md) , sobald Sie einen lokalen Server ausführen können.
Probieren Sie nach dem Kernpfad [fortgeschrittene Servernutzung](10-advanced/README.md),
[zustandslose Anfragen und explizite Handles](17-stateless-core/README.md),
[Benutzereingaben über mehrere Roundtrips](18-multi-round-trip/README.md) (einschließlich
URL-Modus: Fragen im Browser stellen, ohne Anmeldedaten offenzulegen),
[Abonnements und Änderungsereignisse](19-subscriptions/README.md),
[migrieren Sie einen November-Peer und weisen Sie nach, welches Protokoll ausgeführt wurde](20-migrate-legacy-peer/README.md), oder
[MCP Apps](15-mcp-apps/README.md). Diese Themen gehen über den Einsteigerpfad hinaus.

Die eigenständigen Sampling-Demos wurden entfernt. Siehe
[wohin Lektion 3.14 verschoben wurde](14-sampling/README.md): Fragen Sie in 3.18 einen Benutzer oder rufen Sie
direkt in 5.6 ein Modell auf.

**Optional – Cloud erforderlich:** [Was ist Foundry Toolbox?](16-foundry-toolbox/README.md)
listet die Tools in einer Microsoft Foundry-Toolbox auf. Dafür werden kostenpflichtige (Azure-Ressourcen)
benötigt, und es gehört nicht zum kostenlosen Einsteigerpfad.

Das Model Context Protocol (MCP) ist ein offenes Protokoll, das standardisiert, wie Anwendungen LLMs Kontext bereitstellen. Stellen Sie sich MCP als USB-C-Anschluss für KI-Anwendungen vor – es bietet eine standardisierte Möglichkeit, KI-Modelle mit verschiedenen Datenquellen und Tools zu verbinden.

## Lernziele

Am Ende dieser Lektion können Sie:

- Entwicklungsumgebungen für MCP in C#, Java, Python, TypeScript und JavaScript einrichten
- Einfache MCP-Server mit benutzerdefinierten Funktionen erstellen und bereitstellen (Ressourcen, Prompts und Tools)
- Hostanwendungen erstellen, die eine Verbindung zu MCP-Servern herstellen
- MCP-Implementierungen testen und debuggen
- Häufige Einrichtungsprobleme und ihre Lösungen verstehen
- Ihre MCP-Implementierungen mit beliebten LLM-Diensten verbinden

## Ihre MCP-Umgebung einrichten

Bevor Sie mit der Arbeit mit MCP beginnen, sollten Sie Ihre Entwicklungsumgebung vorbereiten und den grundlegenden Arbeitsablauf verstehen. Dieser Abschnitt führt Sie durch die ersten Einrichtungsschritte, damit Sie reibungslos mit MCP starten können.

### Voraussetzungen

Bevor Sie mit der MCP-Entwicklung beginnen, stellen Sie sicher, dass Folgendes vorhanden ist:

- **Entwicklungsumgebung**: Für die von Ihnen gewählte Sprache (C#, Java, Python, TypeScript oder JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm oder ein beliebiger moderner Code-Editor
- **Paketmanager**: NuGet, Maven/Gradle, pip oder npm/yarn
- **API-Schlüssel**: Nur für Beispiele, die einen externen KI-Dienst aufrufen; der erste
  lokale Server und Client benötigen keinen. Speichern Sie Schlüssel nicht in der Versionsverwaltung.


### Offizielle SDKs

In den kommenden Kapiteln sehen Sie Lösungen, die mit Python, TypeScript,
Java und .NET entwickelt wurden. Hier finden Sie die offiziellen SDKs.

Die Unterstützung durch SDKs für MCP `2026-07-28` wird sprachspezifisch schrittweise eingeführt.
Prüfen Sie vor dem Ausführen eines Beispiels die Paketversion und die Versionshinweise des SDKs
auf unterstützte Protokollrevisionen. Siehe die
[offizielle SDK-Liste](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – In Zusammenarbeit mit Microsoft gepflegt
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – In Zusammenarbeit mit Spring AI gepflegt
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – Die offizielle TypeScript-Implementierung
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – Die offizielle Python-Implementierung (`MCPServer`, vor `FastMCP` SDK 2.x genannt)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – Die offizielle Kotlin-Implementierung
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – In Zusammenarbeit mit Loopwork AI gepflegt
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – Die offizielle Rust-Implementierung
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) – Die offizielle Go-Implementierung

## Überprüfen Sie Ihr Verständnis

1. Worin besteht der Unterschied zwischen einem MCP-Client und einem MCP-Server?
2. Welcher Transport startet einen lokalen Server als Unterprozess?
3. Was sollten Sie lernen, bevor Sie einen Server für andere Benutzer zugänglich machen?

Ein MCP-Client stellt eine Verbindung zu einem Server her, der Funktionen wie Tools bereitstellt.
Der Stdio-Transport verwendet einen lokalen Unterprozess. Befassen Sie sich mit dem Sicherheitsabschnitt, bevor Sie
einen Server für andere verfügbar machen.

## Wichtige Erkenntnisse

- Das Einrichten einer MCP-Entwicklungsumgebung ist mit sprachspezifischen SDKs unkompliziert
- Zum Erstellen von MCP-Servern gehört es, Tools mit klaren Schemas zu erstellen und zu registrieren
- MCP-Clients stellen Verbindungen zu Servern und Modellen her, um erweiterte Funktionen zu nutzen
- Tests und Debugging sind für zuverlässige MCP-Implementierungen unerlässlich
- Die Bereitstellungsoptionen reichen von der lokalen Entwicklung bis hin zu cloudbasierten Lösungen

## Üben

Wir haben eine Reihe von Beispielen zusammengestellt, die die Übungen in allen Kapiteln dieses Abschnitts ergänzen. Außerdem enthält jedes Kapitel eigene Übungen und Aufgaben.

- [Java-Rechner](./samples/java/calculator/README.md)
- [.NET-Rechner](./samples/csharp/README.md)
- [JavaScript-Rechner](./samples/javascript/README.md)
- [TypeScript-Rechner](./samples/typescript/README.md)
- [Python-Rechner](./samples/python/README.md)

## Zusätzliche Ressourcen

- [Erstellen Sie Agents mit dem Model Context Protocol in Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Wie geht es weiter?

Beginnen Sie mit der ersten Lektion: [Ihren ersten MCP-Server erstellen](01-first-server/README.md)

Folgen Sie nach Inspector den Abschnitten zu Sicherheit und Tests in
[Ihrem Lernpfad](#your-learning-path) , bevor Sie mit Modul 4 fortfahren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->