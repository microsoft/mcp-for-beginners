# Einen gehosteten Agent mit Foundry Toolbox erstellen

**Optional – Cloud erforderlich.** Diese Lektion gehört nicht zum kostenlosen Einsteigerpfad.

**Stufe 5 · Fortgeschritten · Optional.** **Geschätzter Zeitaufwand:** 60–90 Minuten,
ohne Bereitstellung der Cloud-Ressourcen. **Voraussetzung:**
[Was ist Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(Lektion 3.16) und
[MCP in Foundry-Agents integrieren](../mcp-foundry-agent-integration/README.md)
(Lektion 5.13).

> [!WARNING]
> **Azure erforderlich (kostenpflichtige Ressourcen).** Du benötigst ein Azure-Abonnement, ein
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> Projekt mit einer Toolbox und einem bereitgestellten Modell. Diese Ressourcen können Kosten verursachen,
> solange sie existieren. Überspringe diese Lektion, wenn du dem kostenlosen Einsteigerpfad folgst;
> nichts Späteres im Kurs hängt davon ab. Wenn du fertig bist, folge den Anweisungen unter
> [Nach Abschluss bereinigen](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Diese Lektion zielt auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ab.

**Hinweis zum gehosteten Endpunkt:** Dieses Ziel gilt für den lokalen Code und
die Tools dieses Kurses, nicht für den gehosteten Dienst von Microsoft. In dieser Lektion wird nicht bestätigt, welche MCP-
Version der gehostete Foundry-Toolbox-Endpunkt verwendet; außerdem hat der Kurs diesen Endpunkt nicht
mit `2026-07-28` getestet. Die Beispiele hier rufen die Toolbox
über die Agent-Bibliotheken von Microsoft auf und geben daher keine Protokollversion aus.
Bevor du dich auf ein Verhalten von `2026-07-28` verlässt, überprüfe die
[Foundry-Toolbox-Dokumentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
und führe das
[Listenskript aus Lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python)
aus, das die Version ausgibt, die deine Toolbox aushandelt. Verfolge den Fortschritt unter
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Was du lernen wirst

Am Ende dieser Lektion kannst du:

- Einen gehosteten Agent in Python oder .NET ausführen, der seine Tools aus einer Foundry-
  Toolbox bezieht.
- Zeigen, dass `require_approval=always` einen Tool-Aufruf nicht von selbst verhindert, und
  eine Genehmigungsprüfung aufseiten des Aufrufers hinzufügen, die zuerst den Benutzer fragt.
- Einen Agent auf eine bestimmte Toolbox-Version festlegen und erklären, wie die Übernahme in die nächste Umgebung funktioniert.
- Erklären, wann die Toolsuche für eine große Toolbox aktiviert werden sollte.
- Beschreiben, wie sich eine Toolbox im Namen eines Benutzers bei einem nachgelagerten Tool anmeldet.

## Toolkit, Toolbox und Bridge sind verschiedene Dinge

**Foundry Toolkit** ist eine VS-Code-Erweiterung, die Startcode für eine
Toolbox generieren kann. **Foundry Toolbox** ist der verwaltete MCP-Endpunkt, den diese Lektion verwendet. Die
**MCP-Bridge** in [Lektion 5.13](../mcp-foundry-agent-integration/README.md) ist
ein Kursmuster, bei dem dein eigener Code MCP-Tools an einen Agent übergibt. Siehe die
[Vergleichstabelle](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
und die Glossareinträge für
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) und
[MCP-Bridge](../../00-Introduction/glossary.md#mcp-bridge).

## So funktionieren die Beispiele

Jedes Beispiel besteht aus zwei Programmen:

- Einem **gehosteten Agent**, der das Responses-Protokoll unter
  `http://localhost:8088` bereitstellt. Er verbindet sich über MCP mit deiner Toolbox, wobei er ein
  Microsoft-Entra-Token verwendet, und überlässt dem Modell die Auswahl der Tools.
- Einem kleinen **Aufrufer**, der eine Frage an den Agent sendet. Wenn der Agent ein Tool
  ausführen möchte, für das eine Genehmigung erforderlich ist, zeigt der Aufrufer den Toolnamen und die
  Argumente an und fragt dich `y/N`, bevor irgendetwas ausgeführt wird.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Textalternative:* Du stellst dem Aufrufer eine Frage, und der Aufrufer sendet sie an
den gehosteten Agent. Der Agent listet die Tools der Toolbox auf. Wenn das Modell ein
genehmigungspflichtiges Tool auswählt, gibt der Agent eine Genehmigungsanfrage zurück, anstatt
es aufzurufen. Der Aufrufer zeigt dir den Toolnamen und die Argumente an und fragt nach `y`.
Er sendet deine Antwort in derselben Unterhaltung zurück. Der Agent ruft das Tool
nur auf, wenn du zugestimmt hast; andernfalls antwortet er ohne das Tool.

| Sprache | Gehosteter Agent | Aufrufer | Genehmigungsprüfung |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Die Schritte zur Einrichtung und Ausführung findest du in der [Python-README](python/README.md) und der
[.NET-README](dotnet/README.md).

## Genehmigungen sind Aufgabe deines Codes

In einer Toolbox kannst du ein Tool mit `require_approval=always` markieren
([require_approval für ein Tool konfigurieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Diese Einstellung ist **Metadaten**. Der MCP-Endpunkt der Toolbox **blockiert**
`tools/call` für dieses Tool nicht, sodass ein Agent es weiterhin aufrufen kann, ohne dass jemand
gefragt wird. Auch ein Satz in der Systemaufforderung wie „Immer zuerst fragen“ setzt
nichts durch. Der Code, der den Agent ausführt, muss pausieren, den
Benutzer fragen und erst nach einer Zustimmung fortfahren. Siehe
[Toolgenehmigungen durchsetzen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agent-Frameworks helfen, aber sie übernehmen nicht die Prüfung:

- In Python liest `FoundryToolbox` die Metadaten des Tools `require_approval`,
  wenn du `approval_mode` nicht festlegst, und wandelt einen Aufruf dieses Tools in eine
  `mcp_approval_request` um.
- In .NET umschließt `AddFoundryToolboxes` die Tools `always`, sodass sie eine
  Genehmigungsanfrage erstellen, anstatt ausgeführt zu werden.

Beide **erstellen** lediglich die Anfrage. Etwas muss sie noch einer Person anzeigen
und eine Antwort zurücksenden. In diesen Beispielen ist das der Aufrufer; die Entscheidung
trifft eine kleine Funktion, die du testen kannst:

- Sie genehmigt nur, wenn du `y` oder `yes` eingibst.
- Sie **verweigert** alles andere, einschließlich einer leeren Zeile.
- Sie **verweigert** die Anfrage, wenn niemand gefragt werden kann (zum Beispiel, wenn die Eingabe weitergeleitet wird oder das
  Programm in CI ausgeführt wird).
- Sie **verweigert** eine Anfrage, die sie nicht erhalten hat, oder eine Anfrage mit fehlendem Toolnamen oder
  Argumenten, die kein JSON-Objekt sind.
- Sie sendet die Antwort als `mcp_approval_response` mit der passenden
  `approval_request_id` in derselben Unterhaltung (`previous_response_id`).

Python (`approval.py`, gekürzt; die vollständige Version gibt auch aus, warum sie die Anfrage verweigert):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) folgt denselben Regeln in `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Deaktiviere die Antwortspeicherung nicht.** Der gehostete Agent speichert jede ausstehende
> Genehmigungsanfrage, damit er deine Antwort ihr zuordnen kann. Wenn der Aufrufer
> `"store": false` sendet, speichert der Python-Host diesen Status nicht und deine
> `mcp_approval_response` kann nicht zugeordnet werden. In den Beispielen wird `store` nie festgelegt.

Learn empfiehlt `require_approval: never`, sofern deine Laufzeit nicht pausieren,
eine Antwort erfassen und fortfahren kann. Diese Beispiele können das, weshalb sie
`always` beibehalten. Vergleiche dies mit den anderen Genehmigungsinhalten des Kurses:

- Die Anleitung zu Genehmigungen unter [Ein LLM zu deinem Client hinzufügen](../../03-GettingStarted/03-llm-client/README.md).
- Die typisierte Genehmigung mit `yes` in [Lektion 5.13](../mcp-foundry-agent-integration/README.md).
- [Genehmigungen sind Aufgabe deines Agents](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  in Lektion 3.16.
- Das [Sicherheitsmodul](../../02-Security/README.md).

## Eine Toolbox-Version festlegen

Jede Änderung an einer Toolbox erstellt eine neue, unveränderliche **Version**
([Toolbox-Versionen verwalten](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Die erste Version wird zum Standard der Toolbox `default_version`. Spätere Versionen
erreichen die Agents erst, wenn Sie
[eine davon zum Standard machen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Eine Toolbox hat zwei Endpunkte
([MCP-Endpunkt der Toolbox abrufen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rolle | Endpunkt | Verhalten |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Stellt immer die aktuelle Version bereit: `default_version` |
| Entwickler | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Stellt genau diese Version bereit |

Wählen Sie den passenden Endpunkt
([Toolbox-Endpunkt auswählen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Dem Standard folgen** (Consumer-Endpunkt). Wenn Sie eine neue Version zum Standard machen, ändern sich
  die Tools Ihres Agents, ohne dass er erneut bereitgestellt werden muss. Beide Beispiele verwenden standardmäßig diesen Endpunkt.
- **Eine Version festlegen** (Entwickler-Endpunkt). Ihr Agent behält dieselben Tools,
  bis Sie seine Konfiguration ändern. So können Sie eine Version testen, bevor Sie
  sie zum Standard machen, oder Änderungen Agent für Agent einführen.

Legen Sie im Python-Beispiel eine Version fest, indem Sie `TOOLBOX_ENDPOINT` auf den
Entwickler-Endpunkt setzen; dieser hat Vorrang vor `TOOLBOX_NAME`. Das .NET-Beispiel
verwendet `AddFoundryToolboxes` mit einem Toolbox-Namen. Dadurch wird eine Verbindung zum Consumer-
Endpunkt hergestellt und der Standardversion gefolgt.

## Tools in einer großen Toolbox finden

Enthält eine Toolbox viele Tools, verschwendet das Senden aller Beschreibungen an das Modell
Kontext und erhöht die Wahrscheinlichkeit falscher Entscheidungen.
[Toolsuche](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
behebt dieses Problem. Fügen Sie `{"type": "toolbox_search"}` zur Toolbox hinzu oder wählen Sie **Tool-
Suche** in Foundry Toolkit aus. Dann blendet `tools/list` die Tools der Toolbox aus und
gibt stattdessen zwei Hilfstools zurück
([Funktionsweise der Toolsuche](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` nimmt eine natürlichsprachliche `query` und einen optionalen `limit`
  (Standardwert 5, Maximum 10) entgegen und gibt die am besten passenden Tooldefinitionen zurück,
  sortiert nach BM25.
- `call_tool` führt ein gefundenes Tool anhand seines Namens aus.

Learn empfiehlt die Toolsuche, wenn eine Toolbox mehr als 10–15 Tools enthält. Damit
wichtige Tools leicht zu finden sind, setzen Sie `pin` oder `additional_search_text` für ein Tool
([Toolsuche optimieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Die Genehmigung gilt weiterhin: Die Prüfung des Aufrufers sieht den **tatsächlichen** Toolnamen und
die Argumente in der Genehmigungsanfrage. Lesen Sie diese daher sorgfältig, bevor Sie eine
`call_tool` Anfrage genehmigen. Für die Toolsuche sind keine Codeänderungen an den Beispielen nötig.

## Im Namen des Benutzers anmelden

Ihr Agent meldet sich bei der Toolbox immer mit seiner eigenen Entra-Identität an (bzw. mit Ihren
Entwickleranmeldedaten bei lokaler Ausführung). Manche nachgelagerten Tools müssen außerdem
wissen, **welcher Benutzer** die Anfrage stellt, etwa um nur die E-Mails oder
Dateien dieses Benutzers zu lesen. Das richten Sie in der **Projektverbindung**, des Tools ein, nicht im
Agent-Code ([Microsoft Entra-Benutzerdelegierung konfigurieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Wählen Sie einen Authentifizierungstyp für die Verbindung
([Authentifizierungstyp auswählen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Authentifizierungstyp | Wer handelt | Hinweise |
| --- | --- | --- |
| `UserEntraToken` | Foundry oder die Agent-Identität im Namen des Benutzers | Verwendet den Benutzerkontext aus der eingehenden Agent-Anfrage |
| `AgentOnBehalfOfUser` (**Vorschau**) | Die Agent-Identität im Namen des Benutzers | Erfordert das Endpunktschema `AgentBlueprint` für den Endpunkt |
| `OAuth2` | Der Benutzer meldet sich während der Unterhaltung beim Tool an | Der Benutzer erteilt eine separate OAuth-Einwilligung |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Textalternative:* Der Benutzer meldet sich bei der Client-App an, die die
Anfrage an den gehosteten Agent sendet. Der Agent ruft die Toolbox mit seinem eigenen Token und
der Aufruf-ID der Anfrage auf. Die Toolbox sucht die Verbindung des Tools, beschafft ein
delegiertes Token für diesen Benutzer und ruft das nachgelagerte Tool auf. Das Tool gibt
nur Daten zurück, die dieser Benutzer sehen darf.

Beachten Sie diese Regeln:

- Die Integrationen für gehostete Agents übergeben die Aufruf-ID der Anfrage für
  Sie an die Toolbox (den `x-agent-foundry-call-id` Header). Kodieren Sie sie niemals fest und verwenden Sie keine ID
  aus einer anderen Anfrage erneut.
- [OpenAPI-Tools unterstützen kein OAuth-Identitäts-Passthrough](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  auch nicht in einer Toolbox. Verwenden Sie für sie anonyme, schlüsselbasierte oder
  Managed-Identity-Authentifizierung.
- Testen Sie mit zwei verschiedenen Benutzern und prüfen Sie, ob jeder nur seine eigenen Daten sieht.
  Protokollieren Sie keine Tokens oder Einwilligungslinks.

Erläuterungen zu den Konzepten finden Sie unter
[Optionen für die Benutzerdelegierung](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
und
[Agent mit der Toolbox verbinden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Vorschaufunktionen

Diese Toolbox-Funktionen befinden sich in der **Vorschau**. Sie können sich ändern und sind möglicherweise
nicht in jeder Region verfügbar:

- **Skills** (**Vorschau**):
  [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Verwaltete Connectors** (**Vorschau**): verwaltete MCP-Server auf Basis von
  [Connector-Namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Lange laufende Aufgaben** (**Vorschau**):
  [Lange laufende Vorgänge](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn verknüpft diese Funktion mit der MCP-Spezifikation `2025-11-25`. Dieser Kurs
  hat sie nicht mit `2026-07-28`getestet; siehe
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** Authentifizierung (**Vorschau**): siehe
  [Im Namen des Benutzers anmelden](#sign-in-on-the-users-behalf).

Die Beispiele hängen von keiner Vorschaufunktion ab.

## Beispiele ausführen

1. Erstellen oder verwenden Sie eine Toolbox mit mindestens einem Tool. Um die Genehmigungsprüfung
   zu testen, markieren Sie ein Tool als `require_approval=always`. Folgen Sie
   [Toolbox-Endpunkt abrufen](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   in Lektion 3.16.
2. Folgen Sie der [Python-README](python/README.md) oder der
   [.NET-README](dotnet/README.md) zum Einrichten von `.env`, starten Sie den Agent und führen Sie
   den Aufrufer aus.
3. Stellen Sie eine Frage, für die das genehmigungspflichtige Tool benötigt wird. Antworten Sie zunächst mit `n` und prüfen Sie, ob das
   Tool nicht ausgeführt wird. Fragen Sie dann erneut und antworten Sie mit `y`.
4. Führen Sie die Offline-Tests aus. Sie prüfen die Genehmigungsregeln ohne Azure.

## Andere Sprachen

Microsoft pflegt Toolbox-Integrationen nur für **Python und .NET** , daher enthält diese
Lektion keine Beispiele für TypeScript, Java oder Rust. Eine andere Sprache
würde einen einfachen MCP Streamable HTTP-Client, eine eigene Entra-Anmeldung für
`https://ai.azure.com/.default`und eine eigene Implementierung des Laufzeitvertrags für
gehostete Agents benötigen
([Toolbox mit einem gehosteten Agent verwenden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Beispiele für andere Sprachen sind geplant. Sie warten auf Tests mit
der MCP-Spezifikation `2026-07-28`; verfolgen Sie den Fortschritt unter
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nach Abschluss aufräumen

Löschen Sie die erstellten Ressourcen, damit keine weiteren Kosten anfallen. Verwenden Sie die
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` Version 1.25 oder höher mit der `microsoft.foundry` Erweiterung):

1. Stoppen Sie den lokalen Agent (Strg+C) und löschen Sie Ihre `.env`
   Datei. Wenn Sie den Python-Host ausgeführt haben, können Sie auch dessen lokalen Statusordner löschen
   (`~/.agentserver/state_stores`oder den Ordner in `AGENTSERVER_STATE_ROOT`).
2. Löschen Sie die Toolbox. Ihr Endpunkt funktioniert danach nicht mehr:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Wenn die Toolbox in Ihrer `azure.yaml`, `azd deploy --all`
   deklariert ist, wird sie durch diesen Befehl erneut erstellt; entfernen Sie sie daher auch aus `azure.yaml` .
3. Löschen Sie alle Verbindungen, die Sie nur für diese Lektion erstellt haben:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Wenn `azd` das Foundry-Projekt für diese Lektion erstellt hat, führe `azd down` in
   diesem Ordner aus. Dadurch werden die Ressourcengruppe des Projekts und
   alles darin dauerhaft gelöscht. Führe den Befehl daher nicht für ein gemeinsam genutztes Projekt aus. Wenn du
   ein **vorhandenes** Projekt ausgewählt hast, lässt `azd down` das Projekt, seine Ressourcengruppe
   und alle gehosteten Agents, die du bereitgestellt hast, unverändert bestehen. Lösche sie
   separat, wenn du sie nicht mehr benötigst (zum Beispiel im Foundry-Portal).
5. Wenn du nur für diese Lektion eine Ressourcengruppe erstellt hast, kannst du sie stattdessen im
   Azure-Portal löschen.

Siehe [Ressourcen bereinigen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Fehlerbehebung

| Symptom | Was ist zu prüfen? |
| --- | --- |
| Der Agent wird mit einem Fehler wegen einer fehlenden Einstellung beendet | Kopiere `.env.example` nach `.env` und trage alle Werte ein. |
| HTTP 401 oder 403 von der Toolbox | Melde dich erneut mit `az login` an und überprüfe deine Rolle im Projekt. Siehe [Den Agent bei der Toolbox authentifizieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Der Agent startet, hat aber keine Tools | Überprüfe `TOOLBOX_NAME` und ob die Standardversion Tools enthält. Siehe [Verbindung beheben](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Es wird keine Genehmigungsaufforderung angezeigt | Das Tool ist in der Version, die dein Agent verwendet, nicht als `require_approval=always` markiert. Überprüfe die Version oder lege sie fest. |
| Die Genehmigungsantwort wird abgelehnt | Der Aufrufer hat die Antwort in einer neuen Unterhaltung gesendet oder der Speicher war deaktiviert. Sende sie mit `previous_response_id` und setze `store` nicht auf `false`. |
| Der Aufrufer lehnt ab, ohne nachzufragen | Die Eingabe ist nicht interaktiv (über Pipe weitergeleitet oder CI). Führe den Aufrufer in einem Terminal aus. |
| Alles andere | Siehe [Fehlerbehebung zu Lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) und [Fehlerbehebung](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Füge niemals Tokens in Supportanfragen ein. |

## Überprüfe dein Verständnis

1. Ein Tool ist als `require_approval=always` markiert. Was verhindert einen nicht genehmigten Aufruf?
   *Dein Code: Der Aufrufer fragt den Benutzer und nur ein ausdrückliches Ja genehmigt den Aufruf.
   Der Toolbox-Endpunkt blockiert den Aufruf nicht.*
2. Dein Aufrufer wird in CI ohne Terminal ausgeführt. Was sollte die Genehmigungsprüfung tun?
   *Den Aufruf ablehnen.*
3. Du hast Version 3 einer Toolbox erstellt, aber Agents verwenden weiterhin Version 2. Warum?
   *Version 3 ist nicht als Standard festgelegt. Lege sie als Standard fest oder verknüpfe Agents mit dem
   Entwicklerendpunkt von Version 3.*
4. Wann solltest du die Toolsuche aktivieren? *Wenn eine Toolbox viele Tools enthält (Learn
   empfiehlt mehr als 10–15).*

## Zusammenfassung und nächster Schritt

Du hast einen gehosteten Agent ausgeführt, der seine Tools aus einer Foundry-Toolbox bezieht, und
in deinem eigenen Code eine Genehmigungsprüfung hinzugefügt, weil die Toolbox
`require_approval` nicht erzwingt. Außerdem hast du erfahren, wie du Versionen festlegst, große Toolboxes durchsuchst
und dich im Namen eines Benutzers anmeldest. Denke daran, [die Ressourcen zu bereinigen](#clean-up-when-you-finish),
und kehre dann zur [Übersicht zu erweiterten Themen](../README.md) zurück.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->