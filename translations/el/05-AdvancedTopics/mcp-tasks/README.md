# Επέκταση Tasks: επιστρέψτε μια εργασία, όχι μια υπόσχεση

Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ορισμένες κλήσεις εργαλείων διαρκούν περισσότερο απ’ όσο θα έπρεπε να περιμένει ένας πελάτης. Με την
επέκταση, ένας διακομιστής μπορεί να απαντήσει με ένα `tools/call` με λαβή εργασίας αντί για
αποτέλεσμα. Ο πελάτης αποθηκεύει αυτή τη λαβή, αποσυνδέεται και ρωτά ξανά αργότερα.
Μπορεί να ρωτήσει ξανά ακόμη και μετά από επανεκκίνηση.

Σκεφτείτε μια εργασία σαν το δελτίο του βεστιάριου. Παραδίδετε το παλτό σας και παίρνετε ένα
δελτίο αντί να περιμένετε στον πάγκο. Μπορείτε να φύγετε, να επιστρέψετε μόνο με
το δελτίο και να ρωτήσετε αν είναι έτοιμο το παλτό σας. Το δελτίο δεν αποδεικνύει, όμως, ότι
το παλτό είναι δικό σας, οπότε ο υπάλληλος εξακολουθεί να ελέγχει ποιος είστε.

> [!IMPORTANT]
> Το Tasks είναι επίσημη **επέκταση**, και δεν αποτελεί μέρος του βασικού πρωτοκόλλου. Η
> [επισκόπηση των επεκτάσεων](https://modelcontextprotocol.io/extensions/overview)
> το κατατάσσει ως **Beta**, στον δρόμο προς τον πυρήνα (ελέγχθηκε στις 2026-12-04· η σελίδα
> δεν δίνει ημερομηνία για το στάδιο). Οι πελάτες και οι διακομιστές το χρησιμοποιούν μόνο αφού
> γίνει διαπραγμάτευση της υποστήριξής του. Το Python SDK 2.3.0 δεν διαθέτει ενσωματωμένη υλοποίηση Tasks.
> Οι μοναδικοί τύποι εργασιών του είναι οι παλαιότεροι πειραματικοί τύποι της έκδοσης 2025-11-25. Αυτό το εργαστήριο
> υλοποιεί το ίδιο το wire contract της επέκτασης, χρησιμοποιώντας τα hooks επεκτάσεων του SDK:
> και `Extension` και `MethodBinding` στον διακομιστή, καθώς και `ClientExtension`
> και `ResultClaim` στον πελάτη.

## Μαθησιακοί στόχοι

- Ενεργοποιήστε προαιρετικά το `io.modelcontextprotocol/tasks` ανά αίτημα και δείξτε ότι ένας
  διακομιστής δεν χρησιμοποιεί ποτέ Tasks για πελάτη που δεν το έχει ενεργοποιήσει.
- Χειριστείτε και τις δύο μορφές αποτελέσματος από ένα εργαλείο: ένα άμεσο `CallToolResult` και ένα
  με `CreateTaskResult` με `resultType: "task"`.
- Αποθηκεύστε μια λαβή εργασίας, επανεκκινήστε τον πελάτη και τον διακομιστή και ρωτήστε ξανά με την ίδια
  λαβή μέχρι την ολοκλήρωση, χρησιμοποιώντας `tasks/get`.
- Τηρήστε το προτεινόμενο από τον διακομιστή `pollIntervalMs`και χρησιμοποιήστε εφεδρικά εκθετική καθυστέρηση
  με jitter όταν ο διακομιστής δεν προτείνει κάποιο διάστημα.
- Απαντήστε σε αίτημα εισόδου κατά την εκτέλεση μιας εργασίας με `tasks/update`.
- Διαβάστε τα τελικά αποτελέσματα και σφάλματα και αντιμετωπίστε το `tasks/cancel` ως αίτημα
  και όχι ως εγγύηση.
- Αρνηθείτε μια λαβή εργασίας σε διαφορετικό καλούντα.
- Εφαρμόστε τους γενικούς κανόνες διαπραγμάτευσης επεκτάσεων του SEP-2133 σε οποιαδήποτε
  επέκταση, όχι μόνο στο Tasks.

## Προαπαιτούμενα

Ολοκληρώστε τα [αιτήματα χωρίς κατάσταση](../../03-GettingStarted/17-stateless-core/README.md),
[αιτήματα πολλαπλών γύρων](../../03-GettingStarted/18-multi-round-trip/README.md),
και τις [προηγμένες λειτουργίες πρωτοκόλλου](../mcp-protocol-features/README.md). Το
μάθημα για αιτήματα πολλαπλών γύρων εξηγεί τα `inputRequests` και `inputResponses`, τα οποία
ξαναχρησιμοποιεί το Tasks.

| Γλώσσα | Περιβάλλον εκτέλεσης | Καρφιτσωμένη έκδοση SDK | Οδηγίες |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Λύση σε Python](solution/python/README.md) |

Δεν απαιτούνται πόροι cloud ή διαπιστευτήρια μοντέλου. Η επίδειξη χρησιμοποιεί τη
μεταφορά stdio. Οι δοκιμές εκτελούν επίσης τον διακομιστή μέσω Streamable HTTP, στη
μνήμη, με δύο δοκιμαστικούς καλούντες. Υπολογίστε περίπου 60 έως 75 λεπτά.

## Πότε να χρησιμοποιείτε μια εργασία

Αρκετές λειτουργίες MCP αφορούν το «αυτό θα διαρκέσει λίγο». Απαντούν σε διαφορετικά
ερωτήματα.

| Μηχανισμός | Στο ερώτημα που απαντά | Πόσο διαρκεί |
| --- | --- | --- |
| Ειδοποιήσεις προόδου | «Πώς προχωρά αυτό το αίτημα;» | Μόνο όσο είναι ανοιχτή η ροή απόκρισης του αιτήματος. Δείτε τις [προηγμένες λειτουργίες πρωτοκόλλου](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Συνδρομές | «Ειδοποιήστε με όταν αλλάξει ο κατάλογος.» | Μόνο όσο είναι ανοιχτή μια `subscriptions/listen` ροή. Δείτε τις [συνδρομές](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Θα ρωτήσω ξανά αργότερα.» | Ο διακομιστής διατηρεί την κατάσταση της εργασίας, επομένως αυτή επιβιώνει από μια αποσύνδεση, μέχρι να λήξει ο TTL της. |
| Κλειδί αδρανοποίησης ή κλειδί λειτουργίας | «Το κάνατε ήδη αυτό;» | Όσο διάστημα το αποθηκεύει η εφαρμογή σας. Είναι επιλογή σχεδιασμού της εφαρμογής, όχι λειτουργία του MCP. |

Ένα κλειδί αδρανοποίησης εμποδίζει μια επαναλαμβανόμενη κλήση να επαναλάβει μια παρενέργεια. Ένα αναγνωριστικό
εργασίας που επιστρέφει ένα εργαλείο ως κείμενο είναι απλώς περιεχόμενο σε ένα συνηθισμένο αποτέλεσμα. Και στις δύο
περιπτώσεις, ένας γενικός πελάτης MCP δεν μπορεί να ρωτήσει για το αποτέλεσμα και ο διακομιστής δεν
επιστρέφει `resultType: "task"`. Με το Tasks, το ίδιο το πρωτόκολλο ορίζει τη
λαβή, τη μέθοδο ερώτησης κατάστασης, την ανταλλαγή εισόδου και τις τελικές καταστάσεις, ώστε
κάθε πελάτης που υποστηρίζει την επέκταση να μπορεί να παρακολουθεί την εργασία.

## Διαπραγμάτευση μιας επέκτασης

Οι επεκτάσεις ακολουθούν τους ίδιους κανόνες ανεξάρτητα από το ποια χρησιμοποιείτε. Η σελίδα
[διαχείρισης εκδόσεων](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
αναφέρει:

- Τα αναγνωριστικά επεκτάσεων **ΠΡΕΠΕΙ** να ακολουθούν τους κανόνες ονοματοδοσίας `_meta` κλειδιών, με ένα
  υποχρεωτικό πρόθεμα. Ένα αναγνωριστικό όπως `tasks` δεν είναι έγκυρο από μόνο του.
- Αν το ένα μέρος υποστηρίζει μια επέκταση και το άλλο όχι, το μέρος που την υποστηρίζει
  ΠΡΕΠΕΙ **είτε να επανέλθει στη συμπεριφορά του βασικού πρωτοκόλλου είτε να απορρίψει το** αίτημα με κατάλληλο σφάλμα.
  Οι επεκτάσεις
- ΣΥΝΙΣΤΑΤΑΙ ΝΑ **τεκμηριώνουν την αναμενόμενη εφεδρική συμπεριφορά τους.** Το SEP-2133

[προσθέτει ότι](https://modelcontextprotocol.io/seps/2133-extensions) το πρόθεμα του προμηθευτή
ΣΥΝΙΣΤΑΤΑΙ ΝΑ **είναι αντίστροφο όνομα τομέα, όπως** ή
`io.modelcontextprotocol` . Οι επίσημες επεκτάσεις χρησιμοποιούν το `com.example`πρόθεμα.
`io.modelcontextprotocol` Στην έκδοση 2026-07-28 δεν υπάρχει χειραψία, επομένως η διαπραγμάτευση γίνεται σε κάθε αίτημα.

Ο πελάτης δηλώνει την επέκταση στο
του αιτήματος. Ο διακομιστής διαφημίζει το ίδιο αναγνωριστικό κάτω από το `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

στο `capabilities.extensions` αποτέλεσμά
του `server/discover` . Η τιμή `{}` σημαίνει «υποστηρίζεται, χωρίς ρυθμίσεις».

Αυτό το εργαστήριο τεκμηριώνει την εφεδρική του συμπεριφορά ως εξής:

| Ο πελάτης δεν δηλώνει το Tasks και καλεί... | Ο διακομιστής... | Αιτιολόγηση |
| --- | --- | --- |
| `generate_report` | Εκτελεί την αναφορά συγχρονισμένα και επιστρέφει ένα συνηθισμένο, ολοκληρωμένο αποτέλεσμα. | Η επαναφορά στη βασική συμπεριφορά λειτουργεί, επομένως ο διακομιστής υποβαθμίζεται ομαλά. |
| `generate_report` με `require_approval: true` | Επιστρέφει σφάλμα `-32021` με `data.requiredCapabilities.extensions`. | Η έγκριση κατά την εκτέλεση απαιτεί εργασία, επομένως ο διακομιστής πρέπει να απορρίψει το αίτημα. |
| `tasks/get`, `tasks/update`ή `tasks/cancel` | Επιστρέφει σφάλμα `-32021`. | Η προδιαγραφή Tasks το απαιτεί για πελάτες που δεν δήλωσαν την επέκταση. |

Το SDK επιβάλλει επίσης τον κανόνα του προθέματος. Ο ορισμός μιας `Extension` υποκλάσης με
αναγνωριστικό χωρίς πρόθεμα προκαλεί ένα `TypeError` μόλις η Python διαβάσει την
κλάση.

## Πώς λειτουργεί μια εργασία

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Μια εργασία βρίσκεται πάντα σε μία από πέντε καταστάσεις.

| Κατάσταση | Τελική | Τι `tasks/get` περιλαμβάνει |
| --- | --- | --- |
| `working` | Όχι | `pollIntervalMs` όταν ο διακομιστής προτείνει ένα |
| `input_required` | Όχι | `inputRequests`, διατηρώντας κάθε εκκρεμές αίτημα |
| `completed` | Ναι | `result`, το αποτέλεσμα του αρχικού αιτήματος, ακόμη κι όταν έχει `isError: true` |
| `failed` | Ναι | `error`, το σφάλμα JSON-RPC που τερμάτισε την εργασία |
| `cancelled` | Ναι | Τίποτα επιπλέον |

## Εκτέλεση του εργαστηρίου

Ρυθμίστε τη [λύση σε Python](solution/python/README.md)και, στη συνέχεια, εκτελέστε αυτό από το
`solution/python`:

```powershell
python -W error client.py
```

Ο πελάτης ξεκινά τρεις ξεχωριστές διεργασίες διακομιστή μέσω stdio. Και οι τρεις χρησιμοποιούν
το ίδιο αρχείο SQLite. Θα δείτε έξοδο όπως η εξής:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Έξοδος | Τι δείχνει |
| --- | --- |
| `protocolVersion` | Ο πελάτης και ο διακομιστής χρησιμοποίησαν την έκδοση 2026-07-28. |
| `withoutExtension` | Χωρίς ενεργοποίηση, το ίδιο εργαλείο επέστρεψε ένα συνηθισμένο αποτέλεσμα. Δεν δημιουργήθηκε εργασία. |
| `approvalWithoutExtension` | Μια κλήση που δεν μπορεί να ολοκληρωθεί χωρίς εργασία απορρίφθηκε με `-32021`. |
| `handle` | Μετά την ενεργοποίηση, ο διακομιστής επέστρεψε μια λαβή εργασίας. Ο πελάτης την αποθήκευσε και αποσυνδέθηκε. |
| `input requested` | Ένας νέος πελάτης, σε επικοινωνία με μια νέα διεργασία διακομιστή, ρώτησε για την αποθηκευμένη λαβή και διαπίστωσε ότι η εργασία απαιτούσε έγκριση. |
| `resumed` | Μετά την έγκριση, η εργασία ολοκληρώθηκε με το ίδιο κείμενο αναφοράς. |

### Ανάγνωση της καταγραφής επικοινωνίας

Μια εκτέλεση μέσω Streamable HTTP έχει αποθηκευτεί στο
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Δείχνει οκτώ ανταλλαγές: `server/discover`, την `tools/call` που επιστρέφει μια
εργασία, τέσσερις `tasks/get` ερωτήσεις κατάστασης, μια `tasks/update`και την τελική `tasks/get`.
Κάθε αίτημα περιέχει το `io.modelcontextprotocol/protocolVersion: 2026-07-28`
στο `_meta`. Τα αναγνωριστικά εργασιών αντικαθίστανται από `<taskId>`. Ακολουθεί η ερώτηση κατάστασης που εντοπίζει
την εργασία σε αναμονή εισόδου:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Αυτό το απόσπασμα παραλείπει ορισμένα πεδία, όπως το `createdAt`, `ttlMs`, το
της αίτησης διευκρίνισης, το `requestedSchema`και το `_meta`του διακομιστή. Προσέξτε ότι το
`tasks/get` αποτέλεσμα χρησιμοποιεί `resultType: "complete"`. Μόνο το `CreateTaskResult`
από το `tools/call` χρησιμοποιεί `"task"`.

Για να ελέγξετε την καταγεγραμμένη ιχνηλάτηση, εκτελέστε `python -W error wire_trace.py --check`
από το `solution/python`.

## Γνωρίστε τους κανόνες

Αυτοί οι κανόνες προέρχονται από την
[προδιαγραφή Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
εκτός αν ο πίνακας αναφέρει διαφορετικά. Οι λέξεις-κλειδιά αντιστοιχούν ακριβώς σε εκείνες της προδιαγραφής.

| Κανόνας | Λέξη-κλειδί | Πού εμφανίζεται στο εργαστήριο | Πηγή |
| --- | --- | --- | --- |
| Ένας διακομιστής επιστρέφει `CreateTaskResult` σε πελάτη που δεν συμπεριέλαβε την επέκταση σε εκείνο το αίτημα | **ΔΕΝ ΠΡΕΠΕΙ** | `intercept_tool_call` ελέγχει πρώτα τις δηλωμένες επεκτάσεις του αιτήματος. | [Διαπραγμάτευση δυνατοτήτων][spec-negotiation] |
| Ένας διακομιστής επιστρέφει `CreateTaskResult` κατά την κρίση του, ανά αίτημα | **ΜΠΟΡΕΙ** | `word_count` απαντά πάντα αμέσως. `generate_report` επιστρέφει μια εργασία. | [Διαπραγμάτευση δυνατοτήτων][spec-negotiation] |
| Ένας πελάτης που δηλώνει την επέκταση είναι προετοιμασμένος να χειριστεί είτε `CallToolResult` είτε `CreateTaskResult` | **ΠΡΕΠΕΙ** | `TasksClientExtension` δηλώνει `resultType: "task"`. | [Διαπραγμάτευση δυνατοτήτων][spec-negotiation] |
| Ένας διακομιστής που δεν μπορεί να εξυπηρετήσει χωρίς εργασία έναν πελάτη που δεν δηλώνει την επέκταση επιστρέφει `-32021` και κατονομάζει την επέκταση | **ΠΡΕΠΕΙ** | `require_approval` χωρίς ενεργοποίηση | [Διαπραγμάτευση δυνατοτήτων][spec-negotiation] |
| `resultType` είναι `"task"` στο `CreateTaskResult` και ποτέ σε οποιοδήποτε άλλο αποτέλεσμα | **ΠΡΕΠΕΙ**, **ΔΕΝ ΠΡΕΠΕΙ** | Οι λαβές χρησιμοποιούν `"task"`. `tasks/*` τα αποτελέσματα χρησιμοποιούν `"complete"`. | [Πολυμορφικά αποτελέσματα][spec-polymorphic] |
| Ένας διακομιστής επιστρέφει `CreateTaskResult` μόνο αφού δημιουργηθεί μόνιμα η εργασία | **ΔΕΝ ΠΡΕΠΕΙ** | Η συναλλαγή εισαγωγής στο SQLite ολοκληρώνεται πριν επιστραφεί η λαβή. | [Δημιουργία εργασίας][spec-creation] |
| Οι πελάτες τηρούν το `pollIntervalMs`, το οποίο μπορεί να αλλάξει κατά τη διάρκεια μιας εργασίας | **ΣΥΝΙΣΤΑΤΑΙ**, **ΜΠΟΡΕΙ** | `TaskClient.wait` χρησιμοποιεί το πιο πρόσφατο διάστημα: 250 ms κατά την εκτέλεση, 1000 ms κατά την αναμονή εισόδου. | [Ερώτηση κατάστασης εργασίας][spec-polling] |
| Οι πελάτες αποθηκεύουν μόνιμα τα αναγνωριστικά εργασιών, ώστε η ερώτηση κατάστασης να μπορεί να συνεχιστεί μετά από επανεκκίνηση | **ΣΥΝΙΣΤΑΤΑΙ** | `save_handle` και `load_handle` | [Ερώτηση κατάστασης εργασίας][spec-polling] |
| Για `input_required`, `inputRequests` περιέχει κάθε εκκρεμές αίτημα | **ΠΡΕΠΕΙ** | `tasks/get` επιστρέφει `approval-1` μέχρι να απαντηθεί. | [Ερώτηση κατάστασης εργασίας][spec-polling] |
| Οι πελάτες αντιμετωπίζουν κάθε `inputRequests` καταχώριση όπως το αντίστοιχο αυτόνομο αίτημα | **ΠΡΕΠΕΙ** | Η προεπιλεγμένη πολιτική απάντησης, το `decline_all`, αρνείται οτιδήποτε δεν έχει ελέγξει κάποιος άνθρωπος. | [Αιτήματα ενημέρωσης εργασίας][spec-update] |
| Κάθε `inputRequests` κλειδί είναι μοναδικό καθ’ όλη τη διάρκεια ζωής της εργασίας | **ΠΡΕΠΕΙ** | `approval-1` εκδίδεται μία φορά. Ο πελάτης απαντά σε κάθε κλειδί μία φορά. | [Αιτήματα ενημέρωσης εργασίας][spec-update] |
| Ένας διακομιστής επιβεβαιώνει `tasks/update` με κενό αποτέλεσμα και αγνοεί κλειδιά που δεν εκκρεμούν | **ΠΡΕΠΕΙ**, **ΘΑ ΠΡΕΠΕΙ** | Τα άγνωστα και επαναλαμβανόμενα κλειδιά επιβεβαιώνονται, αλλά δεν έχουν κανένα αποτέλεσμα. | [Αιτήματα ενημέρωσης εργασίας][spec-update] |
| Η ακύρωση χρησιμοποιεί `tasks/cancel`, ποτέ `notifications/cancelled` | **ΔΕΝ ΠΡΕΠΕΙ** | `TaskClient.cancel` | [Ακύρωση εργασίας][spec-cancel] |
| Μετά την επιβεβαίωση ακύρωσης, η κατάσταση μπορεί να παραμείνει `working` και να καταλήξει σε κατάσταση διαφορετική από `cancelled` | **ΜΠΟΡΕΙ** | Μια εργασία σε εξέλιξη σταματά στο επόμενο βήμα της. Μια ολοκληρωμένη εργασία παραμένει `completed`. | [Ακύρωση εργασίας][spec-cancel] |
| `failed` δεν χρησιμοποιείται ποτέ για αποτέλεσμα εργαλείου με `isError: true`. Μια αποτυχημένη εργασία περιλαμβάνει `error`και θα πρέπει να περιλαμβάνει `statusMessage` | **ΔΕΝ ΠΡΕΠΕΙ**, **ΠΡΕΠΕΙ**, **ΘΑ ΠΡΕΠΕΙ** | Μια απόρριψη έγκρισης είναι `completed` με `isError`. Ένα σφάλμα απόδοσης είναι `failed` με `-32603`. | [Σφάλματα εκτέλεσης εργασιών][spec-exec-errors] |
| Στο Streamable HTTP, ο πελάτης ορίζει `Mcp-Name` σε `params.taskId` για `tasks/get`, `tasks/update`, και `tasks/cancel` | **ΠΡΕΠΕΙ** | Τα μοντέλα αιτημάτων ορίζουν `name_param = "taskId"`, οπότε το SDK συμπληρώνει την κεφαλίδα. | [Κεφαλίδες δρομολόγησης][spec-routing] |
| Μια μη έγκυρη ή άγνωστη `taskId` επιστρέφει `-32602` | **ΠΡΕΠΕΙ** για `tasks/get`, **ΘΑ ΠΡΕΠΕΙ** για ενημέρωση και ακύρωση | Και οι τρεις μέθοδοι επιστρέφουν `-32602` «Αποτυχία ανάκτησης εργασίας: Η εργασία δεν βρέθηκε». | [Σφάλματα πρωτοκόλλου][spec-protocol-errors] |
| Ένας πελάτης που δεν δηλώνει την επέκταση και στέλνει `tasks/get`, `tasks/update`, ή `tasks/cancel` λαμβάνει `-32021` | **ΠΡΕΠΕΙ** | `_load` τις κλήσεις του SDK για `require_client_extension`. | [Σφάλματα πρωτοκόλλου][spec-protocol-errors] |
| Τα αναγνωριστικά εργασιών έχουν αρκετή εντροπία, ώστε να μην μπορεί να τα μαντέψει κάποιος τρίτος | **ΠΡΕΠΕΙ** | `secrets.token_urlsafe(32)` | [Ζητήματα ασφάλειας][spec-security] |
| Ένας διακομιστής επαληθεύει την ταυτότητα και εξουσιοδοτεί κάθε αίτημα εργασίας | **ΠΡΕΠΕΙ** | Κάθε εργασία αποθηκεύεται μαζί με τον κάτοχό της και φορτώνεται μόνο για αυτόν. | [Ζητήματα ασφάλειας][spec-security] |
| Μετά το TTL, ένας διακομιστής μπορεί να επισημάνει μια εργασία ως `failed` και να τη διαγράψει | **ΜΠΟΡΕΙ** | Το εργαστήριο διαγράφει μια εργασία που έχει λήξει και επιστρέφει `-32602` «Η εργασία έχει λήξει». | [Έλεγχος κατάστασης εργασίας][spec-polling] |
| Μέσω HTTP, ένας διακομιστής απορρίπτει μια `Mcp-Name` κεφαλίδα που δεν συμφωνεί με το σώμα, με HTTP 400 και `-32020` | **ΠΡΕΠΕΙ** (βασικού πρωτοκόλλου) | `check_routing_header` | [Επικύρωση διακομιστή Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Εξάσκηση σε αυτό το εργαστήριο

Αυτές οι επιλογές δεν αποτελούν απαιτήσεις της προδιαγραφής. Είναι πρακτικές μηχανικής που
κάνουν το εργαστήριο ασφαλέστερο ή ευκολότερο στην παρακολούθηση.

- **Ίδιο σφάλμα για την εργασία άλλου καλούντος.** Η προδιαγραφή απαιτεί
  έλεγχο εξουσιοδότησης σε κάθε αίτημα εργασίας, αλλά δεν ορίζει σφάλμα για
  λανθασμένο καλούντα. Το εργαστήριο επιστρέφει το ίδιο σφάλμα `-32602` «Η εργασία δεν βρέθηκε» όπως
  για μια εργασία που λείπει, ώστε ο καλών να μην μπορεί να μάθει αν υπάρχει
  εργασία κάποιου άλλου.
- **Καθυστέρηση με τυχαία διακύμανση.** Όταν ο διακομιστής προτείνει ένα διάστημα, ο πελάτης
  περιμένει τόσο, συν έως και 10% τυχαία διακύμανση, η οποία κατανέμει καλύτερα τους πολλούς
  πελάτες. Χωρίς πρόταση, η καθυστέρηση αυξάνεται από 1 δευτερόλεπτο έως το πολύ 30
  δευτερόλεπτα.
- **`Mcp-Name` επικύρωση για `tasks/*`.** Ο πίνακας κεφαλίδων του βασικού πρωτοκόλλου αναφέρει
  `Mcp-Name` μόνο για `tools/call`, `resources/read`, και `prompts/get`, και
  το SDK ελέγχει μόνο αυτές τις μεθόδους. Επειδή η προδιαγραφή Tasks απαιτεί από τους πελάτες να
  στέλνουν `Mcp-Name` για δρομολόγηση, το εργαστήριο εφαρμόζει τον κανόνα επικύρωσης διακομιστή του βασικού πρωτοκόλλου
  και στο `tasks/*` ώστε ο δρομολογητής και ο διακομιστής να μην διαφωνούν ποτέ σχετικά με
  την εργασία για την οποία προορίζεται ένα αίτημα.
- **Ένας αργός worker.** Η προσομοιωμένη αναφορά προχωρά κατά ένα βήμα κάθε φορά που
  φορτώνεται η εργασία, με βάση το ρολόι. Έτσι οι δοκιμές παραμένουν ντετερμινιστικές.
  Ένας πραγματικός διακομιστής εκτελεί την εργασία στο παρασκήνιο ή σε μια ουρά.
- **Αποθήκευση SQLite.** Το SQLite αρκεί για να αποδειχθεί ότι μια εργασία επιβιώνει από μια
  επανεκκίνηση. Μια εγκατάσταση με πολλές παρουσίες διακομιστή χρειάζεται κοινόχρηστη αποθήκευση,
  ή δρομολόγηση μέσω `Mcp-Name` προς την παρουσία που έχει την εργασία.
- **Ένας τοπικός principal μέσω stdio.** Το stdio δεν έχει έλεγχο ταυτότητας, επομένως κάθε εργασία
  stdio ανήκει στον τοπικό χρήστη. Μέσω HTTP, οι εργασίες ανήκουν στον
  πιστοποιημένο καλούντα.
- **Σταθερά διακριτικά επίδειξης.** Οι δοκιμές HTTP δέχονται `alice-token` και
  `bob-token`. Ένας πραγματικός διακομιστής επαληθεύει τα διακριτικά που
  εκδίδει ένας διακομιστής εξουσιοδότησης.

> [!WARNING]
> Ένα αναγνωριστικό εργασίας δεν αποδεικνύει ότι ο καλών επιτρέπεται να δει την εργασία. Η προδιαγραφή
> επιτρέπει σε έναν διακομιστή να αντιμετωπίζει τα αναγνωριστικά εργασιών ως διακριτικά φορέα για την αποθηκευμένη κατάστασή του, αλλά
> εξακολουθεί να απαιτεί έλεγχο ταυτότητας και εξουσιοδότησης σε κάθε αίτημα
> εργασίας. Συνδέστε κάθε εργασία με τον καλούντα που τη δημιούργησε.

## Κατανόηση του διακομιστή

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ορίζει μία κλάση επέκτασης.
`intercept_tool_call` εκτελείται πριν από τον κανονικό χειρισμό εργαλείων του SDK, ώστε να μπορεί να
επιλέξει τη μορφή του αποτελέσματος:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` καταχωρίζει `tasks/get`, `tasks/update`, και `tasks/cancel` ως
`MethodBinding` αντικείμενα που το SDK εξυπηρετεί μόνο στην έκδοση πρωτοκόλλου
2026-07-28. Κάθε μέθοδος εργασίας φορτώνει την εργασία με τον ίδιο τρόπο και με την εξής σειρά:

1. Ελέγξτε ότι το `Mcp-Name` αντιστοιχεί στο `params.taskId` μέσω HTTP.
2. Ελέγξτε ότι αυτό το αίτημα δήλωσε την επέκταση.
3. Φορτώστε την εργασία μόνο για τον καλούντα που είναι κάτοχός της.
4. Διαγράψτε την εργασία και επιστρέψτε σφάλμα αν έχει παρέλθει το TTL της.
5. Προχωρήστε την προσομοιωμένη εργασία έως την τρέχουσα ώρα.

`tasks/cancel` καταγράφει μόνο την πρόθεση. Μια εργασία σε εξέλιξη σταματά στο επόμενο όριο
βήματος. Μια εργασία που περιμένει εισαγωγή δεδομένων δεν έχει εργασία σε εξέλιξη, οπότε ακυρώνεται
αμέσως. Μια εργασία που έχει ήδη ολοκληρωθεί διατηρεί την τελική της κατάσταση.

Το εργαστήριο δεν υλοποιεί τα `tasks/result` ούτε τα `tasks/list`. Ανήκουν στο
παλαιότερο πειραματικό API εργασιών και δεν υπάρχουν στην επέκταση.

## Κατανόηση του πελάτη

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) σας προσφέρει δύο τρόπους χρήσης μιας εργασίας.

- **Διαφανής.** `TasksClientExtension` δηλώνει την επέκταση και ζητά
  αποτελέσματα με `resultType: "task"`. `Client.call_tool` και, στη συνέχεια, ελέγχει την κατάσταση της εργασίας
  για εσάς και επιστρέφει το τελικό `CallToolResult`, ώστε ο κώδικάς σας να φαίνεται ίδιος
  με μια κλήση που δεν χρησιμοποίησε εργασία.
- **Ρητή.** `session.call_tool(..., allow_claimed=True)` επιστρέφει τον ακατέργαστο
  χειριστή. Αποθηκεύστε τον και αργότερα περάστε τον στο `TaskClient.wait`, το οποίο ελέγχει την κατάσταση, απαντά
  σε κάθε αίτημα εισαγωγής δεδομένων μία φορά και επιστρέφει την τελική κατάσταση.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` μετατρέπει μια τελική εργασία σε αυτό που `tools/call` θα είχε
επιστρέψει. Προκαλεί `MCPError` για `failed` και `TaskCancelledError` για
`cancelled`.

> [!NOTE]
> Η επίδειξη εγκρίνει αυτόματα το αίτημα εισαγωγής δεδομένων, ώστε να μπορεί να εκτελεστεί χωρίς
> εσάς. Σε έναν πραγματικό host, εμφανίστε την elicitation σε ένα άτομο, όπως θα κάνατε και με ένα
> άμεσο `elicitation/create` αίτημα. Μια εργασία δεν αποτελεί κανάλι υψηλότερου επιπέδου εμπιστοσύνης.

## Επαλήθευση της συμπεριφοράς

Από το [`solution/python`](solution/python/README.md), εκτελέστε τις 21 δοκιμές στο
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Οι περισσότερες δοκιμές ελέγχουν επίσης μια αρνητική περίπτωση, ώστε να αποτυγχάνουν για τον σωστό λόγο αν
παρουσιαστεί σφάλμα στη συμπεριφορά.

| Δοκιμή | Τι αποδεικνύει |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Χωρίς ρητή συγκατάθεση, η κλήση επιστρέφει πλήρες αποτέλεσμα και ο χώρος αποθήκευσης εργασιών παραμένει κενός. Η ίδια κλήση με ρητή συγκατάθεση δημιουργεί μία εργασία. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, και `tasks/cancel` από πελάτη που δεν δηλώνει την επέκταση επιστρέφουν `-32021` και αναφέρουν την επέκταση. Η ακυρωμένη ακύρωση δεν έχει αποτέλεσμα. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Μια κλήση που δεν μπορεί να εκτελεστεί χωρίς εργασία απορρίπτεται και δεν δημιουργείται καμία εργασία. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` διαφημίζει την επέκταση στην έκδοση 2026-07-28. Ένα αναγνωριστικό χωρίς πρόθεμα απορρίπτεται. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Ένας πελάτης που έχει επιλέξει να συμμετέχει λαμβάνει αμέσως αποτέλεσμα από το `word_count` και μια εργασία από το `generate_report`. Τα μη έγκυρα ορίσματα επιστρέφουν σφάλμα εργαλείου, όχι εργασία. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` επιστρέφει το τελικό αποτέλεσμα μιας εργασίας. |
| `test_task_survives_client_and_server_restart` | Ένας νέος διακομιστής και ένας νέος πελάτης στο ίδιο αρχείο SQLite συνεχίζουν τον αποθηκευμένο χειριστή έως την ολοκλήρωσή του. Ο αποθηκευμένος χειριστής δεν περιέχει κάτοχο. Ένας κενός χώρος αποθήκευσης επιστρέφει «Η εργασία δεν βρέθηκε». |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Με απενεργοποιημένη την τυχαία διακύμανση και με εικονικό ρολόι, ο πελάτης περιμένει ακριβώς τα προτεινόμενα διαστήματα (250 ms και, στη συνέχεια, 1000 ms όσο αναμένει εισαγωγή δεδομένων). Κάθε `tasks/*` αίτημα περιέχει το αναγνωριστικό εργασίας του στο `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Πρακτική: η τυχαία διακύμανση προσθέτει μόνο χρόνο και παραμένει κάτω από 10%. Χωρίς πρόταση, η καθυστέρηση διπλασιάζεται έως τα 30 δευτερόλεπτα. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Ένα λανθασμένο ή απόν `Mcp-Name` επιστρέφει HTTP 400 και `-32020`. Το σωστό επιστρέφει την εργασία. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` απαντά `approval-1`, και η εργασία συνεχίζεται και ολοκληρώνεται. Τα άγνωστα και επαναλαμβανόμενα κλειδιά αγνοούνται. |
| `test_declined_input_completes_with_tool_error_not_failed` | Μια απόρριψη έγκρισης ολοκληρώνεται ως `completed` με `isError: true`, όχι ως `failed`. |
| `test_completed_task_carries_the_tool_result` | Μια ολοκληρωμένη εργασία περιέχει το αποτέλεσμα του εργαλείου. Μια εργασία σε εξέλιξη δεν έχει ακόμη αποτέλεσμα. |
| `test_failed_task_carries_the_json_rpc_error` | Μια αποτυχημένη εργασία περιέχει `-32603` και ένα μήνυμα κατάστασης. `final_result` προκαλεί το σχετικό σφάλμα. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Μετά την επιβεβαίωση ακύρωσης, η εργασία εξακολουθεί να είναι `working`. Ακυρώνεται `cancelled` μόνο μετά το επόμενο βήμα της. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Η ακύρωση μιας ολοκληρωμένης εργασίας την αφήνει `completed`. Μια εργασία που περιμένει εισαγωγή δεδομένων ακυρώνεται αμέσως. |
| `test_different_principal_is_denied_the_handle` | Ένας διαφορετικός καλών με το σωστό αναγνωριστικό εργασίας λαμβάνει «Η εργασία δεν βρέθηκε» και από τις τρεις μεθόδους εργασίας. Η εργασία του κατόχου εξακολουθεί να ολοκληρώνεται. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Άγνωστα και ληγμένα αναγνωριστικά εργασιών επιστρέφουν `-32602`, ενώ μια εργασία που έχει λήξει διαγράφεται. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Το καταγεγραμμένο ίχνος αποστολής περιείχε το 2026-07-28 σε κάθε αίτημα. Εντοπίζεται μια υποβαθμισμένη έκδοση ή ένα απόν `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Μια νέα καταγραφή αντιστοιχεί στο καταγεγραμμένο ίχνος. |
| `test_documented_client_resumes_in_new_processes` | `client.py` εκτελείται σε πραγματικές υποδιεργασίες, εμφανίζει την αναφορά που παρουσιάστηκε νωρίτερα και αφαιρεί τον κατάλογο κατάστασής του. |

## Αντιμετώπιση προβλημάτων

| Σύμπτωμα | Αιτία και λύση |
| --- | --- |
| `-32021` «Ο πελάτης δεν δήλωσε την απαιτούμενη επέκταση» | Το αίτημα δεν δήλωσε το `io.modelcontextprotocol/tasks`. Περάστε το `extensions=[TasksClientExtension()]` στο `Client`. Η δήλωση αφορά κάθε αίτημα ξεχωριστά, επομένως πρέπει να περιλαμβάνεται σε κάθε αίτημα εργασίας. |
| `-32602` «Αποτυχία ανάκτησης εργασίας: Η εργασία δεν βρέθηκε» | Το αναγνωριστικό είναι λανθασμένο, η εργασία ανήκει σε άλλον καλούντα ή ο διακομιστής ξεκίνησε με διαφορετικό `--db` αρχείο. |
| `-32602` «Αποτυχία ανάκτησης εργασίας: Η εργασία έχει λήξει» | Έχει παρέλθει το TTL των 15 λεπτών της εργασίας. Ξεκινήστε μια νέα εργασία. |
| HTTP 400 με `-32020` | `Mcp-Name` δεν συμφωνεί με `params.taskId`. Στείλτε τα μοντέλα αιτημάτων εργασίας από το `client.py`, τα οποία ορίζουν την κεφαλίδα για εσάς. |
| `UnexpectedClaimedResult` | Καλέσατε το `session.call_tool` σε αποτέλεσμα εργασίας χωρίς `allow_claimed=True`. Χρησιμοποιήστε το `Client.call_tool`, ή περάστε `allow_claimed=True` και χειριστείτε μόνοι σας τον χειριστή. |
| `test_fresh_capture_matches_the_committed_trace` αποτυγχάνει μετά από αναβάθμιση του SDK | Το ίχνος καταγράφει το όνομα και την έκδοση του client του SDK. Αναδημιουργήστε το με `python -W error wire_trace.py` και ελέγξτε τις διαφορές. |

## Τι αντικαθιστά αυτό

Η προδιαγραφή της 2025-11-25 περιλάμβανε ένα πειραματικό
[βοηθητικό πρόγραμμα Tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
στο βασικό πρωτόκολλο. Χρησιμοποιούσε μια `task` παράμετρο στο αίτημα, μια λειτουργία αποκλεισμού
`tasks/result` μέθοδο και `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) μετέφερε
τα Tasks σε αυτήν την επέκταση και άλλαξε τον σχεδιασμό:

- Ο διακομιστής αποφασίζει, για κάθε αίτημα, αν θα επιστρέψει μια εργασία. Ο client απλώς
  δηλώνει ότι μπορεί να τη διαχειριστεί.
- `tasks/get` επιστρέφει το τελικό αποτέλεσμα ενσωματωμένο, επομένως δεν υπάρχει `tasks/result`.
- Δεν υπάρχει `tasks/list`, επομένως ένας καλών δεν μπορεί να ανακαλύψει τις εργασίες κάποιου άλλου
  εργασίες.
- Η είσοδος κατά την εκτέλεση χρησιμοποιεί `inputRequests` και `tasks/update`, τις ίδιες μορφές
  όπως τα αιτήματα πολλαπλών ανταλλαγών.

Η επέκταση δεν είναι συμβατή σε επίπεδο πρωτοκόλλου με την πειραματική έκδοση. Μην
αντιγράφετε παλαιότερα `tasks/result` ή `tasks/list` παραδείγματα σε μια τρέχουσα
υλοποίηση. Ο διακομιστής αυτού του εργαστηρίου απαντά και στις δύο μεθόδους με `-32601` Method
δεν βρέθηκε.

Αυτό το εργαστήριο αποτελεί την πρακτική συνέχεια της παραγράφου Tasks στην ενότητα
[προηγμένες λειτουργίες πρωτοκόλλου](../mcp-protocol-features/README.md#logging-and-extensions),
η οποία σκόπιμα δεν παρουσιάζει τα Tasks. Για άλλες επεκτάσεις Beta, δείτε την ενότητα
[Επεκτάσεις Beta](../mcp-beta-extensions/README.md).

## Περιορισμοί

Αυτά τα μέρη δεν δοκιμάστηκαν. Αντιμετωπίστε τα ως **ΜΗ ΕΠΑΛΗΘΕΥΜΕΝΑ**.

- Άλλες γλώσσες. Εδώ τεκμηριώνεται μόνο η λύση σε Python.
- Πραγματικά OAuth, TLS και ακροατές δικτύου. Οι δοκιμές HTTP χρησιμοποιούν μια εντός μνήμης
  μεταφορά ASGI και σταθερά δοκιμαστικά διακριτικά.
- `notifications/tasks` μέσω `subscriptions/listen`. Ένας διακομιστής **ΜΠΟΡΕΙ** να προωθήσει
  την κατάσταση της εργασίας με αυτόν τον τρόπο, αλλά αυτό το εργαστήριο εκτελεί μόνο δημοσκόπηση.
- Περιορισμός ρυθμού από την πλευρά του διακομιστή για clients που εκτελούν δημοσκόπηση συχνότερα από
  `pollIntervalMs`.
- Δρομολόγηση βάσει `Mcp-Name` σε πολλές παρουσίες διακομιστή.
- Οι `-32601` απαντήσεις για `tasks/result` και `tasks/list` ελέγχθηκαν
  με χειροκίνητο αίτημα και όχι με δοκιμή.

## Προέλευση πηγών

- [Επισκόπηση της επέκτασης Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  και [επισκόπηση των επεκτάσεων](https://modelcontextprotocol.io/extensions/overview),
  που ορίζει το στάδιο Beta. Τα στάδια ορίζονται από το
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Προδιαγραφή και σχήμα Tasks, με σταθερή αναφορά στο `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  και
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: επέκταση Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  και [SEP-2133: Επεκτάσεις](https://modelcontextprotocol.io/seps/2133-extensions).
- Σελίδες του Core με ημερομηνία 2026-07-28:
  [διαπραγμάτευση επεκτάσεων](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [κωδικοί σφαλμάτων](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  και [επικύρωση διακομιστή Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (εγκατεστημένο πακέτο wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` χειρισμός),
  `mcp/server/request_state.py` (`authenticated_principal`), και
  `mcp_types/_types.py` (οι τύποι εργασιών που αφορούν αποκλειστικά την 2025-11-25).

Επιστρέψτε στη [μαθησιακή διαδρομή της ενότητας](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->