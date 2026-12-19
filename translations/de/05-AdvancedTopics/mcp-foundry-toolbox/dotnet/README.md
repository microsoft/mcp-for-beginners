# .NET-Beispiel: gehosteter Agent mit Foundry Toolbox

**Optional – Cloud erforderlich.** Dieses Beispiel gehört zu
[Lektion 5.18](../README.md), die außerhalb des kostenlosen Einsteigerpfads liegt.

> [!WARNING]
> **Erfordert Azure (kostenpflichtige Ressourcen).** Du benötigst ein Azure-Abonnement, ein
> Microsoft Foundry-Projekt mit einer Toolbox und ein bereitgestelltes Modell. Diese
> Ressourcen können Kosten verursachen, solange sie vorhanden sind. Folge
> [den Anweisungen unter „Bereinigen“](#clean-up) nach Abschluss.

<!-- Separate callouts. -->

> Diese Lektion zielt auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hinweis zum gehosteten Endpunkt:** Dieses Ziel gilt für den lokalen Code und die Tools dieses Kurses
und nicht für den gehosteten Foundry-Toolbox-Endpunkt. Dieses Beispiel
bestätigt nicht, welche MCP-Version dieser Endpunkt unterstützt. Lies den Hinweis in
[Lektion 5.18](../README.md) bevor du dich auf ein bestimmtes `2026-07-28` Verhalten verlässt, und
verfolge den Fortschritt unter [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Übersicht

| Projekt | Zweck |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Gehosteter Agent auf `http://localhost:8088`. Bezieht seine Tools aus einer Toolbox mit `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Sendet dem Agenten eine Frage und fragt dich, bevor ein genehmigungspflichtiges Tool ausgeführt wird. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Die Genehmigungsprüfung. Keine Paketabhängigkeiten, daher leicht zu testen. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline-Smoke-Tests der Genehmigungsprüfung. Kein Azure erforderlich. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Vorlage für deine Einstellungen. Kopiere sie nach `.env`; niemals committen `.env`. |

`HostedAgent` verwendet `Microsoft.Agents.AI.Foundry` und
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, bei denen es sich um
Vorabversionen handelt.

## Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Ein Azure-Abonnement, ein Foundry-Projekt, ein bereitgestelltes Chatmodell und eine
  Toolbox. Markiere für die Genehmigungsdemo ein Toolbox-Tool als
  `require_approval=always`. Siehe
  [Toolbox-Endpunkt abrufen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Die [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  mit angemeldetem Konto `az login`, mit Zugriff auf das Projekt.

## Einrichten

Führe diese Befehle in diesem `dotnet` Ordner aus:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Bearbeite `.env` und lege Folgendes fest:

- `FOUNDRY_PROJECT_ENDPOINT`: den Projektendpunkt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: den Namen deiner Model-Bereitstellung.
- `TOOLBOX_NAME`: den Namen deiner Toolbox.

Der Agent wird mit einem Fehler beendet, wenn einer dieser Werte fehlt. `AddFoundryToolboxes`
verbindet sich mit dem Consumer-Endpunkt der Toolbox, daher verwendet dieses Beispiel immer die
Standardversion der Toolbox. Um eine neue Version zu verwenden, stufe sie hoch; siehe
[Toolbox-Version fixieren](../README.md#pin-a-toolbox-version).

## Offline-Tests ausführen

```bash
dotnet run --project tests
```

Die Ausführung gibt `PASS` für jede Prüfung aus und wird mit einem Exitcode ungleich null beendet, wenn eine
Prüfung fehlschlägt.

## Agent und Aufrufer ausführen

1. Starte den gehosteten Agenten in einem Terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Stelle in einem zweiten Terminal eine Frage, die dein Genehmigungstool benötigt:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wenn der Agent ein genehmigungspflichtiges Tool verwenden möchte, zeigt der Aufrufer den Tool
   Namen und die Argumente an und fragt `Approve this MCP tool call? (y/N):`. Gib `n`
   (oder drücke die Eingabetaste) und bestätige, dass das Tool nicht ausgeführt wird. Starte den Aufrufer
   erneut und gib `y` ein, damit es ausgeführt wird.

Wenn du Eingaben an den Aufrufer weiterleitest, lehnt er jede Genehmigungsanfrage
ohne Nachfrage ab. Der Aufrufer sendet niemals `"store": false`, da der Host einen
gespeicherten Zustand benötigt, um deine Antwort der Anfrage zuzuordnen. Siehe
[Genehmigung ist Aufgabe deines Codes](../README.md#approval-is-your-codes-job).

## Bereinigen

1. Beende den Agenten mit Ctrl+C und lösche `.env`.
2. Lösche die Toolbox und alle anderen von dir erstellten Ressourcen. Folge
   [Bereinigen nach Abschluss](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->