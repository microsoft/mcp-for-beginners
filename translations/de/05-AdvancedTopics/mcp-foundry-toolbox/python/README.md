# Python-Beispiel: gehosteter Agent mit Foundry Toolbox

**Optional – Cloud erforderlich.** Dieses Beispiel gehört zu
[Lektion 5.18](../README.md), die außerhalb des kostenlosen Einsteigerpfads liegt.

> [!WARNING]
> **Azure erforderlich (kostenpflichtige Ressourcen).** Du benötigst ein Azure-Abonnement, ein
> Microsoft Foundry-Projekt mit einer Toolbox und ein bereitgestelltes Modell. Diese
> Ressourcen können Kosten verursachen, solange sie vorhanden sind. Befolge
> [Aufräumen,](#clean-up) wenn du fertig bist.

<!-- Separate callouts. -->

> Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hinweis zum gehosteten Endpunkt:** Dieses Ziel gilt für den lokalen Code und die Tools dieses Kurses
und nicht für den gehosteten Foundry-Toolbox-Endpunkt. Dieses Beispiel bestätigt nicht,
welche MCP-Version dieser Endpunkt verwendet. Lies den Hinweis in
[Lektion 5.18](../README.md) , bevor du dich auf ein bestimmtes `2026-07-28` Verhalten verlässt, und
verfolge den Fortschritt in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Inhalt

| Datei | Zweck |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Gehosteter Agent auf `http://localhost:8088`. Bezieht seine Tools aus einer Toolbox mit `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Sendet dem Agenten eine Frage und fragt dich, bevor ein Tool ausgeführt wird, für das eine Genehmigung erforderlich ist. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Die Genehmigungsprüfung: nur Standardbibliothek, daher leicht zu testen. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline-Tests der Genehmigungsprüfung. Azure ist nicht erforderlich. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Vorlage für deine Einstellungen. Kopiere sie nach `.env`; niemals committen `.env`. |

## Voraussetzungen

- Python 3.13 oder höher.
- Ein Azure-Abonnement, ein Foundry-Projekt, ein bereitgestelltes Chatmodell und eine
  Toolbox. Markiere für die Genehmigungsdemo ein Toolbox-Tool als
  `require_approval=always`. Siehe
  [Toolbox-Endpunkt abrufen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Die [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  angemeldet mit `az login`, mit Zugriff auf das Projekt.

## Einrichten

Führe diese Befehle aus diesem `python` Ordner aus:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Bearbeite `.env` und lege Folgendes fest:

- `FOUNDRY_PROJECT_ENDPOINT`: Endpunkt deines Projekts,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: Name deiner Modellbereitstellung.
- `TOOLBOX_NAME`: Name deiner Toolbox. Der Agent verwendet die standardmäßige
  Version.
- Optional `TOOLBOX_ENDPOINT`: Lege sie auf einen versionierten Endpunkt fest
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) um eine
  Version festzulegen. Sie hat Vorrang vor `TOOLBOX_NAME`.

## Offline-Tests ausführen

Diese Tests überprüfen die Genehmigungsregeln ohne Azure:

```bash
python -m pytest -q
```

## Agent und Aufrufer ausführen

1. Starte den gehosteten Agenten in einem Terminal:

   ```bash
   python main.py
   ```

2. Öffne in einem zweiten Terminal ((mit derselben aktiven virtuellen Umgebung)), und stelle eine
   Frage, für die dein Genehmigungs-Tool benötigt wird:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wenn der Agent ein Tool verwenden möchte, für das eine Genehmigung erforderlich ist, zeigt der Aufrufer den Tool-
   Namen und die Argumente an und fragt `Approve this MCP tool call? (y/N):`oder `n`
   ((oder drücke die Eingabetaste)) und bestätige, dass das Tool nicht ausgeführt wird. Führe den Aufrufer
   erneut aus und gib `y` ein, damit es ausgeführt wird.

Wenn du Eingaben an den Aufrufer weiterleitest oder ihn ohne Terminal ausführst, lehnt er jede
Genehmigungsanfrage ohne Nachfrage ab. Der Aufrufer sendet niemals `"store": false`,
, weil der Host gespeicherten Zustand benötigt, um deine Antwort der Anfrage zuzuordnen. Siehe
[Genehmigung ist Aufgabe deines Codes](../README.md#approval-is-your-codes-job).

## Aufräumen

1. Beende den Agenten mit Ctrl+C, lösche `.env`, und
   deaktiviere und lösche `.venv` , wenn du es nicht benötigst.
2. Lösche die Toolbox und alle anderen Ressourcen, die du erstellt hast. Befolge
   [Am Ende aufräumen](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->