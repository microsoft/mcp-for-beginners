# Δημιουργία φιλοξενούμενου agent με το Foundry Toolbox

**Προαιρετικό – απαιτείται cloud.** Αυτό το μάθημα είναι εκτός της δωρεάν διαδρομής για αρχάριους.

**Στάδιο 5 · Προχωρημένο · Προαιρετικό.** **Εκτιμώμενος χρόνος:** 60–90 λεπτά,
χωρίς να υπολογίζεται η παροχή πόρων cloud. **Προαπαιτούμενο:**
[Τι είναι το Foundry Toolbox;](../../03-GettingStarted/16-foundry-toolbox/README.md)
(μάθημα 3.16) και
[Ενοποίηση του MCP με agents του Foundry](../mcp-foundry-agent-integration/README.md)
(μάθημα 5.13).

> [!WARNING]
> **Απαιτούνται επί πληρωμή (πόροι Azure).** Χρειάζεστε μια συνδρομή Azure, ένα
> [έργο Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> με toolbox και ένα αναπτυγμένο μοντέλο. Αυτοί οι πόροι ενδέχεται να έχουν κόστος
> όσο παραμένουν ενεργοί. Παραλείψτε αυτό το μάθημα αν ακολουθείτε τη δωρεάν
> διαδρομή για αρχάριους· τίποτα από τα επόμενα μαθήματα δεν εξαρτάται από αυτό. Όταν τελειώσετε, ακολουθήστε τις οδηγίες
> [Καθαρισμός μετά την ολοκλήρωση](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Σημείωση για το φιλοξενούμενο endpoint:** Αυτός ο στόχος ισχύει για τον τοπικό κώδικα και τα
εργαλεία αυτού του μαθήματος, όχι για τη φιλοξενούμενη υπηρεσία της Microsoft. Το μάθημα δεν πιστοποιεί ποια αναθεώρηση MCP χρησιμοποιεί το
φιλοξενούμενο endpoint Foundry Toolbox, ούτε έχει
δοκιμάσει αυτό το endpoint με βάση την `2026-07-28`. Τα δείγματα εδώ καλούν το toolbox
μέσω των βιβλιοθηκών agent της Microsoft, επομένως δεν εμφανίζουν έκδοση πρωτοκόλλου.
Προτού βασιστείτε σε οποιαδήποτε `2026-07-28` συμπεριφορά, ελέγξτε την
[τεκμηρίωση του Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
και εκτελέστε το
[σκριπτ καταχώρισης του μαθήματος 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
το οποίο εμφανίζει την έκδοση που διαπραγματεύεται το toolbox σας. Παρακολουθήστε την πρόοδό σας στην
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Τι θα μάθετε

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Εκτελείτε έναν φιλοξενούμενο agent σε Python ή .NET, ο οποίος αντλεί τα εργαλεία του από ένα
  toolbox.
- Αποδεικνύετε ότι το `require_approval=always` δεν σταματά από μόνο του μια κλήση εργαλείου και να
  προσθέτετε έναν έλεγχο έγκρισης από την πλευρά του καλούντος, ο οποίος ρωτά πρώτα τον χρήστη.
- Καρφιτσώνετε έναν agent σε μία έκδοση toolbox και εξηγείτε πώς λειτουργεί η προώθηση εκδόσεων.
- Εξηγείτε πότε να ενεργοποιείτε την αναζήτηση εργαλείων για ένα μεγάλο toolbox.
- Περιγράφετε πώς ένα toolbox συνδέεται σε ένα επόμενο εργαλείο εκ μέρους ενός χρήστη.

## Τα Toolkit, Toolbox και bridge είναι διαφορετικά πράγματα

**Το Foundry Toolkit** είναι μια επέκταση του VS Code που μπορεί να δημιουργήσει αρχικό κώδικα για ένα
toolbox. **Το Foundry Toolbox** είναι το διαχειριζόμενο endpoint MCP που χρησιμοποιεί αυτό το μάθημα. Το
**MCP bridge** του [μαθήματος 5.13](../mcp-foundry-agent-integration/README.md) είναι
ένα μοτίβο του μαθήματος, όπου ο δικός σας κώδικας περνά εργαλεία MCP σε έναν agent. Δείτε τον
[συγκριτικό πίνακα](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
και τις καταχωρίσεις του γλωσσαρίου για τα
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) και το
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Πώς συνδυάζονται τα δείγματα

Κάθε δείγμα έχει δύο προγράμματα:

- Έναν **φιλοξενούμενο agent** που εξυπηρετεί το πρωτόκολλο Responses στο
  `http://localhost:8088`. Συνδέεται στο toolbox σας μέσω MCP με ένα διακριτικό Microsoft Entra και επιτρέπει στο μοντέλο να επιλέγει εργαλεία.
  Έναν
- μικρό **καλούντα** που στέλνει μια ερώτηση στον agent. Όταν ο agent θέλει
  να εκτελέσει ένα εργαλείο που απαιτεί έγκριση, ο καλών εμφανίζει το όνομα του εργαλείου και τα
  ορίσματά του και σας ρωτά `y/N` προτού εκτελεστεί οτιδήποτε.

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

*Περιγραφή κειμένου:* ρωτάτε κάτι τον καλούντα και εκείνος το στέλνει στον
φιλοξενούμενο agent. Ο agent καταγράφει τα εργαλεία του toolbox. Όταν το μοντέλο επιλέγει ένα
εργαλείο που απαιτεί έγκριση, ο agent επιστρέφει ένα αίτημα έγκρισης αντί να
το καλέσει. Ο καλών εμφανίζει το όνομα του εργαλείου και τα ορίσματά του και σας ζητά να `y`.
στείλετε την απάντησή σας πίσω στην ίδια συνομιλία. Ο agent καλεί το εργαλείο
μόνο αν το εγκρίνατε· διαφορετικά απαντά χωρίς το εργαλείο.

| Γλώσσα | Φιλοξενούμενος agent | Καλών | Έλεγχος έγκρισης |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Τα βήματα εγκατάστασης και εκτέλεσης βρίσκονται στα [αρχεία README της Python](python/README.md) και
[README του .NET](dotnet/README.md).

## Η έγκριση είναι δική σας ευθύνη στον κώδικα

Σε ένα toolbox, μπορείτε να επισημάνετε ένα εργαλείο με την επιλογή `require_approval=always`
([Configure require_approval στο εργαλείο](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Αυτή η ρύθμιση είναι **μεταδεδομένα**. Το endpoint MCP του toolbox **δεν αποκλείει**
`tools/call` την εκτέλεση αυτού του εργαλείου, επομένως ένας agent μπορεί και πάλι να το καλέσει χωρίς να
ερωτηθεί κανείς. Ούτε μια πρόταση στο system prompt, όπως «να ρωτάς πάντα πρώτα»,
επιβάλλει κάτι τέτοιο. Ο κώδικας που εκτελεί τον agent πρέπει να διακόψει τη διαδικασία, να ρωτήσει τον
χρήστη και να συνεχίσει μόνο μετά από θετική απάντηση. Δείτε την ενότητα
[Επιβολή έγκρισης εργαλείων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Τα framework των agent βοηθούν, αλλά δεν αποτελούν τον έλεγχο:

- Στην Python, το `FoundryToolbox` διαβάζει τα `require_approval` μεταδεδομένα
  του εργαλείου όταν δεν ορίζετε το `approval_mode`, και μετατρέπει μια κλήση αυτού του εργαλείου σε
  `mcp_approval_request`.
- Στο .NET, το `AddFoundryToolboxes` περιτυλίγει `always` τα εργαλεία ώστε να παράγουν ένα
  αίτημα έγκρισης αντί να εκτελούνται.

Και τα δύο απλώς **δημιουργούν** το αίτημα. Κάποιος πρέπει ακόμη να το εμφανίσει σε ένα άτομο
και να στείλει πίσω μια απάντηση. Στα δείγματα αυτά, αυτός είναι ο καλών και η απόφαση
λαμβάνεται από μία μικρή συνάρτηση που μπορείτε να δοκιμάσετε:

- Εγκρίνει μόνο αν πληκτρολογήσετε `y` ή `yes`.
- Απορρίπτει **οτιδήποτε άλλο, ακόμη και μια κενή γραμμή.** Απορρίπτει
- όταν δεν υπάρχει κανείς για να ρωτήσει **(για παράδειγμα, όταν η είσοδος διοχετεύεται μέσω pipe ή το** πρόγραμμα εκτελείται στο CI ().
  Απορρίπτει).
- ένα αίτημα που δεν έλαβε ή ένα αίτημα με όνομα εργαλείου που λείπει ή **ορίσματα που δεν είναι αντικείμενο JSON.** Στέλνει την απάντηση ως
  με το αντίστοιχο
- , στην ίδια συνομιλία `mcp_approval_response` Python
  `approval_request_id`, συντομευμένο· η πλήρης έκδοση εμφανίζει επίσης τον λόγο απόρριψης (`previous_response_id`).

.NET (`approval.py`ακολουθεί τους ίδιους κανόνες στο):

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

Μην απενεργοποιείτε την αποθήκευση των αποκρίσεων (`ApprovalGate.cs`) Ο φιλοξενούμενος agent διατηρεί κάθε εκκρεμές αίτημα `ApprovalGate.Decide`.

> [!IMPORTANT]
> **έγκρισης ώστε να μπορεί να αντιστοιχίσει την απάντησή σας σε αυτό. Αν ο καλών στείλει.** , ο host Python δεν αποθηκεύει αυτή την κατάσταση και η απάντησή σας
> δεν μπορεί να αντιστοιχιστεί. Τα δείγματα δεν ορίζουν ποτέ το
> `"store": false`Το Learn συνιστά τη χρήση του
> `mcp_approval_response` εκτός αν το περιβάλλον εκτέλεσής σας μπορεί να διακόψει τη διαδικασία, να `store`.

συλλέξει απάντηση και να συνεχίσει. Τα δείγματα μπορούν να το κάνουν, γι' αυτό διατηρούν `require_approval: never` . Συγκρίνετέ το με το υπόλοιπο εκπαιδευτικό υλικό του μαθήματος για τις εγκρίσεις:
Οι οδηγίες έγκρισης στην ενότητα
`always`Προσθήκη LLM στην εφαρμογή-πελάτη

- Η τυποποιημένη [έγκριση στο](../../03-GettingStarted/03-llm-client/README.md).
- μάθημα 5.13`yes` Η έγκριση είναι ευθύνη του agent σας [στο μάθημα 3.16.](../mcp-foundry-agent-integration/README.md).
- [Η](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ενότητα ασφάλειας
- Καρφίτσωμα έκδοσης toolbox [Κάθε αλλαγή σε ένα toolbox δημιουργεί μια νέα, αμετάβλητη](../../02-Security/README.md).

## έκδοση

Διαχείριση εκδόσεων toolbox **Η πρώτη έκδοση γίνεται η**
([του toolbox. Οι επόμενες εκδόσεις δεν](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
γίνονται διαθέσιμες στους agents μέχρι να `default_version`προωθήσετε μία ως προεπιλεγμένη
Ένα toolbox έχει δύο endpoints
[Λήψη του endpoint MCP του toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Ρόλος
([Endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Συμπεριφορά | Καταναλωτής | Εξυπηρετεί πάντα την τρέχουσα |
| --- | --- | --- |
| Προγραμματιστής | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Εξυπηρετεί ακριβώς αυτή την έκδοση `default_version` |
| Επιλέξτε το endpoint που ταιριάζει | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Ακολουθήστε την προεπιλεγμένη έκδοση |

endpoint καταναλωτή
([. Η προώθηση μιας νέας έκδοσης αλλάζει](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **τα εργαλεία του agent σας χωρίς νέα ανάπτυξη. Και τα δύο δείγματα το κάνουν αυτό από προεπιλογή.** (Καρφιτσώστε μια έκδοση)endpoint προγραμματιστή
  . Ο agent σας διατηρεί τα ίδια εργαλεία
- **μέχρι να αλλάξετε τις ρυθμίσεις του. Χρησιμοποιήστε το για να δοκιμάσετε μια έκδοση πριν την** (προωθήσετε ή για να διαθέσετε αλλαγές σταδιακά, έναν agent κάθε φορά.)Στο δείγμα Python, καρφιτσώστε μια έκδοση ορίζοντας το
  στο
  endpoint προγραμματιστή· αυτό υπερισχύει του

. Το δείγμα .NET `TOOLBOX_ENDPOINT` χρησιμοποιεί το
με όνομα toolbox, το οποίο συνδέεται στο endpoint καταναλωτή `TOOLBOX_NAME`και ακολουθεί την προεπιλεγμένη έκδοση.
Εύρεση εργαλείων σε ένα μεγάλο toolbox `AddFoundryToolboxes` Όταν ένα toolbox περιέχει πολλά εργαλεία, η αποστολή όλων των περιγραφών τους στο μοντέλο
σπαταλά το διαθέσιμο πλαίσιο και αυξάνει την πιθανότητα λανθασμένων επιλογών.

## Η

αναζήτηση εργαλείων
λύνει αυτό το πρόβλημα. Προσθέστε
[στο toolbox ή επιλέξτε](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
Αναζήτηση `{"type": "toolbox_search"}` εργαλείων **στο Foundry Toolkit. Τότε το
κρύβει τα εργαλεία του toolbox και** επιστρέφει δύο βοηθητικά εργαλεία `tools/list` Πώς λειτουργεί η αναζήτηση εργαλείων
δέχεται ένα ερώτημα σε φυσική γλώσσα
([και ένα προαιρετικό](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` (προεπιλογή 5, μέγιστο 10) `query` και επιστρέφει τους ορισμούς εργαλείων με την καλύτερη αντιστοιχία, `limit`
  (καταταγμένους με BM25.) εκτελεί ένα εργαλείο που εντοπίστηκε, βάσει ονόματος.
  Το Learn προτείνει την αναζήτηση εργαλείων όταν ένα toolbox έχει πάνω από 10–15 εργαλεία. Για να είναι εύκολο να εντοπίζονται σημαντικά εργαλεία, ορίστε το
- `call_tool` ή

σε ένα εργαλείο
Βελτιστοποίηση της ανακάλυψης εργαλείων `pin` Η έγκριση εξακολουθεί να ισχύει: ο έλεγχος του καλούντος εμφανίζει το `additional_search_text` πραγματικό
([όνομα του εργαλείου και τα](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ορίσματα του αιτήματος έγκρισης, επομένως διαβάστε τα προσεκτικά προτού εγκρίνετε ένα **αίτημα. Δεν χρειάζονται αλλαγές κώδικα στα δείγματα για τη χρήση της αναζήτησης εργαλείων.** Σύνδεση εκ μέρους του χρήστη
Ο agent σας συνδέεται πάντα στο toolbox με τη δική του ταυτότητα Entra
`call_tool` τα

## διαπιστευτήρια προγραμματιστή όταν εκτελείται τοπικά

. Ορισμένα εργαλεία επόμενου σταδίου χρειάζεται επίσης να (γνωρίζουν
ποιος χρήστης)υποβάλλει το αίτημα, για παράδειγμα, ώστε να διαβάζουν μόνο την αλληλογραφία ή τα
αρχεία αυτού του χρήστη. Αυτό το ρυθμίζετε στη **σύνδεση του έργου** του εργαλείου και όχι στον
κώδικα του agent **Ρύθμιση ανάθεσης χρήστη Microsoft Entra**, Επιλέξτε τύπο ελέγχου ταυτότητας για τη σύνδεση
Επιλογή τύπου ελέγχου ταυτότητας ([Τύπος ελέγχου ταυτότητας](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Ποιος ενεργεί
([Σημειώσεις](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Το Foundry ή η ταυτότητα του agent, εκ μέρους του χρήστη | Χρησιμοποιεί το περιβάλλον χρήστη από το εισερχόμενο αίτημα agent | Προεπισκόπηση |
| --- | --- | --- |
| `UserEntraToken` | Η ταυτότητα του agent, εκ μέρους του χρήστη | Απαιτεί το σχήμα |
| `AgentOnBehalfOfUser` (**endpoint**) | Ο χρήστης συνδέεται στο εργαλείο κατά τη διάρκεια της συνομιλίας | Ο χρήστης ολοκληρώνει ξεχωριστή συναίνεση OAuth `AgentBlueprint` Περιγραφή κειμένου |
| `OAuth2` | ο χρήστης συνδέεται στην εφαρμογή-πελάτη, η οποία στέλνει το | αίτημα στον φιλοξενούμενο agent. Ο agent καλεί το toolbox με το δικό του διακριτικό και |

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

*το αναγνωριστικό κλήσης του αιτήματος. Το toolbox αναζητά τη σύνδεση του εργαλείου, λαμβάνει ένα:* διακριτικό ανάθεσης για αυτόν τον χρήστη και καλεί το εργαλείο επόμενου σταδίου. Το εργαλείο επιστρέφει
μόνο δεδομένα που επιτρέπεται να δει ο συγκεκριμένος χρήστης.
Έχετε υπόψη τους εξής κανόνες:
Οι ενσωματώσεις φιλοξενούμενων agent περνούν το αναγνωριστικό κλήσης του αιτήματος στο toolbox για
εσάς

την κεφαλίδα

- . Μην την ορίζετε ποτέ με σταθερή τιμή και μην επαναχρησιμοποιείτε τιμή
  από άλλο αίτημα. (Τα εργαλεία OpenAPI δεν υποστηρίζουν τη μεταβίβαση ταυτότητας OAuth `x-agent-foundry-call-id` ούτε σε toolbox. Χρησιμοποιήστε ανώνυμο έλεγχο ταυτότητας, έλεγχο με κλειδί ή διαχειριζόμενη ταυτότητα)για αυτά.
  Δοκιμάστε με δύο διαφορετικούς χρήστες και επιβεβαιώστε ότι καθένας βλέπει μόνο τα δικά του δεδομένα.
- [Μην καταγράφετε διακριτικά ή συνδέσμους συναίνεσης.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  Για τις σχετικές έννοιες, δείτε τις
  Επιλογές ανάθεσης χρήστη
- και
  Σύνδεση του agent στο toolbox

Λειτουργίες προεπισκόπησης
[Αυτές οι λειτουργίες toolbox είναι σε](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Προεπισκόπηση
[Ενδέχεται να αλλάξουν και να μην](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## είναι διαθέσιμες σε όλες τις περιοχές:

Οι λειτουργίες **Προεπισκόπησης**. του toolbox είναι διαθέσιμες
και ενδέχεται να μην

- **Δεξιότητες** (**Προεπισκόπηση**):
  [Δεξιότητες](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Διαχειριζόμενες συνδέσεις** (**Προεπισκόπηση**): διαχειριζόμενοι διακομιστές MCP που υποστηρίζονται από
  [χώρους ονομάτων συνδέσεων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Εργασίες μεγάλης διάρκειας** (**Προεπισκόπηση**):
  [Λειτουργίες μεγάλης διάρκειας](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Το Learn συνδέει αυτήν τη λειτουργία με την προδιαγραφή MCP `2025-11-25`. Αυτό το μάθημα
  δεν έχει δοκιμαστεί σε σχέση με `2026-07-28`· δείτε
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** τον έλεγχο ταυτότητας (**Προεπισκόπηση**): δείτε
  [Σύνδεση εκ μέρους του χρήστη](#sign-in-on-the-users-behalf).

Τα δείγματα δεν εξαρτώνται από καμία λειτουργία Προεπισκόπησης.

## Εκτέλεση των δειγμάτων

1. Δημιουργήστε ή χρησιμοποιήστε ξανά μια εργαλειοθήκη με τουλάχιστον ένα εργαλείο. Για να δείτε τον έλεγχο έγκρισης
   να λειτουργεί, επισημάνετε ένα εργαλείο `require_approval=always`. Ακολουθήστε
   [Λήψη του τελικού σημείου της εργαλειοθήκης](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   στο μάθημα 3.16.
2. Ακολουθήστε το [README της Python](python/README.md) ή το
   [README του .NET](dotnet/README.md) για να ρυθμίσετε `.env`και να εκκινήσετε τον agent και να εκτελέσετε
   τον καλούντα.
3. Κάντε μια ερώτηση που απαιτεί το εργαλείο έγκρισης. Απαντήστε `n` πρώτα και επιβεβαιώστε ότι το
   εργαλείο δεν εκτελείται. Έπειτα ρωτήστε ξανά και απαντήστε `y`.
4. Εκτελέστε τις δοκιμές χωρίς σύνδεση. Ελέγχουν τους κανόνες έγκρισης χωρίς Azure.

## Άλλες γλώσσες

Η Microsoft διατηρεί ενσωματώσεις εργαλειοθήκης μόνο για **Python και .NET** οπότε αυτό το
μάθημα δεν περιλαμβάνει δείγματα TypeScript, Java ή Rust. Για μια άλλη γλώσσα
θα χρειαζόταν ένας απλός πελάτης MCP Streamable HTTP, η δική της σύνδεση Entra για
`https://ai.azure.com/.default`και η δική της υλοποίηση της σύμβασης χρόνου εκτέλεσης
φιλοξενούμενου agent
([Χρησιμοποιήστε μια εργαλειοθήκη με φιλοξενούμενο agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Τα δείγματα για άλλες γλώσσες προγραμματίζονται. Αναμένουν δοκιμές σε σχέση με την
προδιαγραφή MCP `2026-07-28`· παρακολουθήστε την πρόοδο στο
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Καθαρισμός μετά την ολοκλήρωση

Διαγράψτε ό,τι δημιουργήσατε για να σταματήσετε να χρεώνεστε για αυτό. Χρησιμοποιήστε το
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` έκδοση 1.25 ή νεότερη με την `microsoft.foundry` επέκταση):

1. Σταματήστε τον τοπικό agent (Ctrl+C) και διαγράψτε το αρχείο `.env`
   . Αν εκτελέσατε τον κεντρικό υπολογιστή Python, μπορείτε επίσης να διαγράψετε τον φάκελο τοπικής κατάστασής του
   (`~/.agentserver/state_stores`ή τον φάκελο στο `AGENTSERVER_STATE_ROOT`).
2. Διαγράψτε την εργαλειοθήκη. Το τελικό σημείο της θα σταματήσει να λειτουργεί στη συνέχεια:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Αν η εργαλειοθήκη έχει δηλωθεί στο `azure.yaml`, `azd deploy --all`
   τη δημιουργεί ξανά· αφαιρέστε την και από το `azure.yaml` επίσης.
3. Διαγράψτε τυχόν συνδέσεις που δημιουργήσατε αποκλειστικά για αυτό το μάθημα:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Αν το `azd` δημιούργησε το έργο Foundry για αυτό το μάθημα, εκτελέστε το `azd down` από
   αυτόν τον φάκελο. Διαγράφει οριστικά την ομάδα πόρων του έργου και
   όλα όσα περιέχει, επομένως μην το εκτελέσετε σε κοινόχρηστο έργο. Αν επιλέξατε
   ένα **υπάρχον** έργο, το `azd down` αφήνει το έργο, την ομάδα πόρων του
   και κάθε φιλοξενούμενο agent που αναπτύξατε ως έχουν· διαγράψτε ξεχωριστά όσα δεν χρειάζεστε πλέον
   ξεχωριστά (για παράδειγμα, στην πύλη Foundry).
5. Αν δημιουργήσατε μια ομάδα πόρων αποκλειστικά για αυτό το μάθημα, μπορείτε να τη διαγράψετε από
   την πύλη Azure.

Δείτε την ενότητα [Καθαρισμός πόρων](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Αντιμετώπιση προβλημάτων

| Σύμπτωμα | Τι να ελέγξετε |
| --- | --- |
| Ο agent τερματίζεται με σφάλμα για ρύθμιση που λείπει | Αντιγράψτε το `.env.example` στο `.env` και συμπληρώστε όλες τις τιμές. |
| HTTP 401 ή 403 από την εργαλειοθήκη | Συνδεθείτε ξανά με το `az login`και ελέγξτε τον ρόλο σας στο έργο. Δείτε την ενότητα [Έλεγχος ταυτότητας του agent στην εργαλειοθήκη](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Ο agent εκκινείται, αλλά δεν διαθέτει εργαλεία | Ελέγξτε το `TOOLBOX_NAME` και βεβαιωθείτε ότι η προεπιλεγμένη έκδοση διαθέτει εργαλεία. Δείτε την ενότητα [Αντιμετώπιση προβλημάτων της σύνδεσης](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Δεν εμφανίζεται προτροπή έγκρισης | Το εργαλείο δεν έχει επισημανθεί ως `require_approval=always` στην έκδοση που χρησιμοποιεί ο agent σας. Ελέγξτε την έκδοση ή καρφιτσώστε την. |
| Η απάντηση έγκρισης απορρίπτεται | Ο καλών έστειλε την απάντηση σε νέα συνομιλία ή ο χώρος αποθήκευσης ήταν απενεργοποιημένος. Στείλτε την με το `previous_response_id` και μην ορίσετε το `store` σε `false`. |
| Ο καλών απορρίπτει χωρίς να ρωτήσει | Η είσοδος δεν είναι διαδραστική (μέσω διοχέτευσης ή CI). Εκτελέστε τον καλούντα σε ένα τερματικό. |
| Οτιδήποτε άλλο | Δείτε την ενότητα [Αντιμετώπιση προβλημάτων του μαθήματος 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) και [Αντιμετώπιση προβλημάτων](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Μην συμπεριλαμβάνετε ποτέ διακριτικά σε αιτήματα υποστήριξης. |

## Έλεγχος κατανόησης

1. Ένα εργαλείο έχει επισημανθεί ως `require_approval=always`. Τι εμποδίζει μια μη εγκεκριμένη κλήση;
   *Ο κώδικάς σας: ο καλών ρωτά τον χρήστη και εγκρίνεται μόνο με ρητό καταφατικό «ναι».
   Το τελικό σημείο της εργαλειοθήκης δεν αποκλείει την κλήση.*
2. Ο καλών σας εκτελείται σε CI χωρίς τερματικό. Τι πρέπει να κάνει ο έλεγχος έγκρισης;
   *Να απορρίψει την κλήση.*
3. Δημιουργήσατε την έκδοση 3 μιας εργαλειοθήκης, αλλά οι agent εξακολουθούν να χρησιμοποιούν την έκδοση 2. Γιατί;
   *Η έκδοση 3 δεν έχει προαχθεί σε προεπιλεγμένη. Προαγάγετέ την ή καρφιτσώστε τους agent στο
   τελικό σημείο προγραμματιστή της έκδοσης 3.*
4. Πότε πρέπει να ενεργοποιείτε την αναζήτηση εργαλείων; *Όταν μια εργαλειοθήκη διαθέτει πολλά εργαλεία (Το Learn
   προτείνει περισσότερα από 10–15).*

## Σύνοψη και επόμενο βήμα

Εκτελέσατε έναν φιλοξενούμενο agent που αντλεί τα εργαλεία του από μια εργαλειοθήκη Foundry και
προσθέσατε έναν έλεγχο έγκρισης στον δικό σας κώδικα, επειδή η εργαλειοθήκη δεν επιβάλλει
`require_approval`. Είδατε επίσης πώς να καρφιτσώνετε εκδόσεις, να αναζητάτε σε μεγάλες εργαλειοθήκες,
και να συνδέεστε εκ μέρους ενός χρήστη. Θυμηθείτε να [καθαρίσετε τους πόρους](#clean-up-when-you-finish),
και έπειτα επιστρέψτε στην [επισκόπηση των Προηγμένων θεμάτων](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->