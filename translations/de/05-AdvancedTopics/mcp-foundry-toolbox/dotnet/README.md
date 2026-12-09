# .NET-Beispiel: gehosteter Agent mit Foundry Toolbox

**Optional – Cloud erforderlich.** Dieses Beispiel gehört zu
[Lektion 5.18](../README.md), die nicht zum kostenlosen Einsteigerpfad gehört.

> [!WARNING]
> **Erfordert Azure (kostenpflichtige Ressourcen).** Sie benötigen ein Azure-Abonnement, ein
> Microsoft Foundry-Projekt mit einer Toolbox und ein bereitgestelltes Modell. Diese
> Ressourcen können Kosten verursachen, solange sie vorhanden sind. Folgen Sie
> [Bereinigen](#clean-up) , wenn Sie fertig sind.

<!-- Separate callouts. -->

> Diese Lektion zielt auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hinweis zum gehosteten Endpunkt:** Dieses Ziel gilt für den lokalen Code und
die Tools dieses Kurses, nicht für den gehosteten Foundry-Toolbox-Endpunkt. Dieses Beispiel bestätigt nicht,
welche MCP-Revision dieser Endpunkt verwendet. Lesen Sie den Hinweis in
[Lektion 5.18](../README.md) , bevor Sie sich auf ein beliebiges `2026-07-28` Verhalten verlassen, und
verfolgen Sie den Fortschritt in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Inhalt

| Projekt | Zweck |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Gehosteter Agent auf `http://localhost:8088`. Bezieht seine Tools aus einer Toolbox mit `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Sendet dem Agenten eine Frage und fragt Sie, bevor ein Tool ausgeführt wird, für das eine Genehmigung erforderlich ist. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Die Genehmigungsprüfung. Keine Paketabhängigkeiten, daher leicht zu testen. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline-Smoke-Tests der Genehmigungsprüfung. Azure ist nicht erforderlich. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Vorlage für Ihre Einstellungen. Kopieren Sie sie nach `.env`; niemals committen `.env`. |

`HostedAgent` verwendet `Microsoft.Agents.AI.Foundry` und
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, bei denen es sich um
Vorabversionen handelt.

## Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Ein Azure-Abonnement, ein Foundry-Projekt, ein bereitgestelltes Chatmodell und eine
  Toolbox. Markieren Sie für die Genehmigungsdemo ein Toolbox-Tool als
  `require_approval=always`. Siehe
  [Toolbox-Endpunkt abrufen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Die [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  angemeldet als `az login`, mit Zugriff auf das Projekt.

## Einrichten

Führen Sie diese Befehle in diesem `dotnet` Ordner aus:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Bearbeiten Sie `.env` und legen Sie Folgendes fest:

- `FOUNDRY_PROJECT_ENDPOINT`: den Endpunkt Ihres Projekts,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: den Namen Ihrer Modellbereitstellung.
- `TOOLBOX_NAME`: den Namen Ihrer Toolbox.

Der Agent wird mit einem Fehler beendet, wenn einer dieser Werte fehlt. `AddFoundryToolboxes`
stellt eine Verbindung zum Consumer-Endpunkt der Toolbox her, sodass dieses Beispiel immer der
Standardversion der Toolbox folgt. Um eine neue Version zu verwenden, stufen Sie sie hoch; siehe
[Eine Toolbox-Version anheften](../README.md#pin-a-toolbox-version).

## Offline-Tests ausführen

```bash
dotnet run --project tests
```

Die Ausführung gibt `PASS` für jede Prüfung aus und beendet sich mit einem von null verschiedenen Code, wenn eine
Prüfung fehlschlägt.

## Agent und Aufrufer ausführen

1. Starten Sie den gehosteten Agenten in einem Terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Fragen Sie in einem zweiten Terminal etwas, das das Tool erfordert, für das Sie eine Genehmigung erteilen müssen:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wenn der Agent ein Tool aufrufen möchte, für das eine Genehmigung erforderlich ist, zeigt der Aufrufer den Tool-
   namen und die Argumente an und fragt `Approve this MCP tool call? (y/N):`. Geben Sie `n`
   (ein oder drücken Sie die Eingabetaste) und bestätigen Sie, dass das Tool nicht ausgeführt wird. Führen Sie den Aufrufer
   erneut aus und geben Sie `y` ein, damit es ausgeführt wird.

Wenn Sie Eingaben in den Aufrufer umleiten, verweigert er jede Genehmigungsanfrage
ohne nachzufragen. Der Aufrufer sendet niemals `"store": false`, da der Host
einen gespeicherten Zustand benötigt, um Ihre Antwort seiner Anfrage zuzuordnen. Siehe
[Genehmigungen liegen in der Verantwortung Ihres Codes](../README.md#approval-is-your-codes-job).

## Bereinigen

1. Beenden Sie den Agenten mit Ctrl+C und löschen Sie `.env`.
2. Löschen Sie die Toolbox und alle anderen Ressourcen, die Sie erstellt haben. Folgen Sie
   [Bereinigen, wenn Sie fertig sind](../README.md#clean-up-when-you-finish).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->