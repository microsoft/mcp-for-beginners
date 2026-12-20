# Τι είναι το Foundry Toolbox;

**Προαιρετικό – απαιτείται cloud.** Αυτό το μάθημα είναι εκτός της δωρεάν διαδρομής για αρχάριους.

**Επίπεδο:** Ενδιάμεσο· προαιρετικό. **Εκτιμώμενος χρόνος:** 15 λεπτά για τα
πρακτικά βήματα, αν έχετε ήδη ένα toolbox, 30–45 λεπτά μαζί με την
ανάγνωση. **Προαπαιτούμενο:** [Δημιουργία client](../02-client/README.md),
[Επιθεώρηση και αποσφαλμάτωση διακομιστή](../13-mcp-inspector/README.md)και
[Toolkit έναντι Toolbox έναντι bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Προαιρετική διαδρομή:** Αφού ολοκληρώσετε την [Επιθεώρηση και αποσφαλμάτωση διακομιστή](../13-mcp-inspector/README.md);
επιστρέψτε στη [διαδρομή μάθησης](../README.md#your-learning-path).

> [!WARNING]
> **Απαιτούνται Azure (πόροι επί πληρωμή).** Χρειάζεστε μια συνδρομή Azure, ένα
> [project Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> με toolbox και ένα μοντέλο σε ανάπτυξη. Αυτοί οι πόροι ενδέχεται να έχουν κόστος
> όσο παραμένουν ενεργοί. Παραλείψτε αυτό το μάθημα αν ακολουθείτε τη δωρεάν
> διαδρομή για αρχάριους· τίποτα από όσα ακολουθούν στο μάθημα δεν εξαρτάται από αυτό.

<!-- Separate callouts. -->

> Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Προειδοποίηση για το hosted endpoint:** Αυτός ο στόχος αφορά τον τοπικό κώδικα και τα
εργαλεία αυτού του μαθήματος, όχι την hosted υπηρεσία της Microsoft. Αυτό το μάθημα δεν επιβεβαιώνει ποια έκδοση MCP χρησιμοποιεί το hosted endpoint του Foundry Toolbox, ούτε έχει
ελέγξει το μάθημα αυτό το endpoint ως προς
την `2026-07-28`. Πριν βασιστείτε σε οποιαδήποτε `2026-07-28`
συμπεριφορά, ελέγξτε την
[τεκμηρίωση του Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
και την έκδοση πρωτοκόλλου που διαπραγματεύεται πράγματι ο client σας· το
[σενάριο του Βήματος 3](#step-3-list-tools-with-python) την εμφανίζει. Παρακολουθήστε την πρόοδό σας στη
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Εκκαθάριση όταν τελειώσετε

Αυτό το μάθημα διαβάζει μόνο από ένα toolbox, επομένως δεν δημιουργεί πόρους. Αν
δημιουργήσατε ένα toolbox ή project αποκλειστικά για αυτό το μάθημα, διαγράψτε το μετά, ώστε να
σταματήσετε να χρεώνεστε:

1. Διαγράψτε το διακριτικό πρόσβασης από το κέλυφός σας (δείτε [το Βήμα 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` στο PowerShell ή `unset TOKEN` στο bash.
2. Διαγράψτε το toolbox με το
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` έκδοση 1.25 ή νεότερη, με την `microsoft.foundry` επέκταση), ή διαγράψτε το
   από την καρτέλα Toolboxes στο Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Μετά τη διαγραφή ενός toolbox, το endpoint του παύει να λειτουργεί.
3. Αν δημιουργήσατε μια ομάδα πόρων αποκλειστικά για αυτό το μάθημα, διαγράψτε την ομάδα
   πόρων στην πύλη Azure ή εκτελέστε `azd down` από τον φάκελο του project που
   τη δημιούργησε. `azd down` διαγράφει οριστικά όλα τα στοιχεία αυτής της ομάδας
   πόρων, επομένως μην το εκτελέσετε σε κοινόχρηστο ή υπάρχον project. Δείτε την ενότητα
   [Εκκαθάριση πόρων](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Τι θα μάθετε

Μέχρι το τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εξηγείτε τι είναι ένα Foundry toolbox και ποιους τύπους εργαλείων μπορεί να ομαδοποιήσει.
- Περιγράφετε πώς συνδέονται οι agents σε ένα toolbox.
- Συνδέεστε με Microsoft Entra ID και να παραθέτετε τα εργαλεία ενός toolbox με το MCP Inspector
  και με έναν Python MCP client.
- Εξηγείτε γιατί το `require_approval=always` από μόνο του δεν σταματά μια κλήση εργαλείου.

## Τα Toolkit, Toolbox και bridge είναι διαφορετικά πράγματα

**Το Foundry Toolkit** είναι επέκταση του VS Code. **Το Foundry Toolbox** είναι ένα διαχειριζόμενο
MCP endpoint σε ένα Foundry project· αυτό καλύπτει το μάθημα. Το
**MCP bridge** στο [μάθημα 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
είναι ένα μοτίβο του μαθήματος, όπου ο δικός σας κώδικας παρέχει εργαλεία MCP σε έναν agent. Δείτε τον
πίνακα [σύγκρισης](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) και το
γλωσσάρι [γλωσσάρι](../../00-Introduction/glossary.md#foundry-toolbox).

## Τι είναι ένα toolbox;

Ένα [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
είναι ένα επιλεγμένο σύνολο εργαλείων που το Foundry διαθέτει μέσω **ενός
endpoint συμβατού με MCP**. Το δημιουργείτε μία φορά σε ένα Foundry project και κάθε agent ή MCP client
με πρόσβαση μπορεί να εντοπίζει και να χρησιμοποιεί τα εργαλεία του. Τα διαπιστευτήρια για κάθε εργαλείο βρίσκονται
στις συνδέσεις του project, όχι στον κώδικα του agent σας.

Κάθε αλλαγή σε ένα toolbox δημιουργεί μια αμετάβλητη **έκδοση**. Η πρώτη έκδοση
γίνεται η `default_version`· οι επόμενες εκδόσεις πρέπει να προαχθούν πριν τις
δουν οι agents.

### Τύποι εργαλείων που μπορεί να ομαδοποιήσει ένα toolbox

Σύμφωνα με τη [λίστα υποστηριζόμενων εργαλείων](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ένα toolbox μπορεί να συνδυάζει:

- [διακομιστές MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  συμπεριλαμβανομένων των [διαχειριζόμενων διακομιστών MCP που υποστηρίζονται από namespaces συνδέσεων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Προεπισκόπηση**)
- [εργαλείων OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [εργαλείων agent-to-agent (A2A) εργαλείων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Αναζήτηση στον ιστό](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), διερμηνευτή κώδικα, αναζήτηση αρχείων, πρόγραμμα περιήγησης
  αυτοματισμό, Fabric IQ, Work IQ και το εργαλείο υπενθυμίσεων
- [Αναζήτηση εργαλείων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  που προσθέτει `tool_search` και `call_tool` βοηθητικά εργαλεία για μεγάλα toolboxes
- [Δεξιότητες](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Προεπισκόπηση**)

Ορισμένα εργαλεία agent δεν μπορούν να προστεθούν σε toolbox, όπως η
[κλήση συναρτήσεων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Δεν είναι διαθέσιμοι όλοι οι τύποι εργαλείων σε όλες τις περιοχές ή με κάθε μοντέλο.

## Πώς συνδέεται ένα toolbox με τους agents

Το toolbox είναι ένας διακομιστής MCP στον οποίο η πρόσβαση γίνεται μέσω Streamable HTTP. Οι καλούντες στέλνουν ένα
διακριτικό bearer του Microsoft Entra για το scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Εναλλακτικό κείμενο:* ένας agent ή MCP client στέλνει αιτήματα MCP με διακριτικό Entra σε ένα endpoint toolbox. Το toolbox προωθεί κάθε κλήση στον αντίστοιχο
διακομιστή MCP, εργαλείο OpenAPI, agent A2A ή ενσωματωμένο εργαλείο, χρησιμοποιώντας τα διαπιστευτήρια
που είναι αποθηκευμένα στις συνδέσεις του project.
Συνήθεις τρόποι σύνδεσης:

Συνήθεις τρόποι σύνδεσης:

- **Hosted agents** με τις ενσωματώσεις για Python και .NET που συντηρεί η Microsoft
  [ενσωματώσεις Python και .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (δείτε [hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** με το [Χρήση του Foundry Toolbox με το LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Οποιοσδήποτε MCP client**, όπως το MCP Inspector ή ο Python client αυτού του
  μαθήματος, για να ελέγξετε ποια εργαλεία διαθέτει ένα toolbox.

Ένα toolbox έχει δύο [μοτίβα endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Ρόλος | Endpoint | Χρήση |
| --- | --- | --- |
| Καταναλωτής | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Σύνδεση agents· εξυπηρετεί πάντα την `default_version` |
| Προγραμματιστής | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Δοκιμή συγκεκριμένης έκδοσης πριν από την προαγωγή της |

`{project_endpoint}` μοιάζει με
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Η έγκριση είναι ευθύνη του agent σας

Ένα toolbox μπορεί να επισημάνει ένα εργαλείο ως `require_approval=always`. Το endpoint **δεν
αποκλείει** `tools/call` την κλήση αυτού του εργαλείου: ένας agent εξακολουθεί να μπορεί να το καλέσει χωρίς να ερωτηθεί κανείς. Ο κώδικας του agent σας πρέπει να εμφανίζει στον χρήστη το όνομα και τα
ορίσματα του εργαλείου, να περιμένει την έγκρισή του και μόνο τότε να πραγματοποιεί την κλήση. Μια προτροπή συστήματος από μόνη της
δεν το επιβάλλει αυτό. Δείτε την ενότητα
Επιβολή έγκρισης εργαλείων
[Επιβολή έγκρισης εργαλείων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
τις οδηγίες έγκρισης στην ενότητα [Προσθήκη LLM στον client σας](../03-llm-client/README.md),
και την τυποποιημένη έγκριση στην`yes` ενότητα
[μάθημα 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Η παράθεση εργαλείων δεν τα εκτελεί. Τα παραδείγματα αυτού του μαθήματος παραθέτουν μόνο εργαλεία.

## Πριν ξεκινήσετε

Χρειάζεστε:

- Ένα υπάρχον Foundry project που διαθέτει ήδη toolbox. Για να δημιουργήσετε ένα, ακολουθήστε τις οδηγίες
  [Δημιουργία και διαχείριση toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ή τον [σύντομο οδηγό για toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Τον **ρόλο Foundry User** στο project
  ([προαπαιτούμενα](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Το [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  συνδεδεμένο `az login` στον μισθωτή που είναι κάτοχος του project.
- Node.js 26.14.0 LTS για το MCP Inspector και Python 3.13 για τον Python client.

### Λήψη του endpoint του toolbox

Χρησιμοποιήστε το **endpoint καταναλωτή** . Επιλέξτε έναν από τους εξής τρόπους:

- Στο VS Code, επιλέξτε **Foundry Toolkit** στη γραμμή δραστηριοτήτων. Στην ενότητα
  **Οι πόροι μου**, αναπτύξτε το project σας και μετά **Εργαλεία**. Στην καρτέλα **Toolboxes**
  αντιγράψτε την τιμή από τη στήλη **Endpoint URL** .
- Ή εκτελέστε `azd ai toolbox show <toolbox-name>` και δημιουργήστε τη διεύθυνση URL βάσει του παραπάνω
  μοτίβου καταναλωτή.

Αποθηκεύστε τη σε μια μεταβλητή περιβάλλοντος. Στο PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Στο bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Βήμα 1: Σύνδεση και λήψη διακριτικού

Το Inspector χρειάζεται ένα διακριτικό bearer. Λάβετε ένα διακριτικό Entra μικρής διάρκειας για το Foundry και
αποθηκεύστε το σε μεταβλητή περιβάλλοντος. Μην τοποθετείτε ποτέ ένα διακριτικό στη διεύθυνση URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Αντιμετωπίστε το διακριτικό σαν κωδικό πρόσβασης. Μην το εμφανίζετε, μην το κοινοποιείτε και μην το καταχωρίζετε σε αποθετήριο.
> Τα διακριτικά που πληκτρολογούνται σε γραμμή εντολών μπορεί να καταλήξουν στο ιστορικό του κελύφους ή στις λίστες
> διεργασιών, επομένως διαγράψτε τη μεταβλητή όταν τελειώσετε (δείτε την ενότητα
> [Εκκαθάριση](#clean-up-when-you-finish)).

## Βήμα 2: Παράθεση εργαλείων με το MCP Inspector

Εκτελέστε το καρφιτσωμένο CLI του Inspector στο toolbox. Στέλνει `tools/list` και
εμφανίζει το αποτέλεσμα.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Κάθε εργαλείο στο αποτέλεσμα έχει ένα `name`, ένα `description`, ένα `inputSchema`και,
για τα εργαλεία toolbox, μια τιμή `_meta.tool_configuration.require_approval` . Το
Inspector αποκρύπτει τις ευαίσθητες κεφαλίδες κατά την εμφάνισή τους. Για περισσότερες
επιλογές του Inspector, δείτε την ενότητα [Επιθεώρηση και αποσφαλμάτωση διακομιστή](../13-mcp-inspector/README.md).

## Βήμα 3: Παράθεση εργαλείων με Python

Το [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) σενάριο συνδέεται με
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
το οποίο επαναχρησιμοποιεί την `az login` περίοδό σας. Συνδέεται στο toolbox, παραθέτει κάθε
εργαλείο και εμφανίζει το όνομα, τη ρύθμιση έγκρισης και την περιγραφή του. Δεν
καλεί ποτέ κάποιο εργαλείο ούτε εμφανίζει το διακριτικό.

Από τον φάκελο `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Το σενάριο διαβάζει το `TOOLBOX_ENDPOINT` από το περιβάλλον. Εναλλακτικά, μπορείτε να αντιγράψετε
`.env.example` στο `.env` και να επικολλήσετε εκεί το endpoint· το `.env` αγνοείται από το
Git. Αν λείπει η μεταβλητή, το σενάριο σταματά πριν από τη σύνδεση.

Ο βασικός κώδικας του σεναρίου στέλνει το διακριτικό ως κεφαλίδα και ζητά τα εργαλεία:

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

`mode="auto"` επιτρέπει στον client να χρησιμοποιήσει τον παλαιότερο τρόπο σύνδεσης, αν
τον χρειάζεται ο διακομιστής. Το σενάριο εμφανίζει την έκδοση πρωτοκόλλου που διαπραγματεύτηκε πράγματι ο client, ώστε να δείτε τι χρησιμοποίησε το toolbox σας.
Το σενάριο εμφανίζει την έκδοση πρωτοκόλλου που διαπραγματεύτηκε πράγματι ο client, ώστε να δείτε τι χρησιμοποίησε το toolbox σας.

Ενδεικτικό αποτέλεσμα (μόνο για σκοπούς παραδείγματος· τα ονόματα, η έκδοση και οι περιγραφές των εργαλείων σας
θα διαφέρουν):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Αν χρησιμοποιούνταν το `send_email` από έναν agent, ο κώδικας του agent θα έπρεπε να ρωτά τον
χρήστη πριν το καλέσει.

## Άλλες γλώσσες

Η Microsoft συντηρεί ενσωματώσεις toolbox μόνο για **Python και .NET** και, συνεπώς, αυτό το
μάθημα δεν περιλαμβάνει παραδείγματα για TypeScript, Java ή Rust. Για να καλέσετε ένα toolbox από
άλλη γλώσσα, θα χρησιμοποιούσατε έναν απλό MCP Streamable HTTP client, θα αποκτούσατε το δικό σας
διακριτικό Entra για το `https://ai.azure.com/.default`και θα υλοποιούσατε μόνοι σας το συμβόλαιο
runtime του hosted agent
([Χρήση toolbox με hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Τα παραδείγματα για άλλες γλώσσες έχουν προγραμματιστεί για όταν αυτό μπορεί να παρουσιαστεί χωρίς
προσαρμοσμένο κώδικα σύνδεσης.

## Αντιμετώπιση προβλημάτων

| Σύμπτωμα | Τι να ελέγξετε |
| --- | --- |
| HTTP 401 | Το διακριτικό έληξε ή χρησιμοποιήθηκε με λάθος scope. Λάβετε νέο διακριτικό για `https://ai.azure.com/.default`. |
| HTTP 403 | Υπάρχουν δύο έλεγχοι πρόσβασης: η ταυτότητά σας που καλεί το toolbox και το toolbox που καλεί κάθε επόμενο εργαλείο. Ελέγξτε πρώτα το project, την έκδοση και τον ρόλο σας· δείτε την ενότητα [Έλεγχος ταυτότητας Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Δεν υπάρχουν εργαλεία ή υπάρχουν λιγότερα από τα αναμενόμενα | Ελέγξτε το όνομα του toolbox και αν η προεπιλεγμένη έκδοση διαθέτει τα εργαλεία. Για εργαλεία MCP, A2A ή OpenAPI, ελέγξτε τις συνδέσεις και τα δικαιώματά τους. Τα ενσωματωμένα εργαλεία ενδέχεται να ρυθμίζονται ακόμη· περιμένετε λίγα δευτερόλεπτα και δοκιμάστε ξανά. |
| Τα εργαλεία μιας νέας έκδοσης δεν εμφανίζονται | Το endpoint καταναλωτή παρέχει μόνο την προεπιλεγμένη έκδοση. [Προωθήστε την έκδοση](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ή δοκιμάστε την με το endpoint προγραμματιστή. |
| Κάτι άλλο | Ακολουθήστε [Αντιμετωπίστε προβλήματα](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) και [διαγνώστε αποτυχίες εντοπισμού](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Μην συμπεριλαμβάνετε ποτέ διακριτικά πρόσβασης σε αιτήματα υποστήριξης. |

## Ελέγξτε αν κατανοήσατε

1. Ποιο είναι το διαχειριζόμενο endpoint MCP: το Foundry Toolkit ή η εργαλειοθήκη Foundry;
   *Η εργαλειοθήκη Foundry. Το Foundry Toolkit είναι η επέκταση του VS Code.*
2. Ένα εργαλείο έχει επισημανθεί `require_approval=always`. Θα αρνηθεί η εργαλειοθήκη μια
   `tools/call` που κανείς δεν ενέκρινε; *Όχι. Ο κώδικας του agent σας πρέπει να ζητά από τον χρήστη
   πρώτα.*
3. Γιατί να χρησιμοποιείτε το endpoint καταναλωτή στους agents; *προεπιλεγμένη
   έκδοση, ώστε να μπορείτε να προωθήσετε μια νέα έκδοση χωρίς να αλλάξετε τον κώδικα του agent.*

## Σύνοψη και επόμενο βήμα

Μια εργαλειοθήκη Foundry συγκεντρώνει πολλά είδη εργαλείων πίσω από ένα endpoint MCP, με σύνδεση
μέσω Microsoft Entra ID. Καταγράψατε τα εργαλεία της με το Inspector και την Python
χωρίς να εκτελέσετε κανένα από αυτά. Θυμηθείτε να [κάνετε εκκαθάριση](#clean-up-when-you-finish),
και, στη συνέχεια, επιστρέψτε στη [διαδρομή εκμάθησης](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->