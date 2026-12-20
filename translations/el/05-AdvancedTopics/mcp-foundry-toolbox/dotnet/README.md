# .NET δείγμα: φιλοξενούμενος agent με Foundry Toolbox

**Προαιρετικό – απαιτείται cloud.** Αυτό το δείγμα ανήκει στο
[μάθημα 5.18](../README.md), το οποίο βρίσκεται εκτός της δωρεάν διαδρομής για αρχάριους.

> [!WARNING]
> **Απαιτούνται Azure (επί πληρωμή πόροι).** Χρειάζεστε μια συνδρομή Azure, ένα
> έργο Microsoft Foundry με toolbox και ένα αναπτυγμένο μοντέλο. Αυτοί οι
> πόροι ενδέχεται να έχουν κόστος όσο υπάρχουν. Ακολουθήστε τις οδηγίες για
> [Καθαρισμό](#clean-up) όταν τελειώσετε.

<!-- Separate callouts. -->

> Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επιφύλαξη σχετικά με το φιλοξενούμενο endpoint:** Αυτός ο στόχος ισχύει για τον τοπικό κώδικα αυτού του μαθήματος
και τα εργαλεία του, όχι για το φιλοξενούμενο endpoint του Foundry Toolbox. Αυτό το δείγμα δεν
πιστοποιεί ποια αναθεώρηση MCP υποστηρίζει αυτό το endpoint. Διαβάστε την επιφύλαξη στο
[μάθημα 5.18](../README.md) προτού βασιστείτε σε οποιαδήποτε `2026-07-28` συμπεριφορά και
παρακολουθήστε την πρόοδο στο [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Τι περιλαμβάνεται

| Έργο | Σκοπός |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Φιλοξενούμενος agent στο `http://localhost:8088`. Λαμβάνει τα εργαλεία του από ένα toolbox με `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Στέλνει μια ερώτηση στον agent και σας ζητά έγκριση πριν από την εκτέλεση οποιουδήποτε εργαλείου που απαιτεί έγκριση. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Ο έλεγχος έγκρισης. Δεν υπάρχουν εξαρτήσεις πακέτων, επομένως δοκιμάζεται εύκολα. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Δοκιμές smoke εκτός σύνδεσης για τον έλεγχο έγκρισης. Δεν απαιτείται Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Πρότυπο για τις ρυθμίσεις σας. Αντιγράψτε το στο `.env`· μην το υποβάλετε ποτέ στο αποθετήριο `.env`. |

`HostedAgent` χρησιμοποιεί `Microsoft.Agents.AI.Foundry` και
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, τα οποία είναι
πακέτα προέκδοσης.

## Προαπαιτούμενα

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Μια συνδρομή Azure, ένα έργο Foundry, ένα αναπτυγμένο μοντέλο συνομιλίας και ένα
  toolbox. Για την επίδειξη έγκρισης, ορίστε ένα εργαλείο του toolbox ως
  `require_approval=always`. Δείτε
  [Λήψη του endpoint του toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Το [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  συνδεδεμένο με `az login`, με πρόσβαση στο έργο.

## Ρύθμιση

Εκτελέστε αυτές τις εντολές από αυτόν τον `dotnet` φάκελο:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Επεξεργαστείτε το `.env` και ορίστε τα εξής:

- `FOUNDRY_PROJECT_ENDPOINT`: το endpoint του έργου σας,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: το όνομα της ανάπτυξης του μοντέλου σας.
- `TOOLBOX_NAME`: το όνομα του toolbox σας.

Ο agent σταματά με σφάλμα αν λείπει οποιοδήποτε από αυτά. `AddFoundryToolboxes`
συνδέεται στο endpoint καταναλωτή του toolbox, επομένως αυτό το δείγμα χρησιμοποιεί πάντα την
προεπιλεγμένη έκδοση του toolbox. Για να χρησιμοποιήσετε μια νέα έκδοση, προωθήστε την· δείτε
[Καρφίτσωμα έκδοσης toolbox](../README.md#pin-a-toolbox-version).

## Εκτέλεση των δοκιμών εκτός σύνδεσης

```bash
dotnet run --project tests
```

Η εκτέλεση εμφανίζει `PASS` για κάθε έλεγχο και τερματίζεται με μη μηδενικό κωδικό αν αποτύχει οποιοσδήποτε
έλεγχος.

## Εκτέλεση του agent και του caller

1. Ξεκινήστε τον φιλοξενούμενο agent σε ένα τερματικό:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Σε δεύτερο τερματικό, υποβάλετε μια ερώτηση που απαιτεί το εργαλείο έγκρισής σας:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Όταν ο agent θέλει να χρησιμοποιήσει ένα εργαλείο που απαιτεί έγκριση, ο caller εμφανίζει το
   όνομα και τα ορίσματα και σας ρωτά `Approve this MCP tool call? (y/N):`. Πληκτρολογήστε `n`
   (ή πατήστε Enter) και επιβεβαιώστε ότι το εργαλείο δεν εκτελείται. Εκτελέστε ξανά τον caller
   και πληκτρολογήστε `y` για να επιτρέψετε την εκτέλεσή του.

Αν διοχετεύσετε είσοδο στον caller, αυτός απορρίπτει κάθε αίτημα έγκρισης
χωρίς να ρωτήσει. Ο caller δεν στέλνει ποτέ `"store": false`, επειδή ο host χρειάζεται
αποθηκευμένη κατάσταση για να αντιστοιχίσει την απάντησή σας στο αίτημά του. Δείτε
[Η έγκριση είναι ευθύνη του κώδικά σας](../README.md#approval-is-your-codes-job).

## Καθαρισμός

1. Σταματήστε τον agent με Ctrl+C και διαγράψτε το `.env`.
2. Διαγράψτε το toolbox και τυχόν άλλους πόρους που δημιουργήσατε. Ακολουθήστε τις οδηγίες για
   [Καθαρισμό όταν τελειώσετε](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->