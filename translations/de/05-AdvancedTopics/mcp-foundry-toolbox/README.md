# Einen gehosteten Agenten mit Foundry Toolbox erstellen

**Optional – Cloud erforderlich.** Diese Lektion gehört nicht zum kostenlosen Einsteigerpfad.

**Phase 5 · Fortgeschritten · Optional.** **Geschätzter Zeitaufwand:** 60–90 Minuten,
ohne Bereitstellung der Cloud-Ressourcen. **Voraussetzung:**
[Was ist Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(Lektion 3.16) und
[MCP in Foundry-Agenten integrieren](../mcp-foundry-agent-integration/README.md)
(Lektion 5.13).

> [!WARNING]
> **Erfordert Azure (kostenpflichtige Ressourcen).** Du benötigst ein Azure-Abonnement, ein
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> -Projekt mit einer Toolbox sowie ein bereitgestelltes Modell. Diese Ressourcen können Kosten verursachen,
> solange sie vorhanden sind. Überspringe diese Lektion, wenn du dem kostenlosen Einsteigerpfad
> folgst; keine spätere Lektion des Kurses setzt sie voraus. Wenn du fertig bist, folge
> [Nach Abschluss aufräumen](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hinweis zum gehosteten Endpunkt:** Dieses Ziel gilt für den lokalen Code und die
Tools dieses Kurses, nicht für den gehosteten Dienst von Microsoft. In dieser Lektion wird nicht bestätigt, welche MCP-
Revision der gehostete Foundry Toolbox-Endpunkt verwendet, und der Kurs hat diesen Endpunkt nicht
mit `2026-07-28`getestet. Die Beispiele hier rufen die Toolbox
über die Agent-Bibliotheken von Microsoft auf. Daher geben sie keine Protokollversion aus.
Bevor du dich auf ein bestimmtes `2026-07-28` Verhalten verlässt, sieh in der
[Dokumentation zu Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
nach und führe das
[Listenskript aus Lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
aus, das die Version ausgibt, auf die sich deine Toolbox einigt. Den Fortschritt findest du unter
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Das lernst du

Am Ende dieser Lektion kannst du:

- Einen gehosteten Agenten in Python oder .NET ausführen, der seine Tools aus einer Foundry-
  Toolbox bezieht.
- Zeigen, dass `require_approval=always` einen Tool-Aufruf nicht von selbst verhindert, und
  eine Genehmigungsprüfung auf Seiten des Aufrufers hinzufügen, die zuerst den Benutzer fragt.
- Einen Agenten auf eine Toolbox-Version festlegen und erklären, wie die Bereitstellung funktioniert.
- Erklären, wann die Tool-Suche für eine große Toolbox aktiviert werden sollte.
- Beschreiben, wie sich eine Toolbox im Namen eines Benutzers bei einem nachgelagerten Tool anmeldet.

## Toolkit, Toolbox und Bridge sind unterschiedliche Dinge

**Foundry Toolkit** ist eine VS-Code-Erweiterung, die Beispielcode für eine
Toolbox generieren kann. **Foundry Toolbox** ist der verwaltete MCP-Endpunkt, der in dieser Lektion verwendet wird. Die
**MCP-Bridge** aus [Lektion 5.13](../mcp-foundry-agent-integration/README.md) ist
ein Kursmuster, bei dem dein eigener Code MCP-Tools an einen Agenten übergibt. Siehe die
[Vergleichstabelle](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
und die Glossareinträge zu
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) und
[MCP-Bridge](../../00-Introduction/glossary.md#mcp-bridge).

## So ist das Beispiel aufgebaut

Jedes Beispiel besteht aus zwei Programmen:

- Einem **gehosteten Agenten** der das Responses-Protokoll unter
  `http://localhost:8088`bereitstellt. Er verbindet sich über MCP mit deiner Toolbox, verwendet ein Microsoft-Entra-Token und lässt das Modell Tools auswählen.
  und lässt das Modell Tools auswählen.
- Einem kleinen **Aufrufer** der eine Frage an den Agenten sendet. Wenn der Agent ein Tool ausführen möchte, das genehmigt werden muss,
  zeigt der Aufrufer den Toolnamen und die
  Argumente an und fragt dich, bevor etwas ausgeführt wird. `y/N` bevor etwas ausgeführt wird.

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

*Textalternative:* Du stellst dem Aufrufer eine Frage und dieser sendet sie an
den gehosteten Agenten. Der Agent listet die Tools der Toolbox auf. Wenn das Modell ein
genehmigungspflichtiges Tool auswählt, gibt der Agent statt eines Aufrufs eine Genehmigungsanfrage
zurück. Der Aufrufer zeigt dir den Toolnamen und die Argumente und bittet dich um `y`.
eine Antwort. Er sendet deine Antwort in derselben Unterhaltung zurück. Der Agent ruft das Tool
nur auf, wenn du zugestimmt hast; andernfalls antwortet er ohne das Tool.

| Sprache | Gehosteter Agent | Aufrufer | Genehmigungsprüfung |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Die Anleitungen zur Einrichtung und Ausführung findest du in der [Python-README](python/README.md) und der
[.NET-README](dotnet/README.md).

## Die Genehmigung liegt in deiner Verantwortung

In einer Toolbox kannst du ein Tool als `require_approval=always`
([Konfigurieren require_approval festlegen.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Diese Einstellung sind **Metadaten**. Der MCP-Endpunkt der Toolbox **blockiert den Aufruf nicht**
`tools/call` für dieses Tool. Ein Agent kann es also weiterhin aufrufen, ohne dass jemand gefragt wird. Auch ein Satz in der Systemaufforderung wie „Immer zuerst fragen“
setzt das nicht durch. Der Code, der den Agenten ausführt, muss pausieren, den Benutzer fragen und
nur nach einer Zustimmung fortfahren. Siehe
Genehmigung für Tools durchsetzen
[Genehmigung für Tools durchsetzen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Die Agent-Frameworks helfen, aber sie übernehmen nicht die Prüfung:

- In Python `FoundryToolbox` liest `require_approval` die Metadaten des Tools
  wenn du `approval_mode`nicht angibst, und wandelt einen Aufruf dieses Tools in eine
  `mcp_approval_request`.
- In .NET `AddFoundryToolboxes` verpackt `always` Tools so, dass sie eine
  Genehmigungsanfrage erzeugen, statt ausgeführt zu werden.

Beide Frameworks **erstellen lediglich** die Anfrage. Sie muss noch jemand einer Person anzeigen
und eine Antwort zurücksenden. In diesen Beispielen übernimmt das der Aufrufer; die Entscheidung
trifft eine kleine, testbare Funktion:

- Sie genehmigt nur, wenn du `y` oder `yes`.
- eingibst. Alles andere **lehnt sie ab,** auch eine leere Zeile.
- Sie **lehnt** ab, wenn niemand gefragt werden kann, (zum Beispiel, wenn die Eingabe umgeleitet wird oder das
  Programm in CI ausgeführt wird).
- Sie **lehnt** eine Anfrage ab, die sie nicht erhalten hat, oder eine Anfrage mit fehlendem Toolnamen oder
  Argumenten, die kein JSON-Objekt sind.
- Sie sendet die Antwort als `mcp_approval_response` mit dem passenden
  `approval_request_id`in derselben Unterhaltung. (`previous_response_id`).

Python (`approval.py`, gekürzt; die vollständige Version gibt auch aus, warum sie abgelehnt hat):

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

.NET (`ApprovalGate.cs`) befolgt dieselben Regeln in `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Antwortspeicherung nicht deaktivieren.** Der gehostete Agent speichert jede ausstehende
> Genehmigungsanfrage, damit er deine Antwort ihr zuordnen kann. Sendet der Aufrufer
> `"store": false`, speichert der Python-Host diesen Zustand nicht und deine
> `mcp_approval_response` kann nicht zugeordnet werden. In den Beispielen wird `store`.

Learn empfiehlt die Verwendung von `require_approval: never` sofern deine Laufzeit nicht pausieren,
eine Antwort erfassen und fortfahren kann. Diese Beispiele können das; deshalb behalten sie
`always`. Vergleiche dies mit den anderen Genehmigungsinhalten des Kurses:

- Die Anleitung zur Genehmigung in [Einem Client ein LLM hinzufügen](../../03-GettingStarted/03-llm-client/README.md).
- Die typisierte`yes` Genehmigung in [Lektion 5.13](../mcp-foundry-agent-integration/README.md).
- [Die Genehmigung liegt in der Verantwortung deines Agenten](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  in Lektion 3.16.
- Das [Sicherheitsmodul](../../02-Security/README.md).

## Eine Toolbox-Version festlegen

Jede Änderung an einer Toolbox erstellt eine neue, unveränderliche **Version**
([Toolbox-Versionen verwalten](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Die erste Version wird zur `default_version`der Toolbox. Spätere Versionen erreichen Agenten erst, wenn du eine
als Standardversion
[festlegst](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Eine Toolbox hat zwei Endpunkte
([MCP-Endpunkt der Toolbox abrufen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rolle | Endpunkt | Verhalten |
| --- | --- | --- |
| Verbraucher | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Stellt immer die aktuelle `default_version` |
| Entwickler | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Stellt genau diese Version bereit |

Wähle den passenden Endpunkt
([Wähle den Toolbox-Endpunkt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Dem Standard folgen** (Verbraucherendpunkt). Wenn du eine neue Version hochstufst, ändern sich
  die Tools deines Agenten ohne erneute Bereitstellung. Beide Beispiele verhalten sich standardmäßig so.
- **Eine Version festlegen** (Entwicklerendpunkt). Die Tools deines Agenten bleiben unverändert,
  bis du seine Konfiguration änderst. Damit kannst du eine Version testen, bevor du sie
  hochstuft, oder Änderungen schrittweise für jeweils einen Agenten bereitstellen.

Im Python-Beispiel legst du eine Version fest, indem du `TOOLBOX_ENDPOINT` auf den
Entwicklerendpunkt setzt; dieser hat Vorrang vor `TOOLBOX_NAME`. Das .NET-Beispiel
verwendet `AddFoundryToolboxes` mit einem Toolbox-Namen. Dadurch wird eine Verbindung zum Verbraucherendpunkt hergestellt und
der Standardversion gefolgt.

## Tools in einer großen Toolbox finden

Wenn eine Toolbox viele Tools enthält, verbraucht es unnötig Kontext, alle ihre Beschreibungen an das Modell zu senden,
und erhöht die Wahrscheinlichkeit falscher Auswahlen.
[Die Tool-Suche](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
löst dieses Problem. Füge `{"type": "toolbox_search"}` zur Toolbox hinzu oder wähle **Tool
-Suche** im Foundry Toolkit aus. Dann `tools/list` werden die Tools der Toolbox ausgeblendet und
stattdessen zwei Hilfstools zurückgegeben
([So funktioniert die Tool-Suche](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` nimmt eine natürlichsprachliche `query` Anfrage und eine optionale `limit`
  (Anzahl (Standardwert 5, Höchstwert 10)) entgegen und gibt die am besten passenden Tooldefinitionen zurück,
  sortiert nach BM25.
- `call_tool` führt ein gefundenes Tool anhand seines Namens aus.

Learn empfiehlt die Tool-Suche, wenn eine Toolbox mehr als 10–15 Tools enthält. Damit wichtige
Tools leicht zu finden sind, setze für ein Tool `pin` oder `additional_search_text` fest.
([Toolerkennung optimieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Die Genehmigungsprüfung gilt weiterhin: Der Aufrufer sieht den **tatsächlichen** Toolnamen und die
Argumente in der Genehmigungsanfrage. Lies sie daher sorgfältig, bevor du eine
`call_tool` Anfrage genehmigst. Für die Verwendung der Tool-Suche sind keine Codeänderungen nötig.

## Im Namen des Benutzers anmelden

Dein Agent meldet sich immer mit seiner eigenen Entra-Identität bei der Toolbox an (deinen
Entwickleranmeldedaten, wenn du lokal ausführst). Einige nachgelagerte Tools müssen auch
wissen, **welcher Benutzer** die Anfrage stellt, zum Beispiel, um nur die E-Mails oder
Dateien dieses Benutzers zu lesen. Das richtest du in der **Projektverbindung**, des Tools ein, nicht im
Agentencode ([Microsoft-Entra-Benutzerdelegierung konfigurieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Wähle einen Authentifizierungstyp für die Verbindung aus
([Authentifizierungstyp auswählen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Authentifizierungstyp | Wer handelt | Hinweise |
| --- | --- | --- |
| `UserEntraToken` | Foundry oder die Agent-Identität im Namen des Benutzers | Verwendet den Benutzerkontext aus der eingehenden Agent-Anfrage |
| `AgentOnBehalfOfUser` (**Vorschau**) | Die Agent-Identität im Namen des Benutzers | Erfordert das `AgentBlueprint` Endpunktschema |
| `OAuth2` | Der Benutzer meldet sich während der Unterhaltung beim Tool an | Der Benutzer erteilt in einem separaten Schritt die OAuth-Zustimmung |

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
Anfrage an den gehosteten Agenten sendet. Der Agent ruft die Toolbox mit seinem eigenen Token und
der Anruf-ID der Anfrage auf. Die Toolbox ermittelt die Verbindung des Tools, ruft ein
delegiertes Token für diesen Benutzer ab und ruft das nachgelagerte Tool auf. Das Tool gibt
nur Daten zurück, die dieser Benutzer sehen darf.

Beachte folgende Regeln:

- Die Integrationen mit gehosteten Agenten übergeben die Anruf-ID der Anfrage an die Toolbox für
  dich (den `x-agent-foundry-call-id` Header). Hardcodierte Werte und die Wiederverwendung einer ID
  aus einer anderen Anfrage sind unbedingt zu vermeiden.
- [OpenAPI-Tools unterstützen keine OAuth-Identitätsweitergabe,](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  auch nicht in einer Toolbox. Verwende für sie die anonyme, schlüsselbasierte oder verwaltete Identitätsauthentifizierung.
  Verwende für sie die anonyme, schlüsselbasierte oder verwaltete Identitätsauthentifizierung.
- Teste mit zwei unterschiedlichen Benutzern und vergewissere dich, dass jeder nur seine eigenen Daten sieht.
  Protokolliere keine Tokens oder Zustimmungslinks.

Zu den Konzepten siehe
[Optionen für die Benutzerdelegierung](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
und
[Den Agenten mit der Toolbox verbinden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Vorschaufunktionen

Diese Toolbox-Funktionen befinden sich in der **Vorschau**. Sie können sich ändern und sind möglicherweise nicht
in allen Regionen verfügbar:

- **Skills** (**Vorschau**):
  [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Verwaltete Connectors** (**Vorschau**): verwaltete MCP-Server, die von
  [Connector-Namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Lang laufende Aufgaben** (**Vorschau**):
  [Lang laufende Vorgänge](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn verknüpft dieses Feature mit der MCP-Spezifikation `2025-11-25`. In diesem Kurs
  wurde es nicht getestet mit `2026-07-28`; siehe
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** Authentifizierung (**Vorschau**): siehe
  [Im Namen des Benutzers anmelden](#sign-in-on-the-users-behalf).

Die Beispiele hängen von keinem Vorschau-Feature ab.

## Beispiele ausführen

1. Erstellen Sie eine Toolbox mit mindestens einem Tool oder verwenden Sie eine vorhandene. Damit die Genehmigungsprüfung
   funktioniert, markieren Sie ein Tool `require_approval=always`. Folgen Sie
   [Toolbox-Endpunkt abrufen](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   in Lektion 3.16.
2. Folgen Sie der [Python-README](python/README.md) oder der
   [.NET-README](dotnet/README.md) , um `.env`einzurichten, den Agenten zu starten und
   den Aufrufer auszuführen.
3. Stellen Sie eine Frage, für die das Genehmigungstool benötigt wird. Antworten Sie `n` zuerst und bestätigen Sie, dass das
   Tool nicht ausgeführt wird. Fragen Sie dann erneut und antworten Sie `y`.
4. Führen Sie die Offline-Tests aus. Sie prüfen die Genehmigungsregeln ohne Azure.

## Andere Sprachen

Microsoft betreut Toolbox-Integrationen ausschließlich für **Python und .NET** , daher enthält diese
Lektion keine TypeScript-, Java- oder Rust-Beispiele. Für eine andere Sprache
wären ein einfacher MCP-Streamable-HTTP-Client, eine eigene Entra-Anmeldung für
`https://ai.azure.com/.default`und eine eigene Implementierung des Hosted-Agent-
Laufzeitvertrags
([Eine Toolbox mit einem gehosteten Agenten verwenden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Beispiele für andere Sprachen sind geplant. Sie warten noch auf Tests mit der
MCP-Spezifikation `2026-07-28`; verfolgen Sie den Fortschritt unter
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nach Abschluss aufräumen

Löschen Sie alles, was Sie erstellt haben, damit keine Kosten mehr anfallen. Verwenden Sie die
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` ab Version 1.25 mit der `microsoft.foundry` Erweiterung):

1. Den lokalen Agenten beenden (Strg+C) und löschen Sie Ihre `.env`
   Datei. Wenn Sie den Python-Host ausgeführt haben, können Sie auch dessen lokalen Statusordner löschen
   (`~/.agentserver/state_stores`, oder den Ordner unter `AGENTSERVER_STATE_ROOT`).
2. Löschen Sie die Toolbox. Ihr Endpunkt funktioniert anschließend nicht mehr:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Wenn die Toolbox in Ihrer `azure.yaml`, `azd deploy --all`
   deklariert ist, wird sie dadurch erneut erstellt; entfernen Sie sie auch aus `azure.yaml` .
3. Löschen Sie alle Verbindungen, die Sie nur für diese Lektion erstellt haben:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Wenn `azd` Sie das Foundry-Projekt für diese Lektion erstellt haben, führen Sie `azd down` in
   diesem Ordner aus. Dadurch werden die Ressourcengruppe des Projekts und
   alles darin dauerhaft gelöscht. Führen Sie den Befehl daher nicht für ein gemeinsam genutztes Projekt aus. Wenn Sie
   ein **vorhandenes** Projekt ausgewählt haben, `azd down` lässt
   das Projekt, seine Ressourcengruppe
   und alle bereitgestellten gehosteten Agenten bestehen. Löschen Sie nicht mehr benötigte Ressourcen (separat, zum Beispiel im Foundry-Portal).
5. Wenn Sie eine Ressourcengruppe nur für diese Lektion erstellt haben, können Sie sie stattdessen im
   Azure-Portal löschen.

Siehe [Ressourcen bereinigen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Problembehandlung

| Symptom | Zu überprüfen |
| --- | --- |
| Der Agent wird mit einem Fehler wegen einer fehlenden Einstellung beendet | Kopieren Sie `.env.example` nach `.env` und tragen Sie alle Werte ein. |
| HTTP 401 oder 403 von der Toolbox | Melden Sie sich erneut mit `az login`an und überprüfen Sie Ihre Rolle für das Projekt. Siehe [Agent bei der Toolbox authentifizieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Der Agent startet, hat aber keine Tools | Überprüfen Sie `TOOLBOX_NAME` und ob die Standardversion Tools enthält. Siehe [Verbindung problembehandlung](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Es wird keine Genehmigungsaufforderung angezeigt | Das Tool ist in der vom Agenten verwendeten Version nicht als `require_approval=always` markiert. Überprüfen oder fixieren Sie die Version. |
| Die Genehmigungsantwort wird abgelehnt | Der Aufrufer hat die Antwort in einer neuen Unterhaltung gesendet oder die Speicherung war deaktiviert. Senden Sie sie mit `previous_response_id` und setzen Sie `store` nicht auf `false`. |
| Der Aufrufer lehnt ab, ohne nachzufragen | Die Eingabe ist nicht interaktiv (umgeleitet oder CI). Führen Sie den Aufrufer in einem Terminal aus. |
| Sonstiges | Siehe [Problembehandlung in Lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) und [Problembehandlung](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Fügen Sie Supportanfragen niemals Tokens hinzu. |

## Wissensüberprüfung

1. Ein Tool ist als `require_approval=always`markiert. Was verhindert einen nicht genehmigten Aufruf?
   *Ihr Code: Der Aufrufer fragt den Benutzer und genehmigt den Aufruf nur bei einer ausdrücklichen Zustimmung.
   Der Toolbox-Endpunkt blockiert den Aufruf nicht.*
2. Ihr Aufrufer wird in CI ohne Terminal ausgeführt. Was sollte die Genehmigungsprüfung tun?
   *Den Aufruf ablehnen.*
3. Sie haben Version 3 einer Toolbox erstellt, aber Agenten verwenden weiterhin Version 2. Warum?
   *Version 3 ist nicht als Standard festgelegt. Legen Sie sie als Standard fest oder fixieren Sie Agenten auf den
   Entwicklerendpunkt von Version 3.*
4. Wann sollten Sie die Toolsuche aktivieren? *Wenn eine Toolbox viele Tools enthält (Learn
   empfiehlt mehr als 10–15).*

## Zusammenfassung und nächster Schritt

Sie haben einen gehosteten Agenten ausgeführt, der seine Tools aus einer Foundry-Toolbox bezieht, und
in Ihrem eigenen Code eine Genehmigungsprüfung hinzugefügt, da die Toolbox diese nicht erzwingt
`require_approval`. Außerdem haben Sie erfahren, wie man Versionen fixiert, große Toolboxes durchsucht,
und sich im Namen eines Benutzers anmeldet. Denken Sie daran, [aufzuräumen](#clean-up-when-you-finish),
und kehren Sie dann zur [Übersicht über die erweiterten Themen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->