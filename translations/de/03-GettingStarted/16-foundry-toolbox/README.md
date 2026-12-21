# Was ist Foundry Toolbox?

**Optional – Cloud erforderlich.** Diese Lektion gehört nicht zum kostenlosen Einsteigerpfad.

**Niveau:** Fortgeschritten; optional. **Geschätzter Zeitaufwand:** 15 Minuten für die
praktischen Schritte, wenn Sie bereits über eine Toolbox verfügen, 30–45 Minuten einschließlich der
Lektüre. **Voraussetzung:** [Einen Client erstellen](../02-client/README.md),
[Einen Server untersuchen und debuggen](../13-mcp-inspector/README.md), und
[Toolkit vs. Toolbox vs. Bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Optionaler Pfad:** Nach [Einen Server untersuchen und debuggen](../13-mcp-inspector/README.md);
kehren Sie dann zurück zum [Lernpfad](../README.md#your-learning-path).

> [!WARNING]
> **Erfordert Azure (kostenpflichtige Ressourcen).** Sie benötigen ein Azure-Abonnement, ein
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> Projekt mit einer Toolbox und einem bereitgestellten Modell. Diese Ressourcen können Kosten verursachen,
> solange sie vorhanden sind. Überspringen Sie diese Lektion, wenn Sie dem kostenlosen
> Einsteigerpfad folgen; nichts im weiteren Kurs setzt sie voraus.

<!-- Separate callouts. -->

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hinweis zum gehosteten Endpunkt:** Diese Vorgabe gilt für den lokalen Code und die
Tools dieses Kurses, nicht für den gehosteten Dienst von Microsoft. In dieser Lektion wird nicht bestätigt, welche MCP-
Revision der gehostete Foundry-Toolbox-Endpunkt verwendet; außerdem hat der Kurs
diesen Endpunkt nicht mit `2026-07-28`getestet. Bevor Sie sich auf ein bestimmtes `2026-07-28`
Verhalten verlassen, prüfen Sie die
[Dokumentation zu Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
und die Protokollversion, die Ihr Client tatsächlich aushandelt; das
[Skript aus Schritt 3](#step-3-list-tools-with-python) gibt sie aus. Verfolgen Sie Ihren Fortschritt unter
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nach Abschluss aufräumen

Diese Lektion liest nur Daten aus einer Toolbox und erstellt daher keine Ressourcen. Wenn Sie
nur für diese Lektion eine Toolbox oder ein Projekt erstellt haben, löschen Sie es anschließend, damit Sie
nicht weiter dafür bezahlen:

1. Löschen Sie das Zugriffstoken aus Ihrer Shell (siehe [Schritt 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` in PowerShell oder `unset TOKEN` in Bash.
2. Löschen Sie die Toolbox mit der
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` ab Version 1.25 und der `microsoft.foundry` Erweiterung), oder löschen Sie sie
   auf der Registerkarte „Toolboxes“ im Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Nach dem Löschen einer Toolbox funktioniert ihr Endpunkt nicht mehr.
3. Wenn Sie nur für diese Lektion eine Ressourcengruppe erstellt haben, löschen Sie die
   Ressourcengruppe im Azure-Portal oder führen Sie `azd down` im Projektordner aus, aus dem
   sie erstellt wurde. `azd down` Dadurch wird alles in dieser Ressourcengruppe dauerhaft gelöscht.
   Führen Sie den Befehl daher nicht für ein freigegebenes oder bestehendes Projekt aus. Siehe
   [Ressourcen bereinigen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Das lernen Sie

Am Ende dieser Lektion können Sie:

- erläutern, was eine Foundry-Toolbox ist und welche Tooltypen sie gruppieren kann.
- beschreiben, wie Agents eine Verbindung zu einer Toolbox herstellen.
- sich mit Microsoft Entra ID anmelden und die Tools einer Toolbox mit MCP Inspector
  und einem Python-MCP-Client auflisten.
- erklären, warum `require_approval=always` einen Toolaufruf nicht von selbst verhindert.

## Toolkit, Toolbox und Bridge sind unterschiedliche Dinge

**Foundry Toolkit** ist eine VS-Code-Erweiterung. **Foundry Toolbox** ist ein verwalteter
MCP-Endpunkt in einem Foundry-Projekt; darum geht es in dieser Lektion. Die
**MCP-Bridge** in [Lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ist ein Kursmuster, bei dem Ihr eigener Code MCP-Tools an einen Agent übergibt. Siehe
die [Vergleichstabelle](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) und
das [Glossar](../../00-Introduction/glossary.md#foundry-toolbox).

## Was ist eine Toolbox?

Eine [Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ist eine ausgewählte Sammlung von Tools, die Foundry über **einen MCP-kompatiblen
Endpunkt bereitstellt**. Sie erstellen sie einmal in einem Foundry-Projekt. Jeder Agent oder MCP-Client
mit Zugriff kann ihre Tools entdecken und verwenden. Die Anmeldedaten für die einzelnen Tools befinden sich
in den Projektverbindungen, nicht im Code Ihres Agents.

Jede Änderung an einer Toolbox erstellt eine unveränderliche **Version**. Die erste Version
wird zur `default_version`; spätere Versionen müssen hochgestuft werden, bevor Agents sie
sehen können.

### Tooltypen, die eine Toolbox gruppieren kann

Laut der Liste der [unterstützten Tools](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
kann eine Toolbox Folgendes kombinieren:

- [MCP-Server](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  darunter [verwaltete MCP-Server mit Connector-Namespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Vorschau**)
- [OpenAPI-Tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-zu-Agent- (A2A-) Tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Websuche](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), Code-Interpreter, Dateisuche, Browser-
  Automatisierung, Fabric IQ, Work IQ und das Erinnerungstool
- [Toolsuche](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  die `tool_search` sowie `call_tool` Hilfsfunktionen für große Toolboxes hinzufügt
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Vorschau**)

Einige Agent-Tools können nicht in eine Toolbox aufgenommen werden, darunter
[Funktionsaufrufe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nicht jeder Tooltyp ist in jeder Region oder mit jedem Modell verfügbar.

## So werden Toolboxes mit Agents verbunden

Die Toolbox ist ein MCP-Server, der über Streamable HTTP erreichbar ist. Aufrufende Clients senden ein
Microsoft-Entra-Bearer-Token für den Bereich `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Textalternative:* Ein Agent oder MCP-Client sendet MCP-Anfragen mit einem Entra-
Token an einen Toolbox-Endpunkt. Die Toolbox leitet jeden Aufruf an den passenden
MCP-Server, das passende OpenAPI-Tool, den passenden A2A-Agent oder das integrierte Tool weiter und verwendet dabei die Anmeldedaten,
die in den Projektverbindungen gespeichert sind.

Gängige Verbindungsmöglichkeiten:

- **Gehostete Agents** mit den von Microsoft gepflegten
  [Python- und .NET-Integrationen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (siehe [gehostete Agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** mit [Foundry Toolbox mit LangChain verwenden](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Beliebiger MCP-Client**, wie MCP Inspector oder der Python-Client in dieser
  Lektion, um zu prüfen, welche Tools eine Toolbox bereitstellt.

Eine Toolbox hat zwei [Endpunktmuster](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rolle | Endpunkt | Verwendung |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Agents verbinden; stellt immer die `default_version` |
| Entwickler | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Eine bestimmte Version vor der Hochstufung testen |

`{project_endpoint}` sieht etwa so aus
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Die Freigabe ist Aufgabe Ihres Agents

Eine Toolbox kann ein Tool als `require_approval=always`kennzeichnen. Der Endpunkt **blockiert
den Aufruf** `tools/call` dieses Tools nicht: Ein Agent kann es weiterhin aufrufen, ohne dass jemand
gefragt wird. Der eigene Code Ihres Agents muss dem Benutzer den Namen des Tools und seine
Argumente anzeigen, auf eine Bestätigung warten und erst dann den Aufruf ausführen. Eine Systemaufforderung allein
setzt dies nicht durch. Siehe
[Toolfreigabe durchsetzen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
die Hinweise zur Freigabe unter [Ihrem Client ein LLM hinzufügen](../03-llm-client/README.md),
und die typisierte`yes` Freigabe in
[Lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Tools aufzulisten führt sie nicht aus. Die Beispiele in dieser Lektion listen nur Tools auf.

## Bevor Sie beginnen

Sie benötigen:

- Ein vorhandenes Foundry-Projekt mit einer bereits eingerichteten Toolbox. Folgen Sie zum Erstellen einer Toolbox
  [Eine Toolbox erstellen und verwalten](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  oder dem [Schnellstart für Toolboxes](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Die **Rolle „Foundry User“** für das Projekt
  ([Voraussetzungen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Die [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  mit Anmeldung `az login` beim Mandanten, zu dem das Projekt gehört.
- Node.js 26.14.0 LTS für MCP Inspector und Python 3.13 für den Python-Client.

### Den Toolbox-Endpunkt abrufen

Verwenden Sie den **Consumer-** Endpunkt. Dazu haben Sie folgende Möglichkeiten:

- Wählen Sie in VS Code **Foundry Toolkit** in der Aktivitätsleiste aus. Erweitern Sie unter
  **Meine Ressourcen**, Ihr Projekt und dann **Tools**. Kopieren Sie auf der Registerkarte **Toolboxes**
  den Wert in der Spalte **Endpunkt-URL** .
- Oder führen Sie `azd ai toolbox show <toolbox-name>` aus und erstellen Sie die URL anhand des oben gezeigten
  Consumer-Musters.

Speichern Sie sie in einer Umgebungsvariable. In PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

In Bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Schritt 1: Anmelden und ein Token abrufen

Inspector benötigt ein Bearer-Token. Rufen Sie ein kurzlebiges Entra-Token für Foundry ab und
speichern Sie es in einer Umgebungsvariable. Fügen Sie niemals ein Token in die URL ein.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

Bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Behandeln Sie das Token wie ein Kennwort. Geben Sie es nicht aus, teilen Sie es nicht und committen Sie es nicht.
> Tokens, die in eine Befehlszeile eingegeben werden, können im Shell-Verlauf oder in der Prozessliste
> landen. Löschen Sie daher nach Abschluss die Variable (siehe
> [Aufräumen](#clean-up-when-you-finish)).

## Schritt 2: Tools mit MCP Inspector auflisten

Führen Sie die festgelegte Inspector-CLI für die Toolbox aus. Sie sendet `tools/list` und
gibt das Ergebnis aus.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

Bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Jedes Tool im Ergebnis hat einen `name`, eine `description`, eine `inputSchema`und
bei Toolbox-Tools einen `_meta.tool_configuration.require_approval` Wert. Der
Inspector blendet vertrauliche Header bei der Ausgabe aus. Weitere Inspector-
Optionen finden Sie unter [Einen Server untersuchen und debuggen](../13-mcp-inspector/README.md).

## Schritt 3: Tools mit Python auflisten

Das [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) Skript meldet Sie mit
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
an, wodurch Ihre `az login` Sitzung wiederverwendet wird. Es stellt eine Verbindung zur Toolbox her, listet jedes
Tool auf und gibt Name, Freigabeeinstellung und Beschreibung aus. Es
ruft kein Tool auf und gibt das Token niemals aus.

Wechseln Sie zum `16-foundry-toolbox/python` Ordner:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Das Skript liest `TOOLBOX_ENDPOINT` aus der Umgebung. Sie können stattdessen
`.env.example` in `.env` kopieren und dort den Endpunkt einfügen; `.env` wird von
Git ignoriert. Wenn die Variable fehlt, bricht das Skript vor der Anmeldung ab.

Der Kern des Skripts sendet das Token als Header und fordert die Tools an:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` ermöglicht es dem Client, auf den älteren Verbindungs-Handshake zurückzugreifen, falls
ein Server ihn benötigt. Das Skript gibt die tatsächlich vom Client ausgehandelte Protokollversion aus,
sodass Sie sehen können, welche Version Ihre Toolbox verwendet hat.

Beispielausgabe (nur zur Veranschaulichung; Ihre Toolnamen, Versionen und Beschreibungen
werden abweichen):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Wenn `send_email` von einem Agent verwendet würde, müsste der Code des Agents den
Benutzer vor dem Aufruf fragen.

## Andere Sprachen

Microsoft pflegt Toolbox-Integrationen nur für **Python und .NET** ; daher enthält diese
Lektion keine Beispiele für TypeScript, Java oder Rust. Um eine Toolbox aus einer
anderen Sprache aufzurufen, benötigen Sie einen einfachen MCP-Streamable-HTTP-Client, ein eigenes
Entra-Token für `https://ai.azure.com/.default`und müssen den Laufzeitvertrag für gehostete Agents
selbst implementieren
([Eine Toolbox mit einem gehosteten Agent verwenden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Beispiele für andere Sprachen sind geplant, sobald dies ohne
benutzerdefinierten Anmeldecode gezeigt werden kann.

## Problembehandlung

| Symptom | Zu prüfen |
| --- | --- |
| HTTP 401 | Das Token ist abgelaufen oder verwendet den falschen Bereich. Rufen Sie ein neues Token ab für `https://ai.azure.com/.default`. |
| HTTP 403 | Es gibt zwei Zugriffsprüfungen: Ihre Identität beim Aufruf der Toolbox und die Toolbox beim Aufruf jedes nachgelagerten Tools. Prüfen Sie zuerst Projekt, Version und Ihre Rolle; siehe [Authentifizierung für Toolboxes](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Keine oder weniger Tools als erwartet | Prüfen Sie den Toolbox-Namen und ob die Standardversion die Tools enthält. Prüfen Sie bei MCP-, A2A- oder OpenAPI-Tools deren Verbindungen und Berechtigungen. Integrierte Tools werden möglicherweise noch bereitgestellt; warten Sie einige Sekunden und versuchen Sie es erneut. |
| Die Tools einer neuen Version werden nicht angezeigt | Der Consumer-Endpunkt stellt nur die Standardversion bereit. [Stellen Sie die Version bereit](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)oder testen Sie sie mit dem Entwickler-Endpunkt. |
| Sonst noch etwas | Folgen Sie [Fehler beheben](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) und [Erkennungsfehler diagnostizieren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Fügen Sie niemals Token in Supportanfragen ein. |

## Überprüfen Sie Ihr Verständnis

1. Welcher MCP-Endpunkt wird verwaltet: Foundry Toolkit oder Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit ist die VS Code-Erweiterung.*
2. Ein Tool ist als `require_approval=always`. Wird die Toolbox ein
   `tools/call` ablehnen, das niemand genehmigt hat? *Nein. Der Code Ihres Agents muss den Benutzer
   zuerst fragen.*
3. Warum den Consumer-Endpunkt in Agents verwenden? *Es wird immer die Standardversion bereitgestellt
   sodass Sie eine neue Version bereitstellen können, ohne den Agent-Code zu ändern.*

## Zusammenfassung und nächster Schritt

Eine Foundry-Toolbox stellt viele Arten von Tools über einen MCP-Endpunkt bereit, bei dem Sie angemeldet sind
mit Microsoft Entra ID. Sie haben die Tools mit Inspector und Python aufgelistet
ohne eines davon auszuführen. Denken Sie daran, [aufzuräumen](#clean-up-when-you-finish),
und kehren Sie dann zurück zum [Lernpfad](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->